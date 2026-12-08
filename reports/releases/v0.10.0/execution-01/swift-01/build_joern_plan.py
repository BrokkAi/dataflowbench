#!/usr/bin/env python3
"""Bind the v0.10.0 Joern Swift common-108 capability-lane plan and its control plan.

The template is v0.9.2's capability lane, the lane that actually executed:
`plan-v092-03/qualification-pending-plan-04.json` and its control-plan-04.
The population, the 108-case rows (the frozen plan-v092-01 projection), the 96
immutable v0.9.0 capability records, the A35 failure policy, the six control
fixtures and their off/on arms, the budgets, the query root under
`adapters/joern/swift-common-v2`, the Swift 6.3.3 toolchain, Java 21.0.8 and
the macOS 26.5 SDK are unchanged. Only the runtime moves, to Joern 4.0.699,
so the engine and Swift frontend JAR digests, the identity, every runtime
inventory and the twelve declared-decline records (which bind the current
identity) are rebuilt here. The v0.9.2 diagnostic admission is carried
forward by `scripts/joern_diagnostic_admission_v0100_capability.py`; fresh
controls must re-prove it. Nothing here runs an analyzer. The plan is
`qualification-pending` until fresh controls replay.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "scripts"))

import joern_diagnostic_admission_v0100_capability as admission  # noqa: E402
import joern_normal_runner_v0100_capability as runner  # noqa: E402
import swift_normal_runner_v1 as v1  # noqa: E402
import v0100_capability_qualification as qualification  # noqa: E402

HERE = Path(__file__).resolve().parent
REL = HERE.relative_to(ROOT).as_posix()
# v0.9.2 capability-lane templates: read only, never written.
TEMPLATE_PLAN = "adapters/joern/swift-common-v2/plan-v092-03/qualification-pending-plan-04.json"
TEMPLATE_CONTROL = "reports/timing/v0.9.2/preparation-20261122-joern-swift-01/capability-qualification/control-plan-04.json"
PLAN = runner.PENDING_EXECUTION_PLAN_PATH
# control-plan-01 was the superseded plain-lane control plan; never reuse its path.
CONTROL = REL + "/qualification/joern-swift-common108/control-plan-02.json"
MANIFESTS = REL + "/runtime-manifests/joern"
DEFAULT_JAVA_HOME = "/Users/dave/.sdkman/candidates/java/21.0.8-tem"
DEFAULT_SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
SCRIPT_RENAMES = {
    "scripts/joern_normal_runner_v092_capability.py": "scripts/joern_normal_runner_v0100_capability.py",
    "scripts/run-joern-common-v092-capability.py": "scripts/run-joern-common-v0100-capability.py",
    "scripts/v092_capability_qualification.py": "scripts/v0100_capability_qualification.py",
    "scripts/joern_diagnostic_admission_v092_capability.py": "scripts/joern_diagnostic_admission_v0100_capability.py",
    "scripts/joern_normal_reports_v092_capability.py": "scripts/joern_normal_reports_v0100_capability.py",
    "scripts/v092_qualification.py": "scripts/v0100_qualification.py",
}
# Template references that do not carry into v0.10.0: the plain v0.9.2 lane
# helpers (never run here) and v0.9.2's runtime manifests and relocation
# receipts (replaced by fresh 4.0.699 inventories).
DROPPED_PREFIXES = (
    "reports/releases/v0.9.2/acquisition/runtime-manifests/",
    "reports/timing/v0.9.2/",
)
DROPPED_PATHS = {
    "scripts/joern_normal_runner_v092.py",
    "scripts/run-joern-common-v092.py",
    "scripts/joern_normal_reports_v092.py",
    "scripts/joern_diagnostic_admission_v092.py",
}
# Inventory roles: (runtime key, identity component name). Each tree gets a
# legacy file_inventory for verify_runtime and a schema_version 1 manifest for
# expected_identity_components.
TREES = (
    ("joern_root", "joern-root"),
    ("java_home", "java-home"),
    ("compiler_root", "swift-toolchain"),
    ("sdk", "swift-sdk"),
)


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def encode(value) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


class Staging:
    """Collect every output first so a failure writes nothing."""

    def __init__(self) -> None:
        self.files: dict[str, bytes] = {}

    def add(self, relative: str, value) -> dict:
        if (ROOT / relative).exists() or relative in self.files:
            raise SystemExit("refusing to overwrite " + relative)
        data = encode(value)
        self.files[relative] = data
        return {"path": relative, "sha256": hashlib.sha256(data).hexdigest()}

    def commit(self) -> None:
        for relative in self.files:
            if (ROOT / relative).exists():
                raise SystemExit("refusing to overwrite " + relative)
        for relative, data in self.files.items():
            path = ROOT / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(data)


def outer_inventory(root: Path) -> dict:
    """The schema_version 1 runtime-tree manifest that identity components bind."""
    root = root.resolve(strict=True)
    files, links = [], []
    for directory, dirs, names in os.walk(root, followlinks=False):
        for name in sorted(dirs + names):
            path = Path(directory) / name
            relative = path.relative_to(root).as_posix()
            mode = path.lstat().st_mode & 0o777
            if path.is_symlink():
                if not path.resolve(strict=True).is_relative_to(root):
                    raise SystemExit("runtime symlink escapes its root: " + str(path))
                links.append({"path": relative, "target": os.readlink(path), "mode": mode})
            elif path.is_file():
                files.append({"path": relative, "sha256": sha(path), "mode": mode})
    files.sort(key=lambda row: row["path"])
    links.sort(key=lambda row: row["path"])
    return {"schema_version": 1, "root": str(root), "files": files, "symlinks": links, "external_files": []}


def require_layout(joern_root: Path) -> dict[str, Path]:
    """Stop on any 4.0.699 layout difference instead of guessing a path."""
    paths = {
        "joern": joern_root / "joern",
        "engine_jar": joern_root / "lib" / ("io.joern.dataflowengineoss-" + runner.VERSION + ".jar"),
        "frontend_jar": joern_root / "frontends/swiftsrc2cpg/lib" / ("io.joern.swiftsrc2cpg-" + runner.VERSION + ".jar"),
        "frontend": joern_root / "frontends/swiftsrc2cpg/bin/swiftsrc2cpg",
        "astgen": joern_root / "frontends/swiftsrc2cpg/bin/astgen/SwiftAstGen-mac",
    }
    missing = [name + "=" + str(path) for name, path in paths.items() if not path.is_file() or path.is_symlink()]
    if missing:
        raise SystemExit("Joern " + runner.VERSION + " layout differs from the v0.9.2 runtime: " + ", ".join(missing))
    return paths


def canonical_dir(path: Path, name: str) -> Path:
    if not path.is_dir() or path.resolve() != path:
        raise SystemExit(name + " is missing or not a canonical absolute directory: " + str(path))
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--joern-root", type=Path, required=True, help="the joern-cli directory")
    parser.add_argument("--compiler", type=Path, required=True, help="the Swift 6.3.3 swiftc launcher")
    parser.add_argument("--java-home", type=Path, default=Path(DEFAULT_JAVA_HOME))
    parser.add_argument("--sdk", type=Path, default=Path(DEFAULT_SDK))
    args = parser.parse_args()

    plan = json.loads((ROOT / TEMPLATE_PLAN).read_text())
    control = json.loads((ROOT / TEMPLATE_CONTROL).read_text())
    joern_root = args.joern_root.resolve(strict=True)
    layout = require_layout(joern_root)
    java_home = canonical_dir(args.java_home, "JAVA_HOME")
    sdk = canonical_dir(args.sdk, "SDK")
    # Same spelling rule as joern_normal_runner_v1.compiler_launcher: resolve the
    # parent, keep the swiftc name (SwiftAstGen parses the driver spelling).
    compiler = args.compiler.absolute().parent.resolve(strict=True) / args.compiler.name
    if not compiler.is_file() or not os.access(compiler, os.X_OK):
        raise SystemExit("Swift compiler launcher is missing or not executable: " + str(compiler))
    runtime = dict(plan["runtime"])
    template_keys = set(runtime)
    runtime.pop("inventories")
    runtime.update({
        "joern_root": str(joern_root),
        "joern": str(layout["joern"]),
        "frontend": str(layout["frontend"]),
        "astgen": str(layout["astgen"]),
        "engine_jar": str(layout["engine_jar"]),
        "frontend_jar": str(layout["frontend_jar"]),
        "engine_sha256": sha(layout["engine_jar"]),
        "frontend_sha256": sha(layout["frontend_jar"]),
        "compiler": str(compiler),
        "compiler_root": str(compiler.parent.parent),
        "java_home": str(java_home),
        "sdk": str(sdk),
        "sdk_root": str(sdk),
    })
    if set(runtime) | {"inventories"} != template_keys:
        raise SystemExit("runtime keys differ from the v0.9.2 capability template")

    staging = Staging()
    inventories, outer_refs = {}, {}
    for key, component in TREES:
        tree = Path(runtime[key])
        inventories[key] = staging.add(MANIFESTS + "/legacy-" + component + ".json", v1.file_inventory(tree))
        outer_refs[component] = staging.add(MANIFESTS + "/" + component + ".json", outer_inventory(tree))
    runtime["inventories"] = inventories
    plan["runtime"] = runtime
    plan["identity"] = runner._identity(runtime)
    plan["identity_components"] = [
        {"kind": "runtime-tree-manifest", "name": component, "path": str(ROOT / outer_refs[component]["path"]),
         "sha256": outer_refs[component]["sha256"]}
        for _key, component in TREES
    ]

    references, seen = [], set()
    for row in plan["configurations"]["joern-current108"]:
        if row["path"] in DROPPED_PATHS or row["path"].startswith(DROPPED_PREFIXES):
            continue
        path = SCRIPT_RENAMES.get(row["path"], row["path"])
        if path not in seen:
            seen.add(path)
            references.append({"path": path, "sha256": sha(ROOT / path)})
    for path in (REL + "/build_joern_plan.py",):
        if path not in seen:
            seen.add(path)
            references.append({"path": path, "sha256": sha(ROOT / path)})
    references.extend(list(inventories.values()) + list(outer_refs.values()))
    plan["configurations"]["joern-current108"] = sorted(references, key=lambda row: row["path"])

    for key in ("fresh_qualification", "qualification_control_plan", "unsupported_decisions"):
        plan.pop(key, None)
    plan.update({
        "schema": runner.PLAN_SCHEMA,
        "profile": runner.PROFILE,
        "status": "qualification-pending",
        "execution_eligible": False,
        "diagnostic_execution_eligible": False,
        "full_model_qualification": False,
        "registered_at_unix_seconds": int(time.time()),
    })
    # The twelve declared declines bind the current identity, so they are
    # rebuilt from the runner's own expectation, never copied.
    plan["unsupported_decisions"] = {
        case_id: staging.add(runner.UNSUPPORTED_PROVENANCE_PREFIX + case_id + ".json", record)
        for case_id, record in runner.expected_unsupported_dispositions(ROOT, plan).items()
    }
    projection = qualification.plan_projection_sha256(plan)
    carried = admission.carried_decision(ROOT, runner.bound_file, runner.read)
    control.update({
        "schema": runner.CONTROL_PLAN_SCHEMA,
        "identity": plan["identity"],
        "identity_components": plan["identity_components"],
        "execution_plan_projection_sha256": projection,
        "status": "prospective-diagnostic-admission",
        "registered_at_unix_seconds": plan["registered_at_unix_seconds"],
        "diagnostic_admission": admission.admission_descriptor(plan, root=ROOT, carried=carried),
    })
    control_ref = staging.add(CONTROL, control)
    plan["qualification_control_plan"] = control_ref
    plan["qualification_control_projection_sha256"] = projection
    if qualification.plan_projection_sha256(plan) != projection:
        raise SystemExit("plan projection depends on the control-plan binding; refusing a cyclic plan")
    plan_ref = staging.add(PLAN, plan)
    staging.commit()
    print(json.dumps({
        "plan": plan_ref,
        "control_plan": control_ref,
        "identity": plan["identity"],
        "unsupported_decisions": len(plan["unsupported_decisions"]),
        "configuration_references": len(plan["configurations"]["joern-current108"]),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

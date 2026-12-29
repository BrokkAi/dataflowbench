#!/usr/bin/env python3
"""Bind the v0.10.1 CodeQL Swift common-108 plan and its pre-capture control plan.

The v0.9.2 plan is the template: the case roster, phase sequences, execution
contract and patched-pack recipe are unchanged. The runtime moves: CodeQL CLI
2.27.7 (the v0.10.1 pin) drives the patched Swift extractor built from the
2.27.7 source and the `6.8.9-dfb.entry2` pack (`build_codeql_runtime.sh`). The
query root moves to `adapters/codeql/v0.10.1/swift`: the same queries, locked
to the 6.8.9 pack. Every runtime tree is re-inventoried here; nothing runs an
analyzer. The written plan is `qualification-pending` until fresh controls
replay.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "scripts"))

import swift_normal_runner_v0101 as runner  # noqa: E402
import swift_normal_runner_v1 as v1  # noqa: E402
import v0101_qualification as qualification  # noqa: E402

HERE = Path(__file__).resolve().parent
REL = HERE.relative_to(ROOT).as_posix()
TEMPLATE_PLAN = "adapters/codeql/swift-common-v2/plan-v092-01/execution-plan.json"
TEMPLATE_CONTROL = "reports/releases/v0.9.2/qualification/codeql-swift-common108/control-plan-02.json"
PLAN = "adapters/codeql/swift-common-v2/plan-v0101-01/execution-plan.json"
CONTROL = REL + "/qualification/codeql-swift-common108/control-plan-01.json"
MANIFESTS = REL + "/runtime-manifests/codeql"
SCRIPT_RENAMES = {
    "scripts/swift_normal_runner_v092.py": "scripts/swift_normal_runner_v0101.py",
    "scripts/run-swift-common-v092.py": "scripts/run-swift-common-v0101.py",
    "scripts/v092_qualification.py": "scripts/v0101_qualification.py",
    "scripts/codeql_swift_qualification_v092.py": "scripts/codeql_swift_qualification_v0101.py",
    "scripts/swift_normal_reports_v092.py": "scripts/swift_normal_reports_v0101.py",
}
OLD_ROOT, NEW_ROOT = "adapters/codeql/v0.9.2/swift", "adapters/codeql/v0.10.1/swift"
OLD_PACK, NEW_PACK = "6.8.5", "6.8.9"
# v0.9.2's own runtime receipts and capture script; the plan binds fresh ones.
DROPPED_PREFIXES = ("reports/releases/v0.9.2/", "execution-state/")
DROPPED_PATHS = {"scripts/capture-codeql-swift-controls-v092.py"}
EXTRA_SCRIPTS = ("scripts/capture-codeql-swift-controls-v0101.py",)


def moved(path: str) -> str:
    """Name the v0.10.1 counterpart of a v0.9.2 configuration reference."""
    if path.startswith(OLD_ROOT + "/"):
        return NEW_ROOT + path[len(OLD_ROOT):].replace(OLD_PACK + ".patch", NEW_PACK + ".patch")
    return SCRIPT_RENAMES.get(path, path)


def rebind(value):
    """Point every nested file reference at its v0.10.1 counterpart, with that file's digest."""
    if isinstance(value, dict):
        if set(value) == {"path", "sha256"} and str(value["path"]).startswith(OLD_ROOT + "/"):
            path = moved(value["path"])
            return {"path": path, "sha256": sha(ROOT / path)}
        return {key: rebind(item) for key, item in value.items()}
    return [rebind(item) for item in value] if isinstance(value, list) else value


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_new(path: Path, value) -> dict:
    if path.exists():
        raise SystemExit("refusing to overwrite " + str(path))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    return {"path": path.relative_to(ROOT).as_posix(), "sha256": sha(path)}


def outer_inventory(root: Path) -> dict:
    """The schema_version 1 runtime-tree manifest the v0.9.2 identity components use."""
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


def flat_inventory(base: Path) -> dict:
    return {str(path.relative_to(base)): sha(path) for path in sorted(base.rglob("*")) if path.is_file()}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codeql", type=Path, required=True)
    parser.add_argument("--extractor-root", type=Path, required=True)
    parser.add_argument("--packs", type=Path, required=True)
    parser.add_argument("--compiler-root", type=Path, required=True)
    args = parser.parse_args()

    plan = json.loads((ROOT / TEMPLATE_PLAN).read_text())
    control = rebind(json.loads((ROOT / TEMPLATE_CONTROL).read_text()))
    codeql = args.codeql.resolve(strict=True)
    extractor_root = args.extractor_root.resolve(strict=True)
    packs = args.packs.resolve(strict=True)
    compiler_root = args.compiler_root.resolve(strict=True)
    runtime = plan["runtime"]
    sdk = Path(runtime["sdk_root"])
    manifests_dir = ROOT / MANIFESTS
    if plan["query_root"] != OLD_ROOT or not runtime["swift_pack_version"].startswith(OLD_PACK + "-"):
        raise SystemExit("template query root or Swift pack is not v0.9.2's")
    plan["query_root"] = NEW_ROOT
    runtime["swift_pack_version"] = runtime["swift_pack_version"].replace(OLD_PACK, NEW_PACK)

    # Check the runtime first: a failure after the inventories are written would block a rerun.
    banner = json.loads(subprocess.run([str(codeql), "version", "--format=json"], check=True,
                                       capture_output=True, text=True).stdout)
    extractor_real = extractor_root / "swift/tools/osx64/extractor.real"
    compiler = compiler_root / "bin/swiftc"
    sdk_settings = sdk / "SDKSettings.json"
    if (banner.get("version"), banner.get("sha")) != (runner.CLI_VERSION, runner.CLI_BUILD):
        raise SystemExit("not the pinned CodeQL CLI: " + json.dumps(banner))
    schema = extractor_root / "swift/swift.dbscheme"
    pack_dir = packs / "codeql/swift-all" / runtime["swift_pack_version"]
    if sha(pack_dir / "swift.dbscheme") != sha(schema):
        raise SystemExit("rebuilt extractor schema differs from the patched pack schema")
    digests = {path: sha(path) for path in (codeql, extractor_real, compiler, sdk_settings, schema)}

    legacy = {
        "cli": flat_inventory(codeql.parent),
        "cli_tree": v1.file_inventory(codeql.parent),
        "extractor": flat_inventory(extractor_root / "swift"),
        "extractor_tree": v1.file_inventory(extractor_root / "swift"),
        "packs": flat_inventory(packs),
        "packs_tree": v1.file_inventory(packs),
        "compiler": v1.file_inventory(compiler_root),
        "sdk": v1.file_inventory(sdk),
    }
    manifests = {name: write_new(manifests_dir / ("legacy-" + name.replace("_", "-") + ".json"), value)
                 for name, value in legacy.items()}
    outer = {
        "codeql-swift-extractor": outer_inventory(extractor_root),
        "codeql-swift-packs": outer_inventory(packs),
        "swift-toolchain": outer_inventory(compiler_root),
        "swift-sdk": outer_inventory(sdk),
    }
    outer_refs = {name: write_new(manifests_dir / (name + ".json"), value) for name, value in outer.items()}

    pins = {
        "cli_build": banner["sha"],
        "cli_version": banner["version"],
        "extractor_sha256": digests[extractor_real],
        "packs_manifest_sha256": manifests["packs"]["sha256"],
        "schema_sha256": digests[schema],
    }
    runtime.update({
        "codeql": str(codeql),
        "compiler": str(compiler),
        "compiler_root": str(compiler_root),
        "compiler_sha256": digests[compiler],
        "extractor_root": str(extractor_root),
        "packs": str(packs),
        "repair": str(extractor_root.parent),
        "swift_pack_directory": str(pack_dir),
        "sdk_settings_sha256": digests[sdk_settings],
        "manifests": manifests,
        "pins": pins,
    })
    plan["codeql_packs"] = {"root": str(packs), "runtime_tree_component": "codeql-swift-packs",
                            "runtime_tree_manifest_sha256": outer_refs["codeql-swift-packs"]["sha256"]}
    plan["identity"] = {
        "adapter_version": "swift-normal-v0101",
        "tool": "codeql",
        "tool_build_identity": "codeql:" + pins["cli_build"] + ";swift-extractor:" + pins["extractor_sha256"]
        + ";schema:" + pins["schema_sha256"] + ";packs:" + pins["packs_manifest_sha256"],
        "tool_version": pins["cli_version"],
    }

    def component(name: str) -> dict:
        ref = outer_refs[name]
        return {"kind": "runtime-tree-manifest", "name": name, "path": str(ROOT / ref["path"]), "sha256": ref["sha256"]}

    plan["identity_components"] = [
        {"name": "codeql-cli", "path": str(codeql), "sha256": digests[codeql]},
        component("codeql-swift-extractor"),
        {"name": "codeql-swift-schema", "path": str(schema), "sha256": pins["schema_sha256"]},
        component("codeql-swift-packs"),
        component("swift-toolchain"),
        component("swift-sdk"),
    ]

    references, seen = [], set()
    for row in plan["configurations"]["patched-codeql"]:
        if row["path"].startswith(DROPPED_PREFIXES) or row["path"] in DROPPED_PATHS:
            continue
        path = moved(row["path"])
        if path not in seen:
            seen.add(path)
            references.append({"path": path, "sha256": sha(ROOT / path)})
    for path in EXTRA_SCRIPTS + (REL + "/build_codeql_plan.py", REL + "/build_codeql_runtime.sh"):
        if path not in seen:
            seen.add(path)
            references.append({"path": path, "sha256": sha(ROOT / path)})
    plan["configurations"]["patched-codeql"] = sorted(references, key=lambda row: row["path"])

    plan.pop("fresh_qualification", None)
    plan.update({
        "schema": "swift-common-execution-plan/v0101",
        "profile": "v0.10.1",
        "status": "qualification-pending",
        "execution_eligible": False,
        "registered_at_unix_seconds": int(time.time()),
    })
    projection = qualification.plan_projection_sha256(plan)
    control.update({
        "schema": "analyzer-qualification-control-plan/v0101",
        "identity": plan["identity"],
        "identity_components": plan["identity_components"],
        "execution_plan_projection_sha256": projection,
        "status": "pending-fresh-capture",
    })
    control_ref = write_new(ROOT / CONTROL, control)
    plan["qualification_control_plan"] = control_ref
    plan["qualification_control_projection_sha256"] = projection
    if qualification.plan_projection_sha256(plan) != projection:
        raise SystemExit("plan projection depends on the control-plan binding; refusing a cyclic plan")
    plan_ref = write_new(ROOT / PLAN, plan)
    print(json.dumps({"plan": plan_ref, "control_plan": control_ref, "pins": pins}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

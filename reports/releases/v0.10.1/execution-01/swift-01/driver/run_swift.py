#!/usr/bin/env python3
"""v0.10.1 run driver for the two Swift lanes, which groups.json does not hold.

They run through their own Python runners, bound to the qualified plans plan-v0101-01.
The timing rules are run_groups.py's: serial, a quiet gate and a deadline per group.
`--practice` skips the gate and then moves the lane's output out of the repository's
report tree, so the timed run still starts from an empty output root.

Usage: run_swift.py OUT [--practice] [GROUP ...]     default: both, CodeQL last
       run_swift.py --contract PATH
"""
import argparse
import json
import os
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "driver"))
import run_groups as shared  # noqa: E402

REPO = shared.REPO
QUALIFICATION = HERE.relative_to(REPO).as_posix() + "/qualification"
JAVA_HOME = str(Path.home() / ".sdkman/candidates/java/21.0.8-tem")
BASE_ENV = {
    "HOME": str(Path.home()),
    "JAVA_HOME": JAVA_HOME,
    "LANG": "en_US.UTF-8",
    "PATH": JAVA_HOME + "/bin:/opt/homebrew/bin:/usr/local/bin:/usr/local/go/bin:/usr/bin:/bin:/usr/sbin:/sbin",
    "PYTHONDONTWRITEBYTECODE": "1",
    "TMPDIR": "/private/tmp",
}
GROUPS = {
    "joern-swift-common108": {
        "tool": "joern", "deadline_s": 1368,
        "script": "scripts/run-joern-common-v0101-capability.py",
        "plan": "adapters/joern/swift-common-v2/plan-v0101-01/execution-plan-qualified.json",
        "output": "reports/raw/joern-common-v2/current108-v0101-01",
        "extra": [],
    },
    "codeql-swift-common108": {
        "tool": "codeql", "deadline_s": 13840,
        "script": "scripts/run-swift-common-v0101.py",
        "plan": "adapters/codeql/swift-common-v2/plan-v0101-01/execution-plan.json",
        "output": "reports/raw/swift-common-v2/current108-v0101-01",
        "extra": ["--query-receipt", QUALIFICATION + "/codeql-swift-common108/query-check-01/receipt.json"],
    },
}


def environment(gid):
    return dict(BASE_ENV, DATAFLOWBENCH_V0101_RELEASE_EXECUTION="1", DATAFLOWBENCH_V0101_GROUP_ID=gid)


def java_digest():
    """The plans pin the analyzers, but not always the JDK the lanes run with."""
    return shared.installed_digest(["{java_home}"], {"{java_home}": JAVA_HOME})


def argv(group):
    return ["python3", group["script"], "execute", "--plan", group["plan"], "--output", group["output"], *group["extra"]]


def scored_files(root):
    """The lane outputs score_swift.py reads; the record binds them to this execution."""
    return [path for path in (root / "run.json", *sorted((root / "normal").glob("*.json"))) if path.is_file()]


def complete(root):
    """A lane that stops early still exits 0, so look at what it produced."""
    run_file = root / "run.json"
    if not run_file.is_file() or (root / "stop.json").exists():
        return False
    try:
        results = json.loads(run_file.read_text())["results"]
    except (ValueError, KeyError):  # the lane was killed while it rewrote the file
        return False
    return len(results) == 108


def run(gid, out, practice):
    group, target = GROUPS[gid], out / gid
    done = target / "done.json"
    if record := shared.finished(done, practice, argv(group)):
        return record
    produced = REPO / group["output"]
    if produced.exists():
        raise SystemExit(f"output root already exists, refusing to reuse it: {produced}")
    trees = None if practice else shared.harness_trees()
    java = None if practice else java_digest()
    shared.remove(target)
    target.mkdir(parents=True)
    env = environment(gid)
    gate = {"passed": False, "skipped": "practice run", "waited_s": 0} if practice else shared.quiet_gate()
    plan_sha256 = shared.sha256(REPO / group["plan"])
    started = time.time()
    try:
        code, timed_out, duration = shared.execute(argv(group), env, group["deadline_s"], target)
    except (SystemExit, KeyboardInterrupt):
        if produced.exists():  # keep an unrecorded attempt for inspection, out of the next run's way
            shutil.move(produced, target / "unrecorded")
        raise
    produced_sha256 = {path.relative_to(produced).as_posix(): shared.sha256(path) for path in scored_files(produced)}
    is_complete = complete(produced)
    output = group["output"]
    if practice and produced.exists():
        output = str(target / "raw")
        shutil.move(produced, output)
    record = {"group": gid, "tool": group["tool"], "argv": argv(group), "env": env,
              "plan_sha256": plan_sha256, "harness_trees": trees, "java_digest": java,
              "deadline_s": group["deadline_s"], "exit": code, "complete": is_complete, "timed_out": timed_out, "duration_s": duration,
              "started_unix": started, "practice": practice, "quiet_gate": gate, "output_root": output,
              "output_sha256": produced_sha256,
              "loadavg_after": os.getloadavg()}
    done.write_text(json.dumps(record, indent=1) + "\n")
    return record


def write_contract(path):
    trees = shared.harness_trees()
    groups = []
    for gid, group in GROUPS.items():
        plan = json.loads((REPO / group["plan"]).read_text())
        if plan.get("execution_eligible") is not True:
            raise SystemExit(f"{gid}: the plan is not execution-eligible")
        groups.append({"id": gid, "tool": group["tool"], "deadline_s": group["deadline_s"], "argv": argv(group),
                       "env": environment(gid),
                       "plan": {"path": group["plan"], "sha256": shared.sha256(REPO / group["plan"])},
                       "identity": plan["identity"], "fresh_qualification": plan["fresh_qualification"]})
    contract = {"schema": "v0101-execution-contract/v1", "profile": "v0.10.1", "addendum": "swift-01",
                "harness_commit": shared.git("rev-parse", "HEAD"), "harness_trees": trees, "java_digest": java_digest(),
                "quiet_gate": shared.GATE,
                "execution": "serial; one group at a time; deadline per group, its process tree killed on expiry",
                "groups": groups}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(contract, indent=1) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out", type=Path, nargs="?")
    parser.add_argument("groups", nargs="*")
    parser.add_argument("--practice", action="store_true")
    parser.add_argument("--contract", type=Path)
    args = parser.parse_intermixed_args()  # so options may come between OUT and the groups
    if args.contract:
        return write_contract(args.contract)
    if not args.out:
        parser.error("OUT or --contract is required")
    unknown = sorted(set(args.groups) - set(GROUPS))
    if unknown:
        parser.error("unknown groups: " + ", ".join(unknown))
    shared.stop_on_signals()
    args.out = args.out.resolve()
    failed = False
    for gid in args.groups or GROUPS:
        record = run(gid, args.out, args.practice)
        print(gid, "exit", record["exit"], "complete", record["complete"], "timed_out", record["timed_out"], record["duration_s"], flush=True)
        failed |= record["exit"] != 0 or record["timed_out"] or not record["complete"]
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Promote a qualification-pending v0.10.0 Swift plan once its fresh receipt replays.

Keeps the pending plan's exact bytes (under `pre-promotion/` for an in-place
CodeQL promotion; the Joern capability lane keeps its pending file and writes a
separate qualified plan), then sets only
`fresh_qualification`, `status`, `execution_eligible` and, for Joern,
`diagnostic_execution_eligible`. Those fields are
outside the qualification projection, so the receipt still binds the plan.
The engine's own validator must accept the promoted plan, or the promotion is
rolled back.

Usage: promote_plan.py codeql|joern RECEIPT_PATH
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "scripts"))
HERE = Path(__file__).resolve().parent
# engine -> (pending plan, promoted plan). CodeQL promotes in place; the Joern
# capability lane keeps the pending plan and writes a separate qualified plan.
PLANS = {
    "codeql": ("adapters/codeql/swift-common-v2/plan-v0100-01/execution-plan.json",
               "adapters/codeql/swift-common-v2/plan-v0100-01/execution-plan.json"),
    "joern": ("adapters/joern/swift-common-v2/plan-v0100-02/qualification-pending-plan-01.json",
              "adapters/joern/swift-common-v2/plan-v0100-02/execution-plan-qualified.json"),
}


def validate(engine: str, plan_path: str) -> None:
    if engine == "codeql":
        import swift_normal_runner_v0100 as runner
    else:
        import joern_normal_runner_v0100_capability as runner
    runner.validate_plan(ROOT, plan_path)


def main() -> int:
    engine, receipt = sys.argv[1], sys.argv[2]
    pending_path, plan_path = PLANS[engine]
    pending_file = ROOT / pending_path
    plan_file = ROOT / plan_path
    in_place = pending_path == plan_path
    raw = pending_file.read_bytes()
    if not in_place and plan_file.exists():
        raise SystemExit("refusing to overwrite " + plan_path)
    plan = json.loads(raw)
    if plan.get("status") != "qualification-pending" or "fresh_qualification" in plan:
        raise SystemExit("only a qualification-pending plan can be promoted")
    keep = HERE / "pre-promotion" / (engine + "-execution-plan.json")
    if in_place:
        if keep.exists():
            raise SystemExit("refusing to overwrite " + str(keep))
        keep.parent.mkdir(parents=True, exist_ok=True)
        keep.write_bytes(raw)
    receipt_file = ROOT / receipt
    plan["fresh_qualification"] = {"path": receipt, "sha256": hashlib.sha256(receipt_file.read_bytes()).hexdigest()}
    plan["status"] = "execution-eligible"
    plan["execution_eligible"] = True
    if engine == "joern":
        # As in v0.9.2: the diagnostic admission authorizes bounded execution while
        # strict model qualification stays false.
        plan["diagnostic_execution_eligible"] = True
    plan_file.write_text(json.dumps(plan, indent=2, sort_keys=True) + "\n")
    try:
        validate(engine, plan_path)
    except Exception:
        if in_place:
            plan_file.write_bytes(raw)
            keep.unlink()
        else:
            plan_file.unlink()
        raise
    print(json.dumps({"plan": plan_path, "sha256": hashlib.sha256(plan_file.read_bytes()).hexdigest(),
                      "pending": pending_path if not in_place else keep.relative_to(ROOT).as_posix(), "fresh_qualification": plan["fresh_qualification"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

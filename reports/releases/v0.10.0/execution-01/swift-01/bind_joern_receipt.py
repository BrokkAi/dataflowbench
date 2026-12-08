#!/usr/bin/env python3
"""Write the Joern v0.10.0 qualification receipt around a replayed admission review.

Same envelope as v0.9.2's `control-attempt-04/qualification-receipt-02.json`:
the strict control assessment stays `incomplete`, and the diagnostic review
supplies the bounded `measurement-with-known-limits` eligibility. The plan's
own validator replays both before accepting the receipt.

Usage: bind_joern_receipt.py   (fixed paths; refuses to overwrite)
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "scripts"))

import v0100_qualification as qualification  # noqa: E402

QUAL = Path(__file__).resolve().parent.relative_to(ROOT).as_posix() + "/qualification/joern-swift-common108"
PLAN = "adapters/joern/swift-common-v2/plan-v0100-02/qualification-pending-plan-01.json"
RUN = QUAL + "/control-attempt-03/run.json"
REVIEW = QUAL + "/control-attempt-03-diagnostic-admission-review.json"
RECEIPT = QUAL + "/control-attempt-03/qualification-receipt.json"


def ref(relative: str) -> dict:
    return {"path": relative, "sha256": hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()}


def main() -> int:
    plan = json.loads((ROOT / PLAN).read_text())
    run = json.loads((ROOT / RUN).read_text())
    review = json.loads((ROOT / REVIEW).read_text())
    if review.get("status") != "measurement-with-known-limits" or review.get("diagnostic_execution_eligible") is not True:
        raise SystemExit("the admission review does not authorize diagnostic execution")
    assessment = run["assessment"]
    receipt = {
        "schema": "analyzer-qualification-receipt/v0100",
        "status": "measurement-with-known-limits",
        "execution_eligible": True,
        "diagnostic_execution_eligible": True,
        "full_model_qualification": False,
        "scored_activation": False,
        "group_id": plan["release_group_id"],
        "groups": [plan["release_group_id"]],
        "population_sha256": plan["population_sha256"],
        "fixture_revision": plan["fixture_revision"],
        "identity": plan["identity"],
        "identity_components": qualification.expected_identity_components(plan),
        "execution_plan_projection_sha256": qualification.plan_projection_sha256(plan),
        "control_run": ref(RUN),
        "diagnostic_admission_review": ref(REVIEW),
        "dimensions": {
            "common108_controls": {
                "case_count": 6,
                "case_arm_count": 12,
                "phase_invocation_count": run["phase_invocation_count"],
                "control_run": ref(RUN),
                "status": "measurement-with-known-limits",
                "full_model_qualification": False,
                "strict_assessment": assessment,
            },
            "joern_diagnostic_admission": ref(REVIEW),
        },
    }
    out = ROOT / RECEIPT
    if out.exists():
        raise SystemExit("refusing to overwrite " + RECEIPT)
    out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps(ref(RECEIPT)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

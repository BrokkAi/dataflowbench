#!/usr/bin/env python3
"""Verify, and optionally restore, the full v0.10.1 run output.

The commands and checks are v0.10.0's (`v0100_run_evidence.py`), pointed at the v0.10.1 bundle and
the two execution-01 host evidence manifests.
"""
import v0100_run_evidence as run_evidence

run_evidence.__doc__ = __doc__
run_evidence.BUNDLE = "evidence-delivery/v0.10.1-run-evidence-01/detail"
run_evidence.EXECUTION = "reports/releases/v0.10.1/execution-01"
run_evidence.SCOPE = "execution-state/v0101"
run_evidence.MANIFESTS = {"": "timed-01/", "swift-01": "swift-01/"}

if __name__ == "__main__":
    run_evidence.main()

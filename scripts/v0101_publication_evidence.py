#!/usr/bin/env python3
"""Prepare, restore and verify the v0.10.1 publication inputs.

The steps are v0.10.0's (`v0100_publication_evidence.py`), pointed at the v0.10.1 run. v0.10.1 has
no replacement layers: the main groups and the Swift lanes each ran once. For `prepare`,
`--worktrees` is the directory that holds this checkout's run output (the repository root).
"""
import v0100_publication_evidence as publication
from joern_normal_reports_v0101_capability import configuration_hash

RELEASE = {
    "EXECUTION": "reports/releases/v0.10.1/execution-01",
    "SCOPE": "reports/releases/v0.10.1/publication-v1",
    "CAPTURE": "reports/releases/v0.10.1/publication-v1/capture",
    "BUNDLE": "evidence-delivery/v0.10.1-publication-01/detail",
    "SITE_EVIDENCE": "docs/public/evidence/v0-10-1",
    "SCHEMA": "dataflowbench-v0.10.1-publication-evidence/v1",
    "JOERN_PLAN": "adapters/joern/swift-common-v2/plan-v0101-01/execution-plan-qualified.json",
    "LAYERS": {"": ("{group}/", "execution-state/v0101/timed-01"), "swift-01/": ("", ".")},
    "configuration_hash": configuration_hash,
}


def use_release() -> None:
    """Point the shared steps at v0.10.1. Each command runs in its own process, so nothing is restored."""
    for name, value in RELEASE.items():
        if not hasattr(publication, name):
            raise SystemExit(f"v0100_publication_evidence.py no longer has {name}")
        setattr(publication, name, value)


if __name__ == "__main__":
    use_release()
    publication.main()

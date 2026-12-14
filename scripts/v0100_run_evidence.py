#!/usr/bin/env python3
"""Verify, and optionally restore, the full v0.10.0 run output.

`verify` checks the Git LFS bundle itself, then proves that it holds every file pinned by the
execution-01 host evidence manifests, with the digest recorded when the runs were committed.
`--restore DIR` also writes the files to a new directory. No analyzer runs here.
"""
from __future__ import annotations

import argparse
import gzip
import json
from pathlib import Path

import evidence_bundle

BUNDLE = "evidence-delivery/v0.10.0-run-evidence-01/detail"
EXECUTION = "reports/releases/v0.10.0/execution-01"
SCOPE = "execution-state/v0100"
# Manifest directory -> where its keys start inside the bundle.
MANIFESTS = {"": "", "flowdroid-gap-01": "", "closure-entry-01": "", "bifrost-0160-01": "", "swift-01": "swift-01/"}


def verify(root: Path, restore: Path | None = None) -> dict:
    result = evidence_bundle.check(root / BUNDLE, restore)
    with gzip.open(root / BUNDLE / "files.jsonl.gz", "rt", encoding="utf-8") as stream:
        stored = {record["path"]: record["sha256"] for record in map(json.loads, stream)}
    pinned = 0
    for directory, prefix in MANIFESTS.items():
        manifest = json.loads((root / EXECUTION / directory / "host-evidence-manifest.json").read_text(encoding="utf-8"))
        for path, sha256 in manifest["files"].items():
            if stored.get(f"{SCOPE}/{prefix}{path}") != sha256:
                raise SystemExit(f"missing or changed pinned file: {prefix}{path}")
        pinned += len(manifest["files"])
    return {"pinned_files": pinned, **result}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("verify",))
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--restore", type=Path, help="new directory to restore the files into")
    args = parser.parse_args()
    print(json.dumps(verify(args.root, args.restore), sort_keys=True))


if __name__ == "__main__":
    main()

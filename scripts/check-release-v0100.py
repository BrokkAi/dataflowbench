#!/usr/bin/env python3
"""Check the committed v0.10.0 freeze and its generated results in a throwaway clone.

A release freeze only validates where its tag exists. Until v0.10.0 is tagged, this adds the tag
inside the clone, so the freeze can be checked before release. It never changes this checkout or
pushes anything. Once the real tag exists, the freeze and results must match it exactly.
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = "evidence-delivery/v0.10.0-publication-01/detail"
TAG = "v0.10.0"
PUBLICATION = "scripts/v0100_publication_evidence.py"


def run(clone: Path, *command: str) -> str:
    return subprocess.run(command, cwd=clone, check=True, text=True, stdout=subprocess.PIPE).stdout


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--binary", type=Path, required=True)
    binary = str(parser.parse_args().binary.resolve())
    with tempfile.TemporaryDirectory() as directory:
        clone = Path(directory) / "clone"
        # The clone keeps Git LFS pointers; the one bundle it needs is read from this checkout.
        run(ROOT, "git", "-c", "filter.lfs.smudge=", "-c", "filter.lfs.process=", "-c", "filter.lfs.required=false",
            "clone", "--quiet", "--shared", str(ROOT), str(clone))
        if run(clone, "git", "tag", "--list", TAG).strip():
            # A released freeze is immutable, so the tag must hold exactly what is checked here.
            changed = run(clone, "git", "diff", "--name-only", TAG, "HEAD", "--", "reports/freeze.json", "results")
            if changed:
                raise SystemExit(f"these files differ from the released {TAG} tag:\n{changed}")
        else:
            run(clone, "git", "tag", TAG)
        run(clone, sys.executable, "-B", PUBLICATION, "hydrate",
            "--bundle", str(ROOT / BUNDLE))
        run(clone, binary, "validate-freeze")
        run(clone, binary, "generate-results", "--output-directory", "results", "--check")
    print(f"{TAG} freeze and generated results are valid")


if __name__ == "__main__":
    main()

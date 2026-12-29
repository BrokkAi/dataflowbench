#!/usr/bin/env python3
"""Check the committed v0.10.1 freeze and its generated results in a throwaway clone.

The check is v0.10.0's (`check-release-v0100.py`), pointed at the v0.10.1 tag and publication inputs.
"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("check_release", Path(__file__).with_name("check-release-v0100.py"))
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)
check.TAG = "v0.10.1"
check.BUNDLE = "evidence-delivery/v0.10.1-publication-01/detail"
check.PUBLICATION = "scripts/v0101_publication_evidence.py"

if __name__ == "__main__":
    check.main()

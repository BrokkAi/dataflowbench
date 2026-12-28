#!/usr/bin/env python3
"""Compare a run_groups.py output with the published v0.10.0 rows, case by case.

Usage: compare_groups.py OUT [GROUP ...]     exits 1 if a group failed, timed out or lost a row
"""
import json
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[5]
PUBLISHED = REPO / "reports/releases/v0.10.0/execution-01"
# v0.10.0's addenda replace the base rows, latest first.
LAYERS = ("bifrost-0160-01", "closure-entry-01", "flowdroid-gap-01", ".")


def published(group):
    for layer in LAYERS:
        path = PUBLISHED / layer / "groups" / group / "report.json"
        if path.exists():
            return json.loads(path.read_text())
    raise SystemExit(f"no published v0.10.0 report for {group}")


def rows(report):
    return {row["case_id"]: row for row in report["results"]}


def verdict(case, outcome):
    expected = {"positive": "reached", "negative": "not-reached"}.get(case.rsplit("-", 1)[-1])
    if outcome not in ("reached", "not-reached") or expected is None:
        return outcome
    return "right" if outcome == expected else "wrong"


def compare(group, folder):
    """Print one group's differences and return whether the run itself is sound."""
    done = json.loads((folder / "done.json").read_text())
    path = folder / "reports" / f"{group}.json"
    if done["exit"] != 0 or done["timed_out"] or not path.exists():
        print(f"{group}: FAILED exit={done['exit']} timed_out={done['timed_out']} report={path.exists()}")
        return False
    report = json.loads(path.read_text())
    old, new = rows(published(group)), rows(report)
    changed = [case for case in sorted(set(old) & set(new)) if old[case]["outcome"] != new[case]["outcome"]]
    missing, added = sorted(set(old) - set(new)), sorted(set(new) - set(old))
    print(f"{group}: {report['tool_version']}, {len(new)} rows, {len(changed)} changed,"
          f" {dict(Counter(verdict(case, row['outcome']) for case, row in new.items()))}")
    for case in changed:
        note = (new[case].get("diagnostics") or [""])[0][:140]
        print(f"   {case}: {verdict(case, old[case]['outcome'])} -> {verdict(case, new[case]['outcome'])}  {note}")
    for label, cases in (("MISSING", missing), ("ADDED", added)):
        for case in cases:
            print(f"   {label} {case}")
    return not missing and not added


def main():
    out = Path(sys.argv[1])
    groups = sys.argv[2:] or sorted(path.parent.name for path in out.glob("*/done.json"))
    if not groups:
        raise SystemExit(f"no finished groups under {out}")
    return int(not all([compare(group, out / group) for group in groups]))


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Compare a run_groups.py output with the published v0.10.0 rows, case by case.

Usage: compare_groups.py OUT [GROUP ...]     exits 1 if a group failed, timed out or lost a row,
                                        or, without GROUP, if a timed run is unfinished

A timed group must also match contract.json: same harness, binary, tools and terms, with the quiet gate passed
and the report as the run left it.
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[5]
CONTRACT = Path(__file__).resolve().parents[1] / "contract.json"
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
    found = {row["case_id"]: row for row in report["results"]}
    if len(found) != len(report["results"]):
        raise SystemExit(f"{report['tool']} {report['tool_version']}: a case has more than one row")
    return found


def verdict(case, outcome):
    expected = {"positive": "reached", "negative": "not-reached"}.get(case.rsplit("-", 1)[-1])
    if outcome not in ("reached", "not-reached") or expected is None:
        return outcome
    return "right" if outcome == expected else "wrong"


def contract_breaches(group, done, report):
    """Name what a timed group breaks of its contract or its own record. A practice run has no contract."""
    if done["practice"]:
        return []
    if not CONTRACT.exists():
        return ["no contract.json"]
    contract = json.loads(CONTRACT.read_text())
    terms = {row["id"]: row for row in contract["groups"]}.get(group)
    breaches = [key for key in ("harness_trees", "harness_binary_sha256") if done.get(key) != contract[key]]
    if not done.get("tool_digest") or done["tool_digest"] != contract["tools"].get(done["tool"]):
        breaches.append("tool files")
    if terms is None or done.get("contract_terms") != terms:
        breaches.append("terms")
    if not done["quiet_gate"]["passed"]:
        breaches.append("quiet gate")
    if done.get("report_sha256") != hashlib.sha256(report.read_bytes()).hexdigest():
        breaches.append("report changed after the run")
    return breaches


def compare(group, folder):
    """Print one group's differences and return whether the run itself is sound."""
    done = json.loads((folder / "done.json").read_text())
    path = folder / "reports" / f"{group}.json"
    if done["exit"] != 0 or done["timed_out"] or not path.exists():
        print(f"{group}: FAILED exit={done['exit']} timed_out={done['timed_out']} report={path.exists()}")
        return False
    if breaches := contract_breaches(group, done, path):
        print(f"{group}: NOT UNDER CONTRACT: {', '.join(breaches)}")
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


def unfinished_groups(out, groups):
    """List contract groups without a timed record, so a partial timed run does not look complete."""
    timed = [group for group in groups if not json.loads((out / group / "done.json").read_text())["practice"]]
    if not timed or not CONTRACT.exists():
        return []
    return [row["id"] for row in json.loads(CONTRACT.read_text())["groups"] if row["id"] not in timed]


def main():
    out = Path(sys.argv[1])
    groups = sys.argv[2:] or sorted(path.parent.name for path in out.glob("*/done.json"))
    if not groups:
        raise SystemExit(f"no finished groups under {out}")
    unfinished = [] if sys.argv[2:] else unfinished_groups(out, groups)
    if unfinished:
        print(f"NOT FINISHED ({len(unfinished)}): {', '.join(unfinished)}")
    return int(not all([compare(group, out / group) for group in groups]) or bool(unfinished))


if __name__ == "__main__":
    sys.exit(main())

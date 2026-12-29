#!/usr/bin/env python3
"""Score the swift-01 addendum and write its committed evidence.

Usage: score_swift.py DRIVER_OUT

DRIVER_OUT is the run_swift.py output root (one directory per group with
done.json). For each group this writes, under swift-01/:

  groups/<group>/run.json     the driver's done.json (argv, env, gate, exit)
  groups/<group>/report.json  the runner's normal reports merged into one
  summary.json                contract scoring plus a raw-outcome diagnostic
  host-evidence-manifest.json sha256 of every host file the summary rests on

Contract scoring (docs/scoring.md) counts only published outcomes. Both Swift
lanes publish with scored_activation false, as in v0.9.2, so every row is
inconclusive or unsupported and contract scoring decides nothing. The
raw-outcome diagnostic reads each case's raw analyzer outcome against the
case polarity. It is not a score: these lanes are not qualified for scored
activation, and the diagnostic must not be read as TPR/FPR.
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
GROUPS = {
    "joern-swift-common108": "reports/raw/joern-common-v2/current108-v0101-01",
    "codeql-swift-common108": "reports/raw/swift-common-v2/current108-v0101-01",
}
DECIDED = ("TP", "FP", "FN", "TN")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def polarity(case_id: str) -> str:
    tail = case_id.rsplit("-", 1)[-1]
    if tail not in ("positive", "negative"):
        raise SystemExit("case without polarity suffix: " + case_id)
    return tail


def verdict(case_id: str, outcome: str) -> str:
    pos = polarity(case_id) == "positive"
    if outcome == "reached":
        return "TP" if pos else "FP"
    if outcome == "not-reached":
        return "FN" if pos else "TN"
    return outcome


def tally(pairs) -> dict:
    counts = Counter(verdict(case_id, outcome) for case_id, outcome in pairs)
    decided = sum(counts[k] for k in DECIDED)
    total = sum(counts.values())
    return {"counts": dict(sorted(counts.items())), "decided": decided, "rows": total,
            "coverage": decided / total if total else None}


def merged_report(raw_root: Path) -> dict:
    parts = sorted((raw_root / "normal").glob("report-*.json"),
                   key=lambda p: int(p.stem.split("-")[1]))
    if not parts:
        raise SystemExit("no normal reports under " + str(raw_root))
    reports = [json.loads(p.read_text()) for p in parts]
    head = {k: v for k, v in reports[0].items() if k != "results"}
    for other in reports[1:]:
        if {k: v for k, v in other.items() if k != "results"} != head:
            raise SystemExit("report partitions disagree on metadata under " + str(raw_root))
    results = [row for r in reports for row in r["results"]]
    ids = [row["case_id"] for row in results]
    if len(ids) != 108 or len(set(ids)) != 108:
        raise SystemExit("expected 108 distinct cases under %s, found %d" % (raw_root, len(set(ids))))
    return {**head, "partitions": [p.relative_to(ROOT).as_posix() for p in parts],
            "results": sorted(results, key=lambda row: row["case_id"])}


def raw_outcomes(raw_root: Path) -> list:
    audit = json.loads((raw_root / "normal" / "audit.json").read_text())
    return [(row["case_id"], row["raw_outcome"]) for row in audit["results"]]


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    driver_out = Path(sys.argv[1]).resolve()
    terms_file = json.loads((HERE / "contract.json").read_text())
    contract = {row["id"]: row for row in terms_file["groups"]}
    summary = {"contract": (HERE / "contract.json").relative_to(ROOT).as_posix(),
               "contract_sha256": sha(HERE / "contract.json"), "groups": {}}
    manifest = {}
    for group, raw_rel in GROUPS.items():
        done_path = driver_out / group / "done.json"
        done = json.loads(done_path.read_text())
        if done["exit"] != 0 or done["timed_out"] or not done["complete"]:
            raise SystemExit(group + " did not complete: " + json.dumps(done["exit"]))
        if done["practice"] or not done["quiet_gate"]["passed"]:
            raise SystemExit(group + " was not a timed run")
        terms = contract[group]
        if ((done["argv"], done["env"], done["deadline_s"], done["plan_sha256"])
                != (terms["argv"], terms["env"], terms["deadline_s"], terms["plan"]["sha256"])):
            raise SystemExit(group + " did not run under this contract")
        if done["harness_trees"] != terms_file["harness_trees"]:
            raise SystemExit(group + " ran on a harness that differs from the contract's")
        if done["java_digest"] != terms_file["java_digest"]:
            raise SystemExit(group + " ran on a JDK that differs from the contract's")
        raw_root = ROOT / raw_rel
        if not done["output_sha256"] or any(not (raw_root / name).is_file() or sha(raw_root / name) != digest
                                            for name, digest in done["output_sha256"].items()):
            raise SystemExit(group + ": the raw output is not the one this driver record describes")
        if (raw_root / "stop.json").exists():
            raise SystemExit(group + " stopped early: " + (raw_root / "stop.json").read_text())
        report = merged_report(raw_root)
        out = HERE / "groups" / group
        out.mkdir(parents=True, exist_ok=True)
        (out / "run.json").write_text(json.dumps(done, indent=1) + "\n")
        (out / "report.json").write_text(json.dumps(report, indent=1) + "\n")
        published = [(row["case_id"], row["outcome"]) for row in report["results"]]
        raw = raw_outcomes(raw_root)
        summary["groups"][group] = {
            "tool": report["tool"], "tool_version": report["tool_version"],
            "tool_build_identity": report["tool_build_identity"],
            "scored_activation": report.get("scored_activation"),
            "wall_s": done["duration_s"], "quiet_gate_waited_s": done["quiet_gate"]["waited_s"],
            "contract_scoring": tally(published),
            "raw_outcome_diagnostic_not_a_score": tally(raw),
        }
        for path in [done_path, raw_root / "run.json", raw_root / "normal" / "audit.json",
                     *sorted((raw_root / "normal").glob("report-*.json"))]:
            key = path.relative_to(driver_out).as_posix() if path.is_relative_to(driver_out) \
                else path.relative_to(ROOT).as_posix()
            manifest[key] = sha(path)
    (HERE / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    (HERE / "host-evidence-manifest.json").write_text(json.dumps({"files": manifest}, indent=1) + "\n")
    print(json.dumps({g: {k: v for k, v in s.items() if k in ("contract_scoring", "raw_outcome_diagnostic_not_a_score")}
                      for g, s in summary["groups"].items()}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

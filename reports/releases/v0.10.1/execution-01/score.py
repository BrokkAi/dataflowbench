#!/usr/bin/env python3
"""Score the timed v0.10.1 main groups against the published v0.10.0 rows and write the committed evidence.

Usage: score.py DRIVER_OUT            write groups/, progress.jsonl, summary.json, host-evidence-manifest.json
       score.py --tables              print the Markdown tables from summary.json
       score.py --check-v0100         recompute v0.10.0's roll-up and compare it with its own summary.json

Scoring follows docs/scoring.md: TPR and FPR per template over decided rows, averaged over the templates of each
semantic dimension, then over dimensions. inconclusive, unsupported and runner-error are never verdicts.
Every group must match contract.json (driver/compare_groups.py decides), and all 82 must be there.
"""
import hashlib
import json
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "driver"))
import compare_groups  # noqa: E402

REPO = compare_groups.REPO
OLD = compare_groups.PUBLISHED
TEMPLATES = json.loads((OLD / "driver/case_templates.json").read_text())
GAP = {case["id"] for case in json.loads((REPO / "populations/precision-gaps-v1.json").read_text())["cases"]}
DECIDED = ("TP", "FP", "FN", "TN")
# Seconds each group spent on battery, from the macOS power log.
POWER = HERE / "power-interruptions.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verdict(case, outcome):
    positive = case.endswith("-positive")
    if not positive and not case.endswith("-negative"):
        return outcome  # smoke cases without a polarity
    return {"reached": "TP" if positive else "FP", "not-reached": "FN" if positive else "TN"}.get(outcome, outcome)


def tally(cases):
    return dict(sorted(Counter(verdict(case, outcome) for case, outcome in cases).items()))


def contract_scoring(cases):
    counts, dimensions = defaultdict(Counter), {}
    for case, outcome in cases:
        meta = TEMPLATES[case]
        counts[meta["template"]][verdict(case, outcome)] += 1
        dimensions.setdefault(meta["template"], set()).update(meta["dims"])

    def macro(hit, miss):
        by_dimension = defaultdict(list)
        for template, row in counts.items():
            if row[hit] + row[miss]:
                for dimension in dimensions[template]:
                    by_dimension[dimension].append(row[hit] / (row[hit] + row[miss]))
        means = [sum(rates) / len(rates) for rates in by_dimension.values()]
        return sum(means) / len(means) if means else None

    raw = tally(cases)
    return {"macro_tpr": macro("TP", "FN"), "macro_fpr": macro("FP", "TN"), "rows": len(cases), "raw": raw,
            "coverage": sum(raw.get(key, 0) for key in DECIDED) / len(cases) if cases else None}


def parts(cases):
    """Split a kernel's rows as v0.10.0 did: precision-gap cases, and core-tier cases."""
    core = [row for row in cases if row[0] not in GAP and TEMPLATES.get(row[0], {}).get("tier") == "core"]
    return core, [row for row in cases if row[0] in GAP]


def rollup(reports):
    """Pool each analyzer's kernel groups. reports: {group: [(case, outcome)]}"""
    pooled = defaultdict(lambda: ([], [], []))
    for group, cases in reports.items():
        if group.endswith("-kernel"):
            groups, core, gap = pooled[group.split("-")[0]]
            groups.append(group)
            for target, rows in zip((core, gap), parts(cases)):
                target.extend(rows)
    return {tool: {"groups": len(groups), "core": contract_scoring(core), "gap": contract_scoring(gap)}
            for tool, (groups, core, gap) in sorted(pooled.items())}


def outcomes(report):
    return [(row["case_id"], row["outcome"]) for row in report["results"]]


def published_wall(group):
    for layer in compare_groups.LAYERS:
        path = OLD / layer / "groups" / group / "run.json"
        if path.exists():
            return json.loads(path.read_text())["duration_s"]
    raise SystemExit(f"no published v0.10.0 run record for {group}")


def score(out):
    ids = [row["id"] for row in json.loads(compare_groups.CONTRACT.read_text())["groups"]]
    roster = [row["id"] for row in json.loads((HERE / "driver/groups.json").read_text())]
    if sorted(ids) != sorted(roster):
        raise SystemExit(f"not scored: the contract does not cover the full roster: {sorted(set(ids) ^ set(roster))}")
    unfinished = [group for group in ids if not (out / group / "done.json").exists()]
    if unfinished or not all([compare_groups.compare(group, out / group) for group in ids]):
        raise SystemExit(f"not scored: a group is unsound or missing {unfinished}")
    battery = json.loads(POWER.read_text())["groups"]
    groups, now, before, manifest = {}, {}, {}, {}
    for group in ids:
        done_path, report_path = out / group / "done.json", out / group / "reports" / f"{group}.json"
        done, report = json.loads(done_path.read_text()), json.loads(report_path.read_text())
        if done["practice"]:
            raise SystemExit(f"{group} is a practice run")
        target = HERE / "groups" / group
        target.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(done_path, target / "run.json")
        shutil.copyfile(report_path, target / "report.json")
        old = compare_groups.published(group)
        now[group], before[group] = outcomes(report), outcomes(old)
        was = dict(before[group])
        durations = [row["duration_ms"] for row in report["results"]
                     if row.get("duration_ms") is not None and row["outcome"] != "unsupported"]
        groups[group] = {
            "tool": done["tool"], "tool_version": report["tool_version"], "v0100_tool_version": old["tool_version"],
            "rows": len(now[group]), "counts": tally(now[group]), "v0100_counts": tally(before[group]),
            "changed": [[case, was[case], outcome] for case, outcome in sorted(now[group]) if was[case] != outcome],
            "core": contract_scoring(parts(now[group])[0]) if group.endswith("-kernel") else None,
            "wall_s": done["duration_s"], "v0100_wall_s": published_wall(group),
            "battery_s": battery.get(group, {}).get("battery_s", 0), "case_ms_sum": sum(durations),
            "report_sha256": sha(report_path)}
        for path in sorted((out / group).rglob("*")):
            if path.is_file():
                manifest[path.relative_to(out).as_posix()] = sha(path)
    summary = {"schema": "dfb-v0101-execution-01-summary/v1", "profile": "v0.10.1", "run": "execution-01",
               "contract": compare_groups.CONTRACT.relative_to(REPO).as_posix(),
               "contract_sha256": sha(compare_groups.CONTRACT),
               "kernel_rollup": rollup(now), "v0100_kernel_rollup": rollup(before), "groups": groups}
    shutil.copyfile(out / "progress.jsonl", HERE / "progress.jsonl")
    (HERE / "summary.json").write_text(json.dumps(summary, indent=1, sort_keys=True) + "\n")
    (HERE / "host-evidence-manifest.json").write_text(json.dumps({"files": manifest}, indent=1) + "\n")


def check_v0100():
    """The same code must give v0.10.0's published base roll-up when fed its reports."""
    theirs = json.loads((OLD / "summary.json").read_text())["kernel_rollup"]
    reports = {path.parent.name: outcomes(json.loads(path.read_text()))
               for path in (OLD / "groups").glob("*/report.json")}
    ours = rollup(reports)
    bad = [(tool, part, key) for tool in theirs for part in ("core", "gap")
           for key in ("macro_tpr", "macro_fpr", "coverage")
           if abs((ours[tool][part][key] or 0) - (theirs[tool][part][key] or 0)) > 1e-9]
    if bad or set(ours) != set(theirs):
        raise SystemExit(f"differs from v0.10.0's summary: {bad}")
    print(f"matches v0.10.0's roll-up for {len(ours)} analyzers")


def cell(value, digits=3):
    return "—" if value is None else f"{value:.{digits}f}"


def moved(new, old, digits=3):
    now, was = cell(new, digits), cell(old, digits)
    return now if now == was else f"**{now}** (was {was})"


def tables():
    summary = json.loads((HERE / "summary.json").read_text())
    print("| Analyzer | Groups | Core macro TPR | Core macro FPR | Core coverage | Gap macro TPR | Gap macro FPR | Gap coverage |")
    print("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for tool, new in summary["kernel_rollup"].items():
        old = summary["v0100_kernel_rollup"][tool]
        print(f"| {tool} | {new['groups']} | " + " | ".join(
            moved(new[part][key], old[part][key], 3 if key != "coverage" else 2)
            for part in ("core", "gap") for key in ("macro_tpr", "macro_fpr", "coverage")) + " |")
    print("\n| Group | Version | Rows | TP | FP | FN | TN | Inconclusive | Unsupported | Changed | Wall s | v0.10.0 wall s |")
    print("| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for group, row in sorted(summary["groups"].items()):
        counts = " | ".join(str(row["counts"].get(key, 0)) for key in (*DECIDED, "inconclusive", "unsupported"))
        mark = " †" if row["battery_s"] else ""
        print(f"| {group} | {row['tool_version']} | {row['rows']} | {counts} | {len(row['changed'])} |"
              f" {row['wall_s']:.0f}{mark} | {row['v0100_wall_s']:.0f} |")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    {"--tables": tables, "--check-v0100": check_v0100}.get(sys.argv[1], lambda: score(Path(sys.argv[1])))()

#!/usr/bin/env python3
"""Decide the 44 captured Bifrost 0.17.4 controls. Written before the capture.

Every control must match the expectation it was designed with:
- 44 invocations complete with exit 0 and the pinned identity; the built-in catalog is empty and
  the native scan reports that no rules were evaluated.
- each of the 39 policy and sanitizer reports is schema 35, has the 0.15.1 capture's policy hash,
  the designed finding count, only proven and complete findings, and nothing truncated.
- a report is complete. Only the three JavaScript controls that were inconclusive in every earlier
  qualification may stay inconclusive, with the same reason and scope.
- a control that leaves an endpoint unbound reports a zero endpoint count; every other control
  compiles at least one source and one sink.

Usage: check_controls.py ATTEMPT_DIR [--write]
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
BASELINE = ROOT / "reports/releases/v0.9.2/qualification/bifrost-v0151-01/controls-attempt-01"
VERSION_LINE = "bifrost 0.17.4"
BUILD_IDENTITY = "747382f2fe1d435ecf3aa337b9944b0a904f7c8a"
REPORT_SCHEMA = 35
KNOWN_PARTIAL = {
    "policy-javascript-declared-source-positive-with",
    "policy-javascript-declared-sink-positive-with",
    "policy-javascript-declared-sink-negative-with",
}
OTHER = {"identity-version", "identity-build", "catalog-scan-list-builtin-policies",
         "catalog-list-policies", "native-python-source-sink-positive"}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def roster():
    """Return each report's expected finding count and the endpoint each control leaves unbound."""
    expected, unbound = {}, {}
    for language in ("java", "javascript", "python"):
        for role in ("source", "sink"):
            for polarity in ("positive", "negative"):
                for variant in ("with", "without"):
                    name = f"policy-{language}-declared-{role}-{polarity}-{variant}"
                    expected[name] = int(polarity == "positive" and variant == "with")
                    if variant == "without" or (role == "source" and polarity == "negative"):
                        unbound[name] = f"compiled_{role}_endpoints"
        for case, count in (("kill-positive-with", 1), ("kill-negative-with", 0), ("kill-negative-without", 1),
                            ("selectivity-positive-with", 1), ("selectivity-negative-with", 0)):
            expected[f"sanitizer-{language}-sanitizer-{case}"] = count
    return expected, unbound


def endpoints(run):
    return {m["name"].split(".")[-1]: m["value"] for m in run["work"]["metrics"]
            if m["name"] in ("taint.compiled_source_endpoints", "taint.compiled_sink_endpoints")}


def check_report(name, count, unbound, attempt):
    """Return the control's row and the list of expectations it failed."""
    path = attempt / "reports" / f"{name}.json"
    report, old = load(path), load(BASELINE / "reports" / f"{name}.json")
    run, old_run = report["runs"][0], old["runs"][0]
    ends, completion = endpoints(run), run["completion"]
    partial_ok = name in KNOWN_PARTIAL and all(
        completion.get(key) == old_run["completion"].get(key) for key in ("type", "reasons", "scope"))
    checks = {
        "one rule and one run": len(report["runs"]) == len(report["rules"]) == 1,
        "report schema": report["schema_version"] == REPORT_SCHEMA,
        "policy hash equals 0.15.1's": run["policy_hash"] == old_run["policy_hash"] == report["rules"][0]["policy_hash"],
        "finding count": len(run["findings"]) == count,
        "findings proven and complete": all(
            f["proof"]["state"] == "proven" and f["completeness"]["type"] == "complete" and
            f["certainty"]["type"] == "definite" and f["evidence"]["type"] == "taint" for f in run["findings"]),
        "completion": completion == {"type": "complete"} or partial_ok,
        "nothing truncated": not (report["diagnostics_truncated"] or run["diagnostics_truncated"] or
                                  run["obligations_truncated"]),
        "endpoints": len(ends) == 2 and all((value == 0) == (key == unbound.get(name)) for key, value in ends.items()),
    }
    row = {"id": name, "findings": len(run["findings"]), "completion": completion["type"], "endpoints": ends,
           "completion_0151": old_run["completion"]["type"], "findings_0151": len(old_run["findings"]),
           "report_sha256": sha256(path)}
    return row, [check for check, passed in checks.items() if not passed]


def check_capture(attempt):
    """Check the parts of the capture that are not policy reports."""
    expected, _ = roster()
    commands = [json.loads(line) for line in (attempt / "commands.jsonl").read_text(encoding="utf-8").splitlines()]
    artifacts = load(attempt / "artifact-hashes.json")["files"]
    stdout = lambda name: (attempt / "stdout" / f"{name}.txt").read_text(encoding="utf-8")
    empty_catalog = {"schema_version": 2, "packs": []}
    return {
        "44 controls ran": len(commands) == 44 and {c["id"] for c in commands} == set(expected) | OTHER,
        "all exited 0": all(c["status"] == "completed" and c["exit_code"] == 0 for c in commands),
        "version": stdout("identity-version").splitlines()[0].strip() == VERSION_LINE,
        "build identity": stdout("identity-build").strip() == BUILD_IDENTITY,
        "empty built-in catalog": load(attempt / "catalog-scan.json") == empty_catalog ==
        load(attempt / "catalog-list-policies.json"),
        "native scan evaluated no rules": load(attempt / "native-summary.json") == load(BASELINE / "native-summary.json"),
        "artifacts match their hashes": all(sha256(attempt / a["path"]) == a["sha256"] for a in artifacts
                                           if not a["path"].startswith("cache/")),
    }


def main():
    attempt = Path(sys.argv[1]).resolve()
    expected, unbound = roster()
    failures = [check for check, passed in check_capture(attempt).items() if not passed]
    rows = []
    for name, count in sorted(expected.items()):
        row, failed = check_report(name, count, unbound, attempt)
        rows.append(row)
        failures += [f"{name}: {check}" for check in failed]
    result = {
        "schema": "v0101-bifrost-v0174-control-check/v1",
        "verdict": "failed" if failures else "passed",
        "failures": failures,
        "policy_reports": len(rows),
        "complete": sum(r["completion"] == "complete" for r in rows),
        "inconclusive": [r["id"] for r in rows if r["completion"] != "complete"],
        "findings": sum(r["findings"] for r in rows),
        "changed_vs_0151": [r["id"] for r in rows
                            if (r["completion"], r["findings"]) != (r["completion_0151"], r["findings_0151"])],
        "baseline": str(BASELINE.relative_to(ROOT)),
        "check_implementation_sha256": sha256(__file__),
        "capture_manifest_sha256": sha256(attempt / "artifact-hashes.json"),
        "controls": rows,
    }
    if "--write" in sys.argv[2:]:
        Path(__file__).with_name("control-check-01.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in result.items() if key != "controls"}, indent=1))
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())

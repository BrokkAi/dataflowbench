#!/usr/bin/env python3
"""Show that each Bifrost modeling declaration of Amendment A38 is load-bearing.

Runs every category P, O, E and B modeling fixture twice on the pinned Bifrost
binary: once with the committed policy, once with that category's section
removed. A template counts as load-bearing when the removal changes the findings
or the completion of at least one cell of its pair.

    python3 -B scripts/probe-bifrost-modeling-activation.py <bifrost> <new-output-dir>

This probe reads the analyzer's own report. It does not reconcile anchors and
scores nothing; `run-bifrost-modeling` does that.
The output directory gets every raw report and a `summary.json`; the committed
copy of that summary is `adapters/bifrost/policies/a38/activation-probe.json`.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGUAGES = ("java", "javascript", "python")
SECTIONS = {
    "opaque-propagator": "external-models",
    "propagator-position": "external-models",
    "summary-through": "external-models",
    "summary-field": "external-models",
    "entrypoint-parameter": "entry-points",
    "entrypoint-selectivity": "entry-points",
    "store-roundtrip": "stores",
    "store-separation": "stores",
}
# Bifrost 0.17.4 applies this declaration in Java and JavaScript but not in
# Python, where both cells stay inconclusive with or without it. The pair is
# scored anyway: inconclusive is the engine's answer, and a gap it could hide
# behind `unsupported` would flatter it. Any other idle declaration, or this one
# starting to work, fails the probe so that the document is corrected.
KNOWN_IDLE = {"python summary-field"}


def without(policy: str, section: str) -> str:
    """Drop one `:<section> (...)` form, with its balanced parentheses."""
    head = f"    :{section} "
    if policy.count(head) != 1:
        raise SystemExit(f"the policy must hold exactly one :{section}")
    start = policy.index(head)
    # A comment may hold a parenthesis, so count only outside `;;` lines. No
    # string in these policies holds one.
    depth, index = 0, start + len(head)
    while True:
        if policy.startswith(";;", index):
            index = policy.index("\n", index)
        depth += {"(": 1, ")": -1}.get(policy[index], 0)
        index += 1
        if depth == 0:
            return policy[:start] + policy[index:].lstrip("\n")


def run(binary: Path, out: Path, language: str, template: str, polarity: str, arm: str) -> dict:
    name = f"{language}-{template}-{polarity}"
    case_dir = ROOT / "cases" / "taint" / language / f"model-{template}-{polarity}"
    case = json.loads((case_dir / "case.json").read_text())
    policy = (ROOT / f"adapters/bifrost/policies/a38/model-{language}.rqlp").read_text()
    if arm == "without":
        policy = without(policy, SECTIONS[template])
    report = out / f"{name}-{arm}.json"
    with tempfile.TemporaryDirectory(prefix="dfb-a38-") as scratch:
        root = Path(scratch, "workspace")
        root.mkdir()
        for fixture in case["fixture_files"]:
            shutil.copy(case_dir / fixture, root / fixture)
        (root / "policy.rqlp").write_text(policy)
        env = {
            **os.environ,
            "BIFROST_OPEN_PACKS_DISABLE": "1",
            "BIFROST_CACHE_DIR": str(Path(scratch, "cache")),
        }
        done = subprocess.run(
            [str(binary), "--root", str(root), "--policy-file", "policy.rqlp",
             "--evaluation-date", "2026-08-11", "--format", "json",
             "--fail-on", "never", "--output", str(report)],
            env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=120,
        )
    if done.returncode != 0 or not report.is_file():
        raise SystemExit(f"{name} ({arm}) failed with {done.returncode}: {done.stderr[-600:]}")
    runs = json.loads(report.read_text())["runs"]
    if len(runs) != 1:
        raise SystemExit(f"{name} ({arm}) evaluated {len(runs)} policies, expected one")
    return {
        "findings": len(runs[0]["findings"]),
        "completion": runs[0]["completion"]["type"],
        "report": report.name,
        "report_sha256": hashlib.sha256(report.read_bytes()).hexdigest(),
    }


def main() -> None:
    binary, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    out.mkdir(parents=True)
    pin = json.loads((ROOT / "adapters/pins/v0.10.1.json").read_text())["tools"]["bifrost"]
    digest = hashlib.sha256(binary.read_bytes()).hexdigest()
    if digest != pin["binary_sha256"]:
        raise SystemExit(f"{binary} is not the pinned {pin['version']} binary")
    jobs = [
        (language, template, polarity, arm)
        for language in LANGUAGES
        for template in SECTIONS
        for polarity in ("positive", "negative")
        for arm in ("with", "without")
    ]
    with ThreadPoolExecutor(4) as pool:
        results = dict(zip(jobs, pool.map(lambda job: run(binary, out, *job), jobs)))
    rows, idle = [], []
    for language in LANGUAGES:
        for template, section in SECTIONS.items():
            cells = {
                polarity: {arm: results[language, template, polarity, arm] for arm in ("with", "without")}
                for polarity in ("positive", "negative")
            }
            load_bearing = any(
                (cell["with"]["findings"], cell["with"]["completion"])
                != (cell["without"]["findings"], cell["without"]["completion"])
                for cell in cells.values()
            )
            if not load_bearing:
                idle.append(f"{language} {template}")
            rows.append({"language": language, "template": template, "section": section,
                         "load_bearing": load_bearing, "cells": cells})
    summary = {
        "schema": "dataflowbench-bifrost-modeling-activation-probe/v1",
        "tool_version": pin["version"],
        "binary_sha256": digest,
        "policies": {
            language: hashlib.sha256(
                (ROOT / f"adapters/bifrost/policies/a38/model-{language}.rqlp").read_bytes()
            ).hexdigest()
            for language in LANGUAGES
        },
        "templates": rows,
    }
    text = json.dumps(summary, indent=2) + "\n"
    (out / "summary.json").write_text(text)
    for row in rows:
        shown = {
            polarity: " -> ".join(
                f"{cell[arm]['findings']}/{cell[arm]['completion']}" for arm in ("without", "with"))
            for polarity, cell in row["cells"].items()
        }
        print(f"{row['language']:11}{row['template']:24}{'load-bearing' if row['load_bearing'] else 'IDLE':14}{shown}")
    if set(idle) != KNOWN_IDLE:
        raise SystemExit(f"idle declarations are {sorted(idle)}, expected {sorted(KNOWN_IDLE)}")


if __name__ == "__main__":
    main()

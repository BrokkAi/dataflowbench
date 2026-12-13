#!/usr/bin/env python3
"""Tests for the v0.10.0 publication inputs. Run after `v0100_publication_evidence.py hydrate`."""
import json
import unittest
from contextlib import contextmanager
from pathlib import Path

import v0100_publication_evidence as publication

ROOT = Path(__file__).resolve().parents[1]
NORMAL = ROOT / publication.SCOPE / "normal"


@contextmanager
def altered(path: Path, data: bytes):
    original = path.read_bytes()
    path.write_bytes(data)
    try:
        yield
    finally:
        path.write_bytes(original)


class ProjectTest(unittest.TestCase):
    def test_moves_raw_paths_and_keeps_everything_else(self):
        row = {"case_id": "a", "outcome": "reached", "raw_output": "reports/raw/x/a.json"}
        report = {"tool": "t", "configuration_hash": "h", "results": [row]}
        moved = {**row, "raw_output": f"{publication.CAPTURE}/raw/x/a.json"}
        self.assertEqual(publication.project(report, "unused"), {**report, "results": [moved]})

    def test_joern_swift_loses_execution_fields_and_gains_the_hash(self):
        row = {"case_id": "a", "raw_output": "reports/raw/a.json", "raw_sha256": "d"}
        report = {"tool": "joern", "scored_activation": False,
                  "aggregate_resource_qualification": "unavailable", "results": [row]}
        self.assertEqual(publication.project(report, "h"), {
            "tool": "joern", "configuration_hash": "h",
            "results": [{"case_id": "a", "raw_output": f"{publication.CAPTURE}/raw/a.json"}]})

    def test_rejects_raw_output_outside_the_raw_directory(self):
        with self.assertRaises(SystemExit):
            publication.captured("cases/secret.json")


class VerifyTest(unittest.TestCase):
    def test_bifrost_reports_come_from_the_0160_run(self):
        layers = {layer for group, layer in publication.selection(ROOT).items() if group.startswith("bifrost-")}
        self.assertEqual(layers, {"bifrost-0160-01/"})

    def test_detects_a_changed_outcome(self):
        path = NORMAL / "bifrost-c-kernel.json"
        report = json.loads(path.read_text(encoding="utf-8"))
        report["results"][0]["outcome"] = "reached"
        with altered(path, publication.encode(report)), self.assertRaisesRegex(SystemExit, "differ from the run"):
            publication.verify(ROOT)

    def test_detects_changed_raw_output(self):
        report = json.loads((NORMAL / "bifrost-c-kernel.json").read_text(encoding="utf-8"))
        raw = ROOT / report["results"][0]["raw_output"]
        with altered(raw, raw.read_bytes() + b" "), self.assertRaisesRegex(SystemExit, "changed since the run"):
            publication.verify(ROOT)

    def test_detects_a_change_to_raw_output_without_a_run_digest(self):
        report = json.loads((NORMAL / "codeql-swift-core.json").read_text(encoding="utf-8"))
        raw = ROOT / report["results"][0]["raw_output"]
        with altered(raw, raw.read_bytes() + b" "), self.assertRaisesRegex(SystemExit, "differ from the bundle"):
            publication.verify(ROOT)


if __name__ == "__main__":
    unittest.main()

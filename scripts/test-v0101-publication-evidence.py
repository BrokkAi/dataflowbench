#!/usr/bin/env python3
"""Tests for the v0.10.1 publication inputs. Run after `v0101_publication_evidence.py hydrate`."""
import json
import unittest
from pathlib import Path

import v0101_publication_evidence as v0101
from v0101_publication_evidence import publication

ROOT = Path(__file__).resolve().parents[1]
v0101.use_release()


class ReleaseTest(unittest.TestCase):
    def test_every_path_belongs_to_this_release(self):
        paths = [publication.EXECUTION, publication.SCOPE, publication.CAPTURE, publication.BUNDLE, publication.SITE_EVIDENCE]
        self.assertTrue(all("v0.10.1" in path or "v0-10-1" in path for path in paths), paths)

    def test_inputs_match_the_run(self):
        result = publication.verify(ROOT)
        self.assertEqual((result["reports"], result["rows"], result["rows_without_run_digest"]), (92, 4908, 108))

    def test_bifrost_reports_come_from_0174(self):
        reports = sorted((ROOT / publication.SCOPE / "normal").glob("bifrost-*.json"))
        self.assertEqual(len(reports), 20)
        self.assertEqual({json.loads(path.read_text())["tool_version"] for path in reports}, {"bifrost 0.17.4"})

    def test_detects_a_changed_outcome(self):
        path = ROOT / publication.SCOPE / "normal/bifrost-c-kernel.json"
        original = path.read_bytes()
        report = json.loads(original)
        report["results"][0]["outcome"] = "unsupported"
        path.write_bytes(publication.encode(report))
        try:
            with self.assertRaisesRegex(SystemExit, "differ from the run"):
                publication.verify(ROOT)
        finally:
            path.write_bytes(original)


if __name__ == "__main__":
    unittest.main()

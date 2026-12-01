#!/usr/bin/env python3
"""Regressions for scripts/xast.py; reads only the committed xAST population."""

import contextlib
import importlib.util
import io
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("xast", Path(__file__).with_name("xast.py"))
xast = importlib.util.module_from_spec(spec)
# Dataclasses resolve postponed annotations through sys.modules.
sys.modules["xast"] = xast
spec.loader.exec_module(xast)

ROOT = Path(__file__).resolve().parent.parent


def manifest():
    return xast.load_json(ROOT / xast.POPULATION_DIR / "go" / "manifest.json")


class SceneExpressionTests(unittest.TestCase):
    def test_parses_upstream_shapes(self):
        tree = xast.parse_expression("(a_001_T/x.go || a_001_T/y.go) && !(b_002_F/x.go || b_002_F/y.go)")
        self.assertEqual(xast.atoms_of(tree), ["a_001_T/x.go", "a_001_T/y.go", "b_002_F/x.go", "b_002_F/y.go"])
        self.assertEqual(xast.negated_atoms(tree), {"b_002_F/x.go", "b_002_F/y.go"})
        self.assertTrue(xast.evaluate(tree, lambda atom: atom.startswith("a_")))
        self.assertFalse(xast.evaluate(tree, lambda _: True))

    def test_double_space_and_leading_negation(self):
        tree = xast.parse_expression("!x_001_F/x.go &&  y_002_T/y.go")
        self.assertEqual(xast.negated_atoms(tree), {"x_001_F/x.go"})

    def test_rejects_malformed_expressions(self):
        for text in ("a &&", "(a || b", "a b", "a && )"):
            with self.subTest(text=text), self.assertRaises(xast.ImportError_):
                xast.parse_expression(text)


class GlossaryTests(unittest.TestCase):
    def setUp(self):
        self.glossary = xast.Glossary.load(ROOT)

    def test_translates_segments_and_numbered_labels(self):
        self.assertEqual(
            self.glossary.evaluation_item("完整度->单应用跟踪完整度->别名"),
            "Completeness -> Single-application tracing completeness -> Aliasing",
        )
        self.assertEqual(self.glossary.scene_introduction("结构体2"), "struct 2")
        self.assertEqual(self.glossary.scene_introduction("for body"), "for body")

    def test_refuses_untranslated_text(self):
        with self.assertRaises(xast.ImportError_):
            self.glossary.scene_introduction("未翻译")
        with self.assertRaises(xast.ImportError_):
            self.glossary.evaluation_item("完整度->未翻译")


class CommittedPopulationTests(unittest.TestCase):
    def test_check_rebuilds_the_committed_manifest(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(xast.main(["--root", str(ROOT), "check", "--language", "go"]), 0)

    def test_counts_and_balance(self):
        summary = manifest()["summary"]
        self.assertEqual(summary["cases"], {"positive": 238, "negative": 242})
        self.assertEqual(summary["scenes"], {"paired": 239, "negative-only": 2, "multi": 0})
        self.assertEqual(summary["paired_scene_members"], {"positive": 239, "negative": 239})
        self.assertEqual(summary["header_conflicts_with_suffix"], 26)
        self.assertEqual(len(summary["corrected_scenes"]), 2)
        self.assertEqual(
            summary["unequal_categories"],
            [
                "accuracy/field_sensitive/one_dimensional_collection/numeric_index_state_no_solver",
                "accuracy/object_sensitive/collection",
                "accuracy/path_sensitive/loop_conditional_stmt/no_solver",
            ],
        )

    def test_suffix_decides_polarity_and_corrections_negate_negatives(self):
        data = manifest()
        cases = {case["path"]: case for case in data["cases"]}
        for case in data["cases"]:
            expected = "positive" if case["path"].endswith("_T") else "negative"
            self.assertEqual(case["polarity"], expected, case["path"])
        for scene in data["scenes"]:
            self.assertTrue(all(cases[p]["polarity"] == "positive" for p in scene["positives"]))
            self.assertTrue(all(cases[n]["polarity"] == "negative" for n in scene["negatives"]))
        corrected = [s for s in data["scenes"] if s["corrections"]]
        self.assertEqual(
            sorted(s["upstream_compose"].split()[0] for s in corrected),
            [
                "!argument_passing_reference_007_T/argument_passing_reference_007_T.go",
                "!assert_statement_001_T/assert_statement_001_T.go",
            ],
        )

    def test_every_case_has_english_metadata_and_endpoints(self):
        for case in manifest()["cases"]:
            header = case["header"]
            self.assertFalse(xast.CJK_RE.search(header["evaluation_item"]["en"]), case["path"])
            self.assertFalse(xast.CJK_RE.search(header["scene_introduction"]["en"]), case["path"])
            endpoints = case["endpoints"]
            self.assertTrue(endpoints["sink_functions"], case["path"])
            if endpoints["source_form"] == "parameter":
                self.assertTrue(endpoints["entry_functions"], case["path"])

    def test_detects_a_changed_vendored_byte(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shutil.copytree(ROOT / xast.POPULATION_DIR, root / xast.POPULATION_DIR)
            shutil.copytree(ROOT / "cases" / "taint", root / "cases" / "taint")
            (root / "populations" / "precision-gaps-v1.json").write_bytes(
                (ROOT / "populations" / "precision-gaps-v1.json").read_bytes())
            target = root / xast.POPULATION_DIR / "go" / "cases" / "completeness/single_app_tracing/alias/alias_002_T/alias_002_T.go"
            target.write_text(target.read_text(encoding="utf-8") + "\n", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(xast.main(["--root", str(root), "check", "--language", "go"]), 1)

    def test_a_case_json_would_break_isolation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / xast.POPULATION_DIR / "go").mkdir(parents=True)
            (root / xast.POPULATION_DIR / "go" / "case.json").write_text("{}", encoding="utf-8")
            with self.assertRaises(xast.ImportError_):
                xast.check_isolation(root)


class ScoringTests(unittest.TestCase):
    def setUp(self):
        self.manifest = manifest()
        self.paths = [case["path"] for case in self.manifest["cases"]]
        self.polarity = {case["path"]: case["polarity"] for case in self.manifest["cases"]}

    def scenes(self, report, shape):
        return [s["result"] for s in report["scenes"] if s["shape"] == shape]

    def test_exact_analyzer_passes_every_scene(self):
        outcomes = {p: "reached" if self.polarity[p] == "positive" else "not-reached" for p in self.paths}
        report = xast.score(self.manifest, outcomes)
        self.assertEqual(set(self.scenes(report, "paired")), {"pass"})
        self.assertEqual(set(self.scenes(report, "negative-only")), {"pass"})
        for row in report["categories"].values():
            self.assertEqual((row["tpr"], row["fpr"]), (1.0, 0.0))

    def test_constant_answers_score_zero_on_paired_scenes(self):
        for answer in ("reached", "not-reached"):
            report = xast.score(self.manifest, {p: answer for p in self.paths})
            self.assertEqual(set(self.scenes(report, "paired")), {"fail"}, answer)
            for dimension in report["dimensions"].values():
                self.assertEqual(dimension["macro_paired_pass_rate"], 0.0)

    def test_coverage_outcomes_make_scenes_incomplete_not_failed(self):
        outcomes = {p: "reached" if self.polarity[p] == "positive" else "not-reached" for p in self.paths}
        target = self.manifest["scenes"][0]
        outcomes[target["negatives"][0]] = "inconclusive"
        report = xast.score(self.manifest, outcomes)
        result = next(s for s in report["scenes"] if s["id"] == target["id"])
        self.assertEqual(result["result"], "incomplete")
        row = report["categories"][target["category"]]
        self.assertEqual(row["fpr"], 0.0)
        self.assertEqual(row["negative"].get("inconclusive"), 1)

    def test_no_pooled_accuracy_is_reported(self):
        report = xast.score(self.manifest, {})

        def keys(value):
            if isinstance(value, dict):
                for key, child in value.items():
                    yield key
                    yield from keys(child)
            elif isinstance(value, list):
                for child in value:
                    yield from keys(child)

        # Category paths start with xAST's own "accuracy/" dimension; only a
        # metric key named for accuracy would be a pooled score.
        pooled = [k for k in keys(report) if "/" not in k and ("accuracy" in k or k in ("overall", "correct"))]
        self.assertEqual(pooled, [])
        self.assertEqual(set(self.scenes(report, "paired")), {"incomplete"})
        for dimension in report["dimensions"].values():
            self.assertIsNone(dimension["macro_paired_pass_rate"])
            self.assertEqual(dimension["macro_paired_pass_rate_categories"], 0)

    def test_rejects_unknown_cases_and_outcomes(self):
        with self.assertRaises(xast.ImportError_):
            xast.score(self.manifest, {"nope": "reached"})
        with self.assertRaises(xast.ImportError_):
            xast.score(self.manifest, {self.paths[0]: "maybe"})


class BifrostPolicyTests(unittest.TestCase):
    def case(self, suffix):
        return next(c for c in manifest()["cases"] if c["path"].endswith(suffix))

    def test_renders_exact_entry_and_sink_names(self):
        policy = xast.render_bifrost_policy(ROOT, "go", self.case("subclass/field_write_001_T"))
        self.assertIn('(name/regex "^subclass_field_write_005_T$")', policy)
        self.assertIn('(name/regex "^(?:taint_sink)$")', policy)
        self.assertIn(":parameter (argument :index 0)", policy)
        self.assertNotIn("@", policy)

    def test_package_variable_sources_are_unsupported(self):
        with self.assertRaises(xast.Unsupported):
            xast.render_bifrost_policy(ROOT, "go", self.case("cross_directory/cross_directory_023_T"))


if __name__ == "__main__":
    unittest.main()

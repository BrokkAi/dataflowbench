#!/usr/bin/env python3
"""Tests for carrying the v0.9.2 Joern admission forward to the 4.0.699 capability lane."""

from __future__ import annotations

import copy
import json
from pathlib import Path
import tempfile
import unittest

import joern_diagnostic_admission_v0100_capability as admission
import joern_normal_runner_v0100_capability as runner


FRESH_IDENTITY = {
    "tool": "joern",
    "tool_version": "4.0.699",
    "tool_build_identity": "joern-cli:4.0.699;engine:" + "a" * 64 + ";frontend:" + "b" * 64,
    "adapter_version": "joern-normal-v0100",
}
CARRIED_IDENTITY = {
    "tool": "joern",
    "tool_version": "4.0.660",
    "tool_build_identity": "joern-cli:4.0.660;engine:" + "c" * 64 + ";frontend:" + "d" * 64,
    "adapter_version": "joern-normal-v092",
}
REQUIRED = {
    ("dfb-taint-swift-model-opaque-propagator-positive", "off"): "not-reached",
    ("dfb-taint-swift-model-opaque-propagator-positive", "on"): "reached",
    ("dfb-taint-swift-model-opaque-propagator-negative", "off"): "reached",
    ("dfb-taint-swift-model-opaque-propagator-negative", "on"): "not-reached",
    ("dfb-taint-swift-model-propagator-position-positive", "off"): "not-reached",
    ("dfb-taint-swift-model-propagator-position-positive", "on"): "reached",
    ("dfb-taint-swift-model-propagator-position-negative", "off"): "not-reached",
    ("dfb-taint-swift-model-propagator-position-negative", "on"): "not-reached",
}


def failures() -> list[dict]:
    return [{"control": control, "arm": arm, "required": required, "observed": "inconclusive"}
            for (control, arm), required in REQUIRED.items()]


def strict_assessment() -> dict:
    return {"status": "incomplete", "failures": failures(), "scored_activation": False,
            "partition_registered": False, "absence_completeness": "unproven"}


def observations() -> dict:
    result = copy.deepcopy(admission.DIRECT_EXPECTATIONS)
    for (control, arm) in REQUIRED:
        result.setdefault(control, {})[arm] = "inconclusive"
    return result


class CarryForwardControlPlanTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        reviewer = self.root / admission.REVIEWER
        reviewer.parent.mkdir(parents=True)
        reviewer.write_bytes(Path(admission.__file__).read_bytes())
        self.carried_run = {
            "schema": admission.CARRIED_RUN_SCHEMA,
            "group_id": admission.GROUP_ID,
            "identity": copy.deepcopy(CARRIED_IDENTITY),
            "phase_invocation_count": 36,
            "scored_activation": False,
            "assessment": strict_assessment(),
        }
        self._write(admission.CARRIED_RUN, self.carried_run)
        self._write(admission.CARRIED_ARCHIVE_CONTROL_PLAN, {"schema": "analyzer-qualification-control-plan/v092"})
        self._write(admission.CARRIED_ARCHIVE, {
            "control_plan": self._ref(admission.CARRIED_ARCHIVE_CONTROL_PLAN),
            "execution_plan_sha256": "e" * 64,
            "files": [{"source_path": admission.CARRIED_EXECUTION_PLAN, "archive_sha256": "e" * 64}],
        })
        self._write_old_admission()
        self._write_capability_lane()
        self.plan = {
            "identity": copy.deepcopy(FRESH_IDENTITY),
            "identity_components": [{"name": "joern-root", "sha256": "f" * 64}],
            "population_sha256": "1" * 64,
            "fixture_revision": "sha256:" + "2" * 64,
            "configurations": {"joern-current108": [self._ref(admission.REVIEWER)]},
        }
        self.control = {"diagnostic_admission": self._descriptor()}

    def _write(self, relative: str, value: dict) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value, indent=2) + "\n")

    def _ref(self, relative: str) -> dict:
        return {"path": relative, "sha256": runner.sha(self.root / relative)}

    def _write_old_admission(self, **overrides) -> None:
        old = {
            "decision_id": admission.CARRIED_DECISION_ID,
            "decision_date": admission.CARRIED_DECISION_DATE,
            "prior_control_run": self._ref(admission.CARRIED_RUN),
            "prior_registration_archive": self._ref(admission.CARRIED_ARCHIVE),
            "direct_expected": copy.deepcopy(admission.DIRECT_EXPECTATIONS),
            "scope": {"opaque_case_ids": list(admission.OPAQUE_CASES)},
            "opaque_expected": {"diagnostics": [admission.EXPECTED_INCOMPLETE]},
        }
        old.update(overrides)
        self._write(admission.CARRIED_ADMISSION_CONTROL_PLAN, {"diagnostic_admission": old})

    def _write_capability_lane(self, **review_overrides) -> None:
        self._write(admission.CARRIED_CAPABILITY_CONTROL_PLAN, {"diagnostic_admission": {
            "decision_id": admission.CARRIED_DECISION_ID,
            "prior_control_run": self._ref(admission.CARRIED_RUN),
        }})
        review = {
            "decision_id": admission.CARRIED_DECISION_ID,
            "status": "measurement-with-known-limits",
            "strict_assessment": strict_assessment(),
        }
        review.update(review_overrides)
        self._write(admission.CARRIED_CAPABILITY_REVIEW, review)

    def _descriptor(self) -> dict:
        carried = admission.carried_decision(self.root, runner.bound_file, runner.read)
        return admission.admission_descriptor(self.plan, root=self.root, carried=carried)

    def _validate(self, plan=None, control=None) -> dict:
        return admission.validate_control_plan_admission(
            self.root, self.plan if plan is None else plan, self.control if control is None else control
        )

    def test_carried_4_0_660_decision_admits_a_4_0_699_plan_without_identity_match(self) -> None:
        descriptor = self._validate()
        carried = descriptor["carried_forward"]
        self.assertEqual(carried["prior_identity"]["tool_version"], "4.0.660")
        self.assertEqual(descriptor["fresh_reproof_required"]["identity"]["tool_version"], "4.0.699")
        self.assertFalse(carried["prior_identity_matches_plan"])
        self.assertEqual(carried["prior_control_run"], self._ref(admission.CARRIED_RUN))
        self.assertEqual(carried["prior_registration_archive"], self._ref(admission.CARRIED_ARCHIVE))
        self.assertEqual(carried["admission_control_plan"], self._ref(admission.CARRIED_ADMISSION_CONTROL_PLAN))

    def test_unchanged_identity_is_not_a_carry_forward(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["identity"] = copy.deepcopy(CARRIED_IDENTITY)
        with self.assertRaisesRegex(ValueError, "only for a changed runtime"):
            self._validate(plan=plan)

    def test_carried_run_must_be_the_4_0_660_attempt(self) -> None:
        self.carried_run["identity"]["tool_version"] = "4.0.628"
        self._write(admission.CARRIED_RUN, self.carried_run)
        with self.assertRaisesRegex(ValueError, "not the v0.9.2 Joern 4.0.660 attempt"):
            self._validate()

    def test_carried_run_must_keep_exactly_the_eight_opaque_failures(self) -> None:
        for mutate in (
            lambda rows: rows.pop(),
            lambda rows: rows.__setitem__(0, {"control": "direct-positive", "arm": "on", "observed": "not-reached"}),
            lambda rows: rows[0].__setitem__("observed", "runner-error"),
        ):
            with self.subTest(mutate=mutate):
                run = copy.deepcopy(self.carried_run)
                mutate(run["assessment"]["failures"])
                self._write(admission.CARRIED_RUN, run)
                with self.assertRaisesRegex(ValueError, "exact strict incomplete boundary"):
                    self._validate()

    def test_carried_evidence_drift_after_registration_is_rejected(self) -> None:
        self.carried_run["elapsed_seconds"] = 1
        self._write(admission.CARRIED_RUN, self.carried_run)
        with self.assertRaisesRegex(ValueError, "control-plan-04 does not hold the decision"):
            self._validate()

    def test_registered_descriptor_must_cite_the_exact_carried_run(self) -> None:
        control = copy.deepcopy(self.control)
        control["diagnostic_admission"]["carried_forward"]["prior_control_run"]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "differs from the exact carry-forward decision"):
            self._validate(control=control)

    def test_carried_decision_must_be_the_dated_v0_9_2_decision(self) -> None:
        self._write_old_admission(decision_id="some-other-decision")
        with self.assertRaisesRegex(ValueError, "control-plan-04 does not hold the decision"):
            self._validate()

    def test_capability_lane_application_must_be_the_same_bounded_decision(self) -> None:
        self.assertEqual(self._validate()["carried_forward"]["capability_lane_review"],
                         self._ref(admission.CARRIED_CAPABILITY_REVIEW))
        widened = strict_assessment()
        widened["failures"].pop()
        self._write_capability_lane(strict_assessment=widened)
        with self.assertRaisesRegex(ValueError, "capability lane did not apply the same bounded decision"):
            self._validate()

    def test_archive_must_bind_the_prior_control_plan(self) -> None:
        self._write(admission.CARRIED_ARCHIVE_CONTROL_PLAN, {"schema": "changed"})
        with self.assertRaisesRegex(ValueError, "no longer binds the prior v0.9.2 control plan"):
            self._validate()

    def test_plan_must_bind_the_v0100_reviewer(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["configurations"]["joern-current108"][0]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "exact diagnostic admission reviewer"):
            self._validate(plan=plan)

    def test_preserved_repository_evidence_still_carries_the_decision(self) -> None:
        carried = admission.carried_decision(runner.ROOT, runner.bound_file, runner.read)
        self.assertEqual(carried["prior_identity"]["tool_version"], "4.0.660")
        self.assertEqual(carried["prior_control_run"]["path"], admission.CARRIED_RUN)


class FreshReproofTests(unittest.TestCase):
    def _check(self, assessment=None, observed=None) -> None:
        assessment = strict_assessment() if assessment is None else assessment
        admission.validate_fresh_bounded_shape(
            assessment, observations() if observed is None else observed,
            {"scored_activation": False, "assessment": assessment},
        )

    def test_same_bounded_shape_is_reproved(self) -> None:
        self._check()

    def test_fresh_runtime_that_qualifies_the_models_is_outside_the_carry_forward(self) -> None:
        assessment = strict_assessment()
        assessment.update(status="bounded-controls-observed", failures=[])
        with self.assertRaisesRegex(ValueError, "exact preserved incomplete result"):
            self._check(assessment=assessment)

    def test_new_or_missing_failure_rows_are_rejected(self) -> None:
        extra = strict_assessment()
        extra["failures"].append({"control": "direct-negative", "arm": "on", "observed": "reached"})
        fewer = strict_assessment()
        fewer["failures"].pop()
        timed_out = strict_assessment()
        timed_out["failures"][0]["observed"] = "runner-error"
        for assessment in (extra, fewer, timed_out):
            with self.subTest(failures=len(assessment["failures"])):
                with self.assertRaisesRegex(ValueError, "failure outside the eight admitted opaque arms"):
                    self._check(assessment=assessment)

    def test_direct_arms_must_still_pass(self) -> None:
        observed = observations()
        observed["direct-positive"]["off"] = "not-reached"
        with self.assertRaisesRegex(ValueError, "direct positive/negative control arms"):
            self._check(observed=observed)

    def test_carried_4_0_660_raw_cannot_stand_in_for_fresh_cpg_evidence(self) -> None:
        raw = {"case_id": admission.OPAQUE_CASES[0], "control": admission.OPAQUE_CASES[0], "arm": "on",
               "identity": copy.deepcopy(CARRIED_IDENTITY), "identity_components": [],
               "raw_outcome": "inconclusive", "state": "inconclusive",
               "diagnostics": [admission.EXPECTED_INCOMPLETE]}
        with tempfile.TemporaryDirectory() as tmp:
            cpg = Path(tmp) / "cpg.bin"
            cpg.write_bytes(b"cpg")
            with self.assertRaisesRegex(ValueError, "wrong pinned Joern/frontend identity"):
                admission.validate_opaque_endpoint_gap(
                    {}, {}, raw, plan={"identity": FRESH_IDENTITY, "identity_components": []},
                    cpg_path=cpg, case_id=admission.OPAQUE_CASES[0], arm="on",
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)

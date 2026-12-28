"""Fresh-identity Joern common-108 runner with bound legacy capabilities, v0.10.1.

A version-isolated copy of `joern_normal_runner_v092_capability.py`, the
v0.9.2 lane that actually executed (A33 capability lookup, A34 declared-decline
provenance, A35 report projection and fail-stop). Only the runtime moves:
Joern 4.0.720 replaces 4.0.660. The population, the 108-case roster and its
dispositions, the 96 immutable v0.9.0 capability records, the six control
fixtures and their off/on arms, the budgets, the query root, the Swift 6.3.3
toolchain and the macOS 26.5 SDK are unchanged. The v0.9.2 diagnostic
admission is carried forward by `joern_diagnostic_admission_v0101_capability.py`;
see its docstring.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import time

import swift_common_population_v2 as common
import v0101_capability_qualification as qualification_binding
from joern_normal_controls_v1 import WRAPPERS as HISTORICAL_OPAQUE_WRAPPERS


ROOT = Path(__file__).resolve().parents[1]
PLAN_SCHEMA = "joern-common-execution-plan/v0101"
CONTROL_PLAN_SCHEMA = "analyzer-qualification-control-plan/v0101"
GROUP_ID = "joern-swift-common108"
PLAN_DIRECTORY = "adapters/joern/swift-common-v2/plan-v0101-01"
PENDING_EXECUTION_PLAN_PATH = PLAN_DIRECTORY + "/qualification-pending-plan-01.json"
FINAL_EXECUTION_PLAN_PATH = PLAN_DIRECTORY + "/execution-plan-qualified.json"
QUALIFICATION_OUTPUT_ROOT = "reports/releases/v0.10.1/execution-01/swift-01/qualification/"
CASE_OUTPUT_RELATIVE = "reports/raw/joern-common-v2/current108-v0101-01"
ADAPTER = "joern-normal-v0101"
VERSION = "4.0.720"
PROFILE = "v0.10.1"
PARENT_EXECUTION_CONTRACT = "adapters/joern/swift-common-v2/plan-v090-01/contract.json"
CAPABILITY_SOURCE_PLAN_PATH = "adapters/joern/swift-common-v2/plan-v090-01/plan.json"
CAPABILITY_SOURCE_PLAN_SHA256 = "14dde3a42a90c19d5c4eb696688f19cf31463a9d38bf153c227d0b82097604e6"
# The frozen v0.9.2 case projection and the A34/A35 policies still govern
# v0.10.1: the case rows are unchanged, and the declared-decline and
# fail-stop rules apply to any new runtime. These v0.9.2 references are kept.
FROZEN_V092_PLAN_PATH = "adapters/joern/swift-common-v2/plan-v092-01/execution-plan.json"
FROZEN_V092_PLAN_SHA256 = "e5cfd9d5473fd47f54de25d74a6f945c667c086ce471d5f6cdcead797bf9e3ab"
UNSUPPORTED_POLICY_PATH = "docs/latency-v092-20261122-unsupported-provenance.md"
UNSUPPORTED_POLICY_SHA256 = "2d5b8ceef68603a08e33be2f22edd39910bf7a1c1eca30c0e898b075bb62fed1"
FAILURE_POLICY_PATH = "docs/latency-v092-20261122-projection-recovery.md"
FAILURE_POLICY_SHA256 = "b914e521b198bf1e17b11daf2dd2c77737646722e9dc60ea2a095f8112db8654"
UNSUPPORTED_PROVENANCE_PREFIX = PLAN_DIRECTORY + "/unsupported-dispositions/"
UNSUPPORTED_PROVENANCE_SCHEMA = "joern-v0101-unsupported-disposition-provenance/v1"
EXPECTED_CAPABILITY = {
    "identity_gate": "exact-native-edges",
    "model_mode": "off",
    "model_status": "unqualified",
}
MIN_FREE_BYTES = 40 * 1024**3
CONTROL_SCRATCH_BYTES = 4 * 1024**3
LAUNCH_FREE_BYTES = MIN_FREE_BYTES + 20 * 1024**3
CONTROL_TOTAL_BUDGET_SECONDS = 900
CONTROL_CASES = {
    "direct-positive": "dfb-taint-swift-direct-positive",
    "direct-negative": "dfb-taint-swift-direct-negative",
    "dfb-taint-swift-model-opaque-propagator-negative": "dfb-taint-swift-model-opaque-propagator-negative",
    "dfb-taint-swift-model-opaque-propagator-positive": "dfb-taint-swift-model-opaque-propagator-positive",
    "dfb-taint-swift-model-propagator-position-negative": "dfb-taint-swift-model-propagator-position-negative",
    "dfb-taint-swift-model-propagator-position-positive": "dfb-taint-swift-model-propagator-position-positive",
}
CONTROL_ARMS = ("off", "on")
OPAQUE_TEMPLATE_IDS = {
    "dfb-template-model-opaque-propagator",
    "dfb-template-model-propagator-position",
}
MODEL_ENDPOINT_IDENTITIES = {
    case_id: {
        "source": {
            "full_name": "main.swift:<global>.dfb_source:()->Swift.String",
            "file": "main.swift",
            "line": 22,
            "return_type": "Swift.String",
            "parameter_types": [],
        },
        "sink": {
            "full_name": "main.swift:<global>.dfb_sink:(_:Swift.String)->ANY",
            "file": "main.swift",
            "line": 23,
            "return_type": "ANY",
            "parameter_types": [[1, "Swift.String"]],
        },
        "wrappers": [
            {
                "full_name": row["method"],
                "owner_full_name": row["owner"],
                "parameter_indices": row["parameter_indices"],
                "return_type": "Swift.String",
            }
            for row in HISTORICAL_OPAQUE_WRAPPERS
        ],
    }
    for case_id in (
        "dfb-taint-swift-model-opaque-propagator-negative",
        "dfb-taint-swift-model-opaque-propagator-positive",
        "dfb-taint-swift-model-propagator-position-negative",
        "dfb-taint-swift-model-propagator-position-positive",
    )
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path: Path) -> dict:
    value = json.loads(path.read_text())
    require(isinstance(value, dict), "JSON object required: " + str(path))
    return value


def reference(root: Path, path: Path) -> dict:
    path = path.resolve()
    require(path.is_file() and path.is_relative_to(root.resolve()), "evidence file escaped execution root")
    return {"path": path.relative_to(root.resolve()).as_posix(), "sha256": sha(path)}


def bound_file(root: Path, ref: object) -> Path:
    require(isinstance(ref, dict) and set(ref) == {"path", "sha256"}, "exact repository reference required")
    relative = Path(ref["path"])
    require(not relative.is_absolute() and ".." not in relative.parts, "unsafe evidence path")
    path = root / relative
    require(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(root.resolve()), "missing or escaped evidence file")
    require(sha(path) == ref["sha256"], "evidence file digest mismatch: " + str(relative))
    return path


def bound_capture_file(root: Path, capture_root: Path, ref: object) -> Path:
    require(capture_root.is_absolute(), "Joern capture root must remain an absolute recorded path")
    # Capture roots describe where commands originally ran. Revalidation reads
    # only the digest-bound files copied into the fresh execution snapshot.
    return bound_file(root, ref)


def _expected_control_map(cases: dict) -> dict[str, str]:
    expected = {key: case_id for key, case_id in CONTROL_CASES.items() if key.startswith("direct-")}
    expected.update({case_id: case_id for case_id, case in cases.items() if case["template_id"] in OPAQUE_TEMPLATE_IDS})
    require(expected == CONTROL_CASES, "Joern v0.9.0 six-fixture control roster changed")
    return expected


def _apply_endpoint_identity(config: dict, case: dict, control: dict) -> dict:
    """Apply only CPG-observed, fixture-specific free-function identities."""
    identity = control.get("endpoint_identities", {}).get(case["id"])
    if identity is None:
        return config
    require(identity == MODEL_ENDPOINT_IDENTITIES.get(case["id"]),
            "Joern model endpoint identity is not the resolver-reviewed fixture identity")
    wrappers = config.get("wrappers")
    require(isinstance(wrappers, list) and len(wrappers) == 3,
            "Joern opaque control must preserve all three reviewed wrapper identities")
    expected_wrappers = identity["wrappers"]
    require([
        {
            "full_name": row.get("method"),
            "owner_full_name": row.get("owner"),
            "parameter_indices": row.get("parameter_indices"),
            "return_type": "Swift.String",
        }
        for row in wrappers
    ] == expected_wrappers, "Joern opaque wrapper identities differ from resolver-reviewed CPG declarations")
    config["source_methods"] = [identity["source"]["full_name"]]
    config["sink_methods"] = [identity["sink"]["full_name"]]
    return config


def _control_config(engine, root: Path, case: dict, arm: str, control: dict) -> dict:
    return _apply_endpoint_identity(engine.config_for(root, case, arm), case, control)


def _engine(root: Path):
    engine = common.private_engine(root, "joern")["runner"]
    engine.VERSION = VERSION
    engine.ADAPTER = ADAPTER
    return engine


def _set_engine_query_root(engine, query_root: str) -> None:
    engine.BASE = query_root
    engine.config_for.__globals__["BASE"] = query_root
    engine.query_argv.__globals__["BASE"] = query_root


def _identity(runtime: dict) -> dict:
    return {
        "tool": "joern",
        "tool_version": VERSION,
        "tool_build_identity": (
            "joern-cli:" + VERSION + ";engine:" + runtime["engine_sha256"] +
            ";frontend:" + runtime["frontend_sha256"]
        ),
        "adapter_version": ADAPTER,
    }


def _check_runtime(root: Path, plan: dict, engine) -> None:
    runtime = plan.get("runtime")
    require(isinstance(runtime, dict), "Joern runtime inventory is missing")
    require(runtime.get("engine_sha256") and runtime.get("frontend_sha256"), "Joern exact engine identities are required")
    joern_root = Path(runtime["joern_root"])
    engine_jar = joern_root / "lib" / ("io.joern.dataflowengineoss-" + VERSION + ".jar")
    frontend_jar = joern_root / "frontends/swiftsrc2cpg/lib" / ("io.joern.swiftsrc2cpg-" + VERSION + ".jar")
    require(engine_jar.is_file() and sha(engine_jar) == runtime["engine_sha256"], "Joern engine JAR identity mismatch")
    require(frontend_jar.is_file() and sha(frontend_jar) == runtime["frontend_sha256"], "Joern Swift frontend JAR identity mismatch")
    engine.verify_runtime(root, plan)
    for name in ("joern", "frontend", "astgen", "compiler"):
        path = Path(runtime[name])
        require(path.is_file() and path.stat().st_mode & 0o111, "Joern runtime executable missing or not executable: " + name)


def _validate_control_plan(root: Path, plan: dict) -> tuple[dict, Path]:
    projection = qualification_binding.plan_projection_sha256(plan)
    require(plan.get("qualification_control_projection_sha256") == projection, "Joern control projection digest mismatch")
    control_path = bound_file(root, plan.get("qualification_control_plan"))
    control = read(control_path)
    require(control.get("schema") == CONTROL_PLAN_SCHEMA, "unknown Joern control plan schema")
    require(control.get("group_id") == GROUP_ID, "Joern control group identity mismatch")
    require(control.get("execution_plan_projection_sha256") == projection, "Joern control plan projection mismatch")
    require(control.get("identity") == plan.get("identity"), "Joern control plan identity mismatch")
    require(control.get("identity_components") == plan.get("identity_components"), "Joern control plan components mismatch")
    require(control.get("population_sha256") == plan.get("population_sha256"), "Joern control plan population mismatch")
    require(control.get("fixture_revision") == plan.get("fixture_revision"), "Joern control plan fixture mismatch")
    population, common_rows, _swift_rows, cases, digest = common.load_common_population(root)
    require(plan.get("population_sha256") == digest and plan.get("fixture_revision") == population["fixture_revision"], "Joern fixed population binding mismatch")
    require(control.get("controls") == _expected_control_map(cases), "Joern control plan must preserve six exact fixtures")
    require(control.get("endpoint_identities") == MODEL_ENDPOINT_IDENTITIES,
            "Joern control plan must bind exact CPG-resolved identities for each model fixture")
    require(control.get("arms") == list(CONTROL_ARMS), "Joern control arms must be off/on")
    require(control.get("case_arm_count") == 12, "Joern control plan must retain all twelve case-arms")
    require(control.get("maximum_phase_invocations") == 36, "Joern control invocation ceiling must remain 36")
    require(control.get("case_arm_budget_seconds") == 75 and control.get("total_budget_seconds") == 900, "Joern control time limits changed")
    require(control.get("scratch_allowance_bytes") == CONTROL_SCRATCH_BYTES, "Joern control scratch allowance changed")
    import joern_diagnostic_admission_v0101_capability as diagnostic_admission
    diagnostic_admission.validate_control_plan_admission(root, plan, control)
    return control, control_path


def _load_bound_capabilities(root: Path, plan: dict) -> tuple[dict[str, dict], dict[str, dict], dict]:
    """Read every attempted capability from the exact, hash-bound v0.9.0 plan."""
    rows = plan.get("configurations", {}).get("joern-current108")
    require(isinstance(rows, list), "Joern capability source requires the configuration closure")
    matches = [row for row in rows if isinstance(row, dict) and
               row.get("path") == CAPABILITY_SOURCE_PLAN_PATH]
    require(len(matches) == 1, "Joern capability source must be bound exactly once")
    source_ref = matches[0]
    require(source_ref == {
        "path": CAPABILITY_SOURCE_PLAN_PATH,
        "sha256": CAPABILITY_SOURCE_PLAN_SHA256,
    }, "Joern capability source reference differs from the immutable v0.9.0 plan")
    source_path = bound_file(root, source_ref)
    source_plan = read(source_path)
    source_cases = source_plan.get("cases")
    selections = plan.get("cases")
    require(isinstance(source_cases, dict) and isinstance(selections, dict) and
            set(source_cases) == set(selections),
            "Joern capability source must cover the exact common-108 case roster")
    require(source_plan.get("population_sha256") == plan.get("population_sha256") and
            source_plan.get("fixture_revision") == plan.get("fixture_revision"),
            "Joern capability source population differs from the prospective plan")

    capabilities: dict[str, dict] = {}
    unsupported_decisions: dict[str, dict] = {}
    for case_id, selection in selections.items():
        historical = source_cases[case_id]
        require(isinstance(selection, dict) and isinstance(historical, dict),
                "Joern capability case rows must be objects")
        require(selection.get("configuration") == historical.get("configuration") and
                selection.get("disposition") == historical.get("disposition"),
                "Joern capability source changed a frozen configuration or disposition")
        require("capability" not in selection and "decision" not in selection,
                "v0.10.1 case rows must preserve the frozen capability-source boundary")
        if selection.get("disposition") == "attempt":
            capability = historical.get("capability")
            require(isinstance(capability, dict) and
                    set(capability) == {"identity_gate", "model_mode", "model_status"} and
                    capability == EXPECTED_CAPABILITY,
                    "Joern attempted case lacks the exact frozen, unqualified model-off capability")
            capabilities[case_id] = dict(capability)
        else:
            require(selection.get("disposition") == "unsupported" and
                    "capability" not in historical,
                    "Joern unsupported case must remain outside capability admission")
            decision = historical.get("decision")
            require(isinstance(decision, dict) and set(decision) == {"path", "sha256"},
                    "Joern unsupported case lacks its exact frozen decision reference")
            bound_file(root, decision)
            unsupported_decisions[case_id] = dict(decision)

    require(len(capabilities) == 96 and len(unsupported_decisions) == 12,
            "Joern capability source must contain exactly 96 attempts and 12 unsupported cases")
    return capabilities, unsupported_decisions, source_ref


def validate_capability_binding(root: Path, plan: dict) -> dict:
    """Preflight the frozen capability source and current-identity decline records."""
    root = Path(root).resolve()
    capabilities, historical_decisions, source_ref = _load_bound_capabilities(root, plan)
    unsupported_decisions = _load_bound_unsupported_provenance(root, plan)
    return {
        "schema": "joern-v0101-capability-binding/v1",
        "source": dict(source_ref),
        "capabilities": capabilities,
        "unsupported_decisions": unsupported_decisions,
        "historical_unsupported_decisions": historical_decisions,
        "attempt_count": len(capabilities),
        "unsupported_count": len(unsupported_decisions),
    }


def expected_unsupported_dispositions(root: Path, plan: dict) -> dict[str, dict]:
    """Build the exact declared-decline record each unsupported case must carry.

    The validator compares bound records against this, and the plan generator
    writes these records, so the two cannot drift. It asserts no result for the
    new runtime: each record preserves a historical 4.0.628 decline as scope.
    """
    root = Path(root).resolve()
    population, common_rows, _swift_rows, cases, digest = common.load_common_population(root)
    require(plan.get("population_sha256") == digest and
            plan.get("fixture_revision") == population["fixture_revision"],
            "unsupported disposition population differs from the frozen common projection")
    frozen_v092_ref = {"path": FROZEN_V092_PLAN_PATH, "sha256": FROZEN_V092_PLAN_SHA256}
    frozen_v092 = read(bound_file(root, frozen_v092_ref))
    require(plan.get("cases") == frozen_v092.get("cases") and
            plan.get("population_sha256") == frozen_v092.get("population_sha256") and
            plan.get("fixture_revision") == frozen_v092.get("fixture_revision"),
            "unsupported disposition plan changed the frozen v0.9.2 case projection")
    source_ref = {"path": CAPABILITY_SOURCE_PLAN_PATH, "sha256": CAPABILITY_SOURCE_PLAN_SHA256}
    source_plan = read(bound_file(root, source_ref))
    failure_policy = {"path": FAILURE_POLICY_PATH, "sha256": FAILURE_POLICY_SHA256}
    require(plan.get("failure_policy") == failure_policy,
            "prospective plan must bind the exact A35 report/failure-stop policy")
    bound_file(root, failure_policy)
    policy = {"path": UNSUPPORTED_POLICY_PATH, "sha256": UNSUPPORTED_POLICY_SHA256}
    bound_file(root, policy)
    unsupported_ids = sorted(
        case_id for case_id, row in plan.get("cases", {}).items()
        if isinstance(row, dict) and row.get("disposition") == "unsupported"
    )
    require(len(unsupported_ids) == 12, "the frozen roster must keep exactly twelve unsupported cases")
    case_paths = {row["id"]: root / row["path"] for row in common_rows}
    expected_records: dict[str, dict] = {}
    for case_id in unsupported_ids:
        current_case = cases[case_id]
        case_path = case_paths[case_id]
        require(case_path.is_file() and not case_path.is_symlink(),
                "unsupported disposition current case is missing or symlinked")
        case_ref = reference(root, case_path)
        fixture_refs = []
        for fixture_name in current_case.get("fixture_files", []):
            fixture_path = case_path.parent / fixture_name
            require(fixture_path.is_file() and not fixture_path.is_symlink(),
                    "unsupported disposition fixture is missing or symlinked")
            fixture_refs.append(reference(root, fixture_path))
        historical_row = source_plan["cases"].get(case_id)
        require(isinstance(historical_row, dict) and
                historical_row.get("disposition") == "unsupported" and
                historical_row.get("configuration") == plan["cases"][case_id].get("configuration"),
                "historical unsupported scope changed")
        historical_ref = historical_row.get("decision")
        historical_path = bound_file(root, historical_ref)
        historical = read(historical_path)
        require(historical.get("schema") == "joern-current108-partition-decision/v1" and
                historical.get("case_id") == case_id and
                historical.get("population_sha256") == digest and
                isinstance(historical.get("fixture_revision"), str) and historical["fixture_revision"] and
                historical.get("outcome") == "unsupported" and
                isinstance(historical.get("reason"), str) and historical["reason"] and
                isinstance(historical.get("identity"), dict) and
                historical.get("identity") == source_plan.get("identity"),
                "historical unsupported decision provenance is malformed")
        require(historical.get("current_case_sha256") == case_ref["sha256"] and
                historical.get("current_fixture_digests") == fixture_refs,
                "historical decline is not bound to the exact current case and fixture bytes")
        evidence = historical.get("evidence")
        require(isinstance(evidence, list) and evidence,
                "historical unsupported decision evidence is missing")
        for evidence_ref in evidence:
            bound_file(root, evidence_ref)
        expected_records[case_id] = {
            "schema": UNSUPPORTED_PROVENANCE_SCHEMA,
            "case_id": case_id,
            "status": "declared-not-executed",
            "disposition": "preserved-release-scope-decline",
            "execution": "not-executed",
            "capability_qualification": "none",
            "scored_activation": False,
            "publication_accepted": False,
            "population_sha256": digest,
            "fixture_revision": population["fixture_revision"],
            "current_identity": plan["identity"],
            "case_row": plan["cases"][case_id],
            "case_json": case_ref,
            "fixtures": fixture_refs,
            "policy": policy,
            "frozen_v092_plan": frozen_v092_ref,
            "capability_source_plan": source_ref,
            "historical_case_row": historical_row,
            "historical_decision": historical_ref,
            "historical_identity": historical["identity"],
            "historical_fixture_revision": historical["fixture_revision"],
            "historical_outcome": historical["outcome"],
            "historical_reason": historical["reason"],
            "historical_evidence": evidence,
            "failure_policy": failure_policy,
        }
    return expected_records


def _load_bound_unsupported_provenance(root: Path, plan: dict) -> dict[str, dict]:
    """Validate all twelve preserved declines without asserting a new-runtime result."""
    root = Path(root).resolve()
    expected_records = expected_unsupported_dispositions(root, plan)
    refs = plan.get("unsupported_decisions")
    require(isinstance(refs, dict) and set(refs) == set(expected_records),
            "prospective plan must bind exactly the twelve frozen unsupported dispositions")
    dispositions: dict[str, dict] = {}
    for case_id, expected in sorted(expected_records.items()):
        ref = refs[case_id]
        expected_path = UNSUPPORTED_PROVENANCE_PREFIX + case_id + ".json"
        require(isinstance(ref, dict) and set(ref) == {"path", "sha256"} and
                ref.get("path") == expected_path,
                "unsupported disposition reference has an unsafe or unexpected path")
        record = read(bound_file(root, ref))
        require(record == expected,
                "unsupported disposition does not exactly preserve historical scope/provenance: " + case_id)
        dispositions[case_id] = dict(ref)
    return dispositions


def verify_raw_capability_rows(root: Path, plan: dict, run: dict) -> dict:
    """Recheck every retained raw row against its bound source capability."""
    root = Path(root).resolve()
    binding = validate_capability_binding(root, plan)
    rows = run.get("results")
    require(isinstance(rows, list) and len(rows) == 108,
            "Joern capability replay requires all 108 explicit result rows")
    by_case = {}
    for row in rows:
        require(isinstance(row, dict) and isinstance(row.get("case_id"), str) and
                row["case_id"] not in by_case,
                "Joern capability replay has a malformed or duplicate result row")
        by_case[row["case_id"]] = row
    require(set(by_case) == set(plan.get("cases", {})),
            "Joern capability replay does not cover the exact planned case roster")

    for case_id, selection in plan["cases"].items():
        result = by_case[case_id]
        require(result.get("configuration") == selection.get("configuration"),
                "Joern capability result row changed its configuration")
        raw_ref = result.get("raw")
        require(isinstance(raw_ref, dict) and set(raw_ref) == {"path", "sha256"} and
                isinstance(raw_ref.get("path"), str),
                "Joern capability result row has a malformed raw reference")
        raw_relative = Path(raw_ref["path"])
        require(not raw_relative.is_absolute() and ".." not in raw_relative.parts and
                raw_relative.is_relative_to(Path(CASE_OUTPUT_RELATIVE)),
                "Joern raw capability reference escaped the fresh v0.10.1 output namespace")
        raw = read(bound_file(root, raw_ref))
        require(raw.get("case_id") == case_id,
                "Joern raw capability row has a mismatched case identity")
        require(raw.get("configuration") == selection.get("configuration"),
                "Joern raw capability row changed its configuration")
        if selection.get("disposition") == "attempt":
            expected_source = {**binding["source"], "case_id": case_id}
            require(raw.get("capability") == binding["capabilities"][case_id] and
                    raw.get("capability_source") == expected_source,
                    "Joern raw capability differs from the immutable case-bound source")
        else:
            decision = binding["unsupported_decisions"][case_id]
            record = read(bound_file(root, decision))
            expected_provenance = {**decision, "case_id": case_id}
            historical = record["historical_decision"]
            require(raw.get("raw_outcome") == "unsupported" and
                    raw.get("state") == "unsupported" and
                    raw.get("executed") is False and
                    raw.get("duration_ms") == 0 and
                    raw.get("total_elapsed_seconds") == 0 and
                    raw.get("decision_sha256") == decision["sha256"] and
                    raw.get("historical_decision_sha256") == historical["sha256"] and
                    raw.get("disposition_sha256") == decision["sha256"] and
                    raw.get("unsupported_provenance") == expected_provenance and
                    raw.get("diagnostics") == [record["historical_reason"]] and
                    "capability" not in raw and "capability_source" not in raw,
                    "Joern unsupported raw row differs from its historical, scope-only disposition")
    return {
        "schema": "joern-v0101-capability-raw-replay/v1",
        "source": binding["source"],
        "attempt_count": binding["attempt_count"],
        "unsupported_count": binding["unsupported_count"],
        "raw_rows": len(rows),
        "status": "verified",
    }


def _run_case_failure(root: Path, raw: dict, stop_requested: bool) -> str | None:
    """Return a fail-stop reason for genuine command/cleanup failures only.

    Typed analyzer incompleteness remains a result and does not stop the next
    case. Missing or malformed command evidence is fail-closed because the
    runner cannot establish that the invocation completed safely.
    """
    if stop_requested:
        return "runner requested fail-stop after retaining this case"
    if raw.get("raw_outcome") == "runner-error":
        return "case ended in runner-error"
    commands = raw.get("commands")
    if not isinstance(commands, list) or not commands or len(commands) > 3:
        return "case command evidence is malformed"
    phase_ids = ("typecheck", "frontend", "query")
    for index, command_ref in enumerate(commands):
        try:
            command = read(bound_file(root, command_ref))
        except (ValueError, OSError, KeyError, TypeError) as error:
            return "phase command evidence could not be verified: " + str(error)
        elapsed = command.get("elapsed_seconds")
        deadline = command.get("deadline_seconds")
        if (command.get("phase_id") != phase_ids[index] or command.get("role") != "analysis" or
                type(command.get("exit_status")) is not int or command.get("exit_status") != 0 or
                command.get("timed_out") is not False or
                command.get("cleanup_status") != "tracked-processes-stopped" or
                type(elapsed) not in (int, float) or
                type(deadline) not in (int, float) or
                not math.isfinite(elapsed) or not math.isfinite(deadline) or
                elapsed < 0 or deadline <= 0 or elapsed > deadline):
            return "phase command failed or cleanup/deadline status is uncertain at index " + str(index)
    return None


def _require_case_continuation(root: Path, raw: dict, stop_requested: bool) -> None:
    reason = _run_case_failure(root, raw, stop_requested)
    require(reason is None, "Joern case fail-stop: " + str(reason))


def _validate_qualification(root: Path, plan: dict, cases: dict, case_paths: dict[str, Path]) -> dict:
    evidence, control_plan_path = qualification_binding.validate_common_receipt(
        root, plan, plan.get("fresh_qualification"), group_id=GROUP_ID
    )
    control_plan, _ = qualification_binding.read_json(control_plan_path, "Joern qualification control plan")
    require(control_plan.get("schema") == CONTROL_PLAN_SCHEMA, "unknown Joern control plan schema")
    require(control_plan.get("controls") == _expected_control_map(cases), "Joern qualification fixture roster mismatch")
    require(control_plan.get("arms") == list(CONTROL_ARMS) and control_plan.get("case_arm_count") == 12, "Joern qualification matrix must be six fixtures by two arms")
    run_ref = evidence.get("control_run")
    run_path = bound_file(root, run_ref)
    run, _ = qualification_binding.read_json(run_path, "Joern qualification control run")
    require(run.get("control_plan_sha256") == plan["qualification_control_plan"]["sha256"], "Joern control-run plan digest mismatch")
    require(run.get("execution_plan_projection_sha256") == plan["qualification_control_projection_sha256"], "Joern control-run projection mismatch")
    engine = _engine(root)
    _set_engine_query_root(engine, plan["query_root"])
    observations, invocations = _replay_control_run(
        root, plan, control_plan, run, cases, engine, case_paths=case_paths
    )
    dimensions = evidence.get("dimensions")
    require(isinstance(dimensions, dict), "Joern qualification dimension summary missing")
    controls = dimensions.get("common108_controls")
    require(isinstance(controls, dict), "Joern qualification did not bind fresh common108 controls")
    require(controls.get("case_count") == 6 and controls.get("case_arm_count") == 12, "Joern qualification control counts mismatch")
    require(controls.get("phase_invocation_count") == invocations, "Joern qualification invocation count mismatch")
    require(controls.get("control_run") == run_ref, "Joern qualification control run reference mismatch")
    assessment = engine.assess_controls(observations)
    require(run.get("assessment") == assessment, "Joern reviewed control interpretation differs from replayed observations")
    import joern_diagnostic_admission_v0101_capability as diagnostic_admission
    diagnostic_admission.validate_receipt_review(
        root, plan, control_plan, evidence, run, observations, cases, case_paths
    )
    return evidence


def _replay_control_run(root: Path, plan: dict, control_plan: dict, run: dict,
                        cases: dict, engine, *, case_paths: dict[str, Path] | None = None) -> tuple[dict, int]:
    """Replay six exact controls from retained graph/config/command files."""
    require(run.get("schema") == "analyzer-qualification-control-run/v0101", "unknown Joern control-run schema")
    require(run.get("group_id") == GROUP_ID, "Joern control-run group mismatch")
    require(run.get("identity") == plan["identity"], "Joern control-run identity mismatch")
    require(run.get("identity_components") == plan["identity_components"], "Joern control-run component identity mismatch")
    elapsed_total = run.get("elapsed_seconds")
    require(type(elapsed_total) in (int, float) and 0 <= elapsed_total <= CONTROL_TOTAL_BUDGET_SECONDS,
            "Joern control run exceeded the 900-second total budget")
    witness_path = bound_file(root, run.get("identity_witness"))
    witness = read(witness_path)
    require(witness.get("observed") == plan["identity"], "Joern fresh version witness identity mismatch")
    witness_capture_root = witness.get("capture_root")
    witness_capture_dir = witness.get("capture_directory")
    require(isinstance(witness_capture_root, str) and Path(witness_capture_root).is_absolute(),
            "Joern identity witness capture root is not an absolute recorded path")
    require(isinstance(witness_capture_dir, str) and Path(witness_capture_dir).is_absolute(),
            "Joern identity witness capture directory is missing")
    witness_capture_root = Path(witness_capture_root).resolve()
    version_command = witness.get("command")
    require(isinstance(version_command, dict), "Joern identity witness must retain the original version command record")
    version_stdout = bound_file(root, witness.get("stdout"))
    require(version_command.get("argv") == version_argv(plan), "Joern fresh identity command differs from the selected launcher")
    require(version_command.get("cwd") == str(Path(witness_capture_dir).resolve()),
            "Joern fresh version command differs from its bound capture directory")
    require(version_command.get("exit_status") == 0 and version_command.get("timed_out") is False and
            version_command.get("cleanup_status") == "tracked-processes-stopped", "Joern fresh identity command failed or cleanup is uncertain")
    require(re.search(r"(?<![0-9.])" + re.escape(VERSION) + r"(?![0-9.])", version_stdout.read_text()), "Joern fresh version banner mismatch")

    expected = {(label, arm, case_id) for label, case_id in control_plan["controls"].items() for arm in CONTROL_ARMS}
    if case_paths is None:
        case_paths = {case_id: root / case["path"] for case_id, case in cases.items() if "path" in case}
    require(set(case_paths) >= {case_id for _, _, case_id in expected},
            "Joern replay does not bind the exact fixture path map")
    records = run.get("records")
    require(isinstance(records, list) and len(records) == len(expected), "Joern control run must retain all 12 case-arms")
    actual = set()
    observations: dict[str, dict[str, str]] = {}
    invocations = 0
    phase_ids = ["typecheck", "frontend", "query"]
    allowed = {"reached", "not-reached", "inconclusive", "unsupported", "runner-error"}
    for record in records:
        require(isinstance(record, dict), "Joern control-run row is malformed")
        control_name, arm, case_id = record.get("control"), record.get("arm"), record.get("case_id")
        actual.add((control_name, arm, case_id))
        require((control_name, arm, case_id) in expected, "Joern control-run row is outside the exact matrix")
        raw_path = bound_file(root, record.get("raw"))
        raw = read(raw_path)
        capture_root_text = raw.get("capture_root")
        capture_directory_text = raw.get("capture_directory")
        require(isinstance(capture_root_text, str) and Path(capture_root_text).is_absolute(),
                "Joern raw control capture root is not an absolute recorded path")
        require(isinstance(capture_directory_text, str) and Path(capture_directory_text).is_absolute(),
                "Joern raw control capture directory is missing")
        capture_root = Path(capture_root_text).resolve()
        capture_directory = Path(capture_directory_text).resolve()
        directory = raw_path.parent
        relative_output = directory.resolve().relative_to(root.resolve())
        require(capture_directory == (capture_root / relative_output).resolve(),
                "Joern control capture directory does not match retained evidence path")
        require(raw.get("schema") == "joern-common-control-raw/v0101", "unknown Joern raw control schema")
        require(raw.get("plan_projection_sha256") == plan["qualification_control_projection_sha256"], "Joern raw control projection mismatch")
        require(raw.get("control") == control_name and raw.get("case_id") == case_id and raw.get("arm") == arm, "Joern raw control routing mismatch")
        case_path = Path(case_paths[case_id])
        require(raw.get("fixture_hashes") == {name: sha(case_path.parent / name) for name in cases[case_id]["fixture_files"]}, "Joern control fixture bytes changed")
        require(raw.get("identity") == plan["identity"], "Joern raw control identity mismatch")
        require(raw.get("identity_components") == plan["identity_components"], "Joern raw control component identity mismatch")
        outcome = raw.get("raw_outcome")
        require(outcome in allowed and record.get("observed") == outcome, "Joern control observation is missing or invalid")
        require(raw.get("state") == engine.normalized(outcome), "Joern control typed state was flattened")
        native = raw.get("native_outputs")
        require(isinstance(native, list), "Joern raw control must bind native graph and config outputs")
        native_files = {}
        for reference_row in native:
            path = bound_capture_file(root, capture_root, reference_row)
            native_files[path.name] = path
        require("graph.json" in native_files and "config.json" in native_files, "Joern raw control lacks retained graph/config evidence")
        graph_path, config_path = native_files["graph.json"], native_files["config.json"]
        require(graph_path.parent == directory and config_path.parent == directory, "Joern native graph/config escaped the control output directory")
        observed_config = read(config_path)
        expected_config = _control_config(engine, capture_root, cases[case_id], arm, control_plan)
        require(observed_config == expected_config, "Joern control model arm differs from its reviewed configuration")
        observed_outcome, observed_diagnostics = engine.observe(read(graph_path), observed_config)
        require(outcome == observed_outcome and raw.get("diagnostics") == observed_diagnostics, "Joern raw control interpretation differs from graph replay")

        commands = raw.get("commands")
        require(isinstance(commands, list) and len(commands) == len(phase_ids), "Joern control must retain all three command phase records")
        phase_records = []
        for index, command_ref in enumerate(commands):
            command_path = bound_capture_file(root, capture_root, command_ref)
            command = read(command_path)
            expected_command_path = (directory / (phase_ids[index] + ".command.json")).resolve()
            require(command_path.resolve() == expected_command_path, "Joern phase reference points to a different control attempt")
            require(command.get("phase_id") == phase_ids[index] and command.get("role") == "analysis", "Joern control phase order/role mismatch")
            require(command.get("exit_status") == 0 and command.get("timed_out") is False and
                    command.get("cleanup_status") == "tracked-processes-stopped", "Joern control command failed or cleanup is uncertain")
            if phase_ids[index] == "typecheck":
                expected_argv = engine.compiler_argv(plan["runtime"], cases[case_id], capture_directory)
            elif phase_ids[index] == "frontend":
                expected_argv = engine.frontend_argv(plan["runtime"], capture_directory)
            else:
                expected_argv = engine.query_argv(capture_root, plan["runtime"], capture_directory)
            require(command.get("argv") == expected_argv and command.get("cwd") == str(capture_directory),
                    "Joern phase command/runtime identity differs from the reviewed execution plan")
            elapsed, deadline = command.get("elapsed_seconds"), command.get("deadline_seconds")
            require(type(elapsed) in (int, float) and type(deadline) in (int, float) and 0 <= elapsed <= deadline <= 75,
                    "Joern control phase exceeded its 75-second case-arm budget")
            phase_records.append(command)
        invocations += len(commands)
        case_arm_elapsed = sum(command["elapsed_seconds"] for command in phase_records)
        require(case_arm_elapsed <= 75, "Joern control case-arm exceeded its shared 75-second phase budget")
        observations.setdefault(control_name, {})[arm] = outcome
    require(actual == expected and len(actual) == 12, "Joern control run omitted or duplicated an off/on case-arm")
    require(invocations == 36 and run.get("phase_invocation_count") == invocations, "Joern qualification must retain all 36 successful phase invocations")
    return observations, invocations


def validate_plan(root: Path, plan_path: str, *, allow_qualification_pending: bool = False) -> tuple[dict, dict, dict]:
    root = Path(root).resolve()
    expected_plan_path = PENDING_EXECUTION_PLAN_PATH if allow_qualification_pending else FINAL_EXECUTION_PLAN_PATH
    require(Path(plan_path).as_posix() == expected_plan_path, "Joern v0.10.1 mode must use its exact plan-v0101-01 path")
    plan_file = root / plan_path
    require(plan_file.is_file() and plan_file.resolve().is_relative_to(root), "Joern plan must be a repository file")
    plan = read(plan_file)
    require(plan.get("schema") == PLAN_SCHEMA and plan.get("profile") == PROFILE, "v0.10.1 Joern executable plan required")
    require(plan.get("engine") == "joern" and plan.get("release_group_id") == GROUP_ID, "wrong Joern release group")
    require(plan.get("scored_activation") is False and plan.get("aggregate_resource_qualification") == "unavailable", "Joern v0.10.1 must remain unscored and aggregate-resource-unqualified")
    require(plan.get("status") == ("qualification-pending" if allow_qualification_pending else "execution-eligible"), "Joern plan status is not eligible for this mode")
    require(plan.get("execution_eligible") is (not allow_qualification_pending), "Joern execution_eligible status mismatch")
    require(plan.get("diagnostic_execution_eligible") is (not allow_qualification_pending) and
            plan.get("full_model_qualification") is False,
            "Joern diagnostic execution and strict model qualification states must remain separate")
    stamp = plan.get("registered_at_unix_seconds")
    require(type(stamp) is int and stamp < int(time.time()), "Joern v0.10.1 plan must be registered before execution")
    require(plan.get("output_root") == "reports/raw/joern-common-v2", "Joern output root must preserve the v0.9.0 common runner root")
    population, _common_rows, _swift_rows, cases, digest = common.load_common_population(root)
    require(len(_common_rows) == 1108 and len(cases) == 108, "fixed common-1108/Swift-108 denominator required")
    require(plan.get("population_sha256") == digest and plan.get("fixture_revision") == population["fixture_revision"], "Joern common population identity mismatch")
    require(set(plan.get("cases", {})) == set(cases), "Joern plan must cover exact Swift common-108 projection")
    capability_binding = validate_capability_binding(root, plan)
    capabilities = capability_binding["capabilities"]
    unsupported_decisions = capability_binding["unsupported_decisions"]
    historical_unsupported_decisions = capability_binding["historical_unsupported_decisions"]
    capability_source_ref = capability_binding["source"]
    contract_ref = plan.get("execution_contract")
    require(isinstance(contract_ref, dict) and contract_ref.get("path") == PARENT_EXECUTION_CONTRACT,
            "Joern execution contract must reuse the immutable v0.9.0 common contract")
    contract_path = bound_file(root, contract_ref)
    contract = read(contract_path)
    require(contract.get("population_sha256") == digest and contract.get("fixture_revision") == population["fixture_revision"],
            "Joern immutable execution contract population mismatch")
    require(contract.get("phase_sequence") == plan.get("phase_sequence") and
            contract.get("total_wall_clock_seconds") == 75,
            "Joern phase sequence or per-case budget differs from the immutable v0.9.0 contract")
    require(all(row.get("configuration") == "joern-current108" and
                row.get("disposition") in {"attempt", "unsupported"} and
                row.get("phase_sequence") == "joern-current108" for row in plan["cases"].values()),
            "Joern case configuration, phase sequence, or typed disposition changed")
    require(plan.get("runtime", {}).get("compiler_root") == str(Path(plan["runtime"].get("compiler", "")).parent.parent) and
            plan.get("runtime", {}).get("sdk_root") == plan.get("runtime", {}).get("sdk"),
            "Joern compiler_root/sdk_root must bind the exact runtime paths")
    require(plan.get("identity") == _identity(plan.get("runtime", {})), "Joern identity must bind exact " + VERSION + " engine JARs")
    components = qualification_binding.expected_identity_components(plan)
    component_names = {row["name"] for row in components}
    require({"joern-root", "java-home", "swift-toolchain", "swift-sdk"} <= component_names, "Joern component identities must include engine, Java, Swift compiler, and SDK trees")
    query_root = plan.get("query_root")
    require(isinstance(query_root, str) and not Path(query_root).is_absolute() and ".." not in Path(query_root).parts, "repository-bound Joern query root required")
    require(Path(query_root).parts[:3] == ("adapters", "joern", "swift-common-v2"), "Joern query root must use the versioned common adapter")
    require(plan.get("codeql_packs") is None, "Joern plan cannot bind CodeQL packs")
    require(plan.get("qualification_control_projection_sha256") == qualification_binding.plan_projection_sha256(plan), "Joern execution projection digest mismatch")
    control, _control_path = _validate_control_plan(root, plan)
    engine = _engine(root)
    _set_engine_query_root(engine, query_root)
    _check_runtime(root, plan, engine)
    configs = plan.get("configurations")
    require(isinstance(configs, dict) and isinstance(configs.get("joern-current108"), list), "Joern configuration closure is missing")
    config_paths = {}
    for reference_row in configs["joern-current108"]:
        path = bound_file(root, reference_row)
        config_paths[reference_row["path"]] = reference_row["sha256"]
    require(contract_ref in configs["joern-current108"], "Joern configuration closure omits the immutable execution contract")
    historical_plan_path = "adapters/joern/swift-common-v2/plan-v090-01/plan.json"
    require(historical_plan_path in config_paths,
            "Joern configuration closure omits the immutable v0.9.0 case-disposition source")
    historical_plan = read(bound_file(root, {
        "path": historical_plan_path,
        "sha256": config_paths[historical_plan_path],
    }))
    historical_cases = historical_plan.get("cases")
    require(isinstance(historical_cases, dict) and set(historical_cases) == set(plan["cases"]),
            "Joern historical case-disposition source differs from the common-108 projection")
    require(all(
        plan["cases"][case_id].get("configuration") == historical_cases[case_id].get("configuration") and
        plan["cases"][case_id].get("disposition") == historical_cases[case_id].get("disposition")
        for case_id in plan["cases"]
    ), "Joern v0.10.1 case dispositions or configurations differ from the immutable v0.9.0 plan")
    require(sum(row["disposition"] == "unsupported" for row in plan["cases"].values()) == 12,
            "Joern common-108 unsupported roster must remain the exact twelve native cases")
    # v0.9.2 bound its plain-lane helpers for A33's "33 original references"
    # rule. v0.10.1 has no such inheritance and never runs them, so only the
    # v0101 capability helpers and the shared v1 engine are required.
    required = (
        "scripts/joern_normal_runner_v1.py",
        "scripts/joern_normal_controls_v1.py",
        "scripts/joern_normal_execution_v1.py",
        "scripts/joern_swift.py",
        "scripts/run-joern-swift-case.py",
        "scripts/swift_v2_process.py",
        "scripts/swift_artifact_closure.py",
        "scripts/swift_common_population_v2.py",
        "scripts/v0101_qualification.py",
        "adapters/joern/swift/models.json",
        "populations/v0.9.0.json",
        "populations/swift-synthetic-v3.json",
        "reports/releases/v0.9.0/plan.json",
        "scripts/joern_normal_runner_v0101_capability.py",
        "scripts/run-joern-common-v0101-capability.py",
        "scripts/v0101_capability_qualification.py",
        "scripts/joern_diagnostic_admission_v0101_capability.py",
        "scripts/joern_normal_reports_v0101_capability.py",
    )
    for relative in required:
        require(relative in config_paths and config_paths[relative] == sha(root / relative), "Joern plan does not bind " + relative)
    query_files = {"query.sc", "models.json"}
    require(all((root / query_root / name).is_file() for name in query_files), "Joern query/model inputs are missing")
    require(all(str(Path(query_root) / name) in config_paths for name in query_files), "Joern plan does not bind exact query/model inputs")
    if allow_qualification_pending:
        require("fresh_qualification" not in plan, "pending Joern plan cannot claim a qualification receipt")
        return plan, {}, {"engine": engine, "control": control, "cases": cases,
                          "capabilities": capabilities,
                          "unsupported_decisions": unsupported_decisions,
                          "historical_unsupported_decisions": historical_unsupported_decisions,
                          "capability_source": capability_source_ref}
    case_paths = {row["id"]: root / row["path"] for row in _common_rows}
    evidence = _validate_qualification(root, plan, cases, case_paths)
    return plan, evidence, {"engine": engine, "control": control, "cases": cases,
                            "capabilities": capabilities,
                            "unsupported_decisions": unsupported_decisions,
                            "historical_unsupported_decisions": historical_unsupported_decisions,
                            "capability_source": capability_source_ref}


def version_argv(plan: dict) -> list[str]:
    """`--version` prints and exits. A bare `joern` opens a prompt that waits on an open stdin."""
    return [plan["runtime"]["joern"], "--version"]


def _require_launch_guard(group_id: str, *, qualification: bool = False) -> None:
    marker = "DATAFLOWBENCH_V0101_QUALIFICATION" if qualification else "DATAFLOWBENCH_V0101_RELEASE_EXECUTION"
    require(os.environ.get(marker) == "1", "Joern v0.10.1 runner must be launched by the guarded release workflow")
    require(os.environ.get("DATAFLOWBENCH_V0101_GROUP_ID") == group_id, "Joern release group identity mismatch")


def run_controls(root: Path, plan_path: str, output: Path) -> dict:
    root = Path(root).resolve()
    plan, _unused, context = validate_plan(root, plan_path, allow_qualification_pending=True)
    _require_launch_guard(GROUP_ID, qualification=True)
    engine = context["engine"]
    control = context["control"]
    cases = context["cases"]
    historical_config_for = engine.config_for
    engine.config_for = lambda selected_root, selected_case, selected_arm="on": _apply_endpoint_identity(
        historical_config_for(selected_root, selected_case, selected_arm), selected_case, control
    )
    free = shutil.disk_usage(root).free
    require(free >= MIN_FREE_BYTES + CONTROL_SCRATCH_BYTES, "InsufficientLaunchCapacity")
    output = Path(output).resolve()
    require(output.is_relative_to(root / QUALIFICATION_OUTPUT_ROOT), "Joern qualification output must stay under the v0.10.1 qualification root")
    require(not output.exists() and not output.is_symlink(), "Joern qualification attempt output already exists")
    output.mkdir(parents=True)
    version = engine.process.run(
        version_argv(plan), output, "version", 30,
        env=engine.env_for(plan["runtime"]), cwd=output,
    )
    require(version.get("exit_status") == 0 and version.get("timed_out") is False and version.get("cleanup_status") == "tracked-processes-stopped", "Joern qualification identity command failed")
    banner = (output / "version.stdout").read_text()
    require(re.search(r"(?<![0-9.])" + re.escape(VERSION) + r"(?![0-9.])", banner), "Joern qualification version witness mismatch")
    identity = plan["identity"]
    identity_path = output / "identity.json"
    identity_path.write_text(json.dumps({
        "observed": identity,
        "observed_at_unix_seconds": int(time.time()),
        "capture_root": str(root.resolve()),
        "capture_directory": str(output.resolve()),
        "command": version,
        "stdout": reference(root, output / "version.stdout"),
    }, indent=2) + "\n")
    _, common_rows, _swift_rows, _, _ = common.load_common_population(root)
    case_paths = {row["id"]: root / row["path"] for row in common_rows}
    run = {
        "schema": "analyzer-qualification-control-run/v0101",
        "group_id": GROUP_ID,
        "control_plan_sha256": sha(root / plan["qualification_control_plan"]["path"]),
        "execution_plan_projection_sha256": plan["qualification_control_projection_sha256"],
        "identity": identity,
        "identity_components": plan["identity_components"],
        "identity_witness": reference(root, identity_path),
        "started_at_unix_seconds": int(time.time()),
        "records": [],
        "phase_invocation_count": 0,
        "scored_activation": False,
    }
    control_started = time.monotonic()
    for control_name, case_id in control["controls"].items():
        case = cases[case_id]
        case_path = case_paths[case_id]
        for arm in control["arms"]:
            require(time.monotonic() - control_started < CONTROL_TOTAL_BUDGET_SECONDS, "ControlTotalBudgetExhausted")
            require(shutil.disk_usage(root).free >= MIN_FREE_BYTES, "DiskReserveReached")
            used = sum(path.stat().st_size for path in output.rglob("*") if path.is_file())
            require(used < CONTROL_SCRATCH_BYTES, "ControlScratchAllowanceReached")
            leaf = output / control_name / arm
            raw, stop_requested = engine.run_case(root, plan, case_path, case, leaf, arm)
            raw.update({
                "schema": "joern-common-control-raw/v0101",
                "case_id": case_id,
                "control": control_name,
                "arm": arm,
                "plan_projection_sha256": plan["qualification_control_projection_sha256"],
                "identity": plan["identity"],
                "identity_components": plan["identity_components"],
                "capture_root": str(root.resolve()),
                "capture_directory": str(leaf.resolve()),
                "fixture_hashes": {name: sha(case_path.parent / name) for name in case["fixture_files"]},
            })
            raw_path = leaf / "raw.json"
            raw_path.write_text(json.dumps(raw, indent=2) + "\n")
            run["phase_invocation_count"] += len(raw.get("commands", []))
            run["records"].append({
                "control": control_name,
                "case_id": case_id,
                "arm": arm,
                "raw": reference(root, raw_path),
                "observed": raw["raw_outcome"],
            })
            require(run["phase_invocation_count"] <= control["maximum_phase_invocations"], "Joern control invocation ceiling exceeded")
            run["elapsed_seconds"] = time.monotonic() - control_started
            (output / "run.json").write_text(json.dumps(run, indent=2) + "\n")
            _require_case_continuation(root, raw, stop_requested)
            require(run["elapsed_seconds"] <= CONTROL_TOTAL_BUDGET_SECONDS, "ControlTotalBudgetExhausted")
    expected = {(label, case_id, arm) for label, case_id in control["controls"].items() for arm in control["arms"]}
    actual = {(row["control"], row["case_id"], row["arm"]) for row in run["records"]}
    require(actual == expected and len(run["records"]) == 12, "Joern controls did not finish the exact 12 case-arm matrix")
    run["ended_at_unix_seconds"] = int(time.time())
    run["elapsed_seconds"] = time.monotonic() - control_started
    run["assessment"] = engine.assess_controls({
        label: {arm: next(row["observed"] for row in run["records"] if row["control"] == label and row["arm"] == arm)
                for arm in control["arms"]}
        for label in control["controls"]
    })
    (output / "run.json").write_text(json.dumps(run, indent=2) + "\n")
    return run


def summarize_control_capture(run: dict) -> dict:
    """Report artifact capture separately from control qualification."""
    records = run.get("records", [])
    capture_complete = (
        isinstance(records, list) and len(records) == 12 and
        run.get("phase_invocation_count") == 36
    )
    assessment = run.get("assessment")
    qualification_status = assessment.get("status") if isinstance(assessment, dict) else "incomplete"
    qualification_eligible = capture_complete and qualification_status == "bounded-controls-observed"
    if qualification_eligible:
        status = "complete"
    elif capture_complete:
        status = "capture-complete-qualification-incomplete"
    else:
        status = "capture-incomplete"
    return {
        "status": status,
        "capture_status": "complete" if capture_complete else "incomplete",
        "qualification_status": qualification_status,
        "qualification_eligible": qualification_eligible,
        "case_arms": len(records) if isinstance(records, list) else 0,
        "phase_invocations": run.get("phase_invocation_count"),
    }


def execute(root: Path, plan_path: str, output: Path) -> dict:
    root = Path(root).resolve()
    plan, evidence, context = validate_plan(root, plan_path)
    _require_launch_guard(GROUP_ID)
    engine = context["engine"]
    cases = context["cases"]
    capabilities = context["capabilities"]
    unsupported_decisions = context["unsupported_decisions"]
    historical_unsupported_decisions = context["historical_unsupported_decisions"]
    capability_source = context["capability_source"]
    output = Path(output).resolve()
    require(output.is_relative_to((root / plan["output_root"]).resolve()), "Joern output must remain below the plan's exact output root")
    # verify_raw_capability_rows only accepts raws under CASE_OUTPUT_RELATIVE;
    # check it before dispatch rather than after 108 cases.
    require(output == (root / CASE_OUTPUT_RELATIVE).resolve(),
            "Joern execution output must be exactly " + CASE_OUTPUT_RELATIVE)
    require(not output.exists() and not output.is_symlink(), "Joern execution attempt output already exists")
    capacity = shutil.disk_usage(root).free
    # v0.9.2 required 125 GiB free at launch. A full 108-case run writes a few
    # GiB (the 12-arm control attempt used ~0.6 GiB), so v0.10.1 launches with
    # the 40 GiB in-run reserve plus 20 GiB of headroom; the in-run
    # DiskReserveReached stop at 40 GiB is unchanged.
    require(capacity >= LAUNCH_FREE_BYTES, "InsufficientLaunchCapacity")
    output.mkdir(parents=True)
    identity_out = output / "identity"
    identity_out.mkdir()
    version = engine.process.run(
        version_argv(plan), identity_out, "version", 30,
        env=engine.env_for(plan["runtime"]), cwd=identity_out,
    )
    require(version.get("exit_status") == 0 and version.get("timed_out") is False and version.get("cleanup_status") == "tracked-processes-stopped", "Joern identity command failed")
    banner = (identity_out / "version.stdout").read_text()
    require(re.search(r"(?<![0-9.])" + re.escape(VERSION) + r"(?![0-9.])", banner), "Joern " + VERSION + " version witness mismatch")
    observed = plan["identity"]
    identity_path = identity_out / "identity.json"
    identity_path.write_text(json.dumps({
        "observed": observed,
        "observed_at_unix_seconds": int(time.time()),
        "command": version,
        "stdout": reference(root, identity_out / "version.stdout"),
    }, indent=2) + "\n")
    population, common_rows, _swift_rows, _, digest = common.load_common_population(root)
    case_paths = {row["id"]: root / row["path"] for row in common_rows}
    run = {
        "schema": "joern-common-run/v0101",
        "plan_sha256": sha(root / plan_path),
        "qualification_sha256": plan["fresh_qualification"]["sha256"],
        "population_sha256": digest,
        "fixture_revision": population["fixture_revision"],
        "identity": observed,
        "identity_witness": reference(root, identity_path),
        "started_at_unix_seconds": int(time.time()),
        "ended_at_unix_seconds": int(time.time()),
        "scored_activation": False,
        "aggregate_resource_qualification": "unavailable",
        "results": [],
    }
    for case_id, case in cases.items():
        require(shutil.disk_usage(root).free >= 40 * 1024**3, "DiskReserveReached")
        selection = plan["cases"][case_id]
        require(selection.get("configuration") == "joern-current108", "unknown Joern configuration")
        leaf = output / case_id
        if selection.get("disposition") == "unsupported":
            decision_ref = unsupported_decisions.get(case_id)
            require(decision_ref is not None, "Joern unsupported case lacks current scope-only provenance")
            disposition = read(bound_file(root, decision_ref))
            historical_ref = historical_unsupported_decisions[case_id]
            decision = read(bound_file(root, historical_ref))
            require(disposition.get("case_id") == case_id and
                    disposition.get("current_identity") == observed and
                    disposition.get("historical_decision") == historical_ref and
                    decision.get("outcome") == "unsupported",
                    "Joern unsupported disposition identity mismatch")
            leaf.mkdir()
            raw = {
                "raw_outcome": "unsupported",
                "state": "unsupported",
                "duration_ms": 0,
                "total_elapsed_seconds": 0,
                "diagnostics": [decision["reason"]],
                "witness_checkpoints": [],
                "executed": False,
                "decision_sha256": decision_ref["sha256"],
                "historical_decision_sha256": historical_ref["sha256"],
                "disposition_sha256": decision_ref["sha256"],
                "unsupported_provenance": {**decision_ref, "case_id": case_id},
                "commands": [],
                "native_outputs": [],
            }
        else:
            capability = capabilities.get(case_id)
            require(capability == EXPECTED_CAPABILITY,
                    "Joern attempted case lacks preflighted immutable capability evidence")
            raw, stop_requested = engine.run_case(root, plan, case_paths[case_id], case, leaf, capability["model_mode"])
            raw["capability"] = dict(capability)
            raw["capability_source"] = {
                **capability_source,
                "case_id": case_id,
            }
        raw.update({
            "schema": "joern-common-raw/v0101",
            "case_id": case_id,
            "plan_sha256": run["plan_sha256"],
            "qualification_sha256": run["qualification_sha256"],
            "population_sha256": digest,
            "fixture_revision": population["fixture_revision"],
            "configuration": selection["configuration"],
            "identity": observed,
        })
        raw_path = leaf / "raw.json"
        raw_path.write_text(json.dumps(raw, indent=2) + "\n")
        run["results"].append({
            "case_id": case_id,
            "configuration": selection["configuration"],
            "raw": reference(root, raw_path),
        })
        run["ended_at_unix_seconds"] = int(time.time())
        (output / "run.json").write_text(json.dumps(run, indent=2) + "\n")
        if selection.get("disposition") == "attempt":
            _require_case_continuation(root, raw, stop_requested)
    require(len(run["results"]) == 108 and {row["case_id"] for row in run["results"]} == set(cases), "Joern common-108 execution incomplete")
    verify_raw_capability_rows(root, plan, run)
    return run

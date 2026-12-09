//! Regression tests for `crate::freeze`.

use crate::adapters::ToolIdentity;
use crate::cases::case_paths;
use crate::freeze::{
    build_freeze_manifest, compile_schema, fixture_revision_for_manifest_cases, git_output,
    parse_raw_evidence_documents, raw_special_outcome, require_merged_freeze_revision,
    validate_adapter_identities, validate_freeze_at, validate_freeze_git_state,
};
use crate::results::generate_results_at;
use crate::runtime::{write_case_phase_timings, write_run_environment};
use crate::tests::support::FreezeFixture;
use crate::tests::support::unique_test_dir;
use anyhow::Context;
use serde_json::{Value, json};
use std::{
    collections::BTreeMap, collections::BTreeSet, fs, path::Path, path::PathBuf, process::Command,
    time::Duration,
};

/// Pre-existing frozen artifacts stay valid: a freeze manifest that binds
/// timing-free raw evidence keeps validating after timing sidecars and an
/// environment stamp appear beside that evidence, because neither is part
/// of the frozen surface.
#[test]
pub(crate) fn validate_freeze_accepts_timing_metadata_beside_frozen_raw_evidence() {
    let fixture = FreezeFixture::new("reached", json!({"findings": []}));
    validate_freeze_at(&fixture.root, &fixture.manifest, false).unwrap();
    let raw_dir = fixture.root.join("reports/raw");
    write_case_phase_timings(
        &raw_dir,
        "test-tool",
        "dfb-taint-test",
        &[("total", Duration::from_millis(75))],
    )
    .unwrap();
    write_run_environment(
        &raw_dir,
        "test-tool",
        &ToolIdentity::new("1.0.0", "test-build-1"),
    )
    .unwrap();
    validate_freeze_at(&fixture.root, &fixture.manifest, false).unwrap();
}

#[test]
pub(crate) fn freeze_schema_is_versioned_and_compiles() {
    let schema = compile_schema(Path::new("schemas/freeze.schema.json")).unwrap();
    let invalid = json!({"schema_version": 2});
    assert!(schema.validate(&invalid).is_err());
}

#[test]
pub(crate) fn freeze_fixture_revision_is_order_independent() {
    let paths = case_paths();
    let selected = paths
        .iter()
        .take(2)
        .map(|path| (path.to_string_lossy().to_string(), path.clone()))
        .collect::<Vec<_>>();
    let mut reversed = selected.clone();
    reversed.reverse();
    assert_eq!(
        fixture_revision_for_manifest_cases(Path::new("."), &selected).unwrap(),
        fixture_revision_for_manifest_cases(Path::new("."), &reversed).unwrap()
    );
}

/// Every normalized report at the freeze's evidence revision must declare
/// the fixture revision it was published under, or that of a run set the
/// freeze binds for it. Reading the frozen revision
/// keeps this invariant meaningful while the working tree prepares the next
/// release's reports; `create_freeze` still refuses reports that predate its
/// selected case population.
#[test]
pub(crate) fn checked_reports_match_the_frozen_fixture_revision() {
    let freeze: Value =
        serde_json::from_str(&fs::read_to_string("reports/freeze.json").unwrap()).unwrap();
    let frozen_revision = freeze["benchmark"]["fixture_revision"].as_str().unwrap();
    let evidence_revision = freeze["benchmark"]["revision"].as_str().unwrap();
    let run_set_revisions = freeze
        .get("report_fixture_sets")
        .and_then(Value::as_array)
        .into_iter()
        .flatten()
        .filter_map(|set| set["fixture_revision"].as_str())
        .collect::<BTreeSet<_>>();
    assert!(
        frozen_revision
            .strip_prefix("sha256:")
            .is_some_and(|digest| digest.len() == 64)
    );
    let frozen_reports = freeze["reports"]
        .as_array()
        .unwrap()
        .iter()
        .map(|report| report["path"].as_str().unwrap())
        .collect::<BTreeSet<_>>();
    assert!(!frozen_reports.is_empty());
    for path in frozen_reports {
        let report_bytes = git_output(
            Path::new("."),
            ["show", &format!("{evidence_revision}:{path}")],
        )
        .unwrap();
        let report: Value = serde_json::from_str(&report_bytes).unwrap();
        let declared = report["fixture_revision"].as_str().unwrap_or_default();
        assert!(
            declared == frozen_revision || run_set_revisions.contains(declared),
            "{path} declares neither the frozen fixture revision nor a bound run set's"
        );
    }
}

#[test]
pub(crate) fn raw_evidence_may_be_one_document_or_json_lines_and_the_audit_reads_both() {
    let single = parse_raw_evidence_documents(br#"{"state": "unsupported"}"#).unwrap();
    assert_eq!(single.len(), 1);
    assert_eq!(
        single.iter().find_map(raw_special_outcome),
        Some("unsupported")
    );

    let lines = parse_raw_evidence_documents(
        b"{\"file_version\":3}\n{\"kind\":\"model\"}\n{\"state\":\"inconclusive\"}\n",
    )
    .unwrap();
    assert_eq!(lines.len(), 3);
    assert_eq!(
        lines.iter().find_map(raw_special_outcome),
        Some("inconclusive")
    );

    let clean =
        parse_raw_evidence_documents(b"{\"file_version\":3}\n{\"kind\":\"issue\"}\n").unwrap();
    assert_eq!(clean.iter().find_map(raw_special_outcome), None);

    assert!(parse_raw_evidence_documents(b"").is_err());
    assert!(parse_raw_evidence_documents(b"{\"a\":1}\nnot json\n").is_err());
}

#[test]
pub(crate) fn raw_special_outcomes_cannot_be_downgraded_to_clean_negatives() {
    assert_eq!(
        raw_special_outcome(&json!({"state": "unsupported"})),
        Some("unsupported")
    );
    assert_eq!(
        raw_special_outcome(&json!({"state": "runner-error"})),
        Some("runner-error")
    );
    assert_eq!(
        raw_special_outcome(&json!({"runs": [{"completion": {"type": "inconclusive"}}]})),
        Some("inconclusive")
    );
    assert_eq!(raw_special_outcome(&json!({"findings": []})), None);
}

#[test]
pub(crate) fn freeze_rejects_missing_raw_evidence() {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    fs::remove_file(&fixture.raw).unwrap();
    assert!(validate_freeze_at(&fixture.root, &fixture.manifest, false).is_err());
}

#[test]
pub(crate) fn freeze_rejects_altered_fixture_bytes() {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    fs::write(fixture.root.join("cases/taint/test/flow.c"), "altered\n").unwrap();
    assert!(validate_freeze_at(&fixture.root, &fixture.manifest, false).is_err());
}

#[test]
pub(crate) fn freeze_rejects_mixed_fixture_revision() {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    let mut report: Value = serde_json::from_slice(&fs::read(&fixture.report).unwrap()).unwrap();
    report["fixture_revision"] =
        json!("sha256:ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff");
    fs::write(&fixture.report, serde_json::to_vec_pretty(&report).unwrap()).unwrap();
    let mut manifest = fixture.read_manifest();
    fixture.refresh_report_digest(&mut manifest);
    fixture.write_manifest(&manifest);
    assert!(validate_freeze_at(&fixture.root, &fixture.manifest, false).is_err());
}

#[test]
pub(crate) fn freeze_rejects_profile_or_track_pooling() {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    let mut manifest = fixture.read_manifest();
    manifest["adapters"][0]["model_profile"] = json!("tool-native");
    manifest["reports"][0]["model_profile"] = json!("tool-native");
    fixture.write_manifest(&manifest);
    assert!(validate_freeze_at(&fixture.root, &fixture.manifest, false).is_err());

    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    let mut manifest = fixture.read_manifest();
    manifest["adapters"][0]["track"] = json!("value-flow");
    manifest["reports"][0]["track"] = json!("value-flow");
    fixture.write_manifest(&manifest);
    assert!(validate_freeze_at(&fixture.root, &fixture.manifest, false).is_err());
}

#[test]
pub(crate) fn freeze_rejects_special_outcome_downgrade() {
    let fixture = FreezeFixture::new("unsupported", json!({"state": "unsupported"}));
    let mut report: Value = serde_json::from_slice(&fs::read(&fixture.report).unwrap()).unwrap();
    report["results"][0]["outcome"] = json!("not-reached");
    fs::write(&fixture.report, serde_json::to_vec_pretty(&report).unwrap()).unwrap();
    let mut manifest = fixture.read_manifest();
    manifest["reports"][0]["outcomes"][0]["outcome"] = json!("not-reached");
    fixture.refresh_report_digest(&mut manifest);
    fixture.write_manifest(&manifest);
    assert!(validate_freeze_at(&fixture.root, &fixture.manifest, false).is_err());
}

#[test]
pub(crate) fn release_freeze_rejects_placeholder_analyzer_identity() {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    let manifest = fixture.read_manifest();
    let mut adapters = BTreeMap::new();
    adapters.insert("test".to_string(), &manifest["adapters"][0]);
    let mut release = manifest["adapters"][0].clone();
    release["tool_version"] = json!("unknown");
    let mut release_adapters = BTreeMap::new();
    release_adapters.insert("test".to_string(), &release);
    assert!(validate_adapter_identities("release", &release_adapters).is_err());
    assert!(validate_adapter_identities("development", &adapters).is_ok());
}

#[test]
pub(crate) fn freeze_rejects_dirty_checkout_state() {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    assert!(
        Command::new("git")
            .args(["init", "-q"])
            .current_dir(&fixture.root)
            .status()
            .unwrap()
            .success()
    );
    assert!(
        Command::new("git")
            .args(["add", "."])
            .current_dir(&fixture.root)
            .status()
            .unwrap()
            .success()
    );
    assert!(
        Command::new("git")
            .args([
                "-c",
                "user.email=dataflowbench-test@example.invalid",
                "-c",
                "user.name=DataFlowBench Test",
                "-c",
                "commit.gpgsign=false",
                "commit",
                "-qm",
                "fixture"
            ])
            .current_dir(&fixture.root)
            .status()
            .unwrap()
            .success()
    );
    let revision = git_output(&fixture.root, ["rev-parse", "HEAD"]).unwrap();
    assert!(
        validate_freeze_git_state(&fixture.root, &revision, "development", "development").is_ok()
    );
    fs::write(fixture.root.join("dirty.txt"), "dirty\n").unwrap();
    assert!(
        validate_freeze_git_state(&fixture.root, &revision, "development", "development").is_err()
    );
}

#[test]
pub(crate) fn create_freeze_manifest_matches_validated_fixture() {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    let manifest = build_freeze_manifest(
        &fixture.root,
        &[PathBuf::from("reports/test.json")],
        "development",
        "development",
        &"a".repeat(40),
    )
    .unwrap();
    // The assembler reconstructs the hand-built fixture manifest exactly.
    assert_eq!(manifest, fixture.read_manifest());
    let assembled = fixture.root.join("reports/assembled.json");
    fs::write(&assembled, serde_json::to_vec_pretty(&manifest).unwrap()).unwrap();
    validate_freeze_at(&fixture.root, &assembled, false).unwrap();
}

#[test]
pub(crate) fn create_freeze_rejects_stale_fixture_bytes() {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    fs::write(fixture.root.join("cases/taint/test/flow.c"), "altered\n").unwrap();
    let error = build_freeze_manifest(
        &fixture.root,
        &[PathBuf::from("reports/test.json")],
        "development",
        "development",
        &"a".repeat(40),
    )
    .unwrap_err()
    .to_string();
    assert!(error.contains("re-run the adapters"), "{error}");
}

/// Freeze assembly must discover the full pinned common population, including
/// Swift v3 cases stored outside `cases/`, and retain the population's exact
/// union check when one of those cases is omitted.
#[test]
pub(crate) fn create_freeze_manifest_covers_named_common1108_and_rejects_omission() {
    const CHILD: &str = "DFB_FREEZE_COMMON1108_TEST_CHILD";
    if std::env::var_os(CHILD).is_none() {
        let root = unique_test_dir("freeze-common1108");
        copy_directory(Path::new("cases"), &root.join("cases")).unwrap();
        copy_directory(
            Path::new("populations/swift-opaque-v3"),
            &root.join("populations/swift-opaque-v3"),
        )
        .unwrap();
        let status = Command::new(std::env::current_exe().unwrap())
            .args([
                "--exact",
                "tests::freeze::create_freeze_manifest_covers_named_common1108_and_rejects_omission",
            ])
            .current_dir(&root)
            .env(CHILD, "1")
            .status()
            .unwrap();
        fs::remove_dir_all(&root).unwrap();
        assert!(status.success());
        return;
    }

    crate::population::initialize(Some("v0.9.0")).unwrap();
    let paths = case_paths();
    assert_eq!(paths.len(), 1108);
    let cases = paths
        .iter()
        .map(|path| {
            let value: Value = serde_json::from_slice(&fs::read(path).unwrap()).unwrap();
            (
                value["id"].as_str().unwrap().to_string(),
                path.clone(),
                value,
            )
        })
        .collect::<Vec<_>>();
    let revision_paths = cases
        .iter()
        .map(|(_, path, _)| (path.to_string_lossy().replace('\\', "/"), path.clone()))
        .collect::<Vec<_>>();
    let full_revision =
        fixture_revision_for_manifest_cases(Path::new("."), &revision_paths).unwrap();
    let full_reports = write_common1108_reports("full", &cases, &full_revision);
    let manifest = build_freeze_manifest(
        Path::new("."),
        &full_reports,
        "development",
        "development",
        &"a".repeat(40),
    )
    .unwrap();
    assert_eq!(manifest["cases"].as_array().unwrap().len(), 1108);
    let selected_ids = manifest["cases"]
        .as_array()
        .unwrap()
        .iter()
        .map(|case| case["id"].as_str().unwrap())
        .collect::<BTreeSet<_>>();
    assert_eq!(selected_ids.len(), 1108);
    for id in [
        "dfb-taint-swift-model-propagator-position-negative",
        "dfb-taint-swift-model-propagator-position-positive",
        "dfb-taint-swift-model-opaque-propagator-negative",
        "dfb-taint-swift-model-opaque-propagator-positive",
    ] {
        assert!(selected_ids.contains(id), "full freeze omitted {id}");
        let frozen = manifest["cases"]
            .as_array()
            .unwrap()
            .iter()
            .find(|case| case["id"] == id)
            .unwrap();
        assert!(
            frozen["path"]
                .as_str()
                .unwrap()
                .starts_with("populations/swift-opaque-v3/")
        );
        assert_eq!(frozen["fixture_digests"].as_array().unwrap().len(), 1);
    }

    let omitted_id = "dfb-taint-swift-model-opaque-propagator-positive";
    let reduced = cases
        .iter()
        .filter(|(id, _, _)| id != omitted_id)
        .cloned()
        .collect::<Vec<_>>();
    let reduced_paths = reduced
        .iter()
        .map(|(_, path, _)| (path.to_string_lossy().replace('\\', "/"), path.clone()))
        .collect::<Vec<_>>();
    let reduced_revision =
        fixture_revision_for_manifest_cases(Path::new("."), &reduced_paths).unwrap();
    let reduced_reports = write_common1108_reports("omitted", &reduced, &reduced_revision);
    let error = build_freeze_manifest(
        Path::new("."),
        &reduced_reports,
        "development",
        "development",
        &"a".repeat(40),
    )
    .unwrap_err()
    .to_string();
    assert!(
        error.contains("missing=[\"dfb-taint-swift-model-opaque-propagator-positive\"]"),
        "{error}"
    );
}

/// Precision-gap cases live under `populations/precision-gaps-v1`, outside
/// `cases/`. Freeze assembly must index the same roots as canonical case
/// discovery, or a report over a gap case fails as an unknown case.
#[test]
pub(crate) fn create_freeze_manifest_binds_precision_gap_case() -> anyhow::Result<()> {
    const CASE_DIR: &str =
        "populations/precision-gaps-v1/cases/taint/c/constant-string-selector-negative";
    const CASE_ID: &str = "dfb-taint-c-constant-string-selector-negative";
    let case_relative = format!("{CASE_DIR}/case.json");
    let root = unique_test_dir("freeze-precision-gap");
    let manifest = freeze_single_precision_gap_case(&root, CASE_DIR, CASE_ID, &case_relative);
    fs::remove_dir_all(&root)?;
    let manifest = manifest?;

    let cases = manifest["cases"]
        .as_array()
        .context("manifest cases must be an array")?;
    assert_eq!(cases.len(), 1);
    assert_eq!(cases[0]["id"], CASE_ID);
    assert_eq!(cases[0]["path"], case_relative.as_str());
    assert_eq!(cases[0]["score_tier"], "core");
    assert_eq!(cases[0]["scoring_tier"], "precision-gap");
    assert_eq!(manifest["claim"]["score_tiers"], json!(["precision-gap"]));
    assert_eq!(
        cases[0]["fixture_digests"].as_array().map(Vec::len),
        Some(1)
    );
    assert_eq!(manifest["reports"][0]["case_ids"], json!([CASE_ID]));
    Ok(())
}

/// A precision-gap case keeps its declared `core` tier (its bytes are bound by
/// the case-set digest), but the freeze states `scoring_tier: precision-gap`,
/// validation re-derives it from the path, and generated results report the
/// case in its own `precision-gap` section rather than in `core`.
#[test]
pub(crate) fn precision_gap_case_validates_and_scores_in_its_own_tier() -> anyhow::Result<()> {
    const CASE_DIR: &str =
        "populations/precision-gaps-v1/cases/taint/c/constant-string-selector-negative";
    const CASE_ID: &str = "dfb-taint-c-constant-string-selector-negative";
    let case_relative = format!("{CASE_DIR}/case.json");
    let root = unique_test_dir("freeze-precision-gap-results");
    let outcome = (|| -> anyhow::Result<()> {
        fs::create_dir_all(root.join("schemas"))?;
        for schema in [
            "case.schema.json",
            "result.schema.json",
            "freeze.schema.json",
        ] {
            fs::copy(
                Path::new("schemas").join(schema),
                root.join("schemas").join(schema),
            )?;
        }
        let manifest = freeze_single_precision_gap_case(&root, CASE_DIR, CASE_ID, &case_relative)?;
        let manifest_path = root.join("reports/freeze.json");
        let write = |manifest: &Value| -> anyhow::Result<()> {
            Ok(fs::write(
                &manifest_path,
                serde_json::to_vec_pretty(manifest)?,
            )?)
        };
        write(&manifest)?;
        validate_freeze_at(&root, &manifest_path, false)?;

        let output = root.join("generated");
        generate_results_at(&root, &manifest_path, &output, false, false)?;
        let results: Value = serde_json::from_slice(&fs::read(output.join("results.json"))?)?;
        let tiers = &results["scorecards"][0]["languages"][0]["score_tiers"];
        assert_eq!(tiers.as_array().map(Vec::len), Some(1));
        assert_eq!(tiers[0]["score_tier"], "precision-gap");
        assert_eq!(tiers[0]["scored"], true);
        assert_eq!(tiers[0]["cases"][0]["case_id"], CASE_ID);

        // The derived tier is mandatory and cannot be dropped or restated.
        let mut missing = manifest.clone();
        missing["cases"][0]
            .as_object_mut()
            .context("case entry")?
            .remove("scoring_tier");
        write(&missing)?;
        let error = validate_freeze_at(&root, &manifest_path, false)
            .unwrap_err()
            .to_string();
        assert!(error.contains("scores as \"precision-gap\""), "{error}");
        let mut restated = manifest.clone();
        restated["cases"][0]["scoring_tier"] = json!("core");
        write(&restated)?;
        assert!(validate_freeze_at(&root, &manifest_path, false).is_err());
        Ok(())
    })();
    fs::remove_dir_all(&root)?;
    outcome
}

/// A report run over the canonical tree declares the revision of every
/// canonical case, not of the cases a freeze later selects from it. The
/// freeze binds that wider run set by path and re-derives its revision from
/// current bytes, so a change to an unselected member still fails validation.
#[test]
pub(crate) fn freeze_binds_a_report_run_over_a_wider_canonical_set() -> anyhow::Result<()> {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    let mut other: Value =
        serde_json::from_slice(&fs::read(fixture.root.join("cases/taint/test/case.json"))?)?;
    other["id"] = json!("dfb-taint-other");
    fs::create_dir_all(fixture.root.join("cases/taint/other"))?;
    fs::write(
        fixture.root.join("cases/taint/other/case.json"),
        serde_json::to_vec_pretty(&other)?,
    )?;
    fs::write(
        fixture.root.join("cases/taint/other/flow.c"),
        "/* DFB-SOURCE: input DFB-SINK: sink */\n",
    )?;
    let canonical_paths = ["cases/taint/other/case.json", "cases/taint/test/case.json"];
    let canonical_revision = fixture_revision_for_manifest_cases(
        &fixture.root,
        &canonical_paths.map(|path| (path.to_string(), fixture.root.join(path))),
    )?;
    let mut report: Value = serde_json::from_slice(&fs::read(&fixture.report)?)?;
    let selected_revision = report["fixture_revision"].clone();
    report["fixture_revision"] = json!(canonical_revision);
    fs::write(&fixture.report, serde_json::to_vec_pretty(&report)?)?;

    let manifest = build_freeze_manifest(
        &fixture.root,
        &[PathBuf::from("reports/test.json")],
        "development",
        "development",
        &"a".repeat(40),
    )?;
    assert_eq!(manifest["benchmark"]["fixture_revision"], selected_revision);
    assert_eq!(
        manifest["report_fixture_sets"],
        json!([{
            "fixture_revision": canonical_revision,
            "source": "canonical",
            "case_paths": canonical_paths,
        }])
    );
    fixture.write_manifest(&manifest);
    validate_freeze_at(&fixture.root, &fixture.manifest, false)?;

    let mut unbound = manifest.clone();
    if let Some(object) = unbound.as_object_mut() {
        object.remove("report_fixture_sets");
    }
    fixture.write_manifest(&unbound);
    let Err(error) = validate_freeze_at(&fixture.root, &fixture.manifest, false) else {
        anyhow::bail!("a report fixture revision without its bound set validated");
    };
    assert!(
        error.to_string().contains("mixed fixture revision"),
        "{error}"
    );

    fixture.write_manifest(&manifest);
    fs::write(fixture.root.join("cases/taint/other/flow.c"), "altered\n")?;
    let Err(error) = validate_freeze_at(&fixture.root, &fixture.manifest, false) else {
        anyhow::bail!("an altered run-set member validated");
    };
    assert!(
        format!("{error:#}").contains("does not match its case and fixture bytes"),
        "{error:#}"
    );

    // A run-set member that is no longer a valid case is reported, not hashed,
    // both when validating and when building.
    other
        .as_object_mut()
        .map(|case| case.remove("fixture_files"));
    fs::write(
        fixture.root.join("cases/taint/other/case.json"),
        serde_json::to_vec_pretty(&other)?,
    )?;
    let Err(error) = validate_freeze_at(&fixture.root, &fixture.manifest, false) else {
        anyhow::bail!("a malformed run-set member validated");
    };
    assert!(format!("{error:#}").contains("fixture_files"), "{error:#}");
    let Err(error) = build_freeze_manifest(
        &fixture.root,
        &[PathBuf::from("reports/test.json")],
        "development",
        "development",
        &"a".repeat(40),
    ) else {
        anyhow::bail!("a freeze was built over a malformed canonical case");
    };
    assert!(format!("{error:#}").contains("fixture_files"), "{error:#}");
    Ok(())
}

/// Reports run with `--population v0.9.0` (as v0.10.0's Swift lanes were)
/// declare that pinned population's revision. A freeze that mixes them with
/// canonical-tree reports binds the population as the report's run set, and
/// refuses a report whose cases fall outside it.
#[test]
pub(crate) fn freeze_binds_a_report_run_over_a_pinned_population() -> anyhow::Result<()> {
    let root = unique_test_dir("freeze-population-run-set");
    let outcome = freeze_population_run_set(&root);
    fs::remove_dir_all(&root)?;
    outcome
}

/// A case outside the precision-gap root scores under its declared tier, so
/// a stated `scoring_tier` there is rejected rather than silently relabelling
/// the case.
#[test]
pub(crate) fn freeze_rejects_scoring_tier_on_a_case_outside_precision_gaps() -> anyhow::Result<()> {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    validate_freeze_at(&fixture.root, &fixture.manifest, false)?;
    let mut manifest = fixture.read_manifest();
    manifest["cases"][0]["scoring_tier"] = json!("precision-gap");
    manifest["claim"]["score_tiers"] = json!(["precision-gap"]);
    fixture.write_manifest(&manifest);
    let error = validate_freeze_at(&fixture.root, &fixture.manifest, false)
        .unwrap_err()
        .to_string();
    assert!(
        error.contains("dfb-taint-test states scoring tier"),
        "{error}"
    );
    Ok(())
}

fn freeze_population_run_set(root: &Path) -> anyhow::Result<()> {
    for directory in [
        "cases",
        "populations/swift-opaque-v3",
        "populations/precision-gaps-v1",
    ] {
        copy_directory(Path::new(directory), &root.join(directory))?;
    }
    fs::create_dir_all(root.join("schemas"))?;
    for schema in [
        "case.schema.json",
        "result.schema.json",
        "freeze.schema.json",
    ] {
        fs::copy(
            Path::new("schemas").join(schema),
            root.join("schemas").join(schema),
        )?;
    }
    let population: Value = serde_json::from_slice(&fs::read("populations/v0.9.0.json")?)?;
    let population_revision = population["fixture_revision"]
        .as_str()
        .context("population revision")?;
    let swift_ids = ["positive", "negative"]
        .map(|polarity| format!("dfb-taint-swift-alias-propagation-{polarity}"));
    write_synthetic_report(root, "swift", population_revision, &swift_ids)?;

    let manifest = build_freeze_manifest(
        root,
        &[PathBuf::from("reports/swift.json")],
        "development",
        "development",
        &"a".repeat(40),
    )?;
    let sets = manifest["report_fixture_sets"]
        .as_array()
        .context("report fixture sets")?;
    assert_eq!(sets.len(), 1);
    assert_eq!(sets[0]["source"], "population:v0.9.0");
    assert_eq!(sets[0]["fixture_revision"], population_revision);
    assert_eq!(sets[0]["case_paths"].as_array().map(Vec::len), Some(1108));
    assert_ne!(
        manifest["benchmark"]["fixture_revision"],
        population_revision
    );
    let manifest_path = root.join("reports/freeze.json");
    fs::write(&manifest_path, serde_json::to_vec_pretty(&manifest)?)?;
    validate_freeze_at(root, &manifest_path, false)?;

    let gap_id = "dfb-taint-swift-constant-string-selector-negative";
    write_synthetic_report(root, "gap", population_revision, &[gap_id.to_string()])?;
    let error = build_freeze_manifest(
        root,
        &[PathBuf::from("reports/gap.json")],
        "development",
        "development",
        &"a".repeat(40),
    )
    .unwrap_err()
    .to_string();
    assert!(
        error.contains("population:v0.9.0") && error.contains(gap_id),
        "{error}"
    );
    Ok(())
}

/// A rerun on the corrected A41 pairs declares the revision of current
/// discovery, which leaves out the superseded pairs. A freeze resolves it as
/// the canonical set, and refuses to hold a superseded case beside its
/// replacement.
#[test]
pub(crate) fn freeze_binds_a_rerun_over_the_superseding_corpus() -> anyhow::Result<()> {
    let root = unique_test_dir("freeze-supersession-run-set");
    let outcome = freeze_supersession_run_set(&root);
    fs::remove_dir_all(&root)?;
    outcome
}

fn freeze_supersession_run_set(root: &Path) -> anyhow::Result<()> {
    for directory in crate::cases::CASE_ROOTS {
        copy_directory(Path::new(directory), &root.join(directory))?;
    }
    fs::create_dir_all(root.join("schemas"))?;
    for schema in [
        "case.schema.json",
        "result.schema.json",
        "freeze.schema.json",
    ] {
        fs::copy(
            Path::new("schemas").join(schema),
            root.join("schemas").join(schema),
        )?;
    }
    let canonical_revision = crate::cases::fixture_revision()?;
    let replacement_ids = ["positive", "negative"]
        .map(|polarity| format!("dfb-taint-go-closure-capture-entry-{polarity}"));
    write_synthetic_report(root, "go", &canonical_revision, &replacement_ids)?;
    let manifest = build_freeze_manifest(
        root,
        &[PathBuf::from("reports/go.json")],
        "development",
        "development",
        &"a".repeat(40),
    )?;
    let sets = manifest["report_fixture_sets"]
        .as_array()
        .context("report fixture sets")?;
    assert_eq!(sets.len(), 1);
    assert_eq!(sets[0]["source"], "canonical");
    assert_eq!(sets[0]["fixture_revision"], canonical_revision.as_str());
    assert_eq!(
        sets[0]["case_paths"].as_array().map(Vec::len),
        Some(crate::cases::all_case_paths().len())
    );

    let population: Value = serde_json::from_slice(&fs::read("populations/v0.9.0.json")?)?;
    let population_revision = population["fixture_revision"]
        .as_str()
        .context("population revision")?;
    let superseded_ids =
        ["positive", "negative"].map(|polarity| format!("dfb-taint-go-closure-capture-{polarity}"));
    write_synthetic_report(root, "go-v090", population_revision, &superseded_ids)?;
    let error = build_freeze_manifest(
        root,
        &[
            PathBuf::from("reports/go.json"),
            PathBuf::from("reports/go-v090.json"),
        ],
        "development",
        "development",
        &"a".repeat(40),
    )
    .unwrap_err()
    .to_string();
    assert!(
        error.contains("superseded cases and their replacements"),
        "{error}"
    );
    Ok(())
}

/// Write `reports/<name>.json`, an inconclusive synthetic report over
/// `case_ids` that declares `fixture_revision`.
fn write_synthetic_report(
    root: &Path,
    name: &str,
    fixture_revision: &str,
    case_ids: &[String],
) -> anyhow::Result<()> {
    let raw_path = format!("reports/raw/{name}.json");
    fs::create_dir_all(root.join("reports/raw"))?;
    fs::write(root.join(&raw_path), b"{}\n")?;
    let results = case_ids
        .iter()
        .map(|case_id| {
            json!({
                "case_id": case_id,
                "outcome": "inconclusive",
                "source_anchors": [],
                "sink_anchors": [],
                "witness_checkpoints": [],
                "diagnostics": [],
                "duration_ms": 0,
                "peak_memory_mb": null,
                "raw_output": raw_path,
            })
        })
        .collect::<Vec<_>>();
    fs::write(
        root.join(format!("reports/{name}.json")),
        serde_json::to_vec_pretty(&json!({
            "schema_version": 1,
            "tool": "synthetic-freeze-test",
            "tool_version": "1.0.0",
            "tool_build_identity": "synthetic-test-build",
            "adapter_version": "1.0.0",
            "configuration_hash": "0".repeat(64),
            "fixture_revision": fixture_revision,
            "started_at_unix_seconds": 1,
            "ended_at_unix_seconds": 2,
            "cold_or_warm": "cold",
            "results": results,
        }))?,
    )?;
    Ok(())
}

/// Copy one precision-gap case into `root`, write a synthetic normalized
/// report over it, and assemble a development freeze manifest from that report.
fn freeze_single_precision_gap_case(
    root: &Path,
    case_dir: &str,
    case_id: &str,
    case_relative: &str,
) -> anyhow::Result<Value> {
    fs::create_dir_all(root.join("cases"))?;
    copy_directory(Path::new(case_dir), &root.join(case_dir))?;
    let case: Value = serde_json::from_slice(&fs::read(root.join(case_relative))?)?;
    assert_eq!(case["id"], case_id);
    let fixture_revision = fixture_revision_for_manifest_cases(
        root,
        &[(case_relative.to_string(), root.join(case_relative))],
    )?;

    let raw_path = "reports/raw/gap.json";
    fs::create_dir_all(root.join("reports/raw"))?;
    fs::write(root.join(raw_path), b"{}\n")?;
    fs::write(
        root.join("reports/gap.json"),
        serde_json::to_vec_pretty(&json!({
            "schema_version": 1,
            "tool": "synthetic-freeze-test",
            "tool_version": "1.0.0",
            "tool_build_identity": "synthetic-test-build",
            "adapter_version": "1.0.0",
            "configuration_hash": "0".repeat(64),
            "fixture_revision": fixture_revision,
            "started_at_unix_seconds": 1,
            "ended_at_unix_seconds": 2,
            "cold_or_warm": "cold",
            "results": [{
                "case_id": case_id,
                "outcome": "inconclusive",
                "source_anchors": [],
                "sink_anchors": [],
                "witness_checkpoints": [],
                "diagnostics": [],
                "duration_ms": 0,
                "peak_memory_mb": null,
                "raw_output": raw_path,
            }],
        }))?,
    )?;

    build_freeze_manifest(
        root,
        &[PathBuf::from("reports/gap.json")],
        "development",
        "development",
        &"a".repeat(40),
    )
}

fn copy_directory(source: &Path, destination: &Path) -> std::io::Result<()> {
    fs::create_dir_all(destination)?;
    for entry in fs::read_dir(source)? {
        let entry = entry?;
        let target = destination.join(entry.file_name());
        if entry.file_type()?.is_dir() {
            copy_directory(&entry.path(), &target)?;
        } else {
            fs::copy(entry.path(), target)?;
        }
    }
    Ok(())
}

fn write_common1108_reports(
    label: &str,
    cases: &[(String, PathBuf, Value)],
    fixture_revision: &str,
) -> Vec<PathBuf> {
    let mut partitions = BTreeMap::<(String, String), Vec<&(String, PathBuf, Value)>>::new();
    for case in cases {
        partitions
            .entry((
                case.2["track"].as_str().unwrap().to_string(),
                case.2["model_profile"].as_str().unwrap().to_string(),
            ))
            .or_default()
            .push(case);
    }

    let mut reports = Vec::new();
    for ((track, profile), cases) in partitions {
        let adapter = format!("{track}-{profile}");
        let report_path = PathBuf::from(format!("reports/freeze-{label}/{adapter}.json"));
        let raw_path = format!("reports/raw/freeze-{label}/{adapter}.json");
        fs::create_dir_all(Path::new(&raw_path).parent().unwrap()).unwrap();
        fs::write(&raw_path, b"{}\n").unwrap();
        let mut results = Vec::new();
        for (case_id, _, _) in cases {
            results.push(json!({
                "case_id": case_id,
                "outcome": "inconclusive",
                "source_anchors": [],
                "sink_anchors": [],
                "witness_checkpoints": [],
                "diagnostics": [],
                "duration_ms": 0,
                "peak_memory_mb": null,
                "raw_output": raw_path,
            }));
        }
        fs::create_dir_all(report_path.parent().unwrap()).unwrap();
        fs::write(
            &report_path,
            serde_json::to_vec_pretty(&json!({
                "schema_version": 1,
                "tool": "synthetic-freeze-test",
                "tool_version": "1.0.0",
                "tool_build_identity": "synthetic-test-build",
                "adapter_version": "1.0.0",
                "configuration_hash": "0".repeat(64),
                "fixture_revision": fixture_revision,
                "started_at_unix_seconds": 1,
                "ended_at_unix_seconds": 2,
                "cold_or_warm": "cold",
                "results": results,
            }))
            .unwrap(),
        )
        .unwrap();
        reports.push(report_path);
    }
    reports
}

#[test]
pub(crate) fn freeze_git_state_accepts_ancestor_revisions_and_containing_tags() {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    let run_git = |args: &[&str]| {
        assert!(
            Command::new("git")
                .args([
                    "-c",
                    "user.email=dataflowbench-test@example.invalid",
                    "-c",
                    "user.name=DataFlowBench Test",
                    "-c",
                    "commit.gpgsign=false",
                    "-c",
                    "tag.gpgsign=false",
                ])
                .args(args)
                .current_dir(&fixture.root)
                .status()
                .unwrap()
                .success()
        );
    };
    run_git(&["init", "-q"]);
    run_git(&["add", "."]);
    run_git(&["commit", "-qm", "evidence"]);
    let evidence = git_output(&fixture.root, ["rev-parse", "HEAD"]).unwrap();
    fs::write(fixture.root.join("later.txt"), "later\n").unwrap();
    run_git(&["add", "."]);
    run_git(&["commit", "-qm", "manifest"]);
    let head = git_output(&fixture.root, ["rev-parse", "HEAD"]).unwrap();

    // The evidence commit validates as an ancestor of HEAD.
    validate_freeze_git_state(&fixture.root, &evidence, "development", "development").unwrap();
    assert!(
        validate_freeze_git_state(&fixture.root, &"b".repeat(40), "development", "development")
            .is_err()
    );

    // A release tag must contain the frozen evidence revision.
    run_git(&["tag", "v0.1.0"]);
    validate_freeze_git_state(&fixture.root, &evidence, "v0.1.0", "release").unwrap();
    run_git(&["tag", "v0.0.1", &evidence]);
    assert!(validate_freeze_git_state(&fixture.root, &head, "v0.0.1", "release").is_err());
}

#[test]
pub(crate) fn freeze_rejects_non_ancestor_without_committed_history_migration_manifest() {
    let (root, old_revision) = make_history_migration_fixture(false, false);
    let error = validate_freeze_git_state(&root, &old_revision, "development", "development")
        .unwrap_err()
        .to_string();
    assert!(error.contains("not checkout HEAD"), "{error}");
}

#[test]
pub(crate) fn freeze_rejects_invalid_historical_lineage_helper_response() {
    let (root, old_revision) = make_history_migration_fixture(true, false);
    let error = validate_freeze_git_state(&root, &old_revision, "development", "development")
        .unwrap_err()
        .to_string();
    assert!(error.contains("invalid proof"), "{error}");
}

#[test]
pub(crate) fn freeze_accepts_exact_historical_lineage_proof_and_preserved_release_tag() {
    let (root, old_revision) = make_history_migration_fixture(true, true);
    validate_freeze_git_state(&root, &old_revision, "v0.9.0", "release").unwrap();
}

/// Build a tiny orphaned-main fixture for the explicit historical-evidence
/// fallback. The helper stub exercises only the Rust-to-helper protocol; the
/// helper's own tests cover bundle and tree-integrity verification.
fn make_history_migration_fixture(with_manifest: bool, valid_proof: bool) -> (PathBuf, String) {
    let root = unique_test_dir("freeze-history-migration");
    fs::create_dir_all(&root).unwrap();
    let run_git = |args: &[&str]| {
        assert!(
            Command::new("git")
                .args([
                    "-c",
                    "user.email=dataflowbench-test@example.invalid",
                    "-c",
                    "user.name=DataFlowBench Test",
                    "-c",
                    "commit.gpgsign=false",
                    "-c",
                    "tag.gpgsign=false",
                ])
                .args(args)
                .current_dir(&root)
                .status()
                .unwrap()
                .success(),
            "git command failed: {args:?}"
        );
    };

    run_git(&["init", "-q", "--initial-branch=main"]);
    fs::write(root.join("evidence.txt"), "original evidence\n").unwrap();
    run_git(&["add", "."]);
    run_git(&["commit", "-qm", "original evidence"]);
    let old_revision = git_output(&root, ["rev-parse", "HEAD"]).unwrap();
    run_git(&["tag", "v0.9.0"]);
    run_git(&["checkout", "--orphan", "rewritten-main"]);

    fs::create_dir_all(root.join("scripts")).unwrap();
    fs::create_dir_all(root.join("evidence-archives/main-before-20261026")).unwrap();
    let original_main = "1111111111111111111111111111111111111111";
    let rewritten_base = "2222222222222222222222222222222222222222";
    let helper = format!(
        "import json, sys\nargs = sys.argv[1:]\nrevision = args[args.index('--revision') + 1]\nrelease = args[args.index('--release') + 1]\nprint(json.dumps({{'verified': {}, 'revision': revision, 'release': release, 'original_main': '{}', 'rewritten_base': '{}'}}))\n",
        if valid_proof { "True" } else { "False" },
        original_main,
        rewritten_base
    );
    fs::write(root.join("scripts/historical_evidence.py"), helper).unwrap();
    if with_manifest {
        fs::write(
            root.join("evidence-archives/main-before-20261026/manifest.json"),
            serde_json::to_vec(&json!({
                "original_main": original_main,
                "rewritten_base": rewritten_base,
            }))
            .unwrap(),
        )
        .unwrap();
    }
    run_git(&["add", "."]);
    run_git(&["commit", "-qm", "rewritten main"]);
    (root, old_revision)
}

#[test]
pub(crate) fn generate_results_requires_a_valid_freeze() {
    let fixture = FreezeFixture::new("reached", json!({"state": "complete"}));
    fs::write(fixture.root.join("cases/taint/test/flow.c"), "altered\n").unwrap();
    let output = fixture.root.join("generated");
    assert!(generate_results_at(&fixture.root, &fixture.manifest, &output, false, false).is_err());
    assert!(!output.exists());
}

/// The failure this guards against is the one that broke `main`: an
/// amendment pull request that committed evidence and ran `create-freeze`
/// on the same branch recorded the branch commit, which the squash merge
/// then discarded, leaving every later `validate-freeze` unable to resolve
/// the frozen revision.
#[test]
pub(crate) fn freeze_revision_must_be_reachable_from_main() {
    let root = unique_test_dir("dataflowbench-merged-revision-test");
    fs::create_dir_all(&root).unwrap();
    let run_git = |args: &[&str]| {
        assert!(
            Command::new("git")
                .args([
                    "-c",
                    "user.email=dataflowbench-test@example.invalid",
                    "-c",
                    "user.name=DataFlowBench Test",
                    "-c",
                    "commit.gpgsign=false",
                ])
                .args(args)
                .current_dir(&root)
                .status()
                .unwrap()
                .success()
        );
    };

    // Without an integration branch there is nothing to compare against,
    // so the guard defers to validation rather than blocking the freeze.
    run_git(&["init", "-q", "--initial-branch=trunk"]);
    fs::write(root.join("evidence.txt"), "evidence\n").unwrap();
    run_git(&["add", "."]);
    run_git(&["commit", "-qm", "evidence"]);
    let merged = git_output(&root, ["rev-parse", "HEAD"]).unwrap();
    require_merged_freeze_revision(&root, &merged).unwrap();

    // On `main` itself, both the tip and its ancestors are reachable.
    run_git(&["branch", "-m", "main"]);
    require_merged_freeze_revision(&root, &merged).unwrap();
    fs::write(root.join("more.txt"), "more\n").unwrap();
    run_git(&["add", "."]);
    run_git(&["commit", "-qm", "more evidence"]);
    require_merged_freeze_revision(&root, &merged).unwrap();

    // A commit that lives only on a pull-request branch is refused: the
    // squash merge would discard it and orphan the recorded revision.
    run_git(&["checkout", "-q", "-b", "amendment"]);
    fs::write(root.join("unmerged.txt"), "unmerged\n").unwrap();
    run_git(&["add", "."]);
    run_git(&["commit", "-qm", "unmerged evidence"]);
    let unmerged = git_output(&root, ["rev-parse", "HEAD"]).unwrap();
    let error = require_merged_freeze_revision(&root, &unmerged)
        .unwrap_err()
        .to_string();
    assert!(error.contains("not reachable from main"), "{error}");
    assert!(error.contains("squash-merged"), "{error}");

    fs::remove_dir_all(&root).unwrap();
}

/// Exercise Python's real normal-report exporter against all 108 pinned Swift
/// cases, then validate the emitted reports through the existing Rust freeze
/// boundary. These synthetic records never claim an analyzer run or release.
#[test]
pub(crate) fn freeze_accepts_full_swift_inconclusive_export_without_promoting_outcomes() {
    let root = unique_test_dir("swift-normal-report-freeze");
    let output = Command::new("python3")
        .arg("scripts/test-swift-normal-reports-v1.py")
        .arg("--freeze-fixture")
        .arg(&root)
        .output()
        .expect("run synthetic Swift report exporter");
    assert!(
        output.status.success(),
        "synthetic exporter failed: {}",
        String::from_utf8_lossy(&output.stderr)
    );
    let manifest_path = root.join("reports/freeze.json");
    validate_freeze_at(&root, &manifest_path, false).unwrap();
    let manifest: Value = serde_json::from_slice(&fs::read(&manifest_path).unwrap()).unwrap();
    assert_eq!(manifest["cases"].as_array().unwrap().len(), 108);
    assert_eq!(manifest["reports"].as_array().unwrap().len(), 5);
    assert!(
        manifest["reports"]
            .as_array()
            .unwrap()
            .iter()
            .all(|report| {
                report["outcomes"]
                    .as_array()
                    .unwrap()
                    .iter()
                    .all(|row| row["outcome"] == "inconclusive")
            })
    );
    // A consistently rehashed report/freeze cannot turn incomplete raw evidence
    // into a decided negative. This tests semantics, not just digest rejection.
    let mut changed = manifest.clone();
    let report_path = root.join(changed["reports"][0]["path"].as_str().unwrap());
    let mut report: Value = serde_json::from_slice(&fs::read(&report_path).unwrap()).unwrap();
    report["results"][0]["outcome"] = json!("not-reached");
    let case_id = report["results"][0]["case_id"].clone();
    for row in changed["reports"][0]["outcomes"].as_array_mut().unwrap() {
        if row["case_id"] == case_id {
            row["outcome"] = json!("not-reached");
        }
    }
    let bytes = serde_json::to_vec_pretty(&report).unwrap();
    fs::write(&report_path, &bytes).unwrap();
    use sha2::Digest;
    let digest = format!("{:x}", sha2::Sha256::digest(&bytes));
    changed["reports"][0]["sha256"] = json!(digest);
    changed["reports"][0]["normalized_report_sha256"] = json!(digest);
    fs::write(&manifest_path, serde_json::to_vec_pretty(&changed).unwrap()).unwrap();
    let error = validate_freeze_at(&root, &manifest_path, false).unwrap_err();
    assert!(error.to_string().contains("inconclusive"), "{error:#}");
    fs::remove_dir_all(root).unwrap();
}

#[test]
pub(crate) fn swift_normal_configuration_hash_matches_rust_component_order() {
    let unique = unique_test_dir("swift-normal-config-order");
    // Build caches may place target outside the checkout through a symlink.
    // These inputs exercise repository-relative paths, so keep them inside it.
    let root = PathBuf::from(format!("{}.tmp", unique.file_name().unwrap().display()));
    fs::create_dir_all(root.join("a")).unwrap();
    // String ordering puts a-z before a/x; PathBuf orders a/x first.
    let paths = BTreeSet::from([root.join("a-z"), root.join("a/x")]);
    for path in &paths {
        fs::write(path, path.to_string_lossy().as_bytes()).unwrap();
    }
    let expected = crate::report::hash_paths(&paths).unwrap();
    let paths_json = serde_json::to_string(&paths).unwrap();
    let output = Command::new("python3")
        .args(["-c", "import sys,json;from pathlib import Path;sys.path.insert(0,'scripts');from swift_normal_reports_v1 import sha,configuration_hash;p=json.loads(sys.argv[1]);print(configuration_hash(Path('.'),[{'path':x,'sha256':sha(Path(x))} for x in p]))", &paths_json])
        .output()
        .unwrap();
    assert!(
        output.status.success(),
        "{}",
        String::from_utf8_lossy(&output.stderr)
    );
    assert_eq!(String::from_utf8(output.stdout).unwrap().trim(), expected);
    fs::remove_dir_all(root).unwrap();
    fs::remove_dir_all(unique).unwrap();
}

//! Regression tests for the bifrost adapter: population scoping, the pinned
//! identity, anchor reconciliation, dedicated report paths, and the guards that
//! keep a failed run from reading as a clean negative.

use crate::adapters::bifrost::{
    BIFROST_DIRECT_POLICY, BIFROST_DIRECT_POSITIVE_POLICY, BIFROST_EXPLICIT_NEGATIVE_POLICY,
    BIFROST_JAVA_POLICY, BIFROST_JAVASCRIPT_POLICY, BIFROST_KOTLIN_POLICY,
    BIFROST_MODELING_CALL_MODELING, BIFROST_SCALA_DEPENDENCY_EVIDENCE, BIFROST_SCALA_POLICY,
    BifrostIdentityPin, BifrostRun, BifrostVersionBanner, CaseWorkspace, bifrost_anchor_dialect,
    bifrost_dependency_evidence_for, bifrost_policy_for, bifrost_policy_paths,
    incompleteness_reasons, materialize_bifrost_workspace,
    normalize_bifrost as normalize_bifrost_report, parse_bifrost_version_banner,
    require_bifrost_modeling_load_bearing, selected_bifrost_case, witness_bifrost_identity,
    witness_bifrost_identity_against,
};
use crate::adapters::codeql::rust_kernel_case;
use crate::cases::{case_paths, ruby_core_case, scala_core_case, validate_kernel_population_with};
use crate::evidence::AnchorDialect;
use crate::freeze::raw_special_outcome;
use crate::report::{
    ConfigurationHashState, configuration_hash_state_for_report, current_configuration_paths,
    hash_paths,
};
use crate::templates::{
    CHALLENGE_TEMPLATE_IDS, KERNEL_CASE_COUNT, KERNEL_CASE_COUNT_WITHOUT_EXCEPTION_CATCH,
    KERNEL_TEMPLATE_IDS, expected_core_case_count, expected_core_templates,
};
use crate::tests::support::unique_test_dir;
use serde_json::{Value, json};
#[cfg(unix)]
use std::os::unix::fs::PermissionsExt;
use std::{fs, path::Path, path::PathBuf};

/// Older focused fixtures predate the external report envelope and omit its
/// schema marker. Give only those fixtures the historical schema-4 contract;
/// production normalization rejects an unversioned report.
fn normalize_bifrost(
    case_path: &Path,
    case: &Value,
    report: &Value,
    status: Option<i32>,
    dialect: AnchorDialect,
) -> anyhow::Result<(&'static str, Vec<String>, Vec<Value>)> {
    let mut report = report.clone();
    if report.get("schema_version").is_none() {
        report["schema_version"] = json!(4);
    }
    normalize_bifrost_report(case_path, case, &report, status, dialect)
}

#[cfg(unix)]
fn fake_bifrost_binary(
    root: &Path,
    name: &str,
    version_banner: &str,
    build_identity: &str,
) -> PathBuf {
    fn shell_literal(value: &str) -> String {
        format!("'{}'", value.replace('\'', "'\"'\"'"))
    }

    let version_output = version_banner
        .lines()
        .map(|line| format!("    printf '%s\\n' {}\n", shell_literal(line)))
        .collect::<String>();
    let script = format!(
        "#!/bin/sh\ncase \"$1\" in\n  --version)\n{version_output}    ;;\n  --build-identity)\n    printf '%s\\n' {}\n    ;;\n  *) exit 2 ;;\nesac\n",
        shell_literal(build_identity)
    );
    let path = root.join(name);
    fs::write(&path, script).unwrap();
    let mut permissions = fs::metadata(&path).unwrap().permissions();
    permissions.set_mode(0o755);
    fs::set_permissions(&path, permissions).unwrap();
    path
}

#[cfg(unix)]
#[test]
pub(crate) fn bifrost_identity_requires_exact_version_and_catalog_banner() {
    let evidence_path =
        Path::new("reports/releases/v0.10.1/acquisition/bifrost-v0174-01/acquisition-receipt.json");
    let evidence: Value = serde_json::from_slice(&fs::read(evidence_path).unwrap()).unwrap();
    let version_banner = evidence["binary"]["version_output"].as_str().unwrap();
    assert_eq!(version_banner.trim_end(), BIFROST_0174_BANNER);
    let lines: Vec<_> = version_banner.lines().collect();
    assert_eq!(lines.len(), 3);
    assert_eq!(lines[0], crate::adapters::pins::BIFROST_VERSION);
    assert_eq!(
        evidence["binary"]["build_identity_output"]
            .as_str()
            .unwrap()
            .trim(),
        crate::adapters::pins::BIFROST_BUILD_IDENTITY
    );
    assert_eq!(
        evidence["binary"]["sha256"].as_str().unwrap(),
        crate::adapters::pins::BIFROST_BINARY_SHA256
    );
    assert_eq!(
        lines[2]
            .strip_prefix("builtin-policy-catalog sha256=")
            .unwrap(),
        crate::adapters::pins::BIFROST_CATALOG_SHA256
    );
    let expected_banner = version_banner.trim_end().to_string();
    let root = unique_test_dir("dataflowbench-bifrost-version-witness");

    let exact_binary = fake_bifrost_binary(
        &root,
        "bifrost-exact",
        &expected_banner,
        crate::adapters::pins::BIFROST_BUILD_IDENTITY,
    );
    let identity = witness_bifrost_identity(&exact_binary).unwrap();
    assert_eq!(identity.version, crate::adapters::pins::BIFROST_VERSION);
    assert_eq!(
        identity.build_identity,
        crate::adapters::pins::BIFROST_BUILD_IDENTITY
    );

    let near_miss_banners = [
        format!("bifrost 0.15.1\n{}", lines[2]),
        format!("bifrost 0.15.5\n{}\n{}", lines[1], lines[2]),
        format!("bifrost 0.16.1-dev\n{}\n{}", lines[1], lines[2]),
        BIFROST_0155_BANNER.to_string(),
        format!("{}\n{}", lines[0], lines[2]),
        format!(
            "{}\n{}\nbuiltin-policy-catalog sha256={}",
            lines[0],
            lines[1],
            "0".repeat(64)
        ),
        format!(
            "{}\n{}\n{}\nextra catalog data",
            lines[0], lines[1], lines[2]
        ),
    ];
    for (index, banner) in near_miss_banners.iter().enumerate() {
        let binary = fake_bifrost_binary(
            &root,
            &format!("bifrost-near-miss-{index}"),
            banner,
            crate::adapters::pins::BIFROST_BUILD_IDENTITY,
        );
        let error = witness_bifrost_identity(&binary).unwrap_err();
        assert!(
            error
                .to_string()
                .contains("exact version and catalog banner"),
            "unexpected rejection: {error:#}"
        );
    }

    let wrong_build = fake_bifrost_binary(
        &root,
        "bifrost-wrong-build",
        &expected_banner,
        "wrong-build",
    );
    let error = witness_bifrost_identity(&wrong_build).unwrap_err();
    assert!(error.to_string().contains("build identity"));

    fs::remove_dir_all(root).unwrap();
}

/// The Bifrost 0.17.4 `--version` banner, as the release binary prints it. Its
/// pack-approval inventory is 0.16.0's and differs from 0.15.5's; the catalog
/// is the same in all three.
const BIFROST_0174_BANNER: &str = "bifrost 0.17.4\npack-approval-inventory source=compiled_default sha256=2943b70df0ea9014570e4bc1ec4d16f0b10432a16a2544b3a9fd1eb87f3d0d36 approval_identity=1f80ad1a2a55f3031ae43e439a8b354d506bc2e54448232e117152048ea32294\nbuiltin-policy-catalog sha256=f9d3b4efcf20e0ca8e8a976d6524556f114f4a4ccab3f4b0cc761f0b9248d206";

/// The Bifrost 0.15.5 `--version` banner, as the release binary prints it.
const BIFROST_0155_BANNER: &str = "bifrost 0.15.5\npack-approval-inventory source=compiled_default sha256=970b1659e73389eb64117aba981bfc0cf9bf38d562ea16c53ecda9139d81afad approval_identity=c1edcbd3bb6765b0745acdc8d1fede91569eca73a7d65924f2083376ee274a15\nbuiltin-policy-catalog sha256=f9d3b4efcf20e0ca8e8a976d6524556f114f4a4ccab3f4b0cc761f0b9248d206";
const BIFROST_0155_PIN: BifrostIdentityPin<'static> = BifrostIdentityPin {
    version: "bifrost 0.15.5",
    build_identity: "5fddba999212cb83f5e44a7df5675bb13de4e83b",
    binary_sha256: "a313a589abe5094f5692c23003e25b1e76803d81b6d91c4ca46ffadb82c2254a",
    catalog_sha256: "f9d3b4efcf20e0ca8e8a976d6524556f114f4a4ccab3f4b0cc761f0b9248d206",
};

/// Bifrost 0.15.5 adds a pack-approval-inventory line between the version and
/// catalog lines. The parser accepts exactly that shape and nothing looser.
#[test]
pub(crate) fn bifrost_banner_parser_accepts_the_pack_approval_inventory_line() {
    let lines: Vec<_> = BIFROST_0155_BANNER.lines().collect();
    assert_eq!(
        parse_bifrost_version_banner(BIFROST_0155_BANNER).unwrap(),
        BifrostVersionBanner {
            version: "bifrost 0.15.5",
            pack_approval_inventory: Some(lines[1]),
            catalog_sha256: BIFROST_0155_PIN.catalog_sha256,
        }
    );
    let two_line = format!("{}\n{}", lines[0], lines[2]);
    assert_eq!(
        parse_bifrost_version_banner(&two_line)
            .unwrap()
            .pack_approval_inventory,
        None
    );

    let inventory_digest = "970b1659e73389eb64117aba981bfc0cf9bf38d562ea16c53ecda9139d81afad";
    for malformed in [
        lines[0].to_string(),
        format!("{}\n{}\n{}\n{}", lines[0], lines[1], lines[1], lines[2]),
        format!("{}\nsome-other-witness\n{}", lines[0], lines[2]),
        format!("{}\n{}\n{}", lines[0], lines[2], lines[1]),
        format!(
            "{}\n{}\n{}",
            lines[0],
            lines[1].replace(inventory_digest, &inventory_digest[..63]),
            lines[2]
        ),
        format!(
            "{}\n{}\n{}",
            lines[0],
            lines[1].replace(" approval_identity=", " identity="),
            lines[2]
        ),
        format!("{}\n{} extra=1\n{}", lines[0], lines[1], lines[2]),
        format!("{}\n{}\n{}", lines[0], lines[1], lines[2].to_uppercase()),
        format!(
            "{}\n{}\nbuiltin-policy-catalog sha256={}",
            lines[0],
            lines[1],
            "f".repeat(63)
        ),
    ] {
        assert!(
            parse_bifrost_version_banner(&malformed).is_err(),
            "accepted malformed banner {malformed:?}"
        );
    }
}

/// The witness accepts a three-line 0.15.5 banner when the acquisition
/// evidence records that same banner, and still refuses any other release,
/// catalog, inventory or build.
#[cfg(unix)]
#[test]
pub(crate) fn bifrost_identity_witnesses_the_three_line_0155_banner() {
    let root = unique_test_dir("dataflowbench-bifrost-0155-witness");
    let evidence_path = root.join("acquisition-receipt.json");
    fs::write(
        &evidence_path,
        serde_json::to_vec(&json!({
            "binary": {
                "version_output": format!("{BIFROST_0155_BANNER}\n"),
                "build_identity_output": format!("{}\n", BIFROST_0155_PIN.build_identity),
                "sha256": BIFROST_0155_PIN.binary_sha256,
            }
        }))
        .unwrap(),
    )
    .unwrap();

    let exact = fake_bifrost_binary(
        &root,
        "bifrost-0155",
        BIFROST_0155_BANNER,
        BIFROST_0155_PIN.build_identity,
    );
    let identity =
        witness_bifrost_identity_against(&exact, &evidence_path, BIFROST_0155_PIN).unwrap();
    assert_eq!(identity.version, "bifrost 0.15.5");
    assert_eq!(identity.build_identity, BIFROST_0155_PIN.build_identity);

    let lines: Vec<_> = BIFROST_0155_BANNER.lines().collect();
    for (index, banner) in [
        format!("{}\n{}", lines[0], lines[2]),
        format!("bifrost 0.15.4\n{}\n{}", lines[1], lines[2]),
        format!(
            "{}\n{}\n{}",
            lines[0],
            lines[1].replace("compiled_default", "host_override"),
            lines[2]
        ),
        format!(
            "{}\n{}\nbuiltin-policy-catalog sha256={}",
            lines[0],
            lines[1],
            "0".repeat(64)
        ),
    ]
    .iter()
    .enumerate()
    {
        let binary = fake_bifrost_binary(
            &root,
            &format!("bifrost-0155-near-miss-{index}"),
            banner,
            BIFROST_0155_PIN.build_identity,
        );
        let error = witness_bifrost_identity_against(&binary, &evidence_path, BIFROST_0155_PIN)
            .unwrap_err();
        assert!(
            error
                .to_string()
                .contains("exact version and catalog banner"),
            "unexpected rejection: {error:#}"
        );
    }

    let wrong_build = fake_bifrost_binary(
        &root,
        "bifrost-0155-wrong-build",
        BIFROST_0155_BANNER,
        "90d820b9ee3b1bcca9e3dd2a049b1b51dc854b69",
    );
    let error = witness_bifrost_identity_against(&wrong_build, &evidence_path, BIFROST_0155_PIN)
        .unwrap_err();
    assert!(error.to_string().contains("build identity"));

    // The evidence must itself record the pin: a 0.15.5 receipt cannot vouch
    // for the historical 0.15.1 pin, whatever the binary prints.
    let historical_pin = BifrostIdentityPin {
        version: "bifrost 0.15.1",
        build_identity: "90d820b9ee3b1bcca9e3dd2a049b1b51dc854b69",
        binary_sha256: "00b279126297d5e9f7805390799493e915eaf4a2d5940dc3e755138a577a6df9",
        catalog_sha256: BIFROST_0155_PIN.catalog_sha256,
    };
    let error =
        witness_bifrost_identity_against(&exact, &evidence_path, historical_pin).unwrap_err();
    assert!(error.to_string().contains("records build identity"));
    let error = witness_bifrost_identity_against(
        &exact,
        &evidence_path,
        BifrostIdentityPin {
            version: "bifrost 0.15.4",
            ..BIFROST_0155_PIN
        },
    )
    .unwrap_err();
    assert!(error.to_string().contains("records version"));

    fs::remove_dir_all(root).unwrap();
}

/// The Bifrost mirror of the per-adapter sink-anchor tests: a finding on
/// the anchored sink's callsite is `reached`; a finding anywhere else in
/// the raw document, or one without a usable location, is `inconclusive`
/// on the same terms as CodeQL, Joern, and Semgrep evidence.
#[test]
pub(crate) fn bifrost_findings_require_the_sink_file_and_callsite() {
    let root = unique_test_dir("dataflowbench-bifrost-anchor-test");
    let case_path = root.join("case.json");
    fs::write(
        root.join("Fixture.java"),
        "    static void dfbSink(int value) { } // DFB-SINK: sink\n    static void other(int value) { }\n        other(input);\n        dfbSink(input);\n",
    )
    .unwrap();
    let case = json!({
        "sink_anchors": [{
            "marker": "DFB-SINK: sink",
            "file": "Fixture.java",
            "line_hint": 1
        }]
    });
    let finding_report = |path: &str, line: u64| {
        json!({
            "runs": [{"completion": {"type": "complete"}, "findings": [{
                "primary": {"path": path, "region": {"start_line": line}}
            }]}]
        })
    };
    assert_eq!(
        normalize_bifrost(
            &case_path,
            &case,
            &finding_report("Fixture.java", 4),
            Some(0),
            AnchorDialect::Java,
        )
        .unwrap()
        .0,
        "reached"
    );
    let wrong_line = normalize_bifrost(
        &case_path,
        &case,
        &finding_report("Fixture.java", 3),
        Some(0),
        AnchorDialect::Java,
    )
    .unwrap();
    assert_eq!(wrong_line.0, "inconclusive");
    assert!(
        wrong_line
            .1
            .iter()
            .any(|diagnostic| diagnostic.contains("did not match the case sink anchor"))
    );
    assert_eq!(
        normalize_bifrost(
            &case_path,
            &case,
            &finding_report("Elsewhere.java", 4),
            Some(0),
            AnchorDialect::Java,
        )
        .unwrap()
        .0,
        "inconclusive"
    );
    let missing_location = normalize_bifrost(
        &case_path,
        &case,
        &json!({
            "runs": [{"completion": {"type": "complete"}, "findings": [{
                "message": "Controlled input reaches the benchmark sink"
            }]}]
        }),
        Some(0),
        AnchorDialect::Java,
    )
    .unwrap();
    assert_eq!(missing_location.0, "inconclusive");
    assert!(
        missing_location
            .1
            .iter()
            .any(|diagnostic| diagnostic.contains("ambiguous sink-anchor location"))
    );
    assert_eq!(
        normalize_bifrost(
            &case_path,
            &case,
            &json!({"runs": [{"completion": {"type": "complete"}, "findings": []}]}),
            Some(0),
            AnchorDialect::Java,
        )
        .unwrap()
        .0,
        "not-reached"
    );
    fs::remove_dir_all(root).unwrap();
}

/// Every Bifrost population maps its case language onto the sink-anchor
/// dialect its fixtures actually declare sinks in; an unmapped language is
/// a hard error rather than an unreconciled `reached`.
#[test]
pub(crate) fn bifrost_anchor_dialects_cover_every_kernel_language() {
    for (language, dialect) in [
        ("java", AnchorDialect::Java),
        ("kotlin", AnchorDialect::Java),
        ("scala", AnchorDialect::Java),
        ("javascript", AnchorDialect::Ecma),
        ("typescript", AnchorDialect::Ecma),
        ("python", AnchorDialect::Python),
        ("csharp", AnchorDialect::CSharp),
        ("go", AnchorDialect::Go),
        ("c", AnchorDialect::Cpp),
        ("cpp", AnchorDialect::Cpp),
        ("rust", AnchorDialect::Rust),
        ("ruby", AnchorDialect::Ruby),
        ("php", AnchorDialect::Php),
    ] {
        assert_eq!(bifrost_anchor_dialect(language).unwrap(), dialect);
    }
    assert!(bifrost_anchor_dialect("cobol").is_err());
}

#[test]
pub(crate) fn incomplete_or_unexpected_bifrost_status_never_becomes_clean_negative() {
    let negative = json!({"expected_flows": []});
    let incomplete = json!({
        "runs": [{
            "completion": {"type": "inconclusive", "reasons": ["partial_discovery"]},
            "findings": []
        }]
    });
    let case_path = Path::new("cases/never/case.json");
    assert_eq!(
        normalize_bifrost(
            case_path,
            &negative,
            &incomplete,
            Some(0),
            AnchorDialect::Java
        )
        .unwrap()
        .0,
        "inconclusive"
    );
    assert_eq!(
        normalize_bifrost(
            case_path,
            &negative,
            &json!({"runs": [{"completion": {"type": "complete"}, "findings": []}]}),
            Some(9),
            AnchorDialect::Java,
        )
        .unwrap()
        .0,
        "runner-error"
    );
    assert_eq!(
        normalize_bifrost(
            case_path,
            &negative,
            &json!({"findings": []}),
            Some(0),
            AnchorDialect::Java,
        )
        .unwrap()
        .0,
        "runner-error"
    );
}

/// Schema 5/6 obligation records are a negative-proof boundary: retained or
/// omitted unmet obligations cannot normalize to a clean miss. The separate
/// completion scope is retained alongside its typed reason for review.
#[test]
pub(crate) fn bifrost_schema6_preserves_obligations_and_completion_scope() {
    let report = json!({
        "schema_version": 6,
        "runs": [{
            "completion": {
                "type": "inconclusive",
                "reasons": ["partial_discovery"],
                "scope": {"type": "files", "files": ["Audit.js"], "truncated": false}
            },
            "findings": [],
            "obligations": [{
                "assertion": "bounded-absence",
                "kind": "absence_requires_exhaustive_coverage",
                "group": "taint-flow",
                "reasons": ["partial_discovery"]
            }],
            "obligations_truncated": true,
            "omitted_obligations_lower_bound": 2
        }]
    });
    let diagnostics = incompleteness_reasons(&report);
    assert!(diagnostics.iter().any(|reason| {
        reason.contains("partial_discovery") && reason.contains("incomplete analysis")
    }));
    assert!(
        diagnostics
            .iter()
            .any(|reason| { reason.contains("scope: files=[Audit.js], truncated=false") })
    );
    assert!(diagnostics.iter().any(|reason| {
        reason.contains("retained=1")
            && reason.contains("absence_requires_exhaustive_coverage")
            && reason.contains("truncated=true")
            && reason.contains("omitted_lower_bound=2")
    }));
    let normalized = normalize_bifrost(
        Path::new("cases/never/case.json"),
        &json!({"expected_flows": []}),
        &report,
        Some(0),
        AnchorDialect::Java,
    )
    .unwrap();
    assert_eq!(normalized.0, "inconclusive");
    assert!(
        normalized
            .1
            .iter()
            .any(|reason| reason.contains("Audit.js"))
    );
}

/// Schema-6's explicit empty-obligation tuple leaves a complete no-finding run
/// eligible for a decisive miss; the adapter does not manufacture uncertainty.
#[test]
pub(crate) fn bifrost_schema6_empty_obligations_preserve_complete_negative() {
    let normalized = normalize_bifrost(
        Path::new("cases/never/case.json"),
        &json!({"expected_flows": []}),
        &json!({
            "schema_version": 6,
            "runs": [{
                "completion": {"type": "complete"},
                "findings": [],
                "obligations": [],
                "obligations_truncated": false,
                "omitted_obligations_lower_bound": 0
            }]
        }),
        Some(0),
        AnchorDialect::Java,
    )
    .unwrap();
    assert_eq!(normalized.0, "not-reached");
}

/// Broken obligation metadata and obligations attached to a complete run are
/// adapter-contract errors, never clean negative evidence.
#[test]
pub(crate) fn bifrost_rejects_inconsistent_schema6_obligation_contracts() {
    for run in [
        json!({
            "completion": {"type": "complete"},
            "findings": [],
            "obligations": [{"kind": "verdict_requires_witnessed_rows"}],
            "obligations_truncated": false,
            "omitted_obligations_lower_bound": 0
        }),
        json!({
            "completion": {"type": "inconclusive", "reasons": ["partial_discovery"]},
            "findings": [],
            "obligations": [],
            "obligations_truncated": true,
            "omitted_obligations_lower_bound": 0
        }),
        json!({"completion": {"type": "complete"}, "findings": []}),
    ] {
        let normalized = normalize_bifrost(
            Path::new("cases/never/case.json"),
            &json!({"expected_flows": []}),
            &json!({"schema_version": 6, "runs": [run]}),
            Some(0),
            AnchorDialect::Java,
        )
        .unwrap();
        assert_eq!(normalized.0, "runner-error");
        assert!(
            normalized
                .1
                .iter()
                .any(|reason| reason.contains("Bifrost schema 6"))
        );
    }
}

fn schema26_fixture(name: &str) -> Value {
    let raw = match name {
        "complete" => include_str!("fixtures/bifrost-schema26/complete.json"),
        "inconclusive-files-scope" => {
            include_str!("fixtures/bifrost-schema26/inconclusive-files-scope.json")
        }
        "inconclusive-run-scope" => {
            include_str!("fixtures/bifrost-schema26/inconclusive-run-scope.json")
        }
        "failed" => include_str!("fixtures/bifrost-schema26/failed.json"),
        other => panic!("no schema-26 fixture named {other}"),
    };
    let report: Value = serde_json::from_str(raw).unwrap();
    assert_eq!(report["schema_version"], 26);
    report
}

fn normalize_schema26(report: &Value, status: Option<i32>) -> (&'static str, Vec<String>) {
    let (outcome, diagnostics, _) = normalize_bifrost_report(
        Path::new("cases/never/case.json"),
        &json!({"expected_flows": []}),
        report,
        status,
        AnchorDialect::Java,
    )
    .unwrap();
    (outcome, diagnostics)
}

/// A real Bifrost 0.15.5 complete run with no findings and an explicit empty
/// obligation tuple is a decisive miss, as it is under schema 6.
#[test]
pub(crate) fn bifrost_schema26_complete_report_is_a_decisive_miss() {
    let (outcome, diagnostics) = normalize_schema26(&schema26_fixture("complete"), Some(0));
    assert_eq!(outcome, "not-reached", "{diagnostics:#?}");
    assert!(
        diagnostics
            .iter()
            .all(|diagnostic| !diagnostic.contains("schema")),
        "{diagnostics:#?}"
    );
}

/// Real Bifrost 0.15.5 inconclusive runs carry the schema-6 typed completion
/// scope, in both its `files` and `run` shapes. The scope is kept beside the
/// typed reason, and the run never normalizes to a clean miss.
#[test]
pub(crate) fn bifrost_schema26_inconclusive_reports_keep_their_completion_scope() {
    let (outcome, diagnostics) =
        normalize_schema26(&schema26_fixture("inconclusive-files-scope"), Some(2));
    assert_eq!(outcome, "inconclusive", "{diagnostics:#?}");
    assert!(diagnostics.iter().any(|diagnostic| {
        diagnostic == "Bifrost reported incomplete analysis: capability_incomplete"
    }));
    assert!(diagnostics.iter().any(|diagnostic| {
        diagnostic
            == "Bifrost incomplete analysis scope: files=[exception_catch_negative.cpp], truncated=false"
    }));

    let (outcome, diagnostics) =
        normalize_schema26(&schema26_fixture("inconclusive-run-scope"), Some(2));
    assert_eq!(outcome, "inconclusive", "{diagnostics:#?}");
    assert!(diagnostics.iter().any(|diagnostic| {
        diagnostic == "Bifrost reported incomplete analysis: partial_discovery"
    }));
    assert!(
        diagnostics
            .iter()
            .any(|diagnostic| diagnostic.starts_with("Bifrost incomplete analysis scope: "))
    );

    // Schema 26 keeps the schema-6 scope contract: an inconclusive run
    // without its typed scope is a contract error, not an inconclusive row.
    let mut unscoped = schema26_fixture("inconclusive-files-scope");
    unscoped["runs"][0]["completion"]
        .as_object_mut()
        .unwrap()
        .remove("scope");
    let (outcome, diagnostics) = normalize_schema26(&unscoped, Some(2));
    assert_eq!(outcome, "runner-error");
    assert!(diagnostics.iter().any(|diagnostic| {
        diagnostic == "Bifrost schema 26 run 0 lacks the typed inconclusive completion scope"
    }));

    // A completion-scope shape the adapter has not reviewed stays an error.
    let mut unknown_scope = schema26_fixture("inconclusive-files-scope");
    unknown_scope["runs"][0]["completion"]["scope"] =
        json!({"type": "selected-roots", "files": ["exception_catch_negative.cpp"]});
    let (outcome, _) = normalize_schema26(&unknown_scope, Some(2));
    assert_eq!(outcome, "runner-error");

    // Schema 26 keeps the schema-5 obligation fields mandatory.
    let mut no_obligations = schema26_fixture("inconclusive-files-scope");
    no_obligations["runs"][0]
        .as_object_mut()
        .unwrap()
        .remove("obligations");
    let (outcome, diagnostics) = normalize_schema26(&no_obligations, Some(2));
    assert_eq!(outcome, "runner-error");
    assert!(
        diagnostics.iter().any(|diagnostic| {
            diagnostic == "Bifrost schema 26 run 0 lacks an obligations array"
        })
    );
}

/// A real Bifrost 0.15.5 failed run is a runner error.
#[test]
pub(crate) fn bifrost_schema26_failed_report_is_a_runner_error() {
    let (outcome, diagnostics) = normalize_schema26(&schema26_fixture("failed"), Some(1));
    assert_eq!(outcome, "runner-error", "{diagnostics:#?}");
    assert!(
        diagnostics
            .iter()
            .any(|diagnostic| diagnostic == "Bifrost reported runner failure: failed")
    );
    assert!(
        diagnostics
            .iter()
            .all(|diagnostic| !diagnostic.contains("not reviewed")),
        "{diagnostics:#?}"
    );
}

fn schema34_fixture(name: &str) -> Value {
    let raw = match name {
        "complete" => include_str!("fixtures/bifrost-schema34/complete.json"),
        "reached" => include_str!("fixtures/bifrost-schema34/reached.json"),
        "inconclusive-gap-sites" => {
            include_str!("fixtures/bifrost-schema34/inconclusive-gap-sites.json")
        }
        other => panic!("no schema-34 fixture named {other}"),
    };
    let report: Value = serde_json::from_str(raw).unwrap();
    assert_eq!(report["schema_version"], 34);
    report
}

/// A real Bifrost 0.16.0 complete run with no findings is a decisive miss, as
/// it is under schema 26.
#[test]
pub(crate) fn bifrost_schema34_complete_report_is_a_decisive_miss() {
    let (outcome, diagnostics) = normalize_schema26(&schema34_fixture("complete"), Some(0));
    assert_eq!(outcome, "not-reached", "{diagnostics:#?}");
    assert!(
        diagnostics
            .iter()
            .all(|diagnostic| !diagnostic.contains("schema")),
        "{diagnostics:#?}"
    );
}

/// A real Bifrost 0.16.0 finding keeps the `primary.path` and
/// `primary.region.start_line` shape the sink-anchor match reads.
#[test]
pub(crate) fn bifrost_schema34_finding_matches_the_case_sink_anchor() {
    let case_path = Path::new("cases/taint/python/alias-propagation-positive/case.json");
    let case: Value = serde_json::from_slice(&fs::read(case_path).unwrap()).unwrap();
    let (outcome, diagnostics, _) = normalize_bifrost_report(
        case_path,
        &case,
        &schema34_fixture("reached"),
        Some(0),
        AnchorDialect::Python,
    )
    .unwrap();
    assert_eq!(outcome, "reached", "{diagnostics:#?}");
}

/// A real Bifrost 0.16.0 inconclusive run carries the schema-28
/// `completion.gap_sites` beside the unchanged schema-6 `files` scope. The
/// adapter keeps the typed reason and scope, ignores `gap_sites`, and still
/// refuses an inconclusive run without its scope.
#[test]
pub(crate) fn bifrost_schema34_inconclusive_report_keeps_its_completion_scope() {
    let report = schema34_fixture("inconclusive-gap-sites");
    assert!(report["runs"][0]["completion"]["gap_sites"]["items"].is_array());
    let (outcome, diagnostics) = normalize_schema26(&report, Some(0));
    assert_eq!(outcome, "inconclusive", "{diagnostics:#?}");
    assert!(diagnostics.iter().any(|diagnostic| {
        diagnostic == "Bifrost reported incomplete analysis: partial_discovery"
    }));
    assert!(diagnostics.iter().any(|diagnostic| {
        diagnostic
            == "Bifrost incomplete analysis scope: files=[anonymous_implementation.py], truncated=false"
    }));

    let mut unscoped = report.clone();
    unscoped["runs"][0]["completion"]
        .as_object_mut()
        .unwrap()
        .remove("scope");
    let (outcome, diagnostics) = normalize_schema26(&unscoped, Some(0));
    assert_eq!(outcome, "runner-error");
    assert!(diagnostics.iter().any(|diagnostic| {
        diagnostic == "Bifrost schema 34 run 0 lacks the typed inconclusive completion scope"
    }));

    // The schema-34 completion reasons arrive on inconclusive runs and stay
    // inconclusive.
    for reason in ["stale_workspace_membership", "execution_memory_budget"] {
        let mut budget = report.clone();
        budget["runs"][0]["completion"]["reasons"] = json!([reason]);
        let (outcome, diagnostics) = normalize_schema26(&budget, Some(0));
        assert_eq!(outcome, "inconclusive", "{diagnostics:#?}");
        assert!(diagnostics.iter().any(|diagnostic| {
            diagnostic == &format!("Bifrost reported incomplete analysis: {reason}")
        }));
    }
}

fn schema35_fixture(name: &str) -> Value {
    let raw = match name {
        "complete" => include_str!("fixtures/bifrost-schema35/complete.json"),
        "reached" => include_str!("fixtures/bifrost-schema35/reached.json"),
        "inconclusive-gap-sites" => {
            include_str!("fixtures/bifrost-schema35/inconclusive-gap-sites.json")
        }
        other => panic!("no schema-35 fixture named {other}"),
    };
    let report: Value = serde_json::from_str(raw).unwrap();
    assert_eq!(report["schema_version"], 35);
    report
}

/// Real Bifrost 0.17.1 reports for the schema-34 fixture cases normalize as
/// the 0.16.0 ones do: a decisive miss, a reached sink anchor, and an
/// inconclusive run that keeps its typed reason and scope.
#[test]
pub(crate) fn bifrost_schema35_reports_normalize_like_schema34() {
    let (outcome, diagnostics) = normalize_schema26(&schema35_fixture("complete"), Some(0));
    assert_eq!(outcome, "not-reached", "{diagnostics:#?}");
    assert!(
        diagnostics
            .iter()
            .all(|diagnostic| !diagnostic.contains("schema")),
        "{diagnostics:#?}"
    );

    let case_path = Path::new("cases/taint/python/alias-propagation-positive/case.json");
    let case: Value = serde_json::from_slice(&fs::read(case_path).unwrap()).unwrap();
    let (outcome, diagnostics, _) = normalize_bifrost_report(
        case_path,
        &case,
        &schema35_fixture("reached"),
        Some(0),
        AnchorDialect::Python,
    )
    .unwrap();
    assert_eq!(outcome, "reached", "{diagnostics:#?}");

    let report = schema35_fixture("inconclusive-gap-sites");
    let (outcome, diagnostics) = normalize_schema26(&report, Some(0));
    assert_eq!(outcome, "inconclusive", "{diagnostics:#?}");
    assert!(diagnostics.iter().any(|diagnostic| {
        diagnostic
            == "Bifrost incomplete analysis scope: files=[anonymous_implementation.py], truncated=false"
    }));

    let mut unscoped = report;
    unscoped["runs"][0]["completion"]
        .as_object_mut()
        .unwrap()
        .remove("scope");
    let (outcome, diagnostics) = normalize_schema26(&unscoped, Some(0));
    assert_eq!(outcome, "runner-error");
    assert!(diagnostics.iter().any(|diagnostic| {
        diagnostic == "Bifrost schema 35 run 0 lacks the typed inconclusive completion scope"
    }));
}

/// Schema 35's `declared_inconclusive` obligation, with `declared_reason` and
/// `certainty` in place of `partitions`, keeps a run inconclusive, and still
/// cannot sit on a complete run.
#[test]
pub(crate) fn bifrost_schema35_declared_inconclusive_obligation_stays_inconclusive() {
    let declared = json!({
        "assertion": "assertion",
        "kind": "declared_inconclusive",
        "group": "group",
        "declared_reason": "authored reason",
        "certainty": "possible",
        "reasons": []
    });
    let mut report = schema35_fixture("inconclusive-gap-sites");
    report["runs"][0]["obligations"] = json!([declared]);
    let (outcome, diagnostics) = normalize_schema26(&report, Some(0));
    assert_eq!(outcome, "inconclusive", "{diagnostics:#?}");

    let mut complete = schema35_fixture("complete");
    complete["runs"][0]["obligations"] = json!([declared]);
    let (outcome, diagnostics) = normalize_schema26(&complete, Some(0));
    assert_eq!(outcome, "runner-error");
    assert!(diagnostics.iter().any(|diagnostic| {
        diagnostic
            == "Bifrost schema 35 run 0 reports unmet obligations without inconclusive completion"
    }));
}

/// Accepting schemas 26, 34 and 35 does not widen the range: the schemas
/// between them, and any later one, are still refused before their runs are
/// read.
#[test]
pub(crate) fn bifrost_rejects_unreviewed_report_schemas() {
    for schema_version in [3, 7, 25, 27, 33, 36] {
        let mut report = schema26_fixture("complete");
        report["schema_version"] = json!(schema_version);
        let (outcome, diagnostics) = normalize_schema26(&report, Some(0));
        assert_eq!(outcome, "runner-error", "schema {schema_version}");
        assert!(
            diagnostics.iter().any(|diagnostic| diagnostic
                == &format!(
                    "Bifrost report schema version {schema_version} is not reviewed by the adapter (supported: 4, 5, 6, 26, 34, 35)"
                )),
            "{diagnostics:#?}"
        );
    }
}

#[test]
pub(crate) fn empty_bifrost_endpoint_selection_is_inconclusive() {
    let positive = json!({
        "expected_flows": [{"source": "DFB-SOURCE: input", "sink": "DFB-SINK: sink"}]
    });
    let report = json!({
        "runs": [{
            "completion": {"type": "complete"},
            "diagnostics": [{
                "code": {"type": "empty_selection"},
                "family": "empty_selection",
                "message": "the source selector matched no location"
            }],
            "findings": []
        }]
    });
    let normalized = normalize_bifrost(
        Path::new("cases/never/case.json"),
        &positive,
        &report,
        Some(0),
        AnchorDialect::Java,
    )
    .unwrap();
    assert_eq!(normalized.0, "inconclusive");
    assert!(
        normalized
            .1
            .iter()
            .any(|diagnostic| diagnostic.contains("matched no location"))
    );
}

#[test]
pub(crate) fn python_kernel_selection_is_separate_from_direct_and_java() {
    let python_kernel = json!({
        "language": "python",
        "track": "taint",
        "score_tier": "core",
        "tool_model_references": {
            "bifrost": {"policy": "adapters/bifrost/policies/core-python-kernel.rqlp"}
        }
    });
    let python_direct = json!({
        "language": "python",
        "track": "taint",
        "score_tier": "core",
        "tool_model_references": {
            "bifrost": {"policy": "adapters/bifrost/policies/core-direct.rqlp"}
        }
    });
    let java_kernel = json!({
        "language": "java",
        "track": "taint",
        "score_tier": "core",
        "tool_model_references": {
            "bifrost": {"policy": "adapters/bifrost/policies/core-python-kernel.rqlp"}
        }
    });
    let python_unsupported = json!({
        "language": "python",
        "track": "taint",
        "score_tier": "core",
        "tool_model_references": {
            "bifrost": {"unsupported_reason": "requires an external model catalog"}
        }
    });
    assert!(selected_bifrost_case(
        &python_kernel,
        BifrostRun::PythonKernel
    ));
    assert!(!selected_bifrost_case(
        &python_direct,
        BifrostRun::PythonKernel
    ));
    assert!(!selected_bifrost_case(
        &java_kernel,
        BifrostRun::PythonKernel
    ));
    assert!(selected_bifrost_case(
        &python_unsupported,
        BifrostRun::PythonKernel
    ));
    assert!(selected_bifrost_case(&python_direct, BifrostRun::Smoke));
}

#[test]
pub(crate) fn kotlin_kernel_selection_is_separate_from_java_and_every_other_language() {
    let kotlin_core = json!({
        "language": "kotlin",
        "track": "taint",
        "score_tier": "core",
        "tool_model_references": {
            "bifrost": {"policy": BIFROST_KOTLIN_POLICY}
        }
    });
    // Frozen v0.2.0 breadth metadata: the Kotlin kernel still selects it.
    let kotlin_direct = json!({
        "language": "kotlin",
        "track": "taint",
        "score_tier": "core",
        "tool_model_references": {
            "bifrost": {"policy": "adapters/bifrost/policies/core-direct.rqlp"}
        }
    });
    let java_core = json!({
        "language": "java",
        "track": "taint",
        "score_tier": "core",
        "tool_model_references": {"bifrost": {"policy": BIFROST_KOTLIN_POLICY}}
    });
    let kotlin_calibration = json!({
        "language": "kotlin",
        "track": "taint",
        "score_tier": "calibration",
        "tool_model_references": {"bifrost": {"policy": BIFROST_KOTLIN_POLICY}}
    });
    assert!(selected_bifrost_case(
        &kotlin_core,
        BifrostRun::KotlinKernel
    ));
    assert!(selected_bifrost_case(
        &kotlin_direct,
        BifrostRun::KotlinKernel
    ));
    assert!(!selected_bifrost_case(&java_core, BifrostRun::KotlinKernel));
    assert!(!selected_bifrost_case(
        &kotlin_calibration,
        BifrostRun::KotlinKernel
    ));
    assert!(!selected_bifrost_case(
        &kotlin_core,
        BifrostRun::PythonKernel
    ));

    // Both kernel assertions are evaluated with the language-qualified
    // Kotlin policy, including the frozen direct pair.
    assert_eq!(
        bifrost_policy_for(&kotlin_direct, BifrostRun::KotlinKernel).unwrap(),
        BIFROST_KOTLIN_POLICY
    );
    assert_eq!(
        bifrost_policy_for(&kotlin_direct, BifrostRun::Smoke).unwrap(),
        "adapters/bifrost/policies/core-direct.rqlp"
    );
}

#[test]
pub(crate) fn scala_kernel_selection_is_separate_from_every_other_language() {
    let scala_core = json!({
        "language": "scala",
        "track": "taint",
        "score_tier": "core",
        "tool_model_references": {"bifrost": {"policy": BIFROST_SCALA_POLICY}}
    });
    // Frozen v0.2.0 breadth metadata: the Scala kernel still selects it.
    let scala_direct = json!({
        "language": "scala",
        "track": "taint",
        "score_tier": "core",
        "tool_model_references": {
            "bifrost": {"policy": "adapters/bifrost/policies/core-direct.rqlp"}
        }
    });
    let kotlin_core = json!({
        "language": "kotlin",
        "track": "taint",
        "score_tier": "core",
        "tool_model_references": {"bifrost": {"policy": BIFROST_SCALA_POLICY}}
    });
    assert!(selected_bifrost_case(&scala_core, BifrostRun::ScalaKernel));
    assert!(selected_bifrost_case(
        &scala_direct,
        BifrostRun::ScalaKernel
    ));
    assert!(!selected_bifrost_case(
        &kotlin_core,
        BifrostRun::ScalaKernel
    ));
    assert!(!selected_bifrost_case(
        &scala_core,
        BifrostRun::KotlinKernel
    ));
    assert!(!selected_bifrost_case(&scala_core, BifrostRun::Smoke));

    // Every Scala assertion is evaluated with the language-qualified Scala
    // policy, including the frozen direct pair, while the frozen smoke
    // population keeps evaluating that pair through the breadth policy.
    assert_eq!(
        bifrost_policy_for(&scala_direct, BifrostRun::ScalaKernel).unwrap(),
        BIFROST_SCALA_POLICY
    );
    assert_eq!(
        bifrost_policy_for(&scala_direct, BifrostRun::Smoke).unwrap(),
        "adapters/bifrost/policies/core-direct.rqlp"
    );
}

/// Scala has no CodeQL and no Joern population, so the only in-repo
/// guarantee that its assertions are complete and balanced is the Bifrost
/// run's own core denominator — now the expanded recursive-composition core,
/// since Scala's challenge row is rolled out.
#[test]
pub(crate) fn scala_bifrost_population_is_the_expanded_balanced_core() {
    let selected = case_paths()
        .into_iter()
        .map(|path| {
            let case: Value = serde_json::from_str(&fs::read_to_string(&path).unwrap()).unwrap();
            (path, case)
        })
        .filter(|(_, case)| scala_core_case(case))
        .collect::<Vec<_>>();
    let expected = expected_core_templates("scala");
    assert_eq!(
        selected.len(),
        BifrostRun::ScalaKernel.expected_core_cases().unwrap()
    );
    assert_eq!(selected.len(), expected_core_case_count("scala"));
    assert!(selected.len() > KERNEL_CASE_COUNT);
    assert!(selected.iter().all(|(path, case)| {
        case["language"] == "scala"
            && (path.starts_with("cases/taint/scala")
                || path.starts_with("populations/precision-gaps-v1/cases/taint/scala")
                || path.starts_with("populations/closure-capture-entry-v1/cases/taint/scala"))
    }));
    validate_kernel_population_with(&selected, "Bifrost Scala kernel", &expected).unwrap();
    // The classic sixteen alone are no longer a complete Scala core.
    let classic = selected
        .iter()
        .filter(|(_, case)| KERNEL_TEMPLATE_IDS.contains(&case["template_id"].as_str().unwrap()))
        .cloned()
        .collect::<Vec<_>>();
    assert_eq!(classic.len(), KERNEL_CASE_COUNT);
    assert!(validate_kernel_population_with(&classic, "Bifrost Scala kernel", &expected).is_err());
    assert!(Path::new(BIFROST_SCALA_POLICY).is_file());
}

#[test]
pub(crate) fn kotlin_kernel_population_rejects_an_unbalanced_or_foreign_template_set() {
    let case = |template: &str, polarity: &str| {
        (
            PathBuf::from(format!(
                "cases/taint/kotlin/{template}-{polarity}/case.json"
            )),
            json!({
                "template_id": template,
                "polarity": polarity,
                "model_profile": "benchmark-controlled"
            }),
        )
    };
    // The runner validates against Kotlin's own denominator, which the
    // rollout table now expands to the challenge templates as well.
    let expected = expected_core_templates("kotlin");
    let check = |cases: &[(PathBuf, Value)]| {
        validate_kernel_population_with(cases, "Kotlin CodeQL kernel", &expected)
    };
    let mut balanced = Vec::new();
    for template in &expected {
        balanced.push(case(template, "positive"));
        balanced.push(case(template, "negative"));
    }
    assert!(check(&balanced).is_ok());

    let mut unbalanced = balanced.clone();
    unbalanced[1] = case(expected[0], "positive");
    assert!(check(&unbalanced).is_err());

    let mut foreign = balanced.clone();
    foreign[0] = case("dfb-template-one-hop-relay", "positive");
    assert!(check(&foreign).is_err());

    // The classic sixteen alone are no longer a complete Kotlin core.
    let classic = balanced
        .iter()
        .filter(|(_, case)| KERNEL_TEMPLATE_IDS.contains(&case["template_id"].as_str().unwrap()))
        .cloned()
        .collect::<Vec<_>>();
    assert_eq!(classic.len(), KERNEL_CASE_COUNT);
    assert!(check(&classic).is_err());

    assert!(check(&balanced[..2]).is_err());
}

#[test]
pub(crate) fn typescript_bifrost_kernel_selection_excludes_other_languages() {
    let kernel = json!({
        "language": "typescript",
        "track": "taint",
        "score_tier": "core",
        "tool_model_references": {
            "bifrost": {"policy": "adapters/bifrost/policies/core-typescript-kernel.rqlp"}
        }
    });
    assert!(selected_bifrost_case(&kernel, BifrostRun::TypescriptKernel));

    // The frozen direct-propagation pair keeps the language-agnostic
    // policy but is still a TypeScript kernel assertion.
    let mut direct = kernel.clone();
    direct["tool_model_references"]["bifrost"]["policy"] =
        json!("adapters/bifrost/policies/core-direct.rqlp");
    assert!(selected_bifrost_case(&direct, BifrostRun::TypescriptKernel));

    for language in ["javascript", "python", "java"] {
        let mut other = kernel.clone();
        other["language"] = json!(language);
        assert!(!selected_bifrost_case(&other, BifrostRun::TypescriptKernel));
    }
    let mut javascript_kernel = kernel.clone();
    javascript_kernel["language"] = json!("javascript");
    javascript_kernel["tool_model_references"]["bifrost"]["policy"] =
        json!("adapters/bifrost/policies/core-javascript-kernel.rqlp");
    assert!(!selected_bifrost_case(
        &javascript_kernel,
        BifrostRun::TypescriptKernel
    ));
    assert!(!selected_bifrost_case(&kernel, BifrostRun::PythonKernel));

    let mut calibration = kernel.clone();
    calibration["score_tier"] = json!("calibration");
    assert!(!selected_bifrost_case(
        &calibration,
        BifrostRun::TypescriptKernel
    ));
    let mut unsupported = kernel.clone();
    unsupported["tool_model_references"]["bifrost"] =
        json!({"unsupported_reason": "requires an external model catalog"});
    assert!(selected_bifrost_case(
        &unsupported,
        BifrostRun::TypescriptKernel
    ));
}

#[test]
pub(crate) fn bifrost_csharp_kernel_selects_only_csharp_core_cases() {
    let mut selected = 0;
    for path in case_paths() {
        let case: Value = serde_json::from_str(&fs::read_to_string(path).unwrap()).unwrap();
        if selected_bifrost_case(&case, BifrostRun::CsharpKernel) {
            selected += 1;
            assert_eq!(case["language"], "csharp");
            assert_eq!(case["score_tier"], "core");
            for other in [
                BifrostRun::PythonKernel,
                BifrostRun::KotlinKernel,
                BifrostRun::TypescriptKernel,
            ] {
                assert!(!selected_bifrost_case(&case, other));
            }
        }
    }
    // The C# row is rolled out, so the kernel run covers the expanded core.
    assert_eq!(selected, expected_core_case_count("csharp"));
    assert!(selected > KERNEL_CASE_COUNT);
}

#[test]
pub(crate) fn bifrost_c_and_cpp_kernels_select_disjoint_populations() {
    let mut c = 0;
    let mut c_core = 0;
    let mut cpp = 0;
    for path in case_paths() {
        let case: Value = serde_json::from_str(&fs::read_to_string(path).unwrap()).unwrap();
        if selected_bifrost_case(&case, BifrostRun::CKernel) {
            c += 1;
            if case["score_tier"] == "core" {
                c_core += 1;
            }
            assert_eq!(case["language"], "c");
            assert!(!selected_bifrost_case(&case, BifrostRun::CppKernel));
        }
        if selected_bifrost_case(&case, BifrostRun::CppKernel) {
            cpp += 1;
            assert_eq!(case["language"], "cpp");
            assert_eq!(case["score_tier"], "core");
            for other in [
                BifrostRun::CKernel,
                BifrostRun::CsharpKernel,
                BifrostRun::KotlinKernel,
                BifrostRun::PythonKernel,
                BifrostRun::TypescriptKernel,
            ] {
                assert!(!selected_bifrost_case(&case, other));
            }
        }
    }
    // Both challenge rows are rolled out, but C excludes four challenge
    // templates and C++ one, so the two slices carry different
    // denominators from the same extractor.
    assert_eq!(c_core, expected_core_case_count("c"));
    assert_eq!(c - c_core, 2);
    assert_eq!(cpp, expected_core_case_count("cpp"));
}

#[test]
pub(crate) fn bifrost_go_kernel_selects_only_go_core_cases() {
    let mut selected = 0;
    for path in case_paths() {
        let case: Value = serde_json::from_str(&fs::read_to_string(path).unwrap()).unwrap();
        if selected_bifrost_case(&case, BifrostRun::GoKernel) {
            selected += 1;
            assert_eq!(case["language"], "go");
            assert_eq!(case["score_tier"], "core");
            for other in [
                BifrostRun::PythonKernel,
                BifrostRun::KotlinKernel,
                BifrostRun::TypescriptKernel,
                BifrostRun::CsharpKernel,
            ] {
                assert!(!selected_bifrost_case(&case, other));
            }
        }
    }
    // The Go row is rolled out, so the kernel run covers the expanded core.
    assert_eq!(selected, expected_core_case_count("go"));
    assert!(selected > KERNEL_CASE_COUNT);
}

/// PHP has no CodeQL support in the pinned CLI, so Bifrost and Joern are its
/// two analyzers. The Bifrost slice still may not overlap any other
/// language's kernel population.
#[test]
pub(crate) fn bifrost_php_kernel_selects_only_php_core_cases() {
    let mut selected = 0;
    for path in case_paths() {
        let case: Value = serde_json::from_str(&fs::read_to_string(path).unwrap()).unwrap();
        if selected_bifrost_case(&case, BifrostRun::PhpKernel) {
            selected += 1;
            assert_eq!(case["language"], "php");
            assert_eq!(case["score_tier"], "core");
            for other in [
                BifrostRun::PythonKernel,
                BifrostRun::KotlinKernel,
                BifrostRun::TypescriptKernel,
                BifrostRun::CsharpKernel,
                BifrostRun::GoKernel,
                BifrostRun::CKernel,
                BifrostRun::CppKernel,
                BifrostRun::RustKernel,
                BifrostRun::RubyKernel,
            ] {
                assert!(!selected_bifrost_case(&case, other));
            }
        }
    }
    // PHP's challenge row is rolled out, so the slice covers the expanded
    // 30 templates / 60 assertions, not the classic 32.
    assert_eq!(selected, expected_core_case_count("php"));
    assert_eq!(
        BifrostRun::PhpKernel.expected_core_cases(),
        Some(expected_core_case_count("php"))
    );
}

#[test]
pub(crate) fn bifrost_rust_kernel_selects_only_rust_cases() {
    let mut core = 0;
    let mut extension = 0;
    for path in case_paths() {
        let case: Value = serde_json::from_str(&fs::read_to_string(path).unwrap()).unwrap();
        if selected_bifrost_case(&case, BifrostRun::RustKernel) {
            assert!(rust_kernel_case(&case));
            if case["score_tier"] == "core" {
                core += 1;
            } else {
                assert_eq!(case["score_tier"], "language-extension");
                extension += 1;
            }
            for other in [
                BifrostRun::PythonKernel,
                BifrostRun::KotlinKernel,
                BifrostRun::TypescriptKernel,
                BifrostRun::CsharpKernel,
                BifrostRun::GoKernel,
                BifrostRun::CKernel,
                BifrostRun::CppKernel,
            ] {
                assert!(!selected_bifrost_case(&case, other));
            }
        }
    }
    // The Rust row is rolled out, so the kernel run covers the expanded
    // core: 27 templates and 54 assertions.
    assert_eq!(core, expected_core_case_count("rust"));
    assert!(core > KERNEL_CASE_COUNT_WITHOUT_EXCEPTION_CATCH);
    assert_eq!(
        BifrostRun::RustKernel.expected_core_cases(),
        Some(expected_core_case_count("rust"))
    );
    assert_eq!(extension, 2);
}

/// The Ruby kernel is its own Bifrost population. The tranche is gated on
/// Bifrost's Ruby indexing, so whatever this run produces is capability
/// evidence — but the selection itself must still be exactly the Ruby
/// expanded core assertions and nothing else.
#[test]
pub(crate) fn bifrost_ruby_kernel_selects_only_ruby_core_cases() {
    let mut core = 0;
    for path in case_paths() {
        let case: Value = serde_json::from_str(&fs::read_to_string(path).unwrap()).unwrap();
        if selected_bifrost_case(&case, BifrostRun::RubyKernel) {
            assert!(ruby_core_case(&case));
            core += 1;
            for other in [
                BifrostRun::PythonKernel,
                BifrostRun::KotlinKernel,
                BifrostRun::TypescriptKernel,
                BifrostRun::CsharpKernel,
                BifrostRun::GoKernel,
                BifrostRun::CKernel,
                BifrostRun::CppKernel,
                BifrostRun::RustKernel,
                BifrostRun::PhpKernel,
            ] {
                assert!(!selected_bifrost_case(&case, other));
            }
        } else {
            assert!(!ruby_core_case(&case));
        }
    }
    // The Ruby row is rolled out, so the kernel run covers the expanded
    // core: 30 templates / 60 assertions, not the classic 32.
    assert_eq!(core, expected_core_case_count("ruby"));
    assert!(core > KERNEL_CASE_COUNT);
    assert_eq!(
        BifrostRun::RubyKernel.expected_core_cases(),
        Some(expected_core_case_count("ruby"))
    );
}

#[test]
pub(crate) fn representative_bifrost_incomplete_evidence_stays_inconclusive() {
    let raw = json!({
        "schema_version": 4,
        "execution": {
            "termination": null,
            "terminal_stage": null,
            "pending_policy_ids": ["dataflowbench.taint.core-direct"]
        },
        "runs": [{
            "policy_id": "dataflowbench.taint.core-direct",
            "completion": {
                "type": "inconclusive",
                "reasons": ["partial_discovery", "budget_exhausted"]
            },
            "findings": []
        }]
    });
    assert_eq!(raw_special_outcome(&raw), Some("inconclusive"));
}

#[test]
pub(crate) fn bifrost_runner_failures_are_not_clean_negatives() {
    let case = json!({"expected_flows": []});
    let raw = json!({
        "execution": {"termination": {"type": "error"}},
        "runs": []
    });
    assert_eq!(
        normalize_bifrost(
            Path::new("cases/never/case.json"),
            &case,
            &raw,
            Some(0),
            AnchorDialect::Java,
        )
        .unwrap()
        .0,
        "runner-error"
    );
    assert_eq!(raw_special_outcome(&raw), Some("runner-error"));
    assert_eq!(
        raw_special_outcome(&json!({
            "_dataflowbench_runner": {"outcome": "runner-error", "exit_status": 127}
        })),
        Some("runner-error")
    );
}

/// The smoke population must stay pinned to its frozen 118-case contract:
/// dedicated language-kernel policies never leak into it.
#[test]
pub(crate) fn smoke_selection_is_pinned_to_the_frozen_population() {
    let mut selected = 0usize;
    for path in case_paths() {
        let case: Value = serde_json::from_str(&fs::read_to_string(&path).unwrap()).unwrap();
        if selected_bifrost_case(&case, BifrostRun::Smoke) {
            selected += 1;
            let policy = case["tool_model_references"]["bifrost"]["policy"].as_str();
            if let Some(policy) = policy {
                assert!(
                    !policy.contains("kotlin")
                        && !policy.contains("typescript")
                        && !policy.contains("csharp")
                        && !policy.contains("go")
                        && !policy.contains("rust")
                        && !policy.contains("core-c-kernel")
                        && !policy.contains("core-cpp-kernel"),
                    "smoke selected a dedicated-kernel policy: {policy}"
                );
            }
        }
    }
    assert_eq!(selected, 118, "the smoke population is frozen at 118 cases");
}

/// Prospective precision identities never enter the historical smoke set.
#[test]
pub(crate) fn precision_cases_cannot_widen_the_frozen_smoke_population() {
    let mut count = 0;
    for path in case_paths() {
        let mut case: Value = serde_json::from_str(&fs::read_to_string(&path).unwrap()).unwrap();
        if !crate::precision::template_case(&case) {
            continue;
        }
        count += 1;
        assert!(!selected_bifrost_case(&case, BifrostRun::Smoke));
        // An old smoke policy or explicit unsupported declaration must not
        // turn a new template into a member of the historical population.
        case["tool_model_references"]["bifrost"] = serde_json::json!({
            "policy": BIFROST_JAVA_POLICY,
            "unsupported_reason": "control: prospective identity stays outside smoke"
        });
        assert!(!selected_bifrost_case(&case, BifrostRun::Smoke));
    }
    assert_eq!(count, crate::precision::case_count());
}

/// A challenge case is refused by the smoke selector on template identity
/// alone. The Java, JavaScript, and Python challenge fixtures will name the
/// *same* kernel policies their classic siblings name, so pinning by policy
/// could not have kept them out; without this exclusion the frozen 118
/// would have silently become a different population.
#[test]
pub(crate) fn smoke_refuses_a_challenge_case_that_names_a_smoke_policy() {
    for policy in [
        BIFROST_JAVA_POLICY,
        BIFROST_JAVASCRIPT_POLICY,
        "adapters/bifrost/policies/core-python-kernel.rqlp",
        BIFROST_DIRECT_POLICY,
        BIFROST_DIRECT_POSITIVE_POLICY,
        BIFROST_EXPLICIT_NEGATIVE_POLICY,
    ] {
        let classic = json!({
            "template_id": "dfb-template-direct-propagation",
            "tool_model_references": {"bifrost": {"policy": policy}}
        });
        assert!(
            selected_bifrost_case(&classic, BifrostRun::Smoke),
            "the frozen smoke population still selects {policy}"
        );
        for template in CHALLENGE_TEMPLATE_IDS {
            let challenge = json!({
                "template_id": template,
                "tool_model_references": {"bifrost": {"policy": policy}}
            });
            assert!(
                !selected_bifrost_case(&challenge, BifrostRun::Smoke),
                "smoke selected challenge template {template} through {policy}"
            );
        }
    }
    // Not even a declared capability exclusion re-admits one: the smoke
    // selector short-circuits on `unsupported_reason`, and the challenge
    // refusal is checked first.
    let unsupported = json!({
        "template_id": "dfb-template-chal-deep-relay-chain",
        "tool_model_references": {"bifrost": {"unsupported_reason": "declared out of scope"}}
    });
    assert!(!selected_bifrost_case(&unsupported, BifrostRun::Smoke));
}

/// The dedicated Java and JavaScript Bifrost kernels own their language's
/// whole core population. Java consumes each case's validated declared
/// policy; JavaScript pins its language-qualified policy throughout.
#[test]
pub(crate) fn java_and_javascript_bifrost_kernels_own_their_language_population() {
    let mut java = 0usize;
    let mut javascript = 0usize;
    for path in case_paths() {
        let case: Value = serde_json::from_str(&fs::read_to_string(&path).unwrap()).unwrap();
        if selected_bifrost_case(&case, BifrostRun::JavaKernel) {
            java += 1;
            assert_eq!(case["language"], "java");
            assert_eq!(case["score_tier"], "core");
            let declared_policy = case["tool_model_references"]["bifrost"]["policy"]
                .as_str()
                .unwrap();
            assert_eq!(
                bifrost_policy_for(&case, BifrostRun::JavaKernel).unwrap(),
                declared_policy
            );
            assert!(!selected_bifrost_case(&case, BifrostRun::JavascriptKernel));
        }
        if selected_bifrost_case(&case, BifrostRun::JavascriptKernel) {
            javascript += 1;
            assert_eq!(case["language"], "javascript");
            assert_eq!(case["score_tier"], "core");
            assert_eq!(
                bifrost_policy_for(&case, BifrostRun::JavascriptKernel).unwrap(),
                BIFROST_JAVASCRIPT_POLICY
            );
            assert!(!selected_bifrost_case(&case, BifrostRun::JavaKernel));
        }
    }
    assert_eq!(java, expected_core_case_count("java"));
    assert_eq!(javascript, expected_core_case_count("javascript"));
    // Both rows are rolled out, so both kernels are the expanded 60.
    assert_eq!(
        BifrostRun::JavaKernel.expected_core_cases(),
        Some(expected_core_case_count("java"))
    );
    assert_eq!(
        BifrostRun::JavascriptKernel.expected_core_cases(),
        Some(expected_core_case_count("javascript"))
    );
    // A challenge case joins its language kernel as soon as it exists, and
    // the run's expected count follows the rollout row rather than a
    // hard-coded 32.
    let challenge = json!({
        "language": "javascript",
        "track": "taint",
        "score_tier": "core",
        "template_id": "dfb-template-chal-dispatch-table",
        "tool_model_references": {"bifrost": {"policy": BIFROST_JAVASCRIPT_POLICY}}
    });
    assert!(selected_bifrost_case(
        &challenge,
        BifrostRun::JavascriptKernel
    ));
    assert!(!selected_bifrost_case(&challenge, BifrostRun::Smoke));
}

#[test]
pub(crate) fn java_kernel_preserves_the_direct_pairs_compatible_policies() {
    for policy in [
        BIFROST_DIRECT_POSITIVE_POLICY,
        BIFROST_EXPLICIT_NEGATIVE_POLICY,
    ] {
        let direct_case = json!({
            "language": "java",
            "track": "taint",
            "score_tier": "core",
            "template_id": "dfb-template-direct-propagation",
            "tool_model_references": {"bifrost": {"policy": policy}}
        });
        assert_eq!(
            bifrost_policy_for(&direct_case, BifrostRun::Smoke).unwrap(),
            policy
        );
        assert_eq!(
            bifrost_policy_for(&direct_case, BifrostRun::JavaKernel).unwrap(),
            policy,
            "the Java kernel must not replace compatible legacy selectors"
        );
    }
}

/// A failed Bifrost run is an execution error even under exit status 2;
/// this must match `raw_special_outcome` so a freeze can bind the report.
#[test]
pub(crate) fn failed_bifrost_completion_normalizes_to_runner_error_despite_status_2() {
    let case = json!({"expected_flows": []});
    let raw = json!({
        "runs": [{
            "completion": {"type": "failed", "reasons": ["internal_invariant"]},
            "diagnostics": []
        }]
    });
    let (outcome, _, _) = normalize_bifrost(
        Path::new("cases/never/case.json"),
        &case,
        &raw,
        Some(2),
        AnchorDialect::Java,
    )
    .unwrap();
    assert_eq!(outcome, "runner-error");
    assert_eq!(raw_special_outcome(&raw), Some("runner-error"));

    let inconclusive = json!({
        "runs": [
            {"completion": {"type": "inconclusive"}, "diagnostics": []},
            {"completion": {"type": "failed"}, "diagnostics": []}
        ]
    });
    let (outcome, _, _) = normalize_bifrost(
        Path::new("cases/never/case.json"),
        &case,
        &inconclusive,
        Some(2),
        AnchorDialect::Java,
    )
    .unwrap();
    assert_eq!(outcome, "inconclusive");
    assert_eq!(raw_special_outcome(&inconclusive), Some("inconclusive"));
}

/// A Bifrost modeling policy must make the model load-bearing: the kernel
/// policies' optimistic unmodeled-call default would decide a category P
/// or O cell without the declaration ever being read.
#[test]
pub(crate) fn a_bifrost_modeling_policy_must_require_the_model() {
    let optimistic =
        "(analysis :type taint :mode may :call-modeling (call-modeling :unmodeled optimistic))";
    let error =
        require_bifrost_modeling_load_bearing(optimistic, "adapters/bifrost/policies/x.rqlp")
            .unwrap_err()
            .to_string();
    assert!(error.contains("require-model"), "{error}");

    let silent = "(analysis :type taint :mode may)";
    assert!(
        require_bifrost_modeling_load_bearing(silent, "adapters/bifrost/policies/x.rqlp").is_err()
    );

    let load_bearing =
        "(analysis :type taint :mode may :call-modeling (call-modeling :unmodeled require-model))";
    require_bifrost_modeling_load_bearing(load_bearing, "adapters/bifrost/policies/x.rqlp")
        .unwrap();
    assert_eq!(BIFROST_MODELING_CALL_MODELING, "require-model");
}

/// The bounded-disk contract this cleanup exists to keep: once a case's raw
/// JSON evidence is retained, removing the case workspace deletes the
/// `.bifrost` analyzer store with it but never touches the retained evidence.
#[test]
pub(crate) fn bifrost_workspace_removal_keeps_retained_raw_evidence() {
    let root = unique_test_dir("dataflowbench-bifrost-workspace-test");
    let workspace = root.join("workspace");
    fs::create_dir_all(workspace.join(".bifrost/store")).unwrap();
    fs::write(workspace.join("Fixture.java"), "class Fixture {}").unwrap();
    let raw_dir = root.join("reports/raw/bifrost");
    fs::create_dir_all(&raw_dir).unwrap();
    let raw_path = raw_dir.join("dfb-case.json");
    let raw_body = r#"{"adapter":"bifrost","case_id":"dfb-case","state":"complete"}"#;
    fs::write(&raw_path, raw_body).unwrap();

    CaseWorkspace::adopt(workspace).remove().unwrap();

    assert!(!root.join("workspace").exists());
    assert_eq!(fs::read_to_string(&raw_path).unwrap(), raw_body);
    fs::remove_dir_all(&root).unwrap();
}

/// A case that exits its scope early (spawn failure, `?`) never reached the
/// success-path removal, so the drop guard is what keeps its analyzer store
/// from leaking into the shared temp root.
#[test]
pub(crate) fn a_case_scope_that_ends_early_still_removes_its_workspace() {
    let root = unique_test_dir("dataflowbench-bifrost-workspace-drop-test");
    let workspace = root.join("workspace");
    fs::create_dir_all(workspace.join(".bifrost")).unwrap();
    drop(CaseWorkspace::adopt(workspace.clone()));
    assert!(!workspace.exists());
    fs::remove_dir_all(&root).unwrap();
}

/// Cleanup must hold at the edges: an already-removed workspace is not an
/// error, and `remove` consumes the guard so a removed store cannot be
/// removed twice.
#[test]
pub(crate) fn bifrost_workspace_cleanup_tolerates_an_already_removed_store() {
    let root = unique_test_dir("dataflowbench-bifrost-workspace-missing-test");
    let workspace = root.join("workspace");
    CaseWorkspace::adopt(workspace.clone()).remove().unwrap();
    assert!(!workspace.exists());
    fs::remove_dir_all(&root).unwrap();
}

/// The runner's materialize step hands back a guarded workspace: Bifrost
/// would create its `.bifrost` analyzer store inside it during the
/// invocation, and the guard must remove the whole tree on demand while
/// leaving the source fixtures untouched.
#[test]
pub(crate) fn materialized_bifrost_workspaces_are_guarded_for_cleanup() {
    let root = unique_test_dir("dataflowbench-bifrost-materialize-test");
    let fixture_root = root.join("cases/taint/java");
    fs::create_dir_all(&fixture_root).unwrap();
    fs::write(fixture_root.join("Fixture.java"), "class Fixture {}").unwrap();
    let policy = root.join("policy.rqlp");
    fs::write(&policy, "(analysis :type taint)").unwrap();
    let case_path = fixture_root.join("case.json");
    let case = json!({
        "id": "dfb-workspace-guard-test",
        "fixture_files": ["Fixture.java"]
    });

    let workspace =
        materialize_bifrost_workspace(&case_path, &case, policy.to_str().unwrap(), None).unwrap();
    let workspace_path = workspace.path().to_path_buf();
    assert!(workspace_path.join("Fixture.java").is_file());
    assert!(workspace_path.join("policy.rqlp").is_file());
    assert!(!workspace_path.join("pom.xml").exists());
    fs::create_dir_all(workspace_path.join(".bifrost")).unwrap();

    workspace.remove().unwrap();
    assert!(!workspace_path.exists());
    assert!(fixture_root.join("Fixture.java").is_file());
    fs::remove_dir_all(&root).unwrap();
}

/// The Scala kernel declares the pinned scala-library beside each case, so
/// Bifrost activates the library model from exact local evidence. The
/// declaration is configuration: it is hashed with the policy, and no other
/// run materializes it.
#[test]
pub(crate) fn scala_kernel_materializes_and_hashes_its_dependency_evidence() {
    let scala_core = json!({
        "id": "dfb-scala-dependency-evidence-test",
        "language": "scala",
        "track": "taint",
        "score_tier": "core",
        "model_profile": "benchmark-controlled",
        "fixture_files": ["Fixture.scala"],
        "tool_model_references": {"bifrost": {"policy": BIFROST_SCALA_POLICY}}
    });
    assert_eq!(
        bifrost_dependency_evidence_for(&scala_core, BifrostRun::ScalaKernel),
        Some(BIFROST_SCALA_DEPENDENCY_EVIDENCE)
    );
    assert_eq!(
        bifrost_dependency_evidence_for(&scala_core, BifrostRun::Smoke),
        None
    );
    let cases = vec![(
        PathBuf::from("cases/taint/scala/x/case.json"),
        scala_core.clone(),
    )];
    assert!(
        bifrost_policy_paths(BifrostRun::ScalaKernel, &cases)
            .unwrap()
            .contains(Path::new(BIFROST_SCALA_DEPENDENCY_EVIDENCE))
    );

    let root = unique_test_dir("dataflowbench-bifrost-scala-evidence-test");
    let fixture_root = root.join("cases/taint/scala");
    fs::create_dir_all(&fixture_root).unwrap();
    fs::write(fixture_root.join("Fixture.scala"), "object Fixture").unwrap();
    let workspace = materialize_bifrost_workspace(
        &fixture_root.join("case.json"),
        &scala_core,
        BIFROST_SCALA_POLICY,
        Some(BIFROST_SCALA_DEPENDENCY_EVIDENCE),
    )
    .unwrap();
    assert_eq!(
        fs::read(workspace.path().join("pom.xml")).unwrap(),
        fs::read(BIFROST_SCALA_DEPENDENCY_EVIDENCE).unwrap()
    );
    workspace.remove().unwrap();
    fs::remove_dir_all(&root).unwrap();
}

/// The v0.9.2 Scala history contains a v0.14.0 run made before PR 298 added
/// the scala-library POM. Preserve that policy-only closure as historical,
/// recognize a POM-inclusive v0.14.0 report only by its stamped hash, and
/// require the POM for the v0.14.4 replacement.
#[test]
pub(crate) fn bifrost_scala_configuration_history_is_version_and_hash_bound() {
    let historical_reports = [
        ("reports/bifrost-scala-kernel.json", "bifrost 0.11.4"),
        (
            "reports/releases/v0.9.0/normal/attempts/bifrost-scala-kernel-attempt-01/bifrost-scala-kernel.json",
            "bifrost 0.12.0",
        ),
        (
            "reports/releases/v0.9.1/normal/bifrost-scala-kernel.json",
            "bifrost 0.13.0",
        ),
        (
            "reports/releases/v0.9.2/normal/attempts/bifrost-scala-kernel-attempt-01-series-01/bifrost-scala-kernel.json",
            "bifrost 0.13.1",
        ),
    ];
    let mut case_scan = None;
    for (path, expected_version) in historical_reports {
        let report: Value = serde_json::from_slice(&fs::read(path).unwrap()).unwrap();
        assert_eq!(report["tool_version"], expected_version, "{path}");
        assert_eq!(
            configuration_hash_state_for_report(
                "bifrost-scala-kernel",
                expected_version,
                report["adapter_version"].as_str().unwrap(),
                report["configuration_hash"].as_str().unwrap(),
                &mut case_scan,
            )
            .unwrap(),
            ConfigurationHashState::Current,
            "the {expected_version} policy-only closure remains recognized"
        );
    }

    let pre_amendment: Value = serde_json::from_slice(
        &fs::read(
            "reports/releases/v0.9.2/normal/attempts/bifrost-scala-kernel-attempt-02-series-02/bifrost-scala-kernel.json",
        )
        .unwrap(),
    )
    .unwrap();
    assert_eq!(pre_amendment["tool_version"], "bifrost 0.14.0");

    let pom_paths = current_configuration_paths("bifrost-scala-kernel", &mut case_scan)
        .unwrap()
        .expect("Scala kernel has a repository-derived configuration");
    assert!(pom_paths.contains(Path::new(BIFROST_SCALA_DEPENDENCY_EVIDENCE)));
    let pom_hash = hash_paths(&pom_paths).unwrap();
    let mut policy_only_paths = pom_paths;
    policy_only_paths.remove(Path::new(BIFROST_SCALA_DEPENDENCY_EVIDENCE));
    let policy_only_hash = hash_paths(&policy_only_paths).unwrap();
    assert_ne!(pom_hash, policy_only_hash);
    assert_eq!(
        pre_amendment["configuration_hash"], policy_only_hash,
        "the existing v0.14.0 attempt predates PR 298"
    );
    assert_eq!(
        configuration_hash_state_for_report(
            "bifrost-scala-kernel",
            "bifrost 0.14.0",
            pre_amendment["adapter_version"].as_str().unwrap(),
            &policy_only_hash,
            &mut case_scan,
        )
        .unwrap(),
        ConfigurationHashState::Current
    );
    assert_eq!(
        configuration_hash_state_for_report(
            "bifrost-scala-kernel",
            "bifrost 0.14.0",
            pre_amendment["adapter_version"].as_str().unwrap(),
            &pom_hash,
            &mut case_scan,
        )
        .unwrap(),
        ConfigurationHashState::Current,
        "a post-amendment v0.14.0 report is recognized only with the POM-inclusive hash"
    );
    assert_eq!(
        configuration_hash_state_for_report(
            "bifrost-scala-kernel",
            "bifrost 0.14.4",
            pre_amendment["adapter_version"].as_str().unwrap(),
            &pom_hash,
            &mut case_scan,
        )
        .unwrap(),
        ConfigurationHashState::Current
    );
    assert_eq!(
        configuration_hash_state_for_report(
            "bifrost-scala-kernel",
            "bifrost 0.14.4",
            pre_amendment["adapter_version"].as_str().unwrap(),
            &policy_only_hash,
            &mut case_scan,
        )
        .unwrap(),
        ConfigurationHashState::Drifted {
            current: pom_hash.clone()
        },
        "the v0.14.4 target cannot reuse the legacy policy-only closure"
    );
    for version in [
        "bifrost 0.15.0",
        "bifrost 0.15.5",
        crate::adapters::pins::BIFROST_VERSION,
    ] {
        assert_eq!(
            configuration_hash_state_for_report(
                "bifrost-scala-kernel",
                version,
                pre_amendment["adapter_version"].as_str().unwrap(),
                &pom_hash,
                &mut case_scan,
            )
            .unwrap(),
            ConfigurationHashState::Current,
            "{version} uses the policy-plus-POM configuration closure"
        );
        assert_eq!(
            configuration_hash_state_for_report(
                "bifrost-scala-kernel",
                version,
                pre_amendment["adapter_version"].as_str().unwrap(),
                &policy_only_hash,
                &mut case_scan,
            )
            .unwrap(),
            ConfigurationHashState::Drifted {
                current: pom_hash.clone()
            },
            "{version} cannot borrow an older policy-only closure"
        );
    }
    assert!(
        configuration_hash_state_for_report(
            "bifrost-scala-kernel",
            "bifrost 0.14.3",
            pre_amendment["adapter_version"].as_str().unwrap(),
            &policy_only_hash,
            &mut case_scan,
        )
        .is_err(),
        "an unknown Bifrost version must not inherit the historical fallback"
    );
}

/// Historical Scala policy-only reports predate the POM. Derive those
/// closures in a separate process rooted at a minimal checkout without that
/// later file, so parallel Rust tests never change the process-wide CWD.
#[test]
pub(crate) fn bifrost_scala_legacy_hashes_do_not_require_post_0140_pom() {
    const CHILD: &str = "DFB_BIFROST_SCALA_LEGACY_WITHOUT_POM_TEST_CHILD";
    if std::env::var_os(CHILD).is_some() {
        let policy_path = PathBuf::from(BIFROST_SCALA_POLICY);
        let policy_hash = hash_paths(&std::collections::BTreeSet::from([policy_path])).unwrap();
        let mut case_scan = None;

        for version in [
            "bifrost 0.11.4",
            "bifrost 0.12.0",
            "bifrost 0.13.0",
            "bifrost 0.13.1",
        ] {
            assert_eq!(
                configuration_hash_state_for_report(
                    "bifrost-scala-kernel",
                    version,
                    "bifrost-normal-v092",
                    &policy_hash,
                    &mut case_scan,
                )
                .unwrap(),
                ConfigurationHashState::Current,
                "{version} must retain its exact policy-only closure without the POM"
            );
            assert_eq!(
                configuration_hash_state_for_report(
                    "bifrost-scala-kernel",
                    version,
                    "bifrost-normal-v092",
                    &"0".repeat(64),
                    &mut case_scan,
                )
                .unwrap(),
                ConfigurationHashState::Drifted {
                    current: policy_hash.clone()
                },
                "{version} must reject a mismatched policy-only hash"
            );
        }

        assert_eq!(
            configuration_hash_state_for_report(
                "bifrost-scala-kernel",
                "bifrost 0.14.0",
                "bifrost-normal-v092",
                &policy_hash,
                &mut case_scan,
            )
            .unwrap(),
            ConfigurationHashState::Current,
            "the exact pre-PR-298 v0.14.0 hash remains valid without the POM"
        );

        let modern_error = configuration_hash_state_for_report(
            "bifrost-scala-kernel",
            "bifrost 0.14.4",
            "bifrost-normal-v092",
            &policy_hash,
            &mut case_scan,
        )
        .unwrap_err()
        .to_string();
        assert!(
            modern_error.contains(BIFROST_SCALA_DEPENDENCY_EVIDENCE),
            "the v0.14.4 profile must require its POM, got: {modern_error}"
        );

        for version in [
            "bifrost 0.15.0",
            "bifrost 0.15.5",
            crate::adapters::pins::BIFROST_VERSION,
        ] {
            let modern_error = configuration_hash_state_for_report(
                "bifrost-scala-kernel",
                version,
                "bifrost-normal-v092",
                &policy_hash,
                &mut case_scan,
            )
            .unwrap_err()
            .to_string();
            assert!(
                modern_error.contains(BIFROST_SCALA_DEPENDENCY_EVIDENCE),
                "{version} must require its policy-plus-POM closure, got: {modern_error}"
            );
        }

        let unknown_error = configuration_hash_state_for_report(
            "bifrost-scala-kernel",
            "bifrost 0.14.3",
            "bifrost-normal-v092",
            &policy_hash,
            &mut case_scan,
        )
        .unwrap_err()
        .to_string();
        assert!(
            unknown_error.contains("unregistered tool version"),
            "an unknown version must not inherit a policy-only fallback: {unknown_error}"
        );
        return;
    }

    let root = unique_test_dir("dataflowbench-bifrost-scala-legacy-without-pom");
    let case_relative = Path::new("cases/taint/scala/local-overwrite-negative/case.json");
    let case_destination = root.join(case_relative);
    fs::create_dir_all(case_destination.parent().unwrap()).unwrap();
    fs::copy(case_relative, &case_destination).unwrap();
    let policy_destination = root.join(BIFROST_SCALA_POLICY);
    fs::create_dir_all(policy_destination.parent().unwrap()).unwrap();
    fs::copy(BIFROST_SCALA_POLICY, &policy_destination).unwrap();
    assert!(
        !root.join(BIFROST_SCALA_DEPENDENCY_EVIDENCE).exists(),
        "the isolated fixture must not contain the post-PR-298 POM"
    );

    let output = std::process::Command::new(std::env::current_exe().unwrap())
        .args([
            "--exact",
            "tests::adapters::bifrost::bifrost_scala_legacy_hashes_do_not_require_post_0140_pom",
            "--nocapture",
        ])
        .current_dir(&root)
        .env(CHILD, "1")
        .output()
        .unwrap();
    fs::remove_dir_all(&root).unwrap();
    assert!(
        output.status.success(),
        "isolated historical configuration test failed\nstdout:\n{}\nstderr:\n{}",
        String::from_utf8_lossy(&output.stdout),
        String::from_utf8_lossy(&output.stderr)
    );
}

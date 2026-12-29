//! Regression tests for `crate::native`.

use crate::adapters::bifrost::{
    BIFROST_JAVA_POLICY, BIFROST_NATIVE_DEFAULT_PACKS_FLAG, smoke_population_case,
};
use crate::adapters::bifrost_native::{
    BIFROST_NATIVE_PACK_ARGUMENTS, BIFROST_NATIVE_PACK_RECEIPT, bifrost_native_binding_rule,
    native_bifrost_outcome, verify_bifrost_native_pack,
};
use crate::adapters::codeql::{CODEQL_NATIVE_QUERY_PACKS, CODEQL_NATIVE_SUITE_KIND};
use crate::adapters::flowdroid::{
    FLOWDROID_MODELING_SUMMARIES_DIR, FLOWDROID_NATIVE_CATALOG_ARGUMENT,
};
use crate::adapters::joern::JOERN_MODELING_SCRIPT;
use crate::adapters::pysa::{PYSA_NATIVE_SINK_MODEL, PYSA_NATIVE_SUITE_RELATIVE};
use crate::adapters::semgrep::{SEMGREP_NATIVE_UPSTREAM, SEMGREP_NATIVE_V0101_DIR};
use crate::adapters::{ModelingLanguage, ModelingTool};
use crate::evidence::SarifAnchorMatch;
use crate::freeze::raw_special_outcome_for_case;
use crate::modeling::{
    MODELING_MODEL_PROFILE, MODELING_TEMPLATE_IDS, MODELING_TEMPLATE_PREFIX, ModelingCategory,
    modeling_case, modeling_supported_templates, validate_modeling_cases,
};
use crate::native::{
    BIFROST_NATIVE_PACK_ACTIVATION_IDENTITY, BIFROST_PROBED_NATIVE_ACTIVATION_IDENTITY,
    BIFROST_V0_12_0_VERSION, BIFROST_V0_13_NATIVE_ACTIVATION_IDENTITY, BIFROST_V0_13_VERSION,
    BIFROST_V0_14_0_NATIVE_ACTIVATION_IDENTITY, BIFROST_V0_14_0_VERSION,
    BIFROST_V0_14_4_NATIVE_ACTIVATION_IDENTITY, BIFROST_V0_14_4_VERSION,
    BIFROST_V0_15_1_NATIVE_ACTIVATION_IDENTITY, BIFROST_V0_15_1_VERSION, BIFROST_V0_15_5_VERSION,
    BIFROST_V0_16_0_VERSION, BIFROST_V0_17_4_VERSION, NATIVE_CASE_COUNT, NATIVE_MODEL_PROFILE,
    NATIVE_PARTITION, NATIVE_PARTITION_AMENDMENTS, NATIVE_TEMPLATE_IDS, NATIVE_TEMPLATE_PREFIX,
    benchmark_model_artifacts, native_activation, native_anchor_tally_outcome, native_case,
    native_category, native_configuration_hash, native_partition_outcome, native_partition_reason,
    native_raw_dir, native_report_path, native_sarif_outcome, native_sink_anchor_locations,
    native_supported_templates, native_unsupported_reason, require_no_benchmark_models,
    select_native_cases, validate_native_cases, validate_native_population,
    validate_profile_disjoint_populations,
};
use crate::tests::modeling::modeling_population;
use crate::tests::support::{WITNESSED_IDENTITY, unique_test_dir};
use serde_json::{Value, json};
use std::{collections::BTreeSet, fs, path::PathBuf};

/// FlowDroid's Amendment-A19 native row: the activation contract is live —
/// the shipped catalog and default summary wrapper are the product — but
/// the catalog binds no identity any native template uses, so all six
/// cells are declined from shipped-model text, and the activation shape
/// names the jar-internal catalog rather than any repository path.
#[test]
pub(crate) fn flowdroid_native_partition_declines_all_six_on_catalog_evidence() {
    assert!(native_supported_templates(ModelingTool::Flowdroid, ModelingLanguage::Java).is_empty());
    for template in NATIVE_TEMPLATE_IDS {
        let reason =
            native_partition_reason(ModelingTool::Flowdroid, ModelingLanguage::Java, template)
                .unwrap()
                .expect("every FlowDroid native cell is declined");
        assert!(reason.contains("Amendment A19"), "{template}: {reason}");
    }
    let activation =
        native_activation(ModelingTool::Flowdroid, ModelingLanguage::Java, "2.15.1").unwrap();
    assert_eq!(
        activation.arguments,
        vec![
            "-s".to_string(),
            FLOWDROID_NATIVE_CATALOG_ARGUMENT.to_string()
        ]
    );
    require_no_benchmark_models(ModelingTool::Flowdroid, &activation.arguments).unwrap();
    assert!(activation.configuration_paths.is_empty());
    // Amendment A22 preregistered S, P and Z; Amendment A40 added E.
    assert_eq!(
        modeling_supported_templates(ModelingTool::Opentaint).len(),
        8
    );
}

/// Amendment A17's activation shape: the shipped suite with `--no-verify`,
/// no benchmark-authored model in the arguments, and the retained-evidence
/// guard keyed to the shipped `os.system` sink model.
#[test]
pub(crate) fn pysa_native_activation_is_the_shipped_suite() {
    let activation = native_activation(
        ModelingTool::Pysa,
        ModelingLanguage::Python,
        WITNESSED_IDENTITY,
    )
    .unwrap();
    assert!(activation.identity.contains(PYSA_NATIVE_SUITE_RELATIVE));
    assert!(activation.arguments.contains(&"--no-verify".to_string()));
    require_no_benchmark_models(ModelingTool::Pysa, &activation.arguments).unwrap();
    assert_eq!(PYSA_NATIVE_SINK_MODEL, "os.system");
}

// -----------------------------------------------------------------------
// The tool-native model profile.
// -----------------------------------------------------------------------

/// One synthetic tool-native case, carrying every field the native
/// validators read.
pub(crate) fn native_case_value(template: &str, polarity: &str, language: &str) -> Value {
    let short = template
        .strip_prefix(NATIVE_TEMPLATE_PREFIX)
        .expect("a tool-native template");
    json!({
        "id": format!("dfb-taint-{language}-native-{short}-{polarity}"),
        "template_id": template,
        "polarity": polarity,
        "score_tier": "modeling",
        "track": "taint",
        "language": language,
        "model_profile": NATIVE_MODEL_PROFILE,
        "feature_tags": ["modeled-external", "intraprocedural"],
        "expected_analysis_capability": {"kind": "native-source-sink-coverage"}
    })
}

/// A whole balanced tool-native population for one language: 12 assertions
/// over the preregistered six.
pub(crate) fn native_population(language: &str) -> Vec<(PathBuf, Value)> {
    let mut cases = Vec::new();
    for template in NATIVE_TEMPLATE_IDS {
        for polarity in ["positive", "negative"] {
            cases.push((
                PathBuf::from(format!(
                    "cases/taint/{language}/{template}-{polarity}/case.json"
                )),
                native_case_value(template, polarity, language),
            ));
        }
    }
    cases
}

/// The six template IDs are the document's, unique, and all carry the
/// profile's structural prefix.
#[test]
pub(crate) fn native_templates_are_the_preregistered_six() {
    assert_eq!(NATIVE_TEMPLATE_IDS.len(), 6);
    assert_eq!(NATIVE_CASE_COUNT, 12);
    let unique: BTreeSet<&str> = NATIVE_TEMPLATE_IDS.into_iter().collect();
    assert_eq!(unique.len(), 6);
    for template in NATIVE_TEMPLATE_IDS {
        assert!(
            template.starts_with(NATIVE_TEMPLATE_PREFIX),
            "{template} lacks the tool-native prefix"
        );
        assert!(
            !template.starts_with(MODELING_TEMPLATE_PREFIX),
            "{template} collides with the benchmark-controlled family"
        );
    }
}

/// Each native template reports under exactly one modeling category, and
/// the six cover all six — which is what lets a native scorecard be read
/// beside a benchmark-controlled one category for category.
#[test]
pub(crate) fn every_native_template_maps_to_one_category() {
    let categories: BTreeSet<ModelingCategory> = NATIVE_TEMPLATE_IDS
        .into_iter()
        .map(|template| native_category(template).expect("a category"))
        .collect();
    assert_eq!(categories.len(), 6);
    assert_eq!(
        native_category("dfb-template-native-source-sink"),
        Some(ModelingCategory::SourcesAndSinks)
    );
    assert_eq!(
        native_category("dfb-template-native-persistence"),
        Some(ModelingCategory::Persistence)
    );
    assert_eq!(native_category("dfb-template-model-declared-source"), None);
    assert_eq!(native_category("dfb-template-direct-propagation"), None);
}

/// Every tool × template cell is preregistered, and a template outside the
/// six is an error rather than a silent scored default.
#[test]
pub(crate) fn the_native_partition_decides_every_tool_and_template() {
    // One cell per tool per template, for every tool in `ALL` — derived,
    // not a literal, for the same reason as the modeling count above.
    assert_eq!(
        NATIVE_PARTITION.len(),
        ModelingTool::ALL.len() * NATIVE_TEMPLATE_IDS.len()
    );
    for tool in ModelingTool::ALL.iter().copied() {
        for template in NATIVE_TEMPLATE_IDS {
            for language in [
                ModelingLanguage::Java,
                ModelingLanguage::Javascript,
                ModelingLanguage::Python,
            ] {
                native_partition_reason(tool, language, template).unwrap_or_else(|_| {
                    panic!(
                        "no cell for {} × {} × {template}",
                        tool.key(),
                        language.key()
                    )
                });
            }
        }
    }
    assert!(
        native_partition_reason(
            ModelingTool::Codeql,
            ModelingLanguage::Java,
            "dfb-template-model-declared-source"
        )
        .is_err()
    );
    assert!(
        native_partition_reason(
            ModelingTool::Codeql,
            ModelingLanguage::Java,
            "dfb-template-chal-dispatch-table"
        )
        .is_err()
    );
}

/// The scored counts are the preregistration's partition summary as
/// amended. CodeQL entered with six of six and the other three with
/// nothing, which is a statement about product packaging rather than about
/// an engine — Joern scores four of six *categories* on the
/// benchmark-controlled matrix with the same engine. Amendment A8
/// promotes Semgrep CE's six Python cells on the evidence of the vendored
/// snapshot, and touches no other language.
#[test]
pub(crate) fn native_partition_scored_counts_match_the_preregistration() {
    for language in [
        ModelingLanguage::Java,
        ModelingLanguage::Javascript,
        ModelingLanguage::Python,
    ] {
        assert_eq!(
            native_supported_templates(ModelingTool::Codeql, language),
            NATIVE_TEMPLATE_IDS.to_vec()
        );
        // Amendment A39: scored where a rule the default scan runs binds the
        // template's endpoints. Java's rule has no entry-point source, and
        // JavaScript's rule is opt-in.
        let bifrost = native_supported_templates(ModelingTool::Bifrost, language);
        match language {
            ModelingLanguage::Python => assert_eq!(bifrost, NATIVE_TEMPLATE_IDS.to_vec()),
            ModelingLanguage::Java => {
                assert_eq!(bifrost.len(), 5);
                assert!(!bifrost.contains(&"dfb-template-native-entrypoint"));
            }
            ModelingLanguage::Javascript => assert!(bifrost.is_empty()),
        }
        assert!(native_supported_templates(ModelingTool::Joern, language).is_empty());
        // Amendment A14: Infer declines all six on a measured silence. The
        // partition decides every language's cells, but only Java has an
        // Infer native denominator — `native_activation` refuses the other
        // two before a run can be shaped.
        assert!(native_supported_templates(ModelingTool::Infer, language).is_empty());
        // Amendment A23: the pinned OpenTaint release ships propagation
        // models and no endpoint catalog, so nothing activates. (The row
        // itself is Java-only; the partition cells exist for every
        // language, and the activation shape is what refuses the others.)
        assert!(native_supported_templates(ModelingTool::Opentaint, language).is_empty());
    }
    // Amendment A8: Python only.
    assert_eq!(
        native_supported_templates(ModelingTool::Semgrep, ModelingLanguage::Python),
        NATIVE_TEMPLATE_IDS.to_vec()
    );
    assert!(native_supported_templates(ModelingTool::Semgrep, ModelingLanguage::Java).is_empty());
    assert!(
        native_supported_templates(ModelingTool::Semgrep, ModelingLanguage::Javascript).is_empty()
    );
}

/// Every amendment row names one of the six preregistered templates, so a
/// typo cannot silently create a seventh cell that decides nothing.
#[test]
pub(crate) fn native_partition_amendments_name_preregistered_templates() {
    for (tool, language, template, _) in NATIVE_PARTITION_AMENDMENTS {
        assert!(
            NATIVE_TEMPLATE_IDS.contains(&template),
            "{} × {} amends {template}, which is not a preregistered template",
            tool.key(),
            language.key()
        );
    }
}

/// The partition is decided by template identity, never by a fixture's
/// tags: rewriting `feature_tags` cannot move a cell between the scored and
/// `unsupported` partitions.
#[test]
pub(crate) fn the_native_partition_is_tag_proof() {
    let template = "dfb-template-native-summary";
    let baseline = native_unsupported_reason(
        ModelingTool::Joern,
        ModelingLanguage::Java,
        template,
        WITNESSED_IDENTITY,
    )
    .unwrap();
    assert!(baseline.is_some());
    for tags in [
        json!([]),
        json!(["modeled-external"]),
        json!(["summary-required", "heap-access-path"]),
    ] {
        let mut case = native_case_value(template, "positive", "java");
        case["feature_tags"] = tags;
        assert_eq!(
            native_unsupported_reason(
                ModelingTool::Joern,
                ModelingLanguage::Java,
                case["template_id"].as_str().unwrap(),
                WITNESSED_IDENTITY
            )
            .unwrap(),
            baseline
        );
    }
    let scored = "dfb-template-native-summary";
    assert!(
        native_unsupported_reason(
            ModelingTool::Codeql,
            ModelingLanguage::Java,
            scored,
            WITNESSED_IDENTITY
        )
        .unwrap()
        .is_none()
    );
}

/// A declined cell's reason is retained verbatim and attributed to the
/// **witnessed** tool identity and the document that decided it.
///
/// The Bifrost row is the one that makes the witnessing matter: it declines
/// all six templates and hands the analyzer nothing, so these twelve
/// rationales are the whole of its evidence and the identity they name has
/// to be one the run actually read.
#[test]
pub(crate) fn native_unsupported_reasons_are_retained_and_attributed() {
    let reason = native_unsupported_reason(
        ModelingTool::Bifrost,
        ModelingLanguage::Java,
        "dfb-template-native-sanitizer",
        WITNESSED_IDENTITY,
    )
    .unwrap()
    .expect("declined");
    // Amendment A10 replaced the withdrawn README citation; Amendment A32
    // then re-grounded the same decline on the catalog v0.10.9 actually ships.
    assert!(reason.contains("restated by Amendment A10"));
    assert!(reason.contains("re-grounded by Amendment A32"));
    assert!(reason.contains("declares no sanitizer"));
    assert!(reason.contains(WITNESSED_IDENTITY));
    assert!(reason.contains("docs/native-profile.md"));
    for tool in ModelingTool::ALL.iter().copied() {
        for template in NATIVE_TEMPLATE_IDS {
            if let Some(reason) = native_unsupported_reason(
                tool,
                ModelingLanguage::Java,
                template,
                WITNESSED_IDENTITY,
            )
            .unwrap()
            {
                assert!(reason.contains(WITNESSED_IDENTITY));
                assert!(reason.contains(template));
            }
        }
    }
}

/// Bifrost's v0.13.0 empty standalone catalog is an exact-version amendment:
/// it changes neither the v0.12.0 rationale nor an unknown/future identity.
/// The activation identity and hash change because the v0.13.0 standalone
/// engine has no active product policy packs, while the six native cells stay
/// in the unsupported partition for every native language.
#[test]
pub(crate) fn bifrost_v013_native_amendment_is_exact_and_version_scoped() {
    let v013 = native_activation(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        BIFROST_V0_13_VERSION,
    )
    .unwrap();
    let expected_v013_identity =
        format!("{BIFROST_V0_13_VERSION} — {BIFROST_V0_13_NATIVE_ACTIVATION_IDENTITY}");
    assert_eq!(&v013.identity, &expected_v013_identity);
    assert_eq!(
        &v013.arguments,
        &vec![BIFROST_NATIVE_DEFAULT_PACKS_FLAG.to_string()]
    );
    let expected_v013_paths = BTreeSet::from([
        PathBuf::from("reports/releases/v0.9.1/acquisition/builtin-policy-catalog.json"),
        PathBuf::from("reports/releases/v0.9.1/acquisition/help.txt"),
        PathBuf::from("docs/releases/v0.9.1-native.md"),
    ]);
    assert_eq!(v013.configuration_paths, expected_v013_paths);
    for path in &v013.configuration_paths {
        assert!(
            path.is_file(),
            "v0.13 native configuration is missing: {}",
            path.display()
        );
    }

    let v012 = native_activation(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        BIFROST_V0_12_0_VERSION,
    )
    .unwrap();
    assert_eq!(
        &v012.identity,
        &format!("{BIFROST_V0_12_0_VERSION} built-in policy packs")
    );
    assert!(v012.configuration_paths.is_empty());

    let near_match_error = native_activation(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        "bifrost 0.13.0-dev",
    )
    .err()
    .expect("near-match Bifrost versions must not inherit a registered activation");
    assert!(
        near_match_error
            .to_string()
            .contains("unregistered tool version")
    );
    assert_ne!(
        native_configuration_hash(&v013).unwrap(),
        native_configuration_hash(&v012).unwrap()
    );

    for language in [
        ModelingLanguage::Java,
        ModelingLanguage::Javascript,
        ModelingLanguage::Python,
    ] {
        for template in NATIVE_TEMPLATE_IDS {
            assert!(
                native_unsupported_reason(
                    ModelingTool::Bifrost,
                    language,
                    template,
                    BIFROST_V0_13_VERSION
                )
                .unwrap()
                .is_some()
            );
        }
    }

    let v013_reason = native_unsupported_reason(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        "dfb-template-native-source-sink",
        BIFROST_V0_13_VERSION,
    )
    .unwrap()
    .expect("v0.13 native cell is declined");
    assert!(
        v013_reason.contains("reports/releases/v0.9.1/acquisition/builtin-policy-catalog.json")
    );
    assert!(v013_reason.contains("reports/releases/v0.9.1/acquisition/help.txt"));
    assert!(v013_reason.contains("schema version 2"));
    assert!(v013_reason.contains("packs: []"));
    assert!(v013_reason.contains("standalone engine ships no product policy rules"));
    assert!(v013_reason.contains("--build-identity"));
    assert!(v013_reason.contains("tool_build_identity"));
    assert!(v013_reason.contains("unsupported"));
    assert!(v013_reason.contains("not-reached"));
    assert!(v013_reason.contains("Bifrost-packs"));
    assert!(v013_reason.contains("docs/releases/v0.9.1-native.md"));
    assert!(!v013_reason.contains("Current v0.7.1 evidence"));
    assert!(!v013_reason.contains("Amendment A32"));

    let v012_reason = native_unsupported_reason(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        "dfb-template-native-source-sink",
        "bifrost 0.12.0",
    )
    .unwrap()
    .expect("v0.12 native cell is declined");
    assert!(v012_reason.contains("Current v0.7.1 evidence"));
    assert!(v012_reason.contains("Amendment A32"));
    assert!(!v012_reason.contains("reports/releases/v0.9.1"));

    let unknown_reason = native_unsupported_reason(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        "dfb-template-native-source-sink",
        "bifrost 0.13.0-dev",
    )
    .unwrap()
    .expect("near-match identity is still declined");
    assert!(unknown_reason.contains("Current v0.7.1 evidence"));
    assert!(unknown_reason.contains("Amendment A32"));
    assert!(!unknown_reason.contains("reports/releases/v0.9.1"));
}

/// The v0.14.0 amendment binds only the fresh v0.9.2 acquisition and its
/// explicit open-pack boundary. The earlier v0.13.0 evidence remains an
/// independent activation profile with its original paths and identity.
#[test]
pub(crate) fn bifrost_v0140_native_amendment_binds_fresh_evidence_and_env() {
    assert_eq!(BIFROST_V0_14_0_VERSION, "bifrost 0.14.0");
    assert_ne!(
        BIFROST_V0_14_0_VERSION,
        crate::adapters::pins::BIFROST_VERSION,
        "the frozen v0.14.0 evidence profile must remain independent of the current pin"
    );
    let v0140 = native_activation(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        BIFROST_V0_14_0_VERSION,
    )
    .unwrap();
    assert_eq!(
        v0140.identity,
        format!(
            "{BIFROST_V0_14_0_VERSION} — {BIFROST_V0_14_0_NATIVE_ACTIVATION_IDENTITY}; BIFROST_OPEN_PACKS_DISABLE=1"
        )
    );
    assert_eq!(
        v0140.arguments,
        vec![BIFROST_NATIVE_DEFAULT_PACKS_FLAG.to_string()]
    );
    let expected_paths = BTreeSet::from([
        PathBuf::from("reports/releases/v0.9.2/qualification/bifrost-v0140-01/version.stdout.txt"),
        PathBuf::from(
            "reports/releases/v0.9.2/qualification/bifrost-v0140-01/build-identity.stdout.txt",
        ),
        PathBuf::from(
            "reports/releases/v0.9.2/qualification/bifrost-v0140-01/catalog-list-policies.stdout.txt",
        ),
        PathBuf::from("reports/releases/v0.9.2/qualification/bifrost-v0140-01/help.stdout.txt"),
        PathBuf::from("reports/releases/v0.9.2/qualification/bifrost-v0140-01/acquisition.json"),
        PathBuf::from("adapters/pins/v0.9.2-bifrost-v0140.json"),
    ]);
    assert_eq!(v0140.configuration_paths, expected_paths);
    assert!(v0140.configuration_paths.iter().all(|path| path.is_file()));

    let reason = native_unsupported_reason(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        "dfb-template-native-source-sink",
        BIFROST_V0_14_0_VERSION,
    )
    .unwrap()
    .expect("v0.14.0 native cell is declined");
    assert!(reason.contains("schema version 2 with `packs: []`"));
    assert!(reason.contains("BIFROST_OPEN_PACKS_DISABLE=1"));
    assert!(
        reason.contains("reports/releases/v0.9.2/qualification/bifrost-v0140-01/acquisition.json")
    );
    assert!(reason.contains("c11a13ffa03ebea154f587b899954e412b5b871e"));
    assert!(!reason.contains("ff5cf473f4ad414751911ff93ef79e1df1d35823"));
    assert!(reason.contains("unsupported"));
    assert!(reason.contains("never a clean `not-reached` negative"));
    assert!(!reason.contains("reports/releases/v0.9.1"));

    let v0130 = native_activation(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        BIFROST_V0_13_VERSION,
    )
    .unwrap();
    assert_eq!(
        v0130.identity,
        format!("{BIFROST_V0_13_VERSION} — {BIFROST_V0_13_NATIVE_ACTIVATION_IDENTITY}")
    );
    assert!(v0130.configuration_paths.contains(&PathBuf::from(
        "reports/releases/v0.9.1/acquisition/builtin-policy-catalog.json"
    )));
    assert!(!v0130.identity.contains("BIFROST_OPEN_PACKS_DISABLE"));
}

/// The v0.14.4 native activation binds its own acquisition and fresh control
/// outputs. The older v0.14.0 profile remains immutable, and a near-match
/// identity cannot borrow either version's empty-catalog evidence.
#[test]
pub(crate) fn bifrost_v0144_native_amendment_binds_fresh_evidence_and_env() {
    assert_eq!(BIFROST_V0_14_4_VERSION, "bifrost 0.14.4");
    assert_ne!(
        BIFROST_V0_14_4_VERSION,
        crate::adapters::pins::BIFROST_VERSION,
        "the historical v0.14.4 native evidence remains version scoped"
    );
    let v0144 = native_activation(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        BIFROST_V0_14_4_VERSION,
    )
    .unwrap();
    assert_eq!(
        v0144.identity,
        format!(
            "{BIFROST_V0_14_4_VERSION} — {BIFROST_V0_14_4_NATIVE_ACTIVATION_IDENTITY}; BIFROST_OPEN_PACKS_DISABLE=1"
        )
    );
    assert_eq!(
        v0144.arguments,
        vec![BIFROST_NATIVE_DEFAULT_PACKS_FLAG.to_string()]
    );
    let expected_paths = BTreeSet::from([
        PathBuf::from(
            "reports/releases/v0.9.2/qualification/bifrost-v0144-01/controls-attempt-01/stdout/identity-version.txt",
        ),
        PathBuf::from(
            "reports/releases/v0.9.2/qualification/bifrost-v0144-01/controls-attempt-01/stdout/identity-build.txt",
        ),
        PathBuf::from(
            "reports/releases/v0.9.2/qualification/bifrost-v0144-01/controls-attempt-01/stdout/catalog-list-policies.txt",
        ),
        PathBuf::from("reports/releases/v0.9.2/acquisition/bifrost-v0144-01/help.stdout.txt"),
        PathBuf::from(
            "reports/releases/v0.9.2/acquisition/bifrost-v0144-01/acquisition-receipt.json",
        ),
        PathBuf::from("adapters/pins/v0.9.2-bifrost-v0144.json"),
    ]);
    assert_eq!(v0144.configuration_paths, expected_paths);
    assert!(v0144.configuration_paths.iter().all(|path| path.is_file()));

    let reason = native_unsupported_reason(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        "dfb-template-native-source-sink",
        BIFROST_V0_14_4_VERSION,
    )
    .unwrap()
    .expect("the empty v0.14.4 catalog still declines the native cell");
    assert!(reason.contains("schema version 2 with `packs: []`"));
    assert!(reason.contains("BIFROST_OPEN_PACKS_DISABLE=1"));
    assert!(reason.contains("unsupported"));
    assert!(reason.contains("never a clean `not-reached` negative"));
    assert!(reason.contains("bifrost-v0144-01"));
    assert!(reason.contains("ff5cf473f4ad414751911ff93ef79e1df1d35823"));
    assert!(!reason.contains("bifrost-v0140-01"));

    let near_miss = "bifrost 0.14.4-dev";
    for unknown_version in [near_miss, "bifrost 0.15.0"] {
        let error = native_activation(
            ModelingTool::Bifrost,
            ModelingLanguage::Python,
            unknown_version,
        )
        .err()
        .expect("unknown Bifrost native versions must be rejected");
        assert!(
            error.to_string().contains("unregistered tool version"),
            "unknown native profile {unknown_version} must fail: {error:#}"
        );
    }
    let near_miss_reason = native_unsupported_reason(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        "dfb-template-native-source-sink",
        near_miss,
    )
    .unwrap()
    .unwrap();
    assert!(near_miss_reason.contains("Current v0.7.1 evidence"));
    assert!(!near_miss_reason.contains("bifrost-v0140-01"));
    assert!(!near_miss_reason.contains("bifrost-v0144-01"));
}

/// The v0.15.1 native activation is bound to its own acquisition receipt and
/// fresh controls. v0.14.4 and diagnostic-only v0.15.0 identities cannot
/// borrow the new pin's evidence.
#[test]
pub(crate) fn bifrost_v0151_native_amendment_binds_fresh_evidence_and_env() {
    assert_eq!(BIFROST_V0_15_1_VERSION, "bifrost 0.15.1");
    assert_ne!(
        BIFROST_V0_15_1_VERSION,
        crate::adapters::pins::BIFROST_VERSION,
        "v0.15.1 is historical once the profile moves past it"
    );

    let v0151 = native_activation(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        BIFROST_V0_15_1_VERSION,
    )
    .unwrap();
    assert_eq!(
        v0151.identity,
        format!(
            "{BIFROST_V0_15_1_VERSION} — {BIFROST_V0_15_1_NATIVE_ACTIVATION_IDENTITY}; BIFROST_OPEN_PACKS_DISABLE=1"
        )
    );
    assert_eq!(
        v0151.arguments,
        vec![BIFROST_NATIVE_DEFAULT_PACKS_FLAG.to_string()]
    );
    let expected_paths = BTreeSet::from([
        PathBuf::from(
            "reports/releases/v0.9.2/qualification/bifrost-v0151-01/controls-attempt-01/stdout/identity-version.txt",
        ),
        PathBuf::from(
            "reports/releases/v0.9.2/qualification/bifrost-v0151-01/controls-attempt-01/stdout/identity-build.txt",
        ),
        PathBuf::from(
            "reports/releases/v0.9.2/qualification/bifrost-v0151-01/controls-attempt-01/stdout/catalog-list-policies.txt",
        ),
        PathBuf::from("reports/releases/v0.9.2/acquisition/bifrost-v0151-01/help.stdout.txt"),
        PathBuf::from(
            "reports/releases/v0.9.2/acquisition/bifrost-v0151-01/acquisition-receipt.json",
        ),
        PathBuf::from("adapters/pins/v0.9.2-bifrost-v0151.json"),
    ]);
    assert_eq!(v0151.configuration_paths, expected_paths);
    assert!(v0151.configuration_paths.iter().all(|path| path.is_file()));

    let reason = native_unsupported_reason(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        "dfb-template-native-source-sink",
        BIFROST_V0_15_1_VERSION,
    )
    .unwrap()
    .expect("the empty v0.15.1 catalog still declines the native cell");
    assert!(reason.contains("schema version 2 with `packs: []`"));
    assert!(reason.contains("BIFROST_OPEN_PACKS_DISABLE=1"));
    assert!(reason.contains("unsupported"));
    assert!(reason.contains("bifrost-v0151-01"));
    assert!(reason.contains("90d820b9ee3b1bcca9e3dd2a049b1b51dc854b69"));
    assert!(!reason.contains("bifrost-v0144-01"));
    assert!(!reason.contains("bifrost-v0155-01"));
    assert!(!reason.contains("bifrost-v0160-01"));
}

/// The v0.15.5 native activation that execution-01 measured is bound to its
/// own acquisition receipt and identity probes. It stays fixed after the
/// prospective pin moves to v0.16.0: the activation hash and the retained
/// unsupported reason in the execution-01 report are reproduced exactly, and
/// v0.15.1 keeps its own controls.
#[test]
pub(crate) fn bifrost_v0155_native_activation_binds_acquisition_probes_and_env() {
    assert_eq!(BIFROST_V0_15_5_VERSION, "bifrost 0.15.5");
    assert_ne!(
        BIFROST_V0_15_5_VERSION,
        crate::adapters::pins::BIFROST_VERSION,
        "v0.15.5 is historical once the profile moves to v0.16.0"
    );

    let v0155 = native_activation(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        BIFROST_V0_15_5_VERSION,
    )
    .unwrap();
    assert_eq!(
        v0155.identity,
        format!(
            "{BIFROST_V0_15_5_VERSION} — {BIFROST_PROBED_NATIVE_ACTIVATION_IDENTITY}; BIFROST_OPEN_PACKS_DISABLE=1"
        )
    );
    assert_eq!(
        v0155.arguments,
        vec![BIFROST_NATIVE_DEFAULT_PACKS_FLAG.to_string()]
    );
    let acquisition = "reports/releases/v0.10.0/acquisition/bifrost-v0155-01";
    let expected_paths = BTreeSet::from([
        PathBuf::from(format!("{acquisition}/version.stdout.txt")),
        PathBuf::from(format!("{acquisition}/build-identity.stdout.txt")),
        PathBuf::from(format!("{acquisition}/catalog-list-policies.stdout.txt")),
        PathBuf::from(format!("{acquisition}/help.stdout.txt")),
        PathBuf::from(format!("{acquisition}/acquisition-receipt.json")),
        PathBuf::from("adapters/pins/v0.10.0-bifrost-v0155.json"),
    ]);
    assert_eq!(v0155.configuration_paths, expected_paths);
    assert!(v0155.configuration_paths.iter().all(|path| path.is_file()));

    let reason = native_unsupported_reason(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        "dfb-template-native-source-sink",
        BIFROST_V0_15_5_VERSION,
    )
    .unwrap()
    .expect("the empty v0.15.5 catalog still declines the native cell");
    assert!(reason.contains("schema version 2 with `packs: []`"));
    assert!(reason.contains("BIFROST_OPEN_PACKS_DISABLE=1"));
    assert!(reason.contains("unsupported"));
    assert!(reason.contains("bifrost-v0155-01"));
    assert!(reason.contains("5fddba999212cb83f5e44a7df5675bb13de4e83b"));
    assert!(!reason.contains("bifrost-v0151-01"));
    assert!(!reason.contains("bifrost-v0160-01"));

    let retained: Value = serde_json::from_slice(
        &fs::read("reports/releases/v0.10.0/execution-01/groups/bifrost-python-native/report.json")
            .unwrap(),
    )
    .unwrap();
    assert_eq!(retained["tool_version"], BIFROST_V0_15_5_VERSION);
    assert_eq!(
        retained["configuration_hash"],
        native_configuration_hash(&v0155).unwrap()
    );
    let retained_reason = retained["results"]
        .as_array()
        .unwrap()
        .iter()
        .find(|result| result["case_id"] == "dfb-taint-python-native-source-sink-negative")
        .unwrap()["diagnostics"][0]
        .as_str()
        .unwrap();
    assert!(
        retained_reason.ends_with(&reason),
        "the execution-01 report retains the v0.15.5 reason verbatim"
    );
}

/// The published v0.10.0 reports were made with v0.16.0. Their activation hash
/// must keep deriving after the prospective pin moves to v0.17.4.
#[test]
pub(crate) fn bifrost_v0160_native_activation_binds_acquisition_probes_and_env() {
    assert_eq!(BIFROST_V0_16_0_VERSION, "bifrost 0.16.0");
    assert_ne!(
        BIFROST_V0_16_0_VERSION,
        crate::adapters::pins::BIFROST_VERSION,
        "v0.16.0 is historical once the profile moves to v0.17.4"
    );

    let v0160 = native_activation(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        BIFROST_V0_16_0_VERSION,
    )
    .unwrap();
    assert_eq!(
        v0160.identity,
        format!(
            "{BIFROST_V0_16_0_VERSION} — {BIFROST_PROBED_NATIVE_ACTIVATION_IDENTITY}; BIFROST_OPEN_PACKS_DISABLE=1"
        )
    );
    assert_eq!(
        v0160.arguments,
        vec![BIFROST_NATIVE_DEFAULT_PACKS_FLAG.to_string()]
    );
    let acquisition = "reports/releases/v0.10.0/acquisition/bifrost-v0160-01";
    let expected_paths = BTreeSet::from([
        PathBuf::from(format!("{acquisition}/version.stdout.txt")),
        PathBuf::from(format!("{acquisition}/build-identity.stdout.txt")),
        PathBuf::from(format!("{acquisition}/catalog-list-policies.stdout.txt")),
        PathBuf::from(format!("{acquisition}/help.stdout.txt")),
        PathBuf::from(format!("{acquisition}/acquisition-receipt.json")),
        PathBuf::from("adapters/pins/v0.10.0-bifrost-v0160.json"),
    ]);
    assert_eq!(v0160.configuration_paths, expected_paths);
    assert!(v0160.configuration_paths.iter().all(|path| path.is_file()));

    let reason = native_unsupported_reason(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        "dfb-template-native-source-sink",
        BIFROST_V0_16_0_VERSION,
    )
    .unwrap()
    .expect("the empty v0.16.0 catalog still declines the native cell");
    assert!(reason.contains("schema version 2 with `packs: []`"));
    assert!(reason.contains("BIFROST_OPEN_PACKS_DISABLE=1"));
    assert!(reason.contains("unsupported"));
    assert!(reason.contains("bifrost-v0160-01"));
    assert!(reason.contains("e9c1103f2e2af93cd645de4d832b74bd80131016"));
    assert!(!reason.contains("bifrost-v0155-01"));
    assert!(!reason.contains("bifrost-v0151-01"));

    let retained: Value = serde_json::from_slice(
        &fs::read("reports/releases/v0.10.0/execution-01/bifrost-0160-01/groups/bifrost-python-native/report.json")
            .unwrap(),
    )
    .unwrap();
    assert_eq!(retained["tool_version"], BIFROST_V0_16_0_VERSION);
    assert_eq!(
        retained["configuration_hash"],
        native_configuration_hash(&v0160).unwrap()
    );

    // A near-match identity cannot borrow the v0.16.0 probes.
    assert!(
        native_activation(
            ModelingTool::Bifrost,
            ModelingLanguage::Python,
            "bifrost 0.16.1",
        )
        .is_err()
    );
}

/// The prospective v0.17.4 native activation is bound to its own acquisition
/// receipt and identity probes, and cannot borrow an earlier release's.
#[test]
pub(crate) fn bifrost_v0174_native_activation_binds_acquisition_probes_and_env() {
    assert_eq!(BIFROST_V0_17_4_VERSION, "bifrost 0.17.4");
    assert_eq!(
        BIFROST_V0_17_4_VERSION,
        crate::adapters::pins::BIFROST_VERSION
    );

    let v0174 = native_activation(
        ModelingTool::Bifrost,
        ModelingLanguage::Python,
        BIFROST_V0_17_4_VERSION,
    )
    .unwrap();
    assert_eq!(
        v0174.identity,
        format!("{BIFROST_V0_17_4_VERSION} — {BIFROST_NATIVE_PACK_ACTIVATION_IDENTITY}")
    );
    assert_eq!(
        v0174.arguments,
        BIFROST_NATIVE_PACK_ARGUMENTS.map(str::to_string).to_vec()
    );
    let acquisition = "reports/releases/v0.10.1/acquisition/bifrost-v0174-01";
    let expected_paths = BTreeSet::from([
        PathBuf::from(format!("{acquisition}/version.stdout.txt")),
        PathBuf::from(format!("{acquisition}/build-identity.stdout.txt")),
        PathBuf::from(format!("{acquisition}/catalog-list-policies.stdout.txt")),
        PathBuf::from(format!("{acquisition}/help.stdout.txt")),
        PathBuf::from(format!("{acquisition}/acquisition-receipt.json")),
        PathBuf::from("adapters/pins/v0.10.1.json"),
        PathBuf::from(BIFROST_NATIVE_PACK_RECEIPT),
    ]);
    assert_eq!(v0174.configuration_paths, expected_paths);
    assert!(v0174.configuration_paths.iter().all(|path| path.is_file()));

    let reason = |language, template| {
        native_unsupported_reason(
            ModelingTool::Bifrost,
            language,
            template,
            BIFROST_V0_17_4_VERSION,
        )
        .unwrap()
    };
    assert_eq!(
        reason(ModelingLanguage::Python, "dfb-template-native-source-sink"),
        None
    );
    let java = reason(ModelingLanguage::Java, "dfb-template-native-entrypoint").unwrap();
    assert!(java.contains("no shipped rule treats the `main(String[])`"));
    let javascript = reason(
        ModelingLanguage::Javascript,
        "dfb-template-native-source-sink",
    )
    .unwrap();
    assert!(javascript.contains("`activation: opt-in`"));
    for reason in [java, javascript] {
        assert!(reason.contains(BIFROST_NATIVE_PACK_RECEIPT));
        assert!(!reason.contains("packs: []"));
        assert!(!reason.contains("BIFROST_OPEN_PACKS_DISABLE=1"));
    }

    // A near-match identity cannot borrow the v0.17.4 probes.
    assert!(
        native_activation(
            ModelingTool::Bifrost,
            ModelingLanguage::Python,
            "bifrost 0.17.3",
        )
        .is_err()
    );
}

/// A declined cell writes its retained decision beside the report without
/// the analyzer being invoked, and carries the pinned activation
/// configuration with it.
#[test]
pub(crate) fn a_declined_native_cell_retains_evidence_without_invoking_the_tool() {
    let root = unique_test_dir("dataflowbench-native-partition-test");
    let activation = native_activation(
        ModelingTool::Joern,
        ModelingLanguage::Python,
        WITNESSED_IDENTITY,
    )
    .unwrap();
    let case = native_case_value("dfb-template-native-persistence", "positive", "python");
    let (outcome, reason, raw_path) = native_partition_outcome(
        ModelingTool::Joern,
        ModelingLanguage::Python,
        &case,
        &activation,
        &root,
        WITNESSED_IDENTITY,
    )
    .unwrap()
    .expect("declined");
    assert_eq!(outcome, "unsupported");
    let retained: Value = serde_json::from_str(&fs::read_to_string(&raw_path).unwrap()).unwrap();
    assert_eq!(retained["state"], "unsupported");
    assert_eq!(
        retained["stage"],
        "preregistered-native-activation-partition"
    );
    assert_eq!(retained["model_profile"], NATIVE_MODEL_PROFILE);
    assert_eq!(retained["modeling_category"], "B");
    assert_eq!(retained["reason"], reason);
    assert_eq!(retained["activation_identity"], activation.identity);
    assert_eq!(retained["witnessed_tool_identity"], WITNESSED_IDENTITY);
    assert_eq!(retained["evidence_kind"], "retained-capability-decision");

    let scored = native_case_value("dfb-template-native-source-sink", "positive", "python");
    let activation = native_activation(
        ModelingTool::Codeql,
        ModelingLanguage::Python,
        WITNESSED_IDENTITY,
    )
    .unwrap();
    assert!(
        native_partition_outcome(
            ModelingTool::Codeql,
            ModelingLanguage::Python,
            &scored,
            &activation,
            &root,
            WITNESSED_IDENTITY
        )
        .unwrap()
        .is_none()
    );
    fs::remove_dir_all(&root).unwrap();
}

/// A language with no native cases has no native denominator, which is
/// different from having a zero.
#[test]
pub(crate) fn an_absent_native_population_validates_trivially() {
    validate_native_population(&[], "Java tool-native population").unwrap();
    validate_native_cases(&[]).unwrap();
    validate_profile_disjoint_populations(&[]).unwrap();
}

/// A whole balanced population of twelve validates, and the same population
/// passes the corpus-wide checks.
#[test]
pub(crate) fn a_balanced_native_population_validates() {
    let cases = native_population("java");
    assert_eq!(cases.len(), NATIVE_CASE_COUNT);
    validate_native_population(&cases, "Java tool-native population").unwrap();
    validate_native_cases(&cases).unwrap();
    validate_profile_disjoint_populations(&cases).unwrap();
    // And it is invisible to the benchmark-controlled validator, which is
    // the whole point of the shared tier plus disjoint profile.
    validate_modeling_cases(&cases).unwrap();
}

/// A partial, unbalanced, or renamed population fails the build rather than
/// silently reducing a denominator.
#[test]
pub(crate) fn an_incomplete_native_population_fails_validation() {
    let mut short = native_population("javascript");
    short.pop();
    let error = validate_native_population(&short, "JavaScript tool-native population")
        .unwrap_err()
        .to_string();
    assert!(error.contains("exactly 12 assertions"), "{error}");

    let mut unbalanced = native_population("javascript");
    unbalanced[1].1["polarity"] = json!("positive");
    let error = validate_native_population(&unbalanced, "JavaScript tool-native population")
        .unwrap_err()
        .to_string();
    assert!(error.contains("one positive and one negative"), "{error}");

    let mut renamed = native_population("javascript");
    renamed[0].1["template_id"] = json!("dfb-template-native-invented");
    let error = validate_native_population(&renamed, "JavaScript tool-native population")
        .unwrap_err()
        .to_string();
    assert!(error.contains("template set mismatch"), "{error}");
}

/// The template family and the profile imply each other, so a native case
/// cannot hide inside the benchmark-controlled population and a
/// benchmark-controlled case cannot claim the native profile.
#[test]
pub(crate) fn the_native_family_and_the_tool_native_profile_imply_each_other() {
    let mut reprofiled = native_population("python");
    reprofiled[0].1["model_profile"] = json!(MODELING_MODEL_PROFILE);
    let error = validate_native_cases(&reprofiled).unwrap_err().to_string();
    assert!(error.contains("disagree"), "{error}");

    let smuggled = vec![(
        PathBuf::from("cases/taint/python/smuggled/case.json"),
        json!({
            "id": "dfb-taint-python-smuggled",
            "template_id": "dfb-template-direct-propagation",
            "polarity": "positive",
            "score_tier": "core",
            "track": "taint",
            "language": "python",
            "model_profile": NATIVE_MODEL_PROFILE
        }),
    )];
    let error = validate_native_cases(&smuggled).unwrap_err().to_string();
    assert!(error.contains("disagree"), "{error}");

    let invented = vec![(
        PathBuf::from("cases/taint/python/invented/case.json"),
        json!({
            "id": "dfb-taint-python-native-invented-positive",
            "template_id": "dfb-template-native-invented",
            "polarity": "positive",
            "score_tier": "modeling",
            "track": "taint",
            "language": "python",
            "model_profile": NATIVE_MODEL_PROFILE
        }),
    )];
    let error = validate_native_cases(&invented).unwrap_err().to_string();
    assert!(
        error.contains("not one of the six preregistered tool-native templates"),
        "{error}"
    );
}

/// A native case shares the `modeling` tier; claiming another one fails.
#[test]
pub(crate) fn native_cases_stay_on_the_modeling_tier() {
    let mut cases = native_population("java");
    cases[0].1["score_tier"] = json!("core");
    let error = validate_native_cases(&cases).unwrap_err().to_string();
    assert!(error.contains("share the `modeling` score tier"), "{error}");
}

/// The two modeling-tier profiles never cross-select, in either direction,
/// for any language. This is the invariant a selector could break by
/// omission — filtering on the tier and forgetting the profile — so it is
/// asserted against the selectors themselves.
#[test]
pub(crate) fn the_two_model_profiles_never_cross_select() {
    for language in [
        ModelingLanguage::Java,
        ModelingLanguage::Javascript,
        ModelingLanguage::Python,
    ] {
        for (_, case) in native_population(language.key()) {
            assert!(native_case(&case, language), "{case}");
            assert!(
                !modeling_case(&case, language),
                "a tool-native case entered the benchmark-controlled {} selection",
                language.display_name()
            );
        }
        for (_, case) in modeling_population(language.key()) {
            assert!(modeling_case(&case, language), "{case}");
            assert!(
                !native_case(&case, language),
                "a benchmark-controlled case entered the tool-native {} selection",
                language.display_name()
            );
        }
    }
    // And a case that somehow claimed both is rejected corpus-wide.
    let mut hybrid = native_population("java");
    hybrid[0].1["template_id"] = json!(MODELING_TEMPLATE_IDS[0]);
    let error = validate_profile_disjoint_populations(&hybrid)
        .unwrap_err()
        .to_string();
    assert!(error.contains("benchmark-controlled template"), "{error}");
}

/// A tool-native case is never swept into the frozen 118-case Bifrost smoke
/// population, the same way a modeling or challenge case is not.
#[test]
pub(crate) fn a_native_case_is_never_smoke_selected() {
    let mut case = native_case_value("dfb-template-native-source-sink", "positive", "java");
    case["tool_model_references"] = json!({"bifrost": {"policy": BIFROST_JAVA_POLICY}});
    assert!(!smoke_population_case(&case));
}

/// Report and raw-evidence paths follow the profile's convention, and are
/// disjoint from the benchmark-controlled matrix's.
#[test]
pub(crate) fn native_report_and_raw_paths_follow_the_convention() {
    for tool in ModelingTool::ALL.iter().copied() {
        for language in [
            ModelingLanguage::Java,
            ModelingLanguage::Javascript,
            ModelingLanguage::Python,
        ] {
            let report = native_report_path(tool, language);
            assert_eq!(
                report,
                PathBuf::from(format!(
                    "reports/{}-{}-native.json",
                    tool.key(),
                    language.key()
                ))
            );
            assert_eq!(
                native_raw_dir(tool, language),
                PathBuf::from(format!(
                    "reports/raw/{}-{}-native",
                    tool.key(),
                    language.key()
                ))
            );
            assert_ne!(report, language.report(tool));
            assert_ne!(native_raw_dir(tool, language), language.raw_dir(tool));
        }
    }
}

/// The pinned activation shapes. These are the invocation surfaces the
/// no-benchmark-models gate runs against, so they are pinned literally:
/// a change to any of them is a change to what the published number means.
#[test]
pub(crate) fn the_native_activation_shapes_are_pinned() {
    let codeql = native_activation(
        ModelingTool::Codeql,
        ModelingLanguage::Java,
        WITNESSED_IDENTITY,
    )
    .unwrap();
    assert_eq!(
        codeql.arguments,
        vec![
            "--threat-model=local".to_string(),
            "codeql/java-queries@1.12.2:codeql-suites/java-security-extended.qls".to_string(),
        ]
    );
    assert!(codeql.configuration_paths.is_empty());
    assert_eq!(
        native_activation(
            ModelingTool::Codeql,
            ModelingLanguage::Javascript,
            WITNESSED_IDENTITY
        )
        .unwrap()
        .arguments[1],
        "codeql/javascript-queries@2.5.2:codeql-suites/javascript-security-extended.qls"
    );
    assert_eq!(
        native_activation(
            ModelingTool::Codeql,
            ModelingLanguage::Python,
            WITNESSED_IDENTITY
        )
        .unwrap()
        .arguments[1],
        "codeql/python-queries@1.9.2:codeql-suites/python-security-extended.qls"
    );

    let semgrep = native_activation(
        ModelingTool::Semgrep,
        ModelingLanguage::Python,
        WITNESSED_IDENTITY,
    )
    .unwrap();
    assert_eq!(
        semgrep.arguments,
        vec![
            "--oss-only".to_string(),
            format!("--config={SEMGREP_NATIVE_V0101_DIR}/python"),
        ]
    );
    assert_eq!(
        semgrep.configuration_paths,
        BTreeSet::from([PathBuf::from(format!(
            "{SEMGREP_NATIVE_V0101_DIR}/python/provenance.json"
        ))])
    );
    assert!(semgrep.identity.contains(SEMGREP_NATIVE_UPSTREAM));

    let bifrost = native_activation(
        ModelingTool::Bifrost,
        ModelingLanguage::Java,
        BIFROST_V0_12_0_VERSION,
    )
    .unwrap();
    assert_eq!(
        bifrost.identity,
        format!("{BIFROST_V0_12_0_VERSION} built-in policy packs")
    );
    assert_eq!(bifrost.arguments, vec![BIFROST_NATIVE_DEFAULT_PACKS_FLAG]);
    assert!(bifrost.configuration_paths.is_empty());
    assert!(
        !bifrost.arguments.iter().any(|a| matches!(
            a.as_str(),
            "--policy-file" | "--policy-pack" | "--policy-category" | "--policy-id"
        )),
        "a native Bifrost run may not name a policy file or narrow the shipped catalog"
    );

    let joern = native_activation(
        ModelingTool::Joern,
        ModelingLanguage::Java,
        WITNESSED_IDENTITY,
    )
    .unwrap();
    assert!(joern.arguments.is_empty());
    assert!(joern.identity.contains("DefaultSemantics"));

    // OpenTaint (Amendment A23): the shipped models archive loads, and no
    // rule set of any kind is named — the rule set is where every
    // endpoint lives, and the pinned release ships none. Java only; the
    // other languages have no native denominator.
    let opentaint = native_activation(
        ModelingTool::Opentaint,
        ModelingLanguage::Java,
        WITNESSED_IDENTITY,
    )
    .unwrap();
    assert!(opentaint.identity.contains("shipped models archive"));
    assert!(
        opentaint
            .arguments
            .iter()
            .all(|argument| !argument.contains("--semgrep-rule-set"))
    );
    assert!(
        opentaint
            .arguments
            .iter()
            .any(|argument| argument.contains("--passthrough-approximations"))
    );
    assert_eq!(
        opentaint
            .arguments
            .iter()
            .filter(|argument| argument.starts_with("--java-dataflow-approximations="))
            .map(String::as_str)
            .collect::<Vec<_>>(),
        [
            "--java-dataflow-approximations=opentaint-models.tar.gz!/java/dataflow/core/build/classes/java/main",
            "--java-dataflow-approximations=opentaint-models.tar.gz!/java/dataflow/stdlib/build/classes/java/main",
            "--java-dataflow-approximations=opentaint-models.tar.gz!/java/dataflow/kotlin/build/classes/java/main",
        ]
    );
    require_no_benchmark_models(ModelingTool::Opentaint, &opentaint.arguments).unwrap();
    for language in [ModelingLanguage::Javascript, ModelingLanguage::Python] {
        let error = match native_activation(ModelingTool::Opentaint, language, WITNESSED_IDENTITY) {
            Ok(_) => panic!(
                "{} must have no OpenTaint native denominator",
                language.key()
            ),
            Err(error) => error.to_string(),
        };
        assert!(error.contains("no"), "{error}");
        assert!(error.contains("denominator"), "{error}");
    }
}

/// The activation rule, enforced: every pinned shape passes the gate, and
/// splicing any benchmark-authored model artifact into any of them fails
/// it. The artifact set is derived from the benchmark-controlled matrix's
/// own constants, so a new modeling artifact is covered the moment it is
/// declared.
#[test]
pub(crate) fn the_no_benchmark_models_gate_refuses_a_spliced_model_artifact() {
    for tool in ModelingTool::ALL.iter().copied() {
        let identity = if tool == ModelingTool::Bifrost {
            BIFROST_V0_12_0_VERSION
        } else {
            WITNESSED_IDENTITY
        };
        for language in [
            ModelingLanguage::Java,
            ModelingLanguage::Javascript,
            ModelingLanguage::Python,
        ] {
            // Infer's and OpenTaint's native denominators are Java alone
            // (Amendments A14 and A19) and Pysa's is Python alone
            // (Amendment A17): the other languages have no activation
            // shape at all, and asking for one is an applicability
            // error, not a gate result.
            let covered = match tool {
                ModelingTool::Infer | ModelingTool::Flowdroid | ModelingTool::Opentaint => {
                    language == ModelingLanguage::Java
                }
                ModelingTool::Pysa => language == ModelingLanguage::Python,
                _ => true,
            };
            if !covered {
                let Err(error) = native_activation(tool, language, identity) else {
                    panic!(
                        "{} × {} must have no native denominator",
                        tool.key(),
                        language.key()
                    );
                };
                assert!(
                    error
                        .to_string()
                        .contains("No denominator is different from a zero"),
                    "{error}"
                );
                continue;
            }
            let activation = native_activation(tool, language, identity).unwrap();
            require_no_benchmark_models(tool, &activation.arguments).unwrap();
        }
    }
    let artifacts = benchmark_model_artifacts();
    // Wave M1's twelve, the shared Joern script, Infer's, Pysa's, and
    // OpenTaint's single-language artifacts, and FlowDroid's Java
    // summaries directory. Membership, not a pinned total: a new
    // adapter's artifact joins the derived set the moment it is declared,
    // with no literal here to race another pull request for.
    assert!(artifacts.contains("adapters/opentaint/rules/a40/model-java.yaml"));
    assert!(artifacts.contains(JOERN_MODELING_SCRIPT));
    assert!(artifacts.contains(FLOWDROID_MODELING_SUMMARIES_DIR));
    assert!(artifacts.contains("adapters/pysa/models/modeling-python.pysa"));
    for artifact in &artifacts {
        let spliced = vec![format!("--config={artifact}")];
        let error = require_no_benchmark_models(ModelingTool::Semgrep, &spliced)
            .unwrap_err()
            .to_string();
        assert!(error.contains(artifact), "{error}");
        assert!(error.contains("only models the vendor ships"), "{error}");
    }
}

/// The pinned activation configuration binds the report's
/// `configuration_hash`, so provenance is a property of the artifact rather
/// than of a README: two different activations cannot produce one hash.
#[test]
pub(crate) fn the_activation_configuration_binds_the_report_hash() {
    let java = native_activation(
        ModelingTool::Codeql,
        ModelingLanguage::Java,
        WITNESSED_IDENTITY,
    )
    .unwrap();
    let python = native_activation(
        ModelingTool::Codeql,
        ModelingLanguage::Python,
        WITNESSED_IDENTITY,
    )
    .unwrap();
    assert_ne!(
        native_configuration_hash(&java).unwrap(),
        native_configuration_hash(&python).unwrap()
    );
    let mut retuned = native_activation(
        ModelingTool::Codeql,
        ModelingLanguage::Java,
        WITNESSED_IDENTITY,
    )
    .unwrap();
    retuned.arguments[0] = "--threat-model=remote".to_string();
    assert_ne!(
        native_configuration_hash(&java).unwrap(),
        native_configuration_hash(&retuned).unwrap()
    );
}

/// Wave N1 is complete: every native language carries a balanced twelve
/// over exactly the six preregistered templates, on the shared `modeling`
/// tier and the `tool-native` profile, supplying no models of our own.
///
/// A population is absent or complete and never partial. Wave N1 landed one
/// language per pull request, so the *absent* state was real while the wave
/// was open; with Python's row this closes issue #16 and all three are
/// complete. The fail-fast gate on an empty population stays in
/// `plan_native_run` — a partial or emptied population must never publish a
/// coverage rate against a denominator nobody declared.
#[test]
pub(crate) fn every_native_population_is_the_balanced_twelve() {
    for (language, revision) in [
        (ModelingLanguage::Java, "n1-native-java"),
        (ModelingLanguage::Javascript, "n1-native-javascript"),
        (ModelingLanguage::Python, "n1-native-python"),
    ] {
        let population = select_native_cases(language).unwrap();
        assert_eq!(
            population.len(),
            NATIVE_CASE_COUNT,
            "wave N1 landed the {} tool-native probe set",
            language.display_name()
        );
        let templates: BTreeSet<&str> = population
            .iter()
            .filter_map(|(_, case)| case["template_id"].as_str())
            .collect();
        assert_eq!(templates, NATIVE_TEMPLATE_IDS.into_iter().collect());
        for (path, case) in &population {
            assert_eq!(case["score_tier"], "modeling", "{}", path.display());
            assert_eq!(case["model_profile"], NATIVE_MODEL_PROFILE);
            assert_eq!(
                case["fixture_provenance"]["revision"],
                revision,
                "{}",
                path.display()
            );
            // The activation rule reaches the corpus too: a native case
            // names no model artifact of ours, because there are none.
            assert_eq!(
                case["tool_model_references"],
                json!({}),
                "{} references a benchmark-authored model",
                path.display()
            );
            // Every sink anchor resolves to the real API's own callsite
            // line, which is the line a shipped-suite finding must land on.
            let locations = native_sink_anchor_locations(path, case).unwrap();
            assert_eq!(locations.len(), 1, "{}", path.display());
            assert_eq!(
                locations[0].callsite_lines,
                BTreeSet::from([locations[0].marker_line]),
                "{}",
                path.display()
            );
        }
    }
}

/// The CodeQL native pins are *query* packs, and every one of them differs
/// from the library pack the benchmark-controlled adapter pins for that
/// language. The two profiles run on different library resolutions by
/// construction, which is one more reason they are never pooled.
#[test]
pub(crate) fn the_codeql_native_pins_are_query_packs() {
    assert_eq!(CODEQL_NATIVE_QUERY_PACKS.len(), 3);
    for (pack, version) in CODEQL_NATIVE_QUERY_PACKS {
        assert!(pack.ends_with("-queries"), "{pack} is not a query pack");
        assert!(!version.is_empty());
    }
    for language in [
        ModelingLanguage::Java,
        ModelingLanguage::Javascript,
        ModelingLanguage::Python,
    ] {
        let suite = native_activation(ModelingTool::Codeql, language, WITNESSED_IDENTITY)
            .unwrap()
            .arguments[1]
            .clone();
        assert!(
            suite.contains(&format!(
                "{}-{CODEQL_NATIVE_SUITE_KIND}.qls",
                language.key()
            )),
            "{suite}"
        );
        assert!(
            !suite.contains("adapters/"),
            "a native suite is never an adapter query: {suite}"
        );
    }
}

/// Native anchors sit on the platform callsite itself, because the profile
/// has no declared entity to hang a marker on. The reconciler must resolve
/// that line, and every landed native case must resolve under it — a case
/// whose sink marker drifted off the callsite would silently stop matching
/// any finding and read as coverage.
#[test]
pub(crate) fn native_sink_anchors_resolve_to_the_platform_callsite() {
    // One assertion per landed language, against that language's own
    // platform command API: the marker must sit on the line that calls it.
    for (language, callsite) in [
        (ModelingLanguage::Javascript, "execSync("),
        (ModelingLanguage::Java, "Runtime.getRuntime().exec("),
        (ModelingLanguage::Python, "os.system("),
    ] {
        let population = select_native_cases(language).unwrap();
        assert_eq!(population.len(), NATIVE_CASE_COUNT);
        for (path, case) in &population {
            let locations = native_sink_anchor_locations(path, case)
                .unwrap_or_else(|error| panic!("{}: {error}", path.display()));
            assert_eq!(locations.len(), 1, "{}", path.display());
            let location = &locations[0];
            assert_eq!(
                location.callsite_lines,
                BTreeSet::from([location.marker_line])
            );
            let body = fs::read_to_string(path.parent().unwrap().join(&location.file)).unwrap();
            let line = body
                .lines()
                .nth(location.marker_line as usize - 1)
                .expect("marker line is inside the fixture");
            assert!(
                line.contains(callsite),
                "{}: the sink marker must sit on the real platform callsite, found {line:?}",
                path.display()
            );
        }
    }
}

/// A shipped suite answers many questions at once, so a finding that lands
/// away from this assertion's sink is a different query's answer, retained
/// as a diagnostic and never counted as a flow. Ambiguity is still
/// `inconclusive`, and a finding on the anchor is still `reached`. One
/// reconciler serves every language, so the shape is asserted on both
/// landed rows.
#[test]
pub(crate) fn a_shipped_suite_finding_away_from_the_native_anchor_is_not_a_flow() {
    for (language, fixture) in [
        (ModelingLanguage::Javascript, "probe.js"),
        (ModelingLanguage::Java, "NativeSourceSinkPositive.java"),
    ] {
        let wanted = format!("dfb-taint-{}-native-source-sink-positive", language.key());
        let (path, case) = select_native_cases(language)
            .unwrap()
            .into_iter()
            .find(|(_, case)| case["id"] == wanted.as_str())
            .expect("the source-sink positive is in the population");
        let sink_line = case["sink_anchors"][0]["line_hint"].as_u64().unwrap();
        let finding = |line: u64, message: &str| {
            json!({
                "runs": [{"results": [{
                    "message": {"text": message},
                    "locations": [{"physicalLocation": {
                        "artifactLocation": {"uri": fixture},
                        "region": {"startLine": line}
                    }}]
                }]}]
            })
        };

        let (outcome, diagnostics) =
            native_sarif_outcome(&path, &case, &finding(sink_line, "command injection"));
        assert_eq!(outcome, "reached");
        assert!(diagnostics.iter().any(|d| d.contains("command injection")));

        let (outcome, diagnostics) =
            native_sarif_outcome(&path, &case, &finding(1, "weak hashing somewhere else"));
        assert_eq!(outcome, "not-reached");
        assert!(
            diagnostics
                .iter()
                .any(|d| d.contains("landed away from this case's platform sink anchor")),
            "{diagnostics:?}"
        );

        let (outcome, _) = native_sarif_outcome(
            &path,
            &case,
            &json!({"runs": [{"results": [{"message": {"text": "no location"}}]}]}),
        );
        assert_eq!(outcome, "inconclusive");

        let (outcome, diagnostics) =
            native_sarif_outcome(&path, &case, &json!({"runs": [{"results": []}]}));
        assert_eq!(outcome, "not-reached");
        assert!(diagnostics.is_empty());
    }
}

/// The native outcome vocabulary, applied literally from
/// docs/native-profile.md#outcome-honesty: a coverage miss by an activated
/// model set is a plain `not-reached`, never `inconclusive`, because
/// `inconclusive` would remove the cell from the vendor's denominator. Only
/// evidence this runner genuinely cannot read is incomplete.
///
/// Both execution arms tally through this one function, so the ruling is
/// pinned once for CodeQL and Semgrep alike rather than per adapter.
#[test]
pub(crate) fn a_native_coverage_miss_is_not_reached_rather_than_inconclusive() {
    let outcome = |matches: &[SarifAnchorMatch]| {
        native_anchor_tally_outcome(matches.iter().copied(), "SARIF").0
    };
    // (a) No finding anywhere.
    assert_eq!(outcome(&[]), "not-reached");
    // (b) Findings, but only away from the anchor. This is the cell the
    //     document calls "a coverage miss by an activated model set", and
    //     it is a false negative on a positive cell, not an absence of
    //     evidence.
    assert_eq!(outcome(&[SarifAnchorMatch::Unmatched]), "not-reached");
    assert_eq!(
        outcome(&[SarifAnchorMatch::Unmatched, SarifAnchorMatch::Unmatched]),
        "not-reached"
    );
    // A finding on the anchored callsite is `reached` on the cell it lands
    // in, negatives included: polarity is about the flow.
    assert_eq!(outcome(&[SarifAnchorMatch::Matched]), "reached");
    assert_eq!(
        outcome(&[SarifAnchorMatch::Matched, SarifAnchorMatch::Unmatched]),
        "reached"
    );
    // (c) Only unreadable or genuinely ambiguous evidence is incomplete.
    assert_eq!(outcome(&[SarifAnchorMatch::Ambiguous]), "inconclusive");
    assert_eq!(
        outcome(&[SarifAnchorMatch::Matched, SarifAnchorMatch::Ambiguous]),
        "inconclusive"
    );
}

/// A CodeQL native run never resolves its shipped suite from the host's
/// `~/.codeql` (#316): without the pinned pack download it refuses to start,
/// before any binary is touched, and with one it stages a cache of its own
/// that mirrors the download's `<scope>/<pack>/<version>/` layout.
#[test]
pub(crate) fn codeql_native_runs_resolve_packs_from_their_own_staged_cache() {
    let error = crate::native::run_native(
        ModelingTool::Codeql,
        std::path::Path::new("/nonexistent/codeql"),
        ModelingLanguage::Java,
        None,
        None,
    )
    .unwrap_err()
    .to_string();
    assert!(error.contains("--codeql-packs"), "{error}");

    let packs = crate::tests::support::unique_test_dir("dataflowbench-codeql-packs-test");
    let pack = packs.join("codeql/java-queries/1.0.0");
    std::fs::create_dir_all(&pack).unwrap();
    std::fs::write(pack.join("qlpack.yml"), "name: codeql/java-queries\n").unwrap();
    let elsewhere = crate::tests::support::unique_test_dir("dataflowbench-codeql-pack-link-test");
    std::fs::write(elsewhere.join("suite.qls"), "- queries: .\n").unwrap();
    std::os::unix::fs::symlink(elsewhere.join("suite.qls"), pack.join("linked.qls")).unwrap();
    let staged =
        crate::adapters::codeql::stage_codeql_native_pack_cache(&packs, ModelingLanguage::Java)
            .unwrap();
    assert_eq!(
        std::fs::read_to_string(staged.join("packages/codeql/java-queries/1.0.0/qlpack.yml"))
            .unwrap(),
        "name: codeql/java-queries\n"
    );
    assert_eq!(
        std::fs::read_to_string(staged.join("packages/codeql/java-queries/1.0.0/linked.qls"))
            .unwrap(),
        "- queries: .\n"
    );
    std::fs::remove_dir_all(&packs).ok();
    std::fs::remove_dir_all(&elsewhere).ok();
    std::fs::remove_dir_all(&staged).ok();
}

/// The scoring rule for Bifrost's shipped scan: security rules only, definite
/// findings only, and a silence that counts only when the binding rule decided.
#[test]
pub(crate) fn bifrost_native_outcome_follows_the_binding_rule() {
    let (path, case) = select_native_cases(ModelingLanguage::Python)
        .unwrap()
        .into_iter()
        .find(|(_, case)| case["id"] == "dfb-taint-python-native-source-sink-positive")
        .expect("the case exists");
    let anchor = native_sink_anchor_locations(&path, &case)
        .unwrap()
        .remove(0);
    let rule = bifrost_native_binding_rule(ModelingLanguage::Python).unwrap();
    let other = "bifrost.security.python.xml-bomb";
    let lint = "bifrost.correctness.ignored-status-result";
    let finding = |certainty: &str, line: usize| {
        json!({"certainty": {"type": certainty},
               "primary": {"path": anchor.file, "region": {"start_line": line}}})
    };
    let run = |id: &str, completion: &str, findings: Vec<Value>| {
        let mut run = json!({"policy_id": id, "analysis_type": "taint",
            "completion": {"type": completion}, "findings": findings,
            "obligations": [], "obligations_truncated": false,
            "omitted_obligations_lower_bound": 0});
        if completion == "inconclusive" {
            run["completion"]["reasons"] = json!(["partial_discovery"]);
            run["completion"]["scope"] =
                json!({"type": "files", "files": [anchor.file], "truncated": false});
        }
        run
    };
    let line = anchor.marker_line as usize;
    let template: Value = json!({"schema_version": 35});
    let id = case["id"].as_str().unwrap();
    let outcome = |runs: Vec<Value>, status: Option<i32>| {
        let mut report = template.clone();
        report["runs"] = Value::Array(runs);
        let outcome = native_bifrost_outcome(&path, &case, &report, status, rule).0;
        // A freeze must accept every outcome this function gives.
        if let Some(declared) = raw_special_outcome_for_case(id, &report) {
            assert_eq!(outcome, declared, "{report}");
        }
        outcome
    };
    let hit = |certainty: &str| vec![finding(certainty, line)];

    for (expected, runs) in [
        (
            "reached",
            vec![run(rule, "proven_by_summary", hit("definite"))],
        ),
        ("reached", vec![run(rule, "complete", hit("definite"))]),
        (
            "inconclusive",
            vec![run(rule, "inconclusive", hit("definite"))],
        ),
        (
            "inconclusive",
            vec![run(rule, "proven_by_summary", hit("possible"))],
        ),
        ("not-reached", vec![run(rule, "proven_by_summary", vec![])]),
        (
            "not-reached",
            vec![run(rule, "complete", vec![finding("definite", line + 1)])],
        ),
        ("inconclusive", vec![run(rule, "inconclusive", vec![])]),
        // A style rule on the anchor is no evidence of a flow.
        (
            "not-reached",
            vec![
                run(rule, "complete", vec![]),
                run(lint, "complete", hit("definite")),
            ],
        ),
        // Another security rule that could not bind has no say; one that ran
        // and did not finish does; and the binding rule itself must run.
        (
            "not-reached",
            vec![run(rule, "complete", vec![]), run(other, "not_run", vec![])],
        ),
        (
            "inconclusive",
            vec![
                run(rule, "complete", vec![]),
                run(other, "inconclusive", vec![]),
            ],
        ),
        ("inconclusive", vec![run(rule, "not_run", vec![])]),
        ("inconclusive", vec![run(other, "complete", vec![])]),
        // Another rule's hit does not stand in for the binding rule's verdict.
        (
            "inconclusive",
            vec![
                run(rule, "not_run", vec![]),
                run(other, "complete", hit("definite")),
            ],
        ),
        (
            "inconclusive",
            vec![run(other, "complete", hit("definite"))],
        ),
        ("runner-error", vec![run(rule, "failed", vec![])]),
        // An unfinished style rule decides nothing; an unfinished security rule
        // outweighs a definite finding.
        (
            "reached",
            vec![
                run(rule, "complete", hit("definite")),
                run(lint, "inconclusive", vec![]),
            ],
        ),
        (
            "inconclusive",
            vec![
                run(rule, "complete", hit("definite")),
                run(other, "inconclusive", vec![]),
            ],
        ),
    ] {
        assert_eq!(outcome(runs.clone(), Some(0)), expected, "{runs:?}");
    }
    assert_eq!(
        outcome(vec![run(rule, "complete", vec![])], None),
        "runner-error"
    );
    assert_eq!(
        outcome(vec![run(rule, "complete", vec![])], Some(2)),
        "inconclusive"
    );
    let mut terminated = template.clone();
    terminated["runs"] = json!([run(rule, "complete", vec![])]);
    terminated["execution"] = json!({"termination": {"type": "error"}});
    assert_eq!(
        native_bifrost_outcome(&path, &case, &terminated, Some(0), rule).0,
        "runner-error"
    );
}

/// A pack directory that differs from the pinned release in any byte or file
/// is refused before the analyzer runs.
#[test]
pub(crate) fn bifrost_native_packs_are_refused_unless_they_match_the_pin() {
    let root = unique_test_dir("dataflowbench-native-bifrost-pack-test");
    fs::create_dir_all(root.join("a")).unwrap();
    fs::write(root.join("a/rule.rqlp"), "x").unwrap();
    // sha256("a/rule.rqlp" NUL sha256("x") LF)
    let receipt = |files: u64| {
        json!({"rules": {"files": files, "directory": "rules", "repository": "r", "tag": "t",
               "tree_sha256": "87e93b24c0b9f72eb735865c78534cc969ac62165ea23aa2d7ecabbf3efe5c45"}})
    };
    verify_bifrost_native_pack(&root, "rules", &receipt(1)).unwrap();
    assert!(verify_bifrost_native_pack(&root, "rules", &receipt(2)).is_err());
    assert!(verify_bifrost_native_pack(&root, "models", &receipt(1)).is_err());
    fs::write(root.join("a/rule.rqlp"), "y").unwrap();
    assert!(verify_bifrost_native_pack(&root, "rules", &receipt(1)).is_err());
    fs::remove_dir_all(&root).unwrap();
}

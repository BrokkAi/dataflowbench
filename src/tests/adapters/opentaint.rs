//! Regression tests for the opentaint adapter: population scoping, the pinned
//! identity, anchor reconciliation, dedicated report paths, and the guards that
//! keep a failed run from reading as a clean negative.

use crate::adapters::KernelPopulation;
use crate::adapters::opentaint::{
    OPENTAINT_ANALYZER_JAR_SHA256, OPENTAINT_DATAFLOW_MODULES, OPENTAINT_MODELS_ARCHIVE_SHA256,
    OPENTAINT_RULE_ID, OpentaintKernel, jvm_fixture_package, opentaint_rule_load_failure,
    opentaint_rule_missing, opentaint_rule_paths, resolve_opentaint_models, select_opentaint_cases,
    witness_opentaint_identity,
};
use crate::adapters::semgrep::{SEMGREP_SINK_PLACEHOLDER, SEMGREP_SOURCE_PLACEHOLDER};
use crate::evidence::benchmark_endpoint_names;
use crate::templates::expected_core_templates;
use crate::tests::support::unique_test_dir;
use serde_json::{Value, json};
use std::{fs, path::PathBuf};

/// Both OpenTaint kernels select their language's whole expanded core and
/// resolve every endpoint pair, on dedicated per-language paths, from
/// committed rule templates that carry both placeholders and the pinned
/// rule id the rule-load guard checks for.
#[test]
pub(crate) fn opentaint_kernels_are_language_scoped_and_resolvable() {
    let kernels = [
        OpentaintKernel::Java {
            javac: PathBuf::from("javac"),
        },
        OpentaintKernel::Kotlin {
            kotlinc: PathBuf::from("kotlinc"),
            kotlin_stdlib: PathBuf::from("kotlin-stdlib.jar"),
        },
    ];
    let hashed = opentaint_rule_paths();
    for kernel in &kernels {
        let language = kernel.language();
        assert_eq!(
            kernel.report(),
            format!("reports/opentaint-{language}-kernel.json")
        );
        assert_eq!(
            kernel.raw_dir(),
            format!("reports/raw/opentaint-{language}-kernel")
        );
        let rule = fs::read_to_string(kernel.rule()).unwrap();
        assert!(rule.contains(SEMGREP_SOURCE_PLACEHOLDER));
        assert!(rule.contains(SEMGREP_SINK_PLACEHOLDER));
        assert!(rule.contains("mode: taint"));
        assert!(rule.contains(&format!("id: {OPENTAINT_RULE_ID}")));
        // The engine keys its JVM rule front end on `java` for Kotlin
        // bytecode too; a `languages: [kotlin]` rule loads but matches
        // nothing, so this line is load-bearing in both templates.
        assert!(rule.contains("- java"));
        assert!(hashed.contains(&PathBuf::from(kernel.rule())));
        // The whole expanded core is selected and balanced, and every
        // case's endpoints resolve from its own markers, so no case can
        // fall out of the population silently.
        let selected = select_opentaint_cases(kernel).unwrap();
        assert_eq!(selected.len(), 2 * expected_core_templates(language).len());
        for (path, case) in &selected {
            benchmark_endpoint_names(path, case, kernel.dialect()).unwrap_or_else(|reason| {
                panic!("{} endpoints do not resolve: {reason}", path.display())
            });
        }
    }
}

/// The pinned identity is witnessed, never asserted: the constants are
/// well-formed digests, and an artifact whose measured digest is not the
/// pinned one is refused with both values in the error.
#[test]
pub(crate) fn opentaint_identity_is_witnessed_against_the_pin() {
    for constant in [
        OPENTAINT_ANALYZER_JAR_SHA256,
        OPENTAINT_MODELS_ARCHIVE_SHA256,
    ] {
        assert_eq!(constant.len(), 64);
        assert!(constant.chars().all(|c| c.is_ascii_hexdigit()));
    }
    let root = unique_test_dir("dataflowbench-opentaint-identity-test");
    let jar = root.join("not-the-pinned.jar");
    let models = root.join("not-the-pinned.tar.gz");
    fs::write(&jar, b"not the pinned analyzer").unwrap();
    fs::write(&models, b"not the pinned models").unwrap();
    let error = witness_opentaint_identity(&jar, &models)
        .unwrap_err()
        .to_string();
    assert!(error.contains("witnessed sha256"));
    assert!(error.contains(OPENTAINT_ANALYZER_JAR_SHA256));
    fs::remove_dir_all(&root).unwrap();
}

/// The rule-load guard is what keeps an unloaded rule from reading as a
/// clean negative. A v0.5.0 report lists problems only, so an empty one passes
/// and a problem at any level, a warning included, disqualifies the evidence.
#[test]
pub(crate) fn opentaint_rule_load_guard_refuses_every_reported_problem() {
    assert_eq!(opentaint_rule_load_failure(&json!({})), None);
    for (report, expected) in [
        (
            json!({"errors": [{"message": "No rule is selected"}]}),
            "No rule is selected",
        ),
        (
            json!({"files": [{"path": "/r.yaml", "errors": [{"message": "Not a rules file"}]}]}),
            "Not a rules file",
        ),
        (
            json!({"files": [{"path": "/r.yaml", "rules": [
                {"id": OPENTAINT_RULE_ID, "warnings": [{"message": "Unknown property"}]}
            ]}]}),
            "rule dfb-opentaint-kernel reported load warnings: Unknown property",
        ),
        (
            json!({"files": [{"path": "/r.yaml", "problems": ["renamed again"]}]}),
            "unrecognized problem",
        ),
        (json!([]), "not a JSON object"),
    ] {
        let reason = opentaint_rule_load_failure(&report).unwrap();
        assert!(reason.contains(expected), "{reason}");
    }
}

/// A clean load report does not name the rule, so the SARIF rule list is the
/// positive proof that it ran, with or without findings.
#[test]
pub(crate) fn opentaint_rule_must_be_listed_by_the_sarif_driver() {
    let sarif =
        |rules: Value| json!({"runs": [{"tool": {"driver": {"rules": rules}}, "results": []}]});
    let listed = sarif(json!([{"id": ":dfb-opentaint-kernel"}]));
    assert_eq!(opentaint_rule_missing(&listed, OPENTAINT_RULE_ID), None);
    for silent in [
        sarif(json!([])),
        sarif(json!([{"id": ":dfb-opentaint-kernel-2"}])),
        json!({"runs": []}),
    ] {
        assert!(
            opentaint_rule_missing(&silent, OPENTAINT_RULE_ID)
                .unwrap()
                .contains("never registered")
        );
    }
}

/// The models archive resolves to every registered dataflow module, and a
/// module that disappears or appears is a layout change, not a silent loss of
/// platform models.
#[test]
pub(crate) fn opentaint_models_layout_is_exact() {
    let root = unique_test_dir("dataflowbench-opentaint-models-layout");
    fs::create_dir_all(root.join("java/config")).unwrap();
    fs::write(root.join("java/accumulated-fields.yaml"), "").unwrap();
    let classes = |module: &str| {
        root.join("java/dataflow")
            .join(module)
            .join("build/classes/java/main")
    };
    for module in OPENTAINT_DATAFLOW_MODULES {
        fs::create_dir_all(classes(module)).unwrap();
    }
    let models = resolve_opentaint_models(&root).unwrap();
    assert_eq!(
        models.dataflow_approximations_classes,
        OPENTAINT_DATAFLOW_MODULES.map(classes)
    );

    fs::create_dir_all(classes("guava")).unwrap();
    let error = resolve_opentaint_models(&root).err().unwrap().to_string();
    assert!(error.contains("unregistered dataflow module"), "{error}");
    fs::remove_dir_all(root.join("java/dataflow/guava")).unwrap();
    fs::remove_dir_all(root.join("java/dataflow/kotlin")).unwrap();
    let error = resolve_opentaint_models(&root).err().unwrap().to_string();
    assert!(error.contains("did not yield"), "{error}");
    fs::remove_dir_all(&root).unwrap();
}

/// The package parser feeds the synthesized `project.yaml`; both JVM
/// spellings parse, and a packageless fixture is a contract violation
/// rather than a guess.
#[test]
pub(crate) fn opentaint_fixture_packages_parse_both_jvm_spellings() {
    assert_eq!(
        jvm_fixture_package("A.java", "package dataflowbench.taint;\nclass A {}").unwrap(),
        "dataflowbench.taint"
    );
    assert_eq!(
        jvm_fixture_package("A.kt", "package dataflowbench\n\nobject A {}").unwrap(),
        "dataflowbench"
    );
    assert!(jvm_fixture_package("A.java", "class A {}").is_err());
}

//! Bifrost's tool-native arm: the shipped `bifrost scan` over the public rule
//! and model packs its vendor releases, pinned by digest (Amendment A39).
//!
//! Every other Bifrost run in this harness keeps automatic packs off through
//! [`super::bifrost::configure_bifrost_environment`]. This module is the only
//! place that turns them on.

use super::bifrost::{
    bifrost_finding_anchor_match, bifrost_runner_error_reason, report_contract_errors,
    write_bifrost_error,
};
use super::pins;
use super::{ModelingLanguage, ModelingTool};
use crate::evidence::EvidenceAnchorMatch;
use crate::freeze::required_string;
use crate::modeling::materialize_modeling_workspace;
use crate::native::{NativeRunPlan, native_case_scratch, native_sink_anchor_locations};
use crate::runtime::{clear_stale_case_timing, write_case_phase_timings};
use anyhow::{Context, Result, bail};
use serde_json::Value;
use sha2::{Digest, Sha256};
use std::collections::BTreeSet;
use std::fs;
use std::path::{Path, PathBuf};
use std::process::Command;
use std::time::Instant;
use walkdir::WalkDir;

/// The pinned pack releases for the current Bifrost pin.
pub(crate) const BIFROST_NATIVE_PACK_RECEIPT: &str = "adapters/bifrost/native-packs/v0.17.4.json";

/// The scan sub-command and the switch that keeps it off the network. Both are
/// hashed into the report's configuration.
pub(crate) const BIFROST_NATIVE_PACK_ARGUMENTS: [&str; 2] =
    ["scan", "BIFROST_OPEN_PACKS_OFFLINE=1"];

/// The shipped rule that binds a language's native endpoints, for the
/// languages the default scan has one for. JavaScript has none: its only
/// `child_process` rule is `activation: opt-in`.
pub(crate) fn bifrost_native_binding_rule(language: ModelingLanguage) -> Option<&'static str> {
    match language {
        ModelingLanguage::Java => Some("bifrost.security.java.system-getenv-to-runtime-exec"),
        ModelingLanguage::Python => Some("bifrost.security.python.process-input-to-os-system"),
        ModelingLanguage::Javascript => None,
    }
}

/// The verified packs of one run. The staged semantic cache is removed when
/// this is dropped.
pub(crate) struct BifrostNativePacks {
    rules: PathBuf,
    models: PathBuf,
    staged: PathBuf,
}

impl Drop for BifrostNativePacks {
    fn drop(&mut self) {
        fs::remove_dir_all(&self.staged).ok();
    }
}

/// SHA-256 over `path NUL sha256(content) LF`, in byte order of the relative
/// path, and the number of files. Anything but a regular file is refused.
fn pack_tree_digest(root: &Path) -> Result<(u64, String)> {
    let mut files = Vec::new();
    for entry in WalkDir::new(root) {
        let entry = entry.with_context(|| format!("walk {}", root.display()))?;
        if entry.file_type().is_dir() {
            continue;
        }
        if !entry.file_type().is_file() {
            bail!("{} is not a regular file", entry.path().display());
        }
        let relative = entry
            .path()
            .strip_prefix(root)?
            .to_str()
            .with_context(|| format!("{} is not UTF-8", entry.path().display()))?
            .to_string();
        let digest = format!("{:x}", Sha256::digest(fs::read(entry.path())?));
        files.push((relative, digest));
    }
    files.sort();
    let mut hasher = Sha256::new();
    for (path, digest) in &files {
        hasher.update(format!("{path}\0{digest}\n").as_bytes());
    }
    Ok((files.len() as u64, format!("{:x}", hasher.finalize())))
}

/// Refuse a pack directory that is not byte for byte the pinned release.
pub(crate) fn verify_bifrost_native_pack(root: &Path, kind: &str, receipt: &Value) -> Result<()> {
    if !root.is_dir() {
        bail!(
            "the Bifrost {kind} pack directory {} does not exist",
            root.display()
        );
    }
    let pin = &receipt[kind];
    let expected = pin["tree_sha256"]
        .as_str()
        .with_context(|| format!("{BIFROST_NATIVE_PACK_RECEIPT} pins no {kind} tree"))?;
    let (files, digest) = pack_tree_digest(root)?;
    if digest != expected || Some(files) != pin["files"].as_u64() {
        bail!(
            "{} ({files} files, tree {digest}) is not the {} directory of {} {}, which {BIFROST_NATIVE_PACK_RECEIPT} pins as {expected}",
            root.display(),
            pin["directory"],
            pin["repository"],
            pin["tag"],
        );
    }
    Ok(())
}

/// Verify both pack directories and install the models into a semantic cache
/// of this run's own, so nothing resolves from the host's caches.
pub(crate) fn stage_bifrost_native_packs(
    binary: &Path,
    rules: &Path,
    models: &Path,
) -> Result<BifrostNativePacks> {
    let receipt: Value = serde_json::from_slice(&fs::read(BIFROST_NATIVE_PACK_RECEIPT)?)
        .with_context(|| format!("parse {BIFROST_NATIVE_PACK_RECEIPT}"))?;
    if receipt["bifrost_version"].as_str() != Some(pins::BIFROST_VERSION) {
        bail!(
            "{BIFROST_NATIVE_PACK_RECEIPT} does not pin packs for {}",
            pins::BIFROST_VERSION
        );
    }
    verify_bifrost_native_pack(rules, "rules", &receipt)?;
    verify_bifrost_native_pack(models, "models", &receipt)?;
    let nonce = std::time::SystemTime::now()
        .duration_since(std::time::UNIX_EPOCH)
        .context("the system clock is before 1970")?
        .as_nanos();
    let staged = std::env::temp_dir().join(format!(
        "dataflowbench-native-bifrost-packs-{}-{nonce}",
        std::process::id()
    ));
    fs::create_dir(&staged).with_context(|| format!("create {}", staged.display()))?;
    let packs = BifrostNativePacks {
        rules: fs::canonicalize(rules)?,
        models: fs::canonicalize(models)?,
        staged,
    };
    let output = Command::new(binary)
        .arg("install-semantic-packs")
        .arg(&packs.models)
        .arg(packs.staged.join("semantic"))
        .env("BIFROST_CACHE_DIR", packs.staged.join("install-cache"))
        .stdin(std::process::Stdio::null())
        .output()
        .with_context(|| format!("run {}", binary.display()))?;
    if !output.status.success() {
        bail!(
            "installing the pinned Bifrost model packs failed with {}: {}",
            output.status,
            String::from_utf8_lossy(&output.stderr).trim()
        );
    }
    Ok(packs)
}

/// Point one scan at the staged packs, and at nothing of the host's.
fn configure_bifrost_native_environment(
    command: &mut Command,
    packs: &BifrostNativePacks,
    case_cache: &Path,
) {
    command
        .env_remove(pins::BIFROST_OPEN_PACKS_DISABLE_ENV)
        .env("BIFROST_OPEN_PACKS_OFFLINE", "1")
        .env("BIFROST_OPEN_POLICY_PACK_ROOT", &packs.rules)
        .env("BIFROST_OPEN_SEMANTIC_PACK_BUNDLE", &packs.models)
        .env(
            "BIFROST_SEMANTIC_PACK_CACHE_ROOT",
            packs.staged.join("semantic"),
        )
        .env("BIFROST_CACHE_DIR", case_cache);
}

/// Run one scored tool-native cell through the shipped scan.
pub(crate) fn run_bifrost_native_case(
    binary: &Path,
    case_path: &Path,
    case: &Value,
    plan: &NativeRunPlan,
) -> Result<(&'static str, Vec<String>, PathBuf)> {
    let packs = plan
        .bifrost_packs
        .as_ref()
        .context("a scored Bifrost tool-native cell needs the pinned packs")?;
    let id = required_string(case, "id", "tool-native case")?;
    let raw_path = plan.raw_dir.join(format!("{id}.json"));
    if raw_path.exists() {
        fs::remove_file(&raw_path).with_context(|| format!("clear {}", raw_path.display()))?;
    }
    clear_stale_case_timing(&plan.raw_dir, id)?;
    let scratch = native_case_scratch(ModelingTool::Bifrost, plan.language, id)?;
    let workspace = scratch.join("source");
    materialize_modeling_workspace(case_path, case, &workspace)?;

    let result = (|| -> Result<(&'static str, Vec<String>)> {
        let mut command = Command::new(binary);
        configure_bifrost_native_environment(&mut command, packs, &scratch.join("cache"));
        command
            .arg(BIFROST_NATIVE_PACK_ARGUMENTS[0])
            .arg(&workspace)
            .args(["--format", "json", "--fail-on", "never", "--output"])
            .arg(std::path::absolute(&raw_path)?)
            .stdin(std::process::Stdio::null());
        let invoked = Instant::now();
        let output = match command.output() {
            Ok(output) => output,
            Err(error) => {
                let diagnostic = format!("failed to run {}: {error}", binary.display());
                write_bifrost_error(&raw_path, id, None, "spawn", "", &diagnostic)?;
                return Ok(("runner-error", vec![diagnostic]));
            }
        };
        write_case_phase_timings(
            &plan.raw_dir,
            "bifrost",
            id,
            &[("total", invoked.elapsed())],
        )?;
        if !raw_path.is_file() {
            let diagnostic = format!(
                "the Bifrost tool-native scan produced no JSON report (status {})",
                output.status
            );
            write_bifrost_error(
                &raw_path,
                id,
                output.status.code(),
                "scan",
                String::from_utf8_lossy(&output.stdout).trim(),
                &format!(
                    "{diagnostic}\n{}",
                    String::from_utf8_lossy(&output.stderr).trim()
                ),
            )?;
            return Ok(("runner-error", vec![diagnostic]));
        }
        let report: Value = match serde_json::from_slice(&fs::read(&raw_path)?) {
            Ok(report) => report,
            Err(error) => {
                return Ok((
                    "runner-error",
                    vec![format!("parse {}: {error}", raw_path.display())],
                ));
            }
        };
        let rule = bifrost_native_binding_rule(plan.language)
            .context("a scored Bifrost native language has a binding rule")?;
        Ok(native_bifrost_outcome(
            case_path,
            case,
            &report,
            output.status.code(),
            rule,
        ))
    })();
    let cleanup =
        fs::remove_dir_all(&scratch).with_context(|| format!("clear {}", scratch.display()));
    let (outcome, diagnostics) = result?;
    cleanup?;
    Ok((outcome, diagnostics, raw_path))
}

/// Whether a run belongs to one of the shipped *security* packs. The default
/// scan also runs style and correctness packs, and those fire on the sink line
/// of positive and negative cells alike (a discarded `os.system` status, for
/// one). CodeQL's native arm is a security suite too.
fn is_security_run(run: &Value) -> bool {
    run["policy_id"].as_str().is_some_and(|id| {
        id.starts_with("bifrost.security.") || id.starts_with("bifrost.java-codeql-security.")
    })
}

/// The raw shipped report as a freeze should audit it: without the unfinished
/// runs of style and correctness rules, which [`native_bifrost_outcome`] does
/// not read. `None` for a report that is not a Bifrost policy report.
pub(crate) fn bifrost_native_audited_report(raw: &Value) -> Option<Value> {
    raw["runs"]
        .as_array()?
        .iter()
        .find(|run| run["policy_id"].is_string())?;
    let mut audited = raw.clone();
    audited["runs"]
        .as_array_mut()?
        .retain(|run| is_security_run(run) || run["completion"]["type"] != "inconclusive");
    Some(audited)
}

/// Bifrost's two finished verdicts. `proven_by_summary` is a complete answer
/// that rests on a shipped model.
fn is_decided(run: &Value) -> bool {
    matches!(
        run["completion"]["type"].as_str(),
        Some("complete" | "proven_by_summary")
    )
}

/// Reconcile a shipped scan against the case's platform-API callsite.
///
/// - `inconclusive`: the scan is unreliable, a security rule that ran is
///   undecided, the binding rule did not run, or the only finding on the anchor
///   is less than definite.
/// - `reached`: otherwise, a security run has a definite finding on the anchor.
/// - `not-reached`: otherwise, nothing is on the anchor.
///
/// A security rule Bifrost reports as `not_run` could not bind its own
/// endpoints in the fixture (a Django request, say), so it has no say. The
/// binding rule must run: its silence is the only one that means anything.
pub(crate) fn native_bifrost_outcome(
    case_path: &Path,
    case: &Value,
    report: &Value,
    status: Option<i32>,
    binding_rule: &str,
) -> (&'static str, Vec<String>) {
    let contract_errors = report_contract_errors(report);
    if !contract_errors.is_empty() {
        return ("runner-error", contract_errors);
    }
    if !matches!(status, Some(0..=2)) {
        return (
            "runner-error",
            vec![format!("the Bifrost scan ended with status {status:?}")],
        );
    }
    let runs: Vec<&Value> = report["runs"]
        .as_array()
        .into_iter()
        .flatten()
        .filter(|run| is_security_run(run))
        .collect();
    let undecided = runs
        .iter()
        .any(|run| !is_decided(run) && run["completion"]["type"] != "not_run");
    // An undecided security rule is reported as such first, in the order the
    // freeze's own reading of the raw report uses.
    if !runs
        .iter()
        .any(|run| run["completion"]["type"] == "inconclusive")
        && let Some(reason) = bifrost_runner_error_reason(report)
    {
        return ("runner-error", vec![reason]);
    }
    let anchors = match native_sink_anchor_locations(case_path, case) {
        Ok(anchors) => anchors,
        Err(reason) => {
            return (
                "inconclusive",
                vec![format!(
                    "cannot resolve the platform-API sink anchor: {reason}"
                )],
            );
        }
    };

    let mut diagnostics = BTreeSet::new();
    let (mut proven, mut unproven) = (false, false);
    for run in &runs {
        for finding in run["findings"].as_array().into_iter().flatten() {
            let rule = run["policy_id"].as_str().unwrap_or_default();
            let certainty = finding["certainty"]["type"].as_str().unwrap_or("unknown");
            match bifrost_finding_anchor_match(finding, &anchors) {
                EvidenceAnchorMatch::Matched => {
                    if certainty == "definite" && is_decided(run) {
                        proven = true;
                    } else {
                        unproven = true;
                    }
                    diagnostics.insert(format!(
                        "shipped rule {rule} reports the sink callsite ({certainty}, run {})",
                        run["completion"]["type"].as_str().unwrap_or("unknown")
                    ));
                }
                EvidenceAnchorMatch::Ambiguous => {
                    unproven = true;
                    diagnostics.insert(format!(
                        "shipped rule {rule} has a finding with no usable location"
                    ));
                }
                EvidenceAnchorMatch::Unmatched => {
                    diagnostics.insert(format!(
                        "shipped rule {rule} has a finding away from the sink callsite"
                    ));
                }
            }
        }
        let completion = run["completion"]["type"].as_str().unwrap_or("unknown");
        if !is_decided(run) && completion != "not_run" {
            let reasons = run["completion"]["reasons"]
                .as_array()
                .into_iter()
                .flatten()
                .filter_map(Value::as_str)
                .collect::<Vec<_>>()
                .join(", ");
            diagnostics.insert(format!(
                "shipped rule {} is undecided: {completion} ({reasons})",
                run["policy_id"].as_str().unwrap_or_default()
            ));
        }
    }
    let binding_runs: Vec<_> = runs
        .iter()
        .filter(|run| run["policy_id"] == binding_rule)
        .collect();
    let binding_decided =
        !binding_runs.is_empty() && binding_runs.iter().all(|run| is_decided(run));
    if !binding_decided {
        diagnostics.insert(format!("the binding rule {binding_rule} gave no verdict"));
    }
    // Exit status 2 is Bifrost's own word for an unreliable scan.
    let unreliable = status == Some(2);
    if unreliable {
        diagnostics.insert("the Bifrost scan exited with unreliable status 2".to_string());
    }

    let outcome = if unreliable || undecided || !binding_decided {
        "inconclusive"
    } else if proven {
        "reached"
    } else if unproven {
        "inconclusive"
    } else {
        "not-reached"
    };
    (outcome, diagnostics.into_iter().collect())
}

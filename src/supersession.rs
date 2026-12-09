//! Corrected pairs that replace defective historical cases in the current corpus.
//!
//! Named historical populations bind the exact bytes of every case they
//! selected, so a defective fixture is never edited in place. Amendment A41
//! (docs/challenge-tier.md) instead adds the corrected pair under its own
//! versioned root, with new case IDs, and removes the superseded pair from
//! current discovery. The superseded files stay on disk and keep validating
//! for the populations that name them.

use crate::freeze::{repository_path, require_digest, validate_fixture_digests};
use anyhow::{Context, Result, bail};
use serde_json::Value;
use std::{collections::BTreeSet, fs, path::Path, sync::OnceLock};

static INVENTORY: OnceLock<Value> = OnceLock::new();

/// Repository-relative root of the A41 replacement cases.
pub(crate) const POPULATION_ROOT: &str = "populations/closure-capture-entry-v1";

/// The case fields a replacement must keep, so it answers the same scored
/// question in the same denominator as the case it supersedes.
const PRESERVED_FIELDS: [&str; 13] = [
    "schema_version",
    "template_id",
    "polarity",
    "score_tier",
    "track",
    "language",
    "semantic_dimensions",
    "feature_tags",
    "model_profile",
    "fixture_files",
    "expected_analysis_capability",
    "witness_checkpoints",
    "tool_model_references",
];

fn inventory() -> &'static Value {
    INVENTORY.get_or_init(|| {
        serde_json::from_str(include_str!("../populations/closure-capture-entry-v1.json"))
            .expect("checked-in supersession inventory is JSON")
    })
}

fn replacements() -> &'static [Value] {
    inventory()["replacements"]
        .as_array()
        .expect("supersession replacements")
}

/// Whether a repository-relative case path is superseded and so absent from
/// current discovery.
pub(crate) fn is_superseded(relative_path: &Path) -> bool {
    replacements()
        .iter()
        .any(|row| row["superseded"]["path"].as_str().map(Path::new) == Some(relative_path))
}

fn verify_side(root: &Path, entry: &Value, side: &str) -> Result<Value> {
    let relative = entry["path"]
        .as_str()
        .with_context(|| format!("{side} case path"))?;
    let bytes = fs::read(repository_path(root, relative)?)
        .with_context(|| format!("read {side} case {relative}"))?;
    require_digest(
        entry["sha256"]
            .as_str()
            .with_context(|| format!("{side} case digest"))?,
        &bytes,
        relative,
    )?;
    let case: Value = serde_json::from_slice(&bytes)?;
    if entry["id"].as_str().is_none() || entry["id"] != case["id"] {
        bail!("{side} case {relative}: id mismatch");
    }
    validate_fixture_digests(root, relative, entry, &case)?;
    Ok(case)
}

/// Refuse a selection that holds both a superseded case and its replacement:
/// they answer the same scored question, so together they would count one
/// pair member twice, once on the defective fixture.
pub(crate) fn reject_mixed_pairs(case_ids: &BTreeSet<String>) -> Result<()> {
    let mixed: Vec<_> = replacements()
        .iter()
        .filter_map(|row| {
            let old = row["superseded"]["id"].as_str()?;
            let new = row["replacement"]["id"].as_str()?;
            (case_ids.contains(old) && case_ids.contains(new)).then_some((old, new))
        })
        .collect();
    if !mixed.is_empty() {
        bail!("the selection holds both superseded cases and their replacements: {mixed:?}");
    }
    Ok(())
}

/// Require every registered replacement exactly: both sides' bytes, the
/// preserved case fields, and one pair per registered language.
pub(crate) fn validate(root: &Path) -> Result<()> {
    let inventory = inventory();
    if inventory["schema_version"] != 1
        || inventory["status"] != "prospective"
        || inventory["amendment"] != "A41"
    {
        bail!("supersession inventory identity mismatch");
    }
    let template = inventory["template_id"]
        .as_str()
        .context("supersession template")?;
    let mut members = BTreeSet::new();
    let mut ids = BTreeSet::new();
    for row in replacements() {
        let old = verify_side(root, &row["superseded"], "superseded")?;
        let new = verify_side(root, &row["replacement"], "replacement")?;
        let new_path = row["replacement"]["path"].as_str().expect("verified path");
        if !Path::new(new_path).starts_with(POPULATION_ROOT) {
            bail!("replacement {new_path} is outside {POPULATION_ROOT}");
        }
        if Path::new(row["superseded"]["path"].as_str().expect("verified path"))
            .starts_with(POPULATION_ROOT)
        {
            bail!("a replacement case cannot itself be superseded");
        }
        for field in PRESERVED_FIELDS {
            if old[field] != new[field] {
                bail!("replacement {new_path} changes {field}");
            }
        }
        if old["template_id"] != template
            || old["language"] != row["language"]
            || old["polarity"] != row["polarity"]
        {
            bail!("replacement {new_path} does not match its registered pair member");
        }
        let id = |case: &Value| case["id"].as_str().expect("verified id").to_string();
        if id(&old) == id(&new) || !ids.insert(id(&old)) || !ids.insert(id(&new)) {
            bail!("replacement {new_path} must carry a new, unique case ID");
        }
        let language = row["language"].as_str().context("replacement language")?;
        let polarity = row["polarity"].as_str().context("replacement polarity")?;
        if !members.insert((language, polarity)) {
            bail!("duplicate replacement for {language}/{polarity}");
        }
    }
    let languages: BTreeSet<_> = members.iter().map(|(language, _)| *language).collect();
    for language in languages {
        for polarity in ["positive", "negative"] {
            if !members.contains(&(language, polarity)) {
                bail!("replacement for {language} lacks its {polarity} member");
            }
        }
    }
    Ok(())
}

#[cfg(test)]
pub(crate) fn replacement_count() -> usize {
    replacements().len()
}

/// The superseded historical cases with their parsed case files, for tests
/// that replay retained evidence recorded before A41.
#[cfg(test)]
pub(crate) fn superseded_cases() -> Vec<(std::path::PathBuf, Value)> {
    replacements()
        .iter()
        .map(|row| {
            let path = std::path::PathBuf::from(row["superseded"]["path"].as_str().unwrap());
            let case = serde_json::from_slice(&fs::read(&path).unwrap()).unwrap();
            (path, case)
        })
        .collect()
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::path::PathBuf;

    #[test]
    fn replacements_are_complete_and_supersede_their_historical_pairs() {
        validate(Path::new(".")).unwrap();
        assert_eq!(replacement_count(), 24);
        let current = crate::cases::all_case_paths();
        for row in replacements() {
            let old = PathBuf::from(row["superseded"]["path"].as_str().unwrap());
            let new = PathBuf::from(row["replacement"]["path"].as_str().unwrap());
            assert!(old.exists(), "{}", old.display());
            assert!(!current.contains(&old), "{}", old.display());
            assert!(current.contains(&new), "{}", new.display());
        }
    }

    /// v0.10.0 execution-01 ran the pre-A41 canonical set. Its retained
    /// reports must keep resolving to that set, and comparisons must keep
    /// classifying the superseded cases they name.
    #[test]
    fn pre_amendment_reports_keep_resolving_and_classifying() {
        let summary: Value = serde_json::from_slice(
            &fs::read("reports/releases/v0.10.0/execution-01/summary.json").unwrap(),
        )
        .unwrap();
        let revision = summary["groups"]["bifrost-go-kernel"]["fixture_revision"]
            .as_str()
            .unwrap();
        let (name, paths) =
            crate::population::pinned_case_paths_for_revision(Path::new("."), revision)
                .unwrap()
                .unwrap();
        assert_eq!(name, "v0.10.0-pre-a41");
        let contexts = crate::report_diff::case_contexts().unwrap();
        for row in replacements() {
            let old = row["superseded"]["path"].as_str().unwrap().to_string();
            let new = row["replacement"]["path"].as_str().unwrap().to_string();
            assert!(paths.contains(&old) && !paths.contains(&new), "{old}");
            let old_id = row["superseded"]["id"].as_str().unwrap();
            assert_eq!(
                contexts[old_id].language.as_deref(),
                row["language"].as_str(),
                "{old_id}"
            );
        }
    }

    #[test]
    fn a_selection_cannot_hold_both_members_of_a_replacement() {
        let row = &replacements()[0];
        let old = row["superseded"]["id"].as_str().unwrap().to_string();
        let new = row["replacement"]["id"].as_str().unwrap().to_string();
        reject_mixed_pairs(&BTreeSet::from([old.clone()])).unwrap();
        reject_mixed_pairs(&BTreeSet::from([new.clone()])).unwrap();
        let error = reject_mixed_pairs(&BTreeSet::from([old, new])).unwrap_err();
        assert!(
            error
                .to_string()
                .contains("superseded cases and their replacements")
        );
    }

    #[test]
    fn a_registered_path_cannot_hide_changed_superseded_bytes() {
        let entry = &replacements()[0]["superseded"];
        let relative = PathBuf::from(entry["path"].as_str().unwrap());
        let root =
            std::env::temp_dir().join(format!("dfb-supersession-digest-{}", std::process::id()));
        let path = root.join(&relative);
        fs::create_dir_all(path.parent().unwrap()).unwrap();
        fs::write(path, b"{}").unwrap();
        let error = verify_side(&root, entry, "superseded").unwrap_err();
        assert!(error.to_string().contains("digest mismatch"));
        fs::remove_dir_all(root).unwrap();
    }
}

//! The prospective analyzer pin set for the v0.10.1 measurement profile.
//!
//! v0.10.1 is a patch profile over the published v0.10.0: the case set is
//! unchanged and every analyzer moves to its latest stable release as of the
//! 2026-12-27 pin-currency review. Bifrost moves to 0.17.4, CodeQL to 2.27.7,
//! Joern to 4.0.720, Semgrep CE to 1.190.0, OpenTaint to 0.5.0 and Pyrefly to
//! 1.5.3. pyre-check, Infer and FlowDroid were already current. This is an
//! acquisition target; no v0.10.1 run has measured it yet.
//!
//! Historical reports and their versioned evidence keep the identities they
//! actually witnessed. These constants describe only the next prospective
//! adapter execution profile; changing one requires reviewing that analyzer's
//! declarations and compatibility evidence in the same change.

pub(crate) const PROFILE: &str = "v0.10.1";

pub(crate) const BIFROST_VERSION: &str = "bifrost 0.17.4";
pub(crate) const BIFROST_BUILD_IDENTITY: &str = "747382f2fe1d435ecf3aa337b9944b0a904f7c8a";
pub(crate) const BIFROST_BINARY_SHA256: &str =
    "537de0e24fa0fb0728aa7f76a873144e2054c2037884911adc586babbffa42ca";
pub(crate) const BIFROST_CATALOG_SHA256: &str =
    "f9d3b4efcf20e0ca8e8a976d6524556f114f4a4ccab3f4b0cc761f0b9248d206";
pub(crate) const BIFROST_OPEN_PACKS_DISABLE_ENV: &str = "BIFROST_OPEN_PACKS_DISABLE";
pub(crate) const BIFROST_OPEN_PACKS_DISABLE_VALUE: &str = "1";

pub(crate) const CODEQL_VERSION: &str = "2.27.7";
pub(crate) const JOERN_VERSION: &str = "4.0.720";
pub(crate) const SEMGREP_VERSION: &str = "1.190.0";
pub(crate) const PYRE_VERSION: &str = "0.10.0";
pub(crate) const PYREFLY_VERSION: &str = "1.5.3";
pub(crate) const OPENTAINT_VERSION: &str = "v0.5.0";
pub(crate) const INFER_VERSION: &str = "v1.3.0";
pub(crate) const FLOWDROID_VERSION: &str = "2.15.1";

/// The v0.9.2 CodeQL and Joern pins. Retained v0.9.2 reports and the v0.9.2
/// Swift execution plans bind these exact versions, so report validation keeps
/// recognizing them after the prospective profile moves on.
pub(crate) const CODEQL_V092_VERSION: &str = "2.27.2";
pub(crate) const JOERN_V092_VERSION: &str = "4.0.660";

/// The v0.10.0 CodeQL pin. The published v0.10.0 reports bind this version and
/// the v0.10.0 CLI profile.
pub(crate) const CODEQL_V0100_VERSION: &str = "2.27.6";

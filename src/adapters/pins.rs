//! The prospective analyzer pin set for the v0.10.0 measurement profile.
//!
//! v0.10.0 opened with Bifrost re-pinned to 0.15.5, which execution-01
//! measured. On 2026-12-10 the prospective pin moves to Bifrost 0.16.0
//! (acquisition only; no run has measured it yet), whose policy reports use
//! schema 34. The 2026-12-04 pin-currency review moves CodeQL to 2.27.6,
//! Joern to 4.0.699, Semgrep CE to 1.188.0 and Pyrefly to 1.5.2; pyre-check,
//! OpenTaint, Infer and FlowDroid were already current and keep their v0.9.2
//! pins.
//!
//! Historical reports and their versioned evidence keep the identities they
//! actually witnessed. These constants describe only the next prospective
//! adapter execution profile; changing one requires reviewing that analyzer's
//! declarations and compatibility evidence in the same change.

pub(crate) const PROFILE: &str = "v0.10.0";

pub(crate) const BIFROST_VERSION: &str = "bifrost 0.16.0";
pub(crate) const BIFROST_BUILD_IDENTITY: &str = "e9c1103f2e2af93cd645de4d832b74bd80131016";
pub(crate) const BIFROST_BINARY_SHA256: &str =
    "f1785a17215e4f7cbe8196f9ce916d48db0e765fc603545822e5f80189a10d4c";
pub(crate) const BIFROST_CATALOG_SHA256: &str =
    "f9d3b4efcf20e0ca8e8a976d6524556f114f4a4ccab3f4b0cc761f0b9248d206";
pub(crate) const BIFROST_OPEN_PACKS_DISABLE_ENV: &str = "BIFROST_OPEN_PACKS_DISABLE";
pub(crate) const BIFROST_OPEN_PACKS_DISABLE_VALUE: &str = "1";

pub(crate) const CODEQL_VERSION: &str = "2.27.6";
pub(crate) const JOERN_VERSION: &str = "4.0.699";
pub(crate) const SEMGREP_VERSION: &str = "1.188.0";
pub(crate) const PYRE_VERSION: &str = "0.10.0";
pub(crate) const PYREFLY_VERSION: &str = "1.5.2";
pub(crate) const OPENTAINT_VERSION: &str = "v0.4.6";
pub(crate) const INFER_VERSION: &str = "v1.3.0";
pub(crate) const FLOWDROID_VERSION: &str = "2.15.1";

/// The v0.9.2 CodeQL and Joern pins. Retained v0.9.2 reports and the v0.9.2
/// Swift execution plans bind these exact versions, so report validation keeps
/// recognizing them after the prospective profile moves on.
pub(crate) const CODEQL_V092_VERSION: &str = "2.27.2";
pub(crate) const JOERN_V092_VERSION: &str = "4.0.660";

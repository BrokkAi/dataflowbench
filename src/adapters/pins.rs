//! The prospective analyzer pin set for the v0.10.0 measurement profile.
//!
//! v0.10.0 opens with Bifrost re-pinned to 0.15.5 (acquisition only; no run
//! has measured it yet). Every other analyzer carries its v0.9.2 pin forward
//! unchanged until its own pin-currency review.
//!
//! Historical reports and their versioned evidence keep the identities they
//! actually witnessed. These constants describe only the next prospective
//! adapter execution profile; changing one requires reviewing that analyzer's
//! declarations and compatibility evidence in the same change.

pub(crate) const PROFILE: &str = "v0.10.0";

pub(crate) const BIFROST_VERSION: &str = "bifrost 0.15.5";
pub(crate) const BIFROST_BUILD_IDENTITY: &str = "5fddba999212cb83f5e44a7df5675bb13de4e83b";
pub(crate) const BIFROST_BINARY_SHA256: &str =
    "a313a589abe5094f5692c23003e25b1e76803d81b6d91c4ca46ffadb82c2254a";
pub(crate) const BIFROST_CATALOG_SHA256: &str =
    "f9d3b4efcf20e0ca8e8a976d6524556f114f4a4ccab3f4b0cc761f0b9248d206";
pub(crate) const BIFROST_OPEN_PACKS_DISABLE_ENV: &str = "BIFROST_OPEN_PACKS_DISABLE";
pub(crate) const BIFROST_OPEN_PACKS_DISABLE_VALUE: &str = "1";

pub(crate) const CODEQL_VERSION: &str = "2.27.2";
pub(crate) const JOERN_VERSION: &str = "4.0.660";
pub(crate) const SEMGREP_VERSION: &str = "1.181.0";
pub(crate) const PYRE_VERSION: &str = "0.10.0";
pub(crate) const PYREFLY_VERSION: &str = "1.4.0";
pub(crate) const OPENTAINT_VERSION: &str = "v0.4.6";
pub(crate) const INFER_VERSION: &str = "v1.3.0";
pub(crate) const FLOWDROID_VERSION: &str = "2.15.1";

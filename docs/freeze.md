# Immutable freeze and release evidence

## Release versioning

DataFlowBench release versions distinguish changes to the benchmark kernels
from refreshed measurements of candidate analyzers:

- **Minor version** (`v0.7.x` → `v0.8.0`): the kernels change, including
  additions, removals, or changes to cases, fixtures, or expected behavior.
  Reset the patch version to zero.
- **Patch version** (`v0.7.0` → `v0.7.1`): newer candidate analyzer versions
  are retested against the same released population. Preserve its case
  membership, case and fixture bytes, and expected behavior.

For example, v0.7.1 refreshed candidate versions and measurements against the
v0.7.0 population; it did not introduce new kernels. See
[refreshing a released population](populations.md) for the pinned-population
workflow. Each refresh gets a new freeze and retains the prior release's
manifest and evidence.

## Evidence contract

`schemas/freeze.schema.json` defines the versioned `freeze/v1` contract. A
freeze is an evidence manifest, not a generated score table. It is valid only
when `cargo run -- validate-freeze reports/freeze.json` can re-read every
referenced artifact and verify its bytes.

The manifest binds:

- the exact benchmark Git revision, release name, case and normalized-result
  schema versions, fixture revision, and a clean-worktree assertion;
- every selected case, its semantic track/tier/profile metadata, case digest,
  and the SHA-256 digest of every fixture, plus a `scoring_tier` exactly where
  the case scores outside its declared tier (cases under
  `populations/precision-gaps-v1` declare `core` and score as `precision-gap`;
  validation re-derives the value from the case path);
- each adapter's version, analyzer version, build identity, configuration hash,
  semantic track, score dimension, and model profile;
- each normalized report, its digest, selected case IDs and outcomes, and one
  retained raw-evidence digest per result; and
- the claim scope, explicit exclusions, scoring tiers, and model profiles.

A report's `fixture_revision` hashes the case set its run was given, which can
be wider than the cases the freeze selects. A run over the canonical tree
declares the revision of every canonical case, and a run under
`--population <name>` declares that pinned population's. `create-freeze`
resolves any such revision to its run set. It requires the set to hold every
case the report covers, and records it under `report_fixture_sets`.
Validation recomputes each set's revision from current bytes. Any other
revision means the report predates the current cases or fixtures.

Validation rejects missing files, altered bytes, stale case or fixture
metadata, unbound fixture revisions, duplicate or incomplete result
sets, report/adapter identity drift, dirty checkouts, and raw evidence that
declares `inconclusive`, `unsupported`, or `runner-error` while the normalized
report claims a clean `not-reached`. Those outcomes remain distinct and are
never converted into negatives.

Tracks, score dimensions, and profiles are partitions of the claim. A report
binds one semantic track, one score dimension, and one model profile, and all
of its selected cases must match the track and profile. Witness quality is a
separate dimension that may consume a semantic-flow case without being pooled
with its correctness result. In particular, `benchmark-controlled` and
`tool-native` results cannot be pooled; taint, value-flow, typestate, witness,
and performance evidence remains in independent scorecards.

## Freeze-prep checklist

Freeze-prep is the window between deciding to cut a release and running
`create-freeze`. It is complete only when every step below is done, in this
order, because later steps consume what earlier ones fix.

1. **Fixture revision.** Confirm the fixture set for the release. Every
   report the freeze will bind must have been run over the current bytes of
   that set: the canonical tree, or a pinned population that holds its cases.
2. **Pin currency.** For every adapter, compare the pin declared in
   `adapters/<tool>/README.md` (and witnessed by that adapter's committed
   reports) against the then-latest stable upstream release, per the
   [pin-currency policy](adapters.md#reference-tool-pin-currency). The
   vendored Semgrep rules snapshot (`adapters/semgrep/native/*`) is a pin in
   this list. For each analyzer the outcome is exactly one of:
   - **bump** to latest stable through a re-pin PR, then re-run *every* slice
     of that adapter at the fixture revision from step 1; or
   - **hold**, with a dated reason written into a new entry under
     [pin-currency reviews](adapters.md#pin-currency-reviews). "Nobody looked"
     is not a reason; a pin with no reason on record is a bump.

   Record the review as a dated table in `docs/adapters.md` before any re-run
   starts, so the declarations move first and the evidence follows. Joern's
   near-daily releases are evaluated here and only here.

   **Immutable review documents (2026-11-07 retention clarification).** If
   `docs/adapters.md` is itself a digest-bound artifact of an earlier review,
   preserve its bytes and record the complete dated table in
   `docs/releases/vX.Y.Z-pin-currency-YYYYMMDD.md` instead, with the official
   source receipt beside it. Link that exact review from the canonical release
   notes. This changes the record's storage location only: every adapter,
   current upstream version, distance and dated hold reason remains mandatory;
   any changed pin still requires qualification and every slice to rerun.
   Do not update an earlier review's recorded digest to accommodate new prose.
3. **Capability currency.** A new version can ship a feature that our
   partition still calls `unsupported`, and nothing in a re-run shows it,
   because unsupported rows are never sent to the tool. For every analyzer,
   go through each category marked `unsupported` or *to be verified* in the
   [modeling matrix](modeling-matrix.md#per-tool-capability-partition) and
   the [tool-native profile](native-profile.md). Read what the release's
   changelog and documentation say about it. Where they suggest support,
   probe the exact pinned build on the existing fixtures, with the
   declaration and without it. Apply the same effort to every analyzer, not
   only Bifrost. For each category the outcome is exactly one of:
   - **promote**, through a dated amendment committed before the scored run,
     with the adapter's model updated and its affected slices re-run; or
   - **keep**, with a dated reason that names the version checked. "It was
     unsupported last time" is not a reason.

   Record the outcomes as a dated table next to the pin review of step 2.
   A probe is never published as a score.
4. **Re-runs.** Re-run every freeze-bound report that the release must
   refresh — the bumped adapters from step 2, the
   categories promoted in step 3, and any slice deferred by the
   freeze rule since the last release — and commit the evidence.
5. **Amendments.** Confirm every amendment the cycle recorded is in its own
   commit and names which freezes it invalidates.
6. **Validation.** `cargo run -- validate`, `validate-reports`, then
   `create-freeze` and `validate-freeze` from a clean checkout of the merged
   `main` — never from the branch that carried the re-runs of step 4, whose
   commits the squash merge discards — as the lifecycle below describes.
7. **Release notes.** Write `docs/releases/vX.Y.Z.md` from the
   [release-notes template](#release-notes-template), including the pin
   table with each analyzer's distance from upstream latest at freeze time.

An out-of-cycle bump (a Bifrost fix cycle, for example) runs the same steps
scoped to the one adapter: re-pin PR, re-run, freeze. It is never a bump
without a freeze behind it.

## Freeze lifecycle

For a patch release that refreshes an existing corpus while main contains
future-release cases, use the explicit [released population](populations.md)
boundary for every run and for `create-freeze`.

Create the manifest in a clean checkout after the benchmark and adapter inputs
are fixed:

```bash
cargo run -- create-freeze --report reports/<normalized-report>.json --scope release --release vX.Y.Z
```

`create-freeze` assembles the manifest from committed normalized reports,
computing every case, fixture, report, and raw-evidence digest, and validates
all evidence before writing. Because a commit cannot contain its own hash, the
manifest records the *evidence* commit and is committed on top of it:
validation accepts a `benchmark.revision` that is the checkout HEAD or one of
its ancestors, while the manifest digests — not the revision equality — carry
the byte-immutability guarantee for every referenced artifact. Release and
website claims additionally require a `v`-prefixed tag whose commit contains
the frozen revision. The flow is: merge the evidence, run `create-freeze`,
commit the manifest (and any generated result artifacts), then run
`validate-freeze` from the clean checkout.

The evidence must be *merged* first, not merely committed, because `main` is
squash-merged. A squash merge replaces a pull request with one new commit and
discards the branch's own commits, so a revision recorded from a branch stops
resolving the moment that pull request lands. The manifest is not wrong on the
pull request — the branch commit still resolves there, and CI passes — it goes
wrong on `main`, after the merge, where the frozen revision now names a commit
no checkout has. A freeze therefore never shares a pull request with the
evidence it binds:

1. the re-run lands in its own pull request and is squash-merged to `main`;
2. `create-freeze` then runs from a clean checkout of the merged `main`, so
   `benchmark.revision` is `main`'s tip — a commit that survives, and whose
   tree holds exactly the evidence the manifest digests;
3. the manifest and its generated artifacts land in a second pull request on
   top, whose squash commit has the recorded revision as its parent.

`create-freeze` enforces this: it refuses to record a revision that is not
reachable from `main`, so the mistake is caught while the freeze is being
assembled rather than after it has broken the main line. Re-binding a
development-scope manifest to a surviving revision is the repair when it does:
the digests are unchanged, so no evidence is rewritten and no report is
replaced behind an existing digest. That repair is available only to a
development freeze; the paragraph below binds every release and website one.

Keep the manifest and all retained evidence immutable once used for
a release or website claim. A corrected result is a new freeze: it receives a
new benchmark revision/release (and new digests), while the old manifest and
its evidence remain available for audit. Never rewrite an old freeze in place
or silently replace a report behind an existing digest.

The validator intentionally does not generate result pages or scores. Result
generation belongs to the publication workflow in [results.md](results.md):
`generate-results` consumes a successfully validated freeze and derives every
published artifact from its evidence.

## Release-notes template

Release titles are just `DataFlowBench vX.Y.Z`; everything below is the notes
body. The `docs/releases/vX.Y.Z.md` snapshot is the canonical text and the
GitHub release carries the same body. Sections are fixed so that a reader can
diff two releases; a section with nothing to say says so rather than being
dropped.

```markdown
# DataFlowBench vX.Y.Z

One paragraph: what this release is for and how wide its delta is.

## Freeze identity

Benchmark revision, release tag, fixture revision, and the `reports/freeze.json`
digest.

## What re-ran

Which reports were re-executed for this freeze and which carried over, with
the reason for each group.

## Pin currency at freeze time

The full review is in `docs/adapters.md` under a dated heading, or the linked
versioned pin-currency review when the earlier document is digest-bound. This
table is its summary and lists every analyzer, held or not.

| Analyzer | Pin at vX.Y.Z | Upstream latest stable at freeze | Distance | Outcome |
| --- | --- | --- | --- | --- |
| Bifrost | | | | Bumped from … / Held: <dated reason> / Current |
| CodeQL CLI (+ query packs) | | | | |
| Semgrep CE | | | | |
| Semgrep rules snapshot (`semgrep/semgrep-rules@<sha>`) | | | | |
| Joern | | | | |
| OpenTaint | | | | |
| Infer | | | | |
| FlowDroid | | | | |
| Pysa (pyre-check + Pyrefly) | | | | |

Every **Held** row repeats its dated reason here, not only in
`docs/adapters.md`. Distance is stated in upstream releases (or dailies, for
Joern; commits, for the rules snapshot), never as "recent".

## Capability currency at freeze time

Every category promoted or kept `unsupported` since the last release, per
analyzer, with the version checked. Link the dated table from step 3 of the
freeze-prep checklist.

## Honest negatives

Regressions taken with a bump, defects found in our own fixtures, anything a
reader could otherwise only find by diffing evidence.

## Amendments first bound by a freeze here

Cite each amendment by number; the notes never hold amendment text.

## Bound evidence

The per-report table: path, digest, tool version and build identity, case
count, carried-over or new.

## Reproduction

The commands that reproduce the freeze from the tagged revision.

## Immutability

The statement that this freeze and its evidence are never rewritten in place.
```

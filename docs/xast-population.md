# xAST external population

[xAST](https://github.com/alipay/ant-application-security-testing-benchmark)
(Ant Group, Apache-2.0) is the closest outside cross-language taint suite to
DataFlowBench, and the only published Go suite with paired positive and
negative cases. Published Go results for CodeQL, Joern, ARGOT and YASA use it
([ACM, doi 10.1145/3849705](https://doi.org/10.1145/3849705);
[YASA, arXiv 2601.17390](https://arxiv.org/abs/2601.17390)). The case counts in
those papers differ from the repository's, so every DataFlowBench claim names
the pinned upstream commit below, not a paper's count.

This document is the design and the import contract. It establishes the
imported inputs, their English metadata and the scoring rules. It publishes
no analyzer result.

## What it is, and what it is not

`xast-v1` is a **separate external population** with its own denominators. It
is not part of the cross-language kernel and never changes it:

- No xAST file is a `case.json`. Nothing under `populations/xast-v1/` is in
  the canonical corpus loader's roots (`cases/`,
  `populations/swift-opaque-v3`, `populations/precision-gaps-v1`), so
  `cargo run -- validate`, every kernel denominator, every named population
  and every freeze stay byte-for-byte as they were. A Rust test guards this.
- xAST results are never pooled with kernel results, with another language's
  xAST results, or across xAST categories into one accuracy number.
- Where an xAST category asks the same question as one of our 35 kernel
  templates, [`kernel-mapping.json`](../populations/xast-v1/kernel-mapping.json)
  records that as metadata only. The mapping is never a scoring join.
  Categories with no kernel counterpart are listed as candidate new kernels.
  Such a kernel would have to be authored for all 14 languages under the
  normal kernel process. It is not a Go-only addition.

## Upstream pin

| Field | Value |
| --- | --- |
| Repository | `https://github.com/alipay/ant-application-security-testing-benchmark` |
| Commit | `d825758202b89066f48f4ff87d4d3539b944f513` (2026-05-21) |
| License | Apache-2.0, kept verbatim at `populations/xast-v1/LICENSE`, with attribution in `populations/xast-v1/NOTICE` |
| Imported language | Go (`sast-go/cases/`) |

The upstream tree is vendored byte for byte under
`populations/xast-v1/go/cases/`. That includes the Go sources, `go.mod`
files and `config.json` scene files. The manifest binds every file by
SHA-256. A change upstream is a new population identity (`xast-v2`), never an
in-place refresh.

## Layout

```text
populations/xast-v1/
  LICENSE                 upstream Apache-2.0 text, verbatim
  NOTICE                  attribution and a list of what DataFlowBench added
  translations.json       zh -> en glossary for evaluation items and scene notes
  kernel-mapping.json     xAST category -> DataFlowBench template (metadata only)
  go/
    manifest.json         cases, scenes, digests, English metadata, corrections
    cases/...             verbatim copy of upstream sast-go/cases/
adapters/bifrost/xast/
  README.md               the __taint_src / __taint_sink convention
  xast-go.rqlp.in         policy template, rendered per case from the manifest
scripts/xast.py           import / check / score / bifrost-policy
scripts/test-xast.py      regressions, run in CI
```

Java, JavaScript, Python 2/3 and PHP follow the same shape: one
`populations/xast-v1/<language>/` directory and manifest each, a shared
glossary and mapping, and one policy per language. Each language is its own
population and is never pooled with Go.

## Case unit and ground truth

A case is one upstream directory named `<stem>_<NNN>_<T|F>`, with every file
under it. Most cases are a single `main` package. Cross-file, cross-directory
and cross-module cases carry several files and `go.mod` files. Taint enters
through a parameter named `__taint_src`. It reaches a local function
`__taint_sink` that runs `exec.Command("sh", "-c", ...)`.

**Polarity comes from the `_T`/`_F` suffix.** At this pin, 26 case headers
contradict their suffix (`real case = true` on an `_F` case, or the
reverse). The scene files agree with the suffix: apart from the two
corrected scenes below, the `!` negation sits on `_F` cases. Each of the 26
case bodies was read at import, and each one matches its suffix. Examples:
`alias_002_T` writes taint through an alias and reads it back, and the
`interface_class_*_F` negatives call the method that returns a constant. The
manifest keeps the header value and flags `header_conflicts_with_suffix`. The
header never decides the label.

### Endpoints

Upstream does not apply its own names uniformly. The importer records the
exact endpoints of each case under `endpoints`, and adapters use those, not
the names:

- 44 cases name the sink `taint_sink` or `___taint_sink`.
- Entry functions are not always named after the case. For example,
  `subclass/field_write_001_T` is entered through `subclass_field_write_005_T`.
  The entry is the function that `main` or `init` calls and that declares the
  source formal.
- Four cross-directory cases (`cross_directory_021_T` to `024_F`) start
  from a package-level variable, not a parameter. In `cross_directory_022_F`
  the variable is still named `__taint_src` but holds a clean literal. The
  negative label therefore rests on the value, not on the absence of a flow.
  These four are marked `package-variable`, and the Bifrost adapter reports
  them as `unsupported`.

## Scenes and scoring

Upstream `config.json` files group cases into scenes, for example
`alias_002_T && !alias_001_F`. A scene passes only if every positive atom is
reported and every negated atom stays silent.

- **Unit of the headline score: the scene.** At this pin 239 of 241 scenes
  are exactly one positive and one negative, so the scene score is a paired
  score by construction. It is read against a blind baseline of 0, not 50%:
  an analyzer that always answers the same way fails every paired scene.
- **Per class, never pooled.** Each category also reports its true-positive
  rate over `_T` cases and its false-positive rate over `_F` cases as
  separate columns. There is no pooled case accuracy and no micro-average
  across categories. Category rollups are macro-averages over leaf
  categories.
- **Coverage outcomes stay coverage.** If any atom is `unsupported`,
  `inconclusive` or `runner-error`, the scene is `incomplete`. It neither
  passes nor fails, as in the [scoring contract](scoring.md).

### Balance

| Level | Positives | Negatives | Handling |
| --- | ---: | ---: | --- |
| All Go cases | 238 | 242 | Per-class rates only; never pooled |
| Paired scenes (1 T : 1 F) | 239 | 239 | Headline; balanced by construction |
| Negative-only scenes (0 T : 2 F) | 0 | 4 | Two scenes, reported in their own row and excluded from the paired headline |

The imbalance reported elsewhere (for example 121 `_001_T` against 18
`_001_F`) comes from numbering, not from the population. Upstream numbers a
pair `001_T` + `002_F` in one category and `001_F` + `002_T` in another. Per
leaf category, only three categories have unequal case counts. All three are
reported per class:

| Category | T | F | Cause |
| --- | ---: | ---: | --- |
| `accuracy/field_sensitive/one_dimensional_collection/numeric_index_state_no_solver` | 7 | 8 | `map_field_sensitive_001_T` is the positive in two scenes |
| `accuracy/object_sensitive/collection` | 8 | 7 | `map_obj_sensitive_003_F` is the negative in two scenes |
| `accuracy/path_sensitive/loop_conditional_stmt/no_solver` | 2 | 6 | the two negative-only scenes |

### Upstream defects corrected at import

The manifest keeps each upstream value and records each correction next to
it:

- 26 header labels that contradict the suffix: the suffix wins (see above).
- 2 scenes with inverted polarity: `!argument_passing_reference_007_T &&
  argument_passing_reference_008_F` and `!assert_statement_001_T &&
  assert_statement_002_F`. The case bodies match their suffixes, so the
  normalized scene negates the `_F` atom.
- 1 empty `config.json` (`asynchronous_tracing/second_order`), which holds no
  cases and defines no scene.

## Model profile and adapters

The suite fixes its own source and sink by convention. That makes it a
`benchmark-controlled` population: each adapter declares exactly
`__taint_src` (formal parameter) and `__taint_sink` (argument 0), and no
other model. Tool-native results, where a tool flags `exec.Command` itself,
are a separate profile and are never mixed in. The Bifrost policy roots each
case function that declares a `__taint_src` formal as an entry point.

## Validation

`python3 -B scripts/xast.py check --language go` rebuilds the manifest from
the vendored bytes, compares it byte for byte with the committed one, and
prints the counts per class and per category. CI runs it together with
`scripts/test-xast.py`. Passing `--upstream <checkout>` also compares every
vendored byte with a checkout at the pinned commit. At import this check
reported:

```text
cases: 238 positive, 242 negative
scenes: 239 paired (members 239 T / 239 F), 2 negative-only, 0 other
header labels contradicting the suffix: 26
corrected scenes: 2
convention deviations: {'package-variable-source': 4, 'sink-name': 44, 'source-formal-name': 2}
empty config files: ['completeness/single_app_tracing/asynchronous_tracing/second_order/config.json']
```

| Dimension | T | F | Paired scenes | Negative-only scenes |
| --- | ---: | ---: | ---: | ---: |
| `accuracy/context_sensitive` | 14 | 14 | 14 | 0 |
| `accuracy/field_sensitive` | 16 | 17 | 17 | 0 |
| `accuracy/flow_sensitive` | 5 | 5 | 5 | 0 |
| `accuracy/object_sensitive` | 20 | 19 | 20 | 0 |
| `accuracy/path_sensitive` | 13 | 17 | 13 | 2 |
| `completeness/dynamic_tracing` | 1 | 1 | 1 | 0 |
| `completeness/single_app_tracing` | 169 | 169 | 169 | 0 |

The 56 leaf-category rows are in `summary.by_category` of the manifest.
Upstream has 480 case directories at this pin, not the 482 cited in some
summaries of the suite, which most likely counted files. The pinned tree is
authoritative.

## Metadata translation

Upstream metadata is Chinese. `translations.json` is a reviewed glossary for
every evaluation-item path segment, every scene introduction and every scene
label at the pin. A numbered label such as `结构体2` reuses the entry for its
base text.
The importer fails on any string it cannot translate. The manifest stores the
original and the English side by side.

The translations are a derivative of Apache-2.0 material. They are
distributed under Apache-2.0 with the vendored cases, not under CC0.

# Scorecard `joern-javascript-native-taint-taint-tool-native`

Adapter `joern-javascript-native`: `joern` `4.0.699` (build `joern-cli:4.0.699 — 4.0.699 DefaultSemantics only`, adapter version `0.1.0`, configuration `83387ff5caf769ac981972ff2a32b1838253f1002eb0785cc153aac424b93834`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/joern-javascript-native.json` (`sha256:2a8390c2ea7bc5d6ade3f1a8fd9957bed5a370fcfceb0b1a3a3f8fe08c23174d`, normalized `sha256:2a8390c2ea7bc5d6ade3f1a8fd9957bed5a370fcfceb0b1a3a3f8fe08c23174d`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `javascript`, tier `modeling`

Outcome coverage: `reached` 0, `not-reached` 0, `inconclusive` 0, `unsupported` 12, `runner-error` 0, total 12. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 0 | 0 | 0 | 0 | 0 | 4 | 0 | n/a | n/a |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 0 | 2 | 0 | n/a | n/a |
| `local-flow` | 0 | 0 | 0 | 0 | 0 | 12 | 0 | n/a | n/a |
| `sanitizer` | 0 | 0 | 0 | 0 | 0 | 2 | 0 | n/a | n/a |

Macro-average over semantic dimensions: TPR n/a, FPR n/a. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-entrypoint-negative-unsupported.json` | `2d99d9ec9fa7b90de512fe3e8928c7cbf38b26b088fe4b2072e577a90b3e12e4` |
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-entrypoint-positive-unsupported.json` | `f6280f21f4e4e020443b07dbc11c12b80af40bdc9d89915eaf4e17d57288b79f` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-persistence-negative-unsupported.json` | `d1c27788408f2cba3494191b0b809cb2bebda14f4f191f1c2d5e9c4de5d039a1` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-persistence-positive-unsupported.json` | `cdb8dec39e1efb64e9f0fc1d43e008eeaa04fee851651c2f0fc05e4341533f2f` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-propagator-negative-unsupported.json` | `1bd4e526e4e260cf2a98124991f38fc5e1cbb21cec35efb44bb83d6958cdcb96` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-propagator-positive-unsupported.json` | `cfc56dfc13fd96ea5f746488fb37b429d28e6932349f160720d6edad325c66d7` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-sanitizer-negative-unsupported.json` | `538aa2350040274afe14a7f59cb015ec400be5ee8b5c787040a1288048fea46c` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-sanitizer-positive-unsupported.json` | `c34052cdc3dd386edd8b8ed04029285a77d906a5a8575d2566f001e9a72e34de` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-source-sink-negative-unsupported.json` | `ef5c225c6d7cce09bbdd42cd3744017786f755f49e08f0706e6904ce29993656` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-source-sink-positive-unsupported.json` | `b6ccec9857308087da168f2d10f60b8dfefec1c0010885c9f50e19cc5dfd2bec` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-summary-negative-unsupported.json` | `1be0ca4bbd94dbc3aeec2432bcc30f2d9a5c4db1883ae30e9f3adc4077b56296` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-summary-positive-unsupported.json` | `37278210b7ea8e31c20c44758dd2431f1cf802484c8729f8796ceee2d655fde5` |

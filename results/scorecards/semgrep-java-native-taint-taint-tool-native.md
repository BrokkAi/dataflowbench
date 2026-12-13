# Scorecard `semgrep-java-native-taint-taint-tool-native`

Adapter `semgrep-java-native`: `semgrep` `1.188.0` (build `semgrep-oss:1.188.0 — 1.188.0 over the pinned snapshot vendored from https://github.com/semgrep/semgrep-rules into adapters/semgrep/native/v0.9.2/java`, adapter version `0.1.0`, configuration `e75443b1c913eac7541b0a5e91c5203199b0ed62d7ee74097e303167f822bff3`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/semgrep-java-native.json` (`sha256:3d1290306af9e0f335d6a52235c819f54175ebdc55acddf35c92523d045feb8e`, normalized `sha256:3d1290306af9e0f335d6a52235c819f54175ebdc55acddf35c92523d045feb8e`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `java`, tier `modeling`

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
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-entrypoint-negative-unsupported.json` | `a08996f0b4e04990bc5ce27e900b04cfa817098755d8695b7ce6cf3c1faa4db0` |
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-entrypoint-positive-unsupported.json` | `f064eb0418c1f94d31b899aad6d364c7b92a78427d3a30f5bb9a11bfa14f63ca` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-persistence-negative-unsupported.json` | `da1c214a2f3b35d419ceb3d38f4178da5f00425892bf0da105a86eb47b792d02` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-persistence-positive-unsupported.json` | `6c80288337e4a570a809fe2a0c5a710b0b637682825e9475d3b706dfe3bdbf69` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-propagator-negative-unsupported.json` | `259de620f499ddd355658ef51245603f4ba6fac554c0ef3c7c24a6a94efb753b` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-propagator-positive-unsupported.json` | `1a462c56d83be8896aa6ec26a287f69e76aff9177cf6eba6190856342b07098a` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-sanitizer-negative-unsupported.json` | `1140fe281075a09cff32a9a86741d115d1e300e91fd2f5b14716e2d8c49415f9` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-sanitizer-positive-unsupported.json` | `68ce594456e1b0af1f942c497d05209fafa54956600fe6b4a2405f6b0b1b42ed` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-source-sink-negative-unsupported.json` | `331293622357a42472d5ecfb9692eb8698dc5af907a948eb5f9efb91d7bbd29c` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-source-sink-positive-unsupported.json` | `e187470e34b38346d547e8d661aa568e2130dba7024b10f0f181e534eec72c60` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-summary-negative-unsupported.json` | `88cbd237f60005ef6362f2ede3ee9a407170c03d751b8151d6781c266299a871` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-summary-positive-unsupported.json` | `7eb3385cf617d6626e64e7ef286421ce0687dab89fbd26768a83dc6743af5e33` |

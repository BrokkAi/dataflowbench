# Scorecard `codeql-swift-native-taint-taint-tool-native`

Adapter `codeql-swift-native`: `codeql` `2.27.6` (build `codeql:94ad80683a0316b5828a349df81edfda8805d15a;swift-extractor:4a0f77d2cf0398451c3036a94ba80b1a3cebed8a5597fbcc2ebf94b9ae7e2080;schema:a976c843fdba75eb23400266f7b95bba21712fa199b2b7725a48a4ace5793c89;packs:fb47dc786441189213937dae9638efe8b0878e04e0be56c3d349ce03d6ceb4bc`, adapter version `swift-normal-v0100`, configuration `addea773f10ec672e7c51f7491bdb7de04cae260a909b379589da639340ccdd6`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/codeql-swift-native.json` (`sha256:ec8c16050e38d4b3515f406445449625e6c9f4a338e250f62ce9cd388ecd24d7`, normalized `sha256:ec8c16050e38d4b3515f406445449625e6c9f4a338e250f62ce9cd388ecd24d7`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `swift`, tier `modeling`

Outcome coverage: `reached` 0, `not-reached` 0, `inconclusive` 12, `unsupported` 0, `runner-error` 0, total 12. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 0 | 0 | 0 | 0 | 4 | 0 | 0 | n/a | n/a |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 2 | 0 | 0 | n/a | n/a |
| `local-flow` | 0 | 0 | 0 | 0 | 12 | 0 | 0 | n/a | n/a |
| `sanitizer` | 0 | 0 | 0 | 0 | 2 | 0 | 0 | n/a | n/a |

Macro-average over semantic dimensions: TPR n/a, FPR n/a. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 12 `inconclusive` outcome(s), produced by `codeql`. Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-native-entrypoint` | `dfb-taint-swift-native-entrypoint-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-entrypoint-negative/raw.json` | `0fdc8d0afdf40bf4039bdc8dc5eeb8c4f87d5f57f478badc6236830d970309a2` |
| `dfb-template-native-entrypoint` | `dfb-taint-swift-native-entrypoint-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-entrypoint-positive/raw.json` | `18ad9b2780bb8fe19ddec44a497865808876df770d1b77d76e03aa7131bb351c` |
| `dfb-template-native-persistence` | `dfb-taint-swift-native-persistence-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-persistence-negative/raw.json` | `5e49f03967a88c2a4a9ebb0212f1ccf0dfacfc8ed2bc42f99190349f6b3729b1` |
| `dfb-template-native-persistence` | `dfb-taint-swift-native-persistence-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-persistence-positive/raw.json` | `8d6584eee394140e411d04feb429c7c55237dacf817b5e175bf81fab578e4bac` |
| `dfb-template-native-propagator` | `dfb-taint-swift-native-propagator-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-propagator-negative/raw.json` | `c4a9afa887f98e7c74bae1e912f5b25869659fb327b1846550b21d469cb97a7d` |
| `dfb-template-native-propagator` | `dfb-taint-swift-native-propagator-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-propagator-positive/raw.json` | `0d2ba23384dc0c44f3b18ff00b471e6990118139855840815cd52a9e4a50cfc7` |
| `dfb-template-native-sanitizer` | `dfb-taint-swift-native-sanitizer-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-sanitizer-negative/raw.json` | `7ca74f045ad2832140901f3b2147051eb4098b78e575022bdd781a71e6072b20` |
| `dfb-template-native-sanitizer` | `dfb-taint-swift-native-sanitizer-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-sanitizer-positive/raw.json` | `7dadd3ec320ca1e968c2f208398dd3e8663f2e98cb296ae68d5fa9605576b344` |
| `dfb-template-native-source-sink` | `dfb-taint-swift-native-source-sink-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-source-sink-negative/raw.json` | `6c2d701da7929e064b0b1f1c33c2522aea16ced52fa79200ab960f090665a60f` |
| `dfb-template-native-source-sink` | `dfb-taint-swift-native-source-sink-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-source-sink-positive/raw.json` | `5810afe1e18d42f412ab634b0465811800c0df11ae1e2dbc414a3dd514ca1729` |
| `dfb-template-native-summary` | `dfb-taint-swift-native-summary-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-summary-negative/raw.json` | `c581f55175724bc3389a560ea91e525db5b11077d7bedd5db6b19df718e9b6d0` |
| `dfb-template-native-summary` | `dfb-taint-swift-native-summary-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-native-summary-positive/raw.json` | `836d8c96b7578b082e8c259f3775af6297cd0968dbda444c9120c2a6ad7bd6a2` |

# Scorecard `joern-swift-native-taint-taint-tool-native`

Adapter `joern-swift-native`: `joern` `4.0.720` (build `joern-cli:4.0.720;engine:a6518fdc6e0bbc525004d84411ac061bb0a321ac2c7f8131b521cd1942b2d98e;frontend:a9a0303209f14c87f47b1ca0effa95b0e34a1013b3208ec945e59f07248119bb`, adapter version `joern-normal-v0101`, configuration `8d00959fee08e91d559a67ce32b17177e18854fdcd49b079344e58af48029d15`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/joern-swift-native.json` (`sha256:7c4aeba768f48f4a9c352876484a913cd0b74cc91026bee5e855b85c28370dcb`, normalized `sha256:7c4aeba768f48f4a9c352876484a913cd0b74cc91026bee5e855b85c28370dcb`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `swift`, tier `modeling`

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
| `dfb-template-native-entrypoint` | `dfb-taint-swift-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-entrypoint-negative/raw.json` | `57352e1d2c4d74dce90ccd811167e9996514bac581f2b1aad1bf2b9b94729e9f` |
| `dfb-template-native-entrypoint` | `dfb-taint-swift-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-entrypoint-positive/raw.json` | `fcf0e4493bb67aee783224e6a0d3492a254b69cee03cc4b4cb1a4b5b078d2f7e` |
| `dfb-template-native-persistence` | `dfb-taint-swift-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-persistence-negative/raw.json` | `fa3b67ca59a9cd254d9e868aa4f2df7617a407c0b3c8776c7f73af4c3f242cb1` |
| `dfb-template-native-persistence` | `dfb-taint-swift-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-persistence-positive/raw.json` | `871090bf0b4adec8a12f3c7de9866f9dae104723cc3668d9b00b5a1b8491cb09` |
| `dfb-template-native-propagator` | `dfb-taint-swift-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-propagator-negative/raw.json` | `a062dd3a32412c5b491c9a206460285fc606a470d6c94559a53b1bd96e568151` |
| `dfb-template-native-propagator` | `dfb-taint-swift-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-propagator-positive/raw.json` | `e01a6def5704b312e35dd34f70ba94e93966bef63fc2f477667e798eed2ad97c` |
| `dfb-template-native-sanitizer` | `dfb-taint-swift-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-sanitizer-negative/raw.json` | `2a7f883b71ea09b7fd7bdc0bb3744b40a627a0bb6eb9b4608335fbe07ef8e809` |
| `dfb-template-native-sanitizer` | `dfb-taint-swift-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-sanitizer-positive/raw.json` | `7fdf76ac9b76941342e76727da5c5d4b40700e6ad1bd771a15fc6cebd55caf70` |
| `dfb-template-native-source-sink` | `dfb-taint-swift-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-source-sink-negative/raw.json` | `2616a94388392e9111f2e53507fa45c7a4a89a052b8e2aa121f5ba72b52b1032` |
| `dfb-template-native-source-sink` | `dfb-taint-swift-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-source-sink-positive/raw.json` | `d3e8467fde413566f42a7620f644495d26b630b7e75c7fa0bcbe22c27666f0f7` |
| `dfb-template-native-summary` | `dfb-taint-swift-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-summary-negative/raw.json` | `6f7260f4627f5333730367a622bd6f48419a3014aaf3782629c5c930359ab3dd` |
| `dfb-template-native-summary` | `dfb-taint-swift-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-native-summary-positive/raw.json` | `bab1e25ef68a75b415a74bed5aa12f09fa0b3c103d1313c76e1801202cdc9c25` |

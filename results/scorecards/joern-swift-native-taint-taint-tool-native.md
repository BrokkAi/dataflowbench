# Scorecard `joern-swift-native-taint-taint-tool-native`

Adapter `joern-swift-native`: `joern` `4.0.699` (build `joern-cli:4.0.699;engine:1204437f8f115e919c4776108e4df0db97e359683b15325adc62cbbc30fd5254;frontend:f8cf5be6fdbff08cd1f34f05057bedd33f012ac7d2484a8b3f4f0d688cc56bde`, adapter version `joern-normal-v0100`, configuration `55811dfb618896846b38f29ba3792942ef37d09045e5384dd45e64478b5ce39b`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/joern-swift-native.json` (`sha256:61775643045cebf05ec332aa300913299691b2c5d001a3c2673373be2c8d3b32`, normalized `sha256:61775643045cebf05ec332aa300913299691b2c5d001a3c2673373be2c8d3b32`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-swift-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-entrypoint-negative/raw.json` | `8fa95c18e68cf91aee730ef79cb791af9f4b88a21e758cdd678150ecd79bac5c` |
| `dfb-template-native-entrypoint` | `dfb-taint-swift-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-entrypoint-positive/raw.json` | `75cdd5b6ee6fae36dad5bf24d23002ee673b2da4afa027eb46d83bdae5433ffb` |
| `dfb-template-native-persistence` | `dfb-taint-swift-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-persistence-negative/raw.json` | `5abb890c6694223ac98b71547dab325399359a747d89131923eb3b7d1b90172b` |
| `dfb-template-native-persistence` | `dfb-taint-swift-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-persistence-positive/raw.json` | `c125a2ae560a9a3b78b57c24bdfc2e08ba26c73447c2b7dd11d8d91d83c3792f` |
| `dfb-template-native-propagator` | `dfb-taint-swift-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-propagator-negative/raw.json` | `5408708f62e54f04d3e82cb8e78a62de1bf5df6294677792175194398813cffc` |
| `dfb-template-native-propagator` | `dfb-taint-swift-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-propagator-positive/raw.json` | `d45114d1ca907528bd514d59cca670b8e39330957babd5b686759d90566aeef3` |
| `dfb-template-native-sanitizer` | `dfb-taint-swift-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-sanitizer-negative/raw.json` | `858ac9aaa6dfbb9fb969ecb187ff30cfb124af2749784b6e594522a3c29340df` |
| `dfb-template-native-sanitizer` | `dfb-taint-swift-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-sanitizer-positive/raw.json` | `fb9fad01530111258f15c59da027c05998079fb2a2402deebcb703c9c7d06b08` |
| `dfb-template-native-source-sink` | `dfb-taint-swift-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-source-sink-negative/raw.json` | `baf5fd62e41f9a779354224c76177d197b9b6c9fdb8f893ec78ff4d0a06a8f42` |
| `dfb-template-native-source-sink` | `dfb-taint-swift-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-source-sink-positive/raw.json` | `322dd97250dbd684740ff7d5565c19447044a66f927e80c8858a80aa0955f53e` |
| `dfb-template-native-summary` | `dfb-taint-swift-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-summary-negative/raw.json` | `595a6fe38826dde16a2e04397c6b95e0286b061b1eebdc0ab66448d0bc331c05` |
| `dfb-template-native-summary` | `dfb-taint-swift-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-native-summary-positive/raw.json` | `a7a4f2dec84cb833342aeebca2690e080422e69c843ce8f98a1380508930b897` |

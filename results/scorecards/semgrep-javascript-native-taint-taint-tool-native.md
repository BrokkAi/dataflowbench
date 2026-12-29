# Scorecard `semgrep-javascript-native-taint-taint-tool-native`

Adapter `semgrep-javascript-native`: `semgrep` `1.190.0` (build `semgrep-oss:1.190.0 — 1.190.0 over the pinned snapshot vendored from https://github.com/semgrep/semgrep-rules into adapters/semgrep/native/v0.10.1/javascript`, adapter version `0.1.0`, configuration `86bad15343fdd55867c5fbe0f272f014875116612356258cf09d2fd4f433a9f6`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/semgrep-javascript-native.json` (`sha256:3133781ae367d8aa60757f89e0ae6f3fe12d80c3ac6e74b14fa8dae5e18550ac`, normalized `sha256:3133781ae367d8aa60757f89e0ae6f3fe12d80c3ac6e74b14fa8dae5e18550ac`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-entrypoint-negative-unsupported.json` | `c94cfc7b235e50ad88c84b2fb267964683049c0e9873e6b938cb1324ec55dd5a` |
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-entrypoint-positive-unsupported.json` | `4112a3ae7e4137be9c2f62dd4925b8e0b49ab7f23fafa62fa12dac14659f61bc` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-persistence-negative-unsupported.json` | `c601f3fa88c88bc4221fa5a7df9843ee1492d021abd00e0d511083307e75e3fd` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-persistence-positive-unsupported.json` | `9b20fb2c56a76893f299ee9fa96a2dc0a58a673f94e373086dad760e860f9df0` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-propagator-negative-unsupported.json` | `9548ddc4ccf454e6f48b1be87f4cba2f173ff13d23cb55d4e767516662713c35` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-propagator-positive-unsupported.json` | `fee7db1fa4182e650e42077cac18fc56a70100ce2305151adc809c803e39d13c` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-sanitizer-negative-unsupported.json` | `61a18b06361085d420cc48ee53d28c5890ee5bff52701ed509bb17da471bdb2f` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-sanitizer-positive-unsupported.json` | `452aa253db599786907c19d2526294c3f4ee73431929d6884d0009e0ef467024` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-source-sink-negative-unsupported.json` | `c1e6440d1a2027fff38e7b52a2c22f4b48567b8857a9a665a3d745eedcc2c973` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-source-sink-positive-unsupported.json` | `26d7cf010c3495d9986af9c9af9583158fb452254055d2e804db59bb4e69df7a` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-summary-negative-unsupported.json` | `c55430ba1766391bee70644e372b59af00f7806f9e8ab5e0ee686e3f597875da` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-summary-positive-unsupported.json` | `c753b927608c12f6840aa2541b33716962d43dafe9ca04248aa8ee7982cd35c5` |

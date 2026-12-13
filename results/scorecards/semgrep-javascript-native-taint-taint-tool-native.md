# Scorecard `semgrep-javascript-native-taint-taint-tool-native`

Adapter `semgrep-javascript-native`: `semgrep` `1.188.0` (build `semgrep-oss:1.188.0 — 1.188.0 over the pinned snapshot vendored from https://github.com/semgrep/semgrep-rules into adapters/semgrep/native/v0.9.2/javascript`, adapter version `0.1.0`, configuration `fc52c87964cbd1598fb6eb07e0939faf5878f0184cb6096b7846d442cdef72be`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/semgrep-javascript-native.json` (`sha256:8708be9e45b5f9f17d3b68f7243cc9adf1b0022b66bee917ccf9c0e910a9d1fe`, normalized `sha256:8708be9e45b5f9f17d3b68f7243cc9adf1b0022b66bee917ccf9c0e910a9d1fe`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-entrypoint-negative-unsupported.json` | `97089a1128f93f6b79a0503790ed64cd510c6154aaf1b6698d878c1127a14701` |
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-entrypoint-positive-unsupported.json` | `b0eb5d59cdf4514fc893da5c5f0c2558e3889e0d6f932950eba16ca8f59a0068` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-persistence-negative-unsupported.json` | `423588c2c4e7d6e2588fc45abbdd218a98cea23ef86bca50e360b428ee235d46` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-persistence-positive-unsupported.json` | `d91345617ad305c68a42ee2690bb4d4310b8c388f6aa096a8ece588ef2b00050` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-propagator-negative-unsupported.json` | `cd5cbc4f5694fedee5a24ad596cb2fe4c0a97aa422486ffda9207dacb14f5061` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-propagator-positive-unsupported.json` | `1527c475ae15c184548bc29a85c0ddc1ab90b27515c7021bcad18335f340c074` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-sanitizer-negative-unsupported.json` | `1791f1a745981bd08d54cf4914b40acb18659377c6a13250ef6b72838a8a2c04` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-sanitizer-positive-unsupported.json` | `29dd5941029bea1e23ec919d95e1c6fe58366869ec19396fb9e0ba7608a5c358` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-source-sink-negative-unsupported.json` | `30ae08b8b6f3a79fa5eefa875b457ef5163ec011d259cf0dae088997cd6903db` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-source-sink-positive-unsupported.json` | `1e622f1842667e3ecf53865584382e8b8cf486642ad001842db71d2231c0c4da` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-summary-negative-unsupported.json` | `375973fba7e59c2cf416f530dc4487cac2de819df1e6ca68b1b71040f2f0ed09` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-javascript-native/dfb-taint-javascript-native-summary-positive-unsupported.json` | `f5871ba68a3a81330f5f636a466cf2f37a5c40fcfe0bab66beeb782d10847a9d` |

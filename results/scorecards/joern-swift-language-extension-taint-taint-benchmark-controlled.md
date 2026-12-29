# Scorecard `joern-swift-language-extension-taint-taint-benchmark-controlled`

Adapter `joern-swift-language-extension`: `joern` `4.0.720` (build `joern-cli:4.0.720;engine:a6518fdc6e0bbc525004d84411ac061bb0a321ac2c7f8131b521cd1942b2d98e;frontend:a9a0303209f14c87f47b1ca0effa95b0e34a1013b3208ec945e59f07248119bb`, adapter version `joern-normal-v0101`, configuration `8d00959fee08e91d559a67ce32b17177e18854fdcd49b079344e58af48029d15`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/joern-swift-language-extension.json` (`sha256:01948c7479f9696a58921d65ffa7d6a890a142aced1e5ec7b28c032e1d268ce0`, normalized `sha256:01948c7479f9696a58921d65ffa7d6a890a142aced1e5ec7b28c032e1d268ce0`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `swift`, tier `language-extension`

Outcome coverage: `reached` 0, `not-reached` 0, `inconclusive` 2, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 2 | 0 | 0 | n/a | n/a |
| `interprocedural-flow` | 0 | 0 | 0 | 0 | 2 | 0 | 0 | n/a | n/a |

Macro-average over semantic dimensions: TPR n/a, FPR n/a. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 2 `inconclusive` outcome(s), produced by `joern`. Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-result-error-propagation` | `dfb-taint-swift-result-error-propagation-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-result-error-propagation-negative/raw.json` | `db7e74bad5a890be86e2639decc4811185016efd106e737da1010a2af842d47b` |
| `dfb-template-result-error-propagation` | `dfb-taint-swift-result-error-propagation-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-result-error-propagation-positive/raw.json` | `9cb7460f271bc64f9d739deff8dc145fcd5df02ee5686b35bf6717f66ac9018a` |

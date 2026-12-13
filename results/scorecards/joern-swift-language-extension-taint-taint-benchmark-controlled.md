# Scorecard `joern-swift-language-extension-taint-taint-benchmark-controlled`

Adapter `joern-swift-language-extension`: `joern` `4.0.699` (build `joern-cli:4.0.699;engine:1204437f8f115e919c4776108e4df0db97e359683b15325adc62cbbc30fd5254;frontend:f8cf5be6fdbff08cd1f34f05057bedd33f012ac7d2484a8b3f4f0d688cc56bde`, adapter version `joern-normal-v0100`, configuration `55811dfb618896846b38f29ba3792942ef37d09045e5384dd45e64478b5ce39b`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/joern-swift-language-extension.json` (`sha256:45ade09217b9a7eb1e791462f834ccd175950af22cd94da365b91908c9a73d8d`, normalized `sha256:45ade09217b9a7eb1e791462f834ccd175950af22cd94da365b91908c9a73d8d`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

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
| `dfb-template-result-error-propagation` | `dfb-taint-swift-result-error-propagation-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-result-error-propagation-negative/raw.json` | `07de3d9efd8cd0f2db5467630c6f66045615fcb10ad7aa2f21062464433ea371` |
| `dfb-template-result-error-propagation` | `dfb-taint-swift-result-error-propagation-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-result-error-propagation-positive/raw.json` | `86c650262b6daa2db4b32c1a967b716a253d8c291f00f429167c2bbf8f599eac` |

# Scorecard `codeql-swift-language-extension-taint-taint-benchmark-controlled`

Adapter `codeql-swift-language-extension`: `codeql` `2.27.6` (build `codeql:94ad80683a0316b5828a349df81edfda8805d15a;swift-extractor:4a0f77d2cf0398451c3036a94ba80b1a3cebed8a5597fbcc2ebf94b9ae7e2080;schema:a976c843fdba75eb23400266f7b95bba21712fa199b2b7725a48a4ace5793c89;packs:fb47dc786441189213937dae9638efe8b0878e04e0be56c3d349ce03d6ceb4bc`, adapter version `swift-normal-v0100`, configuration `addea773f10ec672e7c51f7491bdb7de04cae260a909b379589da639340ccdd6`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/codeql-swift-language-extension.json` (`sha256:0f80c07389695a06d75ceb54a7310db46341bf5e90dd3de0c5b835f57517aa69`, normalized `sha256:0f80c07389695a06d75ceb54a7310db46341bf5e90dd3de0c5b835f57517aa69`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `swift`, tier `language-extension`

Outcome coverage: `reached` 0, `not-reached` 0, `inconclusive` 2, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 2 | 0 | 0 | n/a | n/a |
| `interprocedural-flow` | 0 | 0 | 0 | 0 | 2 | 0 | 0 | n/a | n/a |

Macro-average over semantic dimensions: TPR n/a, FPR n/a. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 2 `inconclusive` outcome(s), produced by `codeql`. Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-result-error-propagation` | `dfb-taint-swift-result-error-propagation-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-result-error-propagation-negative/raw.json` | `4e790bcec05b1fa40afc2420a020c0c9c09d7df591e275f55636be2272e92611` |
| `dfb-template-result-error-propagation` | `dfb-taint-swift-result-error-propagation-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-result-error-propagation-positive/raw.json` | `b2ea8f3c31f1f8a7e14c44d9549dcf270d25a6a7c936a68b8dd37949578523ca` |

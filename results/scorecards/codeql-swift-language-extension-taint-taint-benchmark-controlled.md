# Scorecard `codeql-swift-language-extension-taint-taint-benchmark-controlled`

Adapter `codeql-swift-language-extension`: `codeql` `2.27.7` (build `codeql:f04a867048320276218e1eb3f1d5c376540de039;swift-extractor:d7e3013fa1d4845275c9fd2bdf65a37d9a5820b36012bf9e896c1e9175d18800;schema:a976c843fdba75eb23400266f7b95bba21712fa199b2b7725a48a4ace5793c89;packs:6d7d3f133fd0a39190a7d4a24dd0f30c71ad051cac7433c6846f48ef76377df2`, adapter version `swift-normal-v0101`, configuration `ec777149d14aec0293d6dd9710998bf20eaa9f606dfe96e3493883b71feaa52f`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/codeql-swift-language-extension.json` (`sha256:acfaa8841374f9ab731b60f0e6bc31626bbb22d67e5f67d49cdb4b98d2ae2a5d`, normalized `sha256:acfaa8841374f9ab731b60f0e6bc31626bbb22d67e5f67d49cdb4b98d2ae2a5d`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-result-error-propagation` | `dfb-taint-swift-result-error-propagation-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-result-error-propagation-negative/raw.json` | `7b32f80b6a34923ca47e89131c0343f1cd1d3c952e273ee17a53a43cabc607aa` |
| `dfb-template-result-error-propagation` | `dfb-taint-swift-result-error-propagation-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-result-error-propagation-positive/raw.json` | `5f034f0da218a873c572ea806db92df50565a503c83cdee4cd28be9391ce5dd5` |

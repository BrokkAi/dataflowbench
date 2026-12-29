# Scorecard `joern-python-modeling-taint-taint-benchmark-controlled`

Adapter `joern-python-modeling`: `joern` `4.0.720` (build `joern-cli:4.0.720`, adapter version `0.1.0`, configuration `f7f9d9d53572b098556aa86d16b3e9a0b3e9c7a4226526090bb03fd61bbf1eb8`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/joern-python-modeling.json` (`sha256:b5b4858f716d9638368024a2d22ac9fc02f35511a1a8a6e9cbdfd3419482b592`, normalized `sha256:b5b4858f716d9638368024a2d22ac9fc02f35511a1a8a6e9cbdfd3419482b592`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `python`, tier `modeling`

Outcome coverage: `reached` 6, `not-reached` 10, `inconclusive` 0, `unsupported` 8, `runner-error` 0, total 24. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 2 | 0 | 0 | 2 | 0 | 4 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 0 | 1 | 0 | 1 | 0 | 2 | 0 | 0.0% | 0.0% |
| `interprocedural-flow` | 0 | 2 | 0 | 2 | 0 | 8 | 0 | 0.0% | 0.0% |
| `local-flow` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0.0% | 0.0% |
| `sanitizer` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 50.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-declared-sink-negative.json` | `fbec6890545412bab9cf885c0ed9c4e7f4dc165d3d3ccfae11e8ad9b2566e10d` |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-declared-sink-positive.json` | `bb01341849d8cd7c59c3ae12091a4a92cec7a7f4a836bf773a6a54f05efb557c` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-declared-source-negative.json` | `eb5ab93292d9ce73709a312500260a239cb67e6a3d96916bfae21e65d98ec7d3` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-declared-source-positive.json` | `7525c9da6c2022f0765ce21ec880c93c5cb39a6d050a16e944fabbd5cb528841` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-entrypoint-parameter-negative.json` | `49e5224a4bfe0e9b63d2687f0fd26fb28282bf2a6173203eae20aa4946193b7b` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-entrypoint-parameter-positive.json` | `5cce25fbcc57f3874ce936ad45a250e20b80f73f773712770a1c4d564f4358d5` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-entrypoint-selectivity-negative.json` | `01b62faabb19a6830216e3b1cb3e34197b38373116b9043332dbc419c56e15a5` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-entrypoint-selectivity-positive.json` | `b8ce63a66ab35d08d98497fff354fccbf15f97713488ec5f74f0681fa4dd01d8` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-opaque-propagator-negative-unsupported.json` | `a70691307a119b42d1a8c2133780b1e0ab73737622cd8d9d619c4e8f509becf2` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-opaque-propagator-positive-unsupported.json` | `5bc7a17b7fc17d2e6b6affff9810b60bf1d52646dde2a9b98cdffe89305784c3` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-propagator-position-negative-unsupported.json` | `3774e918e503d76ca94b1f85298b18ffcec99a2d469545f00761d12a1d948a8a` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-propagator-position-positive-unsupported.json` | `500221d2b44a860e65b775fee7db5f36ae2e14e242c91a5ff4f1eab0b8e9614f` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-sanitizer-kill-negative.json` | `946640a02d0cd142f534cb7658e438a7a153e90eb19481490e2b99bc7507dea2` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-sanitizer-kill-positive.json` | `2fc6796cce838210bd30e0b59605c33b08e7cff00f06e80fb9afe5579cf1b0bd` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-sanitizer-selectivity-negative.json` | `37c330d451636467bd064ca263afd706814e4c56fd632e44c0a57b7f6a32ead2` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-sanitizer-selectivity-positive.json` | `b68f59060d8401f38e392a3540f59c73a42062b64ae507a99960f6720d7bf265` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-store-roundtrip-negative.json` | `1e08172f34c7bcc6566af5cae6fdb672a814391ce29e32112f274d50ae9229e2` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-store-roundtrip-positive.json` | `0120ff2f9cd5d632270447c88fd4768fbd73bb91d7c9a76d8bbc28dce8a2cc7b` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-store-separation-negative.json` | `e9b4e5423e1776c7cb53ca9e5f376f823a5e0bcc871cdd1e7f078ad61e7027ff` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-store-separation-positive.json` | `0c669692181f502a55535ec6ce011998e3998fe7e4ff1128871f417dfb34adac` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-summary-field-negative-unsupported.json` | `8c22ce9cbfebbb9fac218b687f69ae384db0d3bc256624fc2bbffca4926e6952` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-summary-field-positive-unsupported.json` | `563c2b4adaa42d2f5b3c846a849271dd233ad3a7af9226eba2565477a9cdec8e` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-summary-through-negative-unsupported.json` | `8c9d3f9e3e922dc96244fbde61030bbde8a73b92da4231557949de2a233fcac8` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-summary-through-positive-unsupported.json` | `a33e10eaee818b742ca4173c453c4497109400b8f8298692c434228984bd12d9` |

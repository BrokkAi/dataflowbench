# Scorecard `bifrost-python-modeling-taint-taint-benchmark-controlled`

Adapter `bifrost-python-modeling`: `bifrost` `bifrost 0.16.0` (build `e9c1103f2e2af93cd645de4d832b74bd80131016`, adapter version `0.1.0`, configuration `7c35450fc275271a167e8e257eae83e8a58ed870bc92015cde34e4f64cb8b500`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/bifrost-python-modeling.json` (`sha256:6b1298883e19fa20b98801cda730c21fc4bbbdfae1a551e5a476d98765c71222`, normalized `sha256:6b1298883e19fa20b98801cda730c21fc4bbbdfae1a551e5a476d98765c71222`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `python`, tier `modeling`

Outcome coverage: `reached` 4, `not-reached` 3, `inconclusive` 1, `unsupported` 16, `runner-error` 0, total 24. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 0 | 0 | 0 | 0 | 0 | 8 | 0 | n/a | n/a |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 0 | 4 | 0 | n/a | n/a |
| `interprocedural-flow` | 0 | 0 | 0 | 0 | 0 | 12 | 0 | n/a | n/a |
| `local-flow` | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 0 | 0 | 0 | 0 | 0 | 2 | 0 | n/a | n/a |
| `sanitizer` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 1 `inconclusive` outcome(s), produced by `bifrost`. Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-declared-sink-negative.json` | `9611ade120dadf31cfcd9a5ef333ce7648bb39f444db984e0713cba29791eb61` |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-declared-sink-positive.json` | `fcf5794ebfd2d2bf9b305fb4d6309d8fe64ff3a3955393f0057e02ed46317274` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-declared-source-negative.json` | `c9c33bdfceb95138c5612a67abf066b5119d2599df7f677e74a8aa898523e430` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-declared-source-positive.json` | `8eb541b20d638c7320d94b54f54e197de7be60dce100fe76887afd30146fc345` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-entrypoint-parameter-negative-unsupported.json` | `43b51f612a9c60dcc29899c75617d7cd16407918a1cdd35d203350663754730e` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-entrypoint-parameter-positive-unsupported.json` | `f49a74ccd773529f49dded2266db7fdada2b0bd12e21917289b2fb06ac80377a` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-entrypoint-selectivity-negative-unsupported.json` | `37870bf0e5068603ce8cdb6962835be0fedb3bd6077872a2c3d6328d77853b56` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-entrypoint-selectivity-positive-unsupported.json` | `957e9a20db2428f728f83383b74f12d5517874084910c6572706bc492a343238` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-opaque-propagator-negative-unsupported.json` | `9a853c3770e8ea516723baed1cc766d55a25212ffc746a1acd671964dcaf91ab` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-opaque-propagator-positive-unsupported.json` | `55304d01efa0af0877722b152ec3c069dbdd936363346a2887b0aad8a563fe5d` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-propagator-position-negative-unsupported.json` | `91877b905db8ed48b006ef24414d0a7c2f9e2a0b005c4e0897de881f7f79a2d5` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-propagator-position-positive-unsupported.json` | `3ee76e79be0a62f1e304d2392b252f068486fc25567f42d86e1093702c1487e3` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-sanitizer-kill-negative.json` | `9739c59693c8b8217f47d889d1b82a02e5dc42c64c92fbab3ab3b4bfda270b6e` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-sanitizer-kill-positive.json` | `2f4e89c3c019d3efc2cc0cb8065faf14d84223e401f828e52dfba13ddcf87855` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-sanitizer-selectivity-negative.json` | `f3cb37be11485b571628c12ed7d3907bc6365d96cb8c1d1667ec95a7216cc6fd` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-sanitizer-selectivity-positive.json` | `aca10487a85411e2ce30f73584b8aec3813ed228535bf8b0334c45c2d11035ac` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-store-roundtrip-negative-unsupported.json` | `513e4b623d4fa326bbd32dc2ff8830967f19eae5aed43ae6bbcb8f5f1beb9c64` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-store-roundtrip-positive-unsupported.json` | `c84b23291292b5d19f691ec941b5768941a691234e3cfe4868104cb1d91a2664` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-store-separation-negative-unsupported.json` | `316b76d63c145f5c1511f3c9573783f23cfb57c357a1bbc1ca29e4065da43e4d` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-store-separation-positive-unsupported.json` | `4e29a544e21248d4727addc0023c26f3f563b3eedf65e9ab8aa281c4c96eacf7` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-summary-field-negative-unsupported.json` | `5895943f2dc6cc430382db17ddbd462a491834cb41942800c49fe35e1cab9b97` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-summary-field-positive-unsupported.json` | `f309e25c9863c3a3505e55c0053ba9e5e92ca9a0ce8de51b2d8677382e83a996` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-summary-through-negative-unsupported.json` | `b69aed4fb290acc44b087cca982273578a7aafd33f62ece1de08fea2b80124d3` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-summary-through-positive-unsupported.json` | `62c3f4b6669568b9edcd42e1475b052f349f8023c431417b97b3c8e43e29d0e9` |

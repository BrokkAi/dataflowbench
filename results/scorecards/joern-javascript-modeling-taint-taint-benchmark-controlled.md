# Scorecard `joern-javascript-modeling-taint-taint-benchmark-controlled`

Adapter `joern-javascript-modeling`: `joern` `4.0.699` (build `joern-cli:4.0.699`, adapter version `0.1.0`, configuration `44faa326bd6f6b0d37fa963f4342d0e498bc2e617b34709a2a2e6e61aeaf07e6`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/joern-javascript-modeling.json` (`sha256:ee1dcb10e62e7099d04ecf71c904fa20b3d868c1815c47252a48401c964adf1b`, normalized `sha256:ee1dcb10e62e7099d04ecf71c904fa20b3d868c1815c47252a48401c964adf1b`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `javascript`, tier `modeling`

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
| `dfb-template-model-declared-sink` | `dfb-taint-javascript-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-declared-sink-negative.json` | `050a0447e581a80fd75d1172d75a0698d1be5aec9c2904affce2a6665c73e814` |
| `dfb-template-model-declared-sink` | `dfb-taint-javascript-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-declared-sink-positive.json` | `fc08308f686c23977ae45c97122a8e104d09337c9493cc62d02866ff07291207` |
| `dfb-template-model-declared-source` | `dfb-taint-javascript-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-declared-source-negative.json` | `c7207affee1afc726bebef0eae8da1fa38ea4f35f78e956b16696fef2242d4ca` |
| `dfb-template-model-declared-source` | `dfb-taint-javascript-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-declared-source-positive.json` | `1dc1ed940a0148ca3e3599f2aa1803c79440015bf7f61e8567bef469edad4ccd` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-javascript-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-entrypoint-parameter-negative.json` | `d4ec24e4ea401a0f537015afa9c846528ba5abc6bbadfc8d5da0a1fd7cdf7198` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-javascript-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-entrypoint-parameter-positive.json` | `68b7425788c88eac18421ac4d1fbebff519a74fe2c62bacfe31b702efce3897f` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-javascript-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-entrypoint-selectivity-negative.json` | `b4b552cfb5a5a190b8f4ec1825d0f2cd01f5eef39083266253b5137f215879c2` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-javascript-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-entrypoint-selectivity-positive.json` | `d7b7e209397c904c31248dffa133aac4ea763d1aff92ae4c42fbd18beaeb8c0d` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-javascript-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-opaque-propagator-negative-unsupported.json` | `3e6de75ab1b049ebd3fe512a912a0d12adfeab522325d3b85844458c9be6f065` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-javascript-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-opaque-propagator-positive-unsupported.json` | `1bb62a97d3c5241fcfe044a6eafdb48591f1ab2bf7ce70fac21c5bbf5041a7d3` |
| `dfb-template-model-propagator-position` | `dfb-taint-javascript-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-propagator-position-negative-unsupported.json` | `8a60755f731f0a46f16a38e53b1845d0a6ccc620ddff1234e17afdb546c7e4a3` |
| `dfb-template-model-propagator-position` | `dfb-taint-javascript-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-propagator-position-positive-unsupported.json` | `038fcda55d2e7a46da125ff4605fc66b26ef2f1ad9a6f8be1d4cacc70ce5f2c9` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-javascript-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-sanitizer-kill-negative.json` | `940a8c6c41a836fa1eb7a7cb20c23ad6e07b4f1df636699b34734c461ce308d1` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-javascript-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-sanitizer-kill-positive.json` | `e357695d0ce61d51173f199f95b3d17920d949c6a2c231c7e64a68bfcf3cbba8` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-javascript-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-sanitizer-selectivity-negative.json` | `ba5791a5aa0a7d5a29433990d791e677aa02049a301cbb5b229a57a6e85f9d2b` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-javascript-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-sanitizer-selectivity-positive.json` | `7e64148d01ccc9406b7cae82d41c72a6e2138f459048ae1b580544f77b9e02c0` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-javascript-model-store-roundtrip-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-store-roundtrip-negative.json` | `a316cfd21095d51c8bd977b106a989de70101a4c9d8944b0ba076b749f71524c` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-javascript-model-store-roundtrip-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-store-roundtrip-positive.json` | `338fe891011d574f9772dd669a7b7339feb06f1f7c4f3002f56f3fac6db668b4` |
| `dfb-template-model-store-separation` | `dfb-taint-javascript-model-store-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-store-separation-negative.json` | `f98948d757c58d30b7fefe88bb4a88edf3764316927353d0aa16d40613e1a3de` |
| `dfb-template-model-store-separation` | `dfb-taint-javascript-model-store-separation-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-store-separation-positive.json` | `70e9c8809bce87f4986dddd2023568b5c417f38607002d700d2182896bec4c52` |
| `dfb-template-model-summary-field` | `dfb-taint-javascript-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-summary-field-negative-unsupported.json` | `12aa3093adf5dcbcc6b6541ee9305cf39dd9fbcb52f4fcc90a4874b1915c2488` |
| `dfb-template-model-summary-field` | `dfb-taint-javascript-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-summary-field-positive-unsupported.json` | `16e216d5ba2b1e91276dc6f7a2e8d1f7316380ee1eb19b3594d0e0bd8a9b8122` |
| `dfb-template-model-summary-through` | `dfb-taint-javascript-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-summary-through-negative-unsupported.json` | `846838b5cf7a4c6d06c9e2b8e7e9aefe24dfc7db94ade972685655b56fdda0bd` |
| `dfb-template-model-summary-through` | `dfb-taint-javascript-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-summary-through-positive-unsupported.json` | `a6a650aa96ce6f2029643a13072ba9a3ea2cfca97a7d8f175886f66772f44f13` |

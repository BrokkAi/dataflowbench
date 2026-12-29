# Scorecard `bifrost-java-modeling-taint-taint-benchmark-controlled`

Adapter `bifrost-java-modeling`: `bifrost` `bifrost 0.17.4` (build `747382f2fe1d435ecf3aa337b9944b0a904f7c8a`, adapter version `0.1.0`, configuration `f84f51766cf26ce5665df0281d649df8fdb9ec64ab76cde675f790b8c0644ba8`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/bifrost-java-modeling.json` (`sha256:8f915c6d632922b7788502a7232539feee00cd7e112e02d80c7d466a4fc1da2b`, normalized `sha256:8f915c6d632922b7788502a7232539feee00cd7e112e02d80c7d466a4fc1da2b`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `java`, tier `modeling`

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
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-declared-sink-negative.json` | `6c9b74d18d6df8b325e5114ac32f29987c9f225fb1d34a4e22c7b5a854e5361f` |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-declared-sink-positive.json` | `cce26cb2d71eb4467ef8cf07e4aa4b9019afb46a34a5bf5be0d9193ac6ef69e6` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-declared-source-negative.json` | `f5a13e03c8a8fde16fd9414152d3950b9ad065ff0e96e2a113e4e9556be50aa7` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-declared-source-positive.json` | `cfda9a9ec1391fc0de004ac8d0f44ced8466de875fa2bafb3394da230a78cdd9` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-entrypoint-parameter-negative-unsupported.json` | `958242ba313476c5c8ca2dc6c647df1e0388d5d01b8046e73e4455130a6c1921` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-entrypoint-parameter-positive-unsupported.json` | `57178750dcbc8c7edb663f194ef23cd33f1e9ac3a096265bf1723bda12e60bfb` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-entrypoint-selectivity-negative-unsupported.json` | `43d1d90912491df79eb4c9851c1a3c2624514de6015c7773c642760d196c89c1` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-entrypoint-selectivity-positive-unsupported.json` | `f4cd9ededb38defe7c3666542d63922061f7cf66b19c3e217ed46022be4de49d` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-opaque-propagator-negative-unsupported.json` | `f3160d2e1d53b5a73991a8a0f2dfb937312b939d5d87d7b751dbf6053aa16ce0` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-opaque-propagator-positive-unsupported.json` | `f9109046b369c80a6c2a8254ccbb22b1675e93d005005f1b9b01668494e30a4b` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-propagator-position-negative-unsupported.json` | `178d5fb7f586b35abf66ba99926ace7c586181a6bd9d8e7e910c4b38b9965620` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-propagator-position-positive-unsupported.json` | `5fd5149bc90b3600e520d06882dea4e1310acd563fa84e3d198c94754d9fef5d` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-sanitizer-kill-negative.json` | `ecde724db80ba04987411377d587bab2e21991104fd2a62e45ee8b89ef98276d` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-sanitizer-kill-positive.json` | `b85f8eb4c51fc9efbba2aedab4e70c2f95ef15db1df1c88e7f944ea5d6923786` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-sanitizer-selectivity-negative.json` | `75b3f9062358277ab9b6270f5ddae43516b5a71484cb834e66fda4d12c5fd006` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-sanitizer-selectivity-positive.json` | `0415c6eacf4b6be1e117f9ae01c754d8fa395b32ca5e45764abf98b46e271fa7` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-store-roundtrip-negative-unsupported.json` | `09085c5761e93555ac4b1e9ed60cd682558b67ed3c77c1143befd5fa6f781686` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-store-roundtrip-positive-unsupported.json` | `d0f352976999ad8106a4b8504af9707ab1dec10ee59d6e3fc45a6b1e19277dad` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-store-separation-negative-unsupported.json` | `747f8dd38a9ae791887e49144c1d1152293d31063e51520b03c789f627bbb4a3` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-store-separation-positive-unsupported.json` | `6f055d2141da423cb6927eb953f44c119e212354c4941b934ef1d721e8db9551` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-summary-field-negative-unsupported.json` | `3dc9850d7e294872a680f04e4b75d1f2d8483fb8e08568953dfa1099650ddf71` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-summary-field-positive-unsupported.json` | `536e694c0fa06f13cb9825939330a74948c9d46d379261a488831698205edef1` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-summary-through-negative-unsupported.json` | `be41f10f291302b2f8b1c5feff4657b1f5250f2cedd6761b78f957b57ee5fab4` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-summary-through-positive-unsupported.json` | `76b82e09df04aa86fca8a0017d6ba453e38af5b1c01b2c7dfa12ea29be35ee97` |

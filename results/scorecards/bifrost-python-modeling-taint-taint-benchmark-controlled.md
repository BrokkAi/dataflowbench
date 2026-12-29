# Scorecard `bifrost-python-modeling-taint-taint-benchmark-controlled`

Adapter `bifrost-python-modeling`: `bifrost` `bifrost 0.17.4` (build `747382f2fe1d435ecf3aa337b9944b0a904f7c8a`, adapter version `0.1.0`, configuration `7c35450fc275271a167e8e257eae83e8a58ed870bc92015cde34e4f64cb8b500`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/bifrost-python-modeling.json` (`sha256:83e18efe777f798a05fe0bf977078c8734815fde86943b956e427a7b6888763d`, normalized `sha256:83e18efe777f798a05fe0bf977078c8734815fde86943b956e427a7b6888763d`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-declared-sink-negative.json` | `b592d9faf9cd402538b5d400959ba03cef61ed72048af6912517d3fde074321c` |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-declared-sink-positive.json` | `f83e4816e50a9656179bf42599549f8148334fe99e04dd70019e55a27acc872d` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-declared-source-negative.json` | `a0a06b11de50307470b77fa1fe2e379a79f254d7cb9b24a6b8451b449e9b7900` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-declared-source-positive.json` | `3dc1c9b5efaf042954ec57d95318f3d31b0944981631a653050f6380ada9efe5` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-entrypoint-parameter-negative-unsupported.json` | `9680ef66db6f3e73389d5e8f34259d5940e9ef5e9a0ba801e04ec03d2155a65d` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-entrypoint-parameter-positive-unsupported.json` | `9b0133a0f10e4f18cffc6b099057abe2928d7606c9a3fab91a7dbc2021963978` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-entrypoint-selectivity-negative-unsupported.json` | `a9767382a363e02fb50a232e9e21e3eb493b56fcb8c0df6cabc455a5518ec34b` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-entrypoint-selectivity-positive-unsupported.json` | `bfb4de4d364462227816bb9a352aaa103333aaaed00b4a7d30cd0f8cfef362fe` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-opaque-propagator-negative-unsupported.json` | `3a48dc7551681c9d27b194d9348160166cd63e1a3daad1f4eda3d2e3b7a4ecb0` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-opaque-propagator-positive-unsupported.json` | `25464ab8037d7908754b524a2fcb687cbf5117ba0bc25a2c08555c49c5648d50` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-propagator-position-negative-unsupported.json` | `2fcb3494e8fdc07c3a7ad38648f7a795aaca483d2ccd3c6a4dbea710f2ff240e` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-propagator-position-positive-unsupported.json` | `d0e0f6512f07f2ffd2894ec3d7ecc10e4b97a2b43f40846f5adf23f6c2ab6c5a` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-sanitizer-kill-negative.json` | `dd4548aa23bb319f0768c3db93f020193e77dcf76bffebb53467d77abd22d81c` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-sanitizer-kill-positive.json` | `9db97fab31d329d8f93977e126a08fa0d3611a1088d55d53d2678a10504832ff` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-sanitizer-selectivity-negative.json` | `cd126d036033cf3c3b7b465251225db8896ee42e6ebcd59eec27f946edb4dae4` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-sanitizer-selectivity-positive.json` | `52f6066e74e032212815367871be687a0bd595305b51f4c007808a945f776fb5` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-store-roundtrip-negative-unsupported.json` | `1e794c06236febb70b495093a1fff064380fb34475a1c24efc5b00a91deff247` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-store-roundtrip-positive-unsupported.json` | `be683db3f7563c7b2e00a0252be82677fe44fd4ba45e03de8635b941ac022202` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-store-separation-negative-unsupported.json` | `9ae513d4ba53fa83b8be7302da27faeb36cd15ae1c9a413399ce8069f598aff7` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-store-separation-positive-unsupported.json` | `1d62716944a9b8ae684b56afd5164f780ba6c01d1f4ffccd0583aabb385787d2` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-summary-field-negative-unsupported.json` | `274bd627ff028f26f87c64b2af6490c8bacd0312e7d03940833f453f32363984` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-summary-field-positive-unsupported.json` | `467edc10f2916e94027a1c48002ad09dcf7b1625a77e4b4bad1b5a12af68b1c5` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-summary-through-negative-unsupported.json` | `6cf99a8301b3bfe0b368b871ad422c6f11b9c42c41678519e2b4a3ecc90bbbef` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-modeling/dfb-taint-python-model-summary-through-positive-unsupported.json` | `a48f61d7119bf138d0366005a1b91b7b6dbb351247152f69d625800e222c114a` |

# Scorecard `bifrost-java-native-taint-taint-tool-native`

Adapter `bifrost-java-native`: `bifrost` `bifrost 0.16.0` (build `e9c1103f2e2af93cd645de4d832b74bd80131016 — bifrost 0.16.0 — standalone engine; empty shipped policy catalog; open-pack acquisition disabled; BIFROST_OPEN_PACKS_DISABLE=1`, adapter version `0.1.0`, configuration `c697c68287f6dfde755ab899964f5892b747d8740e1bdbb6573f408f24da763a`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/bifrost-java-native.json` (`sha256:81633cfb7b8e6917161c2ff3665f4f8d07d65df75682a4b76fad2222070ba21c`, normalized `sha256:81633cfb7b8e6917161c2ff3665f4f8d07d65df75682a4b76fad2222070ba21c`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `java`, tier `modeling`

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
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-entrypoint-negative-unsupported.json` | `874e9d6ac77ad0695698f8670b980a708fe3af65d6e53921ccc89c1f43335a8f` |
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-entrypoint-positive-unsupported.json` | `fadc769be747f36ef5f133fc5251cbd542ed22c8abab9d8cf9e29fa0b0f24b97` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-persistence-negative-unsupported.json` | `ccddcc9a49c6b7edde10fdec622ae9f839fda5f9abb40b36dc2ef5e0edb62131` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-persistence-positive-unsupported.json` | `e220ecfb756bbf77eb88fdd1c844fa722025b7be295ab6c72f30314f0a9ed910` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-propagator-negative-unsupported.json` | `ac2c728c3849f98a7c03bf2f8b4efad75f9b1b65f0d60ae61b489a51e76f3c2f` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-propagator-positive-unsupported.json` | `7bcf50436a023030a915da7ec061132589dbdf9459f5d089818101f0f19cc4eb` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-sanitizer-negative-unsupported.json` | `42246eb95eb9ff3c1c3d9d0c1e4e7173c7eacf819de42c9aadff8ed2be8b9803` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-sanitizer-positive-unsupported.json` | `543720e7a1a48f485dd1bde4e556714c7b68be7c1550ba41d9db2190932ee252` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-source-sink-negative-unsupported.json` | `8ce075e0e3d91601915a64ad2797d6a58f375cd6fe73db62ce30a3179a9e7df2` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-source-sink-positive-unsupported.json` | `844c780f9c0de39ca8299ff5be949d13a5c84a2409fb52fdf8c7cbbff175c985` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-summary-negative-unsupported.json` | `cdcc5f6a662b03b7e73ae02da9c53aba3de32b5cff9b67f717283db76421fd04` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-summary-positive-unsupported.json` | `ff853e94dff228d8f6632ac3f2e1eb7faab33fde2647874729279f7076d68c1d` |

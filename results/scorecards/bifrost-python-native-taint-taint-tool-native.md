# Scorecard `bifrost-python-native-taint-taint-tool-native`

Adapter `bifrost-python-native`: `bifrost` `bifrost 0.16.0` (build `e9c1103f2e2af93cd645de4d832b74bd80131016 — bifrost 0.16.0 — standalone engine; empty shipped policy catalog; open-pack acquisition disabled; BIFROST_OPEN_PACKS_DISABLE=1`, adapter version `0.1.0`, configuration `c697c68287f6dfde755ab899964f5892b747d8740e1bdbb6573f408f24da763a`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/bifrost-python-native.json` (`sha256:02f4610ef3ec155865714d6e93f52d8bee5b0c4bdcee5eb6120e768eb996bc6f`, normalized `sha256:02f4610ef3ec155865714d6e93f52d8bee5b0c4bdcee5eb6120e768eb996bc6f`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `python`, tier `modeling`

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
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-entrypoint-negative-unsupported.json` | `0acb53086ffcb27e3df9e692f50d0c1e54eb5022635104ed3ee5e7b33048b5cb` |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-entrypoint-positive-unsupported.json` | `713b38fd8e1d51e6d4d3397beefa47b83b5e202155f899a25580757a7469d089` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-persistence-negative-unsupported.json` | `338544a83ee1851d7552bf83bfce147d6bf14eae813e8702e7aba9d1cb11ace2` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-persistence-positive-unsupported.json` | `13ecb879df379ee5a99b013e7379b33499bb1ab22b95cf2d28f811cca9300444` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-propagator-negative-unsupported.json` | `d0e2a2e636e66dadd892691e88b698e56eff17d8c20229270945c732b57b194e` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-propagator-positive-unsupported.json` | `62c544c7c3e6064894accf55c147302607399cbe9a3ecef387bb605563f0c98c` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-sanitizer-negative-unsupported.json` | `3fe1ea76d1b67e7d20bc74046efdcc5c717d82b6a6d225cb203e675e5be86f76` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-sanitizer-positive-unsupported.json` | `8be33253abbcb6ce311b55d6bdc4171a2bfc907df39af766822c7106b0e1e95a` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-source-sink-negative-unsupported.json` | `5bae12566ad7b2a4d49c78d87352ce4605235e51cc3659cf4b90813b54cc50c3` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-source-sink-positive-unsupported.json` | `12b4405cb3d30b6f03309844c4fa5e98e3c7dcfa42cc69567c9892fc6a7d825e` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-summary-negative-unsupported.json` | `563032825102c8c5aabf8094fa2a042a6655fd2f010d73cd5789139dfb471aa0` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-summary-positive-unsupported.json` | `1db26863a041bb0e708dbc6840733b559491234a08feefafaa97947897ccb2f5` |

# Scorecard `joern-python-native-taint-taint-tool-native`

Adapter `joern-python-native`: `joern` `4.0.699` (build `joern-cli:4.0.699 — 4.0.699 DefaultSemantics only`, adapter version `0.1.0`, configuration `83387ff5caf769ac981972ff2a32b1838253f1002eb0785cc153aac424b93834`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/joern-python-native.json` (`sha256:fb0f37b897baec10cb0973e7418096927eb523d07159488fbc4a4d01c45af2c8`, normalized `sha256:fb0f37b897baec10cb0973e7418096927eb523d07159488fbc4a4d01c45af2c8`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-entrypoint-negative-unsupported.json` | `46508a589578f9344d3feedbc92642b0aa953ada4f0c708e6a844461d1272fe9` |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-entrypoint-positive-unsupported.json` | `fd86eee7b2feed327623e278f4cf772ab80eb1bd51e82258aaf6a804e103bc83` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-persistence-negative-unsupported.json` | `9c6047201ef5734c590f619c3775901b99146e687d25cc8b622fb4b10525d501` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-persistence-positive-unsupported.json` | `b81026abe911283b765a3c497c1a48a453bca0b312f5be3cafc3ef3d160e602f` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-propagator-negative-unsupported.json` | `02076f13f6727499dfbf52320dda7bc7a62e1a02695a3707d43d73250e6fb083` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-propagator-positive-unsupported.json` | `2f38318d1d58e51885816eca6d5496e321e20181446ca4e9fcbc7b38b4156a94` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-sanitizer-negative-unsupported.json` | `0b87ea1679304ad1a89df0a58793af8b0dfe548797a6fd7ed0cf1afb3e421344` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-sanitizer-positive-unsupported.json` | `d6bd6618c79a5c945eb2306b470b197e5c769f003ee71f413bcdbfe88bf68db8` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-source-sink-negative-unsupported.json` | `0a38b5e8df0ccd76e8367f1536dc1bdaeaabf637af9f4954065a1c4451e16617` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-source-sink-positive-unsupported.json` | `970ec7f73aff197f4748111d64fbf4b409b7633528d81741a8f12111c60aa142` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-summary-negative-unsupported.json` | `523b9bba13de1cd5756d9248b0886fdbcff95487f15c17a549ec718131ad6208` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-summary-positive-unsupported.json` | `27a1d03dc8efa79138fede2c4279a81dac0aea803ddb0bddaa2ca70d9ed14ca0` |

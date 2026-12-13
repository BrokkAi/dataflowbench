# Scorecard `pysa-python-native-taint-taint-tool-native`

Adapter `pysa-python-native`: `pysa` `0.10.0` (build `pyre-check:0.10.0 pyre.bin-sha256:035a206349193dafdac70ec4020a992add5d88e60dee76163cf39ffb0b8fe8a3 pyrefly:1.5.2 pyrefly-sha256:bda35eba18f2e105ecb235fa22f56ce8f64db5ed73f0491d74f1f89b7dd839f0 — Pysa (pyre-check 0.10.0 + Pyrefly 1.5.2) shipped taint model suite lib/pyre_check/taint with --no-verify (suite-sha256:1c2e41c525178d9f332e0b749ecedc5e4293fb570d0a0ab1708c41da7e49594c)`, adapter version `0.1.0`, configuration `648a9dfac42601248b05034ca752349fd6d59dd710cd3c0bfd893977b368b953`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/pysa-python-native.json` (`sha256:feed18750d9afc7b91a00dc8c430bbbea63d2d6b820055d5420c7a7ba8d4fe02`, normalized `sha256:feed18750d9afc7b91a00dc8c430bbbea63d2d6b820055d5420c7a7ba8d4fe02`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `python`, tier `modeling`

Outcome coverage: `reached` 0, `not-reached` 12, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 12. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 0 | 2 | 0 | 2 | 0 | 0 | 0 | 0.0% | 0.0% |
| `heap-field-sensitivity` | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0.0% | 0.0% |
| `local-flow` | 0 | 6 | 0 | 6 | 0 | 0 | 0 | 0.0% | 0.0% |
| `sanitizer` | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0.0% | 0.0% |

Macro-average over semantic dimensions: TPR 0.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-entrypoint-negative.json` | `482673d5c23243334491c2ee4cd5db4124f69f293c47e919f08b5f4ce5d590eb` |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-entrypoint-positive.json` | `ec298d9b9e55d457e33035e96e97015b1657ebfda8d272ada94081d9212faad3` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-persistence-negative.json` | `f58c66ea6cb8bc9fe5ec3041d931de588cd1b1609b47530d0524863a78287c94` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-persistence-positive.json` | `899fa0af751d002124f12a9a16e7253afeaf871b1722a78d876e1b081200e6d3` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-propagator-negative.json` | `4bdeb7c822d0dee4ea2900b47ff8ebe0e2c0a94c9ac5e7b7708afdd8558bcec9` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-propagator-positive.json` | `a89b0dff606bce6f638dbaa96869f9973ccbd30d6b74b6ebf5d9e4d386219340` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-sanitizer-negative.json` | `bcf8beb06fe9fe2a3297918f166f1ceed39e028d866305adc408ed4dd952880a` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-sanitizer-positive.json` | `994c3a4c20375913ff0a890b3a05f75942c88e07462cb8d4d47f550d7c604ce6` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-source-sink-negative.json` | `e6af3fe8d3c2f2e20d5ddb1a62e4cd7750116c59d7683d09075e56c813753b72` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-source-sink-positive.json` | `97b1aa1d422c75a8e4e602f5c6ed86f2fce7388cb40f60b6674ba31805409042` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-summary-negative.json` | `3d7c330486f93cd79cb2d501e90ac1d492a2c90b9eb07ee96c5069cb5bed1199` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-summary-positive.json` | `0d2f4cf03e50f88c3e7ebf612a40c8bac4cd75cb077875aecec77228e8e8cd5a` |

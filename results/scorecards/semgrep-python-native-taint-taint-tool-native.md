# Scorecard `semgrep-python-native-taint-taint-tool-native`

Adapter `semgrep-python-native`: `semgrep` `1.188.0` (build `semgrep-oss:1.188.0 — 1.188.0 over the pinned snapshot vendored from https://github.com/semgrep/semgrep-rules into adapters/semgrep/native/v0.9.2/python`, adapter version `0.1.0`, configuration `7e9772d5c1890cc453a0bc9c469dfbdd08d7a65f19c820d5bf5d7da46c6031dd`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/semgrep-python-native.json` (`sha256:55fa4df58b6f8d0cbf6d8139f5f07bf2d1ff045f8e91053c750fb91578d303c3`, normalized `sha256:55fa4df58b6f8d0cbf6d8139f5f07bf2d1ff045f8e91053c750fb91578d303c3`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `python`, tier `modeling`

Outcome coverage: `reached` 10, `not-reached` 2, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 12. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 100.0% | 100.0% |
| `heap-field-sensitivity` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 100.0% | 100.0% |
| `local-flow` | 6 | 0 | 4 | 2 | 0 | 0 | 0 | 100.0% | 66.7% |
| `sanitizer` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 100.0% | 100.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 91.7%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-entrypoint-negative.json` | `4cc53d5e07e25c870867cf316093590f82bf3316593b11906114b1672170fc76` |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-entrypoint-positive.json` | `719d8a1f4b905ec1e8bf0af0cbb52662180cb081cdf53d3ff04dcfbee4a5e800` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-persistence-negative.json` | `9e495121794a2046b8e13779a14219bbf4fd8c49503313d94719c0f6f8f300b8` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-persistence-positive.json` | `2ef1186e85e8a1ebc29fb02900eb8b370e8dc62be76d14b6425a680336e9c26e` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-propagator-negative.json` | `cd0fa635e3d53e257be76891f0a7c24a72bf3f4ac95f1d7579a211e869b97633` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-propagator-positive.json` | `09917b19890b62480ade0ec3fd69d42aad68642cfbf602dc110302d74efe5727` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-sanitizer-negative.json` | `b018223779bf3d7c188b560504f23121de2a8ad0e479c1578112d76a4fa3e7f0` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-sanitizer-positive.json` | `98af610c2798faf17115dc4fe23aa7c966338023c876b9a2712221a5702320ee` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-source-sink-negative.json` | `4c473d492a651947bee6cb7fc5f5fade7bb35133e829d25bf2fed7e514446902` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-source-sink-positive.json` | `74c08ed2733cd9641870bf69b4506bbf4fd8d0ecbb46b0f105a2a7d5d6ca82de` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-summary-negative.json` | `0434136a8cc9491e9f80a64ae847809176730a5dbc516034d21630101cb94bb5` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-summary-positive.json` | `dbdc0a94121a18775aa0f1e6dc3fdec50a3dadc3729cf5af90ce2ea05e68dac3` |

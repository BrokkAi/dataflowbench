# Scorecard `joern-python-native-taint-taint-tool-native`

Adapter `joern-python-native`: `joern` `4.0.720` (build `joern-cli:4.0.720 — 4.0.720 DefaultSemantics only`, adapter version `0.1.0`, configuration `91665f6eb1c79490715a4c108e3ad6df9c27e106d174956a84ac7a8fb6c478c2`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/joern-python-native.json` (`sha256:28a4076ff718f604e3ab31d5a66e77e6c5669d980fcc856cd77d167fc2f545ab`, normalized `sha256:28a4076ff718f604e3ab31d5a66e77e6c5669d980fcc856cd77d167fc2f545ab`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-entrypoint-negative-unsupported.json` | `95dcc26e8d6af95da8ac5fb6ec87ae91faa65935c3c34592d050aa521490030d` |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-entrypoint-positive-unsupported.json` | `5f50c91215626268fc14c1de220dd8a9f201f97604ba60a3014c4d0b3c9daff6` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-persistence-negative-unsupported.json` | `690eff9c3b957382233fbecb49fda3ecda6234fb5f1dc51e7be977ce11511cc8` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-persistence-positive-unsupported.json` | `3542f2557da7d13a0d14f8acccd66ed191c01376fd7fa0d688deae29393c77fc` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-propagator-negative-unsupported.json` | `a4d0530ed1f765f874abc6925d08a084131d34e62063b060edb31c3c8c824d5a` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-propagator-positive-unsupported.json` | `0bc9ba1f7ad2d7609318eb793284508b44cee0c691e9303e0b0c9f13e712fd3b` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-sanitizer-negative-unsupported.json` | `6530d9d372b6af5b17eab937125c9cb4cc1f4916199c96ed4c02c324c2e02d44` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-sanitizer-positive-unsupported.json` | `8b871ee0ec38b30454dfcb1665d861d7702dbbb96c8267db74ca046ad12258c8` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-source-sink-negative-unsupported.json` | `65a281458b73c1c1dc07083a081e6537d4e7776acdeed0930a595dfc5f1007fd` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-source-sink-positive-unsupported.json` | `838a966a693e0abdf8ba1cba158f64e4214a7f5eafc5a55b6212eda185b11280` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-summary-negative-unsupported.json` | `6415704b2fd648ba45159280cb7ed06d40a7e27f4b2ced73a7618c6cf785bf43` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-python-native/dfb-taint-python-native-summary-positive-unsupported.json` | `f3d622a7a031c1d8fb41ad5e8d66ff4b10dcfa319f1af27b1438a146ed49fa2e` |

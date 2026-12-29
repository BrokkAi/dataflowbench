# Scorecard `pysa-python-native-taint-taint-tool-native`

Adapter `pysa-python-native`: `pysa` `0.10.0` (build `pyre-check:0.10.0 pyre.bin-sha256:035a206349193dafdac70ec4020a992add5d88e60dee76163cf39ffb0b8fe8a3 pyrefly:1.5.3 pyrefly-sha256:40f776f59f5223cc912fb4df60c4cd5eb314fb29ba18298de4d0d241401947a6 — Pysa (pyre-check 0.10.0 + Pyrefly 1.5.3) shipped taint model suite lib/pyre_check/taint with --no-verify (suite-sha256:1c2e41c525178d9f332e0b749ecedc5e4293fb570d0a0ab1708c41da7e49594c)`, adapter version `0.1.0`, configuration `5db2e80114799f8ead4d822fc4f41522e26dc271e8cb035d11674f589e2a0a6a`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/pysa-python-native.json` (`sha256:30166b92b1dc0144a6c7f160e1f172fd43285d8bd5960764d432fae6f9b2c1ef`, normalized `sha256:30166b92b1dc0144a6c7f160e1f172fd43285d8bd5960764d432fae6f9b2c1ef`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-entrypoint-negative.json` | `dd4daad9797b7a879089cd5ad87ac0851febccd1d8c4c7d573582969926180b4` |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-entrypoint-positive.json` | `ebec99707edfa11273f370b42fd7d43758836a1b58bcf4f5368e902834b7d622` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-persistence-negative.json` | `fa41d3f5e34535064b5ece9eb96b833e8f2fd4e814136a6b1a5c5442b9a6b6d5` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-persistence-positive.json` | `e1d25f3e56c4234c306c43a684277132e2a9a1973e94e1f755ee36cc72f23a54` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-propagator-negative.json` | `b6cd96c2229d2b6690ee6d129e283afa8ccf9c593e11aa86f6cc02bbeddc12b5` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-propagator-positive.json` | `e7639089022171c392876f5696952802ece19585e74fb6031761c4cff2dbd5ef` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-sanitizer-negative.json` | `8843b3a03c9c75f40dedaebd00597a6d3afc9170cb8432723ddbb36d343c3184` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-sanitizer-positive.json` | `62a371277172133cc5cc40e2080879c20846253c2b2d804c6dae2140b0c3f4e9` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-source-sink-negative.json` | `ffe9fec3d91318502abf67d6f5e4ccf3ceaef125f7bba3f66923ea617b86893e` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-source-sink-positive.json` | `94aa68b070c36c6c734067f813de92cb3989c9e9c2459c53cb0b51c65431d92f` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-summary-negative.json` | `8e60ca77369bfe85979a2d9292166776b8acd03e416ae7b049c53e29ebc7b770` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-native/dfb-taint-python-native-summary-positive.json` | `db2511ca656f20ad8928420c907d5ba13fda760f30c34fda51ed67717d5a48c5` |

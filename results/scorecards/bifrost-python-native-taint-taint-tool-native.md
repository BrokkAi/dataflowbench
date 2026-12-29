# Scorecard `bifrost-python-native-taint-taint-tool-native`

Adapter `bifrost-python-native`: `bifrost` `bifrost 0.17.4` (build `747382f2fe1d435ecf3aa337b9944b0a904f7c8a — bifrost 0.17.4 — standalone engine; empty shipped policy catalog; open-pack acquisition disabled; BIFROST_OPEN_PACKS_DISABLE=1`, adapter version `0.1.0`, configuration `4499b1c430270f61b1f635c65f320c0666afdfa78c18217e69373d4d31b812c0`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/bifrost-python-native.json` (`sha256:bd8ad82cef28e8558bf964608f285221efee4d2a5979cd7d6daefd508de3dc8b`, normalized `sha256:bd8ad82cef28e8558bf964608f285221efee4d2a5979cd7d6daefd508de3dc8b`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-entrypoint-negative-unsupported.json` | `acc933afdd8657712a648dafe4990364804a3a9abd04be764f9a8723c39db66c` |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-entrypoint-positive-unsupported.json` | `4fa8ca6c98da6ff96f5e2b9c75c17cdafac379fcb55871277620d67bc173ccf8` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-persistence-negative-unsupported.json` | `9cb115cc136ebfde0b720fe1e1091f340c93cc3b5313aa36e2487b8b3c91802c` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-persistence-positive-unsupported.json` | `8474a533c90168e135100fe0a2e70c0093c5ae7197e686f22ee804efa9e53440` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-propagator-negative-unsupported.json` | `a5017f5f7265a863af957a16277cb214a6a998ad21b8d4e3d37a75dd1498cb6c` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-propagator-positive-unsupported.json` | `3b9e6a24810f60ff868e12215e1b8e500e3a0766404fd52386a55252f5bb5a59` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-sanitizer-negative-unsupported.json` | `8f8d2967dd96b7b604c4614d67631d66634595e863efdc6be907c52ce749d4ac` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-sanitizer-positive-unsupported.json` | `e7a623a116b0c625a69199679a42574d3cfa06ed47ffbcec1e40ffe364ee0c25` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-source-sink-negative-unsupported.json` | `4bd0615a9c75ee2bf9c53947fabe4fd5e99fdd86fc7578dec33a59bddd52e8eb` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-source-sink-positive-unsupported.json` | `22e95bad42577291e6c32abea931ebc9b3129db6c84cc66aba0b6f61e69efc1d` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-summary-negative-unsupported.json` | `92f7b5fc2fe4005f81c4b9504482fe9f1d5827069f2c650013db1af7c2a459aa` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-python-native/dfb-taint-python-native-summary-positive-unsupported.json` | `8a11b4b5647cb88559c70cba1aadae71cc33527851c6a56ef4ef76be67da3ac5` |

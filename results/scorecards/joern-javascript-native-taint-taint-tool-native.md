# Scorecard `joern-javascript-native-taint-taint-tool-native`

Adapter `joern-javascript-native`: `joern` `4.0.720` (build `joern-cli:4.0.720 — 4.0.720 DefaultSemantics only`, adapter version `0.1.0`, configuration `91665f6eb1c79490715a4c108e3ad6df9c27e106d174956a84ac7a8fb6c478c2`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/joern-javascript-native.json` (`sha256:cbe87655f885c151f12cb7625012b12c1e361fd5efa85fb0b88cd32360acc154`, normalized `sha256:cbe87655f885c151f12cb7625012b12c1e361fd5efa85fb0b88cd32360acc154`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `javascript`, tier `modeling`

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
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-entrypoint-negative-unsupported.json` | `8a14b0e335d55e02442efea3806bf5400084b531525a5f677daca9afab4bbfbf` |
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-entrypoint-positive-unsupported.json` | `75a6812d45c503eada7329d2419a1aa1238eaf380f4e49eced252607c4b92682` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-persistence-negative-unsupported.json` | `1fa00a8f81dcf7850c999c616c9d0c9e7c4dc3e5cb7f8de2c6b52bf9b0ce3351` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-persistence-positive-unsupported.json` | `ce451e1b77438a05988716e56e19e406061056e4fe1164934388ea63784ab503` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-propagator-negative-unsupported.json` | `2594d8b64d77ea652d0e7f24591e9077e2c26868906806306b0d4ef3371a61f5` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-propagator-positive-unsupported.json` | `6f1d67a91340909294d22bff9bfb28a4bd7babd20d6958aa4bf5ef769946b738` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-sanitizer-negative-unsupported.json` | `1eb70b2f211f4711a979b0281f0705e2c729194b4958fbee39ee806485a86ab4` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-sanitizer-positive-unsupported.json` | `23465a3927e7bd5e9a930661c8cc55e88e7ec184a6bdeb326b5ec51ad8ede7a7` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-source-sink-negative-unsupported.json` | `0dec7effac62f083b84fd390a684471a7cf4d97f4afb8cec1c26918da904afde` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-source-sink-positive-unsupported.json` | `38726257c040ab3eaa4888cc2c0f8cfd69e99d8a2b0956ebadae39e7bd6f2207` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-summary-negative-unsupported.json` | `0399ae84aa1c2d199cdb352fb1d7152ce26e851c59dafca0934416326252d114` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-native/dfb-taint-javascript-native-summary-positive-unsupported.json` | `27abe5980df650abb2b7e2ab06ea649ae188ea2ecd4b4667104e9c63ca6ad1e7` |

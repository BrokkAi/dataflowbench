# Scorecard `joern-java-native-taint-taint-tool-native`

Adapter `joern-java-native`: `joern` `4.0.699` (build `joern-cli:4.0.699 — 4.0.699 DefaultSemantics only`, adapter version `0.1.0`, configuration `83387ff5caf769ac981972ff2a32b1838253f1002eb0785cc153aac424b93834`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/joern-java-native.json` (`sha256:098a59beee8ed3d6c227129e6e459b02bc7af6da63f3e07af53ffe7790cf108f`, normalized `sha256:098a59beee8ed3d6c227129e6e459b02bc7af6da63f3e07af53ffe7790cf108f`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-entrypoint-negative-unsupported.json` | `f82e0be02c9bd2ae618588dcdea3a6c0b097eaf6a7386fadc27315cc949501a2` |
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-entrypoint-positive-unsupported.json` | `1e0542cb0de3f68d98745c9990a222ea41130d65839ef7296d57062818a1bae2` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-persistence-negative-unsupported.json` | `85e3d3cbe2a2e99a8b85c94f6ea8409e2024236706ed61eb326603f1392009a2` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-persistence-positive-unsupported.json` | `aedd1535220cf668551565c3a38588b586f57ce381afca0f7084e325e9324eb9` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-propagator-negative-unsupported.json` | `434d2896fae39fe53ffdbf9d6dfb6b6d34dca188d816dd503ba956e21bee7e31` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-propagator-positive-unsupported.json` | `8e0a686a0f35eaaf59ec3075eda386d41b4114b36e4c579b77c76265189c940c` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-sanitizer-negative-unsupported.json` | `4e4ae884ff412a6fb395215b44c4209e6a5b8ebcfaa3e10a1abd150c7fd7b1c6` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-sanitizer-positive-unsupported.json` | `71c7e16acce7903ed95c7cbb03b03d8a951b1008d59edccdc91aa3fc9f4df9a2` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-source-sink-negative-unsupported.json` | `b5016d11f0e260277d229897fd7b397de8a1681d287ed759b93effc38e93b3f0` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-source-sink-positive-unsupported.json` | `15c784e09d3245aa8917b79c003999bbab781c1640e45a88312042caf25c2511` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-summary-negative-unsupported.json` | `f2194b6f999444834ea98f81ee200c6da29191b61a76fc4b51c89d2f535c93b6` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-summary-positive-unsupported.json` | `27096cc06f1924387e6717bd68b4e34df0a226cd8344b04d0189192e33a5637f` |

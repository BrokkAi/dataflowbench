# Scorecard `joern-java-modeling-taint-taint-benchmark-controlled`

Adapter `joern-java-modeling`: `joern` `4.0.699` (build `joern-cli:4.0.699`, adapter version `0.1.0`, configuration `55282607023d6902aebe9e2e4199542f04b407229ac0ab04eab9b70dd4a6980f`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/joern-java-modeling.json` (`sha256:cc8a5572e3304fab6af5a7a3a12343c7d0101e9ed0e6e1875fdee862ba8f2602`, normalized `sha256:cc8a5572e3304fab6af5a7a3a12343c7d0101e9ed0e6e1875fdee862ba8f2602`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `java`, tier `modeling`

Outcome coverage: `reached` 6, `not-reached` 10, `inconclusive` 0, `unsupported` 8, `runner-error` 0, total 24. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 2 | 0 | 0 | 2 | 0 | 4 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 0 | 1 | 0 | 1 | 0 | 2 | 0 | 0.0% | 0.0% |
| `interprocedural-flow` | 0 | 2 | 0 | 2 | 0 | 8 | 0 | 0.0% | 0.0% |
| `local-flow` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0.0% | 0.0% |
| `sanitizer` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 50.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-declared-sink-negative.json` | `0281e59aad4b8683a789086250c18838e418edf29ed6a0bd9d26b382ebb7fb76` |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-declared-sink-positive.json` | `f027fe480cb81ef0196bfba0e10178a650d5661dfca16408322d4e98a61d36cf` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-declared-source-negative.json` | `962a6120f5159ba2448f580ae0e4d1b2817f6847ff1f7da039f82e803d7bcfff` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-declared-source-positive.json` | `260be3b99e702af435eee7629a201fc4dd8662577d836cab8900aafbe7c54c78` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-entrypoint-parameter-negative.json` | `f36def9dfe00d3f34a839faf6fd49ebded8b82d5caad2648893ae83b886b0a54` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-entrypoint-parameter-positive.json` | `52b7ee4b98ba9f95ead4a175de48df7c886e1b625c71e075d55fb70a7706e19e` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-entrypoint-selectivity-negative.json` | `2e06b2922da9046912717cdabe8cb2f4ef8df35296e9c67619b02f89fcc332d1` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-entrypoint-selectivity-positive.json` | `148d826fca3b3fcb188e77b969fef2310b3347576e57053c84beae9e79322ce5` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-opaque-propagator-negative-unsupported.json` | `dd34480c67419bad79e04a12268e00e36823b8ebfa07a0e1735bc9b863c3c608` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-opaque-propagator-positive-unsupported.json` | `9512dc98937612a1be22ec4922e253121bfa22bf36499d333020ed3ab4016569` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-propagator-position-negative-unsupported.json` | `37a72f31576bb3880391c9a981a96617fea40907610795938ff603e5074c1f1b` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-propagator-position-positive-unsupported.json` | `fc87897945b9579a2b64f98873ce8db5fb3c76b6565c29bff188746dc9d457ee` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-sanitizer-kill-negative.json` | `edc2374db1ff9df7606106c424dff8ce6e951fcbace9fcc13c5df958435a5685` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-sanitizer-kill-positive.json` | `52049408300093a865a97df0ee622295e3e96c284b7e6f3d0db3aae43243a59d` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-sanitizer-selectivity-negative.json` | `de695d3edc289864573ccac239cf6bfa8ac99401f4392cca188cff93f00c94f8` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-sanitizer-selectivity-positive.json` | `9161fad91f489b60d920564cf13c3838f6b27b5bc9617bc3f134a5dbdaea848c` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-store-roundtrip-negative.json` | `580348e06c918a1306d8284a7d30008c6fed64a97d038ad93ec181f9bb32071e` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-store-roundtrip-positive.json` | `8a67230a4db1512490fe215ffa03cacc13acdd56f172919a70a8ca71461c66e7` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-store-separation-negative.json` | `ee35817ba22e0257c18ae810c64727cfd17ce7812883a8e3e0103d1eccb9bbe0` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-store-separation-positive.json` | `e866a075e6a17fd5e231ad41a614975eb2c90cba2c8f7f02b90a93bf45693922` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-summary-field-negative-unsupported.json` | `d570fc19f5d5abed862aeb5b3a0e9d26d644fea3849243d3e4496acb776516f2` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-summary-field-positive-unsupported.json` | `793f20406220ac3e15d2df098673f05432d333e701bc4db5d97db0839f9200dc` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-summary-through-negative-unsupported.json` | `ad24285dab8a4e2333d5c32d40bd0141c82bb139b4dddef62f1f8661b5320ec0` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-summary-through-positive-unsupported.json` | `1ca60e38c610a93a7da6f6d98406df9d85e403ea1584b8daf90ae24282c4aa94` |

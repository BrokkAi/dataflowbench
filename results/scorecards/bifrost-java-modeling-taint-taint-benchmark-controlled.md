# Scorecard `bifrost-java-modeling-taint-taint-benchmark-controlled`

Adapter `bifrost-java-modeling`: `bifrost` `bifrost 0.16.0` (build `e9c1103f2e2af93cd645de4d832b74bd80131016`, adapter version `0.1.0`, configuration `f84f51766cf26ce5665df0281d649df8fdb9ec64ab76cde675f790b8c0644ba8`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/bifrost-java-modeling.json` (`sha256:065d54fe7af6c8c85aed1b9c43999a5840c79be63276968d76700adb417aaed7`, normalized `sha256:065d54fe7af6c8c85aed1b9c43999a5840c79be63276968d76700adb417aaed7`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `java`, tier `modeling`

Outcome coverage: `reached` 4, `not-reached` 3, `inconclusive` 1, `unsupported` 16, `runner-error` 0, total 24. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 0 | 0 | 0 | 0 | 0 | 8 | 0 | n/a | n/a |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 0 | 4 | 0 | n/a | n/a |
| `interprocedural-flow` | 0 | 0 | 0 | 0 | 0 | 12 | 0 | n/a | n/a |
| `local-flow` | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 0 | 0 | 0 | 0 | 0 | 2 | 0 | n/a | n/a |
| `sanitizer` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 1 `inconclusive` outcome(s), produced by `bifrost`. Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-declared-sink-negative.json` | `ff31672ef6633912b4a29f64c14bea2bf6ecfe5762bb4098920c641a539dc6fc` |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-declared-sink-positive.json` | `8d7086a3a188b35410455b9f2c6f54ce3e155f0bbf2a5b2d398594d15fcb777a` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-declared-source-negative.json` | `58e2bae2d4835954267feea12761dca2fd85e2416ad68b6474f6b49af1b3c845` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-declared-source-positive.json` | `5c8a3f6eebfa3efb1a42b5fa205deea6ff8497a2e0c87d5fdec98e462a8dd0da` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-entrypoint-parameter-negative-unsupported.json` | `fb1388bc658b57f9b18e70f24e5b5cd081c98a338fc40d9996204a1cd101d6fc` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-entrypoint-parameter-positive-unsupported.json` | `60ff7f41d25a54fc37b7d958c4b8b2329c7c63795be6b31fcc0fa5eb89f54189` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-entrypoint-selectivity-negative-unsupported.json` | `bf5ae0ad732d1fd13cdd427d5aad7a8a31c9ff3b4110d3593b02f84ea3ee095e` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-entrypoint-selectivity-positive-unsupported.json` | `f6b2fecb2231cf7e6686d66ea2b511037a98253d62849acb04c1ba5f078ad9d7` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-opaque-propagator-negative-unsupported.json` | `9eae69d8e33625a53340e8fbb7156bf34ee3ba340aaea2ae38ec633054b69366` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-opaque-propagator-positive-unsupported.json` | `f86561202d6290872544c0092d890ed64bff1f7dcc34db598bdbaa06c3f6770a` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-propagator-position-negative-unsupported.json` | `533aacecf1cb7f1a22a533b29d3b0df1ed58c07601d6379839776d3e8b2e2438` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-propagator-position-positive-unsupported.json` | `8d841dd1a3690047ae4303e7306297369f28fb86fd1e6989d7fa415d1e1c1b40` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-sanitizer-kill-negative.json` | `6b993bef9976389c30e8f65bb1299ba99e5e2182f7f55e3d82fa16424b5acc4c` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-sanitizer-kill-positive.json` | `a213497e9b6878d081ede78c3eaf2db9cea26c6781d44c9f8baee381c212541f` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-sanitizer-selectivity-negative.json` | `974881ccdf5a5aac74ec0ac81139b52484f9c9365a3cc79199a7262883793674` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-sanitizer-selectivity-positive.json` | `7ad2e76d3c3b74cfae466d07c0ebffe916c55381e504abf09d8f42d5326b31fc` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-store-roundtrip-negative-unsupported.json` | `ac6750e1e5ede6e24c0ec52fef7b9c81660070135af807ba5c359f6f66f99c51` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-store-roundtrip-positive-unsupported.json` | `12cd11613df71e615f2146583eeaaa561b27c8e0439571c4552be3405eb0915e` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-store-separation-negative-unsupported.json` | `0f4f49fb7909dffe0da992eef0e2542b4b9d2023a012b7da1540887dcf539c8f` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-store-separation-positive-unsupported.json` | `b944508e732bcb5088c9344646d0625bd9f39802ac9dd85843b94efcb50395a7` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-summary-field-negative-unsupported.json` | `03a298b34fa301f0ca0dfabfd144be7218073195561e0cce08a27e13300e8188` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-summary-field-positive-unsupported.json` | `5f8dc27c418bf525d8b8c351acf860a50e4292e4ea3acbdb263b97185243745b` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-summary-through-negative-unsupported.json` | `7f8b36285a60c58f483af398dff50b2add1df18198e7b414c8ce726e2376d4e7` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-java-modeling/dfb-taint-java-model-summary-through-positive-unsupported.json` | `164f1a2abe8aa1d6341493c1bc9db9f52595b03ef5e27580e7ad0294ed86fcc7` |

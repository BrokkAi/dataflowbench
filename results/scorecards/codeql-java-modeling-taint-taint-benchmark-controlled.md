# Scorecard `codeql-java-modeling-taint-taint-benchmark-controlled`

Adapter `codeql-java-modeling`: `codeql` `2.27.6` (build `codeql-cli:94ad80683a0316b5828a349df81edfda8805d15a`, adapter version `0.1.0`, configuration `15d3bbbc07910e47269db186d930956334d54892359690b6f84ee4784c0c7ab1`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/codeql-java-modeling.json` (`sha256:cbb4a256067328a72cccce33e06e5ddd68bc1c15f80fb905b52dbe361cd44556`, normalized `sha256:cbb4a256067328a72cccce33e06e5ddd68bc1c15f80fb905b52dbe361cd44556`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `java`, tier `modeling`

Outcome coverage: `reached` 12, `not-reached` 12, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 24. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 4 | 0 | 0 | 4 | 0 | 0 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `interprocedural-flow` | 6 | 0 | 0 | 6 | 0 | 0 | 0 | 100.0% | 0.0% |
| `local-flow` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |
| `sanitizer` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-declared-sink-negative.sarif.json` | `fdb86e17ea12621ba43f1588db02c5268ad9f4167c7c9ff5a3aa196afa27c13c` |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-declared-sink-positive.sarif.json` | `0f0f368a3ae852a7c3b24220a28e8899449a63edbeeb44632ee6243a05a1f362` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-declared-source-negative.sarif.json` | `a16981b19e577135942a932567c17bdd8bc58cece46ae3bd0828c67cb8a03ab5` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-declared-source-positive.sarif.json` | `710f86609a0674654ae4e4170f41c323c7ba5035368d881608380cda91270cd6` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-entrypoint-parameter-negative.sarif.json` | `3f40711b4a4f7c877aedc30a6f0bbbe21340885e3f2c65177f5176541012f10e` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-entrypoint-parameter-positive.sarif.json` | `3645c5e8372f41c3c33f004463fd1302b6c980accda26ac86dd2dc146e162338` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-entrypoint-selectivity-negative.sarif.json` | `df7a423833a6607fa3c56b793f3875fead9099be57993e4c6d077c4e84be085b` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-entrypoint-selectivity-positive.sarif.json` | `87bf01d1bc685773d2ec37ac77ee24c18dfd440d9521230b146628baec22bc8e` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-opaque-propagator-negative.sarif.json` | `daedcc8cc2edd253fd7d64347e4c786e6e6bd56db1ede4f24f19db5269d8d7d3` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-opaque-propagator-positive.sarif.json` | `51207e47c7c91e54627259fdbec4feaafc51e4410167fa3b519d74484b35ccf0` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-propagator-position-negative.sarif.json` | `ba0f745dd56b46c168ed837644318f8b8998dd1488177ae86896d887b8b9589a` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-propagator-position-positive.sarif.json` | `073142e7f5973698911a57eeb320cb8339a9fc42ba6822a2a8f69a5470a8fb9d` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-sanitizer-kill-negative.sarif.json` | `75e18b5170ff8b85886247f423d84c2eb7aab7d675af4f10155ef90d52fcb1af` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-sanitizer-kill-positive.sarif.json` | `e512b28247058ceaad723d2b9d7d96896b8f60932bc45dbfc0fe1b5dda851bfb` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-sanitizer-selectivity-negative.sarif.json` | `11d0ea0c3e1b7a702a01506e1e3a656dc576b11ace539886a1954aa075835651` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-sanitizer-selectivity-positive.sarif.json` | `5c57b4318c53c8d8b645359c04e2d7eaa5b13713bed779b5144c8eada345cfc6` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-store-roundtrip-negative.sarif.json` | `a2c2fe5b4ad30efb5e3c9e11366fc456133f11cdf35f9ee339e8d1d91e6194d5` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-store-roundtrip-positive.sarif.json` | `a31de4cf3f9a7fc14508f8490559fdd8eab80784bd9a719df5a8e2b6e2afaa5a` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-store-separation-negative.sarif.json` | `40a05b54bf391e83d511cc754779b86a4fd5f01df9d6af38e80ffbbcd1c8d510` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-store-separation-positive.sarif.json` | `61fb184bf0aa71e4f3a45691e20f44160a74246d961ad5bc37cdf664b9672f14` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-summary-field-negative.sarif.json` | `b53b322f28ea28901a5112be650a05927cb7a909ec899465bdf3f3ee50eefbd1` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-summary-field-positive.sarif.json` | `1f26332db83acfd6dbeb0739e50aa07d11840713d9bd1528bde36f88f71ab325` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-summary-through-negative.sarif.json` | `91e3b1aa7040e208b5241515a466ffd84d7ebee35235d3714690577704239cfc` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-summary-through-positive.sarif.json` | `892fc6406fbee84107f5d67f969d0428a95654e83b3d26b7cb22fddb05baf543` |

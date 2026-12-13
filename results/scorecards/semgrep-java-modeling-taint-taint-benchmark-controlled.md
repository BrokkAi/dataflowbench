# Scorecard `semgrep-java-modeling-taint-taint-benchmark-controlled`

Adapter `semgrep-java-modeling`: `semgrep` `1.188.0` (build `semgrep-oss:1.188.0`, adapter version `0.1.0`, configuration `d25d4a4058ae7bd67131d38d05d0579a642ad1841071f965719dd8cea7efd59e`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/semgrep-java-modeling.json` (`sha256:094240dfc9e93cd2fb617963590a2ea950ead0589a49b81acc7e6fef87a3f63c`, normalized `sha256:094240dfc9e93cd2fb617963590a2ea950ead0589a49b81acc7e6fef87a3f63c`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `java`, tier `modeling`

Outcome coverage: `reached` 5, `not-reached` 5, `inconclusive` 0, `unsupported` 14, `runner-error` 0, total 24. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 2 | 0 | 0 | 2 | 0 | 4 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 0 | 4 | 0 | n/a | n/a |
| `interprocedural-flow` | 0 | 0 | 0 | 0 | 0 | 12 | 0 | n/a | n/a |
| `local-flow` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 0 | 0 | 0 | 0 | 0 | 2 | 0 | n/a | n/a |
| `sanitizer` | 1 | 0 | 0 | 1 | 0 | 2 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-declared-sink-negative.json` | `cc028eeecede4e0e11822a18c553929b4874881780e0c28fdffcdf414809d4d7` |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-declared-sink-positive.json` | `111cdec15cf84005c2e9b8861e3977b20a487364f4e33b8a89650b4670e4a457` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-declared-source-negative.json` | `95e1b73ff93dc60f970816443ab16d6bae35d459651787d6cfee7662925319b7` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-declared-source-positive.json` | `d8a37ee4b17e962a96ba4da5a64daee488e3a65b9793a38209baeb2959122ae8` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-entrypoint-parameter-negative.json` | `765350db3f7093ac608d7d6a46b285712ec3657d474af10fba5e7c6626257946` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-entrypoint-parameter-positive.json` | `a76bf83d787cc66a19c89491b4d89974c04c1f02e976ba1b3f8665863a22b5cd` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-entrypoint-selectivity-negative.json` | `2243f767a6d1612225840ae475d0b7498ed06bbc8b23bf97c7b1201a46b16ec6` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-entrypoint-selectivity-positive.json` | `87323c923cb0dd4b3d50de7a5af38bcc39b8919993e7c9cecbda7bf927de800a` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-opaque-propagator-negative-unsupported.json` | `0f8d429c70c898115eafac38c9bcbba366350ee056322db0dcac91b155c919f1` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-opaque-propagator-positive-unsupported.json` | `172539992e915f21352857c5d2290377055c090d20b5690659f9bb178e31be2b` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-propagator-position-negative-unsupported.json` | `6b6fc55ec1cf7a29625cd1baeb8943fb4ba8d898048c00fff8059681c53fd419` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-propagator-position-positive-unsupported.json` | `39dd4596f385cc756e580dcaff9511d11ba06a922faab9d6e6dcb49d05de8575` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-sanitizer-kill-negative.json` | `e64409c1202021153679f00db52a29f2ed6e14f2db62bf7b90718c1fd1665c8a` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-sanitizer-kill-positive.json` | `40f5baf919b35a61635e5afceea152e44e904d35cb073a9479b7b6dfd433d6ad` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-sanitizer-selectivity-negative-unsupported.json` | `86b6867d9cf1cf2463797934e75fa0afac97d9d017709bdc369ec91ece8f5e3e` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-sanitizer-selectivity-positive-unsupported.json` | `7b11eb4dc7037cb78cd06f94114044eaef209a180dc3d285a778f0d800de9a5f` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-store-roundtrip-negative-unsupported.json` | `404b0ed2603a86d999cb1cc0e7ffd07f74c0be8fe3cacbf6048017b4c6bdd6b1` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-store-roundtrip-positive-unsupported.json` | `375f05fdd27b943187435bba1f52866eedd4ee3b4ca2f3adbdf330590d37826a` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-store-separation-negative-unsupported.json` | `af028d6728a1c5c3f26527bbdc03bcdfe1ccc6d5419895c621a43cdc0e11c903` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-store-separation-positive-unsupported.json` | `36c65b441a0c23c943b42cae0b803f6fa47ad606eca0b84e331c5fa685326e46` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-summary-field-negative-unsupported.json` | `e0e8afb3a408487128365cb5fe4fc01b3a091a55a78255a0f7278ab4abe68003` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-summary-field-positive-unsupported.json` | `e75ff709e14c10cf61f393e9792b410d0b049182bcc98d4e4715374727145874` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-summary-through-negative-unsupported.json` | `d4bc40adcffd222d2a5fd1fed4d5fb3aa3d4edd43a9c94fdcc7e95b18657b940` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-summary-through-positive-unsupported.json` | `2f4757c2f1d404cc5784ebcc70d8a6d8ab8362dae0eb28d71c089278c3c554a4` |

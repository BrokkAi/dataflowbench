# Scorecard `codeql-python-modeling-taint-taint-benchmark-controlled`

Adapter `codeql-python-modeling`: `codeql` `2.27.7` (build `codeql-cli:f04a867048320276218e1eb3f1d5c376540de039`, adapter version `0.1.0`, configuration `0b0b9ccc10748a9ad14c4f5c42fef6ae8b75b5ab84e26c00285c59caf57d6212`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/codeql-python-modeling.json` (`sha256:c46bb1c70a648dc6e6997323477c05eb8e5524e196a3f56571dc4532a446b893`, normalized `sha256:c46bb1c70a648dc6e6997323477c05eb8e5524e196a3f56571dc4532a446b893`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `python`, tier `modeling`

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
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-declared-sink-negative.sarif.json` | `9de45165d81563a6160ba61bc2cb01842ecb03f838a3b08a38a1c2930b66edd6` |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-declared-sink-positive.sarif.json` | `8ca637ff935cce811b2bd0a4e3f6d6ba9b4503f6971fdce10d13a56dc1ad78b2` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-declared-source-negative.sarif.json` | `7a48735d778e7749c6b8c48f7c44177f2fa4593d138c5b6a207574c6e5208a27` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-declared-source-positive.sarif.json` | `b90b5d46240afe0bedcf7311c37a4f0c40ca09c5a264d3c41fa35c9e001603ac` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-entrypoint-parameter-negative.sarif.json` | `412ae31d2cae3caf86b25211a8ed328aa3fee2fe608106477965fe4f163ff4f2` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-entrypoint-parameter-positive.sarif.json` | `c35a503040e3e6402eb20bdc34a1d4717ade6c3684e34896d50a0e203127a212` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-entrypoint-selectivity-negative.sarif.json` | `fb50358e509630ddcd576880b6f50813695c9cc9df3b51ddb78dfb9b7fca3a04` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-entrypoint-selectivity-positive.sarif.json` | `26d21d64135dcdc0444d8e5a11497cc401f07706721ea50398099d784d7dbf2e` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-opaque-propagator-negative.sarif.json` | `a035d4a60e094f0acc84f8e0b543ab8ec4a680a141c33d1e2204afb2e03c91b1` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-opaque-propagator-positive.sarif.json` | `fcfb97e9d9165740688f20069b1d5dcd75e5ff2620801b93f28d4e831f9927fc` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-propagator-position-negative.sarif.json` | `cb46ec6b757df51841a6e07bceb9a894e48afbbcaf11b5763b71eb26f3749fa6` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-propagator-position-positive.sarif.json` | `f269016c3d136cc6263c0b7c6813646b8324b58de3366bc9e599d906f704e263` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-sanitizer-kill-negative.sarif.json` | `a4052aa2640e55e55e18771765e985df8849b49ce59a5852443750afd8a97309` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-sanitizer-kill-positive.sarif.json` | `257ef2ca386168d973fd63623f02e6bc2cd5c086af697013851816d64f8b9a73` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-sanitizer-selectivity-negative.sarif.json` | `bb06ddf09c994ab79a379fdf7f9c1107b7269f28dc3783d13a32682bd42c9d7d` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-sanitizer-selectivity-positive.sarif.json` | `b1bca0ab23f55addd693ff92b48bc6882b5ef2559bb4c837cbe4988cc4182901` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-store-roundtrip-negative.sarif.json` | `df7392f2ce1a392b3442eeb09f529a11a158a6b02ffa32b5f7294d17f7eae51c` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-store-roundtrip-positive.sarif.json` | `5a27261f120e5c49167b93e1ed5e1862ae461637e9fa43eeb2c94da363ac06a8` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-store-separation-negative.sarif.json` | `80c0dfff4a1d8ccada3fa6522a853da5cb42fc76e24ac4e097e39faa1eb4597a` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-store-separation-positive.sarif.json` | `4d444b17bbb016945313be2f4d5c89e37ebc66e5df91883a3a5f42ab5dbd1196` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-summary-field-negative.sarif.json` | `fa54ed3e0531218ccbf0d531384c41beaab00d15bbee2d5f97f072ceb7ac06d2` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-summary-field-positive.sarif.json` | `61151b69b683394f9ad29f86be5be29d33eb8a5e4c4fd33ef65857648162e239` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-summary-through-negative.sarif.json` | `7e5b467449cb075440fbe4d5d8c90b26e9cec36de8c2f9236c314ff174446c49` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-summary-through-positive.sarif.json` | `c388a4b940d4ccb3f2e3fa299945c2ea50434a8aace637564bb2bf084b24e0ce` |

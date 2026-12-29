# Scorecard `codeql-java-modeling-taint-taint-benchmark-controlled`

Adapter `codeql-java-modeling`: `codeql` `2.27.7` (build `codeql-cli:f04a867048320276218e1eb3f1d5c376540de039`, adapter version `0.1.0`, configuration `b834741f91c999de0eca0bcb571c5607c52d537525a3777d7a6a08603049fd12`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/codeql-java-modeling.json` (`sha256:b0901010994b48e4a46c67db23463942a562b6233617d7a12a282ff7955ea61a`, normalized `sha256:b0901010994b48e4a46c67db23463942a562b6233617d7a12a282ff7955ea61a`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-declared-sink-negative.sarif.json` | `c7beb96eacffec54c2475c312d8162e83e6b81a70d2c53cd2a725b209b387450` |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-declared-sink-positive.sarif.json` | `d7b72237ff3c89c6a406cc56b79d8cf1595dfa646f99f0ad4d43350bf7821289` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-declared-source-negative.sarif.json` | `ecff6e38064c29a6ba5c3b8c10ed400a8078dff62650b426a10b98cccc07310c` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-declared-source-positive.sarif.json` | `b1076dee39b326bea856ae6acec21360321d93f44eb9b219a7fc68b6a66f9ffd` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-entrypoint-parameter-negative.sarif.json` | `dc4d9f627dd13587275001fbca550674819d72c23d0d297cf0b7b883e29efad5` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-entrypoint-parameter-positive.sarif.json` | `f6e99cd15fa0a0f27dca5e9063ae7b46f663ede63e6e235df5fc8994b76430c5` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-entrypoint-selectivity-negative.sarif.json` | `27cc9ace912728eee7c6070fd081af13f99811577ca541086c92c2f1ea33aaa6` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-entrypoint-selectivity-positive.sarif.json` | `4a05ea381f552877f50160322c4bc09b42413a8485a0ded28628b5ff7bea702c` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-opaque-propagator-negative.sarif.json` | `8bbc1c3867ace7b41337fcfcf10192c9f8207e2a3301e6bc5f5d0247ecf1da9c` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-opaque-propagator-positive.sarif.json` | `15e75ac7283bb9f5e913a08751792d5b6910b56d84e51f53be4ae53641fd9287` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-propagator-position-negative.sarif.json` | `b4d0f9511125386ac69ad7d11df312aa3a9755bec6bcd83fa5b472320a221c62` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-propagator-position-positive.sarif.json` | `9a6607bc7f1d506fb53be2df87bb95cb2ce36b5395ced1a34d77eb7c98ef3831` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-sanitizer-kill-negative.sarif.json` | `ce506a502259fb3296695c25b724f8e78819dfb53be450c0b03a0dc343df25ba` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-sanitizer-kill-positive.sarif.json` | `a31a47c6b1a7625025439883e1bcbaef433ff4148c3f0790590daeba829fb009` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-sanitizer-selectivity-negative.sarif.json` | `0c95117e10427b7a08dfed3ac8b8054215f8c0472a2dcf03c69d1bd534db120a` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-sanitizer-selectivity-positive.sarif.json` | `c9d1c97b37b20d7d8136d4cee0f99d31a22f35012a0b3829889fb2e3d3636589` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-store-roundtrip-negative.sarif.json` | `8542c56af8c4166c6a754ba87944bad60d7255afd7d5cf4d39d16d0fad1ccb3d` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-store-roundtrip-positive.sarif.json` | `70147964074513518702b427a3b2e2e99f63298bef8b5be871e55c923e7e181a` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-store-separation-negative.sarif.json` | `6ef88be48157849481fe088494035e39c5fea0e0117c9cb9a0e975b046c77ae9` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-store-separation-positive.sarif.json` | `ac52ded2909d77ad9ec86799d68a4750338f19a5cf3de0f3b9aedb1243812bd5` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-summary-field-negative.sarif.json` | `25bcaab889ac9c7329352ee5de063c2b59c560945dcd2dde5561737ad4d85acd` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-summary-field-positive.sarif.json` | `64da6656f01cbff2a505f2c4ad2caf9662c98b490d30b8360af261014a600daf` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-summary-through-negative.sarif.json` | `c47657633ed202e03956130c9aab87c5f3ab7a1a50b9362b0eeeece372a2d355` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-modeling/dfb-taint-java-model-summary-through-positive.sarif.json` | `1fb25566f2e80516e3640d4f7509c5a5f7cc9a4352daa505b2edf8f23e63f5c4` |

# Scorecard `opentaint-java-modeling-taint-taint-benchmark-controlled`

Adapter `opentaint-java-modeling`: `opentaint` `v0.5.0` (build `opentaint-project-analyzer.jar sha256:8dcd5bf3e341322e8d0fc5c866d61c832a1eee054dcb0a9c27c7966a00f3dc21; opentaint-models.tar.gz sha256:9761d0320a017b34a839d33c41d0439fdd4b64a175ef4ce6594bff3d2c1e469c`, adapter version `0.1.0`, configuration `e24a41d7bba6392571d3c6622e40fab227b8f72be1150c75b3f9657098be5859`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/opentaint-java-modeling.json` (`sha256:055493d33fb89490552d1e2de4d72671a215d2e0e6a394679429ba959e365efd`, normalized `sha256:055493d33fb89490552d1e2de4d72671a215d2e0e6a394679429ba959e365efd`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `java`, tier `modeling`

Outcome coverage: `reached` 6, `not-reached` 6, `inconclusive` 0, `unsupported` 12, `runner-error` 0, total 24. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 0 | 0 | 0 | 0 | 0 | 8 | 0 | n/a | n/a |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 0 | 4 | 0 | n/a | n/a |
| `interprocedural-flow` | 2 | 0 | 0 | 2 | 0 | 8 | 0 | 100.0% | 0.0% |
| `local-flow` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 0 | 0 | 0 | 0 | 0 | 2 | 0 | n/a | n/a |
| `sanitizer` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-declared-sink-negative.json` | `a45fcd8d68251045ad413abe5658f5024d156ec9cf88ffd79ccdd32765f525cd` |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-declared-sink-positive.json` | `89e68b575b3e36b2a01c30b9da7809aa779ef0c52e1b47956db1fe69ac23fae6` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-declared-source-negative.json` | `311b9ec7405e8412519b1efedd3d0c461ba7fbb688659446c2202d5f7009e6b4` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-declared-source-positive.json` | `748e2bbee076a6a5de786225d3a89d1fbb8cffad4479af99bb4d1b6fb3d8d64a` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-entrypoint-parameter-negative-unsupported.json` | `29428ab5170717f02c3f500cea30e084c390f294baa092bb5baf87aec8b38342` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-entrypoint-parameter-positive-unsupported.json` | `2f87c19d7bbb025525be96c899155bf5d8f97ef74a0359e5419bcaeb58d90387` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-entrypoint-selectivity-negative-unsupported.json` | `99a99782eee7a8caaa23d6efd581df5f7782cde920f6920c6b8c3f503c0c91b4` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-entrypoint-selectivity-positive-unsupported.json` | `147a9dd30ab085695942b10afcafbc170b04fbdd93b46fe926cd2b78c5346974` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-opaque-propagator-negative.json` | `6879126498d610afcb12b6c3327d7886bfd46edfc43f569f6f1ce19260aea928` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-opaque-propagator-positive.json` | `f04d9c8d85b77b3a8226080bfb2ba5f622159e1b52d810b7bf5797f79108b041` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-propagator-position-negative.json` | `768cc98ba56a5da3e7aaad2975c6671c92124ecfa78de4cc081489dc1590d2ea` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-propagator-position-positive.json` | `349fd9f0c3713e936a0a3177c7f48e7eb4c5d31abc2b15f7c9536377456ca70d` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-sanitizer-kill-negative.json` | `cf7d0cf5821b51cd6c9f3d3dca75a724c0c5cb2b0ac3892cc652f84d8fb3dd5e` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-sanitizer-kill-positive.json` | `e98ef574aefcce1c41ebcdeb9855c26dba820397359c34759ee51e6d21e54a73` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-sanitizer-selectivity-negative.json` | `114fd7799bf862046615153a06217f46c53d6ee30bab7cfb6eaa3fd4024c279e` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-sanitizer-selectivity-positive.json` | `da330e45631daa907e3048d95c5c7c689d63c70dd8718afa1a0f3f86089738ff` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-store-roundtrip-negative-unsupported.json` | `2a654e91208cd8bb4ce51d3c6d2dc9c4e20835e1ac553e42b15e5193af40a5fb` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-store-roundtrip-positive-unsupported.json` | `b2934bed5f18e8cd8aaa494559cae840c1a8a384726b6d74cdf49412cb64400a` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-store-separation-negative-unsupported.json` | `03498f9bcda7004b5d8735016cf79886a34903b5d784b0ec122903f2726103a8` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-store-separation-positive-unsupported.json` | `0ec79a202a2d4eaf0a8ac4372861f25205c18fd358e9640804a8aa990454b7e6` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-summary-field-negative-unsupported.json` | `37f25b806ddffc9c010498088a22974c0f8cfa0d8e687bea70cec7b88401d469` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-summary-field-positive-unsupported.json` | `5fa25dea3fc2a0e86f8ecfbfecfd16ce93c96887dfd601432196a093b781075e` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-summary-through-negative-unsupported.json` | `ce790faba83770bc0d2bd6f42eb7a1147b13d51c0dc850fee1c2a259007067f3` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-summary-through-positive-unsupported.json` | `03a0ac3ed26e144f0d74b4d95e023f54a14bfded9dd6c46e93d70f1452b7ab76` |

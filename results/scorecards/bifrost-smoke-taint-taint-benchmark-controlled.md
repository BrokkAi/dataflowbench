# Scorecard `bifrost-smoke-taint-taint-benchmark-controlled`

Adapter `bifrost-smoke`: `bifrost` `bifrost 0.16.0` (build `e9c1103f2e2af93cd645de4d832b74bd80131016`, adapter version `0.1.0`, configuration `2c5ababd371ee6b9f4f0596c570d2378aea79cc2e21c8a3e7e0eb0a195f63911`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/bifrost-smoke.json` (`sha256:471f3d243bc5b65d92d9ac846c5973979982e8595bbc303eaa85cec903c47bdc`, normalized `sha256:471f3d243bc5b65d92d9ac846c5973979982e8595bbc303eaa85cec903c47bdc`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `c`, tier `core`

Outcome coverage: `reached` 1, `not-reached` 1, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `local-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-c-direct-negative.json` | `c05419b913fd7445f67b9f05a9ddda3326b4eb07d90d5700010f4946593d177e` |
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-c-direct-positive.json` | `c16d77c94206ef4efae76fd258067a24be4b9003d269b153f70032a2ed145bd4` |

## Language `cpp`, tier `core`

Outcome coverage: `reached` 1, `not-reached` 1, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `local-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-direct-propagation` | `dfb-taint-cpp-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-cpp-direct-negative.json` | `2d1b76caeeadfba36a14108ded655514839ea0aa24b029582dab32d809dd0903` |
| `dfb-template-direct-propagation` | `dfb-taint-cpp-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-cpp-direct-positive.json` | `62e57fb610c518b12d8d708daf23eee12a7a21ac78b72d383c29926278872711` |

## Language `csharp`, tier `core`

Outcome coverage: `reached` 1, `not-reached` 1, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `local-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-direct-propagation` | `dfb-taint-csharp-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-csharp-direct-negative.json` | `f56fb288e98ccdd63fa1ecfa813c4bc0fdf302282c783c161ebbb498fbd4e6be` |
| `dfb-template-direct-propagation` | `dfb-taint-csharp-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-csharp-direct-positive.json` | `752a50013cc4aca6104ef61341055412ea930ae1249e219a4c520cf8267a0592` |

## Language `go`, tier `core`

Outcome coverage: `reached` 1, `not-reached` 1, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `local-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-direct-propagation` | `dfb-taint-go-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-go-direct-negative.json` | `04f198e4141687c87e3bb175f5f75b8da315f2d875da27edf1d87158b0329546` |
| `dfb-template-direct-propagation` | `dfb-taint-go-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-go-direct-positive.json` | `f0ad8b6d582241a67b68d543babc5ddd03d80e33d77477bf4ec4b1a728ff0408` |

## Language `java`, tier `calibration`

Outcome coverage: `reached` 1, `not-reached` 0, `inconclusive` 0, `unsupported` 1, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

Calibration cases exercise schemas and adapters; they do not contribute to a correctness score.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-modeled-external-summary` | `dfb-taint-java-modeled-external` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-modeled-external.json` | `01be675e06e4fa5eabdeb5725a1e06efa319ac6156f2e492cd1689c69e29caf0` |
| `dfb-template-one-hop-relay` | `dfb-taint-java-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-one-hop-positive.json` | `a8a568242682f387761ef68cdef81d540ee31720f4546a524106347be02dec20` |

## Language `java`, tier `core`

Outcome coverage: `reached` 16, `not-reached` 16, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 32. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `context-sensitivity` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `exceptional-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |
| `flow-sensitivity` | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 5 | 0 | 0 | 5 | 0 | 0 | 0 | 100.0% | 0.0% |
| `interprocedural-flow` | 4 | 0 | 0 | 4 | 0 | 0 | 0 | 100.0% | 0.0% |
| `local-flow` | 8 | 0 | 0 | 8 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `path-sensitivity` | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-alias-propagation-separation` | `dfb-taint-java-alias-propagation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-alias-propagation-negative.json` | `6e0117694a78b9a788bd11f0f0a5beec148a6ed32dbd5b3d9e99562a9f6d257d` |
| `dfb-template-alias-propagation-separation` | `dfb-taint-java-alias-propagation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-alias-propagation-positive.json` | `ba62587c88ef9dad71b6f2b5134581f196dfc1981acbbfa4f5441ef954e3bea0` |
| `dfb-template-argument-position-separation` | `dfb-taint-java-argument-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-argument-position-negative.json` | `39f8b4f6eeed6bdc6bb378babba9a7db07bc6de93906e5027855af62845cc031` |
| `dfb-template-argument-position-separation` | `dfb-taint-java-argument-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-argument-position-positive.json` | `bc402d12b9743237449d493fae05ecc48181762ba406f09ba99eebdc9d3455e3` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-java-expression-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-expression-negative.json` | `092f97d14a123115b1a0a01906fb6250f8d34bf216cf43064f8bc7752f89eca2` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-java-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-expression-positive.json` | `41aaafb598bd847abdd0047489925cbef85ecd0d82f4fbbd51231d3c7ce792f2` |
| `dfb-template-array-element-separation` | `dfb-taint-java-array-element-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-array-element-negative.json` | `52598276462ae2c2ad72e72f031e8c1a948fae4e75383ad7d106b7e4612c0eb4` |
| `dfb-template-array-element-separation` | `dfb-taint-java-array-element-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-array-element-positive.json` | `1d2f698ae1aba96d44b1b65f423198a81d010bce811202bfc500bf8e6f00d52e` |
| `dfb-template-branch-join` | `dfb-taint-java-branch-join-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-branch-join-negative.json` | `fdb15cec02cb8cf3c4d4dd0f78c0b99a58a6039c3596d346e1e7ca34df8920fd` |
| `dfb-template-branch-join` | `dfb-taint-java-branch-join-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-branch-join-positive.json` | `572d903fc1e30d50b6fd299ab1480ce1baca1367fbc56764fb8230d65be7d440` |
| `dfb-template-call-context-separation` | `dfb-taint-java-call-context-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-call-context-negative.json` | `e8d65430ef1c51532cfe5878a163ba3c2eabfa88db36e6d358b53457cb57528a` |
| `dfb-template-call-context-separation` | `dfb-taint-java-call-context-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-call-context-positive.json` | `6b0e269baf78ff0f48e177ff409bfb85d2a2292da70df8fd31b8a7f23da0367c` |
| `dfb-template-direct-propagation` | `dfb-taint-java-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-direct-positive.json` | `ce503ea092f7f8e70d5d44ed908a3574fe40f9e27faa4dc68212464649a19b28` |
| `dfb-template-direct-propagation` | `dfb-taint-java-explicit-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-explicit-negative.json` | `2eb1bbdccc354f2860cc0c2e2c56ffca0894aab85b9bbb7f388b010962bb5f97` |
| `dfb-template-exception-catch` | `dfb-taint-java-exception-catch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-exception-catch-negative.json` | `bd3da0dfa232a88fd0c7701ed8170bab508fd28176eac3e941fb9fc6166ca733` |
| `dfb-template-exception-catch` | `dfb-taint-java-exception-catch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-exception-catch-positive.json` | `26989fe68e526e67dac9e7591aa2c161c4e5a3e1cfa83bc983ae32e3a7c28ecc` |
| `dfb-template-infeasible-branch` | `dfb-taint-java-infeasible-branch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-infeasible-branch-negative.json` | `2b3606cfb62ecefcfd59cce5b498d297e0e2d1132a1ec9db0459f8dd48e78b49` |
| `dfb-template-infeasible-branch` | `dfb-taint-java-infeasible-branch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-infeasible-branch-positive.json` | `5804be149c22cb05c5e42091123017d7f290eb8859596373532de063ffadaac1` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-java-local-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-local-chain-negative.json` | `d293bf527161b3d1b5598a5aee03093f5b7eb47d5818bafe5e05029d997a1e06` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-java-local-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-local-chain-positive.json` | `2cee77d17f852eb0846aff56f46a95ad9cba2e164b7a9ff2aa83a94db71a685a` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-java-local-overwrite-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-local-overwrite-negative.json` | `008c3c5249833028e0297bb289c7fa00cf9e90b913c7b4af88420c4a7fd5ffbc` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-java-local-overwrite-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-local-overwrite-positive.json` | `261b2cd4879982a0929f50bd1cfc8d7194cafd49d62cedd800a92a4fa3f74b04` |
| `dfb-template-loop-carried-kill` | `dfb-taint-java-loop-carried-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-loop-carried-negative.json` | `d7bc709c85574a5ee77e3215e61dc64bfdb730294ae31219a91b34b53eaf1dfc` |
| `dfb-template-loop-carried-kill` | `dfb-taint-java-loop-carried-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-loop-carried-positive.json` | `f728ec26980752506987127c06a23de446939d28590a3db251f2a6077762c284` |
| `dfb-template-object-separation` | `dfb-taint-java-object-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-object-separation-negative.json` | `2d19f195507b3bf1bfa24db3fd667508bddb16835807a3b9fa2b5cfed3ae98cc` |
| `dfb-template-object-separation` | `dfb-taint-java-object-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-object-separation-positive.json` | `ed7298506b513de20a2fe32f1a62af992f656bca376d73d19258e8196e5c04d4` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-java-return-relay-one-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-return-relay-one-hop-negative.json` | `0a87e60775760d398026870d724e9ffecec78880280c4a60d09f073e31f0dd8a` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-java-return-relay-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-return-relay-one-hop-positive.json` | `7e74b6b7cd5ce5b6d894e9a3b8e3043a3f3061e1a1f5919a0820cfea356e04e8` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-java-return-relay-two-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-return-relay-two-hop-negative.json` | `af8a853008039eea3e5f4426ecb75e445da16d14802e6ab938a41f175200b9d1` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-java-return-relay-two-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-return-relay-two-hop-positive.json` | `b4f8f0c41a4a4313383ceb183369e4a7f09362ae591cb1b005464ab40c16ba15` |
| `dfb-template-same-object-field-separation` | `dfb-taint-java-same-object-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-same-object-field-negative.json` | `eca81c861bf42dbce4a15a67f4b6c84cfda71293f6ae1da581b76cf3e267d62d` |
| `dfb-template-same-object-field-separation` | `dfb-taint-java-same-object-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-java-same-object-field-positive.json` | `cd718a2ad7d10ad4c5a84d8c3af494b26c76acd36e495fa3d7e369d67cd316f7` |

## Language `javascript`, tier `core`

Outcome coverage: `reached` 16, `not-reached` 16, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 32. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `context-sensitivity` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `exceptional-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |
| `flow-sensitivity` | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 5 | 0 | 0 | 5 | 0 | 0 | 0 | 100.0% | 0.0% |
| `interprocedural-flow` | 4 | 0 | 0 | 4 | 0 | 0 | 0 | 100.0% | 0.0% |
| `local-flow` | 8 | 0 | 0 | 8 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `path-sensitivity` | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-alias-propagation-separation` | `dfb-taint-javascript-alias-propagation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-alias-propagation-negative.json` | `bba410e97034229a06666d7af6c0c57d2b064d29a9e0c9e53cf6247aa5e5d836` |
| `dfb-template-alias-propagation-separation` | `dfb-taint-javascript-alias-propagation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-alias-propagation-positive.json` | `92146a542f0994eb71ec02e0063f19c38667bd3708655f1379a7e7dccb689047` |
| `dfb-template-argument-position-separation` | `dfb-taint-javascript-argument-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-argument-position-negative.json` | `a159c8c18b10a66374ee7bc196a3c8a14c3149b8176e44c2677aa6aaa4cd130b` |
| `dfb-template-argument-position-separation` | `dfb-taint-javascript-argument-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-argument-position-positive.json` | `b1cd7e539ed0fe7af768ec608c9cbcef7c54be61d3092c35ca944dd879ffbf18` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-javascript-expression-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-expression-negative.json` | `eb10db73cdbffccdaa398cc06b5195fcfef214293cbc5026da607ed9d600cec7` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-javascript-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-expression-positive.json` | `5b6417fa620f5836dda71fb605aed84af3f5a838dbffe4f7dcf634452de49e79` |
| `dfb-template-array-element-separation` | `dfb-taint-javascript-array-element-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-array-element-negative.json` | `d1d33e2730f0aca779933ae26ba170385a374ea2b217b71e8f59d2db459095a3` |
| `dfb-template-array-element-separation` | `dfb-taint-javascript-array-element-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-array-element-positive.json` | `b49e4cbc7179e290bba1615235e5279535236db4c17a3a1560526912c23a81d6` |
| `dfb-template-branch-join` | `dfb-taint-javascript-branch-join-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-branch-join-negative.json` | `581fbeebf5f13689061119582053ef9bdb1022d64b61b0539a2ef1d079d8684a` |
| `dfb-template-branch-join` | `dfb-taint-javascript-branch-join-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-branch-join-positive.json` | `a20076822a5a11b1ca5606771ef5517c77121971d515361fcc30484637d6bd7d` |
| `dfb-template-call-context-separation` | `dfb-taint-javascript-call-context-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-call-context-negative.json` | `c095d14aad23fa1d76297ee58c3d4b16ac868fdf44e9fa3e763e583bde861a5b` |
| `dfb-template-call-context-separation` | `dfb-taint-javascript-call-context-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-call-context-positive.json` | `eae74e0f7b19a4148a4718b93ecafaf27175b0d01e3cb44ec3700837a46b084f` |
| `dfb-template-direct-propagation` | `dfb-taint-javascript-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-direct-negative.json` | `4e76558fe2d068bcf207830a9037911e8e5bdf734510f759adc2a9e9b38b8da8` |
| `dfb-template-direct-propagation` | `dfb-taint-javascript-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-direct-positive.json` | `7cde28417dda2e38e5dc05b261b43bef73b6df681541e1010bc36a396d569e13` |
| `dfb-template-exception-catch` | `dfb-taint-javascript-exception-catch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-exception-catch-negative.json` | `9664114513b342cd172aec2829469b98f7cb7db0607eec2f250938ac0b3c7543` |
| `dfb-template-exception-catch` | `dfb-taint-javascript-exception-catch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-exception-catch-positive.json` | `68b617d0eb5074f8d525396d9bb6cbcab9d8b3ef8413c0adf6f4588f1e1b92a1` |
| `dfb-template-infeasible-branch` | `dfb-taint-javascript-infeasible-branch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-infeasible-branch-negative.json` | `e1faab22444767c1751773b943bec17f57dd3d49d34d45fdfeeed4b435ecfc8f` |
| `dfb-template-infeasible-branch` | `dfb-taint-javascript-infeasible-branch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-infeasible-branch-positive.json` | `75ca1767ff3c0e3247659478fc73c4ba7cbf3848dfa9e1fe860897c5e0104061` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-javascript-local-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-local-chain-negative.json` | `9b6f37d3214e372a48ebfdb54b7e451952c5c621a94031d2fee25e8aeceeb337` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-javascript-local-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-local-chain-positive.json` | `ea7ee16437580da49ce880c2a4a477b4617bba9739c198a4dac69a9e6b5cfbbc` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-javascript-local-overwrite-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-local-overwrite-negative.json` | `b16c2b2611f0d05314a1e36b1136e4ba53055d7972d275cb65d33bb555bae08d` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-javascript-local-overwrite-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-local-overwrite-positive.json` | `d2e1753b04fb77b733fc9a092590e38a1388d639a4091f928e686a3473da03f5` |
| `dfb-template-loop-carried-kill` | `dfb-taint-javascript-loop-carried-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-loop-carried-negative.json` | `a6b1c68ded81b0ea1df8577db45c38264157e0110dc9104e1bf589aedeb9e113` |
| `dfb-template-loop-carried-kill` | `dfb-taint-javascript-loop-carried-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-loop-carried-positive.json` | `0de07f7f43169cbf648badc10f1a7775dc30f65ea2c7037f4fd2a3e8f6da3f29` |
| `dfb-template-object-separation` | `dfb-taint-javascript-object-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-object-separation-negative.json` | `7cae71c7dd89a0f3de603c3cb65234c4f9792965f191f900b73dc7dca59b364e` |
| `dfb-template-object-separation` | `dfb-taint-javascript-object-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-object-separation-positive.json` | `0e0879f8cd4be508b4fbea2737fb7a8bf89d8f40500ebb23be0927a40d47b969` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-javascript-return-relay-one-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-return-relay-one-hop-negative.json` | `7c3dc849a6a691c3a44cb1a65ac389256015dbc51961474f978ab1bc9eb37c21` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-javascript-return-relay-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-return-relay-one-hop-positive.json` | `d4155287d6003be4492d230a730ed4c502a73bf101c5f868f8476aa5f66ea131` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-javascript-return-relay-two-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-return-relay-two-hop-negative.json` | `059a4a2508edae00b3e269e723ac47120aed2b990c32b75778a80dd58438a465` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-javascript-return-relay-two-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-return-relay-two-hop-positive.json` | `ac71e5d02e60ab2f40bb54fbc5e448b0a90a06e324a549cf82cb62ade49b8549` |
| `dfb-template-same-object-field-separation` | `dfb-taint-javascript-same-object-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-same-object-field-negative.json` | `f8a0c0bedf7c374eaab9135aa48b1de969b272f1b47db6e15b681a8480d9c514` |
| `dfb-template-same-object-field-separation` | `dfb-taint-javascript-same-object-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-javascript-same-object-field-positive.json` | `52685ed3a6d087402ecd2acf82adefe54510648d969e6edd317a95789242bfd3` |

## Language `kotlin`, tier `core`

Outcome coverage: `reached` 1, `not-reached` 1, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `local-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-direct-propagation` | `dfb-taint-kotlin-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-kotlin-direct-negative.json` | `5abe5451f52dddbd984bf1e780644151ce09d15fcc7e0c9ea449dd6a1c1e904e` |
| `dfb-template-direct-propagation` | `dfb-taint-kotlin-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-kotlin-direct-positive.json` | `1a06bea9da3e43dd9ba486cb4bf24a97fac8ba33789861a2b82a4c0531245ea1` |

## Language `php`, tier `core`

Outcome coverage: `reached` 1, `not-reached` 1, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `local-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-direct-propagation` | `dfb-taint-php-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-php-direct-negative.json` | `5ee2e2349cdb735cc9f1eed4ecd4c8d6c7244c0a628bf59385ba9886c939fc7b` |
| `dfb-template-direct-propagation` | `dfb-taint-php-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-php-direct-positive.json` | `8139c0d793a82d50ee851dd042d8fd2fd5e00fbcae066f82687e59dbdca133da` |

## Language `python`, tier `core`

Outcome coverage: `reached` 16, `not-reached` 16, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 32. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `context-sensitivity` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `exceptional-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |
| `flow-sensitivity` | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 5 | 0 | 0 | 5 | 0 | 0 | 0 | 100.0% | 0.0% |
| `interprocedural-flow` | 4 | 0 | 0 | 4 | 0 | 0 | 0 | 100.0% | 0.0% |
| `local-flow` | 8 | 0 | 0 | 8 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `path-sensitivity` | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-alias-propagation-separation` | `dfb-taint-python-alias-propagation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-alias-propagation-negative.json` | `743c76e0b20255c609ed9b2bacbd40a46d2690fc2f4426aec0ef92ce9e6b5101` |
| `dfb-template-alias-propagation-separation` | `dfb-taint-python-alias-propagation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-alias-propagation-positive.json` | `912e175da718d0a52d68a03ad76ea99adc32e50f929d08870ffc2b3a360c5e40` |
| `dfb-template-argument-position-separation` | `dfb-taint-python-argument-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-argument-position-negative.json` | `babc70ace28996340272e1368b607a105358d2fa218ddf647388affe2d2a5df8` |
| `dfb-template-argument-position-separation` | `dfb-taint-python-argument-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-argument-position-positive.json` | `c0d3d1d8fb0d1533bb6d2003d38f0ae0c1525080e8254effcd76e2433044cdec` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-python-arithmetic-expression-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-arithmetic-expression-negative.json` | `e38731b0e1cb85b8964aedba38029c1c005e71717a930670fec8daaadf6890c8` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-python-arithmetic-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-arithmetic-expression-positive.json` | `b4fe135fcc1449f247dc690bf166ef136560b7fd4e599cecc71562006f5e0e10` |
| `dfb-template-array-element-separation` | `dfb-taint-python-array-element-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-array-element-negative.json` | `fd39be1596c6dd64ad5588ca7e75f2776f0378ec42b44eee4b48f12f44e39620` |
| `dfb-template-array-element-separation` | `dfb-taint-python-array-element-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-array-element-positive.json` | `0e6434cefb4cfdcccb9fd1efe0ce07b0456bf9196c572a044a5f32bf7a46027c` |
| `dfb-template-branch-join` | `dfb-taint-python-branch-join-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-branch-join-negative.json` | `d4a63cf377a750e6354efd25304494912823d9af74cd98cabf9e5b612c3f9cdf` |
| `dfb-template-branch-join` | `dfb-taint-python-branch-join-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-branch-join-positive.json` | `8a9e8766528ed73b878916c6dea9526fa8227216d499702b220e6d8ecc2ece24` |
| `dfb-template-call-context-separation` | `dfb-taint-python-call-context-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-call-context-negative.json` | `8c887527e4c20a39ed6d87cb444f7ff88aaa03b1abb4d4f183040b05a1ee7fce` |
| `dfb-template-call-context-separation` | `dfb-taint-python-call-context-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-call-context-positive.json` | `da999b70c753824d521ae22d0ced9ffdbb98d3668ce891451f37cf6427a04b15` |
| `dfb-template-direct-propagation` | `dfb-taint-python-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-direct-negative.json` | `e401c7423dc3ee9281a7b1e9ad5c8ce9df0eb903f668ab080de6950e63b1602b` |
| `dfb-template-direct-propagation` | `dfb-taint-python-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-direct-positive.json` | `cfe3308ef33021036890a54d6d1c9c7196bf70d4b335400815ade7beebaafb0f` |
| `dfb-template-exception-catch` | `dfb-taint-python-exception-catch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-exception-catch-negative.json` | `ea3ab4c1758d3f1789a5187931b3f93babee842ca6fb4c1555fafdb900960f7b` |
| `dfb-template-exception-catch` | `dfb-taint-python-exception-catch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-exception-catch-positive.json` | `cffe4d34161b3fcd48a1c9c376a6a8f6ee1fd4235174f8200d708af83cbd6158` |
| `dfb-template-infeasible-branch` | `dfb-taint-python-infeasible-branch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-infeasible-branch-negative.json` | `72ae3dcd534bfe4edff84c0f05d23e3768dfea7dbfb953d05a9811247aa37a5d` |
| `dfb-template-infeasible-branch` | `dfb-taint-python-infeasible-branch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-infeasible-branch-positive.json` | `359e4e44fd4b1fa5257ba3cae53b689e82f661c2d6bd2589498c00e7fa063a1c` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-python-local-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-local-chain-negative.json` | `47df702e2344cdde093767e4877222b83b47470cd4198457c5e43b9cae704b90` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-python-local-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-local-chain-positive.json` | `dc30891971b8299ee41defb5ce0148af779e89fc53fd67ceddf21e48d682726f` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-python-local-overwrite-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-local-overwrite-negative.json` | `12bd586536ad05c90f4312a82da823a4e74333348b1dfb34b738260a73ce852e` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-python-local-overwrite-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-local-overwrite-positive.json` | `0e5e94ebf76ba2407dbec0e992791d4a8ffcad0ba48878118e59eb75e2561a10` |
| `dfb-template-loop-carried-kill` | `dfb-taint-python-loop-carried-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-loop-carried-negative.json` | `b5fa1940757d857396241fb5ce675ab11720f9d4d37b4ba85e4e6da89a4369e2` |
| `dfb-template-loop-carried-kill` | `dfb-taint-python-loop-carried-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-loop-carried-positive.json` | `9f48a40abad0c47f2a95cae803aa86f61d14b5f759720c5634f5f33345c77a08` |
| `dfb-template-object-separation` | `dfb-taint-python-object-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-object-separation-negative.json` | `1fd3344b2cbe08c55c0f94ce07f76169e1a33e1c42b2c75ddb86f93bfde40488` |
| `dfb-template-object-separation` | `dfb-taint-python-object-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-object-separation-positive.json` | `3b33315a8dc857937bee73646d59a05057840987c52cae37e9c6f6bed6f26abc` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-python-return-relay-one-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-return-relay-one-hop-negative.json` | `a0a81bca7a38e7ac4ccfa06a9ad90d2a4ff37511ac692277fc7d1c845d846f7a` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-python-return-relay-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-return-relay-one-hop-positive.json` | `adc85160fe8d52577a3f1a001c4bb7bcf8112b5b5d580c3f6c96ca1afbe41e15` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-python-return-relay-two-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-return-relay-two-hop-negative.json` | `8eec98e50383b2cedc5e238e700fc2a6832d274f444857c9dd8fb400843b0e86` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-python-return-relay-two-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-return-relay-two-hop-positive.json` | `ff954726a530b0e400c30574125ea453c1284898afbeebf2aec5c4efac9f422c` |
| `dfb-template-same-object-field-separation` | `dfb-taint-python-same-object-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-same-object-field-negative.json` | `37cefc0d524dd67cf75126440a9234ba2c251810750f45c9807800f349d5d4fb` |
| `dfb-template-same-object-field-separation` | `dfb-taint-python-same-object-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-python-same-object-field-positive.json` | `5b0190a7760cbf17eee6ecbfc6df1c36daa8619b5f0ce6f9fd1715feedf860bf` |

## Language `ruby`, tier `core`

Outcome coverage: `reached` 1, `not-reached` 1, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `local-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-direct-propagation` | `dfb-taint-ruby-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-ruby-direct-negative.json` | `dcc725a3c31823bbef20064cec55c8d5e0ff34645e8adcfebce2db727c3bd7a2` |
| `dfb-template-direct-propagation` | `dfb-taint-ruby-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-ruby-direct-positive.json` | `989fb405cbe6c60852b14613f76e45619cbbc803e7902b562ecac5bec7d3230c` |

## Language `rust`, tier `core`

Outcome coverage: `reached` 1, `not-reached` 1, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `local-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-direct-propagation` | `dfb-taint-rust-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-rust-direct-negative.json` | `e7f8df53324003c3576c2e94025c334d9ff3da21e215ea8503856b01beb6f3b8` |
| `dfb-template-direct-propagation` | `dfb-taint-rust-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-rust-direct-positive.json` | `5d45fa27f998562217719b4bafc7797a99077689b84c302d84a5250d597e3805` |

## Language `scala`, tier `core`

Outcome coverage: `reached` 1, `not-reached` 1, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `local-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-direct-propagation` | `dfb-taint-scala-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-scala-direct-negative.json` | `4682ea229a748cb9b00e3cb015bf88e7c89db55710e377205f984c6595e29d7a` |
| `dfb-template-direct-propagation` | `dfb-taint-scala-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-scala-direct-positive.json` | `a59d8535d1fae7e25e212b80e73a2c5d20463289a71fbc0525043297c1a7f636` |

## Language `typescript`, tier `core`

Outcome coverage: `reached` 1, `not-reached` 1, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `local-flow` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-direct-propagation` | `dfb-taint-typescript-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-typescript-direct-negative.json` | `6ab5ed4c391e1af02b3dbee802966a2fec020e556a9aa814f2ce1be47642ed9d` |
| `dfb-template-direct-propagation` | `dfb-taint-typescript-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost/dfb-taint-typescript-direct-positive.json` | `8181eda0b8d9c3c3de245da7dc71ff34908e2a76fe0156c109481e6be6780752` |

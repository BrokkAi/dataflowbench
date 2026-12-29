# Scorecard `bifrost-smoke-taint-taint-benchmark-controlled`

Adapter `bifrost-smoke`: `bifrost` `bifrost 0.17.4` (build `747382f2fe1d435ecf3aa337b9944b0a904f7c8a`, adapter version `0.1.0`, configuration `2c5ababd371ee6b9f4f0596c570d2378aea79cc2e21c8a3e7e0eb0a195f63911`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/bifrost-smoke.json` (`sha256:96e5230e6909d3b2a626d57aad0f30f27d7e8c2f14a3be6743bce230cd2b62b0`, normalized `sha256:96e5230e6909d3b2a626d57aad0f30f27d7e8c2f14a3be6743bce230cd2b62b0`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-c-direct-negative.json` | `831558282e318a9a4500ad75eedbc07f0528c73856612ffaba8033a2cdf4fa3a` |
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-c-direct-positive.json` | `e71a0d8b3838155df722edb144835b7e5d31958d5b8884db21f3f228cc132e0b` |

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
| `dfb-template-direct-propagation` | `dfb-taint-cpp-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-cpp-direct-negative.json` | `bf70b904d23cc0a8bd3fb8f998af28033e8f795dfce82043f45537755d9d2eff` |
| `dfb-template-direct-propagation` | `dfb-taint-cpp-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-cpp-direct-positive.json` | `a3ce6323e6191152539e1045573956a7b41c5e5ef059a24e9435119ca299eced` |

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
| `dfb-template-direct-propagation` | `dfb-taint-csharp-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-csharp-direct-negative.json` | `c3c5fe55ff035e3326a471226f953ea0adfe5c42c4d0a5def45e9e437a0d3a41` |
| `dfb-template-direct-propagation` | `dfb-taint-csharp-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-csharp-direct-positive.json` | `bc91f17a94d65c3992503c02477027340b86ff647f2880c25f1760315642e87b` |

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
| `dfb-template-direct-propagation` | `dfb-taint-go-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-go-direct-negative.json` | `bdf714c761c47a615724ed98e52f4e25d1bc39f9709dfa32f6246e4e817f2cf6` |
| `dfb-template-direct-propagation` | `dfb-taint-go-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-go-direct-positive.json` | `0d9f47d50eed82d810bbe1dc7d7793d724328f0567334fcee6fdb692c6ee8c2e` |

## Language `java`, tier `calibration`

Outcome coverage: `reached` 1, `not-reached` 0, `inconclusive` 0, `unsupported` 1, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

Calibration cases exercise schemas and adapters; they do not contribute to a correctness score.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-modeled-external-summary` | `dfb-taint-java-modeled-external` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-modeled-external.json` | `01be675e06e4fa5eabdeb5725a1e06efa319ac6156f2e492cd1689c69e29caf0` |
| `dfb-template-one-hop-relay` | `dfb-taint-java-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-one-hop-positive.json` | `6a45613eb269ecee9fcbd945c6a4e648706d9b293644b1a7b60e46697e36c26b` |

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
| `dfb-template-alias-propagation-separation` | `dfb-taint-java-alias-propagation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-alias-propagation-negative.json` | `b4949bbe66be9596b25e629119f7535d9018b233824b694fb67b8be3d0d85708` |
| `dfb-template-alias-propagation-separation` | `dfb-taint-java-alias-propagation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-alias-propagation-positive.json` | `61f4161239bf87b5455683e32b31eda7b639b3423f3121cec7b4be229da3676a` |
| `dfb-template-argument-position-separation` | `dfb-taint-java-argument-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-argument-position-negative.json` | `0af56f2d72b154ebd290318969e3bfeab134ac3ec6907c8cc0c3d2e1b62c0925` |
| `dfb-template-argument-position-separation` | `dfb-taint-java-argument-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-argument-position-positive.json` | `fb455bc5b655945bbd92ee2d36837e0af1d0106115e89f622a4679fbdcae88d5` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-java-expression-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-expression-negative.json` | `2caddd63716c5697f53d6d0ccb131c4cc02152ac1d172991c8b105be26ec67be` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-java-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-expression-positive.json` | `176e7ec23ec62392558dd3f18ad999cc773492139c8d6663fc9a1de6557fcf2d` |
| `dfb-template-array-element-separation` | `dfb-taint-java-array-element-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-array-element-negative.json` | `da0f67d4ab39c147d27aaca5d25279dce7d39592cff6067116f7aeafe5c6441c` |
| `dfb-template-array-element-separation` | `dfb-taint-java-array-element-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-array-element-positive.json` | `9a65117f2b4283739107317c22018346ff130549929b9fbb00964f5a7502228b` |
| `dfb-template-branch-join` | `dfb-taint-java-branch-join-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-branch-join-negative.json` | `2782fe03b1caa1ae203a2cba1535810fdb54435fc2a355507eb8a054eae91cd0` |
| `dfb-template-branch-join` | `dfb-taint-java-branch-join-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-branch-join-positive.json` | `77f5a0d9f9fc8ae3e84f50981f798d3dd388878abd8d7a120acde46ba71745b4` |
| `dfb-template-call-context-separation` | `dfb-taint-java-call-context-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-call-context-negative.json` | `cba42acafce90fc0d27f2f340a5c80fb01d82b333e9f74c78fae1c01ad810d7a` |
| `dfb-template-call-context-separation` | `dfb-taint-java-call-context-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-call-context-positive.json` | `3de8898f0f8e13630093b2b8fb2447853ac84f025bd2d4de2745d0aeaf89a6c2` |
| `dfb-template-direct-propagation` | `dfb-taint-java-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-direct-positive.json` | `c779c985bbb4c049a00ce1a1fa3e5c9c905606b95b51981a83c41816b81cfa5e` |
| `dfb-template-direct-propagation` | `dfb-taint-java-explicit-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-explicit-negative.json` | `541e238785f0200d054518045a878e23fdf87057ebe14b9e3208dc30ba1e11d8` |
| `dfb-template-exception-catch` | `dfb-taint-java-exception-catch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-exception-catch-negative.json` | `b968cfdad977a550f4a39ba04967b584a871e67252d7461c2829c010f3a94fee` |
| `dfb-template-exception-catch` | `dfb-taint-java-exception-catch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-exception-catch-positive.json` | `002e71d0354b6662da24cf4695592b48f00c6701b0c67822ce8f5f64c8d728d9` |
| `dfb-template-infeasible-branch` | `dfb-taint-java-infeasible-branch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-infeasible-branch-negative.json` | `8bab654d6267acfbb6f9a6a9bf180974250608157a00cd8e364a8b89dad0f2ac` |
| `dfb-template-infeasible-branch` | `dfb-taint-java-infeasible-branch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-infeasible-branch-positive.json` | `4b8d60e907670099cfddf2154d635805972814caf49065a73bf7bd8b180ccb82` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-java-local-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-local-chain-negative.json` | `aa6ee7578f8c7562e4b5c98013bb2fffd6a3a845e3fc2635b33951d23bfa239a` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-java-local-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-local-chain-positive.json` | `39d4c506f6f00a4fc06fd8083bb1ad9c024cd83f86f73cba1caa459d8967d7fd` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-java-local-overwrite-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-local-overwrite-negative.json` | `3c72027f94795738126e78c4246c4aab01351ce1af9af254c449788a47793fe4` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-java-local-overwrite-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-local-overwrite-positive.json` | `ce1dec03be4634ebea34a50e0807f68e6952db8296dfaaf26f55b6c731fcfad7` |
| `dfb-template-loop-carried-kill` | `dfb-taint-java-loop-carried-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-loop-carried-negative.json` | `637efcdf87d61a8a24bbfff416f222856ed78b66e7e71e1ba8787910b8713557` |
| `dfb-template-loop-carried-kill` | `dfb-taint-java-loop-carried-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-loop-carried-positive.json` | `19391913b4064f4687ab04cfabc42916d7f3c33b4e1569cf46698cc128da24ed` |
| `dfb-template-object-separation` | `dfb-taint-java-object-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-object-separation-negative.json` | `0f0896048e35396d6100667f856e3fccaf77144d759eeed621d91498418d63c8` |
| `dfb-template-object-separation` | `dfb-taint-java-object-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-object-separation-positive.json` | `08622a33af882589399fbe77f7206101352e133136bc66c881f2347a96f79fe2` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-java-return-relay-one-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-return-relay-one-hop-negative.json` | `7cb828c93079437f64aa2493ec4320aae7f704fbe2ef1a5a3a6a0a59433c3140` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-java-return-relay-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-return-relay-one-hop-positive.json` | `d6375ef9ce94ddc1cc2cae7860bec129e67ea3f7bad00a70a9cfa1a027a5fcb6` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-java-return-relay-two-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-return-relay-two-hop-negative.json` | `60ca58448c64be8e653f6c71a16e3de4fbbfc82a9f84c8b2f041fc4ec237a71e` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-java-return-relay-two-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-return-relay-two-hop-positive.json` | `3e263b577ab3b56633e11dfd2ec5eb864aba793a0fe7b6bda98e126de2c524c1` |
| `dfb-template-same-object-field-separation` | `dfb-taint-java-same-object-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-same-object-field-negative.json` | `a58e56964d591320538c0978303d8253771a8db39156dc288fd397f347fd434d` |
| `dfb-template-same-object-field-separation` | `dfb-taint-java-same-object-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-java-same-object-field-positive.json` | `4fb91a47fd7d6058dca3df845e3462ffa448e8bdb6bc998306388507e4cf28da` |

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
| `dfb-template-alias-propagation-separation` | `dfb-taint-javascript-alias-propagation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-alias-propagation-negative.json` | `8fc0fd13078704c4b02507b2c733a44d99b69b1af0888f52cb37b4788ade018a` |
| `dfb-template-alias-propagation-separation` | `dfb-taint-javascript-alias-propagation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-alias-propagation-positive.json` | `ec4e142510487e98ec6c1a1097d09d36a919675449a6ce291a4f752b969250d8` |
| `dfb-template-argument-position-separation` | `dfb-taint-javascript-argument-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-argument-position-negative.json` | `70672256389181afc31977188beb900577e22467575ffa8fbd7de1697dc3d63c` |
| `dfb-template-argument-position-separation` | `dfb-taint-javascript-argument-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-argument-position-positive.json` | `84397e2b589e4b09ece282792ba39fd2effb30037ce0a0118c3ae78562b33bfc` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-javascript-expression-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-expression-negative.json` | `2378f0fa83b4b1084132cb0f1e98efcf4f54f8011d38a8633756d29770744d13` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-javascript-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-expression-positive.json` | `5cde5837f92de8faf5c9214803bb8549c138e037699f19ecfd82a0da1b721ab9` |
| `dfb-template-array-element-separation` | `dfb-taint-javascript-array-element-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-array-element-negative.json` | `0a827212c481b8d1e34c0f67733f8dbe9be24034aedce8573a8ca9e1483c2605` |
| `dfb-template-array-element-separation` | `dfb-taint-javascript-array-element-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-array-element-positive.json` | `15fa7b09a74c5f1b70a32787531bddaacac66fa95c53e819cad4e6e4dbff75d8` |
| `dfb-template-branch-join` | `dfb-taint-javascript-branch-join-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-branch-join-negative.json` | `8fe066c716e54dc9e1e981d5faac93098c885a46a20a1b8241089d34976e3d0f` |
| `dfb-template-branch-join` | `dfb-taint-javascript-branch-join-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-branch-join-positive.json` | `aa1923d548c624e8660bc485c99162da2d87784db25ef51bcaf276fd1618e92c` |
| `dfb-template-call-context-separation` | `dfb-taint-javascript-call-context-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-call-context-negative.json` | `b38beb446d94edfc58d116130296bdd1add055fe35782edbd2f0885d4857bc0c` |
| `dfb-template-call-context-separation` | `dfb-taint-javascript-call-context-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-call-context-positive.json` | `59a8013ed2859ae9c75eee1abb2cc752c8bc69b641b55ab4806a243ad112760b` |
| `dfb-template-direct-propagation` | `dfb-taint-javascript-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-direct-negative.json` | `f22f05b2a11b71bac2cb1dd50efc20199ecc4945af0a9e1fcdece43c7f38bd35` |
| `dfb-template-direct-propagation` | `dfb-taint-javascript-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-direct-positive.json` | `fb05aa0a0b967768258bd876d4aebb2d698a67e2220f8af8778f9bd47a7a4dcb` |
| `dfb-template-exception-catch` | `dfb-taint-javascript-exception-catch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-exception-catch-negative.json` | `1d7119c96faecd92bac1b37fb89cef61fd1c4af7eb0c18cdf8c349cd01b34405` |
| `dfb-template-exception-catch` | `dfb-taint-javascript-exception-catch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-exception-catch-positive.json` | `bede5464b6bde7595d5928adc79d467e0de8b1d33f9692eb58acdf96c774e142` |
| `dfb-template-infeasible-branch` | `dfb-taint-javascript-infeasible-branch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-infeasible-branch-negative.json` | `e9b4e0048b2c24aa7ac99957085c1d07415315ab20172a3a3f0b41a9172e8d8c` |
| `dfb-template-infeasible-branch` | `dfb-taint-javascript-infeasible-branch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-infeasible-branch-positive.json` | `5c398ed428d07429f8edd7cc504886062d0e1a52ec9d5d3079802afa163921cc` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-javascript-local-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-local-chain-negative.json` | `abc66fafc92d5b5cf3a9cda12e859ab21c4623dfdc6f098594c1ecc6a7fa1105` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-javascript-local-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-local-chain-positive.json` | `fcb38fb685dc33c93b518b79c305b2b4fefed16e232529c672280c8db0ac6899` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-javascript-local-overwrite-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-local-overwrite-negative.json` | `7c552d1f404ce74ed8a9ce7c732cb6cfba89cccb8ac95b7e3d4e7ace9f28a55d` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-javascript-local-overwrite-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-local-overwrite-positive.json` | `4d64f87d470f7b7ec8e87625f8d5eb68992cf92d7bb8878ea84e5ad2ec96a44a` |
| `dfb-template-loop-carried-kill` | `dfb-taint-javascript-loop-carried-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-loop-carried-negative.json` | `835b8c4cb0ff66eea703b21896b64fc08d517f708596938812f856d3fa992de2` |
| `dfb-template-loop-carried-kill` | `dfb-taint-javascript-loop-carried-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-loop-carried-positive.json` | `81722d4a76988ed3d55ff70dcf4728d56e3e6ba81065466a59f1ac406cc68a9f` |
| `dfb-template-object-separation` | `dfb-taint-javascript-object-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-object-separation-negative.json` | `28696ec7f42f127d218d0caef1d03085b498ca0cfe5f29b116920d44436d54bf` |
| `dfb-template-object-separation` | `dfb-taint-javascript-object-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-object-separation-positive.json` | `d1834e276742beb7aebe126562884acae595d77d8bb795db4614935a1b289f5c` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-javascript-return-relay-one-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-return-relay-one-hop-negative.json` | `339a9316ddebd3f41cdf961e9110130833087eb50fa6ab428f43d747f4508ac1` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-javascript-return-relay-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-return-relay-one-hop-positive.json` | `205f6cf037d0919c71679e6046cd50f5cdc87800924ecae1b8eb3fadca870445` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-javascript-return-relay-two-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-return-relay-two-hop-negative.json` | `2b6a65ce39491a2c3f9344e336fba1780f6bb311ac9cc94d79a8208fd2649e09` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-javascript-return-relay-two-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-return-relay-two-hop-positive.json` | `9c7c7ca9cc039cfdd1104987f2f0c9c62c5ced9982bdae179276e0b6a70d9bbd` |
| `dfb-template-same-object-field-separation` | `dfb-taint-javascript-same-object-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-same-object-field-negative.json` | `2cb70fc1c680077f111a1c32a0455abe5f7423f18a164e1b54a78cb62ca715c1` |
| `dfb-template-same-object-field-separation` | `dfb-taint-javascript-same-object-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-javascript-same-object-field-positive.json` | `2623ccc049ad16d638f61d26828809faf06a66c2212837c25ef07a62a2e1f2e2` |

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
| `dfb-template-direct-propagation` | `dfb-taint-kotlin-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-kotlin-direct-negative.json` | `ba80b044836d30db9e829c32667bb759b033186a229ea629ac68a20affb47929` |
| `dfb-template-direct-propagation` | `dfb-taint-kotlin-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-kotlin-direct-positive.json` | `f2b536d6b197e958bd44268be7e9ad7b7dabec4f4b4a24c981320b7ac0807880` |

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
| `dfb-template-direct-propagation` | `dfb-taint-php-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-php-direct-negative.json` | `a6e8e0e597cae85bb43a1855b528dbf3d8a3d39edbce9f26734be8bf117db3a3` |
| `dfb-template-direct-propagation` | `dfb-taint-php-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-php-direct-positive.json` | `0d048756e1c74c22c162d694f5f714ebaaca878b56160ee6a5930593aa243e17` |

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
| `dfb-template-alias-propagation-separation` | `dfb-taint-python-alias-propagation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-alias-propagation-negative.json` | `d870ca5ea478daaab8494951531998814ebb9a66535f39e6d24828bc2e1d1303` |
| `dfb-template-alias-propagation-separation` | `dfb-taint-python-alias-propagation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-alias-propagation-positive.json` | `5db19bb1d272c66fc833c9b0326ce3f5cc6ee9aab27260b5aa5c3bf29a93ce9d` |
| `dfb-template-argument-position-separation` | `dfb-taint-python-argument-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-argument-position-negative.json` | `44934b7ba311461d3f48c88ed85c3e184e791ccb5f64b24deee4a25c62697366` |
| `dfb-template-argument-position-separation` | `dfb-taint-python-argument-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-argument-position-positive.json` | `0be896fb164ecd0192d0ba1f855c3e6c71a72c115f1ab7d340f8a3f6f1041876` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-python-arithmetic-expression-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-arithmetic-expression-negative.json` | `a75572bd50cf8015c5bc0a9fdb6d5f853c7ed680c3ce713daa06642024fcc9bf` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-python-arithmetic-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-arithmetic-expression-positive.json` | `6208bcd804d64ea53d7d13a2c9545f0000c6273cffcdb49872c3804f714a6c8e` |
| `dfb-template-array-element-separation` | `dfb-taint-python-array-element-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-array-element-negative.json` | `67e64d1c016b9d62363770b7ca7b71de833724a8826c4fb2d96e4ee8039ca98f` |
| `dfb-template-array-element-separation` | `dfb-taint-python-array-element-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-array-element-positive.json` | `3cf61f16f664cb228101d6280f2184b6a53c375c5d4e74953382b3293cbbb093` |
| `dfb-template-branch-join` | `dfb-taint-python-branch-join-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-branch-join-negative.json` | `98c6ba93be3669367de2b4f1e21c1408f5b56436e3c6c5530f15767453cda720` |
| `dfb-template-branch-join` | `dfb-taint-python-branch-join-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-branch-join-positive.json` | `787e8eb8a4366ff75389bea5e77f38e46ce571f22241e06e3ee6453cd3294e2e` |
| `dfb-template-call-context-separation` | `dfb-taint-python-call-context-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-call-context-negative.json` | `a89723ac932d3fcb5a40c37812e7555b0ff18c45bf2289b528337304bc039058` |
| `dfb-template-call-context-separation` | `dfb-taint-python-call-context-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-call-context-positive.json` | `1b876f8be04f12b6a674ccc1e6f63b6e4b6a1cbf34f010864f94395b4d88f7be` |
| `dfb-template-direct-propagation` | `dfb-taint-python-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-direct-negative.json` | `5ff67020229cc188d6fb14012f1b75077d2e1dedec636ccdc85d2da315a3b667` |
| `dfb-template-direct-propagation` | `dfb-taint-python-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-direct-positive.json` | `f4f5c4736fcc0d1b6cbc77b7e3b88e4f3e5121cceb5cb9d244ed7b549ecb0d9e` |
| `dfb-template-exception-catch` | `dfb-taint-python-exception-catch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-exception-catch-negative.json` | `667767a1bf8665a2ea7fe718c28ef39ea142db3123c6ca2ebe97e074caaa52c6` |
| `dfb-template-exception-catch` | `dfb-taint-python-exception-catch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-exception-catch-positive.json` | `cad2ef3f97968618f4255ecf80beba9adee44a952eae222dd8921d7f167ca450` |
| `dfb-template-infeasible-branch` | `dfb-taint-python-infeasible-branch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-infeasible-branch-negative.json` | `7482815a51d9f7a26256af8461e1e5d27cece1123ad5ae3d729cf6ef14ff9b80` |
| `dfb-template-infeasible-branch` | `dfb-taint-python-infeasible-branch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-infeasible-branch-positive.json` | `9c5e969132a7fdd24f6527488901e22f28f0dd3fbd1c5cbd5bc250a122fb5b03` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-python-local-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-local-chain-negative.json` | `be912e12aefda7ffc0a0a2e2d720a8f33a8273d69f9d5af06483a0966ffa7a71` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-python-local-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-local-chain-positive.json` | `d38360993b84d0ddeb30c0138e74de13e06ef4f931ccdbcd1e12d495be32dad0` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-python-local-overwrite-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-local-overwrite-negative.json` | `15f6691fd2409cef48b7853d8c4722b785f3a50fa603b2d1154b560245722207` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-python-local-overwrite-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-local-overwrite-positive.json` | `0726b913a6ddc6f6fd66726925f66910f84e200d14b49c8f4f21e9024203e401` |
| `dfb-template-loop-carried-kill` | `dfb-taint-python-loop-carried-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-loop-carried-negative.json` | `989d8e6a000312e3f9ce19b6c7f90a8c2500e9983f1e79e3b1fb5dfe462d3401` |
| `dfb-template-loop-carried-kill` | `dfb-taint-python-loop-carried-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-loop-carried-positive.json` | `38c7245a08145190a378c7c813c4b09ada82c42095c6ea1d2896b41bc88c470e` |
| `dfb-template-object-separation` | `dfb-taint-python-object-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-object-separation-negative.json` | `bf22ef1a1f80a785309f5153cdd932082c7bcbc222c6b54aa1fe6f8d3450389a` |
| `dfb-template-object-separation` | `dfb-taint-python-object-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-object-separation-positive.json` | `fe292f8d7d23bbe799df0007586c25e9d4f4426204d7d517aa8defeb0c6a7425` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-python-return-relay-one-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-return-relay-one-hop-negative.json` | `514119191b5be5b4c751f9707b433f12e20248efbdbaab47fffcbc2c767e4991` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-python-return-relay-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-return-relay-one-hop-positive.json` | `8f5d8b0a93596c2b8af375c3f27bdf9577f1fea6fa88e0fb7009f83c1d0bfc38` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-python-return-relay-two-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-return-relay-two-hop-negative.json` | `73874fca18054b0a9fd493e479a9d8d8815a4d93a882d90d9497992557f2bcca` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-python-return-relay-two-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-return-relay-two-hop-positive.json` | `f83abc506e7d0f2bea87baf430fade254f8e88014df77df282879bad922d5f9b` |
| `dfb-template-same-object-field-separation` | `dfb-taint-python-same-object-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-same-object-field-negative.json` | `d53da9be4337ec6dab918b57fa6ef69d49a2b7510e031b82bcbf3ad0eb226236` |
| `dfb-template-same-object-field-separation` | `dfb-taint-python-same-object-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-python-same-object-field-positive.json` | `23352160d8b90983af242d41714af394a03c91aa938a0fc261920cfb26cf7e07` |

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
| `dfb-template-direct-propagation` | `dfb-taint-ruby-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-ruby-direct-negative.json` | `9992f35cff83f4f5d822c44ee3788bf25ee0ebadc1016029475637fdfc1dc1a0` |
| `dfb-template-direct-propagation` | `dfb-taint-ruby-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-ruby-direct-positive.json` | `a1905ef706833587243292161fc4ba34aee83c4b60bfe94d72f68e1f58223f87` |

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
| `dfb-template-direct-propagation` | `dfb-taint-rust-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-rust-direct-negative.json` | `8a0f90bc6e183efc88e663e19ba4a975bb2198e6a9a93ba11749dc1cfd382900` |
| `dfb-template-direct-propagation` | `dfb-taint-rust-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-rust-direct-positive.json` | `a209108ffa31d56663aebbbf949df7ed399f60ba6d3c8aa37804dd7d8b00c5e6` |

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
| `dfb-template-direct-propagation` | `dfb-taint-scala-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-scala-direct-negative.json` | `4b959e68c3fcac40450048287bbbbdbd69e0c1a94b1377b9aff8496ea940c149` |
| `dfb-template-direct-propagation` | `dfb-taint-scala-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-scala-direct-positive.json` | `684ab5e28ad369f6fafaf83edce4105a38331d2aed7dd6e73412f163b8e97de8` |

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
| `dfb-template-direct-propagation` | `dfb-taint-typescript-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-typescript-direct-negative.json` | `f14871f89d480652e806013ef07ec4af3bd7a686bf74015eaed1f48390b945a9` |
| `dfb-template-direct-propagation` | `dfb-taint-typescript-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost/dfb-taint-typescript-direct-positive.json` | `09dadef7e9000c28624d593863cda6b9e87b970c354af1c63523005ca30d91ad` |

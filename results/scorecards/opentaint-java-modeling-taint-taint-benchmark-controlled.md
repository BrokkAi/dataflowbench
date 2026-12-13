# Scorecard `opentaint-java-modeling-taint-taint-benchmark-controlled`

Adapter `opentaint-java-modeling`: `opentaint` `v0.4.6` (build `opentaint-project-analyzer.jar sha256:2ca93b6c33462bdbc23ceccdc5375e1a900682b33371cd906e5214dc7c48f569; opentaint-models.tar.gz sha256:20a96a50fba9ab6f6e98e8562019e5ecbe2a77de7947981eaf6e379f04065329`, adapter version `0.1.0`, configuration `e24a41d7bba6392571d3c6622e40fab227b8f72be1150c75b3f9657098be5859`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/opentaint-java-modeling.json` (`sha256:69de89e051324b9587e60e596ff44ac7b81463f4717fc6edcb44ef2a532d9668`, normalized `sha256:69de89e051324b9587e60e596ff44ac7b81463f4717fc6edcb44ef2a532d9668`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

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
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-declared-sink-negative.json` | `052be31119ff7887b76e4a5f60c9d688491578c9e7741f311eae04eb194c00db` |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-declared-sink-positive.json` | `41f738c41a1686eec28289eb02dff3b6cbf4e8e42262c84fbc7ebd419ff2c049` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-declared-source-negative.json` | `1415ece4223b2aeab6b1e4cdae9f7e570e87da5bccd2af8cf6449ed13e9ef8a7` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-declared-source-positive.json` | `b85eebe507b0ef10a09c97e0080f65d6bf2eadafa9091eedbc7d28f6c7d90f39` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-entrypoint-parameter-negative-unsupported.json` | `e971657cce746c6424f2ca451ad95b432d39e198e7ee4d6c644fd898875e21b8` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-entrypoint-parameter-positive-unsupported.json` | `e6f0d97da85d689893eafea477a0cbff4ac6452c89f38189fba6a434dcdb470f` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-entrypoint-selectivity-negative-unsupported.json` | `23ea5f1f0a0fd7bd2a6d3483e81d749b8de7bff7c82aa8ac189c058aa5b0e714` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-entrypoint-selectivity-positive-unsupported.json` | `841501fa4a67cb573237d718ade8282d0d3dedc326a5db6d809b252756ea9eb7` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-opaque-propagator-negative.json` | `32a5de15c41bb74750217bbc007b7871a4641170435089df0d91df5c31ea99d8` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-opaque-propagator-positive.json` | `c88c2f0aeec353916e52a32cd02181e2d15eabeb0a125431ec484afa402afbd0` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-propagator-position-negative.json` | `0d46bad210b91c075d0fa642bb3ec35f772a4881a7e612e0b3456a841b050bec` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-propagator-position-positive.json` | `a8ac2f0722333ffb21465474c4a52a825b2261d188f9afdcf8c49798c5524830` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-sanitizer-kill-negative.json` | `4ddb779b286c5fe54c8e72bac6048262ed4f1ab0ba1f5c495a6e07c9caacf5d3` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-sanitizer-kill-positive.json` | `a5d3d91821a07c58a377294e75fd42e007e12a0333bedabcef900fdc0b516139` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-sanitizer-selectivity-negative.json` | `97bb199cb7c9b06f5402d61b69e0fcc29bb0f7e886e516cea2d598726fc4e7d3` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-sanitizer-selectivity-positive.json` | `61bd9f3ea82a211cae05b15b001e17df30371e35357c788dcef8ba52eb38cf1d` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-store-roundtrip-negative-unsupported.json` | `0fa25b5a116ffc707b867bf2818fb1ee4804062f73980352b65ef60aad946482` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-store-roundtrip-positive-unsupported.json` | `a8dd3fae608cab48b6df1d17fac915473bbeb6fc007557faf8e073daa2693a8f` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-store-separation-negative-unsupported.json` | `26e66c631cbdf353df1005fb89d5055b172b02b5a5b820ac34e87b40b63f6b01` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-store-separation-positive-unsupported.json` | `2c30aa3f127b667744489a405629c8fa650ef8e7e20e08b9dc5fe98090d81942` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-summary-field-negative-unsupported.json` | `36bdcb753cfddbbe97e3f9ed375c5712ea91658c5298fc38382acadc4dc4a08a` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-summary-field-positive-unsupported.json` | `b32d275ee0f6e04674e979620e56b1c66d570cd887bfd8d529c730c16b0f7087` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-summary-through-negative-unsupported.json` | `cfe9e4fb91a433cfcf760a76356ab0eecefd7f56022555ce1862bdb2facc9504` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/opentaint-java-modeling/dfb-taint-java-model-summary-through-positive-unsupported.json` | `58ea814929377d24ee8c4374e6f52e9314906b36c186de997d8bdbc8f7932c3e` |

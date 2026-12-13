# Scorecard `semgrep-python-modeling-taint-taint-benchmark-controlled`

Adapter `semgrep-python-modeling`: `semgrep` `1.188.0` (build `semgrep-oss:1.188.0`, adapter version `0.1.0`, configuration `a2eefdc01e1df0c60b7aa2ceb0967814426f9211b61b79be0cf11de92f0b9825`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/semgrep-python-modeling.json` (`sha256:cb13b5880b4d87c472e574ed66849a07d765a7a275681b21143b6e357fd4b1ee`, normalized `sha256:cb13b5880b4d87c472e574ed66849a07d765a7a275681b21143b6e357fd4b1ee`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `python`, tier `modeling`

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
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-declared-sink-negative.json` | `5133e408116efa85d9328d3b94d538797cddb42e82d1b86c18601cc7ede74691` |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-declared-sink-positive.json` | `119180889f1d43dfd19d7e43838603b323ae6760bb887c85696d5639906eefce` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-declared-source-negative.json` | `946029ecc5277e8b61d6b444cffeaca23c2d435405de4dbfa6312eecdbfb44bd` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-declared-source-positive.json` | `fe06c934d7bdce0fee14dddee24bae038123a05bd962875965c1f055181a508f` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-entrypoint-parameter-negative.json` | `b61d2382620c67a30a49bbadc8e686ce93402c2daf80fd7f7f9f1b310e30cc05` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-entrypoint-parameter-positive.json` | `217e071323b2e948dcfe617d6a3c0dd86cdef749c17da5b693e85dca73880fcd` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-entrypoint-selectivity-negative.json` | `8c6d4aefe2f0d0796cd3c8546e1045a472ffbf230949cb40e4e47f85a6219cb8` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-entrypoint-selectivity-positive.json` | `62718926ba15fe74ca2f0e0a43d206105a2a3aad6d48f28f54e198ce1035c24c` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-opaque-propagator-negative-unsupported.json` | `a4432276d296f98c59b0398d38219c9f941a6345b867c89ff0ce67ee7fdb472e` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-opaque-propagator-positive-unsupported.json` | `f68eab3cbe1a427c03d054db757c79c73a6143668e11b04f6508ae8752eead54` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-propagator-position-negative-unsupported.json` | `5fcf73cc9f1365c8e895af0508aa48bf642cd89cbe26696cc18fe035bcf6610a` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-propagator-position-positive-unsupported.json` | `2f2c161dd8548cb8689c3adec4f91f1242550349333f4b7ab1ffe363041c3102` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-sanitizer-kill-negative.json` | `1aa36278d9d77531aff1715395454476cc8efd2bdd76b1dea3f9593cc68e4a42` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-sanitizer-kill-positive.json` | `06f8e8186979436ef4523540e97385f1238e3bed9659cc8a5ed0e5b5932f8863` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-sanitizer-selectivity-negative-unsupported.json` | `380b5fa1029b40c6d2ffdee845d8592fe3bd9c27bed32d2aa0b4b79c528a2688` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-sanitizer-selectivity-positive-unsupported.json` | `508acb7940c73024044de944153c8bd6be7ae0f1e0b863610f6f8785481dd0ca` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-store-roundtrip-negative-unsupported.json` | `63788e68f5412168224eb89bf996cae3aed7ff6a5aab35f62b7f9ffeb9621387` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-store-roundtrip-positive-unsupported.json` | `c78a0596dc16cc9aaccbae0b4357446a56106ce44159328289c5fa2363b09e72` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-store-separation-negative-unsupported.json` | `69b837aa539f28c6e3ce128049008cf5a6bb4d159e58dd06a6ad1a8caf8000bf` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-store-separation-positive-unsupported.json` | `ccbeabad92bffb50effa9aa48638fb7a2100bb17f92aac7ee0fe5b0d59c51a1f` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-summary-field-negative-unsupported.json` | `1b049a9c79ad76a5c29de95cdbd7e845274342e03e21c61328a37c4eb0950969` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-summary-field-positive-unsupported.json` | `36021b3e5a635ff57a74139450b72a1812ffd077f698c9e94c82a1f463cda59d` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-summary-through-negative-unsupported.json` | `2100b50af3ff939eb4c7a93471750b45b20fdf9fe4b800cacbe6e965f43dab11` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-summary-through-positive-unsupported.json` | `f78532602b7c5aef7b0d3618e4510bb66948b9f999636a7a3ec68a8e4bfcdb75` |

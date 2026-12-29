# Scorecard `joern-java-modeling-taint-taint-benchmark-controlled`

Adapter `joern-java-modeling`: `joern` `4.0.720` (build `joern-cli:4.0.720`, adapter version `0.1.0`, configuration `55282607023d6902aebe9e2e4199542f04b407229ac0ab04eab9b70dd4a6980f`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/joern-java-modeling.json` (`sha256:ac053d5b9a40790e88e0bd013025e6f12c1f7f46c9bb17d906a10883ed536cb3`, normalized `sha256:ac053d5b9a40790e88e0bd013025e6f12c1f7f46c9bb17d906a10883ed536cb3`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `java`, tier `modeling`

Outcome coverage: `reached` 6, `not-reached` 10, `inconclusive` 0, `unsupported` 8, `runner-error` 0, total 24. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 2 | 0 | 0 | 2 | 0 | 4 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 0 | 1 | 0 | 1 | 0 | 2 | 0 | 0.0% | 0.0% |
| `interprocedural-flow` | 0 | 2 | 0 | 2 | 0 | 8 | 0 | 0.0% | 0.0% |
| `local-flow` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0.0% | 0.0% |
| `sanitizer` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 50.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-declared-sink-negative.json` | `9c40a3d96d2d27dc729402d62c0f59ab157f096f0c7222f7154087fa30fd1962` |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-declared-sink-positive.json` | `95f31e3dd693f292ff27842050f6885853dd06005e6065f3984983fa667b2a6b` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-declared-source-negative.json` | `942a7fa9dfe1404605744855f6638023055b5d41f7e232df33de874f5ad9e5d0` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-declared-source-positive.json` | `05b8ef4fa414cd8642c41c5974a8c6ef9e61ab9f78ed4a815fe71b789c809eb3` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-entrypoint-parameter-negative.json` | `1d64d77ba966c00cd296cea27fd5676efded65ce0c043a0a504fa05f39cb3b75` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-entrypoint-parameter-positive.json` | `23d4ae09cd9e2ac195d21d5d83da64df3e3f9df72c399d4ffab95e61f1bd1aac` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-entrypoint-selectivity-negative.json` | `11171b32b68f19aba7af9b53cc389384b679f59101186710ac6ab3521ec1eace` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-entrypoint-selectivity-positive.json` | `3beaace4181db84c7a88ece7e684eaabd677982886caed9773a51a3b72967d13` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-opaque-propagator-negative-unsupported.json` | `5b71dc8f0a681501d185c7b5b986ef98ea035bd3a2305b873c8e5fa2c8c28aae` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-opaque-propagator-positive-unsupported.json` | `e0f87c3248e145fb23aca304d427549fd1be95656d5df12d737e0c426e419c5f` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-propagator-position-negative-unsupported.json` | `36970bfa0d8ce1da771ed22db71d19555cbc2f4a5bcfda34ca9576d49fe4cb05` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-propagator-position-positive-unsupported.json` | `a61ede58c2d057fdbb9cceae5a7c53288b2c4076f73759a9a23f6b2e1605407d` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-sanitizer-kill-negative.json` | `80187e23d9ca62436a50f840ee7f5787092c4dc0f557bedac1824af59cfcd52d` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-sanitizer-kill-positive.json` | `b905ed3290d9ca8bfca2ea6e1e09a15126ddedcf1b679782b8a04b2b93834ae8` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-sanitizer-selectivity-negative.json` | `d40c36bb4cb09b6562f63c332e9a3bf7a5c260cc08e51803fcc541a0f4d0f8e8` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-sanitizer-selectivity-positive.json` | `31a1d2d0b33247cb4bf5ce49071c794839f4fef304ce5b1db776a852f2f7c7d0` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-store-roundtrip-negative.json` | `2a0bd1bb890d8cfd5086db839b1891073944d2aaefcd962ceab74e0e90ef32fc` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-store-roundtrip-positive.json` | `020f6ceaef62d7ac775fbd843e97aac4c6009de393843bcdeb86fcc7a945abcd` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-store-separation-negative.json` | `d68721f99229e588a621492bdf24179c2ac102aef1b329b4f03369414d5fff30` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-store-separation-positive.json` | `d1a42049ff6b377c61b85b26efcef54875ffd8c317a975421ff85765cf214dfe` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-summary-field-negative-unsupported.json` | `5f8e26ce1d9a8397ed9c87c043ba378cdb204b26cea94299cb1c132a6a18052c` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-summary-field-positive-unsupported.json` | `cfbe7187610cf8aa5742aab5649e9782a7d989e8d98301207d48be3625200407` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-summary-through-negative-unsupported.json` | `38e84400fb1980402a065a8caf2d6522f168c0ec58d4c14da09641293760da60` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-modeling/dfb-taint-java-model-summary-through-positive-unsupported.json` | `f9696d0012e07ff4b65e802afa65ffe297d035af006e72c0ee68317167300012` |

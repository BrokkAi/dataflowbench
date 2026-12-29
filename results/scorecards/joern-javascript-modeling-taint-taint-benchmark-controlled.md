# Scorecard `joern-javascript-modeling-taint-taint-benchmark-controlled`

Adapter `joern-javascript-modeling`: `joern` `4.0.720` (build `joern-cli:4.0.720`, adapter version `0.1.0`, configuration `44faa326bd6f6b0d37fa963f4342d0e498bc2e617b34709a2a2e6e61aeaf07e6`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/joern-javascript-modeling.json` (`sha256:3083ff5ed0c392133f972691441d7b6e0e16d5783c129ce18950ba0837463205`, normalized `sha256:3083ff5ed0c392133f972691441d7b6e0e16d5783c129ce18950ba0837463205`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `javascript`, tier `modeling`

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
| `dfb-template-model-declared-sink` | `dfb-taint-javascript-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-declared-sink-negative.json` | `03e8e021cda865278b0a792601e3924bb2c79a13e62a385a0c6e764b5df32087` |
| `dfb-template-model-declared-sink` | `dfb-taint-javascript-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-declared-sink-positive.json` | `422b5c932a6d97d31c82c78a3ea776ce553be9d03972375fdb24c615209c8035` |
| `dfb-template-model-declared-source` | `dfb-taint-javascript-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-declared-source-negative.json` | `05840b5feb4c956648484c611ab7419a2fc5a96f0e95297ae3b10780a14ec7ac` |
| `dfb-template-model-declared-source` | `dfb-taint-javascript-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-declared-source-positive.json` | `eff08e09f5b9bb973beb22f5992d3925041a954347d9e324dbab95af5a44f655` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-javascript-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-entrypoint-parameter-negative.json` | `f66014ebd6066b88b10afb6586101be1aa9a2cfa2e31b645cced5d49e1f17978` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-javascript-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-entrypoint-parameter-positive.json` | `91364ea5a97dff40f355dc4f72fb5928802691e260445b2b3149a2bc96a20f48` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-javascript-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-entrypoint-selectivity-negative.json` | `850bce6fa3fba527af466de11cb8e7dedb33addf9820d875190933ec6d9e5582` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-javascript-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-entrypoint-selectivity-positive.json` | `da8ced6cb127878886134ff0f6a9edb78884430db0789a496c7dc34e760f1412` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-javascript-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-opaque-propagator-negative-unsupported.json` | `d894d3e43f327d4da6e417114f025257b49905b9901935b8ef86ecef0e3d898c` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-javascript-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-opaque-propagator-positive-unsupported.json` | `43d4d7308ee9bc2aa8b6bb9b17242b8973183b6cb1c3cd6cce0fc92922534abc` |
| `dfb-template-model-propagator-position` | `dfb-taint-javascript-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-propagator-position-negative-unsupported.json` | `d6bd919b3bb059ebbe3daa827c534e3b3291ce25d15e9f759352350a2ef67f20` |
| `dfb-template-model-propagator-position` | `dfb-taint-javascript-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-propagator-position-positive-unsupported.json` | `64daf2c31d4118f3999052dc046b8db243f1013d062889022c6693c07ddd56f7` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-javascript-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-sanitizer-kill-negative.json` | `5db045c4defe45cafc9e51686b897e8b583672cf44d343c65ea8b3e21ddba79b` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-javascript-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-sanitizer-kill-positive.json` | `4290a78696083bda9ea308f23bf13b0abbabb31b636149fcab78d503f4cf6f16` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-javascript-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-sanitizer-selectivity-negative.json` | `a91926ec1c77d1cc3ac8becc28033dda639f9fe2a4543c32b25d55fc5bfe38ea` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-javascript-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-sanitizer-selectivity-positive.json` | `03f08503d0e0c3a808f18f9049a4e9c14be1d894eb80ef9383af7666dff1b0cf` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-javascript-model-store-roundtrip-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-store-roundtrip-negative.json` | `272213bf33b30938abe131be6e85d4027bd2c54d56aa7ed34c61064f0bd4dcc2` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-javascript-model-store-roundtrip-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-store-roundtrip-positive.json` | `6997ed600b4c751b84ebc0db99b472e50c7353dba5d15a39527cebd13204ac85` |
| `dfb-template-model-store-separation` | `dfb-taint-javascript-model-store-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-store-separation-negative.json` | `e90f63d788b35a139d5e99ed14c8db93927b6fca2a02150b68790ea568fa1685` |
| `dfb-template-model-store-separation` | `dfb-taint-javascript-model-store-separation-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-store-separation-positive.json` | `b2dabd4e1db70fc2019cbfc860722f0ac242b9c8b1059a65437390a9efa97646` |
| `dfb-template-model-summary-field` | `dfb-taint-javascript-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-summary-field-negative-unsupported.json` | `8e899f8105fe00c45e8fedbd2a7a5afa9c02bc438cf283900b7953740e559791` |
| `dfb-template-model-summary-field` | `dfb-taint-javascript-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-summary-field-positive-unsupported.json` | `27e4d5dc5c89632ff174c972b54c995998b400b31437d849b7b600e10b9949ca` |
| `dfb-template-model-summary-through` | `dfb-taint-javascript-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-summary-through-negative-unsupported.json` | `aaa0666a4384b52d143c4586f55a9784dd92b0548a0b6fbdf5bd2e07802a2159` |
| `dfb-template-model-summary-through` | `dfb-taint-javascript-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-javascript-modeling/dfb-taint-javascript-model-summary-through-positive-unsupported.json` | `2b89aca029f85f2f6f624a361d0117a00a7a1f0566a92340a96c7ba3c84caad7` |

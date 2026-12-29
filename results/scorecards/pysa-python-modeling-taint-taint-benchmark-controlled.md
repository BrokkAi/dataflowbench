# Scorecard `pysa-python-modeling-taint-taint-benchmark-controlled`

Adapter `pysa-python-modeling`: `pysa` `0.10.0` (build `pyre-check:0.10.0 pyre.bin-sha256:035a206349193dafdac70ec4020a992add5d88e60dee76163cf39ffb0b8fe8a3 pyrefly:1.5.3 pyrefly-sha256:40f776f59f5223cc912fb4df60c4cd5eb314fb29ba18298de4d0d241401947a6`, adapter version `0.1.0`, configuration `b6431f4bca19dcf1117b6c1fcfc4f779cd61b13c6b50db7bb0cd4539b0f11ffe`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/pysa-python-modeling.json` (`sha256:c3735d68a2c4564c8ee3e68db7f172587b5edc009e6b3362a687696a1131b333`, normalized `sha256:c3735d68a2c4564c8ee3e68db7f172587b5edc009e6b3362a687696a1131b333`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `python`, tier `modeling`

Outcome coverage: `reached` 10, `not-reached` 10, `inconclusive` 0, `unsupported` 4, `runner-error` 0, total 24. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 4 | 0 | 0 | 4 | 0 | 0 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 1 | 0 | 0 | 1 | 0 | 2 | 0 | 100.0% | 0.0% |
| `interprocedural-flow` | 4 | 0 | 0 | 4 | 0 | 4 | 0 | 100.0% | 0.0% |
| `local-flow` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 0 | 0 | 0 | 0 | 0 | 2 | 0 | n/a | n/a |
| `sanitizer` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-declared-sink-negative.json` | `de9b3009880925dac0b5767957b479bd223a78e25c97cb47abd8c80665358bec` |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-declared-sink-positive.json` | `110b336fae4afb27039ea39578152011ee074181934394f443167cf7149ab58c` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-declared-source-negative.json` | `d589896608d8c0098a88c602df511e00a9c3665010080fb0a8a9b53a7bca9282` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-declared-source-positive.json` | `2298f258eab64900988466dca7b0da1c4c2e39624d9874bce5c87521eb304c3d` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-entrypoint-parameter-negative.json` | `cef0c889ed06bf92764b584fcf2ac775c13e5336dad0f35be515aac2ca2853bf` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-entrypoint-parameter-positive.json` | `15d8ca58f6e6bbea68d5e2c05aaac4ad7401524b1df1850630f6f690a79ab6f6` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-entrypoint-selectivity-negative.json` | `338cb48f3ea8f75117257c0aa3c620117b34df7535378334dc33754cdee6f121` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-entrypoint-selectivity-positive.json` | `836f9957fc71687b214f50ea75486b3c02665c9b985ecc48ea89108132dcfe4c` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-opaque-propagator-negative.json` | `6f1b4fbcc05f0a67cd7c035d548b2ccd8377cf9ae1cb0163e64ff491a700393a` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-opaque-propagator-positive.json` | `5d12181d034e341f2c4777f53d439fc0a00cec1420da817d6989d22e821c3251` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-propagator-position-negative.json` | `608de115c80d9ef4f88c9189f84dab221e1e5d25ef13df3a19fa57dba77c922f` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-propagator-position-positive.json` | `44117086e9bc554e110d70f538c124d2118112175fa31e0d68d3f90444c2651f` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-sanitizer-kill-negative.json` | `944b3686614a51711059ce80f5f2de615812aae6fdbd0b5873e326633e39d0f8` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-sanitizer-kill-positive.json` | `21ad02a0ddc2032a8986bc0bd49964a7675c30275f2cc91281ea2e4d9140252a` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-sanitizer-selectivity-negative.json` | `c8f6b62da7917418526bfb0bc8de34ce4fc2220d6e001b1f09cd25c2a5a4420e` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-sanitizer-selectivity-positive.json` | `94bed1d4eb5a74cbfb715358b5abcaa277c9c36caea4346eb4e833a28ea6dab2` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-store-roundtrip-negative-unsupported.json` | `35f6cff8c400cf647f10273796ba3012460a001682e217b34ba211aef8280ec4` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-store-roundtrip-positive-unsupported.json` | `3b1b4ac67cb4c3731c214a3087228377edfd40067acab3cbf77f77fddc6d60d2` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-store-separation-negative-unsupported.json` | `d2a1985e78849538d2e51d4dd1337f2af9f8c04a3a534533142701beaf996937` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-store-separation-positive-unsupported.json` | `c2e5d88d51dd47d57205bab505a550c74b93d50a2589d66ef6230d479feaac51` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-summary-field-negative.json` | `715853cd50ff1779f23ec2db1e80e316aa68e9676dd3cad75746158002273791` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-summary-field-positive.json` | `25e5642082d8b92aa75c3527186165d5fa2eacce3e96358e56660be2c20a92f6` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-summary-through-negative.json` | `4ab73195e0e94099953de8f1f6b962dbf394f15c6f6313c02cd62188f1ee29b7` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/pysa-python-modeling/dfb-taint-python-model-summary-through-positive.json` | `e1775f4eb201373030f65fd9e724564f8bc666f64a6a6a15bc29e8ad183f41b8` |

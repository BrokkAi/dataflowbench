# Scorecard `semgrep-python-modeling-taint-taint-benchmark-controlled`

Adapter `semgrep-python-modeling`: `semgrep` `1.190.0` (build `semgrep-oss:1.190.0`, adapter version `0.1.0`, configuration `a2eefdc01e1df0c60b7aa2ceb0967814426f9211b61b79be0cf11de92f0b9825`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/semgrep-python-modeling.json` (`sha256:1d1c17829847cfd79397295be9eb6bc6edc1827f2ae600720b99c800ff646f0e`, normalized `sha256:1d1c17829847cfd79397295be9eb6bc6edc1827f2ae600720b99c800ff646f0e`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-declared-sink-negative.json` | `ef4313243fc7359f811cf37349531833252f42793a4c6c667b5a930bcdb66e9a` |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-declared-sink-positive.json` | `1183ff29eff61da353f0b95e47d45e373946d09334dbd2aca29e19085e9495ae` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-declared-source-negative.json` | `492fbc031f1dea5f3b5510ac360c85e1849887ec97e2882f82925e931e9c3fdc` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-declared-source-positive.json` | `a38590a5761ff16aea44f9b5291ac04e59878fdbad4ba45e067fa6364b96cdbd` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-entrypoint-parameter-negative.json` | `3c3b74fafd855d76db7adae2aa37943e7fd834c37d2b19e9f7ca81f0e0f54641` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-entrypoint-parameter-positive.json` | `71546aec4cbc8f2f548137f7a6d075cb451566c858ce577bb8b6a83b3d4cc21c` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-entrypoint-selectivity-negative.json` | `4c97a062c8f5ebcea1fa47df1b367b73ec022ad07c8da7ee8204e6e30b9c23b4` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-entrypoint-selectivity-positive.json` | `c8a91a9dd6a4d6187f5c0ac526425c92d5b0c259ae7e75cdfe35c8b23733ecdd` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-opaque-propagator-negative-unsupported.json` | `d9edd0dd0f69eaaf0a10d8566db232cb10a2e2f3d2a9ee96845b7eb17ffd263b` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-opaque-propagator-positive-unsupported.json` | `c321095b4188f868c6d2f8c3ffb5959582e990a12cbf000509b667faa69573f5` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-propagator-position-negative-unsupported.json` | `52afafb9c7673d5e13531ee0d17cbbbe6af4ae0704af614eaf1ac1a302eab636` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-propagator-position-positive-unsupported.json` | `6603c2173e6c1505aa2d1e681f34dc9ecd6ea611cad017b1c700821d5632ee26` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-sanitizer-kill-negative.json` | `bc7409531e0d532067c400b1ccaa89212bfea20ef7942bd9fdab5d375864377a` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-sanitizer-kill-positive.json` | `33ec524125255411dfa7dc9f05774e6ebaf52a520083f3dd0189aec85612a200` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-sanitizer-selectivity-negative-unsupported.json` | `52defcd53654134813399eb50a85570588a9ffea6e89a1782d623b8e12aa7aa0` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-sanitizer-selectivity-positive-unsupported.json` | `619500dacf71cf069c710f0a0de8f08c2bb89725208569b52d816d9c8a9c5392` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-store-roundtrip-negative-unsupported.json` | `873990951eb3d12f0b16757f1476d594297db2ccff7cdf7ce1c7c06eb89c2de3` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-store-roundtrip-positive-unsupported.json` | `75c77ceccf6f9439238f4068f0edb2194481b8f3294b99feea88ec11aeae96d1` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-store-separation-negative-unsupported.json` | `a4524c672786bf119939ac93bedd920222c6fea18014364fcf18733dee547db8` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-store-separation-positive-unsupported.json` | `4e952a5622c6cb60f454ab5b093d3ac867cb77d8534c13333d37be67cf11ebea` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-summary-field-negative-unsupported.json` | `d17287731d3cf5d9c0d252d35a71a48b40f1499b8349497f9680bd3785ea0533` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-summary-field-positive-unsupported.json` | `e742a8f2667c9d187238799ae049a8b6fe6b240d30cacf0b90338fdafd2e647b` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-summary-through-negative-unsupported.json` | `d17b8e395a99d1a6a21f47cac0a09943fa50be3ef33e5c39b63f4dcac264a7bf` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-modeling/dfb-taint-python-model-summary-through-positive-unsupported.json` | `68d8d8dd3aedca691689a32772caa7491a70787c42b0d35cefc8ef822d85d6b9` |

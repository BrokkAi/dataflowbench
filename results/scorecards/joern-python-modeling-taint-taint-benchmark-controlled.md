# Scorecard `joern-python-modeling-taint-taint-benchmark-controlled`

Adapter `joern-python-modeling`: `joern` `4.0.699` (build `joern-cli:4.0.699`, adapter version `0.1.0`, configuration `f7f9d9d53572b098556aa86d16b3e9a0b3e9c7a4226526090bb03fd61bbf1eb8`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/joern-python-modeling.json` (`sha256:eed1d63ca07da8a912f883f4fc9dc6714f521b3dad9e2acf390738aa35125ee2`, normalized `sha256:eed1d63ca07da8a912f883f4fc9dc6714f521b3dad9e2acf390738aa35125ee2`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `python`, tier `modeling`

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
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-declared-sink-negative.json` | `660c6d53a1de6245cbf57136b681b23508a477b68d969d9b4f39a047ebcfa6be` |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-declared-sink-positive.json` | `d4065b0f6933e8693bd2dabe49087f2051bf675b76c5951bd29f43cda3288402` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-declared-source-negative.json` | `b919aba87c9cdaacab0753670dc9852026d63ed630f59ef995bf169f21e29cfb` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-declared-source-positive.json` | `58ebbae48a615bf6ba3ff8fe0867ace8b6b6c8522beb3696ec7cacfc4e1228b9` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-entrypoint-parameter-negative.json` | `7f691c633b7d2d6f13da3f701daa11e70bfe1104672777bea9e0bc45ce6e0608` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-entrypoint-parameter-positive.json` | `d2a5aa74c7f3d9f080d51951cfd0840d5dc1ecfadaa4c5ddb18f382762cca8f3` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-entrypoint-selectivity-negative.json` | `f9dfcfca42fe2068de0c5aa5381e8a1a1344ed4878aeb2eafda24e7eb7742245` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-entrypoint-selectivity-positive.json` | `9a4a1f27102efe542ab8f78e570a132070157f3ab345d3f5234489e8cdeb9786` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-opaque-propagator-negative-unsupported.json` | `8329710501bfaa058ae44efe5aa7e870cfa9df980b09bdde14b68eb00326e243` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-opaque-propagator-positive-unsupported.json` | `223b237ff4363376e78252a23196e9fc18a60eb8d8ae9401c4dbbd9813a0fd74` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-propagator-position-negative-unsupported.json` | `f9d03121bd86fbcc8fe2c4e9d6276f33d5afa06cedd8090efb7b7a9dac34bc9a` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-propagator-position-positive-unsupported.json` | `2e67ecc66217b6aac01122f125da58e55d46d9a0bc30c08fba579615ada87327` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-sanitizer-kill-negative.json` | `7728bdeb29e94226884099fa68bd60cbb343904b68ef346713500fca3f12cc4a` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-sanitizer-kill-positive.json` | `7cc009d7d91dffc124ad136758d5927300ce78c02e0aa78c8b79d6adf7e21c24` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-sanitizer-selectivity-negative.json` | `a05ca322eea7ed6a0affc96e3c19a42d75466f43a90a7ac60217a3cf2db5a14d` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-sanitizer-selectivity-positive.json` | `561370e8e70d14e7176f6940e3032e7bd4d371b36031ab81e010660e5e2df00d` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-store-roundtrip-negative.json` | `e816e774be9c19937b50085f810e2116503d10061b52fb54c7d86d5770b08164` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-store-roundtrip-positive.json` | `fc63f972e4c5b5e81ca740437422495881ebcc1a9bd497e485e9e1f9a3d95f97` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-store-separation-negative.json` | `3da19de56e0db105c799b70a887821ded01f3a5277a155a5df92a3ef40865cfb` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-store-separation-positive.json` | `ac8de03f29d1d8ce93c5f5f2fba2902a75ff0db5a5c29766d21be7f917c4bb51` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-summary-field-negative-unsupported.json` | `bfa956167f5807d3ab0a5d9abd82d5aa42cac3590c7a7b14355c77e03d621371` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-summary-field-positive-unsupported.json` | `44884befa5364148407391631cca3caa9054c7828366775a985e4c3feaed1e8d` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-summary-through-negative-unsupported.json` | `5df07bb1eb4b456e08d20d8a7bf275777e575bda6a1507b6a78906b7f08c3785` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-python-modeling/dfb-taint-python-model-summary-through-positive-unsupported.json` | `54af67a720e2d8ecf71277aa535b26c890f710fc8803ced070a9693e4e48c392` |

# Scorecard `codeql-python-modeling-taint-taint-benchmark-controlled`

Adapter `codeql-python-modeling`: `codeql` `2.27.6` (build `codeql-cli:94ad80683a0316b5828a349df81edfda8805d15a`, adapter version `0.1.0`, configuration `4c990cbba9b323b4e24c3e214f7cdb6f711877d39a7cdf0e30b493d067fa4027`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/codeql-python-modeling.json` (`sha256:088e2f84c090c30f0d768c0e4083ec897605c26a2b70b892cf6c1dec118ec169`, normalized `sha256:088e2f84c090c30f0d768c0e4083ec897605c26a2b70b892cf6c1dec118ec169`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `python`, tier `modeling`

Outcome coverage: `reached` 12, `not-reached` 12, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 24. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 4 | 0 | 0 | 4 | 0 | 0 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `interprocedural-flow` | 6 | 0 | 0 | 6 | 0 | 0 | 0 | 100.0% | 0.0% |
| `local-flow` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |
| `sanitizer` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-declared-sink-negative.sarif.json` | `36de11aa83444758a81fb8d1b90330ad549621b5e8efe84b707ebf7906b9e2a1` |
| `dfb-template-model-declared-sink` | `dfb-taint-python-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-declared-sink-positive.sarif.json` | `4e2f66ca07d4b14f80ae2e3bef510b479f8aac157abc2bc6c3ca2178ee5c846c` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-declared-source-negative.sarif.json` | `b8f5a42563ac6e2a2ba683a0a8e65c98318fa522153e517f65439eae9bfa65fd` |
| `dfb-template-model-declared-source` | `dfb-taint-python-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-declared-source-positive.sarif.json` | `0a0c80b6db862994ece3fd284ccbff7fdf967722dfe8f4939d83832288704c4e` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-entrypoint-parameter-negative.sarif.json` | `c0ed7ca8d742a04e23f7ee9f8b3f7a82726b2c103b83a36dbc389c78c77f19e2` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-python-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-entrypoint-parameter-positive.sarif.json` | `409363be24facda6079ad4be715a1df7b93bbce88a84960f3386d4ec2140bd77` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-entrypoint-selectivity-negative.sarif.json` | `eda31ef63334219cd0602b1a3fe3e61a08e2006bc221c1c409ea4686b9b25413` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-python-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-entrypoint-selectivity-positive.sarif.json` | `1cf31fa6fe103c7eb64dbecef9d660677f76e16e368597dca9f00c57d2b6d000` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-opaque-propagator-negative.sarif.json` | `54e51ef88aa8e7198e48d8e8e8762fc3545f853e23eec8d1f4ba6890560eeef1` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-python-model-opaque-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-opaque-propagator-positive.sarif.json` | `e6cd41c38f9917a3b4d513f12621884360c55a0dd7fd827b1907a864071cf1d6` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-propagator-position-negative.sarif.json` | `9a5ed5c4e5c5f79ee989afaae9d35c962a555f69dde2f8434f8ade7a4abb8757` |
| `dfb-template-model-propagator-position` | `dfb-taint-python-model-propagator-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-propagator-position-positive.sarif.json` | `b1c017390fadfe2c8497d3322581e2f546a3773f73d7943394c046f91dc6ed82` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-sanitizer-kill-negative.sarif.json` | `db6cc6ff23670e085dbef286f7a635b94b208ba0645ea1989f197f423a4f06b9` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-python-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-sanitizer-kill-positive.sarif.json` | `18b510079a6c0a0fb175ac777be5fed386a24dbe9fbbcd92efafa4345d931b71` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-sanitizer-selectivity-negative.sarif.json` | `1f60f4ab7d61978b5825a4fb8221a32852174204fcfbeea20f4abf3540e0093b` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-python-model-sanitizer-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-sanitizer-selectivity-positive.sarif.json` | `88a251be7bce180e762ad1e7afca1fb2aca4e2ed3f5919597fbabf98586f3827` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-store-roundtrip-negative.sarif.json` | `053450289e98f34c0c37808bc1f4f777c3ca344b2862b79649c18c26412c9863` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-python-model-store-roundtrip-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-store-roundtrip-positive.sarif.json` | `dbb85e3b1a9c12ae5d64c7531d7a5e798967a30f1187e20b4b09ac3645b278f3` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-store-separation-negative.sarif.json` | `88c69046b857479543f28e941c16cfb8de11e1001ac192ba58469dc3fc326676` |
| `dfb-template-model-store-separation` | `dfb-taint-python-model-store-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-store-separation-positive.sarif.json` | `6e0b0f42a6f48f5d574947f99273a5a4e1100b59f2b287332f127bcd46fd127d` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-summary-field-negative.sarif.json` | `7ea799afcf77ce288b3212b7ac70c8af1652a2b0b96069191bbb67302e7132ca` |
| `dfb-template-model-summary-field` | `dfb-taint-python-model-summary-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-summary-field-positive.sarif.json` | `adc64a301f2422ceecd7eb40aaae501b600c6e6657f5256834e369a19d05cd47` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-summary-through-negative.sarif.json` | `065fe76f888a301b84c1615eea5a742cb59646e0d5eeb66af149bc43ace5dec8` |
| `dfb-template-model-summary-through` | `dfb-taint-python-model-summary-through-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-modeling/dfb-taint-python-model-summary-through-positive.sarif.json` | `9308b2203901aaa26ad6cec3ece86caf67cbe2cf3d5927260e2b0d378afe428a` |

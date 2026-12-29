# Scorecard `opentaint-java-native-taint-taint-tool-native`

Adapter `opentaint-java-native`: `opentaint` `v0.5.0` (build `opentaint-project-analyzer.jar sha256:8dcd5bf3e341322e8d0fc5c866d61c832a1eee054dcb0a9c27c7966a00f3dc21; opentaint-models.tar.gz sha256:9761d0320a017b34a839d33c41d0439fdd4b64a175ef4ce6594bff3d2c1e469c — v0.5.0 shipped models archive only — no rule set`, adapter version `0.1.0`, configuration `96cadcce9d28c9af69cd1e479a829dbb492f43f26ec850141a107664a75f772d`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/opentaint-java-native.json` (`sha256:f0045b088dd1338cd3698cccaf5d5ca06851151b63b23994d2d67b4dfbc5cc9e`, normalized `sha256:f0045b088dd1338cd3698cccaf5d5ca06851151b63b23994d2d67b4dfbc5cc9e`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `java`, tier `modeling`

Outcome coverage: `reached` 0, `not-reached` 0, `inconclusive` 0, `unsupported` 12, `runner-error` 0, total 12. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 0 | 0 | 0 | 0 | 0 | 4 | 0 | n/a | n/a |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 0 | 2 | 0 | n/a | n/a |
| `local-flow` | 0 | 0 | 0 | 0 | 0 | 12 | 0 | n/a | n/a |
| `sanitizer` | 0 | 0 | 0 | 0 | 0 | 2 | 0 | n/a | n/a |

Macro-average over semantic dimensions: TPR n/a, FPR n/a. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-entrypoint-negative-unsupported.json` | `c626ef9e40dec4924d4476cc90f79708852966b78d125902c21358ca8bdc0b89` |
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-entrypoint-positive-unsupported.json` | `83dfff8e4c528c5363baf6db994dca42003ca50230bd1c387157899ca851672e` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-persistence-negative-unsupported.json` | `f27c46e5c4a2034c8831b20cb9639d9523b0e1ad76ce20635ae381822eac632c` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-persistence-positive-unsupported.json` | `a3cb7ea811acccd9d11958abe28d6cbba994c7ea2675739f68d12b26285b1638` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-propagator-negative-unsupported.json` | `85c0ea31d3c56b1e506a71197a36c361b9ed75042614047508d9df12d99e20b2` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-propagator-positive-unsupported.json` | `ca2b8ea61645c479a23846ab621c66fcb27fd0be1d6ef8609a05c2a00d817760` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-sanitizer-negative-unsupported.json` | `025c99349da8ac6d6c7107a7eb011942c85fa31c9bd4aeeff9847450c6cdf4dc` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-sanitizer-positive-unsupported.json` | `b0c979f6fcc41a5f3a77faa47e4133f24254a6a02c575441836ba3598c567e09` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-source-sink-negative-unsupported.json` | `826c3fc64341237617dd6c56b4c3b45aaf06c72353b864f0f07868b9b0c2dbd8` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-source-sink-positive-unsupported.json` | `b3f1112030afac3972182f1e7c5c35941c123cd8f18ff2fd1f3f0700ab4f84e8` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-summary-negative-unsupported.json` | `7c6204bb810d20fccaa6e7ba3be6ae462a94e7f30d7b46cf32d09416fd9fe55a` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/opentaint-java-native/dfb-taint-java-native-summary-positive-unsupported.json` | `96c16d2188a0e56379c7649acc10207ba1ce1dbab12e3084e1ed732ec42ab413` |

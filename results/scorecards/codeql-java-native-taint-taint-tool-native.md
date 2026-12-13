# Scorecard `codeql-java-native-taint-taint-tool-native`

Adapter `codeql-java-native`: `codeql` `2.27.6` (build `codeql-cli:94ad80683a0316b5828a349df81edfda8805d15a — 2.27.6 shipped suite codeql/java-queries@1.11.12:codeql-suites/java-security-extended.qls`, adapter version `0.1.0`, configuration `330939ae253921cbe40e9eefa2b43dbc45a65c091d0f2d09fc2a17cf2856d006`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/codeql-java-native.json` (`sha256:e9fc7cfada802cf521ac332e67386f731e18f298152e65d92a7f445ad69f94bf`, normalized `sha256:e9fc7cfada802cf521ac332e67386f731e18f298152e65d92a7f445ad69f94bf`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `java`, tier `modeling`

Outcome coverage: `reached` 7, `not-reached` 5, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 12. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 100.0% | 100.0% |
| `local-flow` | 6 | 0 | 1 | 5 | 0 | 0 | 0 | 100.0% | 16.7% |
| `sanitizer` | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 29.2%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-entrypoint-negative.sarif.json` | `c9b1154f80e0baef3a40d4e8f2915038dfe309ef320bfdc1c3b9ea952f90892d` |
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-entrypoint-positive.sarif.json` | `fc705d42cbdca93c9bceba67c535527a817d1b3048be0f77af55f672bf3d0de2` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-persistence-negative.sarif.json` | `b0c3bef6de528286b80296e48c28b0695b02ebdbe7cfef2a94225ad88c4f9c4a` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-persistence-positive.sarif.json` | `6847b553c4d3245893ab77d3c7a28d69cf792162cbbe8c5b7da64145b2404dc0` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-propagator-negative.sarif.json` | `46d1de7b475d76f7d1e500c63a3207d8fcfb630be1ba603318049a842fc09cb0` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-propagator-positive.sarif.json` | `74d9e84452d23283a44366bc4cdaaa31d706e45805e5df5f841f0e967df162a4` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-sanitizer-negative.sarif.json` | `3424001c7d442ebec8ede05c49f4c976410030e7634037bd96940d029e63a5e6` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-sanitizer-positive.sarif.json` | `44b743b7ff55c3a0402dd7fe1a5dfcc2bb5a763cd4f0d9df4630a2b49f00f0cb` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-source-sink-negative.sarif.json` | `7350bd1a6bf95f6aa1a67c9885cfa7a7db009ccf12dd71174d8b9d610b0d3634` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-source-sink-positive.sarif.json` | `33306b50febb8e9d5c8665e0025b7efe6afd5bac725989e9d054bd7aecc9c9ed` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-summary-negative.sarif.json` | `d217abe56725f66222eb6a88fc335c2ba3e751a59d90a7310a759a87ba3ae2d7` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-summary-positive.sarif.json` | `3091e236d8970c9806de7088b0f21f4bfb3e2a317e5d43d4079837c97f69179a` |

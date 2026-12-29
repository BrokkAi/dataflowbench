# Scorecard `codeql-java-native-taint-taint-tool-native`

Adapter `codeql-java-native`: `codeql` `2.27.7` (build `codeql-cli:f04a867048320276218e1eb3f1d5c376540de039 — 2.27.7 shipped suite codeql/java-queries@1.12.2:codeql-suites/java-security-extended.qls`, adapter version `0.1.0`, configuration `1a6a246b24bcb145c3af41e51baadfd29dd9ebfb61935febd6ab2f4127ba611a`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/codeql-java-native.json` (`sha256:d14d9ca30464c5753f48d15e6f6c3152f27efa8bbd37d0318a996aecc0153024`, normalized `sha256:d14d9ca30464c5753f48d15e6f6c3152f27efa8bbd37d0318a996aecc0153024`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-entrypoint-negative.sarif.json` | `38fb2605e75abe97afaeb0ec1c7a5358af149b288fdb2a7d20124485264dcf72` |
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-entrypoint-positive.sarif.json` | `009bebe6ae0e3bf7a78b73b87f2f2150aa383711f66124f3ac0451505abcd433` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-persistence-negative.sarif.json` | `85759ebab82b685f2041b905efb961ec46d5356cf5c46d3487d90feb59fa563c` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-persistence-positive.sarif.json` | `067381db16f8df6fc258cd4d7dfc6bba451fc10c944bc5451dcfd77c2bb2ccc2` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-propagator-negative.sarif.json` | `dc27d558f47874275828dd3152a268170f26010e283f74e7c03c3823a4a3fa04` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-propagator-positive.sarif.json` | `be22daee29577a911deeca272cc2be41613cb235f5473f5ff4d07a1c71e7b961` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-sanitizer-negative.sarif.json` | `92d50ebd82da5a17dcb4e159e1d6d7e977d0d61bcf609d349d84865424654f3b` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-sanitizer-positive.sarif.json` | `5df98eea6787d4a0b315c2177cfdcc354961a155075c77019d0e647f71326019` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-source-sink-negative.sarif.json` | `78872513af5fb9c36c354bc9449e5a1730ad518fc432fc20ec37ea563783336b` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-source-sink-positive.sarif.json` | `cf238f25469210a7b822cea8c27a638223689106cae4d2235b69a071d13d4e5a` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-summary-negative.sarif.json` | `1af9508e625729765b5199b025bb3207ae03759e6d9e3625b7c37fd7c9f1c455` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-java-native/dfb-taint-java-native-summary-positive.sarif.json` | `68d879cea4392531360bf0adc8488b530f29dc6d3df9b4b40185cb0539619f6b` |

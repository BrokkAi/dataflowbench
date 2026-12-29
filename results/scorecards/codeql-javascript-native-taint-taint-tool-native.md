# Scorecard `codeql-javascript-native-taint-taint-tool-native`

Adapter `codeql-javascript-native`: `codeql` `2.27.7` (build `codeql-cli:f04a867048320276218e1eb3f1d5c376540de039 — 2.27.7 shipped suite codeql/javascript-queries@2.5.2:codeql-suites/javascript-security-extended.qls`, adapter version `0.1.0`, configuration `8a8a6ec96a731cfd59a67f09fcdffa7ad418f2adc406f79c0c10062d9e5a616a`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/codeql-javascript-native.json` (`sha256:29d4f8eb7e565960ef4ab398d58a33750682b6fa60ef085e450f6feb7cbcab2c`, normalized `sha256:29d4f8eb7e565960ef4ab398d58a33750682b6fa60ef085e450f6feb7cbcab2c`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `javascript`, tier `modeling`

Outcome coverage: `reached` 7, `not-reached` 5, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 12. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0.0% | 100.0% |
| `local-flow` | 5 | 1 | 2 | 4 | 0 | 0 | 0 | 83.3% | 33.3% |
| `sanitizer` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 100.0% | 100.0% |

Macro-average over semantic dimensions: TPR 70.8%, FPR 58.3%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-entrypoint-negative.sarif.json` | `f77273874c6f0e7e98caf4409aa3c4c3230c57ae39ca1e6e9ee4347b5bdba167` |
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-entrypoint-positive.sarif.json` | `f1f8ddceaa1810bf58d3c7b73bcbc8a2fa48f25a7a02a4d5f12bc5f0fc9cd2cc` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-persistence-negative.sarif.json` | `de495456c256a7574cb58bbc9021c90b3f1f0e70ba8eac2f0aa98edc307a8189` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-persistence-positive.sarif.json` | `c86c797fc8aad7788f28f1be4597c5258f9e19d83875c6a224489bd5807f9515` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-propagator-negative.sarif.json` | `ac2735d233c37928d6e13341ca65e48ba03dc0f3782b1b97e1551c93f482a02e` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-propagator-positive.sarif.json` | `80e4ece076708dc4755fb392b8f83d42be9aa17088b4267384949ed1843c34e0` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-sanitizer-negative.sarif.json` | `e12476e482878c3f3348cb2d3c3a77eadad0f0e7f67751e86258e696619d7f4f` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-sanitizer-positive.sarif.json` | `e658164a0dce7e1e38a36926867f714622f7831d5fecbff949d8071b5532ce18` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-source-sink-negative.sarif.json` | `2b8e5149eb2e4290ca0dd4ca2dc40e7b5402e06ded669c739096163e935287bb` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-source-sink-positive.sarif.json` | `d7e2eb40e5e1f19a9d9705444cded28dc66997bc0d8f43ce6b44aa5b37aa07e1` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-summary-negative.sarif.json` | `1a1f699f07ba64f48072b3ff31ae7df4bb664b6eaf651e6ae07bd0cf8df62cd6` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-summary-positive.sarif.json` | `f2a7e206e0af7825a2321f9313b30d4f8ea5a15be6e5ec275a5b07a2acec5196` |

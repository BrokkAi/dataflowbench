# Scorecard `codeql-javascript-native-taint-taint-tool-native`

Adapter `codeql-javascript-native`: `codeql` `2.27.6` (build `codeql-cli:94ad80683a0316b5828a349df81edfda8805d15a — 2.27.6 shipped suite codeql/javascript-queries@2.4.7:codeql-suites/javascript-security-extended.qls`, adapter version `0.1.0`, configuration `230b3bda7ab68cef30d90a2dbfcc3c31579ecb2199102a7ead758ec1ca55ec47`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/codeql-javascript-native.json` (`sha256:a035c38e8838f4c980b6df4970b0bc26a1b18578f71fc3282973da0095e5304e`, normalized `sha256:a035c38e8838f4c980b6df4970b0bc26a1b18578f71fc3282973da0095e5304e`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-entrypoint-negative.sarif.json` | `d1e5ff0be1ea7d753a5a160674d867faf87c04006d27890f563d99339bc471aa` |
| `dfb-template-native-entrypoint` | `dfb-taint-javascript-native-entrypoint-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-entrypoint-positive.sarif.json` | `22dde58594a19872a99b191090e84a3f2284eb644c86f033c162d95bb26ef448` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-persistence-negative.sarif.json` | `cb8228bb34ae16b3c09913011603a29ca95eec9adc2d7f450bcecc3cdfea2e6f` |
| `dfb-template-native-persistence` | `dfb-taint-javascript-native-persistence-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-persistence-positive.sarif.json` | `33c17503eb189646077e05ddccdfde606e1290aebaec79f00149f346777ab844` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-propagator-negative.sarif.json` | `16f6999d52c00f093c60ed4b61ec67912e2a2dad23d934732074d8d9134f1148` |
| `dfb-template-native-propagator` | `dfb-taint-javascript-native-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-propagator-positive.sarif.json` | `5b1608811ffb8d253ee5b3c45e32eef964fb950d16e8641605e841a125b72e4d` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-sanitizer-negative.sarif.json` | `d004717b038cbacfaff0b411a4acff9d81d36872bd4dc36f95365e5564f87548` |
| `dfb-template-native-sanitizer` | `dfb-taint-javascript-native-sanitizer-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-sanitizer-positive.sarif.json` | `39c95cfb69cb1a4ca014b76fa00d23c0981c57f76a11628b9ffd3aa2e601889b` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-source-sink-negative.sarif.json` | `3048c3cb337bb6dad08c5c5e0e5760760034a6ec47bc1f34d17e480084cf6c16` |
| `dfb-template-native-source-sink` | `dfb-taint-javascript-native-source-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-source-sink-positive.sarif.json` | `3614105d3dc93a227bca56dbf54294160cddeba4e5befdb30bfc986ec21ba33d` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-summary-negative.sarif.json` | `624efc7dad164e3a02b871da12618646d251e0816bd43b5c7c6b0131e5e1a0ed` |
| `dfb-template-native-summary` | `dfb-taint-javascript-native-summary-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-javascript-native/dfb-taint-javascript-native-summary-positive.sarif.json` | `b26a36d5ca044592759b650fcfa92608832ef86ed00860524b0d1ff934a4e9a4` |

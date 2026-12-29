# Scorecard `codeql-swift-native-taint-taint-tool-native`

Adapter `codeql-swift-native`: `codeql` `2.27.7` (build `codeql:f04a867048320276218e1eb3f1d5c376540de039;swift-extractor:d7e3013fa1d4845275c9fd2bdf65a37d9a5820b36012bf9e896c1e9175d18800;schema:a976c843fdba75eb23400266f7b95bba21712fa199b2b7725a48a4ace5793c89;packs:6d7d3f133fd0a39190a7d4a24dd0f30c71ad051cac7433c6846f48ef76377df2`, adapter version `swift-normal-v0101`, configuration `ec777149d14aec0293d6dd9710998bf20eaa9f606dfe96e3493883b71feaa52f`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/codeql-swift-native.json` (`sha256:3c9172f33f032551936d93a77e822c4665b50fe9a01305fe3fe4f84e4b296c09`, normalized `sha256:3c9172f33f032551936d93a77e822c4665b50fe9a01305fe3fe4f84e4b296c09`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `swift`, tier `modeling`

Outcome coverage: `reached` 0, `not-reached` 0, `inconclusive` 12, `unsupported` 0, `runner-error` 0, total 12. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 0 | 0 | 0 | 0 | 4 | 0 | 0 | n/a | n/a |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 2 | 0 | 0 | n/a | n/a |
| `local-flow` | 0 | 0 | 0 | 0 | 12 | 0 | 0 | n/a | n/a |
| `sanitizer` | 0 | 0 | 0 | 0 | 2 | 0 | 0 | n/a | n/a |

Macro-average over semantic dimensions: TPR n/a, FPR n/a. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 12 `inconclusive` outcome(s), produced by `codeql`. Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-native-entrypoint` | `dfb-taint-swift-native-entrypoint-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-entrypoint-negative/raw.json` | `87f73ce324a027b4acf98e3c133d50fceedadadddf35c4809af97fb3dae7012e` |
| `dfb-template-native-entrypoint` | `dfb-taint-swift-native-entrypoint-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-entrypoint-positive/raw.json` | `44458fc9e4aeba1a77e998cd92e9c0101ab4c05f3382f65d84939fa122b16718` |
| `dfb-template-native-persistence` | `dfb-taint-swift-native-persistence-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-persistence-negative/raw.json` | `39396f0018ed3603c4f7f403c0811dcf9b108fac2af9d4b557d3373756f7c885` |
| `dfb-template-native-persistence` | `dfb-taint-swift-native-persistence-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-persistence-positive/raw.json` | `d4ab9738f52d94045e7f3487f363c41f02c2b2c7e2350f2b847b3d25a59231c1` |
| `dfb-template-native-propagator` | `dfb-taint-swift-native-propagator-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-propagator-negative/raw.json` | `eaf24e6d13595027203229e4ae8582bffd0a55838ca9ab5bb232251b3298aaea` |
| `dfb-template-native-propagator` | `dfb-taint-swift-native-propagator-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-propagator-positive/raw.json` | `26419feb001299085596153e4eee42b048624f31ab3fe7962268bc6a64bf7155` |
| `dfb-template-native-sanitizer` | `dfb-taint-swift-native-sanitizer-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-sanitizer-negative/raw.json` | `c9260113a9bb7dc66709f1716c108269d8d269a0110d704ea1b0fbcbd6eb147b` |
| `dfb-template-native-sanitizer` | `dfb-taint-swift-native-sanitizer-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-sanitizer-positive/raw.json` | `b210dd1e5b31c9802e93117ba5f8f8ade266fce05d833e5475488919e118c472` |
| `dfb-template-native-source-sink` | `dfb-taint-swift-native-source-sink-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-source-sink-negative/raw.json` | `7e78806be611047f7ce6e6848791addea1ae5c1fe6714aae791c2ecef1fa6c65` |
| `dfb-template-native-source-sink` | `dfb-taint-swift-native-source-sink-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-source-sink-positive/raw.json` | `710efeaa60017be14eb6eea8ea728e83bfab286a062014f65bed15a2c5d4568b` |
| `dfb-template-native-summary` | `dfb-taint-swift-native-summary-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-summary-negative/raw.json` | `277c45e1f1046afdd4f5848f99aba0c2e32d68d49439a649b235447fb37b5f87` |
| `dfb-template-native-summary` | `dfb-taint-swift-native-summary-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-native-summary-positive/raw.json` | `f03d5915a8128704653b049a3c2a72c9e26011de255b136804d8f23c6867b854` |

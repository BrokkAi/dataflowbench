# Scorecard `codeql-swift-calibration-taint-taint-benchmark-controlled`

Adapter `codeql-swift-calibration`: `codeql` `2.27.7` (build `codeql:f04a867048320276218e1eb3f1d5c376540de039;swift-extractor:d7e3013fa1d4845275c9fd2bdf65a37d9a5820b36012bf9e896c1e9175d18800;schema:a976c843fdba75eb23400266f7b95bba21712fa199b2b7725a48a4ace5793c89;packs:6d7d3f133fd0a39190a7d4a24dd0f30c71ad051cac7433c6846f48ef76377df2`, adapter version `swift-normal-v0101`, configuration `ec777149d14aec0293d6dd9710998bf20eaa9f606dfe96e3493883b71feaa52f`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/codeql-swift-calibration.json` (`sha256:070400b11faa512934ed7eaa8d2d9a9f4363b069c7b9c982f5985492174b0726`, normalized `sha256:070400b11faa512934ed7eaa8d2d9a9f4363b069c7b9c982f5985492174b0726`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `swift`, tier `calibration`

Outcome coverage: `reached` 0, `not-reached` 0, `inconclusive` 4, `unsupported` 0, `runner-error` 0, total 4. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

Calibration cases exercise schemas and adapters; they do not contribute to a correctness score.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-modeled-external-summary` | `dfb-taint-swift-modeled-external-summary-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-modeled-external-summary-negative/raw.json` | `9a9218d2e255dcee4d2cecdb8ea6f157fd0adc2f40d6cc195e124254abdd811a` |
| `dfb-template-modeled-external-summary` | `dfb-taint-swift-modeled-external-summary-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-modeled-external-summary-positive/raw.json` | `1a24f953694a5aab9bb1c704d65d2399eea171301c5478e2cba010b2263c144f` |
| `dfb-template-one-hop-relay` | `dfb-taint-swift-one-hop-relay-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-one-hop-relay-negative/raw.json` | `d4ee9905aa8bb44be6a33a86050c6bb5f37e16169565396cc0f5910a0c8d5210` |
| `dfb-template-one-hop-relay` | `dfb-taint-swift-one-hop-relay-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/swift-common-v2/current108-v0101-01/dfb-taint-swift-one-hop-relay-positive/raw.json` | `1f9b3333575cc75ed8cc1d04968919c8ba37bd21318fbcb2fabebb4d9a2e2459` |

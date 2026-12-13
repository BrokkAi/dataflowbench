# Scorecard `codeql-swift-calibration-taint-taint-benchmark-controlled`

Adapter `codeql-swift-calibration`: `codeql` `2.27.6` (build `codeql:94ad80683a0316b5828a349df81edfda8805d15a;swift-extractor:4a0f77d2cf0398451c3036a94ba80b1a3cebed8a5597fbcc2ebf94b9ae7e2080;schema:a976c843fdba75eb23400266f7b95bba21712fa199b2b7725a48a4ace5793c89;packs:fb47dc786441189213937dae9638efe8b0878e04e0be56c3d349ce03d6ceb4bc`, adapter version `swift-normal-v0100`, configuration `addea773f10ec672e7c51f7491bdb7de04cae260a909b379589da639340ccdd6`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/codeql-swift-calibration.json` (`sha256:c2a6cc882ad2d59e22f8b529f72d346cfcc18ae12f3303df2a3799ab83d0043a`, normalized `sha256:c2a6cc882ad2d59e22f8b529f72d346cfcc18ae12f3303df2a3799ab83d0043a`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `swift`, tier `calibration`

Outcome coverage: `reached` 0, `not-reached` 0, `inconclusive` 4, `unsupported` 0, `runner-error` 0, total 4. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

Calibration cases exercise schemas and adapters; they do not contribute to a correctness score.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-modeled-external-summary` | `dfb-taint-swift-modeled-external-summary-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-modeled-external-summary-negative/raw.json` | `2fdbf8ec66d27fb044f70d2c7dbd15ee1dc4e0a269513779ec0d303470d7ff67` |
| `dfb-template-modeled-external-summary` | `dfb-taint-swift-modeled-external-summary-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-modeled-external-summary-positive/raw.json` | `7f6446c361d781f0500edf1460866dd7de5c83bfa76e9f2cac13d9ec25c851a9` |
| `dfb-template-one-hop-relay` | `dfb-taint-swift-one-hop-relay-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-one-hop-relay-negative/raw.json` | `15d04cdb8842cabb7dab327f1acc462d73200d7a5b353dc41116fdc516364221` |
| `dfb-template-one-hop-relay` | `dfb-taint-swift-one-hop-relay-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/swift-common-v2/current108-v0100-01/dfb-taint-swift-one-hop-relay-positive/raw.json` | `c292e8cc4e8e64abcd67d8016ebf209a169bd8f052453e04712cf2ac3deecf4f` |

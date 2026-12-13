# Scorecard `joern-swift-calibration-taint-taint-benchmark-controlled`

Adapter `joern-swift-calibration`: `joern` `4.0.699` (build `joern-cli:4.0.699;engine:1204437f8f115e919c4776108e4df0db97e359683b15325adc62cbbc30fd5254;frontend:f8cf5be6fdbff08cd1f34f05057bedd33f012ac7d2484a8b3f4f0d688cc56bde`, adapter version `joern-normal-v0100`, configuration `55811dfb618896846b38f29ba3792942ef37d09045e5384dd45e64478b5ce39b`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/joern-swift-calibration.json` (`sha256:5947a86f8e3a6bc9bdac286ad1297fd510ea7df1f9e99c60347e257a0b0f9f82`, normalized `sha256:5947a86f8e3a6bc9bdac286ad1297fd510ea7df1f9e99c60347e257a0b0f9f82`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `swift`, tier `calibration`

Outcome coverage: `reached` 0, `not-reached` 0, `inconclusive` 4, `unsupported` 0, `runner-error` 0, total 4. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

Calibration cases exercise schemas and adapters; they do not contribute to a correctness score.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-modeled-external-summary` | `dfb-taint-swift-modeled-external-summary-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-modeled-external-summary-negative/raw.json` | `369fc06619dd4404bc350797de458cd020c3b4f527fb8f97888e0e1a2968b5a7` |
| `dfb-template-modeled-external-summary` | `dfb-taint-swift-modeled-external-summary-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-modeled-external-summary-positive/raw.json` | `4d25ac0b99f0b203561c8bc94044657f85610ae04d6fefd91c72a64e61fdb61f` |
| `dfb-template-one-hop-relay` | `dfb-taint-swift-one-hop-relay-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-one-hop-relay-negative/raw.json` | `a7107b4dd630349a072ddfdac0ebc44e788dcc08fc59124fb6de171753e36069` |
| `dfb-template-one-hop-relay` | `dfb-taint-swift-one-hop-relay-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/joern-common-v2/current108-v0100-01/dfb-taint-swift-one-hop-relay-positive/raw.json` | `2bc941a9278a8828c3574f683505a3b6a09b306522fa46f2479344a0707a4874` |

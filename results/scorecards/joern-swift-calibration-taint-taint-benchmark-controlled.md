# Scorecard `joern-swift-calibration-taint-taint-benchmark-controlled`

Adapter `joern-swift-calibration`: `joern` `4.0.720` (build `joern-cli:4.0.720;engine:a6518fdc6e0bbc525004d84411ac061bb0a321ac2c7f8131b521cd1942b2d98e;frontend:a9a0303209f14c87f47b1ca0effa95b0e34a1013b3208ec945e59f07248119bb`, adapter version `joern-normal-v0101`, configuration `8d00959fee08e91d559a67ce32b17177e18854fdcd49b079344e58af48029d15`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/joern-swift-calibration.json` (`sha256:d691823326d742f9bfe3443f06b574e221fa7cbc7973d0520abbc088f560543b`, normalized `sha256:d691823326d742f9bfe3443f06b574e221fa7cbc7973d0520abbc088f560543b`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `swift`, tier `calibration`

Outcome coverage: `reached` 0, `not-reached` 0, `inconclusive` 4, `unsupported` 0, `runner-error` 0, total 4. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

Calibration cases exercise schemas and adapters; they do not contribute to a correctness score.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-modeled-external-summary` | `dfb-taint-swift-modeled-external-summary-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-modeled-external-summary-negative/raw.json` | `782c5d28a957734d978475c66d714007c0161d210c29efb9a845e21581410df8` |
| `dfb-template-modeled-external-summary` | `dfb-taint-swift-modeled-external-summary-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-modeled-external-summary-positive/raw.json` | `dec3cf9772a97ca9a771be0568cc2352831ace1b6667122bc1008a8bf58e81b6` |
| `dfb-template-one-hop-relay` | `dfb-taint-swift-one-hop-relay-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-one-hop-relay-negative/raw.json` | `258414aac24fcd82d1b2b97358d8a03cb583b16810b54ca4560e1769e8ba91dd` |
| `dfb-template-one-hop-relay` | `dfb-taint-swift-one-hop-relay-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-common-v2/current108-v0101-01/dfb-taint-swift-one-hop-relay-positive/raw.json` | `56272eacf21832cebfa0197175fea1aa8c5e9587d02b1bd407987fb6cfb91a4d` |

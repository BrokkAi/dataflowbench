# Scorecard `semgrep-java-native-taint-taint-tool-native`

Adapter `semgrep-java-native`: `semgrep` `1.190.0` (build `semgrep-oss:1.190.0 — 1.190.0 over the pinned snapshot vendored from https://github.com/semgrep/semgrep-rules into adapters/semgrep/native/v0.10.1/java`, adapter version `0.1.0`, configuration `e85f52d129cd80d371a44c843b0d7c5268ce84627caf0989f315a53099565614`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/semgrep-java-native.json` (`sha256:8cf4bd35015692aa177a01b64280be61c4bc95cd3a133f99dfc2084ddf71db6f`, normalized `sha256:8cf4bd35015692aa177a01b64280be61c4bc95cd3a133f99dfc2084ddf71db6f`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-entrypoint-negative-unsupported.json` | `8cf7a471b38b837491ac4677bcd8f99416ed70a388ae1618c0ee68c647b7bd2c` |
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-entrypoint-positive-unsupported.json` | `dd72050e8b00cde8446db43ed375517c0324ac89e5ddf0c9896121a8bf11c084` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-persistence-negative-unsupported.json` | `25b36441290f4aa2c1e6d4625f41ee7d5a1832cab97dc0b35783d86c628d4881` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-persistence-positive-unsupported.json` | `0ead689db88a052c4925d2dfe7e83ef2344db8f789cfdc17399587dd36a21c6d` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-propagator-negative-unsupported.json` | `ca7e29291d4cb0c542b3d7dd6eb5c7f3781e15f85b1dc641bc313fb2fe673434` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-propagator-positive-unsupported.json` | `9823cf5a15b34548153ae43d13d3f66b8fc59ccbf08e5649b1cf48281785fd5d` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-sanitizer-negative-unsupported.json` | `31bb27ad8d57be3724adaf3f88a591e20b8e4f37e6e1a88fb578518cb7d71fb3` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-sanitizer-positive-unsupported.json` | `407f223891204c2dd6b372e4dade60c23039d00c79a2481111a8887512619a76` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-source-sink-negative-unsupported.json` | `fdbeb620296afa517d827e6f1650a5024dbb2dd1c7d4d6ee41fe3511c8281df7` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-source-sink-positive-unsupported.json` | `177eea4f5b0f3cecdc061f9c2b2e768abbd361e8b8defcd9878262779c5accbf` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-summary-negative-unsupported.json` | `d6828e1bc6e31e9c257d4b3934bb63e4a54f9a2a4bad495be054d0a7665cdeeb` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-native/dfb-taint-java-native-summary-positive-unsupported.json` | `4cdb12f97f10abe9120aaf1f114b213dfc54a1893a4b1f9ee352abbf0a824dde` |

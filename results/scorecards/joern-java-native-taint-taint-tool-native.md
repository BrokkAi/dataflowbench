# Scorecard `joern-java-native-taint-taint-tool-native`

Adapter `joern-java-native`: `joern` `4.0.720` (build `joern-cli:4.0.720 — 4.0.720 DefaultSemantics only`, adapter version `0.1.0`, configuration `91665f6eb1c79490715a4c108e3ad6df9c27e106d174956a84ac7a8fb6c478c2`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/joern-java-native.json` (`sha256:81642d7a531b2b2638bee9457ecf3a144c3a37e9599b0918f977e9790cf1673e`, normalized `sha256:81642d7a531b2b2638bee9457ecf3a144c3a37e9599b0918f977e9790cf1673e`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-entrypoint-negative-unsupported.json` | `11029620246c9b78eb380bfc1f63176899bc12cb7a3ca99c55d833ebc959fc40` |
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-entrypoint-positive-unsupported.json` | `37426fb881181463e721adbe44cdfa9b3e849a80b8f3e1d5e7dc4f981e8e4311` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-persistence-negative-unsupported.json` | `c7959cc44ab70058223fad85f66820c4389090e5d192543953b0a192b7a7e75f` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-persistence-positive-unsupported.json` | `8606ea8c9d9f8661a169402ec64c5b6876587497dea93fce19bd21753b640e97` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-propagator-negative-unsupported.json` | `d9507278fa8dd2109a591e790a375d918394424324c43d4ab40490e1c60c67c2` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-propagator-positive-unsupported.json` | `4532fe42a1c2f27d71c0c4ed3b912701f92eaab8aa74bc8c5a724aabc09961af` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-sanitizer-negative-unsupported.json` | `5fd4a7d3d6fd941846e38ab091d37086da6f2e877a37292fc70a3dc885353c90` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-sanitizer-positive-unsupported.json` | `62a4e902289201e71ba67309182a7eda3e0683ed4be3028b76dacffabf48f13d` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-source-sink-negative-unsupported.json` | `2a1db95402ffd9611661b7aeb6c254506fd16ed61fd617a0fbfe58d8826f6aa1` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-source-sink-positive-unsupported.json` | `431e72eeed99ab70fa79db9c6cc44bc05d282047a93947fc2f7bdaa450080abd` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-summary-negative-unsupported.json` | `5cc5bec33ddebd88b7756c512e3bd90bab16431d205bb1dd8ed40bdbce123a76` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/joern-java-native/dfb-taint-java-native-summary-positive-unsupported.json` | `dcd754fd84935fbe002d2f38d758025edf60f4dd853970691a27d5e158d72073` |

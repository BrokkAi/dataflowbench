# Scorecard `bifrost-java-native-taint-taint-tool-native`

Adapter `bifrost-java-native`: `bifrost` `bifrost 0.17.4` (build `747382f2fe1d435ecf3aa337b9944b0a904f7c8a — bifrost 0.17.4 — standalone engine; empty shipped policy catalog; open-pack acquisition disabled; BIFROST_OPEN_PACKS_DISABLE=1`, adapter version `0.1.0`, configuration `4499b1c430270f61b1f635c65f320c0666afdfa78c18217e69373d4d31b812c0`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/bifrost-java-native.json` (`sha256:70617a2f597ce31b160cce454f42847bf05f6c8f3977afa46e748425fde5640c`, normalized `sha256:70617a2f597ce31b160cce454f42847bf05f6c8f3977afa46e748425fde5640c`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-entrypoint-negative-unsupported.json` | `61e6ae4b8addc33377dadc61166b6b7d631636e2b2bf932eb3248b4b94b6fbcb` |
| `dfb-template-native-entrypoint` | `dfb-taint-java-native-entrypoint-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-entrypoint-positive-unsupported.json` | `fa76afbdf25b0756d6d94e3cc2bc043c58364d152870281e18cc91fc248dfe50` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-persistence-negative-unsupported.json` | `104523d1d6d1d04cdc197bdf3418c5ad92f3af8f18e7c79bb4fe1269795d92cc` |
| `dfb-template-native-persistence` | `dfb-taint-java-native-persistence-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-persistence-positive-unsupported.json` | `e561df54b301f77a206341c0ed33731dec6eebb6db004fe2c881d53bd02e9514` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-propagator-negative-unsupported.json` | `85fca1793cd3c9ea7df31373198b2918bd36c3f52f2356b434032d9de8d52698` |
| `dfb-template-native-propagator` | `dfb-taint-java-native-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-propagator-positive-unsupported.json` | `6feb15588bd1cf49e69557015214c07408ef768cdda54dd18b35fda6994511c9` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-sanitizer-negative-unsupported.json` | `f1cb7007456ad275024b2b55412613f84f6329b454e746495d342da64aaaa058` |
| `dfb-template-native-sanitizer` | `dfb-taint-java-native-sanitizer-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-sanitizer-positive-unsupported.json` | `93635fdaf653dea467747871cece77faadddbe498b8ed7878f2f893014a7dfb5` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-source-sink-negative-unsupported.json` | `9fa5fb96fc5f9926fd27aebabfcd0ee6b3e1a387fa4ce021e49b08ac863d413b` |
| `dfb-template-native-source-sink` | `dfb-taint-java-native-source-sink-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-source-sink-positive-unsupported.json` | `5c5f58a8b77011395ec282772b4e04957f8e766e0b5847592faf494b2752ad6e` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-summary-negative-unsupported.json` | `19b9f3187435b4b680f3984378631546dca9a7c97ab83cd8980faed3eee3d990` |
| `dfb-template-native-summary` | `dfb-taint-java-native-summary-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-java-native/dfb-taint-java-native-summary-positive-unsupported.json` | `9a6f0aafc22301c36336d39c7e4468f279a7a8a53608fd3d79d7c8174d1461f0` |

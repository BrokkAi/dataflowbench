# Scorecard `semgrep-python-native-taint-taint-tool-native`

Adapter `semgrep-python-native`: `semgrep` `1.190.0` (build `semgrep-oss:1.190.0 — 1.190.0 over the pinned snapshot vendored from https://github.com/semgrep/semgrep-rules into adapters/semgrep/native/v0.10.1/python`, adapter version `0.1.0`, configuration `827ecad76e5da9544b5c6d3e1a243b55af1421062852d4b7633f0fb8ad08d983`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/semgrep-python-native.json` (`sha256:85a9101cce570e02a37cde37e1bd432128e0345a61b759a82d8c34b83116465f`, normalized `sha256:85a9101cce570e02a37cde37e1bd432128e0345a61b759a82d8c34b83116465f`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `python`, tier `modeling`

Outcome coverage: `reached` 10, `not-reached` 2, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 12. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 100.0% | 100.0% |
| `heap-field-sensitivity` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 100.0% | 100.0% |
| `local-flow` | 6 | 0 | 4 | 2 | 0 | 0 | 0 | 100.0% | 66.7% |
| `sanitizer` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 100.0% | 100.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 91.7%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-entrypoint-negative.json` | `116e6809ced43b7f9cc22b9dd75711cb1a437914350171208fd7624a32d30572` |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-entrypoint-positive.json` | `a538c50e8ebe5a834f3cbaf5478dafc0f87f95fdf4a27fded414c30b21880d47` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-persistence-negative.json` | `2a22c7936996893013962f9b34685daced8f30415451fb143565544549bd8bfa` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-persistence-positive.json` | `e7e77c79e97f0149a889e623d662dbdab81a75735892be8361be9ba34cd92c9e` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-propagator-negative.json` | `c66beb9fa65a6c61dc35d4294074d855ef4504d3e7d08387b59254223457f3b7` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-propagator-positive.json` | `cc7fd6616882cb853264f064dcf86031bcd7072e6091285bc86927e69f167d9e` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-sanitizer-negative.json` | `4eb8530a26512627940f5d1b8a2a13cc8185c2d82afb04451440170e54e6991b` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-sanitizer-positive.json` | `5d67037f136ed605f13176800419d610139cb9ba7eb67e464572d0afa276121a` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-source-sink-negative.json` | `a4242edac2086aebf6a0c3b95e2d93228aa3bc0ed8080d9c2db0df829301823a` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-source-sink-positive.json` | `8facd5fd6d87e61cece41e87d12cdd011caaeb455ac7e62d40f629a6355a9215` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-summary-negative.json` | `63747dddee0d9d129bb27bbd5abc0a8460da49e4c2a6ff8524b25688bd3bbdc5` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-python-native/dfb-taint-python-native-summary-positive.json` | `c9f9599944a00b7b47347d10f11055bc9261db3bb2c1cd16dafe509229f0efb7` |

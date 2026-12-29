# Scorecard `semgrep-java-modeling-taint-taint-benchmark-controlled`

Adapter `semgrep-java-modeling`: `semgrep` `1.190.0` (build `semgrep-oss:1.190.0`, adapter version `0.1.0`, configuration `d25d4a4058ae7bd67131d38d05d0579a642ad1841071f965719dd8cea7efd59e`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/semgrep-java-modeling.json` (`sha256:0e906c72d3671f1338f169c5a63f23e986fb1759fea651ac988ec0fb34333f61`, normalized `sha256:0e906c72d3671f1338f169c5a63f23e986fb1759fea651ac988ec0fb34333f61`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `java`, tier `modeling`

Outcome coverage: `reached` 5, `not-reached` 5, `inconclusive` 0, `unsupported` 14, `runner-error` 0, total 24. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 2 | 0 | 0 | 2 | 0 | 4 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 0 | 4 | 0 | n/a | n/a |
| `interprocedural-flow` | 0 | 0 | 0 | 0 | 0 | 12 | 0 | n/a | n/a |
| `local-flow` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 0 | 0 | 0 | 0 | 0 | 2 | 0 | n/a | n/a |
| `sanitizer` | 1 | 0 | 0 | 1 | 0 | 2 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-declared-sink-negative.json` | `6b3c35d162e941ff8c707e440e1c6e04a1f05d3c4ed905e7472d86bcb3f8c6b9` |
| `dfb-template-model-declared-sink` | `dfb-taint-java-model-declared-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-declared-sink-positive.json` | `eee495a133fa589f6933f0f527058a813ccc4ec067247933b35015c31c7f042b` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-declared-source-negative.json` | `1a12b80d318d016612a43d31a2a077c11cca90448cce784b873ef4faa6e0d5e3` |
| `dfb-template-model-declared-source` | `dfb-taint-java-model-declared-source-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-declared-source-positive.json` | `d8db9cc7f3b991483e000df9abbd5f7d958cc4a3d5613f47b0053b004b3250f4` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-entrypoint-parameter-negative.json` | `1b6489c6406f3294f88d2e8eb5b3e75dd95b39c59e2e185aa05fb96e4eb0a7bf` |
| `dfb-template-model-entrypoint-parameter` | `dfb-taint-java-model-entrypoint-parameter-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-entrypoint-parameter-positive.json` | `e5e62b4173d4ba8ac868b27fe1c7dea6afe1eaf8a194619c73b81875ce4cd3aa` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-entrypoint-selectivity-negative.json` | `6f1d3cd6132986143e9af20e0fb9d8604eaac2a723dd3d2ac72f9f1ba4eeb301` |
| `dfb-template-model-entrypoint-selectivity` | `dfb-taint-java-model-entrypoint-selectivity-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-entrypoint-selectivity-positive.json` | `f6ac4a9d7b54e30f0ff2e408d552f29f5aa210b72763e3adb9fa391e7b6a9e93` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-opaque-propagator-negative-unsupported.json` | `2cf107e1840ba4cba6599c876b90b042076eb2ac2bbc16752bd05b880399c442` |
| `dfb-template-model-opaque-propagator` | `dfb-taint-java-model-opaque-propagator-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-opaque-propagator-positive-unsupported.json` | `37627a6220fbddd4a458aeba4073c68ba14128b0641dc500b3d1a302f390fb28` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-propagator-position-negative-unsupported.json` | `d0edb920e4661647bae92468448abf1553dd83439a395525ca279cdb5564b1be` |
| `dfb-template-model-propagator-position` | `dfb-taint-java-model-propagator-position-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-propagator-position-positive-unsupported.json` | `da7d571e45b34eede1e2416fee562a848e70b13e8030ea33b8e4ebe36f2e05dc` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-sanitizer-kill-negative.json` | `30ce04b8eb1b54443fd29b1aec37c499025331f6b6f61ef7a21ce9439cdd40da` |
| `dfb-template-model-sanitizer-kill` | `dfb-taint-java-model-sanitizer-kill-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-sanitizer-kill-positive.json` | `2911b2ac773f1bcd360c779be9ec4c1ebd3ad795ae856dfb46ec951def220b7d` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-sanitizer-selectivity-negative-unsupported.json` | `aaa3415892ebdaaafbd1122da347bc89a09981a3d1c8f6e4e0bdc3a066b30808` |
| `dfb-template-model-sanitizer-selectivity` | `dfb-taint-java-model-sanitizer-selectivity-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-sanitizer-selectivity-positive-unsupported.json` | `0eee80a686f0645e3d2269a2b8d8aa598c2702f0f421012151f787b1efe24897` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-store-roundtrip-negative-unsupported.json` | `d41d3650a2b2a344693241b6e9b8308be7f81af70628802cd557eeca23ddb048` |
| `dfb-template-model-store-roundtrip` | `dfb-taint-java-model-store-roundtrip-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-store-roundtrip-positive-unsupported.json` | `61d25819ee600f87cbfba0333570f0e87cf093070e74a57de18693a5483b56df` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-store-separation-negative-unsupported.json` | `640fc37bf2fd49df8982da7ec1d64ece4558dc6b6c6f3884e427b2b99e412df5` |
| `dfb-template-model-store-separation` | `dfb-taint-java-model-store-separation-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-store-separation-positive-unsupported.json` | `14b0a114043bd2a02d0f0c0d17e27ac4cd30193f5fe578043e79b1bd86c3c6db` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-summary-field-negative-unsupported.json` | `30614e87f448967d06e62f643460e487f5803882eaf11d97968444a0aaaea797` |
| `dfb-template-model-summary-field` | `dfb-taint-java-model-summary-field-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-summary-field-positive-unsupported.json` | `601c0b056ee116a66bccd903d15b9d2727e682716258d1311b81f305c0e3d448` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-negative` | negative | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-summary-through-negative-unsupported.json` | `f17f7e12134fa8d2b32d2a32d1f0101fee4ab080025dd6131d4bacea67f7ed92` |
| `dfb-template-model-summary-through` | `dfb-taint-java-model-summary-through-positive` | positive | `unsupported` | unsupported | `reports/releases/v0.10.1/publication-v1/capture/raw/semgrep-java-modeling/dfb-taint-java-model-summary-through-positive-unsupported.json` | `4a5a1f82342589cd9ddf80ef5475f3f64e855550d3bdb912ac08751f9f40c926` |

# Scorecard `codeql-python-native-taint-taint-tool-native`

Adapter `codeql-python-native`: `codeql` `2.27.6` (build `codeql-cli:94ad80683a0316b5828a349df81edfda8805d15a — 2.27.6 shipped suite codeql/python-queries@1.8.12:codeql-suites/python-security-extended.qls`, adapter version `0.1.0`, configuration `a75387d8cf998e8819903845f57c8b4fc1f825c30e10c14c5e76f8e9d8605d60`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/codeql-python-native.json` (`sha256:53ff381273a2465d3ea4443425d4a9a53c1b66131e719f947a9c5bc71157c6a5`, normalized `sha256:53ff381273a2465d3ea4443425d4a9a53c1b66131e719f947a9c5bc71157c6a5`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `python`, tier `modeling`

Outcome coverage: `reached` 8, `not-reached` 4, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 12. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `external-summary` | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 100.0% | 100.0% |
| `local-flow` | 6 | 0 | 2 | 4 | 0 | 0 | 0 | 100.0% | 33.3% |
| `sanitizer` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 100.0% | 100.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 58.3%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-entrypoint-negative.sarif.json` | `04c14f7dd3cfd29650a072d47b7c1f8ce1ad73b7a1b8223840c6745b17ca57a5` |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-entrypoint-positive.sarif.json` | `897c90826a8831af7102f13b249eb3ba278fbc0b14f7f8121fabf9b1403b53ad` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-persistence-negative.sarif.json` | `97c557ed7c510efa6074706d31be44a1ddc944e4396e2de05a63ec2200d0a222` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-persistence-positive.sarif.json` | `b472d4c5b9db2075251b7897f27cbec3cb254ca1c9d0e291f88b150499a7e9e1` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-propagator-negative.sarif.json` | `c21c4fcb90ad14996a083a8a2b11bd82ed8f0a0e1457a322f39593dbca2cfdf2` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-propagator-positive.sarif.json` | `19bc4eaef113f1f05ac41a7cced65703bb1755acb2a16b05b1b3b72a4693db38` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-sanitizer-negative.sarif.json` | `a9dbfffc034ed1a0c0a59e5b0ecfdb2581cc022d68d4e7f8f6ee3b96063862ca` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-sanitizer-positive.sarif.json` | `0ab5e58613eaa6d245d5b861f14dc7c367482ae2cca181f18fa880c0806d251a` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-source-sink-negative.sarif.json` | `086928ee9d4ffce4b35e90f0fdab5a22cd3566c30b89fe05aab1b6f41b395039` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-source-sink-positive.sarif.json` | `c17e75be27bbff76f9f116d6e05b30f50023257f55af36c13ba3ae958e543c58` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-summary-negative.sarif.json` | `941d69cfb19fad4651b291d24a193b3b7acc7971cbedb7951971cd7fcc3af7cc` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-summary-positive.sarif.json` | `8054340066c4b959f9484149f639b03d99c62e1bbce5d7bde66214ded4e06260` |

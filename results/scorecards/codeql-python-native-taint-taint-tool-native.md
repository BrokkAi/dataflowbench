# Scorecard `codeql-python-native-taint-taint-tool-native`

Adapter `codeql-python-native`: `codeql` `2.27.7` (build `codeql-cli:f04a867048320276218e1eb3f1d5c376540de039 — 2.27.7 shipped suite codeql/python-queries@1.9.2:codeql-suites/python-security-extended.qls`, adapter version `0.1.0`, configuration `e0fe1c3b82c902161c671fcd144c6f9a8463c3b4a489674a48804995deb951bc`).

Track `taint`, score dimension `taint`, model profile `tool-native`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/codeql-python-native.json` (`sha256:8fa0a1f709ac94266a21a7be5370312ec924f50088a834b70fd4bf1bbc1fbca0`, normalized `sha256:8fa0a1f709ac94266a21a7be5370312ec924f50088a834b70fd4bf1bbc1fbca0`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-entrypoint-negative.sarif.json` | `59ff955dc1ea4460317146a0ade16dc1d5da4e14f90a8944432cd182cd01837a` |
| `dfb-template-native-entrypoint` | `dfb-taint-python-native-entrypoint-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-entrypoint-positive.sarif.json` | `f3f399a6afc112877208c5fe49fee04130f6bc3583d5497ef50fb13c64c58e46` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-persistence-negative.sarif.json` | `0c35179a916ae2ae89232bce7e3d5f0a79dcd20fdfc61a379ac4657a55a560b4` |
| `dfb-template-native-persistence` | `dfb-taint-python-native-persistence-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-persistence-positive.sarif.json` | `f0d2f6a0f2965924cc8dd285ecb4c4008889e8d22d82987c57430ffebaae7696` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-propagator-negative.sarif.json` | `fbb23c136a7e6593852d59028bb45971eb9fe1524a0cabf0da6542cd45449fc0` |
| `dfb-template-native-propagator` | `dfb-taint-python-native-propagator-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-propagator-positive.sarif.json` | `db5ffb5172ecb2f5d77e23bb38a40aee6f94413f313b691de18263886411aa38` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-sanitizer-negative.sarif.json` | `527c8ec84d310178cc87514d554b647a0cdbc8dd5cf220b3b42928f15362bd22` |
| `dfb-template-native-sanitizer` | `dfb-taint-python-native-sanitizer-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-sanitizer-positive.sarif.json` | `6b1e5a100fced4296fbf249875d4fd31ea989ac6f803dcf844395372a2cab0e8` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-source-sink-negative.sarif.json` | `14226fed1624e4093b905f8ee01a2e0bf7f21f4031fd4426c426089e120778fc` |
| `dfb-template-native-source-sink` | `dfb-taint-python-native-source-sink-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-source-sink-positive.sarif.json` | `b2edd06f1e99e5e50cd76c2c015aee0a555c2eb9cc8d7693ba9f0812e7762d43` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-summary-negative.sarif.json` | `f43dea9fdac32d4a8fb323d10747788cd4ed699c2442b410498607803a977823` |
| `dfb-template-native-summary` | `dfb-taint-python-native-summary-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-python-native/dfb-taint-python-native-summary-positive.sarif.json` | `2b6aa557585c3ce0c3c8cf1a70a2d6d29bbb22320615df5966124688ad95e8d2` |

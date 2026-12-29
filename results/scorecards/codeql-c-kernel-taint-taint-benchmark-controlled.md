# Scorecard `codeql-c-kernel-taint-taint-benchmark-controlled`

Adapter `codeql-c-kernel`: `codeql` `2.27.7` (build `codeql-cli:f04a867048320276218e1eb3f1d5c376540de039`, adapter version `0.1.0`, configuration `36660e85a6b57110092564477af37bdb6d9af0dd114e89f97c70519998298879`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/codeql-c-kernel.json` (`sha256:fb86db0c4c99f9687bceed42de2938630fda6b73dee39229405137f6ac79120f`, normalized `sha256:fb86db0c4c99f9687bceed42de2938630fda6b73dee39229405137f6ac79120f`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

## Language `c`, tier `core`

Outcome coverage: `reached` 28, `not-reached` 27, `inconclusive` 1, `unsupported` 0, `runner-error` 0, total 56. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `context-sensitivity` | 3 | 1 | 0 | 4 | 0 | 0 | 0 | 75.0% | 0.0% |
| `dynamic-dispatch` | 0 | 3 | 0 | 3 | 0 | 0 | 0 | 0.0% | 0.0% |
| `flow-sensitivity` | 7 | 0 | 2 | 5 | 0 | 0 | 0 | 100.0% | 28.6% |
| `heap-field-sensitivity` | 7 | 2 | 3 | 6 | 0 | 0 | 0 | 77.8% | 33.3% |
| `interprocedural-flow` | 11 | 3 | 1 | 13 | 0 | 0 | 0 | 78.6% | 7.1% |
| `local-flow` | 7 | 0 | 1 | 5 | 1 | 0 | 0 | 100.0% | 16.7% |
| `object-sensitivity` | 3 | 2 | 1 | 4 | 0 | 0 | 0 | 60.0% | 20.0% |
| `path-sensitivity` | 3 | 0 | 1 | 1 | 1 | 0 | 0 | 100.0% | 50.0% |
| `recursion` | 5 | 0 | 1 | 4 | 0 | 0 | 0 | 100.0% | 20.0% |

Macro-average over semantic dimensions: TPR 76.8%, FPR 19.5%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 1 `inconclusive` outcome(s), produced by `codeql`. Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-alias-propagation-separation` | `dfb-taint-c-alias-propagation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-alias-propagation-negative.sarif.json` | `8563668eedcd3ab046428a4dd76f435f4b45429b5068ce932f7b0c87d8153419` |
| `dfb-template-alias-propagation-separation` | `dfb-taint-c-alias-propagation-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-alias-propagation-positive.sarif.json` | `c0dd94f9619d7ca358d19ffce8b4008470e86a1ccfd88e7947d4e757cb9b8c49` |
| `dfb-template-argument-position-separation` | `dfb-taint-c-argument-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-argument-position-negative.sarif.json` | `1fedc4f1ce00b8e0884da49e876201833dcef1728b978f5d7821cbb9a8132569` |
| `dfb-template-argument-position-separation` | `dfb-taint-c-argument-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-argument-position-positive.sarif.json` | `fb9ebd6f4576e37fa9ce917725df22784c8391332b93197dbc5df7ee1bab0c5d` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-c-expression-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-expression-negative.sarif.json` | `befc785a6028e3aed7c92548ccfebc93930e732d222fb03c0b8265df1862ff4c` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-c-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-expression-positive.sarif.json` | `23fbf164c871cfb98393b916dc9daa774535f3cec820d99398f612b07e08b88a` |
| `dfb-template-array-element-separation` | `dfb-taint-c-array-element-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-array-element-negative.sarif.json` | `3c55443a40c69523eac4cc583fc535520a352524d90e3fccd161cf567b0d3838` |
| `dfb-template-array-element-separation` | `dfb-taint-c-array-element-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-array-element-positive.sarif.json` | `155a00055ad48094ea926c12d3ebd7a7d8a700189b873884cb04c0b22a757e20` |
| `dfb-template-branch-join` | `dfb-taint-c-branch-join-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-branch-join-negative.sarif.json` | `e29ff73d477159c2d4876056ef4e43f194cdfd72735631b3fb4ba7fdaf28a704` |
| `dfb-template-branch-join` | `dfb-taint-c-branch-join-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-branch-join-positive.sarif.json` | `82520c5befe788ebcd42e59debbadb13ba1927657bddbd2a14f519324c339d7f` |
| `dfb-template-call-context-separation` | `dfb-taint-c-call-context-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-call-context-negative.sarif.json` | `0f65f24a73f0099bf5689386c29856a6cd1b05ed120f96622aad5ac3b2ec95c1` |
| `dfb-template-call-context-separation` | `dfb-taint-c-call-context-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-call-context-positive.sarif.json` | `b09d17e87d43051abff140dbea207c5093faf11d7cd131f1c2fb0534f7d70ebd` |
| `dfb-template-chal-callback-registration` | `dfb-taint-c-callback-registration-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-callback-registration-negative.sarif.json` | `91d4bd0714a2acaf113d247f9ca1915afa78508df71a76f09e0c52761a333cd5` |
| `dfb-template-chal-callback-registration` | `dfb-taint-c-callback-registration-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-callback-registration-positive.sarif.json` | `1e2f750bb39fc0f1a77344219bec4448c77642e2fde582090d368171e5f50482` |
| `dfb-template-chal-context-pair-depth2` | `dfb-taint-c-context-pair-depth2-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-context-pair-depth2-negative.sarif.json` | `1bb719da32a2bb37b38c30315b4d7dbf5491a1c7164aa8b2167f6f9c3a405f12` |
| `dfb-template-chal-context-pair-depth2` | `dfb-taint-c-context-pair-depth2-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-context-pair-depth2-positive.sarif.json` | `24fb9683109e420d9597c3eeebc5d7cc8ebca0cebd5fc501f4028fd9af2ddae8` |
| `dfb-template-chal-deep-relay-chain` | `dfb-taint-c-deep-relay-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-deep-relay-chain-negative.sarif.json` | `bde700737570ac6fa8e759106836f95ce9ccac79e650398b63d8201904f36a42` |
| `dfb-template-chal-deep-relay-chain` | `dfb-taint-c-deep-relay-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-deep-relay-chain-positive.sarif.json` | `aac7e85e5b000f58eb4122d4a6ee1ddaa5b377f0c5a3e99c5c97a4c0083d4ef6` |
| `dfb-template-chal-dispatch-table` | `dfb-taint-c-dispatch-table-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-dispatch-table-negative.sarif.json` | `6eba7207637b9a8bf5ea1078965f0e5f9ededac4642376d4e23d8766d6e772cd` |
| `dfb-template-chal-dispatch-table` | `dfb-taint-c-dispatch-table-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-dispatch-table-positive.sarif.json` | `8999f88fa614feecbd2922f3ba422356ba139323dbdc4cb18f8a33e12582eac8` |
| `dfb-template-chal-element-object` | `dfb-taint-c-element-object-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-element-object-negative.sarif.json` | `5c40a6299a7e52bda47232790df20c6e6dc28dc63372a79f443f2bf5f48b3519` |
| `dfb-template-chal-element-object` | `dfb-taint-c-element-object-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-element-object-positive.sarif.json` | `2a58c5e127bfc742e0385c91156057dc36457a7dde9226021aeebd47c914f0aa` |
| `dfb-template-chal-function-field` | `dfb-taint-c-function-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-function-field-negative.sarif.json` | `cdff263720fb51bc7cbb529b0b3ec030be243234af2b7d6e75f57e170bd9c4da` |
| `dfb-template-chal-function-field` | `dfb-taint-c-function-field-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-function-field-positive.sarif.json` | `17a22f713de39a275424d17f43bd946d0f1ac009f8293d413031efdbcc549c40` |
| `dfb-template-chal-map-iteration` | `dfb-taint-c-map-iteration-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-map-iteration-negative.sarif.json` | `10cabb45cf551b118f8c327cef4e738b22b8fe391e0f2b862f7b5beb166c6a98` |
| `dfb-template-chal-map-iteration` | `dfb-taint-c-map-iteration-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-map-iteration-positive.sarif.json` | `9daf26acc8f9aec1aff49e5eb7ce8300a725daad6d6602ead78348e2eef3b5f6` |
| `dfb-template-chal-mutual-recursive-transform` | `dfb-taint-c-mutual-recursive-transform-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-mutual-recursive-transform-negative.sarif.json` | `33570ddded58364ef942ff6951f0e8a83bb685193a851ece2f639f71f8e1f5ce` |
| `dfb-template-chal-mutual-recursive-transform` | `dfb-taint-c-mutual-recursive-transform-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-mutual-recursive-transform-positive.sarif.json` | `6ef61e21016bcb015e32c6df365e70de295573914ee836c1dd263d25741e700b` |
| `dfb-template-chal-nested-access-path` | `dfb-taint-c-nested-access-path-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-nested-access-path-negative.sarif.json` | `e12c2e714666fb8d30f9ab89d6db8d85736bf8418dc5f9dfd81efa970e75dc4a` |
| `dfb-template-chal-nested-access-path` | `dfb-taint-c-nested-access-path-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-nested-access-path-positive.sarif.json` | `d6547c8b77f010808be8b47d1e2a75c343cfcdb68bc3da107b3745f6de6c4dc5` |
| `dfb-template-chal-recursive-callback-transform` | `dfb-taint-c-recursive-callback-transform-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-callback-transform-negative.sarif.json` | `4ce3e33f96e39cee2f16f6c3c6c5ef9a470702859843dedf8662d12c3975a59d` |
| `dfb-template-chal-recursive-callback-transform` | `dfb-taint-c-recursive-callback-transform-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-callback-transform-positive.sarif.json` | `b3afde3de3368c89a2229d34f02b8eb1851e0c9a5aeedf1cb27dd9f97aa8d65f` |
| `dfb-template-chal-recursive-carry` | `dfb-taint-c-recursive-carry-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-carry-negative.sarif.json` | `578ad4ae4b9b5a58ee0766becf6a91823d65748928df2db0d79fe3f049425c3e` |
| `dfb-template-chal-recursive-carry` | `dfb-taint-c-recursive-carry-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-carry-positive.sarif.json` | `cff36aa26975dda0a29d8ab4b3341c4a621ce51c5ef37366afb2c704504c39b7` |
| `dfb-template-chal-recursive-heap-unwind` | `dfb-taint-c-recursive-heap-unwind-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-heap-unwind-negative.sarif.json` | `c8f50b99490dbf4bffda3f0068c3232b3f0a55825654a6665471e818f0680692` |
| `dfb-template-chal-recursive-heap-unwind` | `dfb-taint-c-recursive-heap-unwind-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-heap-unwind-positive.sarif.json` | `266e41761d7bd2e9b3be888aa3862954a292da16bd1beab8230d4b9fd97c91e8` |
| `dfb-template-chal-recursive-payload-transform` | `dfb-taint-c-recursive-payload-transform-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-payload-transform-negative.sarif.json` | `ae6fe4ff2761ffbd86c5f36c6973efc56d50ea326b5c3185fa16c35cbb15da92` |
| `dfb-template-chal-recursive-payload-transform` | `dfb-taint-c-recursive-payload-transform-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-payload-transform-positive.sarif.json` | `9fe3edf12273616ac8a9671cbfb613f94caf40b1cd9397d2f7c2ab72a0ff8ae7` |
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-direct-negative.sarif.json` | `c0449ea1102eefaed7335c7cf5d1fdd60eb1fca0be7d527b384930c2f1641b5e` |
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-direct-positive.sarif.json` | `83072c5de06881975451ef2ddf5a2a055d7de56d88414a13a85b8cc126bec170` |
| `dfb-template-infeasible-branch` | `dfb-taint-c-infeasible-branch-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-infeasible-branch-negative.sarif.json` | `e00e57ec5f8f3ad051311a524f7c07678edd31ce004632982d5eb58c72dc8ff8` |
| `dfb-template-infeasible-branch` | `dfb-taint-c-infeasible-branch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-infeasible-branch-positive.sarif.json` | `304dea91ead7e75f1acebbbdfa1ffe9ec3cff434eb40b3fd919de1ec2bc9ff4e` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-c-local-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-local-chain-negative.sarif.json` | `82bdbcb86738cc36e4fb8f19829c6b1e2cb597df863dc356afe9102f1355fecc` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-c-local-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-local-chain-positive.sarif.json` | `20c10b206016791d7cd4dde29ea72de80d7a34bcd6c2ac0310804016f70e64aa` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-c-local-overwrite-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-local-overwrite-negative.sarif.json` | `393c7b7b721b9c4a6ca980884a8174a42efa10232cbd9b823102fcef8860401e` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-c-local-overwrite-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-local-overwrite-positive.sarif.json` | `999a8430720d1d2fc46837db7fa941be5904bf5ce97036db8524457cb713d836` |
| `dfb-template-loop-carried-kill` | `dfb-taint-c-loop-carried-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-loop-carried-negative.sarif.json` | `22a6d858626dbae3bc83b7981def4e3da45208dc2d9d528d00192c1606a5fea2` |
| `dfb-template-loop-carried-kill` | `dfb-taint-c-loop-carried-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-loop-carried-positive.sarif.json` | `da500366e1d767bb10efc8d34042d3ec74373e4a2573c2aa441442c33ba72d8c` |
| `dfb-template-object-separation` | `dfb-taint-c-object-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-object-separation-negative.sarif.json` | `3d51bfbc724cfa4d3706d2828c89727a974c137b6fcc12d6d98061d83e4a3a69` |
| `dfb-template-object-separation` | `dfb-taint-c-object-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-object-separation-positive.sarif.json` | `1420c0648e19967ff68eb7e55519ef468b810c5d56dc1dd5bba5175639118cfb` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-c-return-relay-one-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-return-relay-one-hop-negative.sarif.json` | `4d724333256e644eba7db1f8ddbd67049f2983a9a5338ad3548542fe49d509e8` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-c-return-relay-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-return-relay-one-hop-positive.sarif.json` | `368c3561e57423d6bb06765bfd997f6d9d24cc9daee32d5a395ee97b597be7de` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-c-return-relay-two-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-return-relay-two-hop-negative.sarif.json` | `3739bb651fb48a888825556e9a7d3edcf079b6d49eb869a7e7bede8c6d571f28` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-c-return-relay-two-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-return-relay-two-hop-positive.sarif.json` | `a8278513bf6442c0dbc3cf394f06295ddadf0f2bd80a50390e44d64daf88660f` |
| `dfb-template-same-object-field-separation` | `dfb-taint-c-same-object-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-same-object-field-negative.sarif.json` | `8fcb5038a7c7597ee513b77b09dff5bc964d142095f4e2635dc0718eadfa8a26` |
| `dfb-template-same-object-field-separation` | `dfb-taint-c-same-object-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-same-object-field-positive.sarif.json` | `0bdcc3d6894587cee63e5062ac014b00b12354e915ea033eb219a51dd424b31e` |

## Language `c`, tier `precision-gap`

Outcome coverage: `reached` 6, `not-reached` 0, `inconclusive` 2, `unsupported` 0, `runner-error` 0, total 8. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `heap-field-sensitivity` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 100.0% | 100.0% |
| `local-flow` | 3 | 0 | 1 | 0 | 2 | 0 | 0 | 100.0% | 100.0% |
| `path-sensitivity` | 3 | 0 | 1 | 0 | 2 | 0 | 0 | 100.0% | 100.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 100.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 2 `inconclusive` outcome(s), produced by `codeql`. Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-constant-string-selector` | `dfb-taint-c-constant-string-selector-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-constant-string-selector-negative.sarif.json` | `94900ae27f6bc66f27727054873f9a918b1ac898f87ea63194366b450909db1a` |
| `dfb-template-constant-string-selector` | `dfb-taint-c-constant-string-selector-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-constant-string-selector-positive.sarif.json` | `e89a4fea8b2e804803c9306291137f0e8f69af53d5975b957ef2572a3b7066c0` |
| `dfb-template-folded-local-constant-conditional-expression` | `dfb-taint-c-folded-local-constant-conditional-expression-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-folded-local-constant-conditional-expression-negative.sarif.json` | `11e7feffd06e254bd370f0a7cba165778bc42aae71ff5c74d3b845fcf5d40754` |
| `dfb-template-folded-local-constant-conditional-expression` | `dfb-taint-c-folded-local-constant-conditional-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-folded-local-constant-conditional-expression-positive.sarif.json` | `a68cca83078105735af5947f06de5d0175cc317cc3b5a10ef528e9aee71f292a` |
| `dfb-template-folded-local-constant-if` | `dfb-taint-c-folded-local-constant-if-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-folded-local-constant-if-negative.sarif.json` | `f75633f383f43e2774f8c19ddd11980d8bc35672a96db1d9374feaead28393f8` |
| `dfb-template-folded-local-constant-if` | `dfb-taint-c-folded-local-constant-if-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-folded-local-constant-if-positive.sarif.json` | `ce5281fd43bfe6a7bb8897ced8e2b3196c76e546cf61a33e66fdd8cc624037a6` |
| `dfb-template-list-removal-index-shift` | `dfb-taint-c-list-removal-index-shift-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-list-removal-index-shift-negative.sarif.json` | `7b3b845b40ddb7155f37a24ed69a6ec714c3b25a7516ba42973094c10244cdad` |
| `dfb-template-list-removal-index-shift` | `dfb-taint-c-list-removal-index-shift-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-list-removal-index-shift-positive.sarif.json` | `37b9a2c566199df95c8b5ecca1d9914e159a2d52e90a0c660ca3033089fd1f88` |

## Language `c`, tier `language-extension`

Outcome coverage: `reached` 2, `not-reached` 0, `inconclusive` 0, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `flow-sensitivity` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% | n/a |
| `heap-field-sensitivity` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% | n/a |
| `interprocedural-flow` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% | n/a |
| `local-flow` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% | n/a |

Macro-average over semantic dimensions: TPR 100.0%, FPR n/a. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 0 `inconclusive` outcome(s). Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-c-error-code-return-path` | `dfb-taint-c-error-code-return-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-error-code-return-positive.sarif.json` | `e11f9aa8b484c06277b895798586ffd6ddb7fe5d33098ab7d562f4f54fdf4044` |
| `dfb-template-c-goto-cleanup-carry` | `dfb-taint-c-goto-cleanup-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-goto-cleanup-positive.sarif.json` | `8818b0566dceb9392911b54a7275b0001e19f8ba9afde3d4dd94e7527010114b` |

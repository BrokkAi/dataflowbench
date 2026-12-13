# Scorecard `bifrost-c-kernel-taint-taint-benchmark-controlled`

Adapter `bifrost-c-kernel`: `bifrost` `bifrost 0.16.0` (build `e9c1103f2e2af93cd645de4d832b74bd80131016`, adapter version `0.1.0`, configuration `345ccbcc40bfb14d3e17c434a5fca2ad103661d4318079bf4639e8d23a922585`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/bifrost-c-kernel.json` (`sha256:9a84a5fb4ae5bb9de8a468044e6feb9c719308382b0245602682603d748b9b6f`, normalized `sha256:9a84a5fb4ae5bb9de8a468044e6feb9c719308382b0245602682603d748b9b6f`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

## Language `c`, tier `core`

Outcome coverage: `reached` 21, `not-reached` 21, `inconclusive` 14, `unsupported` 0, `runner-error` 0, total 56. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `context-sensitivity` | 3 | 0 | 0 | 3 | 2 | 0 | 0 | 100.0% | 0.0% |
| `dynamic-dispatch` | 0 | 0 | 0 | 0 | 6 | 0 | 0 | n/a | n/a |
| `flow-sensitivity` | 4 | 0 | 0 | 4 | 6 | 0 | 0 | 100.0% | 0.0% |
| `heap-field-sensitivity` | 6 | 0 | 0 | 6 | 6 | 0 | 0 | 100.0% | 0.0% |
| `interprocedural-flow` | 8 | 0 | 0 | 8 | 12 | 0 | 0 | 100.0% | 0.0% |
| `local-flow` | 7 | 0 | 0 | 7 | 0 | 0 | 0 | 100.0% | 0.0% |
| `object-sensitivity` | 3 | 0 | 0 | 3 | 4 | 0 | 0 | 100.0% | 0.0% |
| `path-sensitivity` | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 100.0% | 0.0% |
| `recursion` | 2 | 0 | 0 | 2 | 6 | 0 | 0 | 100.0% | 0.0% |

Macro-average over semantic dimensions: TPR 100.0%, FPR 0.0%. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 14 `inconclusive` outcome(s), produced by `bifrost`. Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-alias-propagation-separation` | `dfb-taint-c-alias-propagation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-alias-propagation-negative.json` | `7b24a0194f2d678563f848639a87ee918ff90f33b6366be3b2ec02d33744973a` |
| `dfb-template-alias-propagation-separation` | `dfb-taint-c-alias-propagation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-alias-propagation-positive.json` | `4fdfd68b81b5e1916371cae3715e5dc2daa472c183bf3b08633514935a14800b` |
| `dfb-template-argument-position-separation` | `dfb-taint-c-argument-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-argument-position-negative.json` | `3fb12f4d3520c6a8cc0f1433ef6357e1f08ca1085d43448fd58c19931ac84d31` |
| `dfb-template-argument-position-separation` | `dfb-taint-c-argument-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-argument-position-positive.json` | `0be9c1133dc6e9f66b33960e5d57cd29f0a5c6369dd0d7cf7ed55e9eec6ef93e` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-c-expression-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-expression-negative.json` | `cd937d47f8ab49ed23c39742d8731d22ea964d193935ed4657836b2e9c8e3e88` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-c-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-expression-positive.json` | `7f420831db1694e69bdb41799fb1fa7f265d7d4ae9be8e679230940f9aa751a3` |
| `dfb-template-array-element-separation` | `dfb-taint-c-array-element-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-array-element-negative.json` | `67727a1a243112d8f9df6f18579d438a77776128d90b417a82690e3cfe3da96c` |
| `dfb-template-array-element-separation` | `dfb-taint-c-array-element-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-array-element-positive.json` | `551b60f506d5bd6c1553393fa66204628751030848f0269b998f356b1243c72e` |
| `dfb-template-branch-join` | `dfb-taint-c-branch-join-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-branch-join-negative.json` | `61af263fcd188189aa43f76f7d3942e6c904145b0b735659e774ed8075af596e` |
| `dfb-template-branch-join` | `dfb-taint-c-branch-join-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-branch-join-positive.json` | `7f14fa2a161c0433327f9f6035caebe1a54a8ba2114d8f8c36db6f78854aaf76` |
| `dfb-template-call-context-separation` | `dfb-taint-c-call-context-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-call-context-negative.json` | `2d5da3edd1aae5718fc14d849319c676996970c6d8debd8195863eb46b4f15f4` |
| `dfb-template-call-context-separation` | `dfb-taint-c-call-context-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-call-context-positive.json` | `3f0087fdb5e9f038929b6bf0e00b8b233d8cdc85156558530074f88a36ddf1ea` |
| `dfb-template-chal-callback-registration` | `dfb-taint-c-callback-registration-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-callback-registration-negative.json` | `391e5f8ce625c60e816c199a09894f7c926737d4961b0b21597ac8b6cda38bdd` |
| `dfb-template-chal-callback-registration` | `dfb-taint-c-callback-registration-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-callback-registration-positive.json` | `a7aaff15e5d6f480c0b11a19aa85c584635c75cc8c0f8045bd3439c87cc069cc` |
| `dfb-template-chal-context-pair-depth2` | `dfb-taint-c-context-pair-depth2-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-context-pair-depth2-negative.json` | `623f73f4104399d7a3d51f38a6791cb0a8e7463b49954b33b15be3863b45c06a` |
| `dfb-template-chal-context-pair-depth2` | `dfb-taint-c-context-pair-depth2-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-context-pair-depth2-positive.json` | `513fa0169a8b7a6884803971fab4bbe37f29d4809a00ae71ffb7772afea43285` |
| `dfb-template-chal-deep-relay-chain` | `dfb-taint-c-deep-relay-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-deep-relay-chain-negative.json` | `139e39b30b645a6239fc6c966d2fe872ea0ef0991f4f9c2d3dca7c0035d91360` |
| `dfb-template-chal-deep-relay-chain` | `dfb-taint-c-deep-relay-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-deep-relay-chain-positive.json` | `468694b07199d9a980955cc90a9146ec83386275f068a71b0e3bc66dcb7a6701` |
| `dfb-template-chal-dispatch-table` | `dfb-taint-c-dispatch-table-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-dispatch-table-negative.json` | `0748668fb2412dd915e42efd660be69cc74867f494bc926256984922fa225dea` |
| `dfb-template-chal-dispatch-table` | `dfb-taint-c-dispatch-table-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-dispatch-table-positive.json` | `b1a9b4b6e0deca0ce87c08c6cae59fe60068bdd3e8baf48531c4ebd7d11fe0c9` |
| `dfb-template-chal-element-object` | `dfb-taint-c-element-object-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-element-object-negative.json` | `70091fba608a5587b74edd6b8fb6ce8e8033f4b3ebbe77cfdbfa696e106b6cc0` |
| `dfb-template-chal-element-object` | `dfb-taint-c-element-object-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-element-object-positive.json` | `8b346a8af39767fffd842c3f95cf0c54841cee7d1c0a28723a5d2bc1f6098ce4` |
| `dfb-template-chal-function-field` | `dfb-taint-c-function-field-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-function-field-negative.json` | `d9015e9fddc285e042d0a075a06750e9bf09a9e7fbba0f4c00acaaaf13caa50e` |
| `dfb-template-chal-function-field` | `dfb-taint-c-function-field-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-function-field-positive.json` | `8f68d4a53e03e6b4e01124e120a8c445dd55c1fbf5920118ee6fa7968c2fa566` |
| `dfb-template-chal-map-iteration` | `dfb-taint-c-map-iteration-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-map-iteration-negative.json` | `8a5acec55d4003f8b54a1ce9a341f15046fc402c33ee526853a096726be1167f` |
| `dfb-template-chal-map-iteration` | `dfb-taint-c-map-iteration-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-map-iteration-positive.json` | `7625adb8c4bfe7252c8fdf9bec792d6aa1de7f09adfe16f6b304fb3461062272` |
| `dfb-template-chal-mutual-recursive-transform` | `dfb-taint-c-mutual-recursive-transform-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-mutual-recursive-transform-negative.json` | `6f6948b9265f5553fc3509637adb2bf272a10a8fd139827932440d9167bd0842` |
| `dfb-template-chal-mutual-recursive-transform` | `dfb-taint-c-mutual-recursive-transform-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-mutual-recursive-transform-positive.json` | `37841dab84a13a8a60d2c2c74220f5d5c49177d8b1002ead92177ef83b50229b` |
| `dfb-template-chal-nested-access-path` | `dfb-taint-c-nested-access-path-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-nested-access-path-negative.json` | `02777f4d030528f7a2eeeb95c5ca7d97b864703abb3c6d26cdf610f4256d2135` |
| `dfb-template-chal-nested-access-path` | `dfb-taint-c-nested-access-path-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-nested-access-path-positive.json` | `1c5858c40894171ac742d9f675e2269f8dfe6544ea299697c8d2c7c6af8b127f` |
| `dfb-template-chal-recursive-callback-transform` | `dfb-taint-c-recursive-callback-transform-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-callback-transform-negative.json` | `992d9369c7a47c4d9bfb14d94578636af34427562dead5ca903b1675e5c4d6f7` |
| `dfb-template-chal-recursive-callback-transform` | `dfb-taint-c-recursive-callback-transform-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-callback-transform-positive.json` | `213dacefae4e29e114ebda5bd680f861fafa70ca0c0059e125ba5b4cc23c82cd` |
| `dfb-template-chal-recursive-carry` | `dfb-taint-c-recursive-carry-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-carry-negative.json` | `c49fc2d752216dfc117da9e97ab529b500c20699e819342484d3f5ec65afe805` |
| `dfb-template-chal-recursive-carry` | `dfb-taint-c-recursive-carry-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-carry-positive.json` | `9e5747e44e5676c9f93db5689d7a611c0b20793ee47dae2b0fcee4a82c5cd82d` |
| `dfb-template-chal-recursive-heap-unwind` | `dfb-taint-c-recursive-heap-unwind-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-heap-unwind-negative.json` | `46818e40eafae31c4effcffd09fa2ff78f18861465016eb070299409c9dc19a4` |
| `dfb-template-chal-recursive-heap-unwind` | `dfb-taint-c-recursive-heap-unwind-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-heap-unwind-positive.json` | `bcd21974636aeb6be5689c0801271f0bd502056ba660f84cddf21cccaef57e3f` |
| `dfb-template-chal-recursive-payload-transform` | `dfb-taint-c-recursive-payload-transform-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-payload-transform-negative.json` | `c91956dd8d887f17cb331559b478e081270807c06a8bab47c66a4bc570bad77b` |
| `dfb-template-chal-recursive-payload-transform` | `dfb-taint-c-recursive-payload-transform-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-payload-transform-positive.json` | `f5a68ea216161a3c3dddf20f370173260fafeeaf2fcea29df43e5bf0796747b5` |
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-direct-negative.json` | `c05419b913fd7445f67b9f05a9ddda3326b4eb07d90d5700010f4946593d177e` |
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-direct-positive.json` | `c16d77c94206ef4efae76fd258067a24be4b9003d269b153f70032a2ed145bd4` |
| `dfb-template-infeasible-branch` | `dfb-taint-c-infeasible-branch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-infeasible-branch-negative.json` | `692c8e45c4a396f274d5c650d29a59916c93ddc94a4b155911c66e59f6a01dd8` |
| `dfb-template-infeasible-branch` | `dfb-taint-c-infeasible-branch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-infeasible-branch-positive.json` | `512f617a0a4e5acb613a7d60da5cc5aea8cd8c889f91e396ec3c7f92205c1843` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-c-local-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-local-chain-negative.json` | `e4ffe31930152c24832ad7020ebcbc842967c4b8ad12a4e8fe12493fe7fd7def` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-c-local-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-local-chain-positive.json` | `582aa4331c504d9390b216b7c0850b87ab0604e9855a83b7a3be1b6719bfd1af` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-c-local-overwrite-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-local-overwrite-negative.json` | `a1f92516b4aacf10f8cb8cb57c2167f71acbdf68a5fe22fc47e7d78a7bd95246` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-c-local-overwrite-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-local-overwrite-positive.json` | `bf5893759c392fa4dbd9730d5d3271940dd7b84d81a8f46e78730fad37b29896` |
| `dfb-template-loop-carried-kill` | `dfb-taint-c-loop-carried-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-loop-carried-negative.json` | `bda6a28ec1dc37c490a33a1d4135f33ced8a394fddf030d4d376570486e730c5` |
| `dfb-template-loop-carried-kill` | `dfb-taint-c-loop-carried-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-loop-carried-positive.json` | `5630667befe418f5a049a12bf36a5a4bdffdd3d53f2ff0eae1acdd2b769ab831` |
| `dfb-template-object-separation` | `dfb-taint-c-object-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-object-separation-negative.json` | `6465778743b578745022c2f0050e956e3dae87d4a8bc883af3a5a97e8e0c956d` |
| `dfb-template-object-separation` | `dfb-taint-c-object-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-object-separation-positive.json` | `f6dd93236248f6a1802473559a130be9afd21241e9453daba3f504148e9879a1` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-c-return-relay-one-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-return-relay-one-hop-negative.json` | `811391e80306d11184e1966378de5770750b888bd318029853b9006659028754` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-c-return-relay-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-return-relay-one-hop-positive.json` | `67e5af438bccb855f4d9135425fa0fa324b3ec620e85768ea946e5d8dfe6b2e9` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-c-return-relay-two-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-return-relay-two-hop-negative.json` | `9a8ef249e56557cdc0d3a7dc6c01de8e6d67331134e9c2a26897e22c882187b8` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-c-return-relay-two-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-return-relay-two-hop-positive.json` | `34387f18316db7f0862936dbfab85e1f65cea6f1b4f094478cd60d8874468ade` |
| `dfb-template-same-object-field-separation` | `dfb-taint-c-same-object-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-same-object-field-negative.json` | `2323f04db99afa8c716471f74776c1cdbf9eab5a3031f76db7ac4cfe5ee7138c` |
| `dfb-template-same-object-field-separation` | `dfb-taint-c-same-object-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-same-object-field-positive.json` | `fb23822bea517dc2786f4844c50a1264e4496bd6e203ba4774c210bca1b952ef` |

## Language `c`, tier `precision-gap`

Outcome coverage: `reached` 0, `not-reached` 0, `inconclusive` 8, `unsupported` 0, `runner-error` 0, total 8. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `heap-field-sensitivity` | 0 | 0 | 0 | 0 | 2 | 0 | 0 | n/a | n/a |
| `local-flow` | 0 | 0 | 0 | 0 | 6 | 0 | 0 | n/a | n/a |
| `path-sensitivity` | 0 | 0 | 0 | 0 | 6 | 0 | 0 | n/a | n/a |

Macro-average over semantic dimensions: TPR n/a, FPR n/a. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 8 `inconclusive` outcome(s), produced by `bifrost`. Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-constant-string-selector` | `dfb-taint-c-constant-string-selector-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-constant-string-selector-negative.json` | `e184b29e7fa96d1cbb48c3799746039313246bc24626570e19a4a94db56a9145` |
| `dfb-template-constant-string-selector` | `dfb-taint-c-constant-string-selector-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-constant-string-selector-positive.json` | `06b05bec1fd93f9bb59c55d4b314a2608b193d2beddc4d608ba28ec82d28f527` |
| `dfb-template-folded-local-constant-conditional-expression` | `dfb-taint-c-folded-local-constant-conditional-expression-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-folded-local-constant-conditional-expression-negative.json` | `328a9b186723aa3e4ea292452cfb44b0db0d009c026672c63b527352aff430d2` |
| `dfb-template-folded-local-constant-conditional-expression` | `dfb-taint-c-folded-local-constant-conditional-expression-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-folded-local-constant-conditional-expression-positive.json` | `c28c5badbc8b586a6e7de19ac027cdc67f85336c9495b6b9139b1d8ebb1368dd` |
| `dfb-template-folded-local-constant-if` | `dfb-taint-c-folded-local-constant-if-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-folded-local-constant-if-negative.json` | `31555f7c54b47593b6daf027f5999c49fbe9f9e1acc6a3a8ad507a567480ddf6` |
| `dfb-template-folded-local-constant-if` | `dfb-taint-c-folded-local-constant-if-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-folded-local-constant-if-positive.json` | `7c0c7a72f9ac74b93812e4cc160b530b9cf0ca72dbe0b29b14d9eeba5c8af513` |
| `dfb-template-list-removal-index-shift` | `dfb-taint-c-list-removal-index-shift-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-list-removal-index-shift-negative.json` | `044bc630aec2d11a3bd1b8b46128f333b4f5c4b59f6700849ee22b459f0a763c` |
| `dfb-template-list-removal-index-shift` | `dfb-taint-c-list-removal-index-shift-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-list-removal-index-shift-positive.json` | `51822df0950f13e7abe31bdf9e58db171a6279fd35123d5ba9a2566513a5b8b0` |

## Language `c`, tier `language-extension`

Outcome coverage: `reached` 1, `not-reached` 0, `inconclusive` 1, `unsupported` 0, `runner-error` 0, total 2. `inconclusive`, `unsupported`, and `runner-error` are capability and execution coverage; they are never counted as clean negatives.

### Semantic dimension rates

| Semantic dimension | TP | FN | FP | TN | Inconclusive | Unsupported | Runner error | TPR (template macro) | FPR (template macro) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `flow-sensitivity` | 0 | 0 | 0 | 0 | 1 | 0 | 0 | n/a | n/a |
| `heap-field-sensitivity` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% | n/a |
| `interprocedural-flow` | 0 | 0 | 0 | 0 | 1 | 0 | 0 | n/a | n/a |
| `local-flow` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% | n/a |

Macro-average over semantic dimensions: TPR 100.0%, FPR n/a. Macro-averages pool templates first, then semantic dimensions; raw case counts are shown for audit only.

Caveat: `inconclusive` outcomes are excluded from every TPR and FPR denominator above, so the rates cover only the conclusive subset of this population. This population records 1 `inconclusive` outcome(s), produced by `bifrost`. Compare rate columns across adapters with that exclusion in mind: an adapter that self-reports uncertainty is not penalized in its rates for the cases it declined to decide.

### Cases

| Template | Case | Polarity | Outcome | Classification | Raw evidence | Raw SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `dfb-template-c-error-code-return-path` | `dfb-taint-c-error-code-return-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-error-code-return-positive.json` | `f9037c8ca54f8fdbecef55c355e1632a42f353fbe19288c7ae5c74830b2b5589` |
| `dfb-template-c-goto-cleanup-carry` | `dfb-taint-c-goto-cleanup-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-goto-cleanup-positive.json` | `82d33b483450b8a56f07a65d9a77e528fdc72489acb849293c50d77403efb7fd` |

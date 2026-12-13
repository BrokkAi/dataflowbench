# Scorecard `codeql-c-kernel-taint-taint-benchmark-controlled`

Adapter `codeql-c-kernel`: `codeql` `2.27.6` (build `codeql-cli:94ad80683a0316b5828a349df81edfda8805d15a`, adapter version `0.1.0`, configuration `7c68fa42bce46367690088e80f642a9dcd0642f7639eaf361649213829125d98`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.0/publication-v1/normal/codeql-c-kernel.json` (`sha256:bd9b2c9cba8cca30232b800198c90b986d2bcabeea0aeb053088087ac0a254a2`, normalized `sha256:bd9b2c9cba8cca30232b800198c90b986d2bcabeea0aeb053088087ac0a254a2`). Generated from freeze manifest `reports/freeze.json` (`sha256:2cf7f163bd32098593f3106be71c4c163ab9a33857e7bb7d89a23fad4a949692`).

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
| `dfb-template-alias-propagation-separation` | `dfb-taint-c-alias-propagation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-alias-propagation-negative.sarif.json` | `6c6a5d912077954928a6c822893870c4006dd5d00a740384121e31a1725fe090` |
| `dfb-template-alias-propagation-separation` | `dfb-taint-c-alias-propagation-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-alias-propagation-positive.sarif.json` | `0584614c668daaf1f09032609b504902764d12a6b7847af08882baf4abc8a4c0` |
| `dfb-template-argument-position-separation` | `dfb-taint-c-argument-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-argument-position-negative.sarif.json` | `ec9dbbfec23de52f75e7ce702fc3ac64193487e87d1f9845ff460d18baa13293` |
| `dfb-template-argument-position-separation` | `dfb-taint-c-argument-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-argument-position-positive.sarif.json` | `ad931b6d476716085cec5fce104c9fd464920f4063b8e70ccd3cec04747f9f4b` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-c-expression-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-expression-negative.sarif.json` | `c87d758a0bfa8e0d0e8cbf8530d5eee15abf4f5f19b5c53a1e86bf9879d7a3a3` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-c-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-expression-positive.sarif.json` | `bd82410f632bcb641576abbf45785cacf783a113a808a41d00d9a6a4e266d5b9` |
| `dfb-template-array-element-separation` | `dfb-taint-c-array-element-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-array-element-negative.sarif.json` | `379fe692d366a6c1d905c431040526c6aed0679bf43260e749bc98c8fc83b88b` |
| `dfb-template-array-element-separation` | `dfb-taint-c-array-element-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-array-element-positive.sarif.json` | `0502a249d0ea08bc21d6b6eb6528f51d5bbb2c50bcd65adb28ae296b03423552` |
| `dfb-template-branch-join` | `dfb-taint-c-branch-join-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-branch-join-negative.sarif.json` | `677c66efb1a6823a1cb4cab086b7bca2d2149615fffd037cf5fb4cb30b7d5518` |
| `dfb-template-branch-join` | `dfb-taint-c-branch-join-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-branch-join-positive.sarif.json` | `4c898738b1f13f96179ac0b834a881e911339c59fed61b8c25aa2ad5c605d4ca` |
| `dfb-template-call-context-separation` | `dfb-taint-c-call-context-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-call-context-negative.sarif.json` | `3ecc680efedf3c4ceda444fb4d949f8d9a22af6e9b45e65c7eedfb747c059bfe` |
| `dfb-template-call-context-separation` | `dfb-taint-c-call-context-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-call-context-positive.sarif.json` | `402c3f1f91cae22ee794c136cea8eff2410fedd30e0743bfa28706eadaa4e5e4` |
| `dfb-template-chal-callback-registration` | `dfb-taint-c-callback-registration-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-callback-registration-negative.sarif.json` | `b38846de39dcfc7f8bd7f5ba9b372595e3fdb985440eb805698077b61d17bcee` |
| `dfb-template-chal-callback-registration` | `dfb-taint-c-callback-registration-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-callback-registration-positive.sarif.json` | `1c44596813cdcebc12ea553d1613c100647f99353d587bba24a333d9816cc0b9` |
| `dfb-template-chal-context-pair-depth2` | `dfb-taint-c-context-pair-depth2-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-context-pair-depth2-negative.sarif.json` | `730ca07ce04e50d3bb18090b6a16e126ded4df1c3008a7e7abc86adf563a79d4` |
| `dfb-template-chal-context-pair-depth2` | `dfb-taint-c-context-pair-depth2-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-context-pair-depth2-positive.sarif.json` | `e22baa917167a982e7a527d8146bd227f094bdbc772d56a6c8b50c15a480b84c` |
| `dfb-template-chal-deep-relay-chain` | `dfb-taint-c-deep-relay-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-deep-relay-chain-negative.sarif.json` | `76236fe58f80b3cf3c5c064af2a1a3cfa4caf5b06d469071d2b25469acf7a3e2` |
| `dfb-template-chal-deep-relay-chain` | `dfb-taint-c-deep-relay-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-deep-relay-chain-positive.sarif.json` | `a1021c7839096894c82fd16dc6058eb14006dc1b5e59c9b295e210a6b12ed3db` |
| `dfb-template-chal-dispatch-table` | `dfb-taint-c-dispatch-table-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-dispatch-table-negative.sarif.json` | `77b46302e2699aeca49a6f0d6b2b3c03a05d25e418cc9917f604f9513c501a9a` |
| `dfb-template-chal-dispatch-table` | `dfb-taint-c-dispatch-table-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-dispatch-table-positive.sarif.json` | `f7836f577d2e4069d91d21f92aabf5722cba13e8f1e604f8384e1f56c0ae63bc` |
| `dfb-template-chal-element-object` | `dfb-taint-c-element-object-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-element-object-negative.sarif.json` | `a6ad4dbb6bae500cc3e8c1d460993036c892cc6b07b180c307f5a6dcbee0f5d6` |
| `dfb-template-chal-element-object` | `dfb-taint-c-element-object-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-element-object-positive.sarif.json` | `4a537d0219e7c34a71ce81a2023e4cae277e86a6af1dc50d57d7442639d03239` |
| `dfb-template-chal-function-field` | `dfb-taint-c-function-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-function-field-negative.sarif.json` | `590cd4b5e1cfa9d8a13454a61376f4aa637c2649576944d654a9db4c8efb652e` |
| `dfb-template-chal-function-field` | `dfb-taint-c-function-field-positive` | positive | `not-reached` | false-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-function-field-positive.sarif.json` | `53308610fa06f400514a4de2dbb35b778f293478c91b7e7014177e8b6fa42cab` |
| `dfb-template-chal-map-iteration` | `dfb-taint-c-map-iteration-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-map-iteration-negative.sarif.json` | `c73f820c5ecb210b8bbe427b5e3daae823f18d0e3f24b2674954c9a9d98307d0` |
| `dfb-template-chal-map-iteration` | `dfb-taint-c-map-iteration-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-map-iteration-positive.sarif.json` | `f3babe83dd01ade8ae3bb97c434c78ba9113ba4cbd353e67b43bf3a98e23d771` |
| `dfb-template-chal-mutual-recursive-transform` | `dfb-taint-c-mutual-recursive-transform-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-mutual-recursive-transform-negative.sarif.json` | `1e22f73688529933747f5487eb6fcbb91a1ec489f52649d1152a9420c2c2af0c` |
| `dfb-template-chal-mutual-recursive-transform` | `dfb-taint-c-mutual-recursive-transform-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-mutual-recursive-transform-positive.sarif.json` | `e6baf593d1ee380bb1da89c6df183c5210071290dafac9272481c8f95b2fe82e` |
| `dfb-template-chal-nested-access-path` | `dfb-taint-c-nested-access-path-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-nested-access-path-negative.sarif.json` | `f816d042d1cfb4fed8a6540933548b5cc519df18d85a11ac52cd01831d0ec19e` |
| `dfb-template-chal-nested-access-path` | `dfb-taint-c-nested-access-path-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-nested-access-path-positive.sarif.json` | `335888a2609adb1be3be941d39d799fa77e3edaa41dc48685607b9f655f3068e` |
| `dfb-template-chal-recursive-callback-transform` | `dfb-taint-c-recursive-callback-transform-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-callback-transform-negative.sarif.json` | `b9bb01411237a3de45129167f42b21dc1dd9e914b8f4ab1feccd0a0a239f7afb` |
| `dfb-template-chal-recursive-callback-transform` | `dfb-taint-c-recursive-callback-transform-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-callback-transform-positive.sarif.json` | `8300b2bbad1b46b3777d073f422e2bcd6e2337ecaacd3c980df96b11d4c5145f` |
| `dfb-template-chal-recursive-carry` | `dfb-taint-c-recursive-carry-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-carry-negative.sarif.json` | `043e30941bbe5c31bf377f34418dc6bcbd89334bf3a0e77da2c0e6aa458a70bf` |
| `dfb-template-chal-recursive-carry` | `dfb-taint-c-recursive-carry-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-carry-positive.sarif.json` | `59c83103440c077a3006c0a2fada4d8a6ec5db6c9b07e772b98913d9d3866cc7` |
| `dfb-template-chal-recursive-heap-unwind` | `dfb-taint-c-recursive-heap-unwind-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-heap-unwind-negative.sarif.json` | `1133b238006b4bfa18a8a60710c144f93cc0df9857d804d2216f1985bae73b44` |
| `dfb-template-chal-recursive-heap-unwind` | `dfb-taint-c-recursive-heap-unwind-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-heap-unwind-positive.sarif.json` | `94a30bcb188e602e8851f768d47eebfc00bfac25fd9bc998d567388781bad8df` |
| `dfb-template-chal-recursive-payload-transform` | `dfb-taint-c-recursive-payload-transform-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-payload-transform-negative.sarif.json` | `856deed45a7040276ed70c601c856b75d63d337c0fe46e03e9b72dc02e60ea0c` |
| `dfb-template-chal-recursive-payload-transform` | `dfb-taint-c-recursive-payload-transform-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-recursive-payload-transform-positive.sarif.json` | `0a34bdc3547a62ace5bb2324afac0d7f2cdcb9e5b9b2ed8c172794d7c26b522e` |
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-direct-negative.sarif.json` | `8427240b0aa75f845e7caac672a180eaf87c6a2e240a9535b835798452a565c0` |
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-direct-positive.sarif.json` | `a6e94d05f8d3a5818f2d3d40a248dc791d4becdca585bc0307a595542f7811e2` |
| `dfb-template-infeasible-branch` | `dfb-taint-c-infeasible-branch-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-infeasible-branch-negative.sarif.json` | `5b405732a76e949324e51b101d7cf16d02aff7065b12ecf5913772fd5d39ab47` |
| `dfb-template-infeasible-branch` | `dfb-taint-c-infeasible-branch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-infeasible-branch-positive.sarif.json` | `c46bff2a80f48a16fab81d0d11dc857f38d8006bc33a082057603fd8fa7bb5ef` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-c-local-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-local-chain-negative.sarif.json` | `9efa3001254d92b7fed6af38b6bc09945581f6d09e316afb5cedf6e19433889d` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-c-local-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-local-chain-positive.sarif.json` | `f71ad339cb183f801f25b47af27cdbbe924fcafb61039277f8bb48351b628505` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-c-local-overwrite-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-local-overwrite-negative.sarif.json` | `5e689e27f8b30464fed7efb96c32d0fa2fe90ceb29cde2d551f27225822b438a` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-c-local-overwrite-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-local-overwrite-positive.sarif.json` | `691803ebd22297623da82548e4d6254866559b7a2e189ddcc932953f093198e0` |
| `dfb-template-loop-carried-kill` | `dfb-taint-c-loop-carried-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-loop-carried-negative.sarif.json` | `619a9c462131f4139784bff2dc51491725af03a63902a3c85f8d7b79a1914326` |
| `dfb-template-loop-carried-kill` | `dfb-taint-c-loop-carried-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-loop-carried-positive.sarif.json` | `6a10b42747c50022eafe1fef93db0999f724397a8e34bfec986f1880878cc503` |
| `dfb-template-object-separation` | `dfb-taint-c-object-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-object-separation-negative.sarif.json` | `d358f1d69f33f49216f7bee772ecc0d0bca86e82ba233336e8f353c72bb64453` |
| `dfb-template-object-separation` | `dfb-taint-c-object-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-object-separation-positive.sarif.json` | `6eda8274d398895ae7922700fec180e5594c02c2f9eae7463b2ecf928c799b25` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-c-return-relay-one-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-return-relay-one-hop-negative.sarif.json` | `351408f3f06f677226e1dfa58cf990a732f40aa05e335eeb6302daa4575f2637` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-c-return-relay-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-return-relay-one-hop-positive.sarif.json` | `12a540088a9e704948d8ac8ecbed9f92355fb57febfa7a2f871a00946764b49b` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-c-return-relay-two-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-return-relay-two-hop-negative.sarif.json` | `a6f529e4e4d84190183c4ceb3a85a114be1612b093628f211f19c4b1568bad4b` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-c-return-relay-two-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-return-relay-two-hop-positive.sarif.json` | `deee535088143879bd48dd752d0aa1f7889eda04a0d47e6930673b27e381b043` |
| `dfb-template-same-object-field-separation` | `dfb-taint-c-same-object-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-same-object-field-negative.sarif.json` | `63dc5984d98ee4d572a12ba7aedfd45858eef00b03fd0174f4a3c6dd070f1ea7` |
| `dfb-template-same-object-field-separation` | `dfb-taint-c-same-object-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-same-object-field-positive.sarif.json` | `ef9795e00801b1fa86c9ff87c3c7d9b2b4ee803fb7d453670f224365ddce293f` |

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
| `dfb-template-constant-string-selector` | `dfb-taint-c-constant-string-selector-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-constant-string-selector-negative.sarif.json` | `9d14e243a37c587799ca0a73827e0b8d1d69f14351e841b61012b01cfc0fc456` |
| `dfb-template-constant-string-selector` | `dfb-taint-c-constant-string-selector-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-constant-string-selector-positive.sarif.json` | `d7f3e3e1a8d054a28a4e551011b6cbeb8ceab49297ea0887122b8b48b7ffa68e` |
| `dfb-template-folded-local-constant-conditional-expression` | `dfb-taint-c-folded-local-constant-conditional-expression-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-folded-local-constant-conditional-expression-negative.sarif.json` | `667589fa26a7ffcc80f08fc8d10635e61dbc94c113ca3f34246daf61cc0f9531` |
| `dfb-template-folded-local-constant-conditional-expression` | `dfb-taint-c-folded-local-constant-conditional-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-folded-local-constant-conditional-expression-positive.sarif.json` | `6b4237234767bbc75e8d8d7b10561d3a9d33c01fe79689439197f734dd000029` |
| `dfb-template-folded-local-constant-if` | `dfb-taint-c-folded-local-constant-if-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-folded-local-constant-if-negative.sarif.json` | `05051bf6f9d35a35415d9e120c0bf2416f9ef0d16146f5a064c57f63f4b63fa6` |
| `dfb-template-folded-local-constant-if` | `dfb-taint-c-folded-local-constant-if-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-folded-local-constant-if-positive.sarif.json` | `4c8345b565fb32067ff8eddfbd9f0dbd468f27088ce46cb304913230d9b219ff` |
| `dfb-template-list-removal-index-shift` | `dfb-taint-c-list-removal-index-shift-negative` | negative | `reached` | false-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-list-removal-index-shift-negative.sarif.json` | `c005613ac0b68c2de9d5437bb7403fd7ca10101cbac00d5eac0f3d3f8b6d338a` |
| `dfb-template-list-removal-index-shift` | `dfb-taint-c-list-removal-index-shift-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-list-removal-index-shift-positive.sarif.json` | `d9cd854e5eeab2578609855dff0eef2a3615d8dcb856ce7128db092f8f1a85e8` |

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
| `dfb-template-c-error-code-return-path` | `dfb-taint-c-error-code-return-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-error-code-return-positive.sarif.json` | `8be610b8d2a675850385383c3e5e6d5c4d9d07921953a996149c3df495b0fde0` |
| `dfb-template-c-goto-cleanup-carry` | `dfb-taint-c-goto-cleanup-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.0/publication-v1/capture/raw/codeql-c-kernel/dfb-taint-c-goto-cleanup-positive.sarif.json` | `c9164ed84d060ac60bb3e7f45f7cecc5932b3f48118b17f7c310c74a02994590` |

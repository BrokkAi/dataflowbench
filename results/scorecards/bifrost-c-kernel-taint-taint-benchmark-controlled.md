# Scorecard `bifrost-c-kernel-taint-taint-benchmark-controlled`

Adapter `bifrost-c-kernel`: `bifrost` `bifrost 0.17.4` (build `747382f2fe1d435ecf3aa337b9944b0a904f7c8a`, adapter version `0.1.0`, configuration `345ccbcc40bfb14d3e17c434a5fca2ad103661d4318079bf4639e8d23a922585`).

Track `taint`, score dimension `taint`, model profile `benchmark-controlled`. This scorecard is a single result population; it is never pooled with other tracks, dimensions, or model profiles.

Normalized report: `reports/releases/v0.10.1/publication-v1/normal/bifrost-c-kernel.json` (`sha256:831d6c3870a7d1cf4d4d83c3367320de121c073a66673c26fdefb915b58ef30c`, normalized `sha256:831d6c3870a7d1cf4d4d83c3367320de121c073a66673c26fdefb915b58ef30c`). Generated from freeze manifest `reports/freeze.json` (`sha256:2ee11d1e757f0b8457d7c2e04f99c396e03d40409485acc68d4c50bb755faee9`).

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
| `dfb-template-alias-propagation-separation` | `dfb-taint-c-alias-propagation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-alias-propagation-negative.json` | `01fd7486047e3f504276437a297d2954cb482fed48eb8379da2a1117996dfa24` |
| `dfb-template-alias-propagation-separation` | `dfb-taint-c-alias-propagation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-alias-propagation-positive.json` | `d828e63057eb162ca6bc2fc9d561adfb9deffdec8f79ef83c71c23124edfbac9` |
| `dfb-template-argument-position-separation` | `dfb-taint-c-argument-position-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-argument-position-negative.json` | `e9104be0462d1314d24fbb5487741cad62c0a506c9c02053932a683e29283094` |
| `dfb-template-argument-position-separation` | `dfb-taint-c-argument-position-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-argument-position-positive.json` | `089d7c38482af53b503bbfd8c5676bf4e5d6fdf31e5bfcbe6f04a8a6b1c27924` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-c-expression-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-expression-negative.json` | `bd6b5b6ac5af4f4867cfcb067eb253cfd49305cf7f9bfc50bc74c43e1fdd6ea0` |
| `dfb-template-arithmetic-expression-propagation` | `dfb-taint-c-expression-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-expression-positive.json` | `890eef9aa5d7fe6cb8eb5c45c81d9482fea2867a2df4b617c580fb6a3ebf0ecf` |
| `dfb-template-array-element-separation` | `dfb-taint-c-array-element-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-array-element-negative.json` | `ba5165c668896c972befec9eda5b0f8aff40f15e8588eb1e8e604274978ff04a` |
| `dfb-template-array-element-separation` | `dfb-taint-c-array-element-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-array-element-positive.json` | `a2612300b717791c2cf03078295af6d8b031a4e85e98c7d0ddd62102b942ae7b` |
| `dfb-template-branch-join` | `dfb-taint-c-branch-join-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-branch-join-negative.json` | `2d8f967ac25ec1c3a0e8ea68f86c1b6b451edc6eb951314710dec344cc9f411b` |
| `dfb-template-branch-join` | `dfb-taint-c-branch-join-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-branch-join-positive.json` | `697c84fb0020ff0dc39de147a37054d71f2647ff62c9d541b2d038312fbebd95` |
| `dfb-template-call-context-separation` | `dfb-taint-c-call-context-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-call-context-negative.json` | `8458d9cb477f64b69a8c881419db85083c5c0023b84390e319da65f499217476` |
| `dfb-template-call-context-separation` | `dfb-taint-c-call-context-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-call-context-positive.json` | `f9ff2d7613b4f01f241f82a60d0ebff38756d6af3c7d2ca844071daac2fceef1` |
| `dfb-template-chal-callback-registration` | `dfb-taint-c-callback-registration-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-callback-registration-negative.json` | `806b0009926e39018685a8d77f73a6d3bd6bd5f414454ff6ad0be867d2662786` |
| `dfb-template-chal-callback-registration` | `dfb-taint-c-callback-registration-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-callback-registration-positive.json` | `8b12e7ce136b5f0b40a5a6bb634f8eba384d1ae89393b932bdbff556841f3469` |
| `dfb-template-chal-context-pair-depth2` | `dfb-taint-c-context-pair-depth2-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-context-pair-depth2-negative.json` | `17153871fbf9557774b7541b5334e93751be1d66d64fbf629017751f10ccf8d6` |
| `dfb-template-chal-context-pair-depth2` | `dfb-taint-c-context-pair-depth2-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-context-pair-depth2-positive.json` | `fbdc10bde1f54a72b19e2295d7531b7cfe468673064492f75de53f7791115e49` |
| `dfb-template-chal-deep-relay-chain` | `dfb-taint-c-deep-relay-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-deep-relay-chain-negative.json` | `e6cbc127b5b3d802513fab7481c0411c7044022ab3ecd282851f1783fecbdbaa` |
| `dfb-template-chal-deep-relay-chain` | `dfb-taint-c-deep-relay-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-deep-relay-chain-positive.json` | `7d38bf9edacc88950ceb9c511809b00031c866f8d1075eb3be69836f71e694a2` |
| `dfb-template-chal-dispatch-table` | `dfb-taint-c-dispatch-table-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-dispatch-table-negative.json` | `d59dfca73da8b81de34f9b30c825ce454bec8cbf4df9ecaf32cf543f804efae9` |
| `dfb-template-chal-dispatch-table` | `dfb-taint-c-dispatch-table-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-dispatch-table-positive.json` | `8b05454d5f49bee8e8ada6328fd393a31f7e72bf9d017380924891d1f1365a45` |
| `dfb-template-chal-element-object` | `dfb-taint-c-element-object-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-element-object-negative.json` | `0324615bc66bf1f34a5f82e37fd6be7cd8a75f4fe0ffb06d77edc46d952a472d` |
| `dfb-template-chal-element-object` | `dfb-taint-c-element-object-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-element-object-positive.json` | `d1fdba93b8abb33255bdbc56576eb7fa6d28bf28f963da1352e68818c0e89cc3` |
| `dfb-template-chal-function-field` | `dfb-taint-c-function-field-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-function-field-negative.json` | `8f6e85a62b6369b9e1151c00fbd9e843f5f5e820f13df6ba4e366345ae9ab310` |
| `dfb-template-chal-function-field` | `dfb-taint-c-function-field-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-function-field-positive.json` | `88ba6d4c222af663d54cd47da334286263558ca74ff4b3fc793a7a6e2da356d6` |
| `dfb-template-chal-map-iteration` | `dfb-taint-c-map-iteration-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-map-iteration-negative.json` | `c55d38a7bfbfcdb6a4cd2d56c4ee3aab894ed95e8df6a06fb0eb1b7691d00148` |
| `dfb-template-chal-map-iteration` | `dfb-taint-c-map-iteration-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-map-iteration-positive.json` | `dfd01996ee3237d709b0efee17e05df94868a0f94594bf8517b920071d77183a` |
| `dfb-template-chal-mutual-recursive-transform` | `dfb-taint-c-mutual-recursive-transform-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-mutual-recursive-transform-negative.json` | `a48d76f9e8f055c96261fdd0ab55740704ad5ed36b201b85c745d5dccc8f276b` |
| `dfb-template-chal-mutual-recursive-transform` | `dfb-taint-c-mutual-recursive-transform-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-mutual-recursive-transform-positive.json` | `c78296a2c44717cc4172ae5e0eea7ffff52ad78088d05852a7e399071a7ad801` |
| `dfb-template-chal-nested-access-path` | `dfb-taint-c-nested-access-path-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-nested-access-path-negative.json` | `d5fe51f890fc32c752395f7ca0cfb7f636f03f0cb2786e89513e2e2246c97e8b` |
| `dfb-template-chal-nested-access-path` | `dfb-taint-c-nested-access-path-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-nested-access-path-positive.json` | `b41c1498da16985bb8d8f415887574f22189b2dfa6c497878496fdffc746290a` |
| `dfb-template-chal-recursive-callback-transform` | `dfb-taint-c-recursive-callback-transform-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-callback-transform-negative.json` | `8cb33b04d80c0621ae0251d1f6e57f5512b891221b65029e38c17df595be0082` |
| `dfb-template-chal-recursive-callback-transform` | `dfb-taint-c-recursive-callback-transform-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-callback-transform-positive.json` | `549ed72af39651f9685f18b8f088a28d8e4d9fbd7ba6182d676318dac3178c61` |
| `dfb-template-chal-recursive-carry` | `dfb-taint-c-recursive-carry-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-carry-negative.json` | `2f99ee91b1e3bf168eff98929a99171992fa54b8160c3617b5f9bd2e15e8acec` |
| `dfb-template-chal-recursive-carry` | `dfb-taint-c-recursive-carry-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-carry-positive.json` | `77b27d73777f1f42d134aaa5bcb0aebbab8306fe9ca30e840bace2db99e300b6` |
| `dfb-template-chal-recursive-heap-unwind` | `dfb-taint-c-recursive-heap-unwind-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-heap-unwind-negative.json` | `baacb8674ea5b4c9498a3ef7308416fa7cc360edb0191e9d45cf3e9c407e96e7` |
| `dfb-template-chal-recursive-heap-unwind` | `dfb-taint-c-recursive-heap-unwind-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-heap-unwind-positive.json` | `8c6fc31a0d36315b477c3c2db211df63f6c9ca36f361249062d74ccd874ad0f0` |
| `dfb-template-chal-recursive-payload-transform` | `dfb-taint-c-recursive-payload-transform-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-payload-transform-negative.json` | `dce54268faaa8e6182168ffcfdf3bce4e8cd71572d8cf3781f4747170d37ccc5` |
| `dfb-template-chal-recursive-payload-transform` | `dfb-taint-c-recursive-payload-transform-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-recursive-payload-transform-positive.json` | `61e58e1c204454dda54334687d396b7256db091f142eac4a9aa33fd7a4c8b68d` |
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-direct-negative.json` | `831558282e318a9a4500ad75eedbc07f0528c73856612ffaba8033a2cdf4fa3a` |
| `dfb-template-direct-propagation` | `dfb-taint-c-direct-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-direct-positive.json` | `e71a0d8b3838155df722edb144835b7e5d31958d5b8884db21f3f228cc132e0b` |
| `dfb-template-infeasible-branch` | `dfb-taint-c-infeasible-branch-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-infeasible-branch-negative.json` | `de12b01391fe5e6f10418e56fa66c763a9e806f6374f0bcd844a879fcabe5139` |
| `dfb-template-infeasible-branch` | `dfb-taint-c-infeasible-branch-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-infeasible-branch-positive.json` | `8e89c47b55a5323fa709deb6dc1f93903962fde5a5d256df19478301a66bee41` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-c-local-chain-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-local-chain-negative.json` | `82c37f565fae9f142b7a5b4ef0a838559c864f249d45aa421778e2bbfb86e009` |
| `dfb-template-local-multi-step-chain` | `dfb-taint-c-local-chain-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-local-chain-positive.json` | `8aff64e26e3fba50b63fb24929b39db38962d131416fc8664152557b7f2d7224` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-c-local-overwrite-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-local-overwrite-negative.json` | `e1861fb656df0fd54ee6280580d59e752c4843f34ecb3ba5851f54d8813821b2` |
| `dfb-template-local-overwrite-kill` | `dfb-taint-c-local-overwrite-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-local-overwrite-positive.json` | `46940b9240668a357ac39f2a70bd2cd664e31a78ae79f7d9b4ae3ea4fcb673ca` |
| `dfb-template-loop-carried-kill` | `dfb-taint-c-loop-carried-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-loop-carried-negative.json` | `628aef0557398f10c9991d4ecd38cf576b6d1d00d1f667999c8b4fb98ba574d3` |
| `dfb-template-loop-carried-kill` | `dfb-taint-c-loop-carried-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-loop-carried-positive.json` | `78486446c94749f2d6aea2fbf28de8ba6ed218a52b1659acff04066a754756e7` |
| `dfb-template-object-separation` | `dfb-taint-c-object-separation-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-object-separation-negative.json` | `257b62520a2b60a3a8ef5f16f93ebf41df17ab53eaf2697d2f7fc114a2664b99` |
| `dfb-template-object-separation` | `dfb-taint-c-object-separation-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-object-separation-positive.json` | `15cd6ede1425e4785747a9583cac81bef0e2f007ab60309da44ddeac5487f958` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-c-return-relay-one-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-return-relay-one-hop-negative.json` | `8cc307e727c65e4399fad01e4dcb6dd21938d37cc0c2a35ad2a3efe76953c8c8` |
| `dfb-template-return-relay-one-hop` | `dfb-taint-c-return-relay-one-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-return-relay-one-hop-positive.json` | `63cfca79f1d37c6e676a11514fbf79cdc5c09a801a5cbe29e9bc4385c63f678c` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-c-return-relay-two-hop-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-return-relay-two-hop-negative.json` | `7220a6e377a3e2714eaf651be307334b8958fad93d21586c8b7856798a294565` |
| `dfb-template-return-relay-two-hop` | `dfb-taint-c-return-relay-two-hop-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-return-relay-two-hop-positive.json` | `d6124a35fcc237847e34a66eb7f5b3c73de8ac5c3adcd18b0228690aa017d7d1` |
| `dfb-template-same-object-field-separation` | `dfb-taint-c-same-object-field-negative` | negative | `not-reached` | true-negative | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-same-object-field-negative.json` | `248254eab02e444b22532ca298391470998dfc8e740e618991eb73209e037502` |
| `dfb-template-same-object-field-separation` | `dfb-taint-c-same-object-field-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-same-object-field-positive.json` | `1c57ad65b9d298cf05fb06967b71504e433d511be325ff13e530800eceb5311c` |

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
| `dfb-template-constant-string-selector` | `dfb-taint-c-constant-string-selector-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-constant-string-selector-negative.json` | `c84982ed9246d855fe7cb7468d13add591f973add39e10818976e8edef7bacb7` |
| `dfb-template-constant-string-selector` | `dfb-taint-c-constant-string-selector-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-constant-string-selector-positive.json` | `8b314dbe3b96f19b1916afc17599a3d6e428fc6f68e5f59dc548215449b4fc2b` |
| `dfb-template-folded-local-constant-conditional-expression` | `dfb-taint-c-folded-local-constant-conditional-expression-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-folded-local-constant-conditional-expression-negative.json` | `d07d7aaac84cc078d7410ac69c906ac5434bc5e5205cb16ed09ab50fd9751ba7` |
| `dfb-template-folded-local-constant-conditional-expression` | `dfb-taint-c-folded-local-constant-conditional-expression-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-folded-local-constant-conditional-expression-positive.json` | `70f1ad4f01c0fa5c091049b85171832b7c1c2bc41da99e2d41d86fc66ef5f34b` |
| `dfb-template-folded-local-constant-if` | `dfb-taint-c-folded-local-constant-if-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-folded-local-constant-if-negative.json` | `f1ef172c638443183c00c0b9463d96b0bfff3e7aac950535e16650c20a42e2fe` |
| `dfb-template-folded-local-constant-if` | `dfb-taint-c-folded-local-constant-if-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-folded-local-constant-if-positive.json` | `a30d4ec832ca8ce6db6a5b1a1076bac6ff3994e16832facc90163b0d8964f110` |
| `dfb-template-list-removal-index-shift` | `dfb-taint-c-list-removal-index-shift-negative` | negative | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-list-removal-index-shift-negative.json` | `57f30aeb69cd709e1a28850ef33db6c26a9f5a6c76da5f0341965472c12d3834` |
| `dfb-template-list-removal-index-shift` | `dfb-taint-c-list-removal-index-shift-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-list-removal-index-shift-positive.json` | `6cbf8e1d11185c8563ea9a666a9126db7d3dbbae1061d38c2f827124db722868` |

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
| `dfb-template-c-error-code-return-path` | `dfb-taint-c-error-code-return-positive` | positive | `inconclusive` | inconclusive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-error-code-return-positive.json` | `276b9c206ab324382e486e7a73ad778ef9727b6e61ed5c18511c6b17d6e9c447` |
| `dfb-template-c-goto-cleanup-carry` | `dfb-taint-c-goto-cleanup-positive` | positive | `reached` | true-positive | `reports/releases/v0.10.1/publication-v1/capture/raw/bifrost-c-kernel/dfb-taint-c-goto-cleanup-positive.json` | `9ad00a5a9f83001aeca1e889184856669fdef1062b6c529fc9b0abd3667366b9` |

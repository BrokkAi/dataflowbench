# Bifrost schema-34 report fixtures

Raw `--format json` policy reports written by Bifrost 0.16.0 (build identity
`e9c1103f2e2af93cd645de4d832b74bd80131016`, universal-apple-darwin) for three
Python kernel cases, run on 2026-12-10 with `BIFROST_OPEN_PACKS_DISABLE=1`, a
fresh `BIFROST_CACHE_ROOT` shared by the three runs and the adapter's own
kernel argv. They are test inputs for the adapter's schema-34 contract review, not benchmark
evidence, and no freeze or report refers to them.

| Fixture | Case | Run completion |
| --- | --- | --- |
| `complete.json` | `dfb-taint-python-alias-propagation-negative` | `complete`, no findings |
| `reached.json` | `dfb-taint-python-alias-propagation-positive` | `complete`, one finding on the sink anchor |
| `inconclusive-gap-sites.json` | `dfb-taint-python-anonymous-implementation-positive` | `inconclusive`, `files` scope and schema-28 `gap_sites` |

The reports are byte for byte as written. Each process exited with status 0.

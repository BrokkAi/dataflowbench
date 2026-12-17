# Bifrost schema-35 report fixtures

Raw `--format json` policy reports written by Bifrost 0.17.1 (build identity
`474265ef125f49b6a2c515803e092896ebd8af20`, universal-apple-darwin) for the same
three Python kernel cases as the schema-34 fixtures. They come from a
non-binding run of the Python kernel group on 2026-12-16 with
`BIFROST_OPEN_PACKS_DISABLE=1`, a fresh `BIFROST_CACHE_ROOT` for the group and
the adapter's own kernel argv. They are test inputs for the adapter's schema-35
contract review, not benchmark evidence, and no freeze or report refers to them.

| Fixture | Case | Run completion |
| --- | --- | --- |
| `complete.json` | `dfb-taint-python-alias-propagation-negative` | `complete`, no findings |
| `reached.json` | `dfb-taint-python-alias-propagation-positive` | `complete`, one finding on the sink anchor |
| `inconclusive-gap-sites.json` | `dfb-taint-python-anonymous-implementation-positive` | `inconclusive`, `files` scope and schema-28 `gap_sites` |

They are the raw outputs the harness kept under `reports/raw/`, which it
re-serializes with `serde_json::to_string_pretty`, so values are unchanged but
whitespace differs from what Bifrost wrote. Each process exited with status 0.
Their JSON field paths are the same as the schema-34 fixtures' for the same
cases.

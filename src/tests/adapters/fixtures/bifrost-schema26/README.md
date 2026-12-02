# Bifrost schema-26 report fixtures

Raw `--format json` policy reports written by Bifrost 0.15.5 (build identity
`5fddba999212cb83f5e44a7df5675bb13de4e83b`, universal-apple-darwin) for
kernel cases during a local diagnostic run. They are test inputs for the
adapter's schema-26 contract review (issue #312), not benchmark evidence, and
no freeze or report refers to them.

| Fixture | Case | Run completion |
| --- | --- | --- |
| `complete.json` | `dfb-taint-cpp-return-relay-one-hop-negative` | `complete`, no findings |
| `inconclusive-files-scope.json` | `dfb-taint-cpp-exception-catch-negative` | `inconclusive`, `files` scope |
| `inconclusive-run-scope.json` | `dfb-taint-scala-alias-propagation-negative` | `inconclusive`, `run` scope |
| `failed.json` | `dfb-taint-scala-interprocedural-exception-persistence-positive` | `failed` |

The reports are byte for byte as written, except that `failed.json` has the
host temporary directory in its error message replaced with `$TMPDIR/`.

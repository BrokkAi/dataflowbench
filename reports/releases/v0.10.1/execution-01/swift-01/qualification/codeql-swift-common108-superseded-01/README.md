Superseded CodeQL Swift qualification attempt, 2026-12-28. Not evidence for any run.

All 12 queries passed the resolve and compile checks. The control capture then
stopped at its first control: `kernel-flow-query` used up the shared 75-second
analysis budget while CodeQL compiled the query for the first time, with other
analyzers running on the same machine. The plan was rebuilt afterwards because
`scripts/run-swift-common-v0101.py`, which it binds, changed. The scratch
database is not kept.

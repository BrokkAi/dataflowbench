# v0.10.0 run evidence

This Git LFS bundle holds the full run output behind v0.10.0: 45,563 files,
639 MB unpacked and 85 MB compressed. Until now it existed only on the machine
that ran the analyzers. Nothing was re-run, and no published result changes.

```sh
git lfs pull --include='evidence-delivery/v0.10.0-run-evidence-01/**'
python3 -B scripts/v0100_run_evidence.py verify
python3 -B scripts/v0100_run_evidence.py verify --restore /path/to/new-directory
```

`verify` checks the bundle, then compares all 22,058 files pinned by the five
`host-evidence-manifest.json` files under
`reports/releases/v0.10.0/execution-01/` with the digests recorded there.

| Folder under `execution-state/v0100/` | Contents |
|---|---|
| `run-01`, `run-01-gate-failed` | The main run and its two set-aside groups |
| `flowdroid-gap-01`, `closure-entry-01`, `bifrost-0160-01` | The addenda of the same names |
| `swift-01` | The Swift addendum, with its raw output under `reports/raw/` |
| `swift-01-void`, `swift-01-void2`, `closure-entry-01-ungated-bifrost-cpp-kernel` | Attempts that were set aside |
| `evidence-20261204` | The non-binding experiments of 4 December 2026 |

The release manifests don't cover every file. For the rest, including the
CodeQL Swift output, the bundle fixes the bytes as they were on 14 December
2026, when it was made.

Analyzer caches and the compiled CodeQL Swift databases (`db-swift`) are left
out. They are rebuilt by running the analyzer again and no release manifest
pins them. Each database's logs, diagnostics, metadata and source archive are
included. The small set of files cited by the published reports is also in
[`v0.10.0-publication-01`](../v0.10.0-publication-01/README.md).

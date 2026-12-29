# v0.10.1 run evidence

This Git LFS bundle holds the full run output behind v0.10.1: 18,118 files,
481 MB unpacked and 67 MB compressed. Until now it existed only on the machine
that ran the analyzers. Nothing was re-run, and no published result changes.

```sh
git lfs pull --include='evidence-delivery/v0.10.1-run-evidence-01/**'
python3 -B scripts/v0101_run_evidence.py verify
python3 -B scripts/v0101_run_evidence.py verify --restore /path/to/new-directory
```

`verify` checks the bundle, then compares all 10,205 files pinned by the two
`host-evidence-manifest.json` files under
`reports/releases/v0.10.1/execution-01/` with the digests recorded there.

| Folder under `execution-state/v0101/` | Contents |
|---|---|
| `timed-01` | The 82 main groups |
| `swift-01` | Both Swift lanes, with their raw output under `reports/raw/` |
| `rerun-01`, `rerun-02`, `rerun-03` | A partial timing rerun, stopped early and not used in any result |

The release manifests don't cover every file. For the rest, including the
CodeQL Swift output, the bundle fixes the bytes as they were on 29 December
2026, when it was made.

Analyzer caches, the CodeQL home folders and the compiled CodeQL Swift
databases (`db-swift`) are left out. They are rebuilt by running the analyzer
again and no release manifest pins them. The practice runs are not included.
The small set of files cited by the published reports is also in
[`v0.10.1-publication-01`](../v0.10.1-publication-01/README.md).

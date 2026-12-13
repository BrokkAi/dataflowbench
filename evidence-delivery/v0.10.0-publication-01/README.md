# v0.10.0 publication inputs

This Git LFS bundle holds the raw analyzer output cited by the 92 reports in
`reports/releases/v0.10.0/publication-v1/normal/`: 4,908 raw files and the 10
Swift partition reports that exist only in raw output. `manifest.json` in that
release directory maps each report to the run report it comes from.

```sh
python3 -B scripts/v0100_publication_evidence.py hydrate
python3 -B scripts/v0100_publication_evidence.py verify
```

`hydrate` restores the files to a git-ignored `capture/` directory, and
`verify` compares them with the digests recorded when the analyzers ran. The 108
CodeQL Swift raw files have no digest from the run, so for those only the copy
in this bundle is fixed.

The reports differ from the run reports only in their raw-output paths. The five
Joern Swift reports also drop their execution-only fields and gain the
configuration hash of their plan, as in v0.9.2.

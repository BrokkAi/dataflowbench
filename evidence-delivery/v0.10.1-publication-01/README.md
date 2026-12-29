# v0.10.1 publication inputs

This Git LFS bundle holds the raw analyzer output cited by the 92 reports in
`reports/releases/v0.10.1/publication-v1/normal/`: 4,908 raw files and the 10
Swift partition reports that exist only in raw output. `manifest.json` in that
release directory maps each report to the run report it comes from.

```sh
python3 -B scripts/v0101_publication_evidence.py hydrate
python3 -B scripts/v0101_publication_evidence.py verify
```

The steps and the changes made to the reports are the same as for
[v0.10.0](../v0.10.0-publication-01/README.md). The 108 CodeQL Swift raw files
have no digest from the run, so for those only the copy in this bundle is fixed.

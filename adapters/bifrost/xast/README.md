# Bifrost: xAST convention

This directory adapts Bifrost to the source and sink convention of the
[xAST external population](../../../docs/xast-population.md). It is a
benchmark-controlled profile. The policy declares exactly the xAST source and
sink and no other model. It is separate from the kernel policies in
`../policies/` and is never run as part of a kernel population.

## Convention

Each xAST Go case is a `main` package. `main` (or `init`) calls the case
function, and the source is a formal parameter of that function, normally
named `__taint_src`. The sink is argument 0 of a local function that wraps
`exec.Command("sh", "-c", ...)`, normally named `__taint_sink`.

Upstream does not apply the names uniformly, so the importer records the
exact endpoints of every case in `populations/xast-v1/go/manifest.json`
under `endpoints`:

| Field | Meaning |
| --- | --- |
| `entry_functions` | Function name and parameter index of each source formal |
| `sink_functions` | Names of the local functions that wrap `exec.Command` (`__taint_sink`, `taint_sink`, `___taint_sink`) |
| `sink_operand` | Always 0 |
| `source_form` | `parameter`, or `package-variable` for the four cross-directory cases that start from a package-level variable |
| `convention_deviations` | `sink-name`, `source-formal-name`, `package-variable-source` |

## Policy

[`xast-go.rqlp.in`](xast-go.rqlp.in) is a template. The policy for one case
is rendered from the manifest:

```bash
python3 -B scripts/xast.py bifrost-policy --language go \
  --case completeness/single_app_tracing/alias/alias_002_T > policy.rqlp
```

- Each entry function becomes a Bifrost `entry-point`. Its selector is the
  exact function name and its `:parameter` is the recorded argument index.
  The xAST source is a parameter that only `main` feeds, not a call result, so
  an entry point is the faithful binding. The function is rooted no matter
  which caller reaches it.
- The sink selector matches the recorded sink function names exactly and
  marks argument 0 as dangerous.
- `:sources` holds one inert placeholder that selects no call. Bifrost's
  validator requires a non-empty source set even when entry points provide
  the labels. The placeholder can never fire.
- A `package-variable` case renders as `unsupported` (exit status 3). Entry
  points bind formal parameters, and rooting the callee instead would taint
  the clean variable of `cross_directory_022_F` too. The adapter must report
  these four cases as `unsupported`, never as `not-reached`.

Bifrost requires a workspace-relative policy path. A runner therefore copies
the case directory and the rendered policy into a fresh workspace and runs:

```bash
bifrost --root . --policy-file policy.rqlp --format json
```

## Normalization

Outcomes follow the shared Bifrost normalization (`normalize_bifrost` in
`src/adapters/bifrost.rs`). An inconclusive completion or exit status 2 is
`inconclusive`. A finding counts as `reached` only on a call of a recorded
sink function. A run with no finding is `not-reached` only when it completed.
`scripts/xast.py score` turns per-case outcomes into scene results and
per-class rates. A scene with any `unsupported`, `inconclusive` or
`runner-error` member is `incomplete`.

## Status

No scored run exists. A three-case plumbing check with Bifrost 0.11.4 on
2026-12-01 loaded every rendered policy. It found the flow on
`alias_002_T` and `subclass/field_write_001_T`, and found nothing on
`alias_001_F`. All three runs completed as `inconclusive` (`partial_discovery`:
the access path inside the local sink body is unknown), so they normalize to
`inconclusive`. A runner command and a preregistered run are follow-ups.

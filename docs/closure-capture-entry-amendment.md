# A41 — 2026-12-09: `dfb-template-chal-closure-capture` fixtures gain a program entry

**What changed.** In twelve languages the closure-capture fixtures declared
`run()`, which creates the closure and invokes it, but nothing ever called
`run()`. The program had no entry point, so the closure was never invoked.
Whether the sink inside the closure body executes therefore depended on how
generously an analyzer assumes uncalled functions run, not on closure capture,
which is the template's semantic intent. An analyzer that requires a proven
invocation before it admits a nested sink (as Bifrost has since its Go and Rust
kernels moved to composed taint, BrokkAi/bifrost-dev#17467) correctly reports
both members as incomplete.

The corrected pair adds the language's ordinary program entry, which only
calls `run()`. These are the same entry conventions the precision-gap fixtures
already use: `package main` with `func main()` in Go, `fn main` in Rust,
`int main` in C++, `public static void main` in Java, `static void Main` in
C#, a top-level `fun main` in Kotlin, `def main(args)` in Scala, an
`if __name__ == "__main__"` guard in Python, and a top-level `run()` call in
JavaScript, TypeScript, PHP and Ruby. No other byte of any fixture changes.
Source, sink and witness markers, the clean/tainted split of the negative,
`negative_mechanism`, metadata and model references are identical.

**Why a replacement and not an edit.** The named historical populations
(`v0.7.0`, `v0.9.0`) bind the exact bytes of the original fixtures, which stay
in `cases/` so those populations keep validating. The corrected pairs live under
`populations/closure-capture-entry-v1/` with new case IDs,
`dfb-taint-<language>-closure-capture-entry-{positive,negative}`. The registry
`populations/closure-capture-entry-v1.json` binds both sides' case and fixture
bytes, and current discovery leaves out each superseded pair. The new IDs keep a
result on the corrected fixture from being compared with one on the defective
fixture under the same identity. The template ID, core tier and every
language's denominator are unchanged.

**Templates and languages touched.** `dfb-template-chal-closure-capture` in C++,
C#, Go, Java, JavaScript, Kotlin, PHP, Python, Ruby, Rust, Scala and
TypeScript. Swift is unchanged: its fixture is top-level script code, which is
already the program entry. C remains inapplicable.

**Freezes invalidated.** None. No published freeze is rewritten, and freezes up
to v0.9.2 keep their original closure-capture cells, which are not comparable
with the replacement's. v0.10.0 has not been frozen. Its execution-01 kernel
reports for the twelve languages ran the superseded pairs, so those groups are
re-run on the corrected pairs in an execution-01 addendum before any v0.10.0
freeze. Every execution-01 report declares the pre-amendment canonical
revision `sha256:9c755c7e…`. The pinned population `v0.10.0-pre-a41`
(`populations/v0.10.0-pre-a41.json`) binds that exact case set, so a freeze
can still resolve the reports that need no re-run. A freeze refuses to hold a
superseded case beside its replacement.

#!/usr/bin/env python3
"""Summarize the v0.10.0 execution-01 run (new pins) under contract scoring.

Reads execution-state/v0100/score-run01.json (from score_b.py) and the #317 prospective
scores (v0100-evidence/score.json, old pins) and writes:
  reports/releases/v0.10.0/execution-01/summary.json
  scratchpad/tables_b.md
"""
import json, subprocess, sys
from collections import defaultdict
from pathlib import Path

S = Path('/private/tmp/claude-501/s/862413842015/scratchpad')
REPO = Path('/Users/dave/Workspace/BrokkAi/dataflowbench/.claude/worktrees/v0100-new-pins')
EV = REPO / 'execution-state/v0100'
OUT_JSON = REPO / 'reports/releases/v0.10.0/execution-01/summary.json'
OUT_TABLES = S / 'tables_b.md'

subprocess.run([sys.executable, str(S / 'score_b.py')], check=True, stdout=subprocess.DEVNULL)
score = json.load(open(EV / 'score-run01.json'))
prior = json.load(open(S / 'v0100-evidence/score.json'))
PRIOR_CODEQL_VALID = {p.name for d in ('rerun-quiet', 'rerun-codeql') for p in (S / 'v0100-evidence' / d).iterdir()
                      if (p / 'done.json').exists()}
CT = json.load(open(S / 'case_templates.json'))
GAP_IDS = {c['id'] for c in json.load(open(REPO / 'populations/precision-gaps-v1.json'))['cases']}


def fmt(x, nd=3):
    return '—' if x is None else f'{x:.{nd}f}'


def verdict(cid, o):
    pol = 'positive' if cid.endswith('-positive') else 'negative' if cid.endswith('-negative') else None
    if o == 'reached':
        return 'TP' if pol == 'positive' else 'FP'
    if o == 'not-reached':
        return 'FN' if pol == 'positive' else 'TN'
    return o


def contract(rows):
    per_t = defaultdict(lambda: defaultdict(int)); dims_of = defaultdict(set); raw = defaultdict(int)
    for cid, o in rows:
        meta = CT.get(cid)
        if not meta:
            continue
        v = verdict(cid, o); raw[v] += 1; raw['n'] += 1
        per_t[meta['template']][v] += 1
        dims_of[meta['template']].update(meta['dims'])
    tpr = {t: c['TP'] / (c['TP'] + c['FN']) for t, c in per_t.items() if c['TP'] + c['FN']}
    fpr = {t: c['FP'] / (c['FP'] + c['TN']) for t, c in per_t.items() if c['FP'] + c['TN']}

    def macro(rates):
        by_dim = defaultdict(list)
        for t, r in rates.items():
            for d in dims_of[t]:
                by_dim[d].append(r)
        dm = {d: sum(v) / len(v) for d, v in by_dim.items()}
        return (sum(dm.values()) / len(dm) if dm else None), dm
    mt, tdims = macro(tpr); mf, fdims = macro(fpr)
    decided = sum(raw.get(k, 0) for k in ('TP', 'FP', 'FN', 'TN'))
    return dict(macro_tpr=mt, macro_fpr=mf, tpr_by_dimension=tdims, fpr_by_dimension=fdims,
                templates=len(per_t), raw=dict(raw), coverage=decided / raw['n'] if raw.get('n') else None)


def split(g):
    if g == 'bifrost-smoke':
        return 'bifrost', 'mixed', 'smoke'
    p = g.split('-')
    return p[0], '-'.join(p[1:-1]), p[-1]


groups = {}
roll = defaultdict(lambda: dict(core=[], gap=[], groups=0))
for g, r in sorted(score.items()):
    tool, lang, kind = split(g)
    rec = dict(tool=tool, language=lang, kind=kind, exit=r['exit'], timed_out=r['timed_out'], quiet_gate=r['gate'],
               wall_s=r['duration_s'], tool_version=r.get('tool_version'), measured='all' in r)
    if 'all' in r:
        cases = r['cases']
        p = prior.get(g)
        prior_ok = p and 'cases' in p and (tool != 'codeql' or g in PRIOR_CODEQL_VALID)
        ch = [[c, p['cases'][c], o] for c, o in sorted(cases.items()) if prior_ok and c in p['cases'] and p['cases'][c] != o]
        rec.update(all=r['all'], core=r['core'], gap=r['gap'], gap_cases=r['gap_cases'],
                   flips_vs_v092=r.get('flips'), flip_cases_vs_v092=r.get('flip_cases'), shared_with_v092=r.get('shared_n'),
                   prior_tool_version=p.get('tool_version') if prior_ok else None,
                   changed_vs_317=ch if prior_ok else None,
                   case_ms_median=r.get('case_ms_median'), case_ms_sum=r.get('case_ms_sum'),
                   prior_wall_s=p['duration_s'] if prior_ok else None,
                   report_sha256=r.get('report_sha256'), configuration_hash=r.get('configuration_hash'),
                   fixture_revision=r.get('fixture_revision'))
        if kind == 'kernel':
            roll[tool]['groups'] += 1
            for c, o in cases.items():
                if c in GAP_IDS:
                    roll[tool]['gap'].append((c, o))
                elif CT.get(c, {}).get('tier') == 'core':
                    roll[tool]['core'].append((c, o))
            rec['contract_core'] = contract([(c, o) for c, o in cases.items()
                                             if c not in GAP_IDS and CT.get(c, {}).get('tier') == 'core'])
    groups[g] = rec
rollup = {t: dict(groups=v['groups'], core=contract(v['core']), gap=contract(v['gap'])) for t, v in roll.items()}

summary = dict(schema='dfb-v0100-execution-01-summary/v1', profile='v0.10.0', run='execution-01',
               contract='reports/releases/v0.10.0/execution-01/contract.json',
               scoring='docs/scoring.md contract: per-template TPR/FPR over decided rows, macro over templates per dimension, then over dimensions; inconclusive, unsupported and runner-error are never verdicts',
               kernel_rollup=rollup, groups=groups)
OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
OUT_JSON.write_text(json.dumps(summary, indent=1, sort_keys=True) + '\n')

L = ['### Kernel roll-up by analyzer (contract scoring)\n',
     '| Analyzer | Groups | Core macro TPR | Core macro FPR | Core coverage | Core raw TP/FP/FN/TN · inc/unsup/err | Gap macro TPR | Gap macro FPR | Gap coverage | Gap raw TP/FP/FN/TN · inc/unsup/err |',
     '| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | --- |']
for t in sorted(rollup, key=lambda t: (t != 'bifrost', t)):
    r = rollup[t]; c, g = r['core'], r['gap']; cr, gr = c['raw'], g['raw']
    L.append(f"| {t} | {r['groups']} | {fmt(c['macro_tpr'])} | {fmt(c['macro_fpr'])} | {fmt(c['coverage'],2)} | "
             f"{cr.get('TP',0)}/{cr.get('FP',0)}/{cr.get('FN',0)}/{cr.get('TN',0)} · {cr.get('inconclusive',0)}/{cr.get('unsupported',0)}/{cr.get('runner-error',0)} | "
             f"{fmt(g['macro_tpr'])} | {fmt(g['macro_fpr'])} | {fmt(g['coverage'],2)} | "
             f"{gr.get('TP',0)}/{gr.get('FP',0)}/{gr.get('FN',0)}/{gr.get('TN',0)} · {gr.get('inconclusive',0)}/{gr.get('unsupported',0)}/{gr.get('runner-error',0)} |")
L += ['\n### Every group\n',
      '| Group | Version | n | TP | FP | FN | TN | Inc | Unsup | Err | Core macro TPR | Core macro FPR | Changed vs v0.9.2 (shared) | Changed vs #317 | Wall s | #317 wall s | Gate |',
      '| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | --- |']
for g in sorted(groups, key=lambda k: (groups[k]['tool'] != 'bifrost', groups[k]['tool'], k)):
    x = groups[g]
    if not x['measured']:
        L.append(f"| {g} | — | no report (exit {x['exit']}) | | | | | | | | | | | | {x['wall_s']:.0f} | | {x['quiet_gate']} |")
        continue
    a = x['all']; fl = x['flips_vs_v092']
    c92 = '—' if fl is None else (', '.join(f'{v} {k}' for k, v in sorted(fl.items())) or 'none') + f" (of {x['shared_with_v092']})"
    c317 = '—' if x['changed_vs_317'] is None else (str(len(x['changed_vs_317'])) if x['changed_vs_317'] else 'none')
    cc = x.get('contract_core') or {}
    L.append(f"| {g} | {x['tool_version']} | {a['n']} | {a.get('TP',0)} | {a.get('FP',0)} | {a.get('FN',0)} | {a.get('TN',0)} | "
             f"{a.get('inconclusive',0)} | {a.get('unsupported',0)} | {a.get('runner-error',0)} | {fmt(cc.get('macro_tpr'))} | {fmt(cc.get('macro_fpr'))} | "
             f"{c92} | {c317} | {x['wall_s']:.0f} | {fmt(x['prior_wall_s'],0)} | {'pass' if x['quiet_gate'] else 'FAIL'} |")
OUT_TABLES.write_text('\n'.join(L) + '\n')
print('\n'.join(L[:14]))
for g, x in groups.items():
    if x.get('changed_vs_317'):
        print(g, x['prior_tool_version'], '->', x['tool_version'], x['changed_vs_317'][:12])

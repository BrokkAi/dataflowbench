#!/usr/bin/env python3
"""Score the v0.10.0 prospective run against the published v0.9.2 reports.

Scoring: a positive case expects `reached`, a negative case expects `not-reached`.
reached on positive = TP, not-reached on positive = FN, reached on negative = FP,
not-reached on negative = TN. inconclusive / unsupported / runner-error are kept
apart and never count as a verdict.
"""
import json, statistics, sys
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path('/Users/dave/Workspace/BrokkAi/dataflowbench/.claude/worktrees/v0100-new-pins')
EV = REPO / 'execution-state/v0100'
BASE = REPO / 'reports/releases/v0.9.2/publication-v1/normal'
# Later evidence directories override earlier ones for the same group.
RUN_DIRS = [EV / d for d in sys.argv[1:]] or [EV / 'run-01']

gap = {c['id']: c for c in json.load(open(REPO / 'populations/precision-gaps-v1.json'))['cases']}


def polarity(cid):
    if cid in gap:
        return gap[cid]['polarity']
    tail = cid.rsplit('-', 1)[-1]
    return tail if tail in ('positive', 'negative') else None


def tally(results):
    c = Counter()
    for r in results:
        o, p = r['outcome'], polarity(r['case_id'])
        if o == 'reached' and p == 'positive': c['TP'] += 1
        elif o == 'not-reached' and p == 'positive': c['FN'] += 1
        elif o == 'reached' and p == 'negative': c['FP'] += 1
        elif o == 'not-reached' and p == 'negative': c['TN'] += 1
        else: c[o] += 1
    c['n'] = len(results)
    return dict(c)


def metrics(t):
    tp, fp, fn, tn = (t.get(k, 0) for k in ('TP', 'FP', 'FN', 'TN'))
    prec = tp / (tp + fp) if tp + fp else None
    rec = tp / (tp + fn) if tp + fn else None
    decided = tp + fp + fn + tn
    return dict(precision=prec, recall=rec, decided=decided,
                coverage=decided / t['n'] if t.get('n') else None)


def load_group_dirs():
    found = {}
    for d in RUN_DIRS:
        if not d.exists():
            continue
        for g in d.iterdir():
            if (g / 'done.json').exists():
                found[g.name] = g
    return found


def main():
    out = {}
    for gid, gdir in sorted(load_group_dirs().items()):
        done = json.loads((gdir / 'done.json').read_text())
        rep = gdir / 'reports' / f'{gid}.json'
        rec = dict(group=gid, tool=done['tool'], exit=done['exit'], timed_out=done['timed_out'],
                   duration_s=done['duration_s'], gate=done['quiet_gate']['passed'],
                   population='v0.9.0' if '--population' in done['argv'] else 'moving-main',
                   evidence_dir=str(gdir.relative_to(EV)))
        if not rep.exists():
            rec['report'] = None
            out[gid] = rec
            continue
        r = json.load(open(rep))
        res = r['results']
        rec['tool_version'] = r['tool_version']
        core = [x for x in res if x['case_id'] not in gap]
        gp = [x for x in res if x['case_id'] in gap]
        rec['all'] = tally(res); rec['all_m'] = metrics(rec['all'])
        rec['core'] = tally(core); rec['core_m'] = metrics(rec['core'])
        rec['gap'] = tally(gp) if gp else None
        rec['gap_cases'] = {x['case_id']: x['outcome'] for x in gp}
        rec['cases'] = {x['case_id']: x['outcome'] for x in res}
        rec['report_sha256'] = __import__('hashlib').sha256(rep.read_bytes()).hexdigest()
        rec['fixture_revision'] = r.get('fixture_revision')
        rec['configuration_hash'] = r.get('configuration_hash')
        # Latency over analyzer-invoked rows only: unsupported rows are decided before any invocation.
        durs = [x['duration_ms'] for x in res if x.get('duration_ms') is not None and x['outcome'] != 'unsupported']
        rec['case_ms_median'] = statistics.median(durs) if durs else None
        rec['case_ms_p90'] = (sorted(durs)[int(0.9 * (len(durs) - 1))] if durs else None)
        rec['case_ms_sum'] = sum(durs) if durs else None
        b = BASE / f'{gid}.json'
        if b.exists():
            br = json.load(open(b))
            bres = {x['case_id']: x for x in br['results']}
            shared = [x for x in res if x['case_id'] in bres]
            rec['base_tool_version'] = br['tool_version']
            rec['shared_n'] = len(shared)
            rec['shared_now'] = tally(shared)
            rec['shared_base'] = tally([bres[x['case_id']] for x in shared])
            rec['shared_now_m'] = metrics(rec['shared_now'])
            rec['shared_base_m'] = metrics(rec['shared_base'])
            flips = Counter()
            flip_cases = []
            for x in shared:
                a, bb = bres[x['case_id']]['outcome'], x['outcome']
                if a != bb:
                    flips[f'{a}->{bb}'] += 1
                    flip_cases.append([x['case_id'], a, bb])
            rec['flips'] = dict(flips)
            rec['flip_cases'] = flip_cases
            bd = [x['duration_ms'] for x in br['results'] if x.get('duration_ms') is not None and x['outcome'] != 'unsupported']
            rec['base_case_ms_median'] = statistics.median(bd) if bd else None
            rec['base_case_ms_sum'] = sum(bd) if bd else None
            rec['base_wall_s'] = (br['ended_at_unix_seconds'] - br['started_at_unix_seconds']
                                  if br.get('ended_at_unix_seconds') else None)
        out[gid] = rec
    json.dump(out, open(EV / 'score-run01.json', 'w'), indent=1)
    for gid, r in out.items():
        if r.get('report') is None and 'all' not in r:
            print(f'{gid:30} NO REPORT exit={r["exit"]}')
            continue
        a = r['all']; m = r['all_m']
        p = f"{m['precision']:.3f}" if m['precision'] is not None else '  -  '
        rc = f"{m['recall']:.3f}" if m['recall'] is not None else '  -  '
        g = r['gap'] or {}
        print(f"{gid:30} n={a['n']:3} TP={a.get('TP',0):3} FP={a.get('FP',0):2} FN={a.get('FN',0):3} TN={a.get('TN',0):3} "
              f"inc={a.get('inconclusive',0):3} uns={a.get('unsupported',0):3} err={a.get('runner-error',0):3} "
              f"P={p} R={rc} gap={ {k:v for k,v in g.items() if k!='n'} } flips={r.get('flips')}")


if __name__ == '__main__':
    main()

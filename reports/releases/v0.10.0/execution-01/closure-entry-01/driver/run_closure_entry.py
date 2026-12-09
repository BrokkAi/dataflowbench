#!/usr/bin/env python3
"""execution-01 closure-entry re-run (A41, #326): the execution-01 driver, pointed at the A41 harness.

Re-runs the 45 kernel groups whose execution-01 reports held a closure-capture pair, so the
corrected dfb-taint-<lang>-closure-capture-entry-<pol> pairs replace the old ones.

v0.10.0 run driver on the bumped pins (CodeQL 2.27.6, Joern 4.0.699, Semgrep 1.188.0, Pyrefly 1.5.2).

Runs groups serially from groups.tsv (v0.9.2 contract argv/deadlines/env), with:
- tool path substitution to execution-state/v0100/tools,
- `--population v0.9.0` dropped (moving-main population, a superset),
- Bifrost: isolated HOME/TMPDIR/cache per group; Scala gets the pinned scala-library staged,
- a CPU quiet gate before each group (top instantaneous idle),
- evidence (reports + raw dirs) copied to OUT/<group>/ after each group.
Usage: run_v0100.py OUT group [group ...] | OUT --all
"""
import json, os, shutil, signal, subprocess, sys, time, re
from pathlib import Path

REPO = Path('/Users/dave/Workspace/BrokkAi/dataflowbench/.claude/worktrees/closure-entry-01')
S = Path('/private/tmp/claude-501/s/862413842015/scratchpad')
T = Path('/Users/dave/Workspace/BrokkAi/dataflowbench/.claude/worktrees/v0100-new-pins/execution-state/v0100/tools')
OLD9F = '/Users/dave/.codex/worktrees/9f01/dataflowbench/execution-state/v092/tools'
BIFROST = str(T / 'bifrost0155/extracted/bifrost-v0.15.5-universal-apple-darwin/bifrost')
RUNNER = str(REPO / 'target/release/dataflowbench')
SKIP = {'codeql-swift-common108', 'joern-swift-common108'}
SCOPE = (REPO / 'reports/releases/v0.10.0/execution-01/closure-entry-01/driver/groups.txt').read_text().split()

def load_groups():
    rows = {}
    for line in (REPO / 'reports/releases/v0.10.0/execution-01/driver/groups.tsv').read_text().splitlines():
        gid, dl, tool, argv, env = line.split('\t')
        rows[gid] = dict(id=gid, deadline=int(dl), tool=tool, argv=json.loads(argv), env=json.loads(env))
    return rows

def subst(s):
    s = s.replace(OLD9F + '/codeql/codeql/codeql', str(T / 'codeql276/codeql/codeql'))
    s = s.replace(OLD9F + '/codeql-packs', str(T / 'codeql-packs'))
    s = s.replace(OLD9F + '/joern/joern-cli/joern', str(T / 'joern699/joern-cli/joern'))
    s = s.replace(OLD9F + '/semgrep-env', str(T / 'semgrep-env-1188'))
    s = s.replace(OLD9F + '/pysa-env', str(T / 'pysa-env-152'))
    if OLD9F in s:
        raise SystemExit('unsubstituted path: ' + s)
    return s

def argv_for(g):
    a = list(g['argv'])
    if '--bifrost' in a:
        a[a.index('--bifrost') + 1] = BIFROST
    a = [subst(x) for x in a]
    if a[:2] == ['--population', 'v0.9.0'] and os.environ.get('DFB_KEEP_POPULATION') != '1':
        a = a[2:]
    if '--bifrost' in a:
        a[a.index('--bifrost') + 1] = BIFROST
    return [RUNNER] + a

def output_roots():
    d = {}
    for c in ['execution-v2/contract.json', 'execution-v3/contract.json', 'execution-v4/contract.json',
              'execution-v6/bifrost-v0151-01/contract-01.json']:
        for g in json.load(open(REPO / 'reports/releases/v0.9.2' / c)).get('groups', []):
            if 'output_roots' in g:
                d[g['id']] = g['output_roots']
    return d

def cpu_idle():
    out = subprocess.run(['top', '-l', '2', '-s', '3', '-n', '0'], capture_output=True, text=True).stdout
    vals = re.findall(r'CPU usage:.*?([\d.]+)% idle', out)
    return float(vals[-1]) if vals else 0.0

def quiet_gate(log, need=90.0, window=120, every=20, max_wait=3600):
    start = time.time(); samples = []; win_start = None
    while time.time() - start < max_wait:
        v = cpu_idle(); now = time.time(); samples.append((round(now - start, 1), v))
        if v >= need:
            win_start = win_start or now
            if now - win_start >= window:
                return dict(passed=True, waited_s=round(now - start, 1), window_s=window,
                            samples=samples[-(window // every + 2):], loadavg=os.getloadavg())
        else:
            win_start = None
        time.sleep(every)
    return dict(passed=False, waited_s=round(time.time() - start, 1), window_s=window,
                samples=samples[-12:], loadavg=os.getloadavg())

def run(gid, g, roots, out):
    gout = out / gid
    if (gout / 'done.json').exists():
        return json.loads((gout / 'done.json').read_text())
    if gout.exists():
        shutil.rmtree(gout)
    gout.mkdir(parents=True)
    env = dict(g['env'])
    env['PATH'] = subst(env['PATH'])
    staged = None
    if g['tool'] == 'bifrost':
        root = REPO / 'execution-state/v0100/groups' / gid
        if root.exists():
            shutil.rmtree(root)
        for sub in ('home', 'tmp', 'cache'):
            (root / sub).mkdir(parents=True)
        env.update(HOME=str(root / 'home'), TMPDIR=str(root / 'tmp'), DFB_CACHE_ROOT=str(root / 'cache'),
                   BIFROST_CACHE_ROOT=str(root / 'cache'), BIFROST_OPEN_PACKS_DISABLE='1')
        if gid == 'bifrost-scala-kernel':
            dst = root / 'home/.m2/repository/org/scala-lang/scala-library/2.13.16'
            dst.mkdir(parents=True)
            for f in (T / 'scala-maven-2.13.16').iterdir():
                shutil.copy2(f, dst / f.name)
            staged = sorted(p.name for p in dst.iterdir())
    if g['tool'] == 'codeql' and gid.endswith('-native'):
        root = REPO / 'execution-state/v0100/groups' / gid
        if root.exists():
            shutil.rmtree(root)
        shutil.copytree(T / 'codeql-packs', root / 'home/.codeql/packages')
        env['HOME'] = str(root / 'home')
    for r in roots.get(gid, []):
        p = REPO / r
        if p.is_dir():
            shutil.rmtree(p)
        elif p.exists():
            p.unlink()
    gate = (dict(passed=False, skipped='smoke run, gate not applied', waited_s=0)
            if os.environ.get('DFB_SMOKE_NO_GATE') == '1' else quiet_gate(None))
    argv = argv_for(g)
    t0 = time.time(); m0 = time.monotonic()
    with open(gout / 'stdout.txt', 'wb') as so, open(gout / 'stderr.txt', 'wb') as se:
        proc = subprocess.Popen(argv, cwd=REPO, env=env, stdout=so, stderr=se, start_new_session=True)
        try:
            rc = proc.wait(timeout=g['deadline'])
            timed_out = False
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL); rc = proc.wait(); timed_out = True
    dur = time.monotonic() - m0
    for r in roots.get(gid, []):
        p = REPO / r
        if p.is_dir():
            shutil.copytree(p, gout / r)
        elif p.exists():
            (gout / r).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(p, gout / r)
    rec = dict(group=gid, tool=g['tool'], argv=argv, env=env, deadline_s=g['deadline'], exit=rc, timed_out=timed_out,
               duration_s=round(dur, 3), started_unix=t0, quiet_gate=gate, scala_staged=staged,
               loadavg_after=os.getloadavg())
    (gout / 'done.json').write_text(json.dumps(rec, indent=1) + '\n')
    with open(out / 'progress.jsonl', 'a') as f:
        f.write(json.dumps({k: rec[k] for k in ('group', 'exit', 'timed_out', 'duration_s')} | {'gate': gate['passed'], 'gate_wait': gate['waited_s']}) + '\n')
    return rec

def selection(groups, sel):
    if sel == ['--scope']:
        order = ['bifrost', 'semgrep', 'opentaint', 'infer', 'flowdroid', 'pysa', 'joern', 'codeql']
        return [gid for t in order for gid in SCOPE if groups[gid]['tool'] == t]
    if sel == ['--all']:
        order = ['bifrost', 'semgrep', 'opentaint', 'infer', 'flowdroid', 'pysa', 'joern', 'codeql']
        return [gid for t in order for gid in sorted(groups) if groups[gid]['tool'] == t and gid not in SKIP]
    return sel


def write_contract(path, groups, sel):
    import hashlib
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    head = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=REPO, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(['git', 'status', '--porcelain', '--', 'src', 'adapters', 'cases', 'populations', 'Cargo.lock'],
                           cwd=REPO, capture_output=True, text=True).stdout.strip()
    contract = dict(
        schema='v0100-execution-contract/v1', profile='v0.10.0', harness_commit=head,
        harness_tree_clean=not dirty, harness_binary_sha256=sha(RUNNER),
        tools={'bifrost': sha(BIFROST), 'codeql': sha(T / 'codeql276/codeql/codeql'),
               'joern': sha(T / 'joern699/joern-cli/joern')},
        quiet_gate=dict(min_idle_percent=90.0, window_s=120, sample_every_s=20, max_wait_s=3600),
        execution='serial; one group at a time; deadline per group, process group killed on expiry',
        skipped=sorted(SKIP),
        groups=[dict(id=g, tool=groups[g]['tool'], deadline_s=groups[g]['deadline'],
                     argv=[a.replace(str(REPO) + '/', '') for a in argv_for(groups[g])]) for g in sel])
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(contract, indent=1) + '\n')


def main():
    if sys.argv[1] == '--contract':
        groups = load_groups()
        write_contract(sys.argv[2], groups, selection(groups, sys.argv[3:]))
        return
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    groups = load_groups(); roots = output_roots()
    for gid in selection(groups, sys.argv[2:]):
        rec = run(gid, groups[gid], roots, out)
        print(gid, rec['exit'], rec['timed_out'], rec['duration_s'], flush=True)


if __name__ == '__main__':
    main()

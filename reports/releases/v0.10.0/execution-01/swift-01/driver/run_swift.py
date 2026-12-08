#!/usr/bin/env python3
"""execution-01 Swift addendum (swift-01): the two Swift groups execution-01 skipped.

Same discipline as the execution-01 driver: serial, one group at a time, the
v0.9.2 per-group deadline and environment, and the same CPU quiet gate before
each group. The commands are the v0.10.0 copies of the v0.9.2 Swift lanes,
bound to plan-v0100-01 (CodeQL CLI 2.27.6 with the rebuilt patched Swift
extractor and packs; Joern 4.0.699).

Usage: run_swift.py OUT [group ...]        run groups (default: both, CodeQL last)
       run_swift.py --contract PATH        write the pre-run contract
"""
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[6]
HERE = Path(__file__).resolve().parent.parent
QUAL = HERE.relative_to(REPO).as_posix() + '/qualification'
T = Path('/Users/dave/Workspace/BrokkAi/dataflowbench/.claude/worktrees/v0100-new-pins/execution-state/v0100/tools')
BASE_ENV = {
    'HOME': '/Users/dave',
    'JAVA_HOME': '/Users/dave/.sdkman/candidates/java/21.0.8-tem',
    'LANG': 'en_US.UTF-8',
    'PATH': '/Users/dave/.sdkman/candidates/java/21.0.8-tem/bin:/opt/homebrew/bin:/usr/local/bin:/usr/local/go/bin:/usr/bin:/bin:/usr/sbin:/sbin',
    'PYTHONDONTWRITEBYTECODE': '1',
    'TMPDIR': '/private/tmp',
}
GROUPS = {
    'joern-swift-common108': dict(
        tool='joern', deadline=1368,
        argv=['python3', 'scripts/run-joern-common-v0100-capability.py', 'execute',
              '--plan', 'adapters/joern/swift-common-v2/plan-v0100-02/execution-plan-qualified.json',
              '--output', 'reports/raw/joern-common-v2/current108-v0100-01'],
        output='reports/raw/joern-common-v2/current108-v0100-01'),
    'codeql-swift-common108': dict(
        tool='codeql', deadline=13840,
        argv=['python3', 'scripts/run-swift-common-v0100.py', 'execute',
              '--plan', 'adapters/codeql/swift-common-v2/plan-v0100-01/execution-plan.json',
              '--output', 'reports/raw/swift-common-v2/current108-v0100-01',
              '--query-receipt', QUAL + '/codeql-swift-common108/query-check-01/receipt.json'],
        output='reports/raw/swift-common-v2/current108-v0100-01'),
}
ORDER = ['joern-swift-common108', 'codeql-swift-common108']


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def cpu_idle():
    out = subprocess.run(['top', '-l', '2', '-s', '3', '-n', '0'], capture_output=True, text=True).stdout
    vals = re.findall(r'CPU usage:.*?([\d.]+)% idle', out)
    return float(vals[-1]) if vals else 0.0


def quiet_gate(need=90.0, window=120, every=20, max_wait=3600):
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


def run(gid, out):
    g = GROUPS[gid]
    gout = out / gid
    if (gout / 'done.json').exists():
        return json.loads((gout / 'done.json').read_text())
    if gout.exists():
        shutil.rmtree(gout)
    gout.mkdir(parents=True)
    target = REPO / g['output']
    if target.exists():
        raise SystemExit('output root already exists, refusing to reuse it: ' + str(target))
    env = dict(BASE_ENV, DATAFLOWBENCH_V0100_RELEASE_EXECUTION='1', DATAFLOWBENCH_V0100_GROUP_ID=gid)
    gate = quiet_gate()
    t0 = time.time(); m0 = time.monotonic()
    with open(gout / 'stdout.txt', 'wb') as so, open(gout / 'stderr.txt', 'wb') as se:
        proc = subprocess.Popen(g['argv'], cwd=REPO, env=env, stdout=so, stderr=se, start_new_session=True)
        try:
            rc = proc.wait(timeout=g['deadline']); timed_out = False
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL); rc = proc.wait(); timed_out = True
    dur = time.monotonic() - m0
    rec = dict(group=gid, tool=g['tool'], argv=g['argv'], env=env, deadline_s=g['deadline'], exit=rc,
               timed_out=timed_out, duration_s=round(dur, 3), started_unix=t0, quiet_gate=gate,
               output_root=g['output'], loadavg_after=os.getloadavg())
    (gout / 'done.json').write_text(json.dumps(rec, indent=1) + '\n')
    with open(out / 'progress.jsonl', 'a') as f:
        f.write(json.dumps({k: rec[k] for k in ('group', 'exit', 'timed_out', 'duration_s')}
                           | {'gate': gate['passed'], 'gate_wait': gate['waited_s']}) + '\n')
    return rec


def write_contract(path):
    head = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=REPO, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(['git', 'status', '--porcelain', '--', 'src', 'scripts', 'adapters', 'cases', 'populations',
                            HERE.relative_to(REPO).as_posix()], cwd=REPO, capture_output=True, text=True).stdout.strip()
    plans = {gid: json.loads((REPO / g['argv'][4]).read_text()) for gid, g in GROUPS.items()}
    contract = dict(
        schema='v0100-execution-contract/v1', profile='v0.10.0', addendum='swift-01',
        harness_commit=head, harness_tree_clean=not dirty,
        tools={'codeql': sha(T / 'codeql276/codeql/codeql'), 'joern': sha(T / 'joern699/joern-cli/joern')},
        plans={gid: dict(path=g['argv'][4], sha256=sha(REPO / g['argv'][4]), status=plans[gid]['status'],
                         identity=plans[gid]['identity'], fresh_qualification=plans[gid].get('fresh_qualification'))
               for gid, g in GROUPS.items()},
        quiet_gate=dict(min_idle_percent=90.0, window_s=120, sample_every_s=20, max_wait_s=3600),
        execution='serial; one group at a time; deadline per group, process group killed on expiry',
        groups=[dict(id=gid, tool=GROUPS[gid]['tool'], deadline_s=GROUPS[gid]['deadline'], argv=GROUPS[gid]['argv'])
                for gid in ORDER])
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(contract, indent=1) + '\n')


def main():
    if sys.argv[1] == '--contract':
        write_contract(sys.argv[2]); return
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for gid in sys.argv[2:] or ORDER:
        rec = run(gid, out)
        print(gid, rec['exit'], rec['timed_out'], rec['duration_s'], flush=True)


if __name__ == '__main__':
    main()

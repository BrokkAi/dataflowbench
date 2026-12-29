#!/usr/bin/env python3
"""v0.10.1 run driver for the groups in groups.json (every group except the two Swift lanes).

A timed run is serial and waits for a quiet CPU before each group. `--practice` skips the
quiet gate and allows `--jobs N`; its timings are not comparable and it can never write a
contract. Finished groups are skipped, so an interrupted run resumes. A group that failed or timed
out counts as finished and is never retried: its record is a result, and rerunning it until it
passes would bias the timings. Rerun one deliberately, in a new output folder. If the computer sleeps
while a group runs, that group is not recorded and the run stops: closing a laptop's lid
sleeps it even under `caffeinate`.

Usage:
  run_groups.py --tools DIR --out DIR [--practice --jobs N] [GROUP ...]
  run_groups.py --tools DIR --contract PATH [GROUP ...]
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO / "scripts"))
import swift_v2_process as processes  # noqa: E402

RUNNER = REPO / "target/release/dataflowbench"
SCALA = "org/scala-lang/scala-library/2.13.16"
# Pinned by digest: the Scala group is meaningless if this dependency drifts.
SCALA_SHA256 = {
    "scala-library-2.13.16.jar": "1ebb2b6f9e4eb4022497c19b1e1e825019c08514f962aaac197145f88ed730f1",
    "scala-library-2.13.16-sources.jar": "c02edc324e7db59c52115214a6ef36e2d78d0a50dff635eda4dcee5502b1dea5",
    "scala-library-2.13.16.pom": "b25b72ba96eb30934868d86d307298d24d3ac154d362e7a4eeb37ba51ba86853",
}
# The files each tool runs from, with the JDK for the tools that use it. Bifrost reads JAVA_HOME.
INSTALLED = {
    "bifrost": ["{tools}/bifrost0174/extracted/bifrost-v0.17.4-universal-apple-darwin", "{java_home}"],
    "codeql": ["{tools}/codeql/x/codeql", "{tools}/codeql/packs-v0101", "{java_home}"],
    "flowdroid": ["{cache}/flowdroid", "{java_home}"],
    "infer": ["{cache}/infer-osx-arm64-v1.3.0", "{java_home}"],
    "joern": ["{tools}/joern/x/joern-cli", "{java_home}"],
    "opentaint": ["{tools}/opentaint/opentaint-models.tar.gz", "{tools}/opentaint/opentaint-project-analyzer.jar",
                  "{java_home}"],
    "pysa": ["{tools}/pysa/venv"],
    "semgrep": ["{tools}/semgrep/venv"],
}
TOOL_ORDER = ["bifrost", "semgrep", "opentaint", "infer", "flowdroid", "pysa", "joern", "codeql"]
# Everything of ours that a run executes or reads. Contracts and results are outside these paths.
HARNESS = ("src", "scripts", "adapters", "cases", "populations", "Cargo.lock",
           HERE.relative_to(REPO).as_posix(), (HERE.parent / "swift-01/driver").relative_to(REPO).as_posix())
GATE = {"min_idle_percent": 85.0, "window_s": 120, "sample_every_s": 20, "max_wait_s": 3600}
MAX_SLEEP_S = 2.0
PROGRESS_LOCK = threading.Lock()
STOPPING = threading.Event()
LAUNCHING = threading.Event()  # set while the main thread starts a process
ACTIVE_LOCK = threading.Lock()
ACTIVE = set()  # group processes to stop if the driver itself is stopped


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git(*command):
    result = subprocess.run(["git", *command], cwd=REPO, capture_output=True, text=True, check=True)
    return result.stdout.strip()


def harness_trees():
    """Identify the committed harness by content, so a run can be matched with its contract."""
    if dirty := git("status", "--porcelain", "--", *HARNESS):
        raise SystemExit("commit the harness first:\n" + dirty)
    return {path: git("rev-parse", f"HEAD:{path}") for path in HARNESS}


def substitutions(tools):
    home = Path.home()
    return {
        "{tools}": str(tools),
        "{cache}": str(home / ".cache/dataflowbench-tools"),
        "{java_home}": str(home / ".sdkman/candidates/java/21.0.8-tem"),
        "{home}": str(home),
    }


def expand(value, table):
    for name, target in table.items():
        value = value.replace(name, target)
    return value


def load_groups(selected, table):
    groups = {row["id"]: row for row in json.loads((HERE / "groups.json").read_text())}
    unknown = sorted(set(selected) - set(groups))
    if unknown:
        raise SystemExit("unknown groups: " + ", ".join(unknown))
    order = selected or sorted(groups, key=lambda gid: (TOOL_ORDER.index(groups[gid]["tool"]), gid))
    chosen = []
    for gid in order:
        row = dict(groups[gid])
        row["argv"] = [expand(arg, table) for arg in row["argv"]]
        row["env"] = {key: expand(value, table) for key, value in row["env"].items()}
        chosen.append(row)
    return chosen


def check_inputs(groups):
    missing = sorted({arg for g in groups for arg in g["argv"] if arg.startswith("/") and not Path(arg).exists()})
    if missing:
        raise SystemExit("missing inputs:\n" + "\n".join(missing))
    if not RUNNER.is_file():
        raise SystemExit("build the harness first: cargo build --release")


def cpu_idle():
    out = subprocess.run(["top", "-l", "2", "-s", "3", "-n", "0"], capture_output=True, text=True).stdout
    values = re.findall(r"CPU usage:.*?([\d.]+)% idle", out)
    return float(values[-1]) if values else 0.0


def check_stopped(name):
    if STOPPING.is_set():
        raise SystemExit(f"{name}: the driver was stopped, so this group is not recorded")


def quiet_gate():
    start, samples, quiet_since = time.time(), [], None
    while time.time() - start < GATE["max_wait_s"]:
        idle, now = cpu_idle(), time.time()
        samples.append((round(now - start, 1), idle))
        if idle >= GATE["min_idle_percent"]:
            quiet_since = quiet_since or now
            if now - quiet_since >= GATE["window_s"]:
                return {"passed": True, "waited_s": round(now - start, 1), "samples": samples[-8:]}
        else:
            quiet_since = None
        STOPPING.wait(GATE["sample_every_s"])
        check_stopped("quiet gate")
    raise SystemExit(f"the computer was never quiet for {GATE['window_s']} s; last idle samples: {samples[-6:]}")


def remove(path):
    if path.is_dir():
        shutil.rmtree(path)
    elif path.exists():
        path.unlink()


def stage_scala(home):
    source = Path.home() / "Library/Caches/Coursier/v1/https/repo1.maven.org/maven2" / SCALA
    target = home / ".m2/repository" / SCALA
    target.mkdir(parents=True)
    for name, digest in SCALA_SHA256.items():
        if sha256(source / name) != digest:
            raise SystemExit(f"unexpected bytes in {source / name}")
        shutil.copy2(source / name, target / name)


def isolate(group, scratch, tools):
    """Give Bifrost and the CodeQL native suites their own HOME; return the environment."""
    env = dict(group["env"])
    native = group["tool"] == "codeql" and group["id"].endswith("-native")
    if group["tool"] != "bifrost" and not native:
        return env
    root = scratch / group["id"]
    remove(root)
    home = root / "home"
    home.mkdir(parents=True)
    env["HOME"] = str(home)
    if native:
        shutil.copytree(tools / "codeql/packs-v0101", home / ".codeql/packages")
        return env
    for name in ("tmp", "cache"):
        (root / name).mkdir()
    env.update(TMPDIR=str(root / "tmp"), DFB_CACHE_ROOT=str(root / "cache"),
               BIFROST_CACHE_ROOT=str(root / "cache"), BIFROST_OPEN_PACKS_DISABLE="1")
    if group["id"] == "bifrost-scala-kernel":
        stage_scala(home)
    return env


def finished(done, practice, argv):
    """Return a group's earlier record, or None. A record of another kind of run is refused."""
    if not done.exists():
        return None
    record = json.loads(done.read_text())
    if record["practice"] != practice or record["argv"] != argv:
        raise SystemExit(f"{done} is from a different run (practice={record['practice']}); use a new output folder")
    return record


def kill_tree(process):
    """Kill a process and its descendants, including those that started their own session."""
    if process.poll() is not None:
        return
    try:
        os.killpg(process.pid, signal.SIGSTOP)  # so it cannot start more while they are listed
    except ProcessLookupError:  # it ended meanwhile
        return
    table = processes.process_table()
    if process.pid not in table:
        return
    tree = processes.descendants(table, {process.pid: table[process.pid][1]})
    for pid in processes.active(processes.process_table(), tree):
        try:
            os.kill(pid, signal.SIGKILL)
        except ProcessLookupError:
            pass


def stop_active():
    with ACTIVE_LOCK:
        for process in list(ACTIVE):
            kill_tree(process)


def stop_on_signals():
    """Treat a request to stop the driver like Ctrl-C, so its groups are stopped too."""
    def interrupt(number, frame):
        STOPPING.set()
        if not LAUNCHING.is_set():  # execute() stops the process once it has registered it
            raise KeyboardInterrupt
    signal.signal(signal.SIGTERM, interrupt)
    signal.signal(signal.SIGINT, interrupt)


def execute(argv, env, deadline, out):
    start, wall = time.monotonic(), time.time()
    with open(out / "stdout.txt", "wb") as stdout, open(out / "stderr.txt", "wb") as stderr:
        process, launcher = None, threading.current_thread() is threading.main_thread()
        try:
            if launcher:
                LAUNCHING.set()
            with ACTIVE_LOCK:  # a stop comes either before the start or after the registration
                check_stopped(out.name)
                process = subprocess.Popen(argv, cwd=REPO, env=env, stdin=subprocess.DEVNULL, stdout=stdout,
                                           stderr=stderr, start_new_session=True)
                ACTIVE.add(process)
            if launcher:
                LAUNCHING.clear()
            check_stopped(out.name)
            code, timed_out = process.wait(timeout=deadline), False
        except subprocess.TimeoutExpired:
            kill_tree(process)
            code, timed_out = process.wait(), True
        except BaseException:
            if process:
                kill_tree(process)
            raise
        finally:
            ACTIVE.discard(process)
            if launcher:
                LAUNCHING.clear()
    check_stopped(out.name)
    duration = time.monotonic() - start
    slept = time.time() - wall - duration  # the monotonic clock stops while macOS sleeps
    if slept > MAX_SLEEP_S:
        raise SystemExit(f"{out.name}: the computer slept for {slept:.0f} s, so this group is not recorded;"
                         " keep the lid open and run the same command again")
    return code, timed_out, round(duration, 3)


def group_terms(group, args):
    """What the contract fixes for one group, without this host's paths."""
    shorten = lambda value: value.replace(str(args.tools), "{tools}").replace(str(Path.home()), "{home}")
    return {"id": group["id"], "tool": group["tool"], "deadline_s": group["deadline_s"],
            "argv": [shorten(arg) for arg in group["argv"]],
            "env": {key: shorten(value) for key, value in group["env"].items()}}


def installed_files(root):
    """List the files under root and in linked folders, and the links to folders themselves."""
    if root.is_file():
        return [root]
    files, entered = [], set()
    for folder, folders, names in os.walk(root, followlinks=True):
        if (real := os.path.realpath(folder)) in entered:
            folders.clear()
            continue
        entered.add(real)
        # Python rewrites its bytecode caches, so they are not part of the installation.
        folders[:] = sorted(name for name in folders if name != "__pycache__")
        links = [name for name in folders if os.path.islink(os.path.join(folder, name))]
        files += [Path(folder) / name for name in sorted(names + links)]
    return files


def content_id(path):
    """Identify a file by its bytes, and a link by where it points as well."""
    link = f"link:{os.readlink(path)}:" if path.is_symlink() else ""
    return link + ("folder" if path.is_dir() else sha256(path))


def tool_digest(tool, tools):
    return installed_digest(INSTALLED[tool], substitutions(tools))


def installed_digest(names, table):
    """Hash every file of an installation, so a changed one shows."""
    digest = hashlib.sha256()
    for name in names:
        root = Path(expand(name, table)).resolve(strict=True)
        files = installed_files(root)
        with ThreadPoolExecutor(8) as pool:
            for path, content in zip(files, pool.map(content_id, files)):
                digest.update(f"{name}\0{path.relative_to(root)}\0{content}\n".encode())
    return digest.hexdigest()


def run(group, args):
    out = args.out / group["id"]
    done = out / "done.json"
    argv = [str(RUNNER), *group["argv"]]
    if record := finished(done, args.practice, argv):
        return record
    trees = None if args.practice else harness_trees()
    installed = None if args.practice else tool_digest(group["tool"], args.tools)
    remove(out)
    out.mkdir(parents=True)
    env = isolate(group, args.out / ".scratch", args.tools)
    for relative in group["outputs"]:
        remove(REPO / relative)
    gate = {"passed": False, "skipped": "practice run", "waited_s": 0} if args.practice else quiet_gate()
    started = time.time()
    code, timed_out, duration = execute(argv, env, group["deadline_s"], out)
    for relative in group["outputs"]:
        source, target = REPO / relative, out / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.is_dir():
            shutil.copytree(source, target)
        elif source.exists():
            shutil.copy2(source, target)
    report = out / "reports" / f"{group['id']}.json"
    record = {"group": group["id"], "tool": group["tool"], "argv": argv, "env": env,
              "deadline_s": group["deadline_s"], "exit": code, "timed_out": timed_out, "duration_s": duration,
              "started_unix": started, "practice": args.practice, "jobs": args.jobs, "quiet_gate": gate,
              "harness_trees": trees, "harness_binary_sha256": sha256(RUNNER),
              "contract_terms": group_terms(group, args), "tool_digest": installed,
              "report_sha256": sha256(report) if report.exists() else None,
              "loadavg_after": os.getloadavg()}
    done.write_text(json.dumps(record, indent=1) + "\n")
    line = {key: record[key] for key in ("group", "exit", "timed_out", "duration_s")}
    with PROGRESS_LOCK, open(args.out / "progress.jsonl", "a") as stream:
        stream.write(json.dumps(line | {"gate": gate["passed"]}) + "\n")
    return record


def write_contract(path, groups, args):
    trees = harness_trees()
    contract = {
        "schema": "v0101-execution-contract/v1", "profile": "v0.10.1", "harness_commit": git("rev-parse", "HEAD"),
        "harness_trees": trees, "harness_binary_sha256": sha256(RUNNER), "quiet_gate": GATE,
        "tools": {tool: tool_digest(tool, args.tools) for tool in sorted({group["tool"] for group in groups})},
        "execution": "serial; one group at a time; deadline per group, its process tree killed on expiry",
        "groups": [group_terms(group, args) for group in groups],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(contract, indent=1) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tools", type=Path, required=True)
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--out", type=Path)
    target.add_argument("--contract", type=Path)
    parser.add_argument("--practice", action="store_true")
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("groups", nargs="*")
    args = parser.parse_args()
    if args.jobs != 1 and not args.practice:
        parser.error("a timed run is serial; --jobs needs --practice")
    if args.contract and args.practice:
        parser.error("a practice run has no contract")
    args.tools = args.tools.resolve(strict=True)
    groups = load_groups(args.groups, substitutions(args.tools))
    check_inputs(groups)
    if args.contract:
        write_contract(args.contract, groups, args)
        return 0
    stop_on_signals()
    args.out = args.out.resolve()
    args.out.mkdir(parents=True, exist_ok=True)
    failed = False
    with ThreadPoolExecutor(args.jobs) as pool:
        try:
            for record in pool.map(lambda group: run(group, args), groups):
                print(record["group"], record["exit"], record["timed_out"], record["duration_s"], flush=True)
                failed |= record["exit"] != 0 or record["timed_out"]
        except BaseException:
            STOPPING.set()
            pool.shutdown(wait=False, cancel_futures=True)
            stop_active()
            raise
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())

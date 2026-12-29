#!/usr/bin/env python3
"""Build v0.10.1's cold latency corpus from the timed run (Amendment A41, docs/latency-tier.md).

`--run-root` is `execution-state/v0101/timed-01`, either where the run left it or as restored by
`v0101_run_evidence.py verify --restore`. A timing is used only if its raw report is, byte for byte,
the one the v0.10.1 freeze binds, and only if the Mac was on mains power while the case ran.
"""
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
RELEASE = "v0.10.1"
FREEZE = f"reports/releases/{RELEASE}/freeze.json"
INTERVALS = f"reports/releases/{RELEASE}/latency-01/battery-intervals.json"
EXCLUSIONS = f"reports/releases/{RELEASE}/latency-01/exclusions.json"
CORPUS = "docs/src/data/archive/v0-10-1-latency-evidence.json"
CAPTURE = PurePosixPath(f"reports/releases/{RELEASE}/publication-v1/capture/raw")
MARGIN_S = 5
TIMED_CASES = 3725  # what the complete run recorded; fewer means a partial run root


def freeze_path() -> Path:
    """The release's freeze: `reports/freeze.json` until a later release archives it."""
    archived = ROOT / FREEZE
    return archived if archived.is_file() else ROOT / "reports/freeze.json"


def on_battery(timing: dict, ended: int, intervals: list) -> bool:
    """Whether the case's window, widened by the margin, meets a battery interval."""
    started = ended - sum(phase["wall_ms"] for phase in timing["phases"]) / 1000
    return any(low < ended + MARGIN_S and high > started - MARGIN_S for low, high in intervals)


def read(run_root: Path) -> tuple[dict, dict, bytes, dict]:
    """The bound timings with their hit flag, the environments, and the freeze."""
    manifest_bytes = freeze_path().read_bytes()
    manifest = json.loads(manifest_bytes)
    if manifest["benchmark"]["release"] != RELEASE:
        raise SystemExit(f"the freeze is for {manifest['benchmark']['release']}, not {RELEASE}")
    intervals = json.loads((ROOT / INTERVALS).read_text())["intervals_unix_seconds"]
    folders = {}
    for folder in run_root.glob("*/reports/raw/*"):
        if folder.name in folders:
            raise SystemExit(f"two groups wrote {folder.name}")
        folders[folder.name] = folder
    timings, environments = {}, {}
    for entry in manifest["reports"]:
        for evidence in entry["raw_evidence"]:
            raw = PurePosixPath(evidence["path"])
            source = folders.get(raw.parent.name)
            if raw.parent.parent != CAPTURE or source is None:
                continue
            sidecar = source / f"{evidence['case_id']}-timing.json"
            if not sidecar.is_file():
                continue
            if hashlib.sha256((source / raw.name).read_bytes()).hexdigest() != evidence["sha256"]:
                raise SystemExit(f"{raw}: the run's raw report is not the one the freeze binds")
            timing = json.loads(sidecar.read_text())
            hit = on_battery(timing, int(sidecar.stat().st_mtime), intervals)
            timings[str(raw.parent / sidecar.name)] = (timing, hit)
            environments[str(raw.parent)] = json.loads((source / "run-environment.json").read_text())
    if len(timings) != TIMED_CASES:
        raise SystemExit(f"{run_root} has {len(timings)} of the run's {TIMED_CASES} timings")
    return timings, environments, manifest_bytes, manifest


def exclude(timings: dict) -> dict:
    """Per folder: the affected cases, or every case where more than half were affected."""
    folders = defaultdict(list)
    for path, (_, hit) in timings.items():
        folders[str(PurePosixPath(path).parent)].append((path, hit))
    excluded = {}
    for folder, cases in sorted(folders.items()):
        hits = [path for path, hit in cases if hit]
        if not hits:
            continue
        whole = 2 * len(hits) > len(cases)
        excluded[folder] = {
            "timed": len(cases),
            "affected": len(hits),
            "excluded": sorted(path for path, _ in cases) if whole else sorted(hits),
        }
    return excluded


def write(path: str, value: dict) -> None:
    (ROOT / path).write_text(json.dumps(value, indent=2) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-root", type=Path, required=True)
    timings, environments, manifest_bytes, manifest = read(parser.parse_args().run_root)
    excluded = exclude(timings)
    dropped = {path for entry in excluded.values() for path in entry["excluded"]}
    kept = {path: timing for path, (timing, _) in sorted(timings.items()) if path not in dropped}
    folders = {str(PurePosixPath(path).parent) for path in kept}
    write(EXCLUSIONS, {"rule": "Amendment A41", "margin_s": MARGIN_S, "folders": excluded})
    write(CORPUS, {
        "schema_version": 1,
        "evidence_ref": manifest["benchmark"]["revision"],
        "release": RELEASE,
        "benchmark_revision": manifest["benchmark"]["revision"],
        "manifest_sha256": hashlib.sha256(manifest_bytes).hexdigest(),
        "timings": kept,
        "environments": {folder: environments[folder] for folder in sorted(folders)},
        "excluded": {folder: {"timed": entry["timed"], "excluded": len(entry["excluded"])}
                     for folder, entry in excluded.items()},
    })
    print(f"{len(kept)} timings kept, {len(dropped)} excluded in {len(excluded)} folders")


if __name__ == "__main__":
    main()

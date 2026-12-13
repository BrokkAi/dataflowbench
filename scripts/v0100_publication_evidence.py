#!/usr/bin/env python3
"""Prepare, restore and verify the v0.10.0 publication inputs.

The v0.10.0 freeze binds one normalized report per adapter, plus the raw output each row cites.
`prepare` runs once on the machine that holds the raw output. It writes the publication reports and
packs the raw output into a committed bundle. `hydrate` restores that bundle in any checkout, and
`verify` proves that every publication report is its run report with only the changes `project`
makes, and that all raw output matches the digests recorded when the analyzers ran.

No analyzer runs here, and no outcome, diagnostic or identity is changed.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import shutil
import tempfile
from pathlib import Path

import evidence_bundle
from joern_normal_reports_v0100_capability import configuration_hash

EXECUTION = "reports/releases/v0.10.0/execution-01"
SCOPE = "reports/releases/v0.10.0/publication-v1"
CAPTURE = f"{SCOPE}/capture"
BUNDLE = "evidence-delivery/v0.10.0-publication-01/detail"
JOERN_PLAN = "adapters/joern/swift-common-v2/plan-v0100-02/execution-plan-qualified.json"
# Later layers replace a group's report from an earlier one. Each names the prefix of its host
# manifest keys and the worktree directory those keys are relative to.
LAYERS = {
    "": ("run-01/{group}/", "v0100-new-pins/execution-state/v0100"),
    "flowdroid-gap-01/": ("flowdroid-gap-01/{group}/", "flowdroid-gap-entry/execution-state/v0100"),
    "closure-entry-01/": ("closure-entry-01/{group}/", "closure-entry-01/execution-state/v0100"),
    "swift-01/": ("", "xast-import-216d61"),
    "bifrost-0160-01/": ("bifrost-0160-01/{group}/", "bifrost-0160-run/execution-state/v0100"),
}
CASE_ROOTS = ("cases", "populations/swift-opaque-v3", "populations/precision-gaps-v1")
JOERN_EXECUTION_FIELDS = ("scored_activation", "aggregate_resource_qualification")
EXPECTED_REPORTS = 92


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(message)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def encode(value) -> bytes:
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def selection(root: Path) -> dict[str, str]:
    """Return the layer whose report is final for each execution group."""
    chosen = {}
    for layer in LAYERS:
        for report in sorted((root / EXECUTION / layer / "groups").glob("*/report.json")):
            chosen[report.parent.name] = layer
    return chosen


def case_tiers(root: Path) -> dict[str, str]:
    tiers = {}
    for case_root in CASE_ROOTS:
        for path in (root / case_root).rglob("case.json"):
            case = load(path)
            controlled = case["model_profile"] == "benchmark-controlled"
            tiers[case["id"]] = case["score_tier"] if controlled else "native"
    return tiers


def captured(path: str) -> str:
    """Return where the bundle keeps a host file that was recorded under `reports/raw/`."""
    require(path.startswith("reports/raw/"), f"unexpected raw path {path}")
    return f"{CAPTURE}/{path.removeprefix('reports/')}"


def project(report: dict, joern_hash: str) -> dict:
    """Return the publication form of a run report.

    Every row's raw path moves into the capture directory. The Joern Swift reports also lose their
    execution-only fields and gain the configuration hash the report schema needs.
    """
    result = dict(report)
    if "scored_activation" in report:
        require("configuration_hash" not in report, "the Joern run report already has a configuration hash")
        result = {key: value for key, value in report.items() if key not in JOERN_EXECUTION_FIELDS}
        result["configuration_hash"] = joern_hash
    result["results"] = [
        {key: captured(value) if key == "raw_output" else value
         for key, value in row.items() if key != "raw_sha256"}
        for row in report["results"]
    ]
    return result


def sources(root: Path, read_partition) -> list[dict]:
    """List each publication report's name, run report, and the host location of its raw output.

    Most groups have one committed report. A Swift group's committed report only lists its per-tier
    partition reports, which exist on the host and in the bundle; `read_partition` returns their bytes.
    """
    tiers, listed = case_tiers(root), []
    for group, layer in sorted(selection(root).items()):
        path = f"{EXECUTION}/{layer}groups/{group}/report.json"
        combined = load(root / path)
        entry = {"layer": layer, "group": group}
        if "partitions" not in combined:
            listed.append({**entry, "name": group, "source": path, "data": (root / path).read_bytes()})
            continue
        seen = []
        for partition in combined["partitions"]:
            data = read_partition(partition)
            rows = [row["case_id"] for row in json.loads(data)["results"]]
            partition_tiers = {tiers[case_id] for case_id in rows}
            require(len(partition_tiers) == 1, f"{partition} mixes tiers {sorted(partition_tiers)}")
            name = f"{group.split('-')[0]}-swift-{partition_tiers.pop()}"
            listed.append({**entry, "name": name, "source": partition, "data": data})
            seen += rows
        require(sorted(seen) == sorted(row["case_id"] for row in combined["results"]),
                f"{group} partitions do not cover the combined report")
    names = [item["name"] for item in listed]
    require(len(set(names)) == len(names) == EXPECTED_REPORTS, f"expected {EXPECTED_REPORTS} distinct reports")
    return listed


def host_pins(root: Path) -> dict[str, dict[str, str]]:
    return {layer: load(root / EXECUTION / layer / "host-evidence-manifest.json")["files"] for layer in LAYERS}


def raw_files(item: dict, pins: dict) -> list[tuple[str, str, str | None]]:
    """Return (recorded path, host manifest key, digest recorded at run time) for a report's raw output."""
    prefix = LAYERS[item["layer"]][0].format(group=item["group"])
    files = []
    for row in json.loads(item["data"])["results"]:
        key = prefix + row["raw_output"]
        files.append((row["raw_output"], key, pins[item["layer"]].get(key) or row.get("raw_sha256")))
    return files


def bundled_digests(root: Path) -> dict[str, str]:
    """Return the digest of every bundled file, from the inventory the bundle index pins."""
    index = load(root / BUNDLE / "bundle.json")["manifest"]
    inventory = (root / BUNDLE / index["path"]).read_bytes()
    require(sha256(inventory) == index["sha256"], "the bundle inventory does not match its index")
    records = map(json.loads, gzip.decompress(inventory).splitlines())
    return {record["path"]: record["sha256"] for record in records}


def expected_manifest(listed: list[dict], published: dict[str, bytes], root: Path) -> dict:
    return {
        "schema": "dataflowbench-v0.10.0-publication-evidence/v1",
        "bundle": {"path": BUNDLE, "index_sha256": sha256((root / BUNDLE / "bundle.json").read_bytes())},
        "reports": [{"path": f"{SCOPE}/normal/{item['name']}.json", "sha256": sha256(published[item["name"]]),
                     "source": item["source"], "source_sha256": sha256(item["data"])} for item in listed],
    }


def prepare(root: Path, worktrees: Path) -> None:
    """Write the publication reports and the raw output bundle from the run hosts' files."""
    swift_host = worktrees / LAYERS["swift-01/"][1]
    listed = sources(root, lambda path: (swift_host / path).read_bytes())
    pins, joern_hash = host_pins(root), configuration_hash(root, load(root / JOERN_PLAN))
    for target in (root / CAPTURE, root / SCOPE / "normal", root / BUNDLE):
        require(not target.exists(), f"{target} already exists")
    copies = {}
    for item in listed:
        host = worktrees / LAYERS[item["layer"]][1]
        for recorded, key, pin in raw_files(item, pins):
            data = (host / key).read_bytes()
            require(pin in (None, sha256(data)), f"{host / key} changed since the run")
            require(copies.setdefault(captured(recorded), data) == data, f"two versions of {recorded}")
        if item["source"].startswith("reports/raw/"):
            copies[captured(item["source"])] = item["data"]
    for path, data in copies.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_bytes(data)
    evidence_bundle.pack(root, CAPTURE, root / BUNDLE, 40 * evidence_bundle.BLOCK)
    published = {item["name"]: encode(project(json.loads(item["data"]), joern_hash)) for item in listed}
    (root / SCOPE / "normal").mkdir(parents=True)
    for name, data in published.items():
        (root / SCOPE / "normal" / f"{name}.json").write_bytes(data)
    (root / SCOPE / "manifest.json").write_bytes(encode(expected_manifest(listed, published, root)))


def hydrate(root: Path, bundle: Path) -> None:
    """Restore the raw output from the bundle, replacing any earlier restore."""
    with tempfile.TemporaryDirectory(dir=root / SCOPE, prefix=".restore-") as directory:
        restored = Path(directory) / "bundle"
        evidence_bundle.check(bundle, restored)
        shutil.rmtree(root / CAPTURE, ignore_errors=True)
        (restored / CAPTURE).rename(root / CAPTURE)


def verify(root: Path) -> dict:
    """Check the publication reports and restored raw output against the committed run evidence."""
    pins, joern_hash = host_pins(root), configuration_hash(root, load(root / JOERN_PLAN))
    listed = sources(root, lambda path: (root / captured(path)).read_bytes())
    published = {item["name"]: encode(project(json.loads(item["data"]), joern_hash)) for item in listed}
    on_disk = {path.stem: path.read_bytes() for path in (root / SCOPE / "normal").iterdir()}
    require(on_disk == published, "publication reports differ from the run reports")
    require(load(root / SCOPE / "manifest.json") == expected_manifest(listed, published, root),
            "the publication manifest is out of date")
    bound, rows, unpinned = set(), 0, 0
    for item in listed:
        if item["source"].startswith("reports/raw/"):
            require(pins[item["layer"]][item["source"]] == sha256(item["data"]), f"{item['source']} changed since the run")
            bound.add(captured(item["source"]))
        for recorded, _, pin in raw_files(item, pins):
            digest = sha256((root / captured(recorded)).read_bytes())
            require(pin in (None, digest), f"{recorded} changed since the run")
            bound.add(captured(recorded))
            rows, unpinned = rows + 1, unpinned + (pin is None)
    present = {path.relative_to(root).as_posix(): sha256(path.read_bytes())
               for path in (root / CAPTURE).rglob("*") if path.is_file()}
    require(present == bundled_digests(root), "restored files differ from the bundle")
    require(present.keys() == bound, f"restored files differ from the cited ones: {sorted(present.keys() ^ bound)[:3]}")
    return {"reports": len(listed), "rows": rows, "raw_files": len(bound), "rows_without_run_digest": unpinned}


def stage_site(root: Path, output: Path) -> None:
    """Copy the raw output into the static site, replacing any earlier copy."""
    shutil.rmtree(output, ignore_errors=True)
    shutil.copytree(root / CAPTURE / "raw", output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("prepare", "hydrate", "verify", "stage-site"))
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--worktrees", type=Path, help="prepare only: directory holding the run worktrees")
    parser.add_argument("--bundle", type=Path, help="hydrate only: read the bundle from another checkout")
    parser.add_argument("--output", type=Path, help="stage-site only: directory to write")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.command == "prepare":
        require(args.worktrees is not None, "prepare needs --worktrees")
        prepare(root, args.worktrees.resolve())
    elif args.command == "hydrate":
        hydrate(root, args.bundle or root / BUNDLE)
    print(json.dumps(verify(root)))
    if args.command == "stage-site":
        require(args.output is not None, "stage-site needs --output")
        stage_site(root, args.output)


if __name__ == "__main__":
    main()

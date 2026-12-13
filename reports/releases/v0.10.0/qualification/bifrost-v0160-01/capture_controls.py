#!/usr/bin/env python3
"""Capture the 44 frozen Bifrost controls on the v0.10.0 Bifrost 0.16.0 pin.

The control engine, scripts/qualify-bifrost-v013.py, runs unmodified. As in the 0.15.1
wrapper, only the identity constants and the open-packs setting are replaced. The engine
requires report schema 5, so its own strict verdict is "failed" for every release since
0.15.1 (schema 6). check_controls.py gives the verdict for this capture.

Usage: capture_controls.py --output /abs/path/to/controls-attempt-NN
"""
import argparse
import hashlib
import importlib.util
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
ENGINE = ROOT / "scripts/qualify-bifrost-v013.py"
ENGINE_SHA256 = "e6ac256769b2f01a3bed30ddcb2b7f15d00fa090fb0cc6dee66414854cf67582"
RECEIPT = ROOT / "reports/releases/v0.10.0/acquisition/bifrost-v0160-01/acquisition-receipt.json"
BIFROST = Path(
    "/Users/dave/Workspace/BrokkAi/dataflowbench/.claude/worktrees/v0100-new-pins/execution-state/v0100/tools/"
    "bifrost0160/extracted/bifrost-v0.16.0-universal-apple-darwin/bifrost"
)
VERSION = "0.16.0"
BUILD_IDENTITY = "e9c1103f2e2af93cd645de4d832b74bd80131016"
BINARY_SHA256 = "f1785a17215e4f7cbe8196f9ce916d48db0e765fc603545822e5f80189a10d4c"
TAG_COMMIT = "6a26189b2396b40fffc401dc121d86f690289fb3"
OPEN_PACKS = "BIFROST_OPEN_PACKS_DISABLE"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_engine():
    if sha256(ENGINE) != ENGINE_SHA256:
        raise SystemExit("frozen control engine changed")
    spec = importlib.util.spec_from_file_location("bifrost_v0160_controls", ENGINE)
    engine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)
    engine.EXPECTED_VERSION = VERSION
    engine.EXPECTED_BUILD_IDENTITY = BUILD_IDENTITY
    engine.EXPECTED_BINARY_SHA256 = BINARY_SHA256
    engine.PUBLIC_TAG_COMMIT = TAG_COMMIT
    base_environment = engine._environment
    engine._environment = lambda **kwargs: {**base_environment(**kwargs), OPEN_PACKS: "1"}
    engine.ENVIRONMENT_ALLOWLIST = (*engine.ENVIRONMENT_ALLOWLIST, OPEN_PACKS)
    return engine


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    receipt_text = RECEIPT.read_text(encoding="utf-8")
    for pinned in (BUILD_IDENTITY, BINARY_SHA256, TAG_COMMIT):
        if pinned not in receipt_text:
            raise SystemExit(f"acquisition receipt does not record {pinned}")
    engine = load_engine()
    strict_exit = engine.capture(BIFROST, output, root=ROOT)
    context = {
        "schema": "v0100-bifrost-v0160-capture-context/v1",
        "tool": {"path": str(BIFROST), "version": VERSION, "build_identity": BUILD_IDENTITY,
                 "sha256": BINARY_SHA256, "public_tag_commit": TAG_COMMIT},
        "acquisition_receipt": {"path": str(RECEIPT.relative_to(ROOT)), "sha256": sha256(RECEIPT)},
        "capture_implementation_sha256": sha256(__file__),
        "engine": {"path": str(ENGINE.relative_to(ROOT)), "sha256": ENGINE_SHA256},
        "environment": {OPEN_PACKS: "1"},
        "strict_engine_exit_code": strict_exit,
    }
    (output / "capture-context.json").write_text(json.dumps(context, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    shutil.rmtree(output / "cache", ignore_errors=True)  # analyzer cache databases are not evidence
    engine._write_artifact_hashes(output)
    print(json.dumps({"output": str(output), "strict_engine_exit_code": strict_exit}))


if __name__ == "__main__":
    main()

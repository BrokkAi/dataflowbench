#!/usr/bin/env python3
"""Show what Amendment A40's declarations change on Joern, Semgrep CE and OpenTaint.

Every cell the amendment decides runs twice on the pinned tool: with the
declaration and without it. For a promoted template the first arm is the
committed artifact and the second is that artifact with the A40 text cut out.
For a template that stays declined, the first arm adds the best declaration
found and the second is the committed artifact.

    python3 -B scripts/probe-modeling-declarations-a40.py <new-output-dir> \\
        --joern <joern> --semgrep <semgrep> \\
        --opentaint-jar <jar> --opentaint-models <tar.gz>

`javac` and `java` come from PATH. The probe counts findings and scores nothing;
the `run-<tool>-modeling` commands do that. The committed copy of the summary it
writes is `adapters/evidence/a40-modeling-declarations.json`.
"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tarfile
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGUAGES = ("java", "javascript", "python")
VERSIONS = {"joern": "4.0.720", "semgrep": "1.190.0"}
OPENTAINT_DIGESTS = {
    "jar": "8dcd5bf3e341322e8d0fc5c866d61c832a1eee054dcb0a9c27c7966a00f3dc21",
    "models": "9761d0320a017b34a839d33c41d0439fdd4b64a175ef4ce6594bff3d2c1e469c",
}
FRONTENDS = {"java": "JAVASRC", "javascript": "JSSRC", "python": "PYTHONSRC"}
# Joern declarations tried for the templates that stay declined.
JAVA = "dataflowbench.taint"
STRING = "java.lang.String"
JOERN_DECLINED = {
    "opaque-propagator": ("carry", "1->-1"),
    "propagator-position": ("select", "2->-1"),
    "summary-field": ("deposit", "1->2"),
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cut(text: str, start: str, end: str | None) -> str:
    """Remove the one block that opens with `start` and stops before `end`."""
    if text.count(start) != 1:
        raise SystemExit(f"expected one {start!r}")
    first = text.index(start)
    last = len(text) if end is None else text.index(end, first)
    return text[:first] + text[last:]


def run(argv, cwd, env=None) -> subprocess.CompletedProcess:
    done = subprocess.run(
        [str(part) for part in argv], cwd=cwd, env=env, capture_output=True, text=True, timeout=600
    )
    if done.returncode != 0:
        raise RuntimeError(f"{argv[0]} exited {done.returncode}: {done.stderr[-2000:]}")
    return done


def sources(case: Path, into: Path) -> None:
    into.mkdir(parents=True)
    for file in case.iterdir():
        if file.suffix != ".json":
            shutil.copy(file, into)


def joern_cell(tool, language, case, artifact, work, raw) -> int:
    sources(case, work / "source")
    declarations = work / "declared.semantics"
    declarations.write_text(artifact)
    run(
        [tool, "--script", ROOT / "adapters/joern/queries/modeling-a40.sc"]
        + [
            part
            for name, value in {
                "inputPath": work / "source",
                "language": FRONTENDS[language],
                "sourceName": "dfb_source",
                "sinkName": "dfb_sink",
                "sourceKind": "call-return",
                "semanticsPath": declarations,
                "outputPath": raw,
            }.items()
            for part in ("--param", f"{name}={value}")
        ],
        work,
    )
    document = json.loads(raw.read_text())
    if document["state"] != "analyzed":
        raise RuntimeError(f"{raw}: {document.get('diagnostic')}")
    return document["flow_count"]


def semgrep_cell(tool, _language, case, artifact, work, raw) -> int:
    sources(case, work / "source")
    rule = work / "rule.yaml"
    rule.write_text(artifact)
    env = dict(os.environ, PATH=f"{Path(tool).parent}:{os.environ['PATH']}")
    argv = [tool, "scan", "--oss-only", "--metrics=off", "--disable-version-check"]
    argv += ["--no-git-ignore", "--json", "--config", rule, work / "source"]
    raw.write_text(run(argv, work, env).stdout)
    document = json.loads(raw.read_text())
    if document["errors"] or document["version"] != VERSIONS["semgrep"]:
        raise RuntimeError(f"{raw}: {document['version']} {document['errors']}")
    return len(document["results"])


def opentaint_cell(tool, _language, case, artifact, work, raw) -> int:
    jar, models = tool
    source, classes, out = work / "source", work / "classes", work / "out"
    package = source / "dataflowbench/taint"
    sources(case, package)
    classes.mkdir()
    out.mkdir()
    run(["javac", "-nowarn", "-d", classes, *package.glob("*.java")], work)
    rule, project, load = work / "rule.yaml", work / "project.yaml", work / "load.json"
    rule.write_text(artifact)
    project.write_text(
        f"javaProjects:\n  - sourceRoot: {source}\n    modules:\n"
        f"      - moduleSourceRoot: {source}\n        packages:\n"
        f"          - dataflowbench.taint\n        moduleClasses:\n          - {classes}\n"
    )
    argv = ["java", "-jar", jar, f"--project={project}", "--project-kind=unknown"]
    argv += ["--debug-run-analysis-on-selected-entry-points=*", f"--semgrep-rule-set={rule}"]
    argv += [f"--semgrep-rule-load-report={load}", f"--output-dir={out}"]
    for part in ("accumulated-fields.yaml", "config"):
        argv.append(f"--passthrough-approximations={models}/java/{part}")
    for part in ("core", "stdlib", "kotlin"):
        path = f"{models}/java/dataflow/{part}/build/classes/java/main"
        argv.append(f"--java-dataflow-approximations={path}")
    run(argv, work)
    shutil.copy(out / "report-ifds.sarif", raw)
    return sum(len(r.get("results", [])) for r in json.loads(raw.read_text())["runs"])


def joern_extra(language: str, template: str) -> tuple:
    """The declaration a declined Joern template was tried with.

    A JavaScript name depends on the fixture, so it is `None` here.
    """
    member, mapping = JOERN_DECLINED[template]
    bodies = {"carry": "Opaque", "select": "Opaque", "deposit": "Bridge"}
    if language == "python":
        name = f"{bodies[member].lower()}.py:<module>.{member}"
    elif language == "java":
        signature = {
            "carry": f"{STRING}({STRING})",
            "select": f"{STRING}({STRING},{STRING})",
            "deposit": f"void({STRING},{JAVA}.Box)",
        }[member]
        name = f"{JAVA}.{bodies[member]}.{member}:{signature}"
    else:
        name = None
    return name, mapping


def javascript_name(case: Path, member: str) -> str:
    """The structural type jssrc2cpg gives an object-literal member, unspaced."""
    parameters = {}
    for file in sorted(case.glob("*.js")):
        for line in file.read_text().splitlines():
            head = line.strip()
            for known in ("carry", "block", "select", "deposit"):
                if head.startswith(f"{known}: function"):
                    inside = head[head.index("(") + 1 : head.index(")")]
                    parameters[known] = ",".join(f"{p.strip()}:ANY" for p in inside.split(","))
    fields = ";".join(f"{name}:({args})=>ANY" for name, args in parameters.items())
    return "{" + fields + ";}:" + member


def plan() -> list:
    """(tool, language, template, promoted, {arm: artifact text or per-case function})."""
    cells = []
    for language in LANGUAGES:
        semantics = (ROOT / f"adapters/joern/semantics/a40/model-{language}.semantics").read_text()
        earlier = cut(semantics, "# --- Summaries, template 7", None)
        cells.append(
            ("joern", language, "summary-through", True, {"declared": semantics, "absent": earlier})
        )
        for template in JOERN_DECLINED:

            def declared(case, language=language, template=template, base=semantics):
                name, mapping = joern_extra(language, template)
                name = name or javascript_name(case, JOERN_DECLINED[template][0])
                return f'{base}"{name}" {mapping}\n'

            cells.append(
                ("joern", language, template, False, {"declared": declared, "absent": semantics})
            )
        rule = (ROOT / f"adapters/semgrep/rules/a40/model-{language}.yaml").read_text()
        bare = cut(rule, "    # Amendment A40. `to:`", "    pattern-sinks:")
        for template in ("opaque-propagator", "propagator-position", "summary-through"):
            cells.append(
                ("semgrep", language, template, True, {"declared": rule, "absent": bare})
            )
        call = "deposit($V, $H)" if language == "python" else "Bridge.deposit($V, $H)"
        arms = {"absent": rule}
        for arm, target in (("declared-object", "$H"), ("declared-field", "$H.payload")):
            extra = f"      - pattern: {call}\n        from: $V\n        to: {target}\n"
            arms[arm] = rule.replace("    pattern-sinks:\n", extra + "    pattern-sinks:\n", 1)
        cells.append(("semgrep", language, "summary-field", False, arms))
    rule = (ROOT / "adapters/opentaint/rules/a40/model-java.yaml").read_text()
    bare = cut(rule, "      # Templates 9 and 10", "    pattern-propagators:")
    for template in ("entrypoint-parameter", "entrypoint-selectivity"):
        cells.append(("opentaint", "java", template, True, {"declared": rule, "absent": bare}))
    return cells


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--joern", type=Path, required=True)
    parser.add_argument("--semgrep", type=Path, required=True)
    parser.add_argument("--opentaint-jar", type=Path, required=True)
    parser.add_argument("--opentaint-models", type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True)
    for key, path in (("jar", args.opentaint_jar), ("models", args.opentaint_models)):
        if digest(path) != OPENTAINT_DIGESTS[key]:
            raise SystemExit(f"{path} is not the pinned OpenTaint 0.5.0 {key}")

    with tempfile.TemporaryDirectory() as scratch:
        version = run([args.joern.resolve(), "--version"], scratch).stdout
        if VERSIONS["joern"] not in version:
            raise SystemExit(f"expected Joern {VERSIONS['joern']}, found {version!r}")
        models = Path(scratch) / "models"
        with tarfile.open(args.opentaint_models) as archive:
            archive.extractall(models, filter="data")
        tools = {
            "joern": (joern_cell, args.joern.resolve()),
            # Not resolved: a virtual environment's entry point is the path itself.
            "semgrep": (semgrep_cell, args.semgrep.absolute()),
            "opentaint": (opentaint_cell, (args.opentaint_jar.resolve(), models)),
        }

        def one(job):
            tool, language, template, _promoted, arm, artifact, polarity = job
            name = f"{tool}-{language}-{template}-{arm}-{polarity}"
            case = ROOT / f"cases/taint/{language}/model-{template}-{polarity}"
            work, raw = Path(scratch) / name, output / f"{name}.json"
            work.mkdir()
            text = artifact(case) if callable(artifact) else artifact
            cell, binary = tools[tool]
            return cell(binary, language, case, text, work, raw), digest(raw)

        jobs = [
            (tool, language, template, promoted, arm, artifact, polarity)
            for tool, language, template, promoted, arms in plan()
            for arm, artifact in arms.items()
            for polarity in ("positive", "negative")
        ]
        with ThreadPoolExecutor(4) as pool:
            results = list(pool.map(one, jobs))

    rows = {}
    for job, (findings, sha) in zip(jobs, results):
        tool, language, template, promoted, arm, _artifact, polarity = job
        row = rows.setdefault(
            f"{tool} {language} {template}",
            {"decision": "scored" if promoted else "declined", "findings": {}, "raw_sha256": {}},
        )
        row["findings"].setdefault(arm, {})[polarity] = findings
        row["raw_sha256"].setdefault(arm, {})[polarity] = sha

    # The amendment's own claims, so that a re-pin that changes one is noticed.
    problems = []
    for name, row in rows.items():
        separated = [
            arm
            for arm, cells in row["findings"].items()
            if cells["positive"] > 0 and cells["negative"] == 0
        ]
        # A declined pair may separate without the declaration: that credits nothing to it.
        if row["decision"] == "scored":
            holds = separated == ["declared"]
        else:
            holds = all(arm == "absent" for arm in separated)
        if not holds:
            problems.append(f"{name}: separated by {separated}, but {row['decision']}")
    summary = {
        "schema": "dataflowbench-modeling-declaration-probe-v1",
        "amendment": "A40",
        "tools": {**VERSIONS, "opentaint": OPENTAINT_DIGESTS},
        "pairs": rows,
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    for name, row in rows.items():
        print(name, row["decision"], row["findings"])
    if problems:
        raise SystemExit("\n".join(problems))


if __name__ == "__main__":
    main()

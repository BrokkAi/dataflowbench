#!/usr/bin/env python3
"""Import, check and score the xAST external population.

xAST (https://github.com/alipay/ant-application-security-testing-benchmark,
Apache-2.0) is vendored byte for byte under populations/xast-v1/<language>/cases
and described by populations/xast-v1/<language>/manifest.json. It is a separate
population from the DataFlowBench kernel; see docs/xast-population.md.

  import  copy the pinned upstream tree for a language and write its manifest
  check   rebuild the manifest from the vendored bytes, compare it with the
          committed manifest and print case counts per class and per category
  score   turn per-case analyzer outcomes into per-scene and per-class results

Only the standard library is used. Run with `python3 -B scripts/xast.py ...`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

POPULATION = "xast-v1"
REPOSITORY = "https://github.com/alipay/ant-application-security-testing-benchmark"
COMMIT = "d825758202b89066f48f4ff87d4d3539b944f513"
COMMIT_DATE = "2026-05-21"
LICENSE = "Apache-2.0"

# Upstream tree imported for each language. Only Go is imported so far; the
# other xAST languages share the layout and follow by adding an extractor.
UPSTREAM_ROOTS = {"go": "sast-go/cases"}

POPULATION_DIR = Path("populations") / POPULATION
CASE_DIR_RE = re.compile(r"^(?P<stem>.+)_(?P<number>\d+)_(?P<suffix>[TF])$")
CJK_RE = re.compile(r"[　-〿㐀-鿿＀-￯]")
HEADER_FIELDS = ("real case", "evaluation item", "scene introduction", "level", "bind_url")
OUTCOMES = ("reached", "not-reached", "unsupported", "inconclusive", "runner-error")


class ImportError_(Exception):
    """A fact about the upstream tree that the importer refuses to guess."""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def dump_json(value) -> str:
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


# --------------------------------------------------------------------------
# Translation


@dataclass(frozen=True)
class Glossary:
    segments: dict
    scenes: dict

    @classmethod
    def load(cls, root: Path) -> "Glossary":
        data = load_json(root / POPULATION_DIR / "translations.json")
        return cls(data["evaluation_item_segments"], data["scene_introductions"])

    def evaluation_item(self, text: str) -> str:
        parts = [part.strip() for part in text.split("->")]
        return " -> ".join(self._segment(part) for part in parts)

    def scene_introduction(self, text: str) -> str:
        text = text.strip()
        if not CJK_RE.search(text):
            return text
        if text in self.scenes:
            return self.scenes[text]
        # Upstream numbers repeated scene labels: `结构体2`, `跨package3`.
        numbered = re.fullmatch(r"(?P<base>.*?\D)(?P<number>\d+)", text)
        if numbered and numbered.group("base") in self.scenes:
            return f"{self.scenes[numbered.group('base')]} {numbered.group('number')}"
        raise ImportError_(f"untranslated scene introduction: {text!r}")

    def _segment(self, part: str) -> str:
        if not CJK_RE.search(part):
            return part
        if part not in self.segments:
            raise ImportError_(f"untranslated evaluation-item segment: {part!r}")
        return self.segments[part]


# --------------------------------------------------------------------------
# Scene expressions
#
# Upstream scenes are boolean expressions over case files, for example
# `(a_001_T/x.go || a_001_T/y.go) && !(a_002_F/x.go || a_002_F/y.go)`. An atom is
# true when the analyzer reports a flow in that file. DataFlowBench reports per
# case, so every atom resolves to the case directory that holds the file.


TOKEN_RE = re.compile(r"\s*(?:(?P<op>&&|\|\||!|\(|\))|(?P<atom>[A-Za-z0-9_./-]+))")


def tokenize(expression: str) -> list[tuple[str, str]]:
    """Split a scene expression into operator and atom tokens."""
    tokens, position = [], 0
    expression = expression.strip()
    while position < len(expression):
        match = TOKEN_RE.match(expression, position)
        if not match or match.end() == position:
            raise ImportError_(f"cannot parse scene expression {expression!r} at {position}")
        if match.group("op"):
            tokens.append(("op", match.group("op")))
        else:
            tokens.append(("atom", match.group("atom")))
        position = match.end()
        while position < len(expression) and expression[position].isspace():
            position += 1
    return tokens


def parse_expression(expression: str):
    """Parse into nested tuples: ("atom", name) | ("not", x) | ("and"|"or", a, b)."""
    tokens = tokenize(expression)
    index = 0

    def peek():
        return tokens[index] if index < len(tokens) else None

    def take(expected=None):
        nonlocal index
        token = peek()
        if token is None or (expected and token != ("op", expected)):
            raise ImportError_(f"malformed scene expression {expression!r}")
        index += 1
        return token

    def parse_or():
        node = parse_and()
        while peek() == ("op", "||"):
            take("||")
            node = ("or", node, parse_and())
        return node

    def parse_and():
        node = parse_unary()
        while peek() == ("op", "&&"):
            take("&&")
            node = ("and", node, parse_unary())
        return node

    def parse_unary():
        token = peek()
        if token == ("op", "!"):
            take("!")
            return ("not", parse_unary())
        if token == ("op", "("):
            take("(")
            node = parse_or()
            take(")")
            return node
        kind, value = take()
        if kind != "atom":
            raise ImportError_(f"malformed scene expression {expression!r}")
        return ("atom", value)

    tree = parse_or()
    if peek() is not None:
        raise ImportError_(f"trailing tokens in scene expression {expression!r}")
    return tree


def atoms_of(tree) -> list[str]:
    """Every atom of a parsed scene expression, in order."""
    if tree[0] == "atom":
        return [tree[1]]
    return [atom for child in tree[1:] for atom in atoms_of(child)]


def negated_atoms(tree, negated=False) -> set[str]:
    """Atoms that sit under an odd number of negations."""
    if tree[0] == "atom":
        return {tree[1]} if negated else set()
    if tree[0] == "not":
        return negated_atoms(tree[1], not negated)
    return set().union(*(negated_atoms(child, negated) for child in tree[1:]))


def evaluate(tree, truth) -> bool:
    """Evaluate a parsed scene expression with `truth(atom)` for each atom."""
    kind = tree[0]
    if kind == "atom":
        return truth(tree[1])
    if kind == "not":
        return not evaluate(tree[1], truth)
    if kind == "and":
        return evaluate(tree[1], truth) and evaluate(tree[2], truth)
    return evaluate(tree[1], truth) or evaluate(tree[2], truth)


# --------------------------------------------------------------------------
# Go case extraction

GO_FUNC_RE = re.compile(
    r"^func\s+(?:\((?P<receiver>[^)]*)\)\s*)?(?P<name>[A-Za-z_][A-Za-z0-9_]*)\s*"
    r"(?:\[[^\]]*\]\s*)?\((?P<params>[^)]*)\)",
    re.M,
)
GO_CALLEE_RE = re.compile(r"(?P<callee>[A-Za-z_][A-Za-z0-9_.]*)\s*\(")
GO_CALL_RE = re.compile(r"(?P<callee>[A-Za-z_][A-Za-z0-9_.]*)\(\s*(?P<args>[^()]*)\)")
# A package-level variable is a source when it is named __taint_src (whatever
# its value) or is initialised to the upstream source literal.
GO_PACKAGE_VAR_SOURCE_RE = re.compile(
    r"^var\s+(?:(?P<named>__taint_src)\b|(?P<name>[A-Za-z_][A-Za-z0-9_]*)"
    r"(?:\s+[A-Za-z_][A-Za-z0-9_.]*)?\s*=\s*\"taint_src_value\")",
    re.M,
)


def go_parameters(params: str) -> list[str]:
    """Parameter names of a Go signature, in order, expanding `a, b string`."""
    names = []
    for part in [p.strip() for p in params.split(",") if p.strip()]:
        names.append(part.split()[0])
    return names


def go_functions(text: str):
    """Yield (name, parameter names, body text) for each top-level Go function."""
    matches = list(GO_FUNC_RE.finditer(text))
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        yield match.group("name"), go_parameters(match.group("params")), text[match.end():end]


def extract_go(case_dir: Path, files: list[Path]) -> dict:
    """Locate the entry function, the source formal and the sink function.

    The xAST convention is that main (or init) calls the case function, whose
    formal parameter `__taint_src` is the source, and a local function wrapping
    `exec.Command("sh", "-c", ...)` is the sink. Names vary upstream, so the
    exact endpoints are recorded per case for adapters to use. Three fallbacks
    are recorded as deviations: a formal with another name that main/init
    passes `__taint_src` to, and a package-level variable initialised to the
    upstream source literal.
    """
    declarations, sinks = defaultdict(list), set()
    called, call_sites, package_variables = set(), set(), set()
    for path in files:
        if path.suffix != ".go":
            continue
        text = path.read_text(encoding="utf-8")
        package_variables.update(m.group("named") or m.group("name") for m in GO_PACKAGE_VAR_SOURCE_RE.finditer(text))
        for name, params, body in go_functions(text):
            declarations[name].append(params)
            if "exec.Command(" in body:
                sinks.add(name)
            if name in ("main", "init"):
                called.update(m.group("callee").split(".")[-1] for m in GO_CALLEE_RE.finditer(body))
                for call in GO_CALL_RE.finditer(body):
                    callee = call.group("callee").split(".")[-1]
                    args = [a.strip() for a in call.group("args").split(",")]
                    if "__taint_src" in args:
                        call_sites.add((callee, args.index("__taint_src")))
    if not sinks:
        raise ImportError_(f"{case_dir}: no function wraps exec.Command")

    entries = set()
    for function in sorted(called - {"main", "init"}):
        for params in declarations.get(function, []):
            if "__taint_src" in params:
                entries.add((function, params.index("__taint_src"), "__taint_src"))
    if not entries:
        for function, position in sorted(call_sites):
            names = {params[position] for params in declarations.get(function, []) if position < len(params)}
            entries.update((function, position, name) for name in names)
    if not entries and not package_variables:
        raise ImportError_(f"{case_dir}: neither a __taint_src formal nor a tainted package variable")

    entry_functions = [
        {"function": function, "parameter_index": index, "parameter_name": name}
        for function, index, name in sorted(entries)
    ]
    source_form = "package-variable" if package_variables else "parameter"
    deviations = []
    if sinks != {"__taint_sink"}:
        deviations.append("sink-name")
    if source_form != "parameter":
        deviations.append("package-variable-source")
    if any(entry["parameter_name"] != "__taint_src" for entry in entry_functions):
        deviations.append("source-formal-name")
    return {
        "source_form": source_form,
        "entry_functions": entry_functions,
        "source_variables": sorted(package_variables),
        "sink_functions": sorted(sinks),
        "sink_operand": 0,
        "convention_deviations": deviations,
    }


EXTRACTORS = {"go": extract_go}


# --------------------------------------------------------------------------
# Manifest construction


def read_header(text: str) -> dict:
    """The fields of an upstream `evaluation information` comment block."""
    match = re.search(r"evaluation information start(.*?)evaluation information end", text, re.S)
    if not match:
        return {}
    header = {}
    for line in match.group(1).splitlines():
        line = line.strip().lstrip("/#*").strip()
        if "=" not in line:
            continue
        key, value = (part.strip() for part in line.split("=", 1))
        if key in HEADER_FIELDS:
            header[key] = value
    return header


def primary_file(case_dir: Path, files: list[Path]) -> Path:
    """The file whose header speaks for the case: `<case>.go`, else `<case>_a.go`."""
    by_name = {path.name: path for path in files}
    for name in (f"{case_dir.name}.go", f"{case_dir.name}_a.go"):
        if name in by_name:
            return by_name[name]
    headed = [path for path in files if path.suffix == ".go" and read_header(path.read_text(encoding="utf-8"))]
    if not headed:
        raise ImportError_(f"{case_dir}: no file carries an evaluation header")
    return headed[0]


def build_manifest(root: Path, language: str) -> dict:
    """Build the manifest for one language from the vendored bytes alone."""
    cases_root = root / POPULATION_DIR / language / "cases"
    if not cases_root.is_dir():
        raise ImportError_(f"{cases_root} does not exist; run `import` first")
    glossary = Glossary.load(root)
    mapping = load_json(root / POPULATION_DIR / "kernel-mapping.json")["categories"]
    extract = EXTRACTORS[language]

    all_files = sorted(p for p in cases_root.rglob("*") if p.is_file())
    file_records = [
        {"path": p.relative_to(cases_root).as_posix(), "sha256": sha256_bytes(p.read_bytes())}
        for p in all_files
    ]
    case_dirs = sorted(
        (p for p in cases_root.rglob("*") if p.is_dir() and CASE_DIR_RE.match(p.name)),
        key=lambda p: p.relative_to(cases_root).as_posix(),
    )
    for case_dir in case_dirs:
        nested = [a for a in case_dir.relative_to(cases_root).parents if CASE_DIR_RE.match(a.name)]
        if nested:
            raise ImportError_(f"{case_dir}: case directory nested inside another case")

    cases, case_index = [], {}
    for case_dir in case_dirs:
        relative = case_dir.relative_to(cases_root).as_posix()
        files = sorted(p for p in case_dir.rglob("*") if p.is_file())
        suffix = CASE_DIR_RE.match(case_dir.name).group("suffix")
        polarity = "positive" if suffix == "T" else "negative"
        category = case_dir.parent.relative_to(cases_root).as_posix()
        if category not in mapping:
            raise ImportError_(f"kernel-mapping.json has no entry for category {category}")

        header = read_header(primary_file(case_dir, files).read_text(encoding="utf-8"))
        header_labels = set()
        for path in files:
            if path.suffix == ".go":
                value = read_header(path.read_text(encoding="utf-8")).get("real case")
                if value is not None:
                    header_labels.add(value.lower())
        expected = "true" if suffix == "T" else "false"
        evaluation_item = header.get("evaluation item", "")
        scene_introduction = header.get("scene introduction", "")
        record = {
            "id": f"xast-{language}:{relative}",
            "path": relative,
            "category": category,
            "dimension": "/".join(category.split("/")[:2]),
            "polarity": polarity,
            "label_source": "directory-suffix",
            "header": {
                "real_case": header.get("real case"),
                "evaluation_item": {"zh": evaluation_item, "en": glossary.evaluation_item(evaluation_item)},
                "scene_introduction": {"zh": scene_introduction, "en": glossary.scene_introduction(scene_introduction)},
                "level": header.get("level", "").strip() or None,
                "bind_url": header.get("bind_url"),
            },
            "header_conflicts_with_suffix": bool(header_labels - {expected}),
            "endpoints": extract(case_dir, files),
            "files": [p.relative_to(cases_root).as_posix() for p in files],
            "scenes": [],
        }
        case_index[relative] = record
        cases.append(record)

    scenes = []
    for config in sorted(cases_root.rglob("config.json"), key=lambda p: p.relative_to(cases_root).as_posix()):
        text = config.read_text(encoding="utf-8")
        base = config.parent.relative_to(cases_root).as_posix()
        if not text.strip():
            continue
        for key, items in json.loads(text).items():
            for item in items:
                for level in item["scene_levels"]:
                    for ordinal, scene in enumerate(level["scene_list"], start=1):
                        scenes.append(build_scene(base, key, item, level, ordinal, scene, case_index, glossary))
    duplicates = [i for i, n in Counter(s["id"] for s in scenes).items() if n > 1]
    if duplicates:
        raise ImportError_(f"duplicate scene identities: {duplicates}")
    for scene in scenes:
        for member in scene["positives"] + scene["negatives"]:
            case_index[member]["scenes"].append(scene["id"])
    unreferenced = [c["path"] for c in cases if not c["scenes"]]
    if unreferenced:
        raise ImportError_(f"cases in no scene: {unreferenced}")

    empty_configs = sorted(
        p.relative_to(cases_root).as_posix()
        for p in cases_root.rglob("config.json")
        if not p.read_text(encoding="utf-8").strip()
    )
    return {
        "schema_version": 1,
        "population": POPULATION,
        "language": language,
        "status": "prospective",
        "score_tier": "external",
        "model_profile": "benchmark-controlled",
        "description": "xAST Go taint cases, vendored byte for byte. A separate population from the DataFlowBench kernel: never pooled with kernel results, other languages or across categories. See docs/xast-population.md.",
        "source": {
            "repository": REPOSITORY,
            "commit": COMMIT,
            "commit_date": COMMIT_DATE,
            "upstream_root": UPSTREAM_ROOTS[language],
            "license": LICENSE,
            "license_file": f"{POPULATION_DIR.as_posix()}/LICENSE",
            "notice_file": f"{POPULATION_DIR.as_posix()}/NOTICE",
        },
        "convention": {
            "source": "the formal parameter through which main/init passes the value named __taint_src (entry_functions)",
            "sink": "argument 0 of the local function that wraps exec.Command (sink_functions)",
            "ground_truth": "directory suffix _T (positive) or _F (negative); the header 'real case' field is kept but never decides the label",
        },
        "scoring": {
            "unit": "scene",
            "scene_rule": "pass when every positive case is reached and no negative case is reached; any unsupported, inconclusive or runner-error member makes the scene incomplete",
            "per_class": "true-positive rate over positive cases and false-positive rate over negative cases, per category; never pooled",
            "headline": "paired scenes (one positive, one negative); negative-only scenes are reported in their own row",
        },
        "summary": summarize(cases, scenes, empty_configs),
        "files_sha256": sha256_bytes(dump_json(file_records).encode("utf-8")),
        "files": file_records,
        "cases": cases,
        "scenes": scenes,
    }


def build_scene(base, key, item, level, ordinal, scene, case_index, glossary) -> dict:
    """One scene record: members by polarity, shape, and any import correction."""
    compose = scene["compose"]
    tree = parse_expression(compose)
    members = []
    for atom in atoms_of(tree):
        case = f"{base}/{Path(atom).parts[0]}"
        if case not in case_index:
            raise ImportError_(f"{base}/config.json: scene atom {atom!r} names no case")
        members.append(case)
    members = sorted(set(members))
    positives = [m for m in members if case_index[m]["polarity"] == "positive"]
    negatives = [m for m in members if case_index[m]["polarity"] == "negative"]

    def case_of(atom):
        return f"{base}/{Path(atom).parts[0]}"

    # The scene as written must hold for an exact analyzer: one that reports
    # every positive and no negative. When it does not, upstream negated the
    # wrong case; the normalized rule (positives reached, negatives silent)
    # is used and the correction is recorded.
    agrees = evaluate(tree, lambda atom: case_index[case_of(atom)]["polarity"] == "positive")
    negated_cases = {case_of(atom) for atom in negated_atoms(tree)}
    corrections = []
    if not agrees or negated_cases != set(negatives):
        corrections.append("polarity-inverted: the upstream expression negates a positive case; scored with the suffix-derived rule")
    shape = "paired" if (len(positives), len(negatives)) == (1, 1) else (
        "negative-only" if not positives else "multi")
    evaluation_item = item.get("evaluation_item", "")
    return {
        "id": f"{base}#{key}/L{level['level']}/{ordinal}",
        "category": base,
        "config": f"{base}/config.json",
        "group": key,
        "level": str(level["level"]),
        "upstream_scene": {"zh": str(scene["scene"]), "en": glossary.scene_introduction(str(scene["scene"]))},
        "evaluation_item": {"zh": evaluation_item, "en": glossary.evaluation_item(evaluation_item)},
        "upstream_compose": compose,
        "positives": positives,
        "negatives": negatives,
        "shape": shape,
        "corrections": corrections,
    }


def summarize(cases, scenes, empty_configs) -> dict:
    """Counts per class, per scene shape and per category, plus the import findings."""
    by_category = defaultdict(lambda: Counter())
    for case in cases:
        by_category[case["category"]][case["polarity"]] += 1
    for scene in scenes:
        by_category[scene["category"]][f"{scene['shape']}_scenes"] += 1
    polarity = Counter(case["polarity"] for case in cases)
    shapes = Counter(scene["shape"] for scene in scenes)
    paired_members = Counter()
    for scene in scenes:
        if scene["shape"] == "paired":
            paired_members["positive"] += len(scene["positives"])
            paired_members["negative"] += len(scene["negatives"])
    return {
        "cases": {"positive": polarity["positive"], "negative": polarity["negative"]},
        "scenes": {shape: shapes[shape] for shape in ("paired", "negative-only", "multi")},
        "paired_scene_members": {"positive": paired_members["positive"], "negative": paired_members["negative"]},
        "categories": len(by_category),
        "unequal_categories": sorted(c for c, n in by_category.items() if n["positive"] != n["negative"]),
        "header_conflicts_with_suffix": sum(c["header_conflicts_with_suffix"] for c in cases),
        "corrected_scenes": sorted(s["id"] for s in scenes if s["corrections"]),
        "cases_in_several_scenes": sorted(c["path"] for c in cases if len(c["scenes"]) > 1),
        "convention_deviations": dict(sorted(Counter(
            d for c in cases for d in c["endpoints"]["convention_deviations"]).items())),
        "empty_config_files": empty_configs,
        "by_category": {
            category: {
                "positive": counts["positive"],
                "negative": counts["negative"],
                "paired_scenes": counts["paired_scenes"],
                "negative_only_scenes": counts["negative-only_scenes"],
            }
            for category, counts in sorted(by_category.items())
        },
    }


# --------------------------------------------------------------------------
# Commands


def verify_upstream(upstream: Path, language: str) -> Path:
    """Return the upstream case root, refusing anything but the pinned, clean tree.

    HEAD alone is not enough: a checkout at the pin can still hold edited,
    untracked or ignored files, which would then be vendored and attributed
    to the pinned commit.
    """

    def git(*args):
        return subprocess.run(
            ["git", "-C", str(upstream), *args], check=True, capture_output=True, text=True
        ).stdout

    head = git("rev-parse", "HEAD").strip()
    if head != COMMIT:
        raise ImportError_(f"upstream checkout is at {head}, expected pinned {COMMIT}")
    root = UPSTREAM_ROOTS[language]
    dirty = git("status", "--porcelain", "--ignored", "--untracked-files=all", "--", root).strip()
    if dirty:
        raise ImportError_(f"upstream {root} differs from the pinned tree:\n{dirty}")
    return upstream / root


def command_import(args) -> int:
    """Vendor the pinned upstream tree for a language and write its manifest."""
    root, upstream = Path(args.root), Path(args.upstream)
    source = verify_upstream(upstream, args.language)
    target = root / POPULATION_DIR / args.language / "cases"
    if target.exists():
        if not args.replace:
            raise ImportError_(f"{target} exists; pass --replace to re-vendor from the pinned checkout")
        shutil.rmtree(target)
    shutil.copytree(source, target, symlinks=False)
    manifest = build_manifest(root, args.language)
    (target.parent / "manifest.json").write_text(dump_json(manifest), encoding="utf-8")
    print(f"imported {args.language} from {REPOSITORY}@{COMMIT}")
    print_counts(manifest)
    return 0


def command_check(args) -> int:
    """Verify the vendored tree, manifest, mapping and isolation; print counts."""
    root = Path(args.root)
    manifest_path = root / POPULATION_DIR / args.language / "manifest.json"
    committed = manifest_path.read_text(encoding="utf-8")
    rebuilt = build_manifest(root, args.language)
    if dump_json(rebuilt) != committed:
        print(f"error: {manifest_path} does not match the vendored files; rerun `import`", file=sys.stderr)
        return 1
    check_mapping(root, rebuilt)
    check_isolation(root)
    if args.upstream:
        compare_with_upstream(Path(args.upstream), args.language, rebuilt)
    print(f"{manifest_path}: matches {len(rebuilt['files'])} vendored files at {COMMIT}")
    print_counts(rebuilt)
    return 0


def check_mapping(root: Path, manifest: dict) -> None:
    """Every category is mapped, and every mapped template exists in the kernel."""
    mapping = load_json(root / POPULATION_DIR / "kernel-mapping.json")
    kernel = set()
    for case in (root / "cases" / "taint").glob("*/*/case.json"):
        kernel.add(load_json(case)["template_id"])
    precision = {t["template_id"] for t in load_json(root / "populations" / "precision-gaps-v1.json")["templates"]}
    candidates = set(mapping["candidate_kernels"])
    categories = {case["category"] for case in manifest["cases"]}
    for category, entry in mapping["categories"].items():
        unknown = set(entry["templates"]) - kernel
        unknown |= set(entry.get("precision_gap_templates", [])) - precision
        if unknown:
            raise ImportError_(f"kernel-mapping.json {category}: unknown templates {sorted(unknown)}")
        if (entry["relation"] == "none") != (not entry["templates"]):
            raise ImportError_(f"kernel-mapping.json {category}: relation and templates disagree")
        if entry["relation"] == "none" and entry.get("candidate_kernel") not in candidates:
            raise ImportError_(f"kernel-mapping.json {category}: unmapped category needs a candidate kernel")
    stale = set(mapping["categories"]) - categories
    if stale and manifest["language"] == "go":
        raise ImportError_(f"kernel-mapping.json names categories with no Go case: {sorted(stale)}")


def check_isolation(root: Path) -> None:
    """xAST inputs must never be visible to the kernel corpus loader."""
    stray = sorted(p.as_posix() for p in (root / POPULATION_DIR).rglob("case.json"))
    if stray:
        raise ImportError_(f"case.json under {POPULATION_DIR} would join the kernel corpus: {stray}")


def compare_with_upstream(upstream: Path, language: str, manifest: dict) -> None:
    """Compare every vendored byte with a clean checkout at the pin."""
    source = verify_upstream(upstream, language)
    upstream_files = {
        p.relative_to(source).as_posix(): sha256_bytes(p.read_bytes()) for p in source.rglob("*") if p.is_file()
    }
    vendored = {record["path"]: record["sha256"] for record in manifest["files"]}
    if upstream_files != vendored:
        missing = sorted(set(upstream_files) - set(vendored))
        extra = sorted(set(vendored) - set(upstream_files))
        changed = sorted(p for p in set(vendored) & set(upstream_files) if vendored[p] != upstream_files[p])
        raise ImportError_(f"vendored tree differs from upstream: missing={missing} extra={extra} changed={changed}")
    print(f"vendored bytes equal upstream {UPSTREAM_ROOTS[language]} at {COMMIT}")


def print_counts(manifest: dict) -> None:
    """Print the per-class, per-category and per-dimension counts."""
    summary = manifest["summary"]
    print(f"cases: {summary['cases']['positive']} positive, {summary['cases']['negative']} negative")
    print(
        f"scenes: {summary['scenes']['paired']} paired (members {summary['paired_scene_members']['positive']} T"
        f" / {summary['paired_scene_members']['negative']} F), {summary['scenes']['negative-only']} negative-only,"
        f" {summary['scenes']['multi']} other"
    )
    print(f"header labels contradicting the suffix: {summary['header_conflicts_with_suffix']}")
    print(f"corrected scenes: {len(summary['corrected_scenes'])}")
    for scene in summary["corrected_scenes"]:
        print(f"  {scene}")
    print(f"convention deviations: {summary['convention_deviations']}")
    print(f"empty config files: {summary['empty_config_files']}")
    print()
    width = max(len(c) for c in summary["by_category"])
    print(f"{'category':<{width}}  {'T':>3}  {'F':>3}  {'pairs':>5}  {'neg-only':>8}")
    dimensions = defaultdict(Counter)
    for category, row in summary["by_category"].items():
        flag = "  *" if row["positive"] != row["negative"] else ""
        print(
            f"{category:<{width}}  {row['positive']:>3}  {row['negative']:>3}  {row['paired_scenes']:>5}"
            f"  {row['negative_only_scenes']:>8}{flag}"
        )
        dimension = "/".join(category.split("/")[:2])
        dimensions[dimension].update({k: v for k, v in row.items()})
    print()
    print(f"{'dimension':<{width}}  {'T':>3}  {'F':>3}  {'pairs':>5}  {'neg-only':>8}")
    for dimension, row in sorted(dimensions.items()):
        print(
            f"{dimension:<{width}}  {row['positive']:>3}  {row['negative']:>3}  {row['paired_scenes']:>5}"
            f"  {row['negative_only_scenes']:>8}"
        )
    print("* unequal T/F case counts; reported per class and scored at scene level")


# --------------------------------------------------------------------------
# Scoring


def score(manifest: dict, outcomes: dict) -> dict:
    """Score per scene and per class. Never produces a pooled accuracy."""
    cases = {case["path"]: case for case in manifest["cases"]}
    unknown = set(outcomes) - set(cases)
    if unknown:
        raise ImportError_(f"outcomes for unknown cases: {sorted(unknown)[:5]}")
    bad = {value for value in outcomes.values() if value not in OUTCOMES}
    if bad:
        raise ImportError_(f"unknown outcome values: {sorted(bad)}")

    def outcome(path):
        return outcomes.get(path, "runner-error")

    scene_results = []
    for scene in manifest["scenes"]:
        members = scene["positives"] + scene["negatives"]
        if any(outcome(m) not in ("reached", "not-reached") for m in members):
            result = "incomplete"
        elif all(outcome(m) == "reached" for m in scene["positives"]) and all(
            outcome(m) == "not-reached" for m in scene["negatives"]
        ):
            result = "pass"
        else:
            result = "fail"
        scene_results.append({"id": scene["id"], "category": scene["category"], "shape": scene["shape"], "result": result})

    categories = defaultdict(lambda: {
        "positive": Counter(), "negative": Counter(), "paired": Counter(), "negative-only": Counter()})
    for case in cases.values():
        categories[case["category"]][case["polarity"]][outcome(case["path"])] += 1
    for scene in scene_results:
        if scene["shape"] in ("paired", "negative-only"):
            categories[scene["category"]][scene["shape"]][scene["result"]] += 1

    def rate(numerator, denominator):
        return None if denominator == 0 else numerator / denominator

    rows = {}
    for category, data in sorted(categories.items()):
        positive, negative, paired = data["positive"], data["negative"], data["paired"]
        rows[category] = {
            "positive": dict(positive),
            "negative": dict(negative),
            "tpr": rate(positive["reached"], positive["reached"] + positive["not-reached"]),
            "fpr": rate(negative["reached"], negative["reached"] + negative["not-reached"]),
            "paired_scenes": dict(paired),
            "paired_pass_rate": rate(paired["pass"], paired["pass"] + paired["fail"]),
            "negative_only_scenes": dict(data["negative-only"]),
        }

    def macro(key, keys):
        """Mean over the categories that have a rate, and how many those are."""
        values = [rows[k][key] for k in keys if rows[k][key] is not None]
        return (None if not values else sum(values) / len(values)), len(values)

    def dimension_row(members):
        """Macro rates, each with the number of categories that had a rate.

        A category whose members were all unsupported, inconclusive or
        runner-error has no rate and is left out; the `*_categories` counts
        make that coverage gap visible beside the rate.
        """
        row = {"categories": len(members)}
        for name, key in (("paired_pass_rate", "paired_pass_rate"), ("tpr", "tpr"), ("fpr", "fpr")):
            row[f"macro_{name}"], row[f"macro_{name}_categories"] = macro(key, members)
        return row

    dimensions = defaultdict(list)
    for category in rows:
        dimensions["/".join(category.split("/")[:2])].append(category)
    return {
        "population": manifest["population"],
        "language": manifest["language"],
        "source_commit": manifest["source"]["commit"],
        "note": "Macro-averages are over the leaf categories that have a rate; each macro_* has a *_categories count of them. There is no pooled case accuracy; TPR and FPR are separate.",
        "scenes": scene_results,
        "categories": rows,
        "dimensions": {dimension: dimension_row(members) for dimension, members in sorted(dimensions.items())},
    }


def command_score(args) -> int:
    """Print the scene and per-class score of a JSON file of per-case outcomes."""
    root = Path(args.root)
    manifest = load_json(root / POPULATION_DIR / args.language / "manifest.json")
    outcomes = load_json(Path(args.outcomes))
    print(dump_json(score(manifest, outcomes)), end="")
    return 0


# --------------------------------------------------------------------------
# Bifrost policy rendering

BIFROST_TEMPLATES = {"go": Path("adapters/bifrost/xast/xast-go.rqlp.in")}
BIFROST_ENTRY = (
    '(entry-point :id xast-entry-{index} :selector (rql :schema-version 1 (language go '
    '(function (name/regex "^{name}$")))) :parameter (argument :index {parameter}) '
    ':labels [attacker-controlled])'
)


class Unsupported(Exception):
    """The adapter cannot state this case's source faithfully; report `unsupported`."""


def render_bifrost_policy(root: Path, language: str, case: dict) -> str:
    """Render the benchmark-controlled Bifrost policy for one case."""
    endpoints = case["endpoints"]
    if endpoints["source_form"] != "parameter":
        raise Unsupported(
            f"{case['path']}: the source is a package-level variable ({', '.join(endpoints['source_variables'])}); "
            "the policy roots formal parameters only"
        )
    identifier = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
    names = [entry["function"] for entry in endpoints["entry_functions"]] + endpoints["sink_functions"]
    if not all(identifier.match(name) for name in names):
        raise ImportError_(f"{case['path']}: endpoint names are not plain identifiers: {names}")
    entries = " ".join(
        BIFROST_ENTRY.format(index=index, name=entry["function"], parameter=entry["parameter_index"])
        for index, entry in enumerate(endpoints["entry_functions"])
    )
    sink_regex = "^(?:" + "|".join(endpoints["sink_functions"]) + ")$"
    template = (root / BIFROST_TEMPLATES[language]).read_text(encoding="utf-8")
    return (
        template.replace("@ENTRY_POINTS@", entries)
        .replace("@SINK_REGEX@", sink_regex)
        .replace("@SINK_OPERAND@", str(endpoints["sink_operand"]))
    )


def command_bifrost_policy(args) -> int:
    """Print the rendered Bifrost policy for one case, or exit 3 when unsupported."""
    root = Path(args.root)
    manifest = load_json(root / POPULATION_DIR / args.language / "manifest.json")
    case = next((c for c in manifest["cases"] if c["path"] == args.case), None)
    if case is None:
        raise ImportError_(f"no case {args.case!r} in the {args.language} manifest")
    try:
        print(render_bifrost_policy(root, args.language, case), end="")
    except Unsupported as reason:
        print(f"unsupported: {reason}", file=sys.stderr)
        return 3
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=".", help="DataFlowBench checkout (default: .)")
    sub = parser.add_subparsers(dest="command", required=True)

    imp = sub.add_parser("import", help="vendor the pinned upstream tree and write the manifest")
    imp.add_argument("--language", choices=sorted(UPSTREAM_ROOTS), required=True)
    imp.add_argument("--upstream", required=True, help="xAST checkout at the pinned commit")
    imp.add_argument("--replace", action="store_true", help="replace an existing vendored tree")
    imp.set_defaults(func=command_import)

    chk = sub.add_parser("check", help="verify the vendored tree and manifest, print counts")
    chk.add_argument("--language", choices=sorted(UPSTREAM_ROOTS), required=True)
    chk.add_argument("--upstream", help="optional xAST checkout to compare bytes against")
    chk.set_defaults(func=command_check)

    sco = sub.add_parser("score", help="score per-case outcomes per scene and per class")
    sco.add_argument("--language", choices=sorted(UPSTREAM_ROOTS), required=True)
    sco.add_argument("--outcomes", required=True, help="JSON object: case path -> outcome")
    sco.set_defaults(func=command_score)

    pol = sub.add_parser("bifrost-policy", help="render the benchmark-controlled Bifrost policy for one case")
    pol.add_argument("--language", choices=sorted(UPSTREAM_ROOTS), required=True)
    pol.add_argument("--case", required=True, help="case path as listed in the manifest")
    pol.set_defaults(func=command_bifrost_policy)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except ImportError_ as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

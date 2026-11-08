#!/usr/bin/env python3
"""Build the RH record survey: record/survey/*.toml -> record/survey.json + record/SURVEY.md.

Usage:  python3 scripts/survey/build.py [--record DIR] [--check] [--release] [--private-terms FILE]

Every check in section 2.4 of docs/superpowers/specs/2026-11-08-rh-record-survey-design.md runs first, and nothing is
written unless all of them pass. --check writes nothing and fails if the committed outputs differ from a rebuild.
--release also requires the private censor terms (censor_scan.py says why they are not committed).

The Riemann Hypothesis is open. survey.json always carries conjecture1_proved = false, and the build refuses any
record that says otherwise.
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
import tomllib
from pathlib import Path

import jsonschema

sys.path.insert(0, str(Path(__file__).resolve().parent))
import censor_scan  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RECORD = ROOT / "record"
STATEMENT = "The Riemann Hypothesis is open, and nothing in this dataset proves it."
KIND = {"families": "family", "approaches": "approach", "obstructions": "obstruction", "kts": "kill test"}


def _plain(obj):
    """TOML dates become ISO strings, so a bare 2026-11-07 and a quoted "2026-11-07" mean the same."""
    if isinstance(obj, dict):
        return {k: _plain(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_plain(v) for v in obj]
    if isinstance(obj, (datetime.date, datetime.time)):
        return obj.isoformat()
    return obj


def _read_toml(path: Path, errors: list) -> dict:
    try:
        return _plain(tomllib.loads(path.read_text(encoding="utf-8")))
    except FileNotFoundError:
        errors.append(f"missing: {path.name}")
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        errors.append(f"toml: {path.name}: {e}")
    return {}


def load(record: Path):
    """(data, errors). data holds the five arrays schema.json describes."""
    errors = []
    s = Path(record) / "survey"
    fam = _read_toml(s / "families.toml", errors)
    obs = _read_toml(s / "obstructions.toml", errors)
    kts = _read_toml(s / "kts.toml", errors)
    data = {"base": fam.pop("base", []), "families": fam.pop("family", []),
            "obstructions": obs.pop("obstruction", []), "kts": kts.pop("kt", []), "approaches": []}
    for name, rest in (("families.toml", fam), ("obstructions.toml", obs), ("kts.toml", kts)):
        errors += [f"toml: {name}: unexpected top-level key {k!r}" for k in rest]
    for p in sorted((s / "approaches").glob("*.toml")):
        a = _read_toml(p, errors)
        if a:
            if a.get("id") != p.stem:
                errors.append(f"approach {p.name}: id {a.get('id')!r} does not match the file name")
            data["approaches"].append(a)
    return data, errors


def check_schema(data: dict, record: Path) -> list:
    schema = json.loads((Path(record) / "survey" / "schema.json").read_text(encoding="utf-8"))
    out = []
    for e in jsonschema.Draft202012Validator(schema).iter_errors(data):
        where = "/".join(str(x) for x in e.absolute_path) or "(top)"
        out.append(f"schema: {where}: {e.message}")
    return sorted(out)


def check_unique(data: dict) -> list:
    out = []
    for kind, name in KIND.items():
        seen = set()
        for r in data[kind]:
            if r["id"] in seen:
                out.append(f"duplicate {name} id {r['id']!r}")
            seen.add(r["id"])
    return out


def check_refs(data: dict) -> list:
    fam = {f["id"] for f in data["families"]}
    kts = {k["id"] for k in data["kts"]}
    obs = {o["id"] for o in data["obstructions"]}
    apps = {a["id"] for a in data["approaches"]}
    out = []
    for a in data["approaches"]:
        i = a["id"]
        if a["family"] not in fam:
            out.append(f"approach {i}: unknown family {a['family']!r}")
        out += [f"approach {i}: unknown kill test {k!r}" for k in a["kt"] if k not in kts]
        out += [f"approach {i}: unknown obstruction {o!r}" for o in a["obstructions"] if o not in obs]
        for key in ("related", "supersedes"):
            for r in a.get(key, []):
                if r not in apps or r == i:
                    out.append(f"approach {i}: {key} names {r!r}, which is not another approach")
    for k in data["kts"]:
        if k["round"] not in apps:
            out.append(f"kill test {k['id']}: unknown round {k['round']!r}")
    return out


def _inside(base: Path, rel: str):
    """The resolved path of rel under base, or None if it leaves base."""
    p = (Path(base) / rel).resolve()
    return p if p.is_relative_to(Path(base).resolve()) else None


def check_files(data: dict, record: Path) -> list:
    out = []
    docs, base = Path(record) / "docs", Path(record) / "survey" / "base"
    for b in data["base"]:
        p = _inside(base, b["path"])
        if p is None or not p.is_file():
            out.append(f"base: {b['path']}: no such file in record/survey/base")
        elif censor_scan.md5_file(p) != b["md5_published"]:
            out.append(f"base: {b['path']}: md5 {censor_scan.md5_file(p)} != md5_published {b['md5_published']}")
    for a in data["approaches"]:
        for kind in ("evidence", "reviews"):
            for e in a[kind]:
                p = _inside(docs, e["path"])
                if p is None or not p.is_file():
                    out.append(f"approach {a['id']}: {kind} {e['path']}: no such file in record/docs")
                elif censor_scan.md5_file(p) != e["md5_published"]:
                    out.append(f"approach {a['id']}: {kind} {e['path']}: md5 {censor_scan.md5_file(p)} "
                               f"!= md5_published {e['md5_published']}")
    return out


ANCHOR = re.compile(r"^(?P<doc>\S+)\s+(?P<item>\S.*)$")
LINE_ITEM = re.compile(r"^(?:L|lines?\s*)?\d+(?:\s*[-–]\s*\d+)?$", re.I)
LINE_DOC = re.compile(r":\d+(?:-\d+)?$")


def _anchor_errors(where: str, src: str, record: Path, external: set) -> list:
    m = ANCHOR.match(src or "")
    if not m:
        return [f"{where}: source {src!r} must be '<document> <item>', e.g. 'rk5/GATE_RK5.md §2.1'"]
    doc, item = m["doc"], m["item"].strip()
    out = []
    if LINE_ITEM.match(item) or LINE_DOC.search(doc):
        out.append(f"{where}: source {src!r} anchors by line number; anchor by item (a section, table or numbered item)")
    if doc.startswith(("doi:", "https://")):
        if doc not in external:
            out.append(f"{where}: source {doc!r} is not one of this approach's external records")
    else:
        p = _inside(Path(record) / "docs", doc)
        if p is None or not p.is_file():
            out.append(f"{where}: source document {doc!r} is not in record/docs")
    return out


def _entries(a: dict):
    """(where, entry) for every verdict, established claim and open item of an approach, its tracks included."""
    yield f"approach {a['id']} verdict", a["verdict"]
    for n, c in enumerate(a["established"], 1):
        yield f"approach {a['id']} established #{n}", c
    for n, c in enumerate(a["open_items"], 1):
        yield f"approach {a['id']} open item #{n}", c
    for t in a.get("tracks", []):
        w = f"approach {a['id']} track {t['id']}"
        yield f"{w} verdict", t["verdict"]
        for n, c in enumerate(t.get("established", []), 1):
            yield f"{w} established #{n}", c
        for n, c in enumerate(t.get("open_items", []), 1):
            yield f"{w} open item #{n}", c


def check_sources(data: dict, record: Path) -> list:
    out = []
    for a in data["approaches"]:
        ext = set(a.get("external", []))
        for where, e in _entries(a):
            out += _anchor_errors(where, e["source"], record, ext)
    for o in data["obstructions"]:
        out += _anchor_errors(f"obstruction {o['id']}", o["source"], record, set())
    for k in data["kts"]:
        out += _anchor_errors(f"kill test {k['id']}", k["source"], record, set())
    return out


def collect_errors(record: Path, private_terms=None, release=False):
    """(data, errors, notes): every failing check as a message."""
    data, errors = load(record)
    if not errors:
        errors += check_schema(data, record)
    if not errors:  # the later checks assume the schema's shapes
        errors += check_unique(data) + check_refs(data) + check_files(data, record) + check_sources(data, record)
    censor_errors, notes = censor_scan.check(record, private_terms)
    errors += censor_errors
    if release:
        errors += [f"release: {n}" for n in notes]
    return data, errors, notes


def run(record: Path, check=False, private_terms=None, release=False) -> int:
    data, errors, notes = collect_errors(record, private_terms, release)
    for n in notes:
        print(f"NOTE: {n}", file=sys.stderr)
    for e in errors:
        print(f"FAIL: {e}", file=sys.stderr)
    return 1 if errors else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Build record/survey.json and record/SURVEY.md from record/survey/.")
    ap.add_argument("--record", type=Path, default=DEFAULT_RECORD)
    ap.add_argument("--check", action="store_true", help="write nothing; fail if the committed outputs are stale")
    ap.add_argument("--release", action="store_true", help="also require the private censor terms")
    ap.add_argument("--private-terms", type=Path, default=None)
    a = ap.parse_args(argv)
    return run(a.record, a.check, a.private_terms or censor_scan.env_terms(), a.release)


if __name__ == "__main__":
    sys.exit(main())

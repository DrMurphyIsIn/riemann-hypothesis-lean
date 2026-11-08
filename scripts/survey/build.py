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


_RH = r"(?:RH|the Riemann [Hh]ypothesis|Riemann's [Hh]ypothesis)"
RH_CLAIM = re.compile("|".join([
    rf"\b(?:proves?|proved|proving|establish(?:es|ed)?|settles?|settled|resolves?|resolved)\s+{_RH}\b",
    rf"\b{_RH}\s+(?:is|has been|was)\s+(?:now\s+)?(?:proved|proven|true|settled|resolved|established)\b",
    rf"\bproof of {_RH}\b",
    rf"\b{_RH}\s+holds\b",
]))
NEG = re.compile(r"\b(?:not|no|never|nothing|none|cannot|without|neither|nor)\b|n't", re.I)
COND = re.compile(r"\b(?:would|could|might|if|iff|unless|assuming|conditional(?:ly)?|equivalent(?:ly)?)\b|⇔|⇒|⟺",
                  re.I)


def rh_claims(text: str) -> list:
    """The unguarded RH claims in text. A match is guarded when its sentence has a negation before it, or a
    conditional or equivalence word anywhere. This is a backstop; the auditor's review of the records is the check."""
    found = []
    for m in RH_CLAIM.finditer(text):
        start = max(text.rfind(c, 0, m.start()) for c in ".;!?\n") + 1
        ends = [i for i in (text.find(c, m.end()) for c in ".;!?\n") if i != -1]
        end = min(ends, default=len(text))
        if NEG.search(text[start:m.start()]) or COND.search(text[start:end]):
            continue
        found.append(m.group(0))
    return found


def _strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _strings(v)


def check_no_rh_claim(data: dict) -> list:
    out = []
    for kind, name in KIND.items():
        for r in data[kind]:
            for s in _strings(r):
                out += [f"{name} {r['id']}: claims RH ({c!r}); RH is open" for c in rh_claims(s)]
    return out


def check_committed_flag(record: Path) -> list:
    p = Path(record) / "survey.json"
    if not p.exists():
        return []
    try:
        flag = json.loads(p.read_text(encoding="utf-8")).get("conjecture1_proved")
    except (json.JSONDecodeError, AttributeError):
        return ["survey.json: not a JSON object"]
    return [] if flag is False else [f"survey.json: conjecture1_proved is {flag!r}; it must be false"]


def _natkey(s: str):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", s)]


def compile_survey(data: dict) -> dict:
    order = {f["id"]: f["order"] for f in data["families"]}
    apps = sorted(data["approaches"], key=lambda a: (order[a["family"]], a["dates"]["opened"], _natkey(a["id"])))
    obs = [dict(o, closed_rounds=[a["id"] for a in apps if o["id"] in a["obstructions"]])
           for o in sorted(data["obstructions"], key=lambda o: _natkey(o["id"]))]
    return {
        "title": "The RH record: a survey of approaches",
        "statement": STATEMENT,
        "conjecture1_proved": False,
        "schema": "record/survey/schema.json",
        "base": sorted(data["base"], key=lambda b: b["path"]),
        "families": sorted(data["families"], key=lambda f: (f["order"], f["id"])),
        "approaches": apps,
        "obstructions": obs,
        "kts": sorted(data["kts"], key=lambda k: _natkey(k["id"])),
    }


def dump_json(obj) -> bytes:
    return (json.dumps(obj, sort_keys=True, indent=1, ensure_ascii=False) + "\n").encode("utf-8")


LABELS_LINE = ("Labels: PROVED (a proof, audited, within its stated scope); CERTIFIED (an interval-arithmetic or kernel "
               "certificate); CALIBRATION (a computation at named heights or parameters, not uniform); CONDITIONAL (on "
               "the named hypotheses); EQUIVALENCE (restates what is open); NOT-A-PROOF (a research note or a negative "
               "read).")


def _render_items(title: str, items: list) -> list:
    if not items:
        return []
    out = [f"*{title}:*", ""]
    for c in items:
        label = f"[{c['label']}] " if "label" in c else ""
        scope = f" Scope: {c['scope']}." if "scope" in c else ""
        out.append(f"- {label}{c['text']}{scope} ({c['source']})")
    return out + [""]


def _render_approach(a: dict) -> list:
    d = a["dates"]
    when = d["opened"] + (f" to {d['closed']}" if "closed" in d else "")
    L = [f"### {a['id']}: {a['title']}", "",
         f"Status **{a['status']}**; {when}; kill tests {', '.join(a['kt']) or 'none'}; "
         f"obstructions {', '.join(a['obstructions']) or 'none'}.", "",
         a["question"], "",
         f"*Verdict:* {a['verdict']['text']} ({a['verdict']['source']})", ""]
    L += _render_items("Established", a["established"])
    L += _render_items("Open", a["open_items"])
    for t in a.get("tracks", []):
        L += [f"#### Track {t['id']}: {t['title']}", "",
              f"*Verdict:* {t['verdict']['text']} ({t['verdict']['source']})", ""]
        L += _render_items("Established", t.get("established", []))
        L += _render_items("Open", t.get("open_items", []))
    docs = a["evidence"] + a["reviews"]
    if docs:
        L += ["*Documents:*", ""]
        L += [f"- [`{e['path']}`](docs/{e['path']}) md5 {e['md5_published']} (original {e['md5_original']})"
              for e in docs]
        L.append("")
    if a.get("external"):
        L += ["*Published elsewhere:* " + ", ".join(a["external"]), ""]
    if a["lean"]:
        L += ["*Registry nodes:* " + ", ".join(f"`{n}`" for n in a["lean"]), ""]
    return L


def render_md(s: dict) -> str:
    L = [f"# {s['title']}", "",
         "<!-- GENERATED by scripts/survey/build.py from record/survey/*.toml. Do not edit by hand. -->", "",
         f"**{s['statement']}** `conjecture1_proved = false`.", "", LABELS_LINE, ""]
    if s["base"]:
        L += ["## The base layer", ""]
        L += [f"- [`survey/base/{b['path']}`](survey/base/{b['path']}): from {b['source_repo']} `{b['source_path']}` "
              f"at `{b['source_commit']}` (md5 {b['md5_published']}; original {b['md5_original']})" for b in s["base"]]
        L.append("")
    by_family = {}
    for a in s["approaches"]:
        by_family.setdefault(a["family"], []).append(a)
    for f in s["families"]:
        L += [f"## {f['title']}", "", f["summary"], "", f"Origin: {f['origin']}.", ""]
        apps = by_family.get(f["id"], [])
        if not apps:
            L += ["No approach recorded yet.", ""]
        for a in apps:
            L += _render_approach(a)
    if s["obstructions"]:
        L += ["## Obstructions", ""]
        for o in s["obstructions"]:
            rounds = ", ".join(o["closed_rounds"]) or "none recorded"
            L.append(f"- **{o['id']}: {o['title']}.** {o['statement']} ({o['source']}). Closed rounds: {rounds}.")
        L.append("")
    if s["kts"]:
        L += ["## Kill tests", "", "| id | round | summary | source |", "|---|---|---|---|"]
        L += [f"| {k['id']} | {k['round']} | {k['summary']} | {k['source']} |" for k in s["kts"]]
        L.append("")
    return "\n".join(L).rstrip("\n") + "\n"


def collect_errors(record: Path, private_terms=None, release=False):
    """(data, errors, notes): every failing check as a message."""
    data, errors = load(record)
    if not errors:
        errors += check_schema(data, record)
    if not errors:  # the later checks assume the schema's shapes
        errors += check_unique(data) + check_refs(data) + check_files(data, record) + check_sources(data, record)
        errors += check_no_rh_claim(data)
    censor_errors, notes = censor_scan.check(record, private_terms)
    errors += censor_errors
    if release:
        errors += [f"release: {n}" for n in notes]
    errors += check_committed_flag(record)
    return data, errors, notes


def run(record: Path, check=False, private_terms=None, release=False) -> int:
    record = Path(record)
    data, errors, notes = collect_errors(record, private_terms, release)
    for n in notes:
        print(f"NOTE: {n}", file=sys.stderr)
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    survey = compile_survey(data)
    outputs = {record / "survey.json": dump_json(survey), record / "SURVEY.md": render_md(survey).encode("utf-8")}
    if check:
        stale = [p.name for p, b in outputs.items() if not p.exists() or p.read_bytes() != b]
        if stale:
            print(f"FAIL: out of date: {', '.join(stale)} (run scripts/survey/build.py)", file=sys.stderr)
            return 1
        print("OK: the survey is current")
        return 0
    for p, b in outputs.items():
        p.write_bytes(b)
    print(f"OK: wrote survey.json (md5 {hashlib.md5(outputs[record / 'survey.json']).hexdigest()}) and SURVEY.md")
    return 0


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

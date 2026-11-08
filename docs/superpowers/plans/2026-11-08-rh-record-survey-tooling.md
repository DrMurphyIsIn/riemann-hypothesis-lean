# RH Record Survey: Tooling (Plan 1 of 4) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the survey's tooling in this repository: the record schema, the censor scanner, and the build that turns
`record/survey/*.toml` into `record/survey.json` and `record/SURVEY.md`. Also add the Sept-16 base layer and the Routes A–D
families, so that the real record builds clean.

**Architecture:** Two scripts sit in `scripts/survey/`:
- `censor_scan.py` scans every file under `record/` for the six censor categories. It reconciles the hits against
  `record/CENSOR_LEDGER.tsv`.
- `build.py` loads the TOML, validates it against `record/survey/schema.json`, runs the cross-reference, md5, source-anchor,
  RH-claim and censor checks, and only then writes deterministic outputs. With `--check`, it verifies the committed outputs
  instead of writing them.

**Tech Stack:** Python 3.12 (`tomllib`), `jsonschema` 4.23.0, `pytest` 8.3.4, and GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-11-08-rh-record-survey-design.md` (approved 2026-11-08).

**The four plans:**
- **Plan 1 (this one):** the tooling.
- **Plan 2:** the census, the approach records and the cleaned documents.
- **Plan 3:** the v1.2.0 release.
- **Plan 4:** the Arda Explorer tab.

Each plan starts from what the one before it produced.

## Global Constraints

- **Python.** Use Python 3.12 or later, because `tomllib` arrived in 3.11 and CI pins 3.12. The dependencies are pinned in
  `scripts/survey/requirements.txt`: `jsonschema==4.23.0` and `pytest==8.3.4`. The local venv `scripts/survey/.venv/` is
  git-ignored.
- **Branch.** Work on `record/survey-v1.2`. Nothing in this plan is pushed, tagged or released.
- **Commits.** End every commit message with exactly one trailer line, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`,
  and nothing else. This is a public repository.
- **Git user.** In the lead's environment, git runs as the checkout's owner (via `sudo -u`), and new files are chowned to that
  owner. The command blocks below show the plain command.
- **No Lean and no lake** in this plan. Never use `git stash`.
- **Censor messages never print the matched text.** Only `censor_scan.py --show` does, and only for local use.
- **survey.json always has `"conjecture1_proved": false`.** No record may state that RH is proved: "The Riemann Hypothesis is
  open, and nothing in this dataset proves it."
- **No private paths in committed text.** Nothing committed in this plan names a private path or a person. Commands use
  `$ARDA` for a local Arda checkout that contains commit `af4fde8972eb6d4e78c7d9a95933b18b81adf52d`.
- **The status values are exactly** `CLOSED-NO`, `HELD-OPEN`, `OPEN` and `ADJACENT-RESULT`.
- **The labels are exactly** `PROVED`, `CERTIFIED`, `CALIBRATION`, `CONDITIONAL`, `EQUIVALENCE` and `NOT-A-PROOF`.

## Rulings made while writing this plan (the spec is the authority; each one only refines it)

- **The ledger has six columns:** `file category action digest md5_original md5_published`. The spec lists four. Two are added:
  - `action` is `reworded` or `kept`;
  - `digest` is the first 12 hex digits of the sha256 of the matched text.

  Without them, a false positive could not be allowed without quoting the text it matched. A wrong ruling here would only cost
  a change to the ledger format before Plan 2 fills it.
- **`reviews` entries carry `md5_published` as well as `md5_original`.** They use the same shape as `evidence`, because a
  published review is a published document (spec §3.3 step 4).
- **Patterns that would disclose something are not committed.** These are people's real names and the private project's
  internal names. They live in a private terms file outside the repository, read from `--private-terms` or
  `$SURVEY_PRIVATE_TERMS`. CI runs only the generic scan, and `build.py --release` refuses to run without the terms.
- **Source anchors for obstructions and kill tests are checked too,** like the approaches' anchors. CORE.md and KT_INDEX.md
  are in the published tier (spec §3.1).
- **The base JSON's `~/<checkout>/` path prefixes are removed** so that the paths become repository-relative. This is a
  category (ii) rewording of path strings, recorded in the ledger. The research content is not changed.

## Review Focus

1. **A bare TOML date** (`opened = 2026-11-07`, unquoted) should mean the same as a quoted one, not raise a confusing schema
   error. Pinned by `test_valid_record_has_no_errors` (Task 2; the fixture's
   `opened` is a bare date) and `test_valid_record_builds`, which asserts that the normalised `"2026-11-01"` comes out (Task 3).
2. **A line-number anchor in disguise** (`GATE.md:45 §2`, `GATE.md L45`, `GATE.md line 45`) must be refused, not passed as
   an item. Pinned by `test_bad_source_anchors_fail` (Task 2).
3. **A non-text file** (a PDF), **or a symlink, under `record/`** would get past a text scan. Both must fail. macOS
   `.DS_Store` files must be ignored. Pinned by `test_non_text_file_fails`, `test_symlink_fails` and
   `test_ignored_names_are_skipped` (Task 1).
4. **An evidence path that leaves `record/docs`** (`../survey/kts.toml`) must be refused. Otherwise any file could be passed
   off as evidence. Pinned by `test_evidence_path_cannot_escape_docs` (Task 2).
5. **A stale ledger** must fail and not hide a later change: a `kept` row whose hit is gone, or a `reworded` file edited after
   its row was written. Pinned by `test_kept_row_for_absent_hit_fails` and `test_reworded_row_must_match_current_md5`
   (Task 1).

---

### Task 1: The censor scanner

**Files:**
- Create: `scripts/survey/requirements.txt`
- Create: `scripts/survey/censor_scan.py`
- Create: `scripts/survey/tests/conftest.py`
- Create: `scripts/survey/tests/test_censor.py`
- Modify: `.gitignore` (append two lines)

**Interfaces:**
- Produces:
  - `censor_scan.check(record: Path, private_terms: Path | None = None) -> tuple[list[str], list[str]]`, which returns
    `(errors, notes)`;
  - `censor_scan.scan(record, private=()) -> tuple[list[Hit], list[str]]`;
  - `censor_scan.digest(text: str) -> str`, which is 12 hex digits;
  - `censor_scan.md5_file(path) -> str`;
  - `censor_scan.env_terms() -> Path | None`;
  - `censor_scan.load_terms(path) -> list`;
  - the constants `LEDGER = "CENSOR_LEDGER.tsv"` and `LEDGER_HEADER`.
- Produces (tests): the fixtures `record` and `edit` in `conftest.py`.
  - `record` builds a minimal valid record in `tmp_path`.
  - `edit(path, old, new)` replaces one occurrence and asserts that `old` was present.
  - `conftest.py` copies `record/survey/schema.json` from the repository. That file is created in Task 2, so in Task 1 the
    fixture creates the schema only if the repository file exists (see the code).

- [ ] **Step 1: Set up the venv and the ignore lines**

```bash
cat >> .gitignore <<'EOF'
scripts/survey/.venv/
__pycache__/
EOF
mkdir -p scripts/survey/tests
cat > scripts/survey/requirements.txt <<'EOF'
jsonschema==4.23.0
pytest==8.3.4
EOF
python3.12 -m venv scripts/survey/.venv
scripts/survey/.venv/bin/pip install -q -r scripts/survey/requirements.txt
scripts/survey/.venv/bin/python -c "import jsonschema, pytest, tomllib; print('ok')"
```

Expected: `ok`.

- [ ] **Step 2: Write the shared fixtures**

`scripts/survey/tests/conftest.py`:

```python
"""Fixtures for the survey tooling tests: a minimal valid record in a temporary directory."""
import hashlib
import json
import shutil
import sys
from pathlib import Path

import pytest

SURVEY = Path(__file__).resolve().parents[1]
ROOT = SURVEY.parents[1]
sys.path.insert(0, str(SURVEY))

GATE = "# GATE_R1\n\n## 1. Verdict\n\nNO.\n\n## 2. Established\n\n2.1 A scoped barrier at two heights.\n"

FAMILIES = '''\
[[family]]
id = "F1"
title = "Family one"
summary = "A test family."
origin = "test"
order = 0
'''

OBSTRUCTIONS = '''\
[[obstruction]]
id = "O1"
title = "The test wall"
statement = "Detectors of the test class cannot fire."
source = "r1/GATE_R1.md §2"
'''

KTS = '''\
[[kt]]
id = "KT1"
round = "R1"
summary = "The test kill test."
source = "r1/GATE_R1.md §1"
'''

APPROACH = '''\
id = "R1"
title = "A test round"
family = "F1"
question = "Does the test detector fire?"
status = "CLOSED-NO"
kt = ["KT1"]
obstructions = ["O1"]
lean = []
reviews = []
dates = {{ opened = 2026-11-01, closed = "2026-11-02" }}
verdict = {{ text = "NO under KT1.", source = "r1/GATE_R1.md §1" }}

[[established]]
text = "A scoped barrier at two heights."
label = "CALIBRATION"
scope = "two heights only"
source = "r1/GATE_R1.md §2.1"

[[open_items]]
text = "The uniform case."
source = "r1/GATE_R1.md §2"

[[evidence]]
path = "r1/GATE_R1.md"
md5_published = "{md5}"
md5_original = "{md5}"
'''


@pytest.fixture
def record(tmp_path):
    r = tmp_path / "record"
    (r / "survey" / "approaches").mkdir(parents=True)
    (r / "docs" / "r1").mkdir(parents=True)
    schema = ROOT / "record" / "survey" / "schema.json"
    if schema.exists():
        shutil.copy(schema, r / "survey" / "schema.json")
    else:  # Task 1 runs before the schema exists; the censor tests do not read it
        (r / "survey" / "schema.json").write_text(json.dumps({"type": "object"}), encoding="utf-8")
    gate = r / "docs" / "r1" / "GATE_R1.md"
    gate.write_text(GATE, encoding="utf-8")
    (r / "survey" / "families.toml").write_text(FAMILIES, encoding="utf-8")
    (r / "survey" / "obstructions.toml").write_text(OBSTRUCTIONS, encoding="utf-8")
    (r / "survey" / "kts.toml").write_text(KTS, encoding="utf-8")
    md5 = hashlib.md5(gate.read_bytes()).hexdigest()
    (r / "survey" / "approaches" / "R1.toml").write_text(APPROACH.format(md5=md5), encoding="utf-8")
    return r


@pytest.fixture
def edit():
    def _edit(path: Path, old: str, new: str):
        s = path.read_text(encoding="utf-8")
        assert old in s, (old, str(path))
        path.write_text(s.replace(old, new, 1), encoding="utf-8")
    return _edit
```

- [ ] **Step 3: Write the failing censor tests**

`scripts/survey/tests/test_censor.py`:

```python
"""censor_scan: every category is caught, nothing is quoted, the ledger cannot go stale."""
import pytest

import censor_scan

PLANTED = {
    "i": ("the glimmerdeep-ledger daemon", "glimmerdeep-ledger"),
    "ii": ("see /Users/someone/work/notes.md", "/Users/someone"),
    "iii": ("token ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ0123", "ghp_ABC"),
    "iv": ("link claude.ai/code/session_0123456789abcdefXYZ", "session_0123"),
    "v": ("the patient file", "patient"),
    "vi": ("as said in a direct message", "direct message"),
}


def _plant(record, text, name="docs/r1/NOTE.md"):
    p = record / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f"# Note\n\n{text}\n", encoding="utf-8")
    return p


def _ledger(record, *rows):
    lines = ["\t".join(censor_scan.LEDGER_HEADER)] + ["\t".join(r) for r in rows]
    (record / censor_scan.LEDGER).write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_clean_record_passes(record):
    errors, notes = censor_scan.check(record)
    assert errors == []
    assert any("private censor terms not loaded" in n for n in notes)


@pytest.mark.parametrize("cat", sorted(PLANTED))
def test_planted_hit_fails_without_quoting(record, cat):
    text, secret = PLANTED[cat]
    _plant(record, text)
    errors, _ = censor_scan.check(record)
    assert any(f"category ({cat})" in e and "docs/r1/NOTE.md:3" in e for e in errors), errors
    assert not any(secret in e for e in errors)


def test_kept_row_allows_its_hit(record):
    _plant(record, PLANTED["ii"][0])
    d = censor_scan.digest("/Users/someone/work/notes.md")
    _ledger(record, ["docs/r1/NOTE.md", "ii", "kept", d, "-", "-"])
    assert censor_scan.check(record)[0] == []


def test_kept_row_for_absent_hit_fails(record):
    _ledger(record, ["docs/r1/GATE_R1.md", "ii", "kept", "0123456789ab", "-", "-"])
    errors, _ = censor_scan.check(record)
    assert any("no longer in docs/r1/GATE_R1.md" in e for e in errors), errors


def test_reworded_row_must_match_current_md5(record):
    p = record / "docs/r1/GATE_R1.md"
    _ledger(record, ["docs/r1/GATE_R1.md", "ii", "reworded", "-", "0" * 32, censor_scan.md5_file(p)])
    assert censor_scan.check(record)[0] == []
    p.write_text(p.read_text(encoding="utf-8") + "\nA later edit.\n", encoding="utf-8")
    errors, _ = censor_scan.check(record)
    assert any("has changed since it was reworded" in e for e in errors), errors


def test_ledger_row_cannot_point_outside_record(record):
    _ledger(record, ["../outside.md", "ii", "reworded", "-", "0" * 32, "0" * 32])
    errors, _ = censor_scan.check(record)
    assert any("does not exist" in e for e in errors), errors


def test_private_terms_add_patterns(record, tmp_path):
    _plant(record, "reviewed by Jane Example")
    terms = tmp_path / "terms.tsv"
    terms.write_text("# private\nvi\tJane Example\n", encoding="utf-8")
    assert censor_scan.check(record)[0] == []
    errors, notes = censor_scan.check(record, terms)
    assert notes == []
    assert any("category (vi)" in e for e in errors), errors
    assert not any("Jane" in e for e in errors)


def test_bad_private_terms_line_fails(record, tmp_path):
    terms = tmp_path / "terms.tsv"
    terms.write_text("vii\tsomething\n", encoding="utf-8")
    errors, _ = censor_scan.check(record, terms)
    assert any("private terms line 1" in e for e in errors), errors


def test_non_text_file_fails(record):
    (record / "docs/r1/paper.pdf").write_bytes(b"%PDF-1.7\n")
    errors, _ = censor_scan.check(record)
    assert any("paper.pdf" in e and "text" in e for e in errors), errors


def test_symlink_fails(record, tmp_path):
    (tmp_path / "outside.md").write_text("x\n", encoding="utf-8")
    (record / "docs/r1/link.md").symlink_to(tmp_path / "outside.md")
    errors, _ = censor_scan.check(record)
    assert any("link.md" in e and "symlink" in e for e in errors), errors


def test_ignored_names_are_skipped(record):
    (record / "docs/r1/.DS_Store").write_bytes(b"\x00\x01")
    (record / "survey/approaches/.gitkeep").write_bytes(b"")
    assert censor_scan.check(record)[0] == []


def test_ledger_header_required(record):
    (record / censor_scan.LEDGER).write_text("file\tcategory\n", encoding="utf-8")
    errors, _ = censor_scan.check(record)
    assert any("header" in e for e in errors), errors


@pytest.mark.parametrize("ok", [
    "approximately ~25 CPU-h",
    "see telperion/docs/X.md",
    "md5 0123456789abcdef0123456789abcdef",
    "DMV calibration (5b)",
    "zeros 420891/420892 at t = 273193.663",
])
def test_common_record_text_is_not_a_hit(record, ok):
    _plant(record, ok)
    assert censor_scan.check(record)[0] == []
```

- [ ] **Step 4: Run them to see them fail**

Run: `scripts/survey/.venv/bin/python -m pytest -q -p no:cacheprovider scripts/survey/tests/test_censor.py`
Expected: every test errors with `ModuleNotFoundError: No module named 'censor_scan'`.

- [ ] **Step 5: Write the scanner**

`scripts/survey/censor_scan.py`:

```python
#!/usr/bin/env python3
"""Scan record/ for the six censor categories: CENSORING.md's (i)-(v), and (vi) identities (survey spec, section 3.2).

Usage:  python3 scripts/survey/censor_scan.py [--record DIR] [--private-terms FILE] [--show]

A hit is (file, category, digest). The digest is the first 12 hex digits of the sha256 of the matched text, so the
ledger can allow a hit without quoting it. Messages give the file, line, category and digest, never the text; --show
adds the text, for local use only.

The ledger, record/CENSOR_LEDGER.tsv, is tab-separated with the header
    file  category  action  digest  md5_original  md5_published
  * action "reworded": the file's prose was reworded for this category (digest "-"). md5_published must equal the
    file's current md5, so a later edit cannot shelter behind an old row.
  * action "kept": one hit that is not private after all (a false positive), allowed by its digest. A kept row whose
    hit is no longer in the file is an error, so the ledger cannot go stale.

The generic patterns live here. Patterns that would themselves disclose something (people's real names, the private
project's internal names) come from a private terms file that is never committed: one "category<TAB>regex" per line,
'#' for comments, from --private-terms or $SURVEY_PRIVATE_TERMS. Without one the scan still runs and says so, and a
release build (build.py --release) refuses.
"""
import argparse
import hashlib
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RECORD = ROOT / "record"
LEDGER = "CENSOR_LEDGER.tsv"
LEDGER_HEADER = ["file", "category", "action", "digest", "md5_original", "md5_published"]
TEXT_SUFFIXES = {".md", ".toml", ".json", ".tsv", ".txt", ".csv", ".py", ".lean", ".yml", ".yaml"}
IGNORED_NAMES = {".DS_Store", ".gitkeep"}
CATEGORIES = ("i", "ii", "iii", "iv", "v", "vi")
_END = r"[^\s`'\"()<>\[\]]"
PATTERNS = {
    "i": [r"\bglimmerdeep[-_]ledger\b"],
    "ii": [rf"/Users/{_END}+", rf"(?<![\w.])~/{_END}+", rf"/private/(?:tmp|var)/{_END}*",
           rf"(?<![\w.])/tmp/{_END}*", rf"{_END}+\.sock\b", r"(?i)\bscratchpad\b"],
    "iii": [r"\b(?:ghp|gho|ghs|github_pat)_[A-Za-z0-9_]{20,}", r"\bsk-[A-Za-z0-9_-]{20,}",
            r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
            r"(?i)\b(?:api[_-]?key|access[_-]?token|password|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-./+]{8,}",
            r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"],
    "iv": [r"\bsession_[0-9A-Za-z]{12,}\b", r"claude\.ai/code/[^\s)\]]+",
           r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b"],
    "v": [r"(?i)\b(?:patient|medical record|date of birth|social security)\b",
          r"(?<![\d.])\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}(?![\d.])"],
    "vi": [r"(?i)\bdirect messages?\b", r"\bDMs?\b"],
}


@dataclass(frozen=True)
class Hit:
    file: str      # relative to the record directory, with forward slashes
    line: int
    category: str
    digest: str
    text: str      # printed only by --show


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def md5_file(path) -> str:
    return hashlib.md5(Path(path).read_bytes()).hexdigest()


def env_terms():
    v = os.environ.get("SURVEY_PRIVATE_TERMS")
    return Path(v) if v else None


def load_terms(path):
    """[(category, compiled regex)] from a private terms file. Raises ValueError on a malformed line."""
    out = []
    for n, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        cat, sep, rx = line.partition("\t")
        if not sep or cat not in CATEGORIES:
            raise ValueError(f"private terms line {n}: expected 'category<TAB>regex' with category in {CATEGORIES}")
        out.append((cat, re.compile(rx)))
    return out


def scan(record: Path, private=()):
    """(hits, errors). errors names every file the scan cannot read as text."""
    pats = [(c, re.compile(p)) for c in CATEGORIES for p in PATTERNS[c]] + list(private)
    hits, errors = [], []
    for p in sorted(Path(record).rglob("*")):
        rel = p.relative_to(record).as_posix()
        if p.name in IGNORED_NAMES:
            continue
        if p.is_symlink():
            errors.append(f"censor: {rel}: a symlink; record/ holds plain files only")
            continue
        if not p.is_file():
            continue
        if p.suffix not in TEXT_SUFFIXES:
            errors.append(f"censor: {rel}: not a text type the scan reads ({p.suffix or 'no suffix'}); "
                          "record/ holds text only")
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"censor: {rel}: not UTF-8 text")
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for cat, rx in pats:
                for m in rx.finditer(line):
                    hits.append(Hit(rel, n, cat, digest(m.group(0)), m.group(0)))
    return hits, errors


def read_ledger(record: Path):
    """(rows, errors). Each row is a dict keyed by LEDGER_HEADER, plus its line number."""
    p = Path(record) / LEDGER
    if not p.exists():
        return [], []
    lines = p.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].split("\t") != LEDGER_HEADER:
        return [], [f"censor: {LEDGER}: the first line must be the header {' '.join(LEDGER_HEADER)} (tab-separated)"]
    rows, errors = [], []
    for n, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        f = line.split("\t")
        if len(f) != len(LEDGER_HEADER):
            errors.append(f"censor: {LEDGER} line {n}: expected {len(LEDGER_HEADER)} tab-separated fields")
            continue
        row = dict(zip(LEDGER_HEADER, f))
        if row["category"] not in CATEGORIES or row["action"] not in ("reworded", "kept"):
            errors.append(f"censor: {LEDGER} line {n}: unknown category or action")
            continue
        if row["action"] == "kept" and not re.fullmatch(r"[0-9a-f]{12}", row["digest"]):
            errors.append(f"censor: {LEDGER} line {n}: a kept row needs a 12-digit digest")
            continue
        row["line"] = n
        rows.append(row)
    return rows, errors


def check(record: Path, private_terms=None):
    """(errors, notes): every hit no kept row allows, every stale or malformed ledger row, every unreadable file."""
    record = Path(record)
    notes = []
    try:
        private = load_terms(private_terms) if private_terms else []
    except (OSError, ValueError) as e:
        return [f"censor: private terms: {e}"], notes
    if not private_terms:
        notes.append("private censor terms not loaded (--private-terms or $SURVEY_PRIVATE_TERMS); "
                     "names of people and private-project terms were not scanned")
    hits, errors = scan(record, private)
    rows, ledger_errors = read_ledger(record)
    errors += ledger_errors
    kept = {(r["file"], r["category"], r["digest"]) for r in rows if r["action"] == "kept"}
    found = {(h.file, h.category, h.digest) for h in hits}
    for h in hits:
        if (h.file, h.category, h.digest) not in kept:
            errors.append(f"censor: {h.file}:{h.line} category ({h.category}) digest {h.digest} is not in {LEDGER}")
    for r in rows:
        if r["action"] == "kept":
            if (r["file"], r["category"], r["digest"]) not in found:
                errors.append(f"censor: {LEDGER} line {r['line']}: kept hit {r['digest']} is no longer in {r['file']}")
            continue
        p = (record / r["file"]).resolve()
        if not p.is_relative_to(record.resolve()) or not p.is_file():
            errors.append(f"censor: {LEDGER} line {r['line']}: {r['file']} does not exist under record/")
        elif md5_file(p) != r["md5_published"]:
            errors.append(f"censor: {LEDGER} line {r['line']}: {r['file']} has changed since it was reworded "
                          f"(md5_published {r['md5_published']})")
    return errors, notes


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Scan record/ for the six censor categories.")
    ap.add_argument("--record", type=Path, default=DEFAULT_RECORD)
    ap.add_argument("--private-terms", type=Path, default=None)
    ap.add_argument("--show", action="store_true", help="also print each hit's text (local use only)")
    a = ap.parse_args(argv)
    terms = a.private_terms or env_terms()
    errors, notes = check(a.record, terms)
    for n in notes:
        print(f"NOTE: {n}", file=sys.stderr)
    if a.show:
        for h in scan(a.record, load_terms(terms) if terms else [])[0]:
            print(f"{h.file}:{h.line}\t({h.category})\t{h.digest}\t{h.text}")
    for e in errors:
        print(f"FAIL: {e}", file=sys.stderr)
    print(f"{'FAIL' if errors else 'OK'}: {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 6: Run the tests**

Run: `scripts/survey/.venv/bin/python -m pytest -q -p no:cacheprovider scripts/survey/tests/test_censor.py`
Expected: `22 passed`. That is 6 planted categories, 5 common-text cases and 11 single tests.

- [ ] **Step 7: Commit**

```bash
git add .gitignore scripts/survey/requirements.txt scripts/survey/censor_scan.py scripts/survey/tests/conftest.py scripts/survey/tests/test_censor.py
git commit -m "survey: censor scanner for the six categories, with the ledger and its must-fail tests

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 2: The schema and the validating build

**Files:**
- Create: `record/survey/schema.json`
- Create: `scripts/survey/build.py`
- Create: `scripts/survey/tests/test_build.py`

**Interfaces:**
- Consumes: `censor_scan.check`, `censor_scan.env_terms` and `censor_scan.md5_file` (Task 1); the fixtures `record` and
  `edit` (Task 1).
- Produces:
  - `build.load(record) -> (data: dict, errors: list[str])`. `data` has the keys `base`, `families`, `approaches`,
    `obstructions` and `kts`, each a list of dicts.
  - `build.collect_errors(record, private_terms=None, release=False) -> (data, errors, notes)`.
  - `build.run(record, check=False, private_terms=None, release=False) -> int`.
  - `build.main(argv=None) -> int`.
  - The check functions `check_schema`, `check_unique`, `check_refs`, `check_files` and `check_sources`, and the helpers
    `_inside` and `_entries`. Task 3 extends `collect_errors` and replaces `run`.

- [ ] **Step 1: Write the schema**

`record/survey/schema.json`:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "record/survey/schema.json",
  "title": "The RH record survey: the records scripts/survey/build.py reads",
  "type": "object",
  "additionalProperties": false,
  "required": ["base", "families", "approaches", "obstructions", "kts"],
  "properties": {
    "base": {"type": "array", "items": {"$ref": "#/$defs/base_file"}},
    "families": {"type": "array", "items": {"$ref": "#/$defs/family"}},
    "approaches": {"type": "array", "items": {"$ref": "#/$defs/approach"}},
    "obstructions": {"type": "array", "items": {"$ref": "#/$defs/obstruction"}},
    "kts": {"type": "array", "items": {"$ref": "#/$defs/kt"}}
  },
  "$defs": {
    "id": {"type": "string", "pattern": "^[A-Za-z0-9][A-Za-z0-9._-]*$"},
    "ids": {"type": "array", "items": {"$ref": "#/$defs/id"}},
    "md5": {"type": "string", "pattern": "^[0-9a-f]{32}$"},
    "date": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"},
    "text": {"type": "string", "minLength": 1},
    "source": {"type": "string"},
    "label": {"enum": ["PROVED", "CERTIFIED", "CALIBRATION", "CONDITIONAL", "EQUIVALENCE", "NOT-A-PROOF"]},
    "status": {"enum": ["CLOSED-NO", "HELD-OPEN", "OPEN", "ADJACENT-RESULT"]},
    "base_file": {
      "type": "object",
      "additionalProperties": false,
      "required": ["path", "source_repo", "source_commit", "source_path", "md5_original", "md5_published"],
      "properties": {
        "path": {"$ref": "#/$defs/text"},
        "source_repo": {"$ref": "#/$defs/text"},
        "source_commit": {"type": "string", "pattern": "^[0-9a-f]{40}$"},
        "source_path": {"$ref": "#/$defs/text"},
        "md5_original": {"$ref": "#/$defs/md5"},
        "md5_published": {"$ref": "#/$defs/md5"}
      }
    },
    "family": {
      "type": "object",
      "additionalProperties": false,
      "required": ["id", "title", "summary", "origin", "order"],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "title": {"$ref": "#/$defs/text"},
        "summary": {"$ref": "#/$defs/text"},
        "origin": {"$ref": "#/$defs/text"},
        "order": {"type": "integer", "minimum": 0}
      }
    },
    "claim": {
      "type": "object",
      "additionalProperties": false,
      "required": ["text", "label", "scope", "source"],
      "properties": {
        "text": {"$ref": "#/$defs/text"},
        "label": {"$ref": "#/$defs/label"},
        "scope": {"$ref": "#/$defs/text"},
        "source": {"$ref": "#/$defs/source"}
      }
    },
    "item": {
      "type": "object",
      "additionalProperties": false,
      "required": ["text", "source"],
      "properties": {"text": {"$ref": "#/$defs/text"}, "source": {"$ref": "#/$defs/source"}}
    },
    "document": {
      "type": "object",
      "additionalProperties": false,
      "required": ["path", "md5_published", "md5_original"],
      "properties": {
        "path": {"$ref": "#/$defs/text"},
        "md5_published": {"$ref": "#/$defs/md5"},
        "md5_original": {"$ref": "#/$defs/md5"},
        "earlier_md5": {"type": "array", "items": {"$ref": "#/$defs/md5"}}
      }
    },
    "track": {
      "type": "object",
      "additionalProperties": false,
      "required": ["id", "title", "verdict"],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "title": {"$ref": "#/$defs/text"},
        "verdict": {"$ref": "#/$defs/item"},
        "established": {"type": "array", "items": {"$ref": "#/$defs/claim"}},
        "open_items": {"type": "array", "items": {"$ref": "#/$defs/item"}}
      }
    },
    "approach": {
      "type": "object",
      "additionalProperties": false,
      "required": ["id", "title", "family", "dates", "question", "status", "kt", "obstructions", "verdict",
                   "established", "open_items", "evidence", "reviews", "lean"],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "title": {"$ref": "#/$defs/text"},
        "family": {"$ref": "#/$defs/id"},
        "dates": {
          "type": "object",
          "additionalProperties": false,
          "required": ["opened"],
          "properties": {"opened": {"$ref": "#/$defs/date"}, "closed": {"$ref": "#/$defs/date"}}
        },
        "question": {"$ref": "#/$defs/text"},
        "status": {"$ref": "#/$defs/status"},
        "kt": {"$ref": "#/$defs/ids"},
        "obstructions": {"$ref": "#/$defs/ids"},
        "verdict": {"$ref": "#/$defs/item"},
        "established": {"type": "array", "items": {"$ref": "#/$defs/claim"}},
        "open_items": {"type": "array", "items": {"$ref": "#/$defs/item"}},
        "tracks": {"type": "array", "items": {"$ref": "#/$defs/track"}},
        "evidence": {"type": "array", "items": {"$ref": "#/$defs/document"}},
        "reviews": {"type": "array", "items": {"$ref": "#/$defs/document"}},
        "lean": {"type": "array", "items": {"$ref": "#/$defs/text"}},
        "external": {"type": "array", "items": {"type": "string", "pattern": "^(doi:|https://)\\S+$"}},
        "related": {"$ref": "#/$defs/ids"},
        "supersedes": {"$ref": "#/$defs/ids"}
      }
    },
    "obstruction": {
      "type": "object",
      "additionalProperties": false,
      "required": ["id", "title", "statement", "source"],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "title": {"$ref": "#/$defs/text"},
        "statement": {"$ref": "#/$defs/text"},
        "source": {"$ref": "#/$defs/source"}
      }
    },
    "kt": {
      "type": "object",
      "additionalProperties": false,
      "required": ["id", "round", "summary", "source"],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "round": {"$ref": "#/$defs/id"},
        "summary": {"$ref": "#/$defs/text"},
        "source": {"$ref": "#/$defs/source"}
      }
    }
  }
}
```

- [ ] **Step 2: Write the failing validation tests**

`scripts/survey/tests/test_build.py`:

```python
"""build.py: every check of spec section 2.4 has a must-fail control."""
import json

import pytest

import build

R1 = "survey/approaches/R1.toml"


def errors_of(record, **kw):
    return build.collect_errors(record, **kw)[1]


def test_valid_record_has_no_errors(record):
    assert errors_of(record) == []


@pytest.mark.parametrize("old,new,needle", [
    ('status = "CLOSED-NO"', 'status = "CLOSED"', "status"),
    ('label = "CALIBRATION"', 'label = "PROVEN"', "label"),
    ('question = "Does the test detector fire?"\n', '', "question"),
])
def test_schema_violations_fail(record, edit, old, new, needle):
    edit(record / R1, old, new)
    errs = errors_of(record)
    assert any(e.startswith("schema:") and needle in e for e in errs), errs


def test_hand_entered_closed_rounds_fail(record, edit):
    edit(record / "survey/obstructions.toml", "source = ", 'closed_rounds = ["R1"]\nsource = ')
    assert any("closed_rounds" in e for e in errors_of(record))


def test_bad_toml_names_the_file(record):
    (record / "survey/approaches/R2.toml").write_text('id = "R2\n', encoding="utf-8")
    assert any(e.startswith("toml: R2.toml") for e in errors_of(record))


def test_id_must_match_file_name(record, edit):
    edit(record / R1, 'id = "R1"', 'id = "R9"')
    assert any("does not match the file name" in e for e in errors_of(record))


def test_duplicate_ids_fail(record):
    p = record / "survey/kts.toml"
    src = p.read_text(encoding="utf-8")
    p.write_text(src + "\n" + src, encoding="utf-8")
    assert any("duplicate kill test id 'KT1'" in e for e in errors_of(record))


def test_wrong_md5_fails(record):
    (record / "docs/r1/GATE_R1.md").write_text("# changed\n", encoding="utf-8")
    assert any("md5" in e and "GATE_R1.md" in e for e in errors_of(record))


def test_evidence_path_cannot_escape_docs(record, edit):
    edit(record / R1, 'path = "r1/GATE_R1.md"', 'path = "../survey/kts.toml"')
    assert any("no such file in record/docs" in e for e in errors_of(record))


@pytest.mark.parametrize("old,new,needle", [
    ('family = "F1"', 'family = "F9"', "unknown family 'F9'"),
    ('kt = ["KT1"]', 'kt = ["KT9"]', "unknown kill test 'KT9'"),
    ('obstructions = ["O1"]', 'obstructions = ["O9"]', "unknown obstruction 'O9'"),
    ("lean = []", 'lean = []\nrelated = ["R9"]', "related names 'R9'"),
    ("lean = []", 'lean = []\nsupersedes = ["R1"]', "supersedes names 'R1'"),
])
def test_dangling_references_fail(record, edit, old, new, needle):
    edit(record / R1, old, new)
    errs = errors_of(record)
    assert any(needle in e for e in errs), errs


@pytest.mark.parametrize("src,needle", [
    ("", "must be '<document> <item>'"),
    ("r1/GATE_R1.md", "must be '<document> <item>'"),
    ("r1/MISSING.md §1", "is not in record/docs"),
    ("r1/GATE_R1.md L45", "line number"),
    ("r1/GATE_R1.md line 45", "line number"),
    ("r1/GATE_R1.md:45 §2", "line number"),
    ("doi:10.5281/zenodo.1 §3", "not one of this approach's external records"),
])
def test_bad_source_anchors_fail(record, edit, src, needle):
    edit(record / R1, 'source = "r1/GATE_R1.md §2.1"', f'source = "{src}"')
    errs = errors_of(record)
    assert any(needle in e for e in errs), errs


def test_external_anchor_with_external_record_passes(record, edit):
    edit(record / R1, "lean = []", 'lean = []\nexternal = ["doi:10.5281/zenodo.1"]')
    edit(record / R1, 'source = "r1/GATE_R1.md §2.1"', 'source = "doi:10.5281/zenodo.1 §3"')
    assert errors_of(record) == []
```

- [ ] **Step 3: Run them to see them fail**

Run: `scripts/survey/.venv/bin/python -m pytest -q -p no:cacheprovider scripts/survey/tests/test_build.py`
Expected: every test errors with `ModuleNotFoundError: No module named 'build'`.

- [ ] **Step 4: Write the validating build**

`scripts/survey/build.py`:

```python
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
```

- [ ] **Step 5: Run the tests**

Run: `scripts/survey/.venv/bin/python -m pytest -q -p no:cacheprovider scripts/survey/tests`
Expected: `45 passed`. That is the 22 censor tests plus 23 build tests: 1 valid, 3 schema, 5 dangling, 7 anchor, 1
external, and 6 single tests (closed_rounds, bad TOML, id and file name, duplicate, md5, escape).

If the count differs, count the parametrised cases in the output, not the functions. The command must report 0 failed.

- [ ] **Step 6: Commit**

```bash
git add record/survey/schema.json scripts/survey/build.py scripts/survey/tests/test_build.py
git commit -m "survey: record schema and the validating build (refs, md5s, item anchors), with must-fail tests

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 3: The RH-claim guard, and the deterministic outputs

**Files:**
- Modify: `scripts/survey/build.py`. Add the functions below, then replace `collect_errors` and `run`.
- Modify: `scripts/survey/tests/test_build.py` (append).

**Interfaces:**
- Consumes: everything Task 2 produced.
- Produces:
  - `build.rh_claims(text: str) -> list[str]`;
  - `build.check_no_rh_claim(data) -> list`;
  - `build.check_committed_flag(record) -> list`;
  - `build.compile_survey(data) -> dict`;
  - `build.dump_json(obj) -> bytes`;
  - `build.render_md(survey: dict) -> str`.
- The survey.json top-level keys are `title`, `statement`, `conjecture1_proved`, `schema`, `base`, `families`,
  `approaches`, `obstructions` and `kts`. Each obstruction gains `closed_rounds`. Plan 4's Explorer reads these names.

- [ ] **Step 1: Append the failing tests**

Append to `scripts/survey/tests/test_build.py`:

```python
CLAIM = 'text = "A scoped barrier at two heights."'


@pytest.mark.parametrize("claim", [
    "This round proves RH.",
    "RH is proved by the window method.",
    "A proof of the Riemann Hypothesis.",
    "We conclude that RH holds.",
    "The barrier settles RH",
])
def test_rh_claims_fail(record, edit, claim):
    edit(record / R1, CLAIM, f'text = "{claim}"')
    assert any("claims RH" in e for e in errors_of(record))


@pytest.mark.parametrize("ok", [
    "Nothing here proves RH.",
    "RH is open, and this is not a proof of RH.",
    "Windows covering all pole-free tests would prove RH.",
    "RH holds if and only if the windows exist.",
    "RH ⇔ Λ = 0; no bound here reaches it.",
    "It does not prove the Riemann Hypothesis.",
])
def test_guarded_rh_statements_pass(record, edit, ok):
    edit(record / R1, CLAIM, f'text = "{ok}"')
    assert errors_of(record) == []


def test_valid_record_builds(record):
    assert build.run(record) == 0
    s = json.loads((record / "survey.json").read_text(encoding="utf-8"))
    assert s["conjecture1_proved"] is False
    assert s["statement"] == build.STATEMENT
    assert s["approaches"][0]["dates"]["opened"] == "2026-11-01"   # the bare TOML date, normalised
    assert (record / "SURVEY.md").read_text(encoding="utf-8").startswith("# The RH record: a survey of approaches\n")


def test_committed_flag_must_be_false(record):
    assert build.run(record) == 0
    p = record / "survey.json"
    s = p.read_text(encoding="utf-8")
    assert '"conjecture1_proved": false' in s
    p.write_text(s.replace('"conjecture1_proved": false', '"conjecture1_proved": true'), encoding="utf-8")
    assert any("conjecture1_proved is True" in e for e in errors_of(record))


def test_check_mode(record, edit):
    assert build.run(record, check=True) == 1          # nothing built yet
    assert build.run(record) == 0
    assert build.run(record, check=True) == 0
    edit(record / "survey/families.toml", 'summary = "A test family."', 'summary = "A changed family."')
    assert build.run(record, check=True) == 1


def test_build_is_deterministic(record):
    assert build.run(record) == 0
    first = (record / "survey.json").read_bytes(), (record / "SURVEY.md").read_bytes()
    assert build.run(record) == 0
    assert ((record / "survey.json").read_bytes(), (record / "SURVEY.md").read_bytes()) == first


def test_closed_rounds_are_computed(record):
    assert build.run(record) == 0
    s = json.loads((record / "survey.json").read_text(encoding="utf-8"))
    assert s["obstructions"][0]["closed_rounds"] == ["R1"]


def test_release_requires_private_terms(record):
    assert any(e.startswith("release:") for e in errors_of(record, release=True))
    assert build.run(record, release=True) == 1
```

- [ ] **Step 2: Run them to see them fail**

Run: `scripts/survey/.venv/bin/python -m pytest -q -p no:cacheprovider scripts/survey/tests/test_build.py`
Expected: FAIL. `test_rh_claims_fail` fails five times (no "claims RH" error), and `test_valid_record_builds`,
`test_committed_flag_must_be_false`, `test_check_mode`, `test_build_is_deterministic` and `test_closed_rounds_are_computed`
fail because no survey.json is written. The guarded-statement cases and `test_release_requires_private_terms` already pass.

- [ ] **Step 3: Add the guard and the outputs**

Add these to `scripts/survey/build.py`, above `collect_errors`:

```python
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
```

Then replace `collect_errors` and `run` with:

```python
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
```

- [ ] **Step 4: Run all the tests**

Run: `scripts/survey/.venv/bin/python -m pytest -q -p no:cacheprovider scripts/survey/tests`
Expected: `62 passed`, which is 45 plus 17 (5 claims, 6 guarded, 6 single). The run must report 0 failed.

- [ ] **Step 5: Commit**

```bash
git add scripts/survey/build.py scripts/survey/tests/test_build.py
git commit -m "survey: RH-claim guard, conjecture1_proved check, deterministic survey.json and SURVEY.md, --check

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 4: The base layer, the Routes A–D families, and the first real build

**Files:**
- Create: `record/survey/base/RH_ROUTES_ROADMAP_2026-09-16.md` (copied from Arda)
- Create: `record/survey/base/RH_ROUTES_RESEARCH_2026-09-16.json` (copied from Arda, then its paths reworded)
- Create: `record/survey/families.toml`, `record/survey/obstructions.toml`, `record/survey/kts.toml`
- Create: `record/survey/approaches/.gitkeep`
- Create: `record/CENSOR_LEDGER.tsv`
- Create (generated): `record/survey.json`, `record/SURVEY.md`
- Create (outside the repository, never committed): the private terms file

**Interfaces:**
- Consumes: `build.py` and `censor_scan.py` (Tasks 1–3).
- Produces:
  - the real `record/` tree that Plan 2 fills;
  - the family ids `route-A`, `route-B`, `route-C` and `route-D`, with `order` 0–3. Plan 2 adds the later families at
    `order` 4 and above.

- [ ] **Step 1: Copy the base files at the pinned commit and check their md5s**

```bash
C=af4fde8972eb6d4e78c7d9a95933b18b81adf52d
mkdir -p record/survey/base record/survey/approaches
touch record/survey/approaches/.gitkeep
git -C "$ARDA" show $C:telperion/docs/RH_ROUTES_ROADMAP_2026-09-16.md > record/survey/base/RH_ROUTES_ROADMAP_2026-09-16.md
git -C "$ARDA" show $C:telperion/docs/research/RH_ROUTES_RESEARCH_2026-09-16.json > record/survey/base/RH_ROUTES_RESEARCH_2026-09-16.json
python3.12 -c "import hashlib,sys; [print(hashlib.md5(open(f,'rb').read()).hexdigest(), f) for f in sys.argv[1:]]" record/survey/base/*
```

Expected:

```
d9abaefc76c8e14227d06a04b6932656 record/survey/base/RH_ROUTES_ROADMAP_2026-09-16.md
3298c97b88ff4ab0db3d42d93806ba2c record/survey/base/RH_ROUTES_RESEARCH_2026-09-16.json
```

If either md5 differs, stop. The copy is not the pinned file.

- [ ] **Step 2: Reword the JSON's private path prefixes, and check that nothing else changed**

```bash
python3.12 - <<'EOF'
import json, re
p = "record/survey/base/RH_ROUTES_RESEARCH_2026-09-16.json"
s = open(p, encoding="utf-8").read()
rx = re.compile(r"~/(?:teamdir|teamdir)/")
n = len(rx.findall(s))
t = rx.sub("", s)
assert json.loads(t) == json.loads(rx.sub("", json.dumps(json.loads(s), ensure_ascii=False))), "structure changed"
open(p, "w", encoding="utf-8").write(t)
print("reworded", n)
EOF
```

Expected: `reworded 56`. The assertion checks that the only change is the prefix removal, applied value by value.

- [ ] **Step 3: Scan the base layer and deal with every hit**

Run: `scripts/survey/.venv/bin/python scripts/survey/censor_scan.py --show 2>&1 | tail -40`

Deal with every hit that remains, following these rules. Never change a number or a statement.
- **Category (ii)–(vi) in the JSON, or in the roadmap:** a real private item. Replace exactly the matched text with
  `[private path]` (for ii) or `[removed]` (for the others) by a targeted `re.sub` on that exact text. Re-run
  `json.loads` on the JSON to show that it still parses.
- **Category (i):** reword the phrase to "a private project", or to `[removed]` inside a JSON value.
- **A false positive** (for example, an e-mail-shaped string that is part of a citation): add a `kept` row with the digest
  that `--show` prints.

Re-run the scan until it reports `OK`, apart from the NOTE about private terms. The `reworded` rows for the files changed
here are written in Step 4: the scan does not require them, but the spec's ledger does.

- [ ] **Step 4: Write the ledger, the families and the empty tables**

```bash
python3.12 - <<'EOF'
import hashlib
from pathlib import Path
md5 = lambda p: hashlib.md5(Path(p).read_bytes()).hexdigest()
B = "record/survey/base/"
ROAD, RES = "RH_ROUTES_ROADMAP_2026-09-16.md", "RH_ROUTES_RESEARCH_2026-09-16.json"
ORIG = {ROAD: "d9abaefc76c8e14227d06a04b6932656", RES: "3298c97b88ff4ab0db3d42d93806ba2c"}
SRC = {ROAD: "telperion/docs/" + ROAD, RES: "telperion/docs/research/" + RES}
C = "af4fde8972eb6d4e78c7d9a95933b18b81adf52d"

rows = ["file\tcategory\taction\tdigest\tmd5_original\tmd5_published"]
L = Path("record/CENSOR_LEDGER.tsv")
if L.exists():  # keep any "kept" rows Step 3 added
    rows += [r for r in L.read_text(encoding="utf-8").splitlines()[1:] if r.split("\t")[2:3] == ["kept"]]
for f in (ROAD, RES):
    if md5(B + f) != ORIG[f]:
        rows.append(f"survey/base/{f}\tii\treworded\t-\t{ORIG[f]}\t{md5(B + f)}")
L.write_text("\n".join(rows) + "\n", encoding="utf-8")

base = "".join(f'''
[[base]]
path = "{f}"
source_repo = "DrMurphyIsIn/Arda"
source_commit = "{C}"
source_path = "{SRC[f]}"
md5_original = "{ORIG[f]}"
md5_published = "{md5(B + f)}"
''' for f in (ROAD, RES))

FAMILIES = '''# The survey's families. Routes A-D are the Sept-16 roadmap's routes (survey/base/RH_ROUTES_ROADMAP_2026-09-16.md,
# sections 2-5), kept as they stood. The later families are added by the census (Plan 2), at order 4 and above.
''' + base + '''
[[family]]
id = "route-A"
title = "Route A: reverse-Dyson completion"
summary = "Places RH in the membership of the zeta zero set in a class of Fourier quasicrystals. This is an equivalence, not an implication route. A1 classifies the arithmetic Fourier quasicrystals; A2 asks why a multiplicative comb cannot carry a nonzero defect."
origin = "the Sept-16 roadmap, section 2"
order = 0

[[family]]
id = "route-B"
title = "Route B: positivity (Weil / Li)"
summary = "RH as positivity: Li's coefficients are positive for every n (Li 1997), or Weil's form is positive on all admissible test functions (Bombieri-Lagarias 1999). Certified prefixes of the Li sequence are instrumentation, not evidence."
origin = "the Sept-16 roadmap, section 3"
order = 1

[[family]]
id = "route-C"
title = "Route C: de Bruijn-Newman"
summary = "With Rodgers and Tao's lower bound, RH is equivalent to the de Bruijn-Newman constant being zero, so the route's distance to RH is a single certified real number. Every upper bound measures how far the known zero-free regions are from RH."
origin = "the Sept-16 roadmap, section 4"
order = 2

[[family]]
id = "route-D"
title = "Route D: spectral (Hilbert-Polya / Connes / Berry-Keating)"
summary = "The bare existence of an operator is vacuous. All the content lies in the completion or positivity clause, and the roadmap shows that the merge with Route B's wall is exact: the same Hermitian form."
origin = "the Sept-16 roadmap, section 5"
order = 3
'''
Path("record/survey/families.toml").write_text(FAMILIES, encoding="utf-8")
Path("record/survey/obstructions.toml").write_text(
    "# The CORE obstruction list, one [[obstruction]] per entry. Filled by the census (Plan 2).\n", encoding="utf-8")
Path("record/survey/kts.toml").write_text(
    "# The kill-test index, one [[kt]] per kill test. Filled by the census (Plan 2).\n", encoding="utf-8")
print(open("record/CENSOR_LEDGER.tsv").read())
EOF
```

Expected: the ledger header, plus one `reworded` row for `survey/base/RH_ROUTES_RESEARCH_2026-09-16.json`. Step 3 may
have added more.

- [ ] **Step 5: Build the real record, then check it**

Run:

```bash
scripts/survey/.venv/bin/python scripts/survey/build.py
scripts/survey/.venv/bin/python scripts/survey/build.py --check
```

Expected:
- The first command prints `OK: wrote survey.json (md5 ...) and SURVEY.md`.
- Both commands print `NOTE: private censor terms not loaded ...`.
- The second command prints `OK: the survey is current`.
- `record/SURVEY.md` shows the two base files and the four Routes, each with "No approach recorded yet."

- [ ] **Step 6: Create the private terms file outside the repository, and run a release-strength build**

The lead writes the terms from their private notes, which are never quoted in a committed file. The file holds one
`category<TAB>regex` per line:
- category (vi): every peer auditor's real-world name and handle;
- category (i): the private project's internal names;
- category (v): the author's personal and practice details.

Put it at a path outside this checkout, and point to it with `SURVEY_PRIVATE_TERMS`:

```bash
export SURVEY_PRIVATE_TERMS=/path/outside/the/repo/private_terms.tsv   # the lead's private location
scripts/survey/.venv/bin/python scripts/survey/build.py --check --release
git status --short | grep -i terms || echo "terms file not in the checkout"
```

Expected:
- `OK: the survey is current`, with no NOTE line;
- `terms file not in the checkout`.

A hit here is a real finding in the base layer: deal with it as in Step 3, rebuild, and repeat this step.

- [ ] **Step 7: Run the whole test suite again, then commit**

```bash
scripts/survey/.venv/bin/python -m pytest -q -p no:cacheprovider scripts/survey/tests
git add record/survey/base record/survey/families.toml record/survey/obstructions.toml record/survey/kts.toml record/survey/approaches/.gitkeep record/CENSOR_LEDGER.tsv record/survey.json record/SURVEY.md
git commit -m "record: the Sept-16 Routes A-D base layer and families, censor ledger, first survey build

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

Expected: `62 passed`, then the commit.

---

### Task 5: CI, and the tooling's README

**Files:**
- Create: `.github/workflows/survey.yml`
- Create: `scripts/survey/README.md`

**Interfaces:**
- Consumes: `scripts/survey/requirements.txt`, the tests, and `build.py --check`.
- Produces: the `survey` CI job, which Plan 3's release checklist cites.

- [ ] **Step 1: Write the workflow**

`.github/workflows/survey.yml`:

```yaml
# Check the RH record survey: the tooling's own tests, then that record/survey.json and record/SURVEY.md are current
# and every build check passes. GitHub-hosted; read-only; no secrets. The private censor terms are not available here,
# so CI runs the generic scan only; release builds run locally with --release (scripts/survey/README.md).
name: survey

on:
  push:
    branches: [main]
    paths: ["record/**", "scripts/survey/**", ".github/workflows/survey.yml"]
  pull_request:
    paths: ["record/**", "scripts/survey/**", ".github/workflows/survey.yml"]
  workflow_dispatch:

permissions:
  contents: read

jobs:
  survey:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r scripts/survey/requirements.txt
      - run: python -m pytest -q -p no:cacheprovider scripts/survey/tests
      - run: python scripts/survey/build.py --check
```

- [ ] **Step 2: Check that the workflow parses, and that the CI commands pass locally**

```bash
ruby -ryaml -e 'w = YAML.load_file(".github/workflows/survey.yml"); raise "bad" unless w["jobs"]["survey"]["steps"].size == 5; puts "yaml ok"'
scripts/survey/.venv/bin/python -m pytest -q -p no:cacheprovider scripts/survey/tests && scripts/survey/.venv/bin/python scripts/survey/build.py --check
```

Expected: `yaml ok`, then `62 passed` and `OK: the survey is current`.

- [ ] **Step 3: Write the README**

`scripts/survey/README.md`:

````markdown
# The survey tooling

This directory builds the RH record's survey of approaches. The source is a set of TOML records in
`record/survey/`. The build turns them into `record/survey.json`, which the Telperion Registry Explorer pins, and
`record/SURVEY.md`, the readable survey. **The Riemann Hypothesis is open, and nothing in the dataset proves it.**
The build refuses any record that says otherwise, and survey.json always carries `"conjecture1_proved": false`.

The design is in `docs/superpowers/specs/2026-11-08-rh-record-survey-design.md`.

## Running it

```bash
python3.12 -m venv scripts/survey/.venv
scripts/survey/.venv/bin/pip install -r scripts/survey/requirements.txt
scripts/survey/.venv/bin/python scripts/survey/build.py           # check everything, then write the outputs
scripts/survey/.venv/bin/python scripts/survey/build.py --check   # check everything; fail if the outputs are stale
scripts/survey/.venv/bin/python -m pytest -q scripts/survey/tests
```

## What the build checks

Nothing is written unless all of these hold:
- every record matches `record/survey/schema.json`;
- every published document's md5 matches its record;
- every reference resolves: family, kill test, obstruction, and related or superseded approach;
- every verdict, claim and open item is anchored to a document and an item within it. Anchoring to a line number is
  refused, because line numbers drift;
- no record claims RH;
- the censor scan is clean.

## The censor scan

`censor_scan.py` reads every file under `record/` for the six categories in `CENSORING.md` and the spec:
- (i) the private project;
- (ii) private paths;
- (iii) secrets;
- (iv) session identifiers;
- (v) personal information;
- (vi) identities.

Each hit must be accounted for in `record/CENSOR_LEDGER.tsv`. A file whose prose was reworded gets a `reworded` row
with its md5 before and after. A false positive gets a `kept` row, which names the hit by a digest, never by its text.
The scan's messages never print the matched text; `--show` does, for local use only.

The patterns that would themselves disclose something, such as people's real names, are kept in a private terms file
outside the repository and passed with `--private-terms` or `$SURVEY_PRIVATE_TERMS`. CI does not have that file, so it
runs the generic scan only. A release build runs locally with `build.py --check --release`, which refuses to run
without the file.
````

- [ ] **Step 4: Commit**

```bash
git add .github/workflows/survey.yml scripts/survey/README.md
git commit -m "survey: CI job (tests + build --check) and the tooling README

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

## After this plan

- **Plan 2: census, records and cleaned documents.**
  - The census: one list of every round, with its gate, KT, status and family, checked against CORE and KT_INDEX. The
    author reviews it. It fixes the later families and the canonical-tier file list.
  - The approach records, family by family, with the auditor reviewing each family.
  - The cleaned documents and the ledger, with the auditor reviewing the ledger and a sample.
  - RK-5's status follows the author's hold-or-close decision.
- **Plan 3: release v1.2.0.**
  - CHANGELOG, CITATION, README §12, the Zenodo metadata, `build.py --check --release`, the tag, the GitHub release with
    survey.json, and a Zenodo new version.
  - Each public step needs the author's word, and Zenodo needs a fresh token.
- **Plan 4: the Explorer tab in Arda.**
  - `sync_survey.py`, the pinned copy and its md5 check, the eleventh tab, and the registry back-links.
  - Tests, then a PR. The merge is the author's word.

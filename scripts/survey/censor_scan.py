#!/usr/bin/env python3
"""Scan record/ for the six censor categories: CENSORING.md's (i)-(v), and (vi) identities (survey spec, section 3.2).

Usage:  python3 scripts/survey/censor_scan.py [--record DIR] [--private-terms FILE] [--show]

A hit is (file, category, digest). The digest is the first 12 hex digits of the sha256 of the hit in its context
(the match and up to 40 characters either side, whitespace-normalised), so the ledger can allow one occurrence without
quoting it, and an added occurrence elsewhere is a new hit. Lines are cleaned first (zero-width characters removed,
JSON's escaped slash, a backslash before a slash, read as a plain slash), and each pair of adjacent lines is also scanned joined, so a name or path wrapped
across a line break is still seen. Messages give the file, line, category and digest, never the text; --show
adds the text, for local use only.

The ledger, record/CENSOR_LEDGER.tsv, is tab-separated with the header
    file  category  action  digest  md5_original  md5_published
  * action "reworded": the file's prose was reworded for this category (digest "-"). md5_published must equal the
    file's current md5, so a later edit cannot shelter behind an old row.
  * action "kept": one occurrence that is not private after all (a false positive), allowed by its context digest.
    Each kept row allows exactly one occurrence. A kept row whose occurrence is no longer in the file is an error, so
    the ledger cannot go stale.

The generic patterns live here. Patterns that would themselves disclose something (people's real names, the private
project's internal names) come from a private terms file that is never committed: one "category<TAB>regex" per line,
'#' for comments, from --private-terms or $SURVEY_PRIVATE_TERMS. Without one the scan still runs and says so, and a
release build (build.py --release) refuses. --self-test FIXTURE checks that every private pattern fires on a private
must-fail fixture (one planted string per pattern, also kept outside the repository).
"""
import argparse
import hashlib
import os
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RECORD = ROOT / "record"
LEDGER = "CENSOR_LEDGER.tsv"
LEDGER_HEADER = ["file", "category", "action", "digest", "md5_original", "md5_published"]
TEXT_SUFFIXES = {".md", ".toml", ".json", ".tsv", ".txt", ".csv", ".py", ".lean", ".yml", ".yaml"}
IGNORED_NAMES = {".DS_Store", ".gitkeep"}
CATEGORIES = ("i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix")
# (vii): third-party licensed code removed from a copy; (viii): internal operating detail removed (the user's U2);
# (ix): the user's own messages paraphrased (the user's U1). (vii)-(ix) have no pattern: each change is a declared edit.
_END = r"[^\s`'\"()<>\[\]]"
PATTERNS = {
    "i": [r"\bglimmerdeep[-_]ledger\b"],
    "ii": [rf"/Users/{_END}+", rf"(?<![\w.])~/{_END}+", rf"/private/(?:tmp|var)/{_END}*",
           rf"(?<![\w.])/tmp/{_END}*", rf"{_END}+\.sock\b", r"(?i)\bscratchpad\b", r"/home/[^/\s]+",
           r"/var/folders/", r"\$HOME\b|\$\{HOME\}", r"-Users-[A-Za-z0-9]+-", r"\bmirkwood[-_]socks\b"],
    "iii": [r"\b(?:ghp|gho|ghs|github_pat)_[A-Za-z0-9_]{20,}", r"\bsk-[A-Za-z0-9_-]{20,}",
            r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
            r"(?i)\b(?:api[_-]?key|access[_-]?token|token|password|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-./+]{8,}",
            r"\b[A-Z][A-Z0-9_]*TOKEN\s*[:=]", r"\bAKIA[0-9A-Z]{16}\b", r"\bxox[abprs]-[A-Za-z0-9-]+",
            r"\bAIza[0-9A-Za-z_-]{30,}", r"\beyJ[A-Za-z0-9_-]{10,}\.",
            r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"],
    "iv": [r"\bsession_[0-9A-Za-z]{12,}\b", r"claude\.ai/code/[^\s)\]]+",
           r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
           r"\b(?:wf|toolu|msg)_[0-9A-Za-z-]{8,}", r"\bagent-[0-9a-f]{12,}\b"],
    "v": [r"(?i)\b(?:patient|medical record|date of birth|social security)\b",
          r"(?<![\d.])\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}(?![\d.])"],
    "vi": [r"(?i)\bdirect messages?\b", r"\bDMs?\b"],
    "vii": [],   # no generic pattern: excerpts are identified by hand and recorded as "reworded" rows
    "viii": [],  # no pattern: declared, content-anchored edits (u2_ops), counted in the ledger
    "ix": [],    # no pattern: declared paraphrases (u2_ops), counted in the ledger
}


@dataclass(frozen=True)
class Hit:
    file: str      # relative to the record directory, with forward slashes
    line: int
    category: str
    digest: str    # context digest: the match and up to 40 characters either side
    text: str      # printed only by --show


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


_ZERO_WIDTH = re.compile("[\u200b\u200c\u200d\u2060\ufeff]")
CONTEXT = 40


def clean(line: str) -> str:
    """What the scan reads: zero-width characters removed, JSON's escaped slash read as a slash."""
    return _ZERO_WIDTH.sub("", line).replace("\\/", "/")


def context_digest(text: str, start: int, end: int) -> str:
    return digest(" ".join(text[max(0, start - CONTEXT):end + CONTEXT].split()))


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
        lines = [clean(x) for x in text.splitlines()]
        for n, line in enumerate(lines, 1):
            for cat, rx in pats:
                for m in rx.finditer(line):
                    hits.append(Hit(rel, n, cat, context_digest(line, m.start(), m.end()), m.group(0)))
            if n < len(lines):  # a hit wrapped across this line break
                a, b = line.rstrip(), lines[n].lstrip()
                joined, cut = a + " " + b, len(a)
                for cat, rx in pats:
                    for m in rx.finditer(joined):
                        if m.start() < cut < m.end():
                            hits.append(Hit(rel, n, cat, context_digest(joined, m.start(), m.end()), m.group(0)))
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
    allowed = Counter((r["file"], r["category"], r["digest"]) for r in rows if r["action"] == "kept")
    found = Counter((h.file, h.category, h.digest) for h in hits)
    used = Counter()
    for h in hits:
        key = (h.file, h.category, h.digest)
        used[key] += 1
        if used[key] > allowed[key]:
            errors.append(f"censor: {h.file}:{h.line} category ({h.category}) digest {h.digest} is not in {LEDGER}")
    seen = Counter()
    for r in rows:
        if r["action"] == "kept":
            key = (r["file"], r["category"], r["digest"])
            seen[key] += 1
            if seen[key] > found[key]:
                errors.append(f"censor: {LEDGER} line {r['line']}: kept hit {r['digest']} is no longer in {r['file']}")
            continue
        p = (record / r["file"]).resolve()
        if not p.is_relative_to(record.resolve()) or not p.is_file():
            errors.append(f"censor: {LEDGER} line {r['line']}: {r['file']} does not exist under record/")
        elif md5_file(p) != r["md5_published"]:
            errors.append(f"censor: {LEDGER} line {r['line']}: {r['file']} has changed since it was reworded "
                          f"(md5_published {r['md5_published']})")
    return errors, notes


def self_test(private_terms, fixture) -> list:
    """Every private pattern must fire on the private fixture. Messages name the terms file's line, never the pattern."""
    lines = Path(private_terms).read_text(encoding="utf-8").splitlines()
    text = " ".join(clean(x) for x in Path(fixture).read_text(encoding="utf-8").splitlines())
    errors = []
    for n, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        cat, _, rx = line.partition("\t")
        if not re.search(rx, text):
            errors.append(f"censor self-test: private terms line {n} (category {cat}) does not fire on the fixture")
    return errors


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Scan record/ for the six censor categories.")
    ap.add_argument("--record", type=Path, default=DEFAULT_RECORD)
    ap.add_argument("--private-terms", type=Path, default=None)
    ap.add_argument("--show", action="store_true", help="also print each hit's text (local use only)")
    ap.add_argument("--self-test", type=Path, default=None, metavar="FIXTURE",
                    help="check that every private pattern fires on this private fixture")
    a = ap.parse_args(argv)
    terms = a.private_terms or env_terms()
    if a.self_test:
        if not terms:
            print("FAIL: --self-test needs the private terms", file=sys.stderr)
            return 1
        errs = self_test(terms, a.self_test)
        for e in errs:
            print(f"FAIL: {e}", file=sys.stderr)
        print(f"{'FAIL' if errs else 'OK'}: {len(errs)} private pattern(s) did not fire")
        return 1 if errs else 0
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

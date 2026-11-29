#!/usr/bin/env python3
"""Check the survey records against record/survey/census.tsv: every census round has a record with the census's family
and status, and every document staged under record/docs/ is cited by some record (evidence, reviews or a source anchor).

Usage:  python3 scripts/survey/census_check.py [--record DIR]
"""
import argparse, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402


def check(record: Path, family=None) -> list:
    record = Path(record)
    data, errors = build.load(record)
    if errors:
        return errors
    rows = (record / "survey/census.tsv").read_text(encoding="utf-8").splitlines()[1:]
    census = {r.split("\t")[0]: r.split("\t")[1:3] for r in rows if r.strip()}
    if family:
        census = {k: v for k, v in census.items() if v[0] == family}
    apps = {a["id"]: a for a in data["approaches"]}
    out = []
    for rid, (fam, status) in census.items():
        a = apps.get(rid)
        if a is None:
            out.append(f"census round {rid}: no record")
            continue
        if a["family"] != fam:
            out.append(f"approach {rid}: family {a['family']!r}, census says {fam!r}")
        if a["status"] != status:
            out.append(f"approach {rid}: status {a['status']!r}, census says {status!r}")
    out += [f"approach {i}: not in the census" for i, a in apps.items()
            if i not in census and (family is None or a["family"] == family)]
    # With a family, check only the docs folders that the family's records cite (a round's folder is its internal
    # directory name, e.g. rk3/ for RK-3, so the documents' own cross-references resolve).
    scope = None if family is None else {e["path"].split("/")[0] for a in data["approaches"] if a["family"] == family
                                         for e in a["evidence"] + a["reviews"]}
    cited = set()
    pinned = {e["path"] for a in data["approaches"] for e in a["evidence"] + a["reviews"]}
    sourced = set()
    for a in data["approaches"]:
        if family is None or a["family"] == family:
            sourced |= {e["source"].split()[0] for _, e in build._entries(a) if e["source"].split()}
        cited |= {e["path"] for e in a["evidence"] + a["reviews"]}
        cited |= {e["source"].split()[0] for _, e in build._entries(a) if e["source"].split()}
    for kind in ("obstructions", "kts"):
        cited |= {r["source"].split()[0] for r in data[kind] if r["source"].split()}
        if family is None:
            sourced |= {r["source"].split()[0] for r in data[kind] if r["source"].split()}
    # bb C-R1: every source document must carry an md5 pin in some record's evidence or reviews
    out += [f"docs/{d}: cited as a source but pinned in no record" for d in sorted(sourced - pinned)
            if not d.startswith(("doi:", "https://"))]
    docs = record / "docs"
    for p in sorted(docs.rglob("*")) if docs.exists() else []:
        if p.is_file() and p.name not in (".DS_Store", ".gitkeep"):
            rel = p.relative_to(docs).as_posix()
            if scope is not None and rel.split("/")[0] not in scope:
                continue
            if rel not in cited:
                out.append(f"docs/{rel}: not cited by any record")
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Check the records against the census.")
    ap.add_argument("--record", type=Path, default=build.DEFAULT_RECORD)
    ap.add_argument("--family", default=None, help="check only this family's rounds")
    a = ap.parse_args(argv)
    errs = check(a.record, a.family)
    for e in errs:
        print(f"FAIL: {e}", file=sys.stderr)
    print(f"{'FAIL' if errs else 'OK'}: {len(errs)} problem(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())

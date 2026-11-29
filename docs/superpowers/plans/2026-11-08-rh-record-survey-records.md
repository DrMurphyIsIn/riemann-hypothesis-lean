# RH Record Survey: Records and Cleaned Documents (Plan 2 of 4) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Fill `record/` with the obstruction list, the kill-test index, the later families, an approach record for every round
in the census, and the cleaned canonical documents behind them. Every record must build clean and pass the auditor's
family-by-family review.

**Architecture:**
- An internal staging helper, kept outside this repository, copies each round's canonical documents into
  `record/docs/<round>/`, records their original md5s, and runs the censor scan on them.
- The lead rewords the hits in prose only and writes the ledger rows.
- The lead then writes the approach TOML under the fidelity rule.
- `scripts/survey/build.py` (Plan 1) is the gate for every family, and `--rh-mentions` gives the auditor the list of RH
  sentences.

**Tech Stack:** The Plan 1 tooling (Python 3.12, jsonschema 4.23.0, pytest 8.3.4), plus a small staging helper.

**Spec:** `docs/superpowers/specs/2026-11-08-rh-record-survey-design.md` (approved 2026-11-08).

**Census:** the internal CENSUS rev 1 (md5 ef249391), with the author's answers of 2026-11-08 applied. It is the list of rounds,
families and statuses this plan writes. It lives in the internal tree; it is not copied.

## Global Constraints

- Every Plan 1 constraint holds:
  - Python 3.12;
  - branch `record/survey-v1.2`, with nothing pushed;
  - the one-trailer commit rule: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` only;
  - no Lean, no lake, no `git stash`;
  - censor messages never print the matched text;
  - `conjecture1_proved` is false;
  - no private path or person is named in committed text.
- `$RH_TEAM` names the internal tree, and `$SURVEY_PRIVATE_TERMS` names the private terms file. Neither path is written into a
  committed file.
- **The fidelity rule** (spec §2.3). Every verdict, claim and open item has a `source` anchor to a document and an item in it,
  and its text quotes that item or follows it closely. Nothing may be stronger than its source.
- **Labels.** PROVED means a proof the auditor audited, within its scope. A computation at named heights is CALIBRATION. A
  conditional result lists its hypotheses in `scope`. A literature read is NOT-A-PROOF.
- **Final revisions only.** Every earlier revision's md5 that the record cites goes in `earlier_md5`.
- **Canonical tier per round.** Files matching `PLAN*`, `PREREG*`, `MEMO*`, `GATE*`, `REVIEW*`, `LOG.md`, `STOP_NOTE*`,
  `ERRATA*`, `RULES.md` or `INCIDENTS.md`, at their final revision. Excluded: pre-edit copies (`*_<8 hex>.md`, `*pre_*`,
  `*.pre_*`), anything under `out/`, scripts, data and Lean.
- **Links, not copies.** For the published arcs (the class-number arc, Λ_χ, the obstruction paper, the RK-2 package, QRH and
  Newman), the record carries `external`, and no documents are copied.
- **Never published:** Mathlib work, agent transcripts, and the auditor's e9-tree files.
- **One family per commit.** A family is not "done" until the auditor's review of it passes.
- **RK-5 and RK-6.** RK-5 is HELD-OPEN. RK-6 (now opening) is not recorded in v1.2.0 unless it closes before the release.

## Review Focus

1. **A reworded hit inside a quoted kill test or a verdict sentence.** The rewording must leave the statement intact. Pinned by
   the auditor's sample review, and by the rule in Task 0 step 4 that rewording never touches a sentence the record anchors to
   without a ledger note.
2. **Two documents in one round with the same file name** (for example `MEMO.md` in two track folders). The staging helper
   keeps the folder path, so each one is distinct. Pinned by `test_stage_keeps_track_paths` (Task 0).
3. **A gate cited by an md5 that differs from the final file** (KF-1: CORE cites 4b2c9313, and the file is ee846613). The
   record must carry the cited md5 in `earlier_md5`, not drop it. Pinned in Task 4 (KF-1's row).
4. **A record whose status disagrees with the census.** Pinned by `scripts/survey/census_check.py` (Task 0), which compares
   every record's status and family against the census list kept in `record/survey/census.tsv`.
5. **A round in the census with no record, or a staged document no record cites.** Pinned by `census_check.py`'s two
   completeness checks (Task 12).

---

### Task 0: The staging helper and the census check

**Files:**
- Create (internal, outside this repository): `$RH_TEAM/survey/tools/stage.py` and `$RH_TEAM/survey/tools/test_stage.py`
- Create: `scripts/survey/census_check.py`, `scripts/survey/tests/test_census_check.py`
- Create: `record/survey/census.tsv`, with columns `id family status`, one row per census round

**Interfaces:**
- Produces:
  - `stage.py ROUND SRC_ROOT DEST_RECORD FILE...` copies each FILE, given relative to SRC_ROOT, to
    `DEST_RECORD/docs/<round>/<same relative path>`. It refuses a file outside the canonical-tier pattern unless `--allow`
    is given. It prints one TOML `[[evidence]]` block per file, with `md5_original = md5_published` = the copied file's md5.
  - `census_check.check(record, family=None) -> list[str]` returns three kinds of error: a status or family mismatch, a census
    round with no record, and a staged document no record cites. With `family`, it checks only that family's census rows, and
    only the `docs/<id lowercased>/` folders of its rounds; this is the per-family run, and Task 12 runs it unfiltered.
    `build.py` does not call it.
  - The `ROUND` argument of `stage.py` is always the census id lowercased (`RK-5` → `rk-5`), so the docs folders map to ids.

- [ ] **Step 1: Write the failing tests**

`$RH_TEAM/survey/tools/test_stage.py`:

```python
import subprocess, sys, hashlib
from pathlib import Path

STAGE = Path(__file__).with_name("stage.py")


def run(*args):
    return subprocess.run([sys.executable, str(STAGE), *map(str, args)], capture_output=True, text=True)


def test_stage_keeps_track_paths(tmp_path):
    src, rec = tmp_path / "src", tmp_path / "record"
    (src / "D2").mkdir(parents=True); (src / "W").mkdir()
    (src / "D2" / "MEMO.md").write_text("d2\n"); (src / "W" / "MEMO.md").write_text("w\n")
    r = run("rk5", src, rec, "D2/MEMO.md", "W/MEMO.md")
    assert r.returncode == 0, r.stderr
    assert (rec / "docs/rk5/D2/MEMO.md").read_text() == "d2\n"
    assert (rec / "docs/rk5/W/MEMO.md").read_text() == "w\n"
    assert 'path = "rk5/W/MEMO.md"' in r.stdout
    assert hashlib.md5(b"w\n").hexdigest() in r.stdout


def test_stage_refuses_non_canonical(tmp_path):
    src, rec = tmp_path / "src", tmp_path / "record"
    (src / "out").mkdir(parents=True)
    (src / "out" / "MEMO.md").write_text("x\n"); (src / "MEMO_0123abcd.md").write_text("x\n"); (src / "notes.md").write_text("x\n")
    for f in ("out/MEMO.md", "MEMO_0123abcd.md", "notes.md"):
        assert run("r", src, rec, f).returncode != 0, f
```

`scripts/survey/tests/test_census_check.py`:

```python
import census_check


def _census(record, rows):
    (record / "survey/census.tsv").write_text("id\tfamily\tstatus\n" + "".join("\t".join(r) + "\n" for r in rows),
                                             encoding="utf-8")


def test_matching_census_passes(record):
    _census(record, [("R1", "F1", "CLOSED-NO")])
    assert census_check.check(record) == []


def test_status_mismatch_fails(record):
    _census(record, [("R1", "F1", "HELD-OPEN")])
    assert any("status" in e for e in census_check.check(record))


def test_census_round_without_record_fails(record):
    _census(record, [("R1", "F1", "CLOSED-NO"), ("R2", "F1", "CLOSED-NO")])
    assert any("R2" in e and "no record" in e for e in census_check.check(record))


def test_family_filter_ignores_other_families(record):
    _census(record, [("R1", "F1", "CLOSED-NO"), ("X9", "F9", "CLOSED-NO")])
    (record / "docs/x9").mkdir(parents=True)
    (record / "docs/x9/MEMO.md").write_text("x\n", encoding="utf-8")
    assert census_check.check(record, family="F1") == []
    assert census_check.check(record)  # unfiltered: X9 has no record and its document is uncited


def test_uncited_document_fails(record):
    _census(record, [("R1", "F1", "CLOSED-NO")])
    (record / "docs/r1/EXTRA.md").write_text("x\n", encoding="utf-8")
    assert any("EXTRA.md" in e and "not cited" in e for e in census_check.check(record))
```

- [ ] **Step 2: Run both test files and see them fail** (`No such file` for stage.py; `No module named 'census_check'`).

- [ ] **Step 3: Implement**

`$RH_TEAM/survey/tools/stage.py`:

```python
#!/usr/bin/env python3
"""stage.py ROUND SRC_ROOT DEST_RECORD FILE... [--allow]: copy canonical-tier documents into DEST_RECORD/docs/ROUND/,
keeping their relative paths, and print a TOML [[evidence]] block for each (md5_original = md5_published until reworded).
Internal tool; lives outside the public repository."""
import hashlib, re, shutil, sys
from pathlib import Path

CANON = re.compile(r"^(?:PLAN|PREREG|MEMO|GATE|REVIEW|STOP_NOTE|ERRATA)[^/]*\.md$|^(?:LOG|RULES|INCIDENTS)\.md$")
EXCLUDE = re.compile(r"_[0-9a-f]{8}(?:_[a-z0-9]+)?\.md$|pre_|\.pre_")


def main(argv):
    allow = "--allow" in argv
    argv = [a for a in argv if a != "--allow"]
    rnd, src, rec, files = argv[0], Path(argv[1]), Path(argv[2]), argv[3:]
    bad = [f for f in files if "out/" in f or "/out" in f or EXCLUDE.search(f) or not CANON.match(Path(f).name)]
    if bad and not allow:
        sys.exit("not canonical tier: " + ", ".join(bad))
    for f in files:
        dest = rec / "docs" / rnd / f
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src / f, dest)
        m = hashlib.md5(dest.read_bytes()).hexdigest()
        print(f'[[evidence]]\npath = "{rnd}/{f}"\nmd5_published = "{m}"\nmd5_original = "{m}"\n')


if __name__ == "__main__":
    main(sys.argv[1:])
```

`scripts/survey/census_check.py`:

```python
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
    scope = None if family is None else {i.lower() for i in census}
    cited = set()
    for a in data["approaches"]:
        cited |= {e["path"] for e in a["evidence"] + a["reviews"]}
        cited |= {e["source"].split()[0] for _, e in build._entries(a) if e["source"].split()}
    for kind in ("obstructions", "kts"):
        cited |= {r["source"].split()[0] for r in data[kind] if r["source"].split()}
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
```

- [ ] **Step 4: Rewording rule (no code).** A hit inside a sentence that a record anchors to is reworded only in its private
  token: a path becomes `[private path]`, an id becomes `[session id]`, and a name becomes its role. The sentence's claim is
  never touched. The ledger row records the category.
- [ ] **Step 5: Run both test files, which must pass; run the full suite, which must pass; then commit the census_check files
  and census.tsv** (stage.py stays internal). census.tsv holds the census rev 1 rows: every round, its family and its status,
  with RK-6 left out.

### Task 1: The core documents, the obstructions and the kill tests

**Files:**
- Stage: CORE.md, KT_INDEX.md and laneB/b2/BARRIER_MAP.md into `record/docs/core/`
- Modify: `record/survey/obstructions.toml`, `record/survey/kts.toml`, `record/CENSOR_LEDGER.tsv`

- [ ] **Step 1: Stage**

  ```bash
  python3 "$RH_TEAM/survey/tools/stage.py" core "$RH_TEAM" record CORE.md KT_INDEX.md --allow
  python3 "$RH_TEAM/survey/tools/stage.py" core "$RH_TEAM" record laneB/b2/BARRIER_MAP.md --allow
  ```

- [ ] **Step 2: Scan and clean them.** Run `censor_scan.py --show` with the private terms, reword each hit by the Task 0
  rule, and write one `reworded` row per file and category, carrying the original and final md5s.
- [ ] **Step 3: Write `obstructions.toml`.** There is one `[[obstruction]]` per CORE v18.4 standing obstruction, 12 in all:
  (W), AH, Deuring–Heilbronn, Two scales, Theorem A, Pole budget, (Precision), (Sign source over Z), (Phase), (Reach),
  (Derived sign lost), and the ESC-1/SQ-1/SQ-2 clause.
  - The ids are short slugs (`W`, `AH`, `DH-direction`, `two-scales`, `theorem-A`, `pole-budget`, `precision`,
    `sign-source-Z`, `phase`, `reach`, `derived-sign-lost`).
  - Each `statement` quotes the obstruction's first sentence.
  - Each `source` is `core/CORE.md (<name>) bullet`. Since the anchor grammar has no "bullet" head, it is written as
    `core/CORE.md Item (<name>)`.
- [ ] **Step 4: Draft the KT rows in an internal scratch file, NOT yet in `kts.toml`.** There is one `[[kt]]` per KT_INDEX
  row, KT1–KT82. A KT whose round has no record fails `check_refs`, so each family task moves its own rows into `kts.toml`:
  - `round` is the census id;
  - `summary` is the row's pass/fail protocol cell (≤ 12 words);
  - `source` is `core/KT_INDEX.md KTnn`.
  - Paper KTs 1–13 take `round = "PAPER"`.
- [ ] **Step 5: Build.** `build.py` must be OK with the 12 obstructions and the core documents, and no KT rows yet.
- [ ] **Step 6: Commit the core documents, the ledger rows and obstructions.toml.**

### Tasks 2–11: one family per task

Each task follows the **family procedure** below, with the rounds and specifics listed in its row.

**The family procedure (the same for every family):**
1. Add the family to `families.toml` (id, title, summary, origin, order) from the census table.
2. For each round:
   - list the canonical-tier files in the round's folder;
   - stage them with `stage.py` (paths relative to `$RH_TEAM/<dir>`);
   - for the rounds marked Ext, stage nothing and use `external`.
3. Scan, reword (Task 0 rule) and write the ledger rows. Then set each reworded document's `md5_published` to its new md5,
   leaving `md5_original` as staged.
4. Write `approaches/<ID>.toml` for each round:
   - `question` comes from the PLAN's opening;
   - `verdict` comes from the gate's verdict section, anchored by section;
   - `established` holds one claim per gate "what the round established" item, with the gate's own labels mapped to the six
     labels and the scope quoted;
   - `open_items` comes from the gate;
   - `obstructions` are the CORE ids the gate cites;
   - `kt` comes from the census;
   - `evidence` lists the staged files, and `reviews` lists the staged REVIEW files;
   - `lean` lists the registry ids the gate names.
5. Add the family's KT rows to `kts.toml`.
6. Run, in order:
   - `build.py` (it must be OK);
   - `census_check.py --family <family id>` (it must be OK);
   - `build.py --rh-mentions <scratch file outside the repo>`.
7. Send the auditor the family's commit-to-be: the records, the ledger rows, the mentions list and a 3-document sample. The
   auditor checks fidelity (no claim stronger than its source), labels, anchors and the censoring.
8. Apply the auditor's findings. Then commit `record: <family> family (N rounds)` with the one trailer.

| Task | family (order) | rounds (census ids) | specifics |
|---|---|---|---|
| 2 | `rk` (12) | RK-1 … RK-5 | **Pilot.** RK-1 is CLOSED-NO, and RK-2..5 are HELD-OPEN. RK-2's row C is published: add `external` (zenodo.24053448) and keep its gate. The auditor's review of this family calibrates the procedure before Task 3 |
| 3 | `wall` (5) | WALL-1 … WALL-9, TAGTEAM | KT14–KT64 rows; TAGTEAM is CLOSED-NO |
| 4 | `transfer` (6) | FF-1, WW-1, QC-1, CX-1, KF-1 | KF-1's gate ee846613 gets `earlier_md5 = ["4b2c9313…"]`, the full md5 from CORE's citation (Review Focus 3). QC-1 cites bb babd3fd6 the same way |
| 5 | `density` (7) | LV-1, MQ-1, CE-1, PAR-1 | CE-1 has `external` (its Zenodo DOI). PAR-1 is HELD-OPEN and its gate is "proposed": quote it as proposed |
| 6 | `synthesis` (8) | SYN-1, AUDIT-1104, BARRIER-MAP | BARRIER-MAP cites `core/BARRIER_MAP.md` (Task 1) |
| 7 | `heatflow` (9) | DQ-1, DHZ-1 | DQ-1 has no single gate: its verdict anchors to the auditor's final DQ-1 review section |
| 8 | `surface` (10) | ESC-1, HE-THETA, HAR-1, NIP-1, SQ-1, SQ-2 | KT79–KT82 rows |
| 9 | `orth` (11) | ORTH-1, ORTH-2 | HELD-OPEN |
| 10 | `gate0` (4) | PHASE0-B, PHASE0-C, GATE0, HODGE-1, Q2-FF, RR-SQUARE, SEMILOCAL, THM-N, SCALE-1, LY-1, TWOLEG, LEFSCHETZ, BRIDGE, SEARCH-2, PAPER | Q2-FF and RR-SQUARE live in the auditor's tree: no copies; `external` to the riemann-hypothesis-lean v1.0 record. PAPER is `external` (zenodo.23382261), with KT1–KT13 |
| 11 | `adjacent` (13) | DBN-BOUNDS, RSC0, MORI, LAMBDA-CHI, Y1-LADDER, RK2-FLOORS, ZERO-LADDER, CLASS-NUMBER-ARC | Mostly `external`. CLASS-NUMBER-ARC is one entry linking boundaries-of-class. ZERO-LADDER records h11000 (granted) and the h280000 campaign as it stands at release |

### Task 12: Completeness, and the auditor's release-sample review

- [ ] **Step 1.** Run `census_check.py` with no filter, which must be OK: every census round has a record, and every staged
  document is cited.
- [ ] **Step 2.** Run `build.py --check --release` with the private terms, and `censor_scan.py --self-test` with the private
  fixture. All must be OK.
- [ ] **Step 3.** Send the auditor the whole-record package: the ledger, a random 10% document sample drawn by the auditor, and
  the full `--rh-mentions` list. The auditor's PASS is the precondition for Plan 3.
- [ ] **Step 4.** Commit any fixes, one commit per finding group, with the one trailer.

## After this plan

- **Plan 3.** The v1.2.0 release. It needs the author's word and a fresh Zenodo token.
- **Plan 4.** The Explorer tab in Arda.

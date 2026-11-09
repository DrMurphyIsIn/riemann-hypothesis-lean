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
    _kept_for_note(record)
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
    terms.write_text("zz\tsomething\n", encoding="utf-8")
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


# --- bb REVIEW_PLAN1 I-3: generic gaps, escaped JSON, zero-width characters, wrapped lines
GAPS = [
    ("ii", "/home/someone/x"), ("ii", "/var/folders/ab/cd"), ("ii", "$HOME/notes"), ("ii", "the -Users-someone-repo dir"),
    ("ii", '"path": "\\/Users\\/someone\\/x"'), ("ii", "/Us​ers/someone/x"), ("ii", "the mirkwood-socks dir"),
    ("iii", "ZENODO_TOKEN=abcdefgh12345678"), ("iii", "token: abcdefgh12345678"), ("iii", "AKIAABCDEFGHIJKLMNOP"),
    ("iii", "xoxb-1234-abcd"), ("iii", "AIza" + "A" * 35), ("iii", "eyJhbGciOiJIUzI1NiJ9.payload"),
    ("iv", "run wf_abc12345-xyz"), ("iv", "agent-0123456789abcdef"), ("iv", "toolu_01ABCDEFGHIJ"),
]


@pytest.mark.parametrize("cat,text", GAPS)
def test_generic_gaps_are_caught(record, cat, text):
    _plant(record, text)
    errors, _ = censor_scan.check(record)
    assert any(f"category ({cat})" in e for e in errors), (text, errors)


def test_name_wrapped_across_lines_is_caught(record, tmp_path):
    _plant(record, "reviewed by Jane\nExample, later")
    terms = tmp_path / "terms.tsv"
    terms.write_text("vi\tJane Example\n", encoding="utf-8")
    errors, _ = censor_scan.check(record, terms)
    assert any("category (vi)" in e and "docs/r1/NOTE.md:3" in e for e in errors), errors


# --- bb REVIEW_PLAN1 I-4: a kept row allows one occurrence, in its context
def _kept_for_note(record):
    hits, _ = censor_scan.scan(record)
    h = [x for x in hits if x.file == "docs/r1/NOTE.md"]
    assert len(h) == 1, h
    _ledger(record, ["docs/r1/NOTE.md", h[0].category, "kept", h[0].digest, "-", "-"])


def test_kept_row_does_not_allow_a_new_occurrence(record):
    p = _plant(record, "see /Users/someone/work/notes.md")
    _kept_for_note(record)
    assert censor_scan.check(record)[0] == []
    p.write_text(p.read_text(encoding="utf-8") + "\nLater, a different note: /Users/someone/work/notes.md\n",
                 encoding="utf-8")
    assert any("category (ii)" in e for e in censor_scan.check(record)[0])


def test_kept_row_does_not_allow_a_repeated_line(record):
    p = _plant(record, "see /Users/someone/work/notes.md")
    _kept_for_note(record)
    p.write_text(p.read_text(encoding="utf-8") + "\nsee /Users/someone/work/notes.md\n", encoding="utf-8")
    assert any("category (ii)" in e for e in censor_scan.check(record)[0])


# --- bb REVIEW_PLAN1 Q3: a private must-fail fixture proves every private pattern still fires
def test_private_terms_self_test(tmp_path):
    terms = tmp_path / "terms.tsv"
    terms.write_text("# x\nvi\tJane Example\nvi\tJohn Other\n", encoding="utf-8")
    fixture = tmp_path / "fixture.txt"
    fixture.write_text("Jane Example\n", encoding="utf-8")
    errors = censor_scan.self_test(terms, fixture)
    assert errors and all("line 3" in e for e in errors) and not any("John" in e for e in errors), errors
    fixture.write_text("Jane Example\nJohn Other\n", encoding="utf-8")
    assert censor_scan.self_test(terms, fixture) == []


# --- Plan 2 Task 5: category (vii), third-party licensed code removed from a published copy (e.g. an AGPL excerpt)
def test_licence_category_is_a_ledger_category(record):
    p = record / "docs/r1/GATE_R1.md"
    _ledger(record, ["docs/r1/GATE_R1.md", "vii", "reworded", "-", "0" * 32, censor_scan.md5_file(p)])
    assert censor_scan.check(record)[0] == []


# --- U2/U1 sweep (bb D-1): (viii) internal operating detail removed, (ix) the user's messages paraphrased; no pattern
@pytest.mark.parametrize("cat", ["viii", "ix"])
def test_u2_u1_categories_are_ledger_categories(record, cat):
    p = record / "docs/r1/GATE_R1.md"
    _ledger(record, ["docs/r1/GATE_R1.md", cat, "reworded", "-", "0" * 32, censor_scan.md5_file(p)])
    assert censor_scan.check(record)[0] == []


@pytest.mark.parametrize("cat", ["viii", "ix"])
def test_u2_u1_categories_have_no_pattern(cat):
    assert censor_scan.PATTERNS[cat] == []

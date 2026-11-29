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


# --- bb REVIEW_PLAN1 I-1: line-number anchors in disguise; only item references are anchors
@pytest.mark.parametrize("src", [
    "r1/GATE_R1.md :45", "r1/GATE_R1.md :45-50", "r1/GATE_R1.md #L45", "r1/GATE_R1.md L45-L50",
    "r1/GATE_R1.md §2 :45", "r1/GATE_R1.md ll. 45-50", "r1/GATE_R1.md l.45", "r1/GATE_R1.md (45)",
])
def test_disguised_line_anchors_fail(record, edit, src):
    edit(record / R1, 'source = "r1/GATE_R1.md §2.1"', f'source = "{src}"')
    errs = errors_of(record)
    assert any("line number" in e for e in errs), errs


@pytest.mark.parametrize("src", [
    "r1/GATE_R1.md §2.1", "r1/GATE_R1.md §2.1 item 3", "r1/GATE_R1.md Table 1 row D2", "r1/GATE_R1.md Lemma W-1",
    "r1/GATE_R1.md I-4", "r1/GATE_R1.md (ii)", "r1/GATE_R1.md KT-RK5 item 0c", "r1/GATE_R1.md Theorem M",
])
def test_item_anchors_pass(record, edit, src):
    edit(record / R1, 'source = "r1/GATE_R1.md §2.1"', f'source = "{src}"')
    assert errors_of(record) == []


def test_free_text_item_fails(record, edit):
    edit(record / R1, 'source = "r1/GATE_R1.md §2.1"', 'source = "r1/GATE_R1.md somewhere near the end"')
    assert any("not an item reference" in e for e in errors_of(record))


# --- bb REVIEW_PLAN1 I-2: overclaims the first guard let through
OVERCLAIMS = [
    "Without assuming GRH, we prove RH.",
    "With no extra hypothesis, RH is proved.",
    "Theorem A, together with Lemma B, gives RH.",
    "This implies RH.",
    "RH follows from Theorem 3.",
    "Every nontrivial zero of ζ lies on the critical line.",
    "The proof of RH, which would interest anyone, is complete.",
    "If one reads §4 carefully, RH is proved.",
    "GRH is proved for every ζ_K.",
    "Nothing here is progress on RH, but Theorem 2 proves RH.",
]


@pytest.mark.parametrize("claim", OVERCLAIMS)
def test_overclaims_fail(record, edit, claim):
    edit(record / R1, CLAIM, f'text = "{claim}"')
    assert any("claims RH" in e for e in errors_of(record)), claim


@pytest.mark.parametrize("ok", [
    "If the windows exist, then RH holds.",
    "Every zero with 0 < Im ρ ≤ 8000 is on the line.",
])
def test_scoped_statements_pass(record, edit, ok):
    edit(record / R1, CLAIM, f'text = "{ok}"')
    assert errors_of(record) == []


def test_every_rh_sentence_goes_on_the_review_list(record, edit, tmp_path):
    edit(record / R1, CLAIM, 'text = "Nothing here proves RH. The barrier holds at two heights."')
    out = tmp_path / "mentions.tsv"
    assert build.run(record, rh_mentions=out) == 0
    rows = out.read_text(encoding="utf-8").splitlines()
    assert any(r.endswith("\tNothing here proves RH.") and r.startswith("approach R1") for r in rows), rows
    assert not any("two heights" in r for r in rows)


# --- bb REVIEW_PLAN1 I-5: md5_original is tied to the ledger
def _set_md5_original(record, value):
    p = record / R1
    s = p.read_text(encoding="utf-8")
    i = s.index('md5_original = "') + len('md5_original = "')
    p.write_text(s[:i] + value + s[i + 32:], encoding="utf-8")


def _ledger_row(record, orig, pub):
    (record / "CENSOR_LEDGER.tsv").write_text(
        "file\tcategory\taction\tdigest\tmd5_original\tmd5_published\n"
        f"docs/r1/GATE_R1.md\tii\treworded\t-\t{orig}\t{pub}\n", encoding="utf-8")


def _gate_md5(record):
    import hashlib
    return hashlib.md5((record / "docs/r1/GATE_R1.md").read_bytes()).hexdigest()


def test_md5_original_without_ledger_row_fails(record):
    _set_md5_original(record, "a" * 32)
    assert any("no reworded row" in e for e in errors_of(record))


def test_reworded_row_for_unchanged_document_fails(record):
    _ledger_row(record, "a" * 32, _gate_md5(record))
    assert any("md5_original" in e and "reworded" in e for e in errors_of(record))


def test_reworded_row_with_other_md5s_fails(record):
    _set_md5_original(record, "a" * 32)
    _ledger_row(record, "b" * 32, _gate_md5(record))
    assert any("md5_original" in e for e in errors_of(record))


def test_matching_reworded_row_passes(record):
    _set_md5_original(record, "a" * 32)
    _ledger_row(record, "a" * 32, _gate_md5(record))
    assert errors_of(record) == []


# --- bb REVIEW_PLAN1 (bfcb25cf) F-1: more overclaim forms; F-2: two false positives; minor: (R-3a) labels
F1_OVERCLAIMS = [
    "RH is therefore true.",
    "RH is a theorem.",
    "RH: PROVED.",
    "RH now follows.",
    "The Riemann conjecture holds.",
    "Riemann's conjecture is proved.",
    "All zeros of ζ lie on Re s = 1/2.",
    "All nontrivial zeros have real part one half.",
]


@pytest.mark.parametrize("claim", F1_OVERCLAIMS)
def test_f1_overclaims_fail(record, edit, claim):
    edit(record / R1, CLAIM, f'text = "{claim}"')
    assert any("claims RH" in e for e in errors_of(record)), claim


@pytest.mark.parametrize("claim", ["The Riemann conjecture holds.", "All nontrivial zeros have real part one half."])
def test_f1_synonyms_are_listed(claim):
    data = {"families": [], "approaches": [], "obstructions": [], "kts": [{"id": "K", "summary": claim}]}
    assert build.rh_mentions(data) == [("kill test K summary", claim)]


# 2026-11-29: the Lean identifier form (CALIBRATION's grh-lean entry) is LISTED for the auditor, and is not a claim.
@pytest.mark.parametrize("text", ["Its theorem riemannHypothesis : RiemannHypothesis builds.",
                                  "Mathlib's RiemannHypothesis is the statement."])
def test_lean_identifier_form_is_listed(text):
    data = {"families": [], "approaches": [], "obstructions": [], "kts": [{"id": "K", "summary": text}]}
    assert build.rh_mentions(data) == [("kill test K summary", text)]
    assert build.rh_claims(text) == []


@pytest.mark.parametrize("ok", ["No proof of RH is claimed.", "A proof of RH would need a sign source."])
def test_f2_statements_pass(record, edit, ok):
    edit(record / R1, CLAIM, f'text = "{ok}"')
    assert errors_of(record) == []


def test_parenthesised_label_anchor_passes(record, edit):
    edit(record / R1, 'source = "r1/GATE_R1.md §2.1"', 'source = "r1/GATE_R1.md (R-3a)"')
    assert errors_of(record) == []


# --- bb REVIEW_PLAN1 (eb770f5e) minor: the noun-form modal guard is narrowed to a/any/no + modal + a need-type verb
@pytest.mark.parametrize("claim", [
    "The proof of RH may be found in §3.",
    "Our proof of RH might surprise readers.",
    "This proof of RH could be checked in Lean.",
])
def test_noun_modal_overclaims_fail(record, edit, claim):
    edit(record / R1, CLAIM, f'text = "{claim}"')
    assert any("claims RH" in e for e in errors_of(record)), claim


@pytest.mark.parametrize("ok", ["Any proof of RH would require a sign source.", "No proof of RH could avoid the archimedean place."])
def test_noun_modal_need_statements_pass(record, edit, ok):
    edit(record / R1, CLAIM, f'text = "{ok}"')
    assert errors_of(record) == []


# --- Plan 2 Task 4: the record cites earlier revisions by 8-hex md5 prefix (e.g. KF-1's recorded gate 4b2c9313)
@pytest.mark.parametrize("value,ok", [("4b2c9313", True), ("4b2c9313" + "0" * 24, True), ("4b2c931", False), ("4B2C9313", False)])
def test_earlier_md5_accepts_prefix_or_full(record, edit, value, ok):
    edit(record / R1, 'md5_original = "', f'earlier_md5 = ["{value}"]\nmd5_original = "')
    errs = errors_of(record)
    assert (errs == []) == ok, errs


def test_external_records_render_neutrally(record, edit):
    # bb A-R35: `external` lists the team's publications and audited third-party records alike, so it renders neutrally
    edit(record / R1, "lean = []", 'lean = []\nexternal = ["doi:10.5281/zenodo.1"]')
    assert build.run(record) == 0
    md = (record / "SURVEY.md").read_text(encoding="utf-8")
    assert "*External records:* doi:10.5281/zenodo.1" in md
    assert "Published elsewhere" not in md


# --- bb REVIEW_RELEASE_SAMPLE RS-1: censoring artefacts are reproducible by the rules and still malformed; the build lints them
@pytest.mark.parametrize("bad, needle", [
    ("driven by [local path] replay tools]/bin/run.py", "half-consumed placeholder"),
    ("in [scratch directory] UUID>/scratch directory", "UUID>"),
    ("either `[Arda checkout]` or `[Arda checkout]`", "collapsed placeholders"),
    ("run from [the shared Arda checkout] worktree]/x", "half-consumed placeholder"),
    ("checked by [nanoda 37cb87b7 binary] build]/nanoda", "half-consumed placeholder"),
])
def test_malformed_placeholders_fail(record, bad, needle):
    gate = record / "docs/r1/GATE_R1.md"
    gate.write_text(gate.read_text(encoding="utf-8") + "\n" + bad + "\n", encoding="utf-8")
    assert any(needle in e for e in errors_of(record))


def test_wellformed_placeholders_pass(record):
    assert not any("placeholder" in e for e in errors_of(record))

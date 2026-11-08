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

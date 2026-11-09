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


def test_family_scope_follows_the_records_folders(record):
    # Documents live under the round's internal folder name, not its census id ("RK-3" -> rk3/). The family run
    # must still find an uncited document in a folder that the family's records use.
    src = (record / "survey/approaches/R1.toml").read_text(encoding="utf-8").replace('id = "R1"', 'id = "R-2"')
    (record / "survey/approaches/R1.toml").unlink()
    (record / "survey/approaches/R-2.toml").write_text(src, encoding="utf-8")
    kts = (record / "survey/kts.toml").read_text(encoding="utf-8").replace('round = "R1"', 'round = "R-2"')
    (record / "survey/kts.toml").write_text(kts, encoding="utf-8")
    _census(record, [("R-2", "F1", "CLOSED-NO")])
    assert census_check.check(record, family="F1") == []
    (record / "docs/r1/EXTRA.md").write_text("x\n", encoding="utf-8")
    assert any("EXTRA.md" in e and "not cited" in e for e in census_check.check(record, family="F1"))


def test_source_pinned_in_no_record_fails(record):
    # bb C-R1: a document cited as a source but listed in no record's evidence or reviews has no md5 pin anywhere;
    # "cited" alone must not hide that
    _census(record, [("R1", "F1", "CLOSED-NO")])
    (record / "docs/r1/REVIEW_R1.md").write_text("# REVIEW_R1\n\n## 1. Verdict\n\nPASS.\n", encoding="utf-8")
    p = record / "survey/approaches/R1.toml"
    p.write_text(p.read_text(encoding="utf-8").replace('source = "r1/GATE_R1.md §2.1"', 'source = "r1/REVIEW_R1.md §1"'),
                 encoding="utf-8")
    assert any("REVIEW_R1.md" in e and "pinned in no record" in e for e in census_check.check(record))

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

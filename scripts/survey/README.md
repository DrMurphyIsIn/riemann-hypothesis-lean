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

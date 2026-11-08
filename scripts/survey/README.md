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
The scan's messages never print the matched text; `--show` does, for local use only. A kept row's digest covers the hit and up to 40 characters
either side, and each kept row allows exactly one occurrence, so an added occurrence elsewhere is a new hit. The
scan reads each line with zero-width characters removed and JSON's escaped slashes read as plain slashes, and also
reads each pair of adjacent lines joined, so a name or path wrapped across a line break is still caught.

A reworded document carries two md5s in its record: `md5_original`, the one the internal reviews cite, and
`md5_published`. The build requires every such pair to match the document's `reworded` ledger rows, one per
category, each carrying the file's original and final md5s. A document whose two md5s are equal must have no
reworded row.

The patterns that would themselves disclose something, such as people's real names, are kept in a private terms file
outside the repository and passed with `--private-terms` or `$SURVEY_PRIVATE_TERMS`. CI does not have that file, so it
runs the generic scan only. A release build runs locally with `build.py --check --release`, which refuses to run
without the file. `censor_scan.py --self-test FIXTURE` checks that every private pattern still fires
on a private must-fail fixture, kept beside the terms file, which holds one planted string per pattern.

## The RH sentences

The build refuses any record that claims RH. A claim is excused only by a guard in its own clause:
- a negation on its verb ("does not prove RH"), or a negative subject ("Nothing here proves RH");
- a modal ("would imply RH");
- a clause that opens with a conditional ("If X, then RH holds");
- an equivalence ("RH holds iff ...").

Zero-location statements are claims too, unless they carry a finite range ("every zero with 0 < Im ρ ≤ 8000").

This is a backstop. `build.py --rh-mentions FILE` lists every sentence that mentions RH, guarded or not, for the
auditor to read.

## Writing the records

Each record follows the auditor's rules. A label is the weakest link: an entry carries the label of its weakest component, or it
is split into entries that each carry their own label. A proof given only as a sketch stays NOT-A-PROOF, even when the auditor
found it sound. A kill test's one-line summary keeps the index row's conditions and status: conditional on RH or QRH, scoped,
restricted, folded, or "a calibration, not a kill test".

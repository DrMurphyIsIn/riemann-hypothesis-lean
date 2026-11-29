# The RH record and approaches survey: design (2026-11-08)

Status: design approved section by section in conversation on 2026-11-08. This file is the written spec, and it needs the
author's review before an implementation plan is written.

**The Riemann Hypothesis is open, and nothing described here proves it.** The development repository's flag
`conjecture1_proved` is `False`, and every artifact this design produces carries that value and checks it.

2026-11-29: the dataset headline now reads 'This dataset does not claim that the Riemann Hypothesis is proved …' (see build.py STATEMENT); one external artefact recorded in CALIBRATION states RH as a theorem, at its pin and under stated limits.

## 1. What this is for

The programme has run many rounds of attack on RH since the Sept-16 "RH ROUTES A–D" roadmap. Every one of them closed NO or
is held open, and each left behind plans, kill tests, pre-registrations, memos, gates and the auditor's reviews. That record
lives only in an internal working tree. The roadmap that started it is public (in the Arda repository) but stopped being
current within weeks.

The goal is to codify the survey of approaches, bring it up to date from the internal record, publish the record itself, and
show it in the Telperion Registry Explorer, so that the whole effort survives in a form a reader can check:

- what was tried, in which family, and when;
- what each attempt established, with its exact strength (proved, certified, calibration, conditional, equivalence, or not a
  proof at all);
- where it stopped, and which of the recorded obstructions it stopped at;
- the documents behind every one of those statements, identified by md5.

Success means that a reader who has never seen the internal tree can start at the Explorer, pick any approach, read its
verdict, follow a link to the gate document that decided it, and confirm that the published file is the one cited.

### What the author decided (2026-11-08)

- **Source:** the Sept-16 Routes A–D roadmap and its research JSON, brought up to date from the internal record: the CORE
  obstruction list (v18.4), the kill-test index KT_INDEX (v.16), the barrier map, and every round's gate.
- **Depth:** the full record, published, meaning the internal memos, gates and reviews themselves, cleaned of private
  material by a censor pass on every document.
- **Home:** this repository, in a new `record/` directory, released as v1.2.0 with a Zenodo DOI. Arda's Explorer gains a tab
  built from the dataset that links into this repository.
- **Approach:** a structured dataset (TOML records validated against a schema), from which the readable survey and the
  Explorer's data are generated. The alternatives considered were a prose-first Markdown survey with extracted blocks, and
  approaches as nodes in the Telperion missions registry.

## 2. The dataset

### 2.1 Layout

```
record/
  survey/
    base/                     the Sept-16 roadmap and research JSON, copied unchanged except for the censor pass
    approaches/<id>.toml      one file per approach (round)
    obstructions.toml         the CORE obstruction list, one entry per obstruction
    kts.toml                  the kill-test index, one entry per kill test
    families.toml             the grouping layer: Routes A–D first, then the later families
    schema.json               JSON Schema for all four record kinds
  docs/<round>/...            the cleaned internal documents (section 3)
  CENSOR_LEDGER.tsv           one row per rewording (section 3.3)
  SURVEY.md                   GENERATED from the TOML; never edited by hand
  survey.json                 GENERATED; the file the Explorer pins
scripts/survey/
  build.py                    TOML -> SURVEY.md + survey.json, with every check in 2.4
  censor_scan.py              the scanner of section 3.3
  tests/                      the tests of section 6
```

### 2.2 The base layer

The roadmap (`telperion/docs/RH_ROUTES_ROADMAP_2026-09-16.md`) and its JSON
(`telperion/docs/research/RH_ROUTES_RESEARCH_2026-09-16.json`) are copied from Arda at commit
`af4fde8972eb6d4e78c7d9a95933b18b81adf52d` into `record/survey/base/`, with their source commit and md5 recorded in
`families.toml`. They are not rewritten. Routes A (reverse-Dyson), B (positivity: Weil / Li), C (de Bruijn–Newman) and
D (spectral) become the first four families, keeping the roadmap's difficulty classes (mechanical, engineering,
hard-known-shape, open-research, rh-hard-wall). The survey is brought up to date by adding approach records that point back
to the route they grew from, so the Sept-16 view stays readable as it stood.

### 2.3 Record kinds

**Family** (`families.toml`): `id`, `title`, `summary`, `origin` (a roadmap route, or the round that opened the family),
`order`. The later families are fixed by the census (section 5, step 2). The provisional list is: the one-clause wall
programme; function-field and positivity transfers; the heat-flowed quasicrystal; the arithmetic-surface sign source
(Hodge index, pairings, squares); the orthogonal assaults; the window and height-scale rounds; and kernel-checked adjacent
targets.

**Approach** (`approaches/<id>.toml`), one per round:

| field | content |
|---|---|
| `id`, `title`, `family`, `dates` | identity; `dates` is opened / closed (ISO dates) |
| `question` | the one-paragraph question the round asked |
| `status` | exactly one of `CLOSED-NO`, `HELD-OPEN`, `OPEN`, `ADJACENT-RESULT` |
| `kt` | the kill-test id(s) the round was scored against |
| `obstructions` | the CORE obstruction ids the round closed at |
| `verdict` | the gate's verdict, with a `source` anchor |
| `established` | a list of claims; each has `text`, `label`, `scope`, `source` |
| `open_items` | a list; each has `text` and `source` |
| `tracks` | nested entries for a round's tracks (for example RK-5's D2 and W), each with its own `verdict`, `established`, `open_items` |
| `evidence` | a list of `{path, md5_published, md5_original}` into `record/docs/` |
| `reviews` | the auditor's reviews, as `{path, md5_original}` |
| `lean` | the Telperion registry node ids the round touched |
| `external` | a DOI or a URL, for rounds already published elsewhere (3.1) |
| `related`, `supersedes` | approach ids |

`label` is exactly one of: `PROVED` (a proof, audited, within its stated scope), `CERTIFIED` (an interval-arithmetic or
kernel certificate), `CALIBRATION` (a computation at named heights or parameters, not uniform), `CONDITIONAL` (on named
hypotheses, listed in `scope`), `EQUIVALENCE` (restates what is open), `NOT-A-PROOF` (a research note or a negative read).
These are the labels the README already uses.

**The fidelity rule.** Every `verdict`, every `established` claim and every `open_items` entry carries a `source` anchor
naming a document and an item within it (for example `rk5/GATE_RK5.md §2.1`), never a line number. Its text quotes that item
or follows it closely enough for the auditor to match the two. No record may state anything stronger than its source.

**Obstruction** (`obstructions.toml`): `id`, `title`, `statement` (quoting CORE), `source` (CORE section and version),
`closed_rounds` (computed by the build from the approach records, not hand-entered).

**Kill test** (`kts.toml`): `id` (KT1 ... KT82, KT-RK*), `round`, `summary`, `source` (KT_INDEX entry).

### 2.4 Build checks

`scripts/survey/build.py` writes SURVEY.md and survey.json only if every check passes. It exits non-zero, naming each
failure, if any of the following is untrue:

1. every record validates against `schema.json`;
2. every `evidence` path exists, and its file's md5 equals `md5_published`;
3. every cross-reference resolves: approach → family, approach → KT, approach → obstruction, `related`, `supersedes`;
4. every `verdict`, `established` and `open_items` entry has a `source` anchor naming a file that exists in `record/docs/`
   (or an `external` record for rounds published elsewhere);
5. no record's text or label claims RH, and `conjecture1_proved` is `false` at the top level of survey.json;
6. `censor_scan.py` reports no hit that is not in `CENSOR_LEDGER.tsv`.

survey.json is deterministic: sorted keys, stable ordering by family order then date, so a rebuild from the same TOML gives
the same bytes and the same md5.

## 3. The published record

### 3.1 What is published

The internal tree is about 17,300 Markdown files (260 MB), most of it agent scratch, raw outputs and pre-edit copies. The
canonical tier is about 700 files (7.4 MB): every PLAN, PREREG, PREREG_AMEND, MEMO, GATE, REVIEW, LOG, STOP_NOTE and ERRATA,
plus CORE, KT_INDEX and the barrier map, excluding pre-edit copies and output directories. That tier, after the census
confirms it, is what `record/docs/<round>/` holds, under these rules:

- **Final revisions only.** Each document is published at its final revision. The md5s of earlier revisions that are cited
  anywhere in the record are listed in the document's approach record, so a citation of an earlier revision can still be
  identified, but the earlier text is not published.
- **Already-published rounds are linked, not copied.** The Λ_χ < 9/32 publication, boundaries-of-class, the RK-2 package
  (v1.1.0 here) and the QRH / Newman material are cited by DOI in `external`. This removes about 150 files.
- **Never published:** scratch, raw data and outputs, agent transcripts, and anything about Mathlib work, which stays
  internal.

### 3.2 Censor categories

The pass extends `CENSORING.md`'s five categories with a sixth:

- (i) the private project; (ii) private paths, including `~/` and home-directory paths, temporary and scratch directories,
  and socket paths; (iii) secrets; (iv) session identifiers and links; (v) personal information;
- **(vi) identities.** People and sessions are named by role only: the auditor (bb), the contrarian session, the lead, the
  track agents. Peer auditors' real-world identities are never published, and neither is any third party's private
  correspondence.

### 3.3 The procedure, per document

1. `scripts/survey/censor_scan.py` flags candidate hits in all six categories.
2. Hits are reworded in prose only. Numbers, statements, cited md5 values and verdicts are never changed.
3. Each rewording is a row of `record/CENSOR_LEDGER.tsv`: file, category, `md5_original`, `md5_published`. As in
   CENSORING.md, the removed text is not quoted.
4. Because rewording changes a document's md5, each document has two: `md5_published` (checked by the build) and
   `md5_original` (the one the internal record and the auditor's reviews cite, so a reader can match what was reviewed).
5. The build fails on any scanner hit not in the ledger (2.4, check 6).

The scan covers everything under `record/`. Files outside it (this spec, the scripts and their tests, which plant
category hits on purpose as must-fail controls) are not part of the published record and are not scanned.

The auditor reviews the ledger and a sample of documents before release. Publishing is the author's decision.

## 4. The Explorer tab (Arda)

### 4.1 Data: a pinned copy

The Explorer does not fetch the survey live. Arda vendors `telperion/explorer/data/survey.json` beside
`telperion/explorer/data/survey.source.json`, which records the repository, the tag (`v1.2.0`), the release-asset URL and
the md5. `telperion/explorer/sync_survey.py --tag <tag>` downloads the release asset, checks its md5 and rewrites both files.
This keeps the page static and reproducible, as registry.json and plots.json already are, and a later change in this
repository cannot change the page silently.

### 4.2 Build checks

`telperion/explorer/build.py` refuses to build if:

- the vendored survey's md5 differs from `survey.source.json`;
- the survey's `conjecture1_proved` is not `false`;
- any `lean` node id in the survey is not in registry.json.

Each survey card links to its registry nodes, and each registry node gains a back-link listing the approaches that touched
it.

### 4.3 The tab: "The survey" (eleventh tab)

Lettered sections, as in the other tabs:

- **A. Not claimed, first.** RH is open; every approach closed NO or is held open; what each label means.
- **B. The map.** Families as columns (Routes A–D, then the later families), approaches as chips coloured by status, time
  running down the page; filters by status, family and label.
- **C. Approach cards.** The question, the verdict, the scoped claims with their labels, the open items, the KT and CORE
  obstruction, links to the published documents at the tag (for example
  `https://github.com/DrMurphyIsIn/riemann-hypothesis-lean/blob/v1.2.0/record/docs/rk5/GATE_RK5.md`) with their md5s, and the
  registry nodes.
- **D. The obstructions.** The CORE list, each entry with the rounds that closed against it.
- **E. Adjacent results.** The durable results (Λ_χ < 9/32, h ≤ 3500, the de Bruijn–Newman bounds, QRH, the RK-2 floors, the
  zero ladder) with their DOIs, kept apart from the approaches so that none is read as RH progress.
- **F. Use the data yourself.** The DOI, a survey.json download link, and the schema in brief.

2026-11-29: the dataset headline now reads 'This dataset does not claim that the Riemann Hypothesis is proved …' (see build.py STATEMENT); one external artefact recorded in CALIBRATION states RH as a theorem, at its pin and under stated limits.

Files touched in Arda: the two data files and `sync_survey.py`; one tab in `src/index.html`, `src/explorer.js` and
`src/explorer.css`; `build.py`; `tests/test_explorer_build.py`; a paragraph in the Explorer README. The existing
`explorer-rebuild.yml` workflow rebuilds the page. Nothing outside the Explorer changes.

## 5. Sequencing

1. **Tooling.** On branch `record/survey-v1.2` of this repository: `schema.json`, `build.py` and `censor_scan.py`, test-first
   (section 6), then the base layer (2.2).
2. **Census.** One list of every round: its directory, gate, KT, status and family, cross-checked against CORE and KT_INDEX
   so that nothing is missing before any record is written. The author reviews the list; it also fixes the later families
   and the canonical-tier file list.
3. **Approach records, family by family.** Written by the lead under the fidelity rule (2.3). The auditor reviews each
   family's records against their sources for overclaiming.
4. **Cleaned documents.** Copy the canonical tier, scan, reword, write the ledger. The auditor reviews the ledger and a
   sample.
5. **Release v1.2.0.** CHANGELOG, CITATION, README §12 "The record", Zenodo metadata; the tag; the GitHub release with
   survey.json as an asset; a Zenodo new version of the concept DOI 10.5281/zenodo.23352050. Every public step is the
   author's word, and the Zenodo step needs a fresh token from the author.
6. **Explorer PR in Arda**, after the tag exists: sync the pinned copy, then the tab and its tests. Merging is the author's
   word.

**Status as at the release date.** Records reflect the state on the release date. A later hold/close decision on a held-open
round is published as a v1.2.x point release. RK-5's hold/close decision is the author's and is needed before release;
until then its record reads "gate NO; HELD-OPEN pending decision".

No step needs Lean, so the zero-ladder campaign's Lean slots are unaffected. Nothing is public before step 5.

## 6. Testing

Every check has a must-fail control. The survey build must refuse:

- a record with a wrong `md5_published`;
- a dangling cross-reference (an unknown KT, obstruction, family or approach id);
- a record whose text or label claims RH, and a survey.json whose `conjecture1_proved` is not `false`;
- a claim with no `source` anchor, or an anchor naming a missing file;
- a planted `/Users/...` path (and one planted hit in each other category) that is not in the ledger;
- a record that fails the schema (an unknown `status` or `label`).

It must also pass a determinism test: two builds from the same TOML give byte-identical survey.json.

The Explorer build must refuse a tampered survey.json (md5 mismatch) and a survey `lean` id absent from registry.json, and
every existing Explorer test must still pass.

## 7. Out of scope

- Any new mathematics, any new run, any change to a verdict.
- Publishing intermediate revisions, raw outputs or transcripts.
- Anything about Mathlib work.
- Changing the existing ten Explorer tabs beyond the registry-node back-links.

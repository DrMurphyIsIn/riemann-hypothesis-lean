# Changelog

## v1.3.1 (2026-12-13)

This release corrects the wording of claims about the zeros of ζ up to finite heights, and of claims about
some of the vendored Telperion tool's numerical inputs. They were found by an audit in December 2026, made in
a session separate from the one that wrote the code.

1. The vendored Telperion documents called the height-100 and box results "kernel-verified" and "VERIFIED IN
   THIS BOX". The theorems they name are implications from an Arb boundary hypothesis. So, by Telperion's
   Lean check of the full-width [0, 100] box (real part from 10⁻⁶ to 1 − 10⁻⁶) and the [100, 150] band in its
   trusted environment (a kernel proof that each theorem's hypothesis hArb cannot be satisfied), and by a
   reading for the [2/5, 3/5] × [0, 100] box, for [10, 35] and for the released builds themselves, they say
   nothing about ζ. The released library does not build in that environment (Lean v4.35.0, Mathlib
   56a00585): the first failure in each of two of its modules is at one of four proof steps that use two
   Mathlib lemmas whose statements have changed, and whether all four steps fail was not measured. With those
   four proof-step tokens changed, and every statement and definition unchanged, it builds, and the five
   theorems the check printed (among them both box theorems) use only the three standard axioms.
   The development repository recorded this on
   2026-09-12 and suspended the claims; the release did not carry that record. By a reading of those files
   (not yet checked in a trusted environment), every zero up to height 1000 is on the line by two other
   theorems of the development repository with no hypotheses, which the documents now name. Two documents
   also called a count of five on-line zeros "the first kernel-verified on-line nontrivial-zero count"; the
   theorem behind that count takes ten enclosure hypotheses: one document now says it is conditional, and
   the other, a history file, keeps its heading as first written, with a dated note under it.
2. The record called the ladders to heights 280,000, 600,000 and 640,000 "certified", "kernel-certified" and
   "with Arb enclosures as discharged hypotheses". Each is an implication from one band hypothesis per segment
   of height 1000, and above height 8000 no Lean theorem discharges them. They now say "conditional on
   undischarged band hypotheses". The survey's entry for a capstone to 280,000, which the entry itself says
   was not published, is marked not established.
   The two base-layer documents of 2026-09-16 are verbatim copies and stay unchanged; a note beside them,
   `record/survey/base/NOTE_v1.3.1.md`, says which of their words do not hold.
3. "Zeros up to height 8000" named the implication `ladder_h8000_of_bands`. It now names the theorem with no
   hypotheses, `Arb4_h8000.all_nontrivial_zeros_up_to_height_8000`. That reading of those files has not yet
   been checked in a trusted environment.
4. Twelve places in the vendored Telperion documents and docstrings described a number the caller supplies,
   or a float search, as "certified", "rigorous" or "optimal", and one record line labelled float-point
   evaluations "ARB". No theorem and no proof number rests on them. They now say what the code does:
   - a caller's bound is a hypothesis the emitter does not check;
   - the recurrence check's Arb balls are built at double-precision points, and its words now say so;
   - the cosine-polynomial figures are float measurements of a local search, not bounds.
   Two of these were already noted in the release's own record on 2026-10-14
   (record/docs/wall2/T/report.md), and the words were not changed then.
   Four emitter rows said the emitter "ships" a refutation theorem; they now say it defines that theorem as
   Lean text, which no code in the vendored copy writes into a file.

**No theorem or proof changed; where a Lean file changes, only a comment changes. Nothing in the mathematics is
in doubt: that the zeros up to these heights lie on the line is classical and has been verified by others far
higher. What changed is which of our words the Lean kernel backs.** One record line said that two other published
deposits still needed their count of off-line DH zeros corrected; it now records that the author corrected them on
2026-10-14. The papers are unchanged in this release.

## v1.3.0 (2026-11-30)

This release revises the three papers in `papers/` and changes nothing else apart from the README's paper table and
the release metadata: no Lean file, no survey record, no tooling and no result changes.

- Each paper gains a dated **status note (November 2026)** on the grh-lean artefact, with the limits recorded in the
  survey's CALIBRATION entry: an automated Comparator replay under a reduced set of five kernels (lean4lean not run),
  the tool's own sandbox disabled, its mathematics not audited by us, and, by its repository's own statement, no
  mathematician having read the proof through. Nothing in any paper depends on it. Where a paper calls the Riemann
  Hypothesis open, it now says that this is its status in the published literature.
- Papers 1 and 2 add one classical, conditional sentence: if that artefact's proof is correct, then Λ = 0 (the
  Riemann Hypothesis is Λ ≤ 0, and Λ ≥ 0 is Rodgers and Tao's); it is not composed in Lean.
- Paper 3 adds one sentence on FORM-1: the forward half of its pole-free criterion was composed in one Lean
  environment with the artefact's `riemannHypothesis`, on a port of our files to its toolchain (record FORM-1,
  labelled conditional); its windows were not
  part of that composition, and the construction the paper asks for is unaffected.
- Papers 1 and 2 are also released in their own repositories as v1.2.0, with new version DOIs
  (10.5281/zenodo.24697843 and 10.5281/zenodo.24697846). Paper 3 is released here.

**This release does not claim that the Riemann Hypothesis is proved.**

## v1.2.1 (2026-11-30)

This release adds two records to the RH record and approaches survey, each with its memo. Apart from them, the survey
outputs (`record/survey.json`, `record/SURVEY.md`), the release metadata and the v1.2.0 DOI notes in the README and
`CITATION.cff`, nothing changes: the tooling, the papers, `telperion/`, `rk2-weil-floors/` and every Lean file are as
in v1.2.0.

- **WALL-6, CM58-1** (label CALIBRATION; `record/docs/wall6/CM58/MEMO_CM58.md`): the two-character explicit-formula
  identity behind Gonçalves's Remark 6 pair (χ5, χ8), in our normalization, agrees with computed zeros to 1e-31 at
  three Gaussian widths (floating point; zero counts to height 120 in the Arb class). It checks the formula's constants
  only; the crystalline-pair reading stays conditional on GRH. Not a GRH test and not progress on RH.
- **CALIBRATION, FORM-1** (label CONDITIONAL; `record/docs/external/grh_lean/MEMO_FORM1.md`): in one Lean
  environment, one run on one machine, Comparator accepted grh-lean's `riemannHypothesis` and our
  `FORM1.weil_positivity`, under the reduced five-kernel set, with the tool's own sandbox off (lean4lean not run).
  FORM1.weil_positivity is a classical consequence of RH, the forward half of Weil's criterion, and holds only as far
  as grh-lean's proof does, which we have not audited. It rests on a port of zeta-23-lean (6 files edited, 1 removed).
  The memo's record line carries every limit.

**This release does not claim that the Riemann Hypothesis is proved.** Neither record is new mathematics or progress
on RH, and neither has quasicrystal content.

## v1.2.0 (2026-11-29)

This release adds the RH record and approaches survey: [`record/`](record/), its tooling in
[`scripts/survey/`](scripts/survey/), [`CENSORING.md`](CENSORING.md), and a CI job that runs the survey's tests and
`build --check`. The design is `docs/superpowers/specs/2026-11-08-rh-record-survey-design.md`. Apart from these, the
README's opening sentence, the release metadata, `.gitignore` (2 lines) and the v1.1.0 DOI notes in the README and
`CITATION.cff` (commit 8c45caa), nothing changes: the papers, `docs/PROGRESS.md`, `telperion/`,
`rk2-weil-floors/` and every Lean file are as in v1.1.0.

The survey records the project's RH work as families, approaches, obstructions and kill tests (63 approach records),
each pinned by md5 to cleaned source documents. The build refuses any record whose wording claims RH (a regex backstop), and `survey.json` always
carries `conjecture1_proved = false`.

**This release does not claim that the Riemann Hypothesis is proved.** One external artefact recorded in the survey
states it as a theorem: lsernau/grh-lean at commit 72fead10 (CALIBRATION, a CERTIFIED entry (the label means a kernel certificate was replayed, not that a person read the proof); see
`record/docs/external/grh_lean/AUDIT.md`). Comparator (lake 4.35.0) accepted its five theorems under a reduced kernel
set: Lean paranoid, con-leche, con-ron, nanoda and Lean default. lean4lean was not run, and this is not the tool's
--paranoid mode. The tool's own sandbox was disabled (macOS); a substitute sandbox is described in the audit. It is an
AI replay, not a human review, and no mathematician has read that proof through.

## v1.1.0 (2026-11-08)

This release adds one package, [`rk2-weil-floors/`](rk2-weil-floors/), described in README §11. Apart from it, the README and the release metadata, nothing changes: the
papers, `docs/PROGRESS.md`, `telperion/` (still copied from Arda `5d1c8c579`) and every existing Lean file are as in v1.0.2.

**It is not progress on RH or on GRH.** `conjecture1_proved` is still `False`.

What the package proves: floors c ≤ inf R_K(g)/‖g‖² of Weil's form R_K, for g supported in one fixed window (−L, L). There are
18 cells: ℚ(√−3), ℚ(i), ℚ(√−5) and ℚ(√−23) at windows L from 1 to 2.4, plus the Epstein control EP5 at L = 1.45. Each
theorem `RK2.Asm_<cell>.rk_floor` is an implication from named hypotheses, never asserted, of two kinds:

- **ARB**, Arb interval arithmetic: the head boxes, λ_D and ε_C, and in 7 cells the head floor itself;
- **PAPER**, Theorem RK (Theorem RK′, its signed self-dual variant, for the EP5 control): proved in an unpublished project memo. The proof is AI-written and AI-reviewed, and it has not been refereed.

The kernel proves the rest: the head floors for every matrix in its box in 11 cells, by a new certificate shape (PGC), and
all the arithmetic. The package also carries the earlier round's kernel refusals (EP5 at its crossing, Davenport–Heilbronn
at L = 1.75) and must-reject controls. It was checked by the Lean 4.34.1 kernel and by nanoda. Review: one separate AI
session, PASS. No human read-back.

Packaging:

- **Four certificates are release assets.** `lean/K3_L2_{even,odd}.lean` and `lean/K4_L2_{even,odd}.lean` are 80–150 MB
  each, too large for git. They are attached to the GitHub release as `.xz` files.
  `rk2-weil-floors/scripts/fetch_assets.sh` downloads them and checks every sha256. The hashes are in
  `rk2-weil-floors/RELEASE_ASSETS.md`.
- **`run_export.sh` logs its tools.** It now records the md5 of the lean4export and nanoda binaries it runs (from the review).
- **One docstring is reworded.** In `scripts/exp_emit.py`, the docstring no longer names a local directory.
- The package's `MANIFEST.md` is the reviewed one, unchanged. `RELEASE_ASSETS.md` lists the files that differ from it.

## v1.0.2 (2026-10-14)

This release corrects the vendored copy of Telperion. Three defects were found after v1.0.1 by an independent AI audit,
run in a different session from the one that wrote the code. No human review found them:

1. Telperion's winding-number zero counts were evaluated only at sample points on each box's edge, so they were
   heuristic, although documented as rigorous.
2. The Davenport–Heilbronn inventory missed a fifth off-line zero below height 300. The cause was the off-line scan its
   documentation promised but which had never been written, not the sampler.
3. The Báez-Duarte emitter's old family carried a false "RH ⟺ d²_N → 0" label.

All three are fixed in the development repository, Arda, by pull requests #740 (the first two) and #739 (the third). `telperion/` is now copied from Arda commit
`5d1c8c579be7c3a1fdf43a2a5aeef37f1d8bb4fa` (2026-10-14), which contains all three fixes. v1.0.0 and v1.0.1 used
`50b1000254c6bb74bf12d21fa66483bd9fc14aeb` (2026-10-13).

**None of the repository's own claims depended on any of them.** The three papers and `docs/PROGRESS.md` make no claim
about how many zeros the Davenport–Heilbronn function has, and they do not use the Báez-Duarte emitter. Every theorem they
state is unchanged, and so is every Lean file they cite. The papers are unchanged in this release.

### 1. The winding-number zero counts were not rigorous

Telperion counts the zeros of an analytic function in a box with the argument principle: it adds up how far the function's
argument turns around the box's boundary. In v1.0.0 and v1.0.1 the default backend for this, `arb_dh.winding_number`, used
by the `winding_box_zero` emitter, evaluated the function with Arb balls only at a finite set of points on the boundary.
Each value was rigorous, but nothing controlled what the function did between two sample points. A pair of zeros just
inside an edge, between two sample points, adds a full turn to the argument without changing any sampled value's
quadrant, and the count misses both. The audit built such a case, and doubling the sampling density does not help. So
those counts were heuristic, not certified. The engine's documentation called them rigorous, and they were not.

The default backend is now the segment-enclosure method of the new module `telperion/src/telperion/arb_winding.py`. It
encloses the function on whole boundary segments, not just at their endpoints, using a bound on its derivative there. A
segment is accepted only when the enclosure proves the function's values stay in a small disc away from zero, so the
argument change along it is known exactly. A segment that fails is split, and past a depth limit the routine refuses
instead of guessing. These counts are rigorous in Arb's interval arithmetic. They are not kernel-checked.

### 2. The Davenport–Heilbronn inventory missed an off-line zero

The Davenport–Heilbronn inventory, `telperion/examples/quasicrystal/zoo_data/dh_zeros.json`, was built with those
counts, and it was also incomplete. It listed 4 off-line zeros up to height 300, taken from published tables. There are 5.
The one it missed, ρ ≈ 0.8695305796 + 240.4046723514i, is not in those tables, and the off-line scan the inventory's
documentation promised had never been written. The inventory has been re-issued with every count done by the rigorous
method, and with the scan, which finds the fifth zero. It now also proves itself complete to height 300: the rigorous
total over the region is 214, and that equals the 204 zeros on the line plus the 5 off-line zeros counted with their
mirror images, 214 = 204 + 2·5.
`dh_inventory.py` and `zoo_verdicts.json`, which said "certification is rigorous" and "4 off-line pairs certified", now say
what is true.

### 3. The Báez-Duarte family label was false

The `BaezDuarte` emitter certifies upper bounds on the distance d²_N in the Nyman–Beurling–Báez-Duarte criterion, where RH
holds exactly when d²_N → 0. Up to v1.0.1 it used the family {1/(kx)}, k ≥ 2, in L²(0, 1), and labelled it with "RH ⟺
d²_N → 0". For that family the label is false. On (1/2, 1) the whole span of the family is the multiples of 1/x, so d²_N ≥
1/2 − (ln 2)² ≈ 0.0195 for every N, whether RH is true or not. Its bounds therefore could never have approached 0.

The emitter now uses Bagchi's functions g_k(x) = {1/(kx)} − {1/x}/k (Báez-Duarte 2003; Bagchi 2006, Theorem 7), for which
the equivalence does hold. Only the upper bounds are certified; for N ≥ 3 their closeness to the true d²_N is computed, not
certified. At N = 2 the bound is certified on both sides, since d²_2 = 1 − ln 2 exactly. The theorem names in the emitted
Lean are unchanged.

### Also in the re-sync

The new source commit also brings in Lean work that was merged into Arda between the two commits. It is vendored because the
islands' build files and axiom guards at the new commit name it:

- `dbn`: `DBNEulerModelRH.lean` and `RegEulerModel.lean`, the Euler-model strip (PR #725). This is a statement about the
  finite Euler-product model, not about ζ.
- `rvm_bridge`: `PFSemibounded.lean`, `RegSemibounded.lean`, `SemilocalWeil.lean` and `RegRRConverse.lean`. These are
  equivalences with RH, not progress on it.
- `weil_form_enclosure`: `LemmaSCore.lean`, with the two Lemma S research memos and their check scripts in
  `telperion/research/rr_square/`.

`docs/PROGRESS.md` is still the record as of the old commit, and it has not been extended to this work. It now says so.

### Censoring

Every file that is new or changed since the old commit was scanned again for the five kinds of material listed in
[`CENSORING.md`](CENSORING.md). The earlier rewordings were re-applied where their files changed. The scan found two more
private paths, one in a Lean comment and one in a research memo. Both were reworded, and the two Lemma S memos'
quotations of the author's instructions became "Approved by the author"; all are listed in `CENSORING.md`.
`scripts/check_telperion_copy.py` passes against the new commit: no code, definition, statement or proof differs from Arda.

### Documentation corrections

- `README.md` and `docs/PROGRESS.md` called the Euler-model strip an open, unmerged pull request (#725). It was merged on
  2026-10-14.
- `docs/PROGRESS.md` said `telperion/` was copied from the commit it was checked against. That was true until this release.
- The source commit is updated in `formalization/ARDA_SOURCE`, `formalization/README.md`, `NOTICE.md`, `README.md`,
  `telperion/README.md` and `.zenodo.json`.

### arXiv packages

The three papers did not change, so their arXiv packages did not either. Each package was rebuilt from this release with
its `make_arxiv.sh`; all three compiled without errors, at the same page counts (18, 15 and 13), and the rebuilt
`paper.tex` is identical to the one already in each `arxiv.tar.gz`. The committed packages are kept as they are. They are
still staged and not submitted.

## v1.0.1 (2026-10-14)

The RR-chain nodes were judged and recorded (Arda #731), and their status updated in the paper, `docs/PROGRESS.md` and the
formalization README. Zenodo version DOI 10.5281/zenodo.23365216.

## v1.0.0 (2026-10-13)

First release. Zenodo version DOI 10.5281/zenodo.23352051 (concept DOI 10.5281/zenodo.23352050).

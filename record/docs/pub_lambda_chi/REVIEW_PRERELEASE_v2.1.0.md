# REVIEW_PRERELEASE_v2.1.0: bb's pre-release review of real-dirichlet-dbn-lean v2.1.0 (Theorem W2B3)

2026-11-03. **AI review by bb, NOT an operator read-back.** Everything bb ran used copies in bb's scratch directory (bbv210/), writing
only there. No team file other than this one was written. No lake, no Lean and no git writes; the only git command was a read-only
`git archive` of cd87245 from [local path].

**Object.**
- pub_lambda_chi/v210/: paper/main.tex **07fc0805** (pdf f41e725f).
- Read-back delta from 7bb6b2a9: the approval date only (diffed).
- V210_REPORT.md bba8548b.

## Verdict: PASS, with two required packaging fixes (P1, P2) and one record update (P3). (a)–(d) hold

### (a) Every W2B3 claim against the memo (c5cd8f39), REVIEW_W2B3 and the source

All checked; none is wrong.

**Theorem and hypotheses.** §7.5's Theorem W2B3 is right: zeros real for t ≥ 0.2807226 / 0.2808812 on [N_min, 10⁸]; with C2 for N ≥
10⁸, Λ_χ < 9/32. The hypotheses are right: trivial strip, Siegel zero allowed.

**Numbers.**
- margins 5.27·10⁻⁴ / 3.69·10⁻⁴;
- bb's landing 0.2807225 / 0.2808811;
- factors 9.6 / 9.8 against Remark U2.

**Transcription.**
- Lemma 10 and (25): matches H-B p. 14 as bb read it.
- (33) and the own-pair terms: verified.
- Thm 12's t ≤ 1/5 and b = 1/25: verified.
- half-pair weight: verified.

**Variance-form paragraph.**
- δ = ½ and Rademacher's range;
- the ψ′ majorant;
- the LX monotonicity at R − u_s ≥ ½ (bb's scan of [2500, 2.5·10¹⁵]).

**Covers table.**

| parity | certified (evaluations) | concat md5 |
|---|---|---|
| odd | 4 926 (6 078) | 696148f1 |
| even | 5 925 (8 076) | 0be5d4cf |

**Design.** Depths 24 / 16, 136 fine slabs, (λ, μ) in multiples of 1/50, A²_i, and the design thresholds 1.587·10⁶ / 3.599·10⁶.

**Positivity.**
- min coefficient 1.34·10⁻⁴;
- self-tests 7.1·10⁻³ / 0 / −3;
- the two float-grid rows refused.

**Landing.** Every-fourth-slab table = memo §6. Plain kernel k ∈ [2.82, 3.17] with q ≈ 0.037 / 0.032.

**F1 paragraph.**
- The description of the defect is right.
- The G rise of **2.6·10⁻³ / 3.1·10⁻³ is correct**. bb's REVIEW_W2B3 had 1.1·10⁻³ for even, bb's own error, now corrected in
  Add.2. Recomputed over all 39 slabs: 2.602·10⁻³ (slab 28) and 3.072·10⁻³ (slab 33).
- The slack is 1.9·10⁻⁵ / 3.3·10⁻⁵.

**Nits (optional).**
- §7.5 calibration ("above the exact value … by 0.03 … up to 0.11") is from w2b3_check, run before F1. F1 only raised G, so the
  claim still holds. Say "measured before the fix F1, which only raised G".
- "agrees … in every field except wall time" (REVIEW_W2B3 Add.1) compared a stated subset of fields. **This review** compares every
  field except wall time and the certifier_md5 stamp, so either cite it here or say "in every compared field".

### (b) Scope wording ✓

- §7.5 has "not kernel-checked" and "unlike Theorem C2 it has no Lean statement at all; the kernel-checked arithmetic fact … covers
  only N ≥ 10⁸".
- T1 says "Version 2.1.0 adds nothing to this class".
- The abstract says "The one kernel-checked arithmetic statement still covers only N ≥ 10⁸; the middle range is not kernel-checked".
- §limits lists W2B3 among the non-kernel-checked bounds.
- The new T3 and T4 items cite Lemma 10 and Thm 12 as unrefereed working-draft results about ζ.

The scope is stated consistently in all six places.

### (c) certificates/w2b3 reproduces ✓

All of the following were run from a scratch copy of the **shipped** directory.

- **MD5SUMS.txt:** all 261 entries match (262 files with MD5SUMS itself). No pre-F1 `w2b3_cov_*` ledger is shipped.
- **Shipped vs as-run code:**
  - w2b3_cert, w2b3_big2: differ in docstring wording only ("bb" → "auditor review");
  - w2b3_sweep: import path and the y3_big md5 path;
  - w2b3_check, w2b3_measure: import path.

  Everything else is md5-equal to the as-run files: bound 4b4ca675, phi 797ff1d8, design, launch, y3_big/y3_big2/y3_cert.
- **Landing:** the shipped w2b3_bound.py on the shipped cov2 ledgers gives output **byte-identical** to w2b3_bound2_a1/a0.json
  (87e26183 / 55c37c93). bb's own bb_land gives 0.2807225 / 0.2808811.
- **Positivity:** w2b3_phi.py --selftest passes (refuses (5/2, 0)). bb's own bb_phi reproduces all 78 rows' min coefficients exactly
  (asserted equal).
- **Full re-sweep from the shipped code:** all 78 slabs, 2 workers, Y3_P = 7/2, the ledgers' own arguments: 6 078 / 8 076
  evaluations, 0 failures. **Every ledger field equal** to the shipped cov2 ledgers except `sec` and the `certifier_md5` stamp. The
  stamp is the shipped copies' md5s (cert 83236164, big2 fe2d4f45, sweep d7fed12a), as the README says it would be.

### (d) Nothing in v2.0.0 silently changed ✓

`diff -r` of `git archive cd87245` against v210 changes only:
- the version metadata (README, CITATION.cff, .zenodo.json);
- certificates/MANIFEST.md, MD5SUMS.txt and README.md. **Additions only**, apart from the updated self-entries of MANIFEST and
  README.
- paper/main.tex, main.pdf and refs.bib. refs.bib's one changed line is the HB note, now naming Lemma 10 and Thm 12.
- provenance/MD5SUMS.txt, with 2 lines added.

Plus the new w2b3/, provenance/W2B3_memo.md and REVIEW_W2B3.md. **lean/, challenge/, scripts/, logs/ and every v2.0.0 certificate
are byte-identical.** The paper's v2.0.0 text is unchanged apart from the marked v2.1.0 sentences. The pre-copy
main_v200_8135804d.tex equals the v2.0.0 main.tex. Remark U2's statement, ledgers and constants stand.

### Required before tagging

- **P1.** **V210_REPORT.md** must not ship. It is not covered by .gitignore (checked with `git check-ignore`), and it contains
  the internal tree paths and a "for the lead" section. Move it out of the release tree.
- **P2.** **paper/main_pre_readback_7bb6b2a9.tex** must not ship. .gitignore covers `paper/main_v*.tex` and the build artefacts, but not
  `main_pre_*`. Remove it, or widen the pattern.
- **P3.** **Appendix B and provenance.**
  - Line 1051 still carries a `\todo` ("copy them into provenance/ … or state … held internally"). The two records **are** in
    provenance/, so replace the todo with that statement. The lead's "the remaining todos are the release date and the DOI only"
    missed this one.
  - Ship **REVIEW_W2B3.md e195ebaa** (Addenda 1 and 2; Add.2 corrects bb's even-parity figure to 3.07·10⁻³, matching the paper) in
    place of 9355f2db. Update provenance/MD5SUMS.txt and the md5 in Appendix B.

Release date, DOI and tagging are the user's. Pushing to the public repository is on the user's word.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Add.1 (2026-11-03): P1–P3 applied by the lead; bb verified. PASS

The user asked for the fixes to be applied. The lead had already applied them, so bb verified them rather than editing over the lead's work.

- **P1 ✓.** V210_REPORT.md is gone from v210/ (moved to pub_lambda_chi/).
- **P2 ✓.** paper/main_pre_readback_7bb6b2a9.tex is gone from v210/ (moved alongside).
- **P3 ✓.**
  - provenance/REVIEW_W2B3.md is **e195ebaa**. Appendix B (line 1051) cites e195ebaa with Addenda 1 and 2 (3.07·10⁻³) and states
    "Both records are in provenance/, unredacted".
  - No reference to 9355f2db remains anywhere in the tree (grep).
- **Manifests** (bb's own loop, not verify_md5.sh):

  | manifest | entries | mismatches |
  |---|---|---|
  | certificates/MD5SUMS.txt | 327 | **0** |
  | provenance/MD5SUMS.txt | 33 | **0** |
  | certificates/w2b3/MD5SUMS.txt | 261 | **0** |

- **Paper.** main.tex **01bd92b8**, diffed against 7bb6b2a9: only the date line (released 3 November 2026, DOI 10.5281/zenodo.23931764), the
  approval date, and Appendix B's P3 text. No `\todo` remains. main.pdf **82c41b92** was built 3 s after main.tex, and main.log has
  no undefined references and no rerun warning.
- **Against v2.0.0.** `diff -r` against `git archive cd87245` shows the same intended file set as in this review's (d), and nothing else.
- **One caution.** paper/main_v200_8135804d.tex and the LaTeX artefacts are still in the directory. .gitignore excludes them, so a
  git-based release omits them. If the Zenodo archive is made from the directory rather than from the tag, remove them first.

No RH-facing claim. AI review by bb, NOT an operator read-back.

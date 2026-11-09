# REVIEW_EHC1_PAPER: bb's review of the EHC-1 paper (entry 5, two-sided-bounds/)

2026-11-02. **AI review by bb, NOT an operator read-back.**

**Objects.** I reviewed rev 3 (033b2ea9), then the author-items delta (2b341e39), then the tone pass. The final object is:
- paper.tex **e8833293e69450e6c59381821a820898**, pdf 6453c7ae, refs.bib 88622e43;
- README_draft.md e3892933;
- statements_v2_extract.lean 989efb61;
- BoundaryV2.lean fc55db12.

All md5s were recomputed by bb, and paper/checks matches its MD5SUMS.txt (fba1a58d).

**What I read.**
- paper.tex to EOF, and both deltas;
- counted1's 28 root JSONs, run_kt.log, comparator/ and the patch;
- the lean/ and release5/ trees;
- best/certify.out and BEST.md, and paper/checks/*.out;
- jaswal.txt (3d6cb3e8…) and kimura.txt (4063498011…);
- the Tao thread copies of 10-21 (txt and html) and 10-28 (html).

bb's own script is scratch directory ehc1p/bb_zl.py. No team file other than this one was written.

## Verdict: NOT YET. One substantive required edit (R1), plus R2–R4. (a) and (b) PASS

## (a) The record: PASS

| claim | record (bb's check) |
|---|---|
| closure sizes 43,787 to 129,020 | min norm_sum_le_of_isPrimitive (PV) 43,787; max abs_discr_le_of_classNumber_le' (B*) 129,020 ✓ |
| 17 roots: (L′), (P′), (B′), (B*), 13 thresholds | each has OAI 26,740 constants and `edges` = exactly [CN1.LFunction_ofReal_re_pos_of_seven_eighths_lt → OAI.…_lt_re]; the edge_apps `s` argument is `↑#1`, the image of a real ✓ |
| 11 other roots: OAI/PNT/RK/HCN | per_root 0 and absent_modules ✓ (CNF ×2, L1, U′, U″ ×2, PV, half-log ×2, ∃!, primitivity) |
| axioms; 28/28 | {Classical.choice, Quot.sound, propext} in all 28; all ok, PASS ✓ |
| patched hunk | comparator_nolake.patch 8cd410ca, one safeLakeBuild hunk: it prints "Not building", and refuses if the olean is missing. The paper's description is exact ✓ |
| Comparator about 8 minutes | config 07:02:38, log 07:10:21 ✓; 2da1112f / b8b81a76 / f6268f7a ✓; 12-entry pin ✓ |
| 17 harness, 58 specs, 76 vendored; gate 37/75/142 modules/113-file manifest; 112 ext, G3 | run_kt.log :2–:9 ✓. The 76th vendored file is HCNChallenges/ClassNumberLeTwo.lean |
| 37 files / 6,513 lines; CNF 7/824, PV 5/692, Primitivity 3/331; no sorry, admit, native_decide or axiom | wc and grep on lean/BoundariesOfClass ✓ |
| v4.34.1, Mathlib d13f23b, openai/math adc7f124 as a path dependency | lean-toolchain and lake-manifest ✓ |
| §replay | matches REVIEW_EHC1_COUNTED1_REPLAY ✓: 31 JSONs, 0 differences, 4 planted, the pin-control error disclosed, the same machine and packages |

**Precision fixes (wording only).**
- **§controls (d).** "Each refused before Comparator ran" is not true of the missing solution olean: the patched hunk inside Comparator refuses it ("REFUSED (lake-free patch)", cmp_controls.py :103). Say "before any kernel ran, the first by the patched hunk itself".
- **§audit.** "In the 17 roots for the lower bounds, (P′), …" should read "(L′), (P′), …".

## (b) The 28 statements: PASS

- **statements_v2_extract.lean** is exactly the 28 theorem blocks of fc55db12, in file order, once docstrings and section headers are removed. It contains nothing else (scripted block-by-block comparison).
- **The five §2 listings** are verbatim, and so is the quoted OAI theorem (OAI/NumberTheory/DirichletL/Nonvanishing.lean :19).
- **Theorem 1.1 matches the Lean:**
  - the hypotheses d ≥ 2981, d ≥ 1000 and d ≥ 5;
  - the w(K) form with no d hypothesis;
  - (B*) with A = 6h and log(2 log A);
  - all ten X_N and the three point values.
- **Nit.** "The formal statement also contains …" omits the two `log log` forms (norm_LFunction_one_le_loglog and classNumber_le_loglog).

## (c) Honesty

**Verified:**
- **tab:thresholds:** the H values and every slack figure (6.1–13.2, 3.6–5.3, 18–63, 0.490, 0.558, 2.37, 2.52) equal paper_numbers_v2.out. I spot-checked several by hand.
- **tab:compare:**
  - the LemmaLab column is 698478 verbatim;
  - Jaswal's 1095.4355 at β = 7/8 and 3001.0443 at β = 177/200 are his Table 2 (:383–384), and 17,358 is his Rem 4.2;
  - all ten "β optimised" entries are CERTIFIED in certify.out (HK_hecke_opt, Arb);
  - Kimura's column matches his Table 1 (2.8510e12, 3.4539e14, 1.6069e15) and Remark 11 (e^27.2 < 6.5e11, the same for 7/8);
  - the optimal-σ values 2203, 8.607e6, 7.788e9, 6.166e10 and 18,293 are in certify.out (R2_pc_k12).
- **The scoped claims:**
  - "two points" is correct within the table;
  - h = 1 is not beaten, and the paper says so;
  - no classification is claimed (future work);
  - the entry-6 sentence is consistent with REC-1's Remark 2.
- **Sources:**
  - Kimura: 5.8·10⁻⁴, the two kernels, and the §8 paraphrase ✓;
  - Banks and Kerr per Kimura :66–72, Green per Jaswal :93 ✓;
  - Jaswal: Thm 1.3's 1/5 and the "Use of AI" quote (:2167) verbatim ✓;
  - the thread comments 698454/466/471/472/478/484/545/561 ✓, and q < 570 in 698500 (from the html; the txt drops it) ✓;
  - 227,932,027 ✓.

### R1 (required, substantive): a posted explicit bound under the 7/8 input is omitted, and it is stronger at large d

- **The bound.** Jaswal (§1.3, :182–191, ref. [48]) cites zeta-lab: Thomas Lince, PR 279, posted 8 October 2026. It gives
  **h(D) ≥ √|D|/(10π log log |D|)** for every fundamental D < 0, assuming no zero of L(s, χ_D) with Re s > 7/8. Jaswal
  states that it is stronger than his Thm 1.3 for |D| ≥ 8.4·10⁷.
- **The team had this source.** 698561, in the 21 October copy, also names zeta-lab, for its h ≤ 1500 list. So "as far as
  we know" cannot exclude it.
- **bb's comparison** (bb_zl.py, mpmath):

  | our statement | zeta-lab is stronger when |
  |---|---|
  | (P′) d^{7/16}/17 | d > 5.31·10¹² |
  | (L′) (1/3)√d/log d | d > 3.62·10¹⁶ |
  | (B*), inverted | h > 8.5·10⁵ |

- **Ours is far stronger at every tabulated threshold and point value:**

  | | zeta-lab | ours |
  |---|---|---|
  | d ≥ 2⁴⁰ | h ≥ 10,046 | h ≥ 17,450 |
  | h ≤ 5000 | d < 2.64·10¹¹ | d < 6.32·10¹⁰ |
  | h ≤ 2000 | d < 4.03·10¹⁰ | d < 7.8·10⁹ |

  Its Theorem C, as Jaswal quotes it: h > 2000 for |D| > 2.23·10¹⁰.
- **What is false as it stands.** The abstract's "improve on the explicit bounds of their kind … except at class number one, and at
  two points", §positioning's "strongest explicit bounds of their kind", §notclaimed, and the README's "strongest". Either:
  - **(i)** add zeta-lab to tab:compare and to the exceptions, giving the crossovers above; or
  - **(ii)** scope the claim to bounds that use only real zeros, (H). Ours need only that, and zeta-lab uses the full
    half-plane. The abstract's "under the 7/8 input" must then change, and (i) is still owed in the body.
- **Optional.** Mention zeta-lab's h ≤ 1500 list (8 October; Jaswal :138) in "A bound is not a classification".
- **Verify at source before release** (the repo and commit 5c82e891 as cited by Jaswal). bb has read the citation only.
- **The author's read-back** recorded as of 2 November (relayed: "readback approved") predates this change to the
  abstract. The user should re-approve the final text.

### R2 (required wording): the date scope does not match

- The abstract and README say "as of late October 2026". The body says "the thread copy of 21 October … papers we read on 23
  October". Make them agree.
- bb scanned the team's 28 October copy (40 comments after 698561, through 698892). It has no new general-h bound. It
  has only our entries, twinheterodox's character-sum note and the h = 1 determinant posts. So the body could say "28
  October" if you prefer.
- Note that the 28 October copy shows Jaswal signing 698561 in 698571 ("Forgot my name"). That is optional to record.

**Precision nits (c).**
- "LemmaLab's thresholds … recomputed in ball arithmetic": the reconstruction is mpmath at 30 digits, "COMPUTED, not
  certified" (thresholds.py :1). Only Jaswal's values were certified in Arb.
- "0.2328 … that he cites from Louboutin": Jaswal *derives* it from Louboutin's Prop A at s₀ = 1 − 2/log|D| (:166–172).
- Nielsen (698545) appears only in the AI-use paragraph. Either cite why, or drop him.

## (d) Public-clean

- **paper.tex, README, refs and the extract:** no internal names (grep). The PDF metadata is empty.
- **Not yet clean.** The release-tree items below are the lead's PENDINGs, listed so none is missed.

### R3 (required for release)

1. **release5/formalization/BoundariesOfClass/Main.lean :9** still reads "(EHC-1 Phase 2b)". Line 34 ("KT-EHC1") was already
   cleaned.
2. **Comparator patch.** If the hunk is published (the paper discloses it), comparator_nolake.patch's comment names "EHC-1 /
   KT-H1000; bb REVIEW_COMPARATOR_LAKEFREE.md". Either:
   - publish a comment-cleaned patch and state that binary 2da1112f was built from the original, a comment-only
     difference; or
   - rebuild and record the new md5.
3. **paper/checks/*.py** hard-code the internal tree/… paths. Four of them (figure*, paper_numbers*) read
   **next_rounds/genh/hmax3.out**, which is outside the checks tree and is the source of the "largest d" column. Ship that
   data file in numerics/, and make the paths relative.
4. **Published sources differ from the run of record.**
   - Main.lean's docstring change alters an audited module, so the published files will not md5-match the 25 October
     run.
   - Add one sentence: the published sources differ from the run of record in comments only (strip_compare; bb checked
     that no `'"'`, raw-string or in-string `/-` constructs occur that could fool it). The fresh-clone Comparator run is
     the check of the published bytes.
   - **Also:** release5 has no HCNChallenges/, but the paper says 76 vendored files. Ship it, or say 75 plus the one challenge
     file.
5. **README nits:**
   - "all 911,876 fundamental discriminants up to 3·10⁶" should read "with 5 ≤ d ≤ 3·10⁶";
   - "each settle one class number: one, then at most two" omits entry 4;
   - MD5SUMS.txt is stale (paper.tex 033b2ea9, README fe8450d1).

## Delta notes

- **2b341e39 (author items) ✓.** \author, the series date line (concept 23550257 = the renamed repo's concept, per memory),
  the read-back and the disclosure, as relayed from the user.
- **e8833293 (tone) ✓.** All changes are wording. "Now has a proof, OpenAI's, … not refereed" is accurate. Banks, Kerr and Green
  are accurate. "Release v1.2.0" and "separate" ✓.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Add.1 (2026-11-02): delta review of R1–R3. paper.tex **fb17854f5d194efae9c23f12e44ba560**, pdf 0f9e324d, refs dc856273, README 437202af

**Verdict: PASS, with one number to source (R1a).** I diffed against paper_pre_bbR1_e8833293, README_draft_pre_bbR1 and refs_pre_bbR1.

**R1 ✓.**
- The abstract, §positioning (a new zeta-lab bullet), the history, the tab:compare caption, §notclaimed and the README now
  scope the claim to "the 7/8 input at real points only". The README states it the same way.
- The crossovers are bb's: 5.3e12, 3.6e16, h ≈ 8.5e5, and 10,046 at 2⁴⁰.
- "Every fundamental D < −3" matches the source's "other than −3", which you checked.
- **R1a (required, one number).** "Its threshold for h ≤ 100 is 48,611,613" is not the closed form. Inverting
  √d/(10π log log d) > 100 gives d < 8.32·10⁷ (bb_zl.py). 48,611,613 appears in no local file.
  - If it is zeta-lab's own Theorem C value, say "(its Theorem C)".
  - Otherwise use 8.32·10⁷.

  Either way ours, 8.62·10⁶, is stronger.
- Optional: put commit 5c82e891 in the ZetaLab2026 note, as Jaswal does.

**R2 ✓.** The abstract and README now say 21 October (the thread) and 23 October (the papers).

**R3 ✓ (bb re-checked release5).**
- Main.lean :9 is clean.
- HCNChallenges/ is present and identical to the counted tree.
- A scratch copy of strip_compare.py (e346753b) gives 143 equal and 0 different.
- Exactly 10 Lean files differ byte-wise: Main and 9 negative controls. No internal names remain in
  release5/formalization outside .lake.
- **Wording nit.** "Every published Lean file is identical to the file that was checked": the negative controls were not
  part of the run of record. Say "to the corresponding file of the run-of-record tree".
- **The patch file asked about** is audit/comparator_nolake/comparator_nolake.patch (8cd410ca), with its patched source
  Main.lean.nolake. It is not in release5. That is fine if nothing ships it. But a fresh-clone Comparator run on macOS
  needs the patched binary, so if the build instructions ship the patch, ship a comment-cleaned copy.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Add.2 (2026-11-02): paper.tex **593554b6b10456cc83d3a03e05c6fe24**, pdf a98f92ab: PASS

- **R1a ✓.** The figure now reads "its own table gives d ≤ 48,611,613 (its Theorem C)", from the source as the lead checked
  it.
- **Equivalence-sentence nit ✓.** It now reads "the corresponding file in the run of record's tree".
- The diff against paper_pre_bbAdd1_fb17854f is those two lines only.
- **Nothing open from bb on the paper.** The remaining items are the lead's PENDINGs: the release build, the fresh-clone
  Comparator run, the DOI and the numerics/ paths. Re-approval of the final text is the user's.

No RH-facing claim. AI review by bb, NOT an operator read-back.

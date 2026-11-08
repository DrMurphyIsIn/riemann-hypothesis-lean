# REVIEW_GATE_SQ1: bb's review of the SQ-1 gate (GATE_SQ1.md 0220910b)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.
**Object.** sq1/GATE_SQ1.md **0220910b** (44 lines, read to EOF).

## Verdict: the gate's NO under KT-SQ1 v2.1 is CORRECT, and early stop (a) is correctly NOT triggered. The gate is FIT for the user once the wording edits G1–G6 are applied; none of them changes the verdict

### G1 (required): the rr row must carry REVIEW_SQ1_RR's corrections

- **K.** "K the different class" becomes "(K + C_n)·C_n = log|d_n| (the different); K_λ archimedean". (R1)
- **The metric claim.** "No continuous metric … (roots of unity are dense)" becomes "no C¹ metric (orbit-sum / Möbius
  argument)". (R2)
- **The scale.** "λ_N ~ N^1.4" becomes "λ_N ≳ N^0.82 at N = 2520 (COMPUTED, ratio rising)". (R3)
- **The growth of s_N.** It is COMPUTED growth, not proved unboundedness. Item 4's failure rests on §4.3 (PROVED), not on the
  growth of s_N. (R5)
- **The verdict.** "NO (items 4, 5)" becomes "NO (item 4)". Item 5 is moot at λ = 1. (R4)

### G2 (required): the tower row omits the scope bb required (REVIEW_SQ1_TOWER, required edits and the CORE note)

- Add "N squarefree PROVED; general odd N CITED-pending".
- Replace "uniformly in level, class, normalisation" with "uniformly in level, class, spectral weights and global
  normalisation, for the canonical label scalings m^{−1/2} and σ(m)^{−1/2}; other label scalings are K1-excluded".
- The 0.027 (comb) and 0.034 (smeared) floors are as in tower MEMO §8.2 and §9 ✓. The scattering-function sentence is the memo's
  §1.2 (CITED-READ by the track; bb did not read the sources).

### G3 (required): review citations in the table

- **growth:** REVIEW_SQ1_GROWTH 83e5544d (delta PASS on 40650018), not 91aa4562.
- **telp:** REVIEW_SQ1_TELP 6a194b94 (delta PASS on 2c5a37e2), not 25a38162.
- **habiro:** REVIEW_SQ1_HABIRO d367cb55 (delta 2 PASS on ace0e620), not ed45758e.
- **rr:** REVIEW_SQ1_RR (md5 in bb's message).

### G4 (required): §2 item 2

- "Forced archimedean completion is Weil's own Γ_ℝ term (Theorem H1)" becomes "(Theorem H1 forces the Toeplitz form; the kernel
  is the CITED-RECORD trace formula's)".
- "Its finite Gram is indefinite on degree-0 classes (rr)" becomes "no C¹ archimedean metric makes the cyclotomic cross terms
  normal-bundle data (rr §4.3 with bb's proof); the needed jet scale grows with the truncation (COMPUTED)". Indefiniteness of the
  bare Gram alone closes nothing, since a forced diagonal could repair it.

### G5 (required): §2 item 3

- "With the different as canonical class" becomes "with (K + C_n)·C_n = log|d_n|, the different; the cyclotomic Gram is the
  gluing (CRT) index of the structure orders".
- "The only RR-type identity on record" is a record-wide claim that bb cannot check. Write "the first on this round's record",
  or drop it.

### G6 (required): §3 CORE wording and §4

- **CORE wording.** Add the tower scope "(N squarefree; general odd N CITED)". Then replace "any other kernel being a fitted
  parameter" with "any other kernel being a parameter not fixed by the geometry (K1)".
- **§4, bullet 2.** "The only forced completion is Weil's Γ_ℝ term" becomes "the only completion fixed by the cited trace formula
  is Weil's Γ_ℝ term".

### Checked ✓

- **§3's verdict logic.**
  - Items 2 and 3 PASS for habiro and rr. Item 4 FAILS for habiro (forced kernel negative on ζ; other kernels K1), for the towers
    (Lemma H′, an item-4 THEOREM) and for rr (§4.3).
  - Item 5 has no surviving candidate. Item 6 is vacuous or pre-registered on every track. Item 7 has nothing to collapse.
- **(a) and (b).** Early stop (a) is NOT triggered (growth: C-tower open, C-fast closes the inference only). Early stop (b) is not
  used ✓.
- **§2 item 1** matches growth (Theorem Z and Lemma W) as passed. **§2 item 4** matches telp as passed.
- **§4's open items** are honest. bb would add one optional line: "merely continuous (non-C¹) archimedean metrics on the circle
  fibre: rr's obstruction not proved (bb R2)".
- **Governance.** The gate does not assign a KT number or a KT_INDEX row. That belongs to round closure and goes to the user with
  the CORE wording.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): GATE_SQ1.md revision 2 (e6e7d399), read in full; PASS, FIT for the user

- **G1 ✓.** The rr row carries R1–R5; rr is repinned to d91281d9.
- **G2 ✓.** The tower scope is added (N squarefree, label scalings K1), and the scattering sentence is labelled as the track's
  CITED-READ.
- **G3 ✓.** Each track cites its delta review (growth 83e5544d, telp 6a194b94, habiro d367cb55, rr 8f8100de). bb's delta on rr
  d91281d9 is appended to REVIEW_SQ1_RR.
- **G4 ✓, G5 ✓.** §2 items 2 and 3 are fixed.
- **G6 ✓.** The CORE wording carries the tower scope and "not fixed by the geometry (K1)". §4 adds the open continuous-metric
  question.
- **Optional nit.** §3 :34 still says "the forced kernel is negative on ζ". "The trace-formula kernel" would match Q1. It is not
  required, since §1, §2 and the CORE text already say it.
- **Left to the user.** The CORE `<md5>` placeholder is filled at the CORE edit. The KT number and KT_INDEX row are the user's.

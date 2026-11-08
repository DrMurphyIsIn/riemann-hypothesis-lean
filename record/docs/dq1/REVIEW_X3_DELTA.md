# REVIEW_X3_DELTA: bb's delta check of X3 rev 2 (A1 certificate, dip-resolved heights, R1–R3, U1, item 7, nits, §8 Lean)

2026-10-31. **AI review by bb, NOT an operator read-back.** No Lean or lake was run, and no X3 script was run. bb's own checks ran in
the scratch directory (x3d/, listed below). No team file other than this one was written.

**Object.**
- X3/memo.md **553d71099d703b9bebe75309f877e8af** (772 lines), diffed in full against memo_d373fe03.md (d373fe03, the REVIEW_X3
  object). 621 lines differ.
- Outputs read, with md5s matching the memo's §9:
  - x3_a1_edge012.out 9cdb2aa8;
  - x3_a1_left_a.out b43be6ab and x3_a1_left_b.out dca0ca3f;
  - x3_a1_rouche_ep5.out db7d32f0;
  - x3_dom_fine.out e91e1e36;
  - x3_cert163_bc.out 563db11e (unchanged).
- Scripts read: x3_a1_rouche.py 7bcbb44c, x3_a1_edges.py 331a43f2, x3_a1_left.py 14dbde80.
- Record read: wall2/X1/homogeneous.md :250–300.

## Verdict: PASS (four nits)

| # | Item | Verdict |
|---|---|---|
| 1 | **A1: Rouché certificate of the mechanism** (d = 163 on ∂([0.52, 3/2] × [1/10, 35.5]); EP5 on ∂([0.6, 3/2] × [1, 11.9])) | **PASS.** Logic re-derived, tiling checked, normalization and dip checked independently (below) |
| 2 | Box top 36 → 35.5; dip-resolved T_dom; "dominance box" label withdrawn | **PASS, reproduced.** bb's own scan finds \|g\| first reaches 1 at σ = 0.52, t = **35.825**, with max \|g\| = **0.8638** (t = 34.977) on [34.3, 35.5] |
| 3 | R1 (Corollary W1), R2 (Lemma W(iii)), R3 (Bessel-K text), U1 | **PASS.** All as specified in REVIEW_X3. Lemma W(iii)'s ramification argument is right, including the m_p = 1 case |
| 4 | Item 7: fold into KT17(c) | **PASS.** Withdrawn as a new KT. The KT75 cross-reference is noted |
| 5 | Nits N1–N7 | Applied, plus EPQ2's Arb-lowest zero (RECORD homogeneous.md :294–296 ✓). Three nits on the new text (below) |
| 6 | §8 Lean (restated and new) | **All TRUE**: window_exactness, rs_no_empty_window (now = 1 + x), rs_second_coeff (α + α⁻¹ = 0 ⇒ (α² + 1 + α⁻²)² = 1), no_offline_pairs (now carries S ≤ on), a1_pointwise; the three unchanged ones stand |

## 1. A1 (PASS)

**Logic, from x3_a1_rouche.py.**
- On each axis-aligned segment with exact Fraction endpoints, the bound is sup|g| ≤ |g(m)|⁺ + r·sup_B|g′|.
  - m is the exact midpoint and r the full half-length.
  - B = m + [±r] along the segment covers it.
  - The derivative comes from one Arb jet on B.
  - This is the centred form with every varying coordinate's radius included ✓.
- Acceptance is the **exact Fraction comparison** `up < 1` on Arb upper endpoints ✓.
  - Non-finite balls and flint's series-division ValueError are bisected, with REFUSE at depth 40. Nothing else is caught, so there is
    no silent acceptance.
- **Tiling.**
  - Edges 0–2 come from x3_a1_edges.py (64 pieces per edge): 8010 + 1092 + 87 = 9189.
  - The left edge σ = 13/25 is split at CUTS 1/10, 6, 12, 18, 24, 30, 71/2. All six chunks are present across left_a and left_b:
    17626 + 4193 + 3788 + 3232 + 3665 + 3182 = 35686.
  - Total **44 875** ✓. The boundary is covered exactly.
- **Rouché.**
  - |Λ_K − CT| < |CT| on ∂B, with no pole of either function in the closed box: s = 1 and s = 0 lie below t = 1/10, and CT's
    removable s = ½ lies off it.
  - CT_y's certified count is 0 on the superset (0.52, 1.5, 0.1, 36) (x3_cert163_bc.out). A zero count of 0 on a superset certified by
    winding means no zero in B or on its boundary ✓.
  - So ζ_K is zero-free on B through the dominance inequality ✓.
- **EP5.** 9438 segments, max bound 0.9984. CT_√5 count 0 on the same box ✓.
  - EP5's dip-resolved failure at σ = 0.6 is 12.15 (x3_dom_fine.out), so the 11.9 top and the σ₀ = 0.6 choice are consistent ✓.
  - The REFUSAL of the first [0.55, …] × [1, 11.5] attempt at the σ = 0.55 dip is the certificate behaving correctly.
- **Normalization, checked independently** (bb_x3d_a1check.py and bb_x3d_ep5norm.py, own code). X3's closed form
  g = ζ_K/(ζ(2s)(1 + R)) − 1 equals bb's Bessel NC/CT:
  - for d = 163, to every printed double digit at s = 0.52 + 36i, 0.6 + 20i, 1.2 + 5i and 0.52 + 35.825i;
  - for EP5, g = Z/(2ζ(2s)(1 + R)) − 1 with Z = ζ_K + L(χ₋₄)L(χ₅), to ≤ 5e−31 at 0.7 + 10i, 0.6 + 11.9i and 1.2 + 4i.
- The **zero-freeness conclusion does not depend on the normalization**, since Rouché works for any nonzero multiple. The "through
  |NC| < |CT|" reading does depend on it, and it is right.

**bb self-correction (REVIEW_X3 §1 and §2).**
- My "dominance near the top of the box has a margin of about 6×" was a single-point value at s = 0.52 + 36i (|NC|/|CT| = 0.17).
- It missed the σ = 0.52 CT-dip at t = 35.825, where |g| = 1.0195 (bb).
- So my suggested A1 box [0.52, 3/2] × [1/10, 36] could not be certified. X3's 35.5 is right. That is the same lesson as my P5 R2:
  check that a pointwise sample reached the binding region.

## 2. Nits on the new text

- **N-a.** "Attained within 4–30% in four of the five RH-false cases" (:233, :590) does not hold as worded.
  - The y = 3 point is 3% above (and that is a lower bound, since its T_dom is an upper estimate).
  - EPQ2's percentage needs its band named. Its zero is at σ = 2.08, beyond the σ grid; it is 20% above T_dom(1.5) = 6.335.
  - Write "about 3–30% (lower bounds for the generic points)".
- **N-b.** §8 (:685) cites `x3_a1_rouche_163.out`, which does not exist. The d = 163 A1 outputs are x3_a1_edge012.out and
  x3_a1_left_{a,b}.out, as §3.2 and §9 correctly say.
- **N-c.** §7.1 (:628) says annotating KT17 "is the user's call; the lead is taking it to the user". Per the lead, the user has
  approved it and it is in KT_INDEX v.11.1. Update the sentence.
- **N-d (cosmetic).** The worst certified bound prints as "1.0000". The comparison is exact, so this is sound, but record 1 − worst
  (or more digits) in the outputs so a reader can see the margin.

N7 checked against x3_dom_fine.out: the EP5 vs ℚ(√−19) differences over σ₀ ≤ 0.9 have a maximum of 1.345, at σ₀ = 0.8, so "within
1.35" ✓. At 1.0 the values are 30.23 against 41.67 ✓.

## bb's files (scratch directory x3d/; md5)

| file | md5 |
|---|---|
| bb_x3d_a1check.py / .out (163: closed-form g vs Bessel NC/CT; σ = 0.52 scan dt = 0.001 on [34.3, 35.9]) | 5f77c19a74f657a86a73c86b60303614 / bad0d7a88b03d66ba88a4d5bcc1e8f84 |
| bb_x3d_ep5norm.py (EP5 normalization of g) | 696bb8842e11107e46c2549b35652817 |

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

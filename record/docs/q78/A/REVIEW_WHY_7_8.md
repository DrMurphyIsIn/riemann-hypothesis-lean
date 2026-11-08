# REVIEW_WHY_7_8: Q78 Track A (A1-A4)

*AI review by bb, NOT an operator read-back.* 2026-10-28.

**What was reviewed:** q78/A/WHY_7_8.md, md5 925c6047.

**Read at the source:**
- paper.tex 992dd73f (oai-math preprint build): lines 6078-6100, 8187-8189, 8210-8250, 8312, 15727-15734 and 15845-15849;
- Levy, levy_weighted_numerator_proof.tex, lines 255-280;
- timbalud LocalReserves.lean:138-152;
- Collet #69 and ArviFoxy #76 ReturnConstants.lean.

**bb's own code:** bb_o1_check.py 27ee3c23, output f62fd3a1 ([auditor's tree]/review_cn1/q78/trackA/).

## Verdict

**PASS with three corrections.** The mechanism, the anchors and O1-low are right. The closed forms of O1-floor reproduce
independently. But the E_wt floor row is misattributed, the floor half of O1 is a high-side result rather than a barrier, and A3's
"δ0 = 1/50" for #69/#76 is not visible in the files read. **The round's consequence holds on 13/15 alone**: T-565 and σ*(548) both lie
below the low-side floor, so only Track B can reach them.

## The four asks

**(b) O1 closed forms and Levy's identity: REPRODUCED independently.** bb derived the floor bin from the paper's own display, not
from the memo's code. paper.tex:15727-15734 writes the Part II exponent as -(1-a)ℓ - (δ/2-q)ℓ, symbolically in ℓ, which matches the
general eq:stage-high-exponent (6090) with **g = qℓ**, since a - 1/2 = δ/2. With R = 1, d = h, q = δ0/2 and a = (1+δ0)/2:
- the z-dependence cancels;
- E(h) at the Part II geometry is -7/1200, which is the paper's eq:floor-bound (15848);
- the formula is identical to the memo's F_old;
- the crossing with 11/12 - ℓ/4 is at ℓ* = (1-2δ0)/(5+6δ0), with **σ_F = (18δ0+13)/(3(6δ0+5))**, so 167/192 at 1/50 and 6509/7509 at
  1/1000;
- a global grid over (ℓ, M, b) with the paper's HARD M + ℓ <= 1 and e = max(0, (1+3ℓ-2M)/4) finds the minimum at b = 0 and
  M ≈ 1 - ℓ, with grid values 0.86984 and 0.86688 against the exact 0.8697917 and 0.8668265;
- Levy's identity has residual 0, with equality only at (1/5, 4/5, 0).

All of this is within the MODEL. The one MODEL assumption is that the floor bin's structure (a = (1+δ0)/2, R = 1) carries over to
non-published geometries.

**(a) e_ref_lp's variable ranges: CONSISTENT with the source.**
- They match the application text (8222-8238): H <= M' - O, Δ_H >= -ε_Z, O >= -ε_Z, 2A_0 <= O, N_0 <= A_0, z_a <= ℓ'. The dual
  length T_d is as at 8244.
- Dropping θ_N and ε is the paper's own step. θ_N = k/log Z, with |θ_N| <= κ_G + O(1/log Z) (8187-8189), and it is absorbed at 8312.
- Not re-derived: the E_ref exponent itself (old-eq:4.4-4.7, 7759-7790).
- Note: **O1-low does not depend on the LP at all** under the paper's hard L2 (M + ℓ <= 1, its application 8246-8264), because
  g2 = e - (M+ℓ-1) >= 0 then holds trivially. The LP matters only for the "kink, not a wall" claim beyond M + ℓ = 1.

**(d) Is the E_wt floor legitimate? NO, as attributed.**
- **Levy does not use it in the floor bin.** His l.~268: "we choose the source contour when δ <= 1/3, and the new numerator treatment
  when δ >= 1/3". The floor bin has δ0 = 1/50, so Levy uses E_old there.
- **timbalud's floor_reserve (LocalReserves.lean:146) is not E_wt.** It is σ >= 51/100 + h/3 + 51ℓ/100: E_wt's shape (-l_y/2, no dδ/2
  term) but WITHOUT the q(2l_y - d)/(12κ) saving. On the low-side law (b = 0, h = 1/2 + 3ℓ/2) it crosses at ℓ = 4/21, so
  **σ_F = 73/84 = 0.8690476** (COMPUTED). The memo's E_wt gives 0.8690424, and E_old 0.8697917. In the same coordinates E_old is
  51/100 + h/3 + 53ℓ/100, so timbalud gains exactly δ0ℓ.
- **Fix:** replace the E_wt row with timbalud's form, labelled CITED-READ (his Lean, not replayed), or label the E_wt-with-saving row
  HYPOTHETICAL. No cited source uses it in a floor bin.

**(c) The A3 classification: CONFIRMED where checkable, with one discrepancy.**
- #69 (Collet) and #76 (ArviFoxy) both define θ = 1 - c and ℓ = 4c - 1/3, so θ ≡ 11/12 - ℓ/4. They also define x = 1 + ℓ - h and
  y = h - 2ℓ, so M = x + y = 1 - ℓ. Both sit exactly on the low-side law with L2 tight, as the memo says.
- "Relaxes only H1" rests on manuscripts and PR bodies. The constants files cannot show it, so accept it at that level.
- **The discrepancy:** both files set `d0 := 1/200`, used as the `oldSmall` d-edge, apparently the smallest row length. The memo's
  "each uses the floor δ0 = 1/50" is not visible in them. Cite where #69/#76 set the floor δ0, or label it INFERRED.
- The "room used" column assumes σ_F(1/50). "None falsifies O1" is unaffected: every record is above 13/15 and above σ_F at any
  δ0 <= 1/50.

## The corrections

1. **O1's two halves have different status, so state them separately (§0, §2.1, §5, §6 item 7).**
   - O1-low (13/15) holds for ANY high side, given L1 and L2 as proved.
   - O1-floor is NOT a barrier. The floor bin is a HIGH-side row (H3): its value depends on the floor estimate (E_old 0.86979;
     timbalud's 0.86905) and on δ0, a free parameter (→ 13/15 as δ0 → 0).
   - In §5, replace "about 0.869 to 0.870 is the floor at the paper's detector floor δ0 = 1/50" with "and, with the floor-bin
     estimates in use at δ0 = 1/50, about 0.869-0.870".
   - The consequence for T-565 and σ*(548) should be argued from 13/15 alone, which it already is in substance.
2. **The E_wt floor row:** see (d).
3. **A3 δ0 for #69/#76:** see (c).

## Smaller points

- §1.5's correction of δ* to 0.386638 and the literal counts: accepted as COMPUTED; not re-run by bb.
- §2.3 O2 (5/6): fine as stated ("not re-derived beyond this check").
- §5 (A4): the correction text is reasonable once item 1 is applied. Applying it to SEXTIC_BOTTLENECK and the explorer is the user's
  word.

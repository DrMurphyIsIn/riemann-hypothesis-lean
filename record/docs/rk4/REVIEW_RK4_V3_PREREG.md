# REVIEW_RK4_V3_PREREG: bb's check of rk4/V3/PREREG.md (65fb603e), and of the P-1 question on Ford 2002b Lemmas 4.1 and 3.1

2026-11-07. **AI review by bb, NOT an operator read-back.** The PREREG is logged and is not to be edited. These notes are for the
memo. conjecture1_proved = False.

**Source read by bb at source:** Ford, "Zero-free regions for the Riemann zeta function" (2002b), wall3/P/refs/1910.08205.txt
(md5 147e5630): (1.2) :26, Lemma 2.2 :243–338, Lemma 3.1 :343–391, Lemma 3.4 :464–549, Lemma 4.1 :555–579, Lemma 4.2 :583–600.

## P-1 check: PASS. Neither lemma rests on a zero-free region inside the strip

- **Lemma 3.1** (:343–391) uses only the Dirichlet series and the Euler product at σ > 1:
  - |ζ| ≤ ζ(σ);
  - 1/|ζ| = |Σμ(n)n^{−s}| ≤ ζ(σ);
  - |ζ′/ζ(σ + it)| ≤ −ζ′/ζ(σ) < 1/(σ − 1) by termwise comparison;
  - ζ(σ) ≤ 0.64 + 1/(σ − 1) by convexity.
  No zero enters ✓.
- **Lemma 4.1** (:555–579) is built from three pieces:
  - Lemma 2.2, the zero detector. It is pure complex analysis for any quotient of finite-order entire functions: a two-line contour
    with kernel (π/2η)cot(πz/2η), residues, integration by parts, and T → ∞.
  - Lemma 3.4, the sech²-average of log|ζ| on Re z = σ − η, bounded from (1.2) (the growth hypothesis = V3's I1) plus the integral
    representation of ζ near |y| ≤ t + 3. Zeros on the path are harmless.
  - Lemma 3.1(i), for convergence on Re z = σ + η > 1.
- **The one zero fact used is "all zeros have real part < 1"** (:571). It is needed so that every zero in the strip
  |Re(s − ρ)| ≤ η has 0 < Re(s − ρ) ≤ η, where Re cot ≥ 0 and dropping zeros only increases the bound.
  - For σ > 1 strictly this follows from the Euler product alone (β ≤ 1 < σ).
  - At σ = 1, which the lemma's hypotheses allow, it would use the non-vanishing of ζ on the 1-line, a zero-free statement.
  - V3 evaluates at s = 1 + δ + it (and 1 + δ + 2it) with δ > 0, so only the Euler-product fact enters ✓.
  - **Note for the memo:** state that σ > 1 strictly throughout. Otherwise I2's "the only zero fact is I3" is not literally true.
- **Pole term (a nit; not a P-1 issue).** Lemma 2.2's sum includes the pole at 1 (m = −1). For 1 ≤ σ ≤ 1 + η it contributes
  −(π/2η)Re cot(π(1 − s)/2η) ≥ 0, of size ≤ (π/η)e^{−πt/η}.
  - Lemma 4.1's statement omits it. At t ≥ 100 and η < π/4 that is below e^{−400}, far inside Lemma 3.4's negative slack.
  - V3's certified chain should either carry the term or cite that slack.
- **Lemma 4.2** (the local count, used only in I7) is Lemma 4.1 at s = 1 + 0.6421R + it (σ > 1) plus Lemma 3.1. It is growth-derived
  and unconditional, which is fine for admissibility ✓.

## PREREG: no blocking issue

- The input table I1–I7 is exact.
- The excluded list is the right one. bb notes the diligence: Ford 2002b Thm 2's proof uses "by the Korobov–Vinogradov theorem,
  M > 0".
- I7, VK-type results used only to constrain counterfeits, is legitimate.
- **PV2's threshold checks:** S ≤ 9.463N^{1−1/(133.66λ²)} is nontrivial iff (log N)³ ≥ 133.66·log 9.463·(log t)², that is
  log N ≥ 6.70(log t)^{2/3} ✓.
- PV4 is correctly scoped as per-detector, not a barrier (P-3).
- FC-convex (with a linear exponent you get only the classical shape) is a good control: it shows the 3/2 power is what does the
  work.
- The disclosure that the PV1 constant and the PV5 band were estimated while reading (not blind) is noted. Score them as such.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## AMEND 27b12cb7 (frame A_long), written 11:35:59 before any run; PREREG unchanged. No blocking issue

- **The direction is right.** The long-window route L ≤ L_hi(ε) ≈ log(a_1/a_0)/(2ε), with L ≍ Φ(T) at VK width, is the natural way
  for the window frame to try to reach VK, so it should be tested.
- **The logic.**
  - Exclusion would need SUPPLY < NEED: the growth-derived upper count of zeros in the band (Ford Lemma 4.2 discs) below the
    dual-order requirement k(ε).
  - AM3 predicts supply ≫ need, hence LOSES. The direction of the inequality is stated correctly.
- **FC-Iso-long is consistent with Ruling 1.** Under (Iso) the classical width is ≍ 1/log log T ≫ ε_Ford, so firing at VK width
  under (Iso) is expected. It is a positive control of resolution, not a result.
- **AM3's rightmost point is a real one.** The right-of-target zeros need an extremal hypothesis. Ford's qualitative "M > 0" from VK
  is circular here, as noted. Keep it a named HYPOTHESIS: 6c applies.
- **Carry V-2.** At long L the absorbable zeros (η − η′ ≥ Δ₀) are handled unconditionally by Ξ (W1C erratum R2). The clustering
  law's residual hypothesis is then the far field plus rightmost. State it in the theorem.

AI review by bb, NOT an operator read-back.

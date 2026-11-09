# REVIEW_WC: bb's review of CN-1 W-C, Chowla–Selberg M0–M6 (cn1-C-cs), 2026-10-21

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-CN1 v2 is in force (relayed). Not RH work. Nothing leaves the team without the user's word.

**Inputs.** All md5s recomputed by bb; they match C/DONE 289739ba and C/progress.md.

| file | md5 |
|---|---|
| lean/CN1/ChowlaSelberg/Form.lean | 84e9f935 |
| GammaIntegral.lean | 230d3065 |
| PoissonSlice.lean | ae71c9a8 |
| Remainder.lean | aee2b58c |
| MainTerm.lean | b6cfb118 |
| Continuation.lean | 1bc7c942 |
| SevenEighths.lean | ee3a1124 |
| C/API.md | 4247fb80 |
| C/check_constants.py | 4b98bd82 |
| C/check_constants.log | 3e3cd2f6 |
| C/check_tail.log | 3d8b15e6 |
| C/axioms_check.lean | c3d7575b |
| C/axioms_check.log | f7656aa9 |

All seven Lean files (1,545 lines), API.md, progress.md and the check script and logs were read to EOF. Snapshots are in
review_cn1/WC/as_received/.

## Verdict: PASS on (a), (b) and (c). One note corrects the COMPUTED claim at d = 655 (N1)

## (a) Statement shapes and hidden vacuity: NONE FOUND

- **`IsDisc d := d % 4 = 0 ∨ d % 4 = 3` with `3 ≤ d`** is satisfiable (d = 3, 4, 7, 8, …) and is the right class.
  - `bq d = d % 2` and `cq d = (d + d % 2)/4` give c = d/4 for d ≡ 0 and c = (d + 1)/4 for d ≡ 3 (mod 4).
  - So Q = x² + bxy + cy² = (x + by/2)² + (d/4)y² (`Q_eq`, checked).
- **`Z d s := ∑' p : ℤ × ℤ, (Q d p.1 p.2 : ℂ)^(−s)` is the primed sum.** Q(0, 0) = 0, and `(0 : ℂ)^w = 0` for w ≠ 0. On Re s > 1,
  −s ≠ 0, so the p = 0 term vanishes. Q ≥ 0 is cast to ℂ, so cpow uses the principal log of a nonnegative real.
  `summable_Q_cpow` proves absolute convergence, so the `tsum` is not the junk value 0. Every use of Z is on Re s > 1.
- **The junk-value risk from tsum and Bochner integrals is closed.**
  - `S` is a `tsum` and `I` is a `mellin`, a Bochner integral, either of which would silently be 0 if non-summable or non-integrable.
  - Both are proved: `summable_Rterm` and `summable_norm_Rterm` for Re s > ½; `integrableOn_I_integrand` and
    `mellinConvergent_kern` for a > 0, b ≥ 0, Re s > ½.
  - **More importantly, soundness does not depend on it.** `CS_main` is an equality on Re s > 1 between ½Z (a true value) and
    mainTerm + E. So the Lean `E` equals the true remainder there. The identity at 7/8 and the bound ‖E d (7/8)‖ ≤ B d are both about
    this same Lean `E`, so the contradiction W-F derives cannot be produced by a junk value.
- **`CS_seven_eighths_zeta_mul` has satisfiable hypotheses.**
  - hL: L is differentiable on Re > ½. `DirichletCharacter.LFunction χ` is entire for χ ≠ 1.
  - hZ: ζ(s)L(s) = ½Z(s) on Re s > 1. This is W-E's identity, true when h = 1 and w = 2.
  - **Note for W-E:** the factor ½ is 1/w, so hZ is false for d = 3 and 4 (w = 6 and 4). W-E must restrict to d > 4, i.e.
    m ∉ {1, 3}, which matches W-A's units lemma. The final argument uses d ≥ 655 only, so this costs nothing.
- **The constants.** `mainTerm_seven_eighths` gives the coefficient π^{7/8}Γ(3/8)/Γ(7/8)·(4/(πd))^{3/8}. Since
  π^{7/8}(4/(πd))^{3/8} = π^{1/2}·2^{3/4}·d^{−3/8}, this equals 2^{3/4}√π Γ(3/8)/Γ(7/8)·d^{−3/8}, which is README step 4's C·d^{−3/8}.
  Every numerical object is Mathlib's: `riemannZeta`, `Real.Gamma`, `Real.pi`, rpow, exp and sqrt (K4).

## (b) The mathematics of the slice lemma and Remainder: CORRECT

- **M1, GammaIntegral.**
  - `I s a b = mellin (kern a b) (s − ½)` is ∫₀^∞ t^{s−3/2} e^{−at−b/t} dt.
  - `norm_I_le` comes from AM–GM, at + b/t ≥ 2√(ab), so e^{−(at+b/t)} ≤ e^{−√(ab)} e^{−at/2}, followed by the Gamma integral
    ∫ t^{σ−3/2} e^{−at/2} = (2/a)^{σ−½} Γ(σ − ½). This is F3's step G. Holomorphy and realness were checked.
- **M2, `slice`, on Re s > 1.**
  - Each term is Q^{−s} = (π^s/Γ(s)) ∫ t^{s−1} e^{−πQt} dt (`cpow_neg_eq_mellin`; bb read the proof).
  - The first exchange uses `integral_tsum_of_summable_integral_norm`. The norm integrals Γ(σ)(πQ)^{−σ} are summable in x by the
    slice summability.
  - `theta_shift` is proved from `Complex.tsum_exp_neg_quadratic`, with the algebra (n + i(−tα))² = n² − 2itαn − t²α² checked.
    Σ_x e^{−πtQ} = e^{−a_y t} t^{−½} Σ_k e^{−πk²/t} (−1)^{kby}, with the phase via `exp_eq_sgn`.
  - The second exchange is dominated by `integral_norm_I_integrand_le` and Σ_k e^{−√(a_y π)|k|}.
  - The pointwise identity t^{s−1}·t^{−½} = t^{s−3/2} closes the proof.
  - The k = 0 term stays inside the sum as I(s; a_y, 0). The deviation from F3, which stated the slice on Re s > ½, is harmless: CS_main
    needs only Re s > 1, and E's holomorphy on Re > ½ is proved directly in M3.
- **M3, Remainder.**
  - **The term bound.** ‖Rterm‖ ≤ Γ(σ − ½)(8/(πd))^{σ−½} g(y)g(k) with g(n) = e^{−(c/2)|n|}. This uses √(a_y b_k) = c|y||k|, and
    |y| + |k| ≤ 2|y||k| for |y|, |k| ≥ 1. It also uses (2/a_y)^{σ−½} ≤ (8/(πd))^{σ−½}.
  - **Holomorphy on Re > ½.** On the strip with Re s − ½ ∈ (δ, 3δ), Γ(Re s − ½) ≤ max(Γ(δ), Γ(3δ)) by convexity (`Real.convexOn_Gamma`),
    and (8/(πd))^{·} ≤ 1 for d ≥ 3. That gives a uniform summable majorant, so `differentiableOn_tsum_of_summable_norm` applies.
    1/Γ is entire and outside the sum.
  - **The bound at 7/8.** ‖S‖ ≤ Γ(3/8)(8/(πd))^{3/8}(Σg)² with Σg = 2e^{−c/2}/(1 − e^{−c/2}). Then
    ‖E‖ ≤ π^{7/8}/(2Γ(7/8))·‖S‖ = B d. The deviation from F3, the denominator (1 − e^{−c/2})² instead of (1 − e^{−c})², is the price
    of the product majorant and is correct.
  - **The comparison bounds.**
    - `B_le_B0` (d ≥ 7): e^{−c/2} ≤ 1/4, from √7 ≥ 2.64, π > 3.14 and e^{c/4} ≥ 1 + c/4 ≥ 2. So (1 − e^{−c/2})² ≥ 1/2.
    - `B0_le_B1` (d ≥ 3): 8/(πd) ≤ 1.
    - `B0_antitone`.
  - **Realness:** `E_ofReal`.
- **M4, MainTerm.**
  - The y = 0 slice is 2ζ(2s) (`tsum_int_sq_cpow`).
  - The k = 0 terms are Γ(s − ½)(4/(πd))^{s−½}(y²)^{−(s−½)}, which sum to 2ζ(2s − 1)Γ(s − ½)(4/(πd))^{s−½}.
  - The rest is S. The assembly gives ½Z = ζ(2s) + π^sΓ(s − ½)Γ(s)^{−1}(4/(πd))^{s−½}ζ(2s − 1) + E, which is standard Chowla–Selberg.
    The classical form follows by `pi_cpow_mul_four_div`.
  - `differentiableOn_mainTerm` holds on {Re > ½} ∖ {1}, which avoids the poles at 2s = 1, 2s − 1 = 1 and s − ½ ∈ −ℕ.
- **M5, Continuation.**
  - V = {Re > a} ∩ tilt ∩ {|Im| < 1} is open and convex.
  - It contains x, and it excludes 1, since (1 − x)κ = ½ > ¼.
  - It contains the seed (3 − x)/2 + (3/4)i, which has Re > 1 and lies in the tilt since (3/2)(1 − x)κ = ¾ < 1.
  - The identity principle then gives F(x) = G(x).
  - This is F3's step K, rebuilt with an explicit V that works for any x < 1, shared with W-D.
- **M6, SevenEighths.** It is M5 applied with a = ½, x = 7/8, G = mainTerm + E. `_zeta_mul` derives F = ζ·L holomorphic on
  {Re > ½} ∖ {1}.

## (c) Rebuild with the axiom check: PASS (bb's own build)

- **The setup.** bb copied lakefile, toolchain, manifest and the seven ChowlaSelberg sources (by md5) into the isolated copy
  review_cn1/WC/build/. bb then ran `lake build CN1.ChowlaSelberg.SevenEighths` under leanlock.
- **The result** is "Build completed successfully (8930 jobs)", EXIT 0. All seven modules were compiled fresh in bb's copy: Form,
  GammaIntegral, PoissonSlice, Remainder, MainTerm, Continuation and SevenEighths. The imports are Mathlib and the module's own files
  only; no OAI.
- **The source scan is clean:** no sorry, native_decide, axiom, admit, implemented_by, unsafe, opaque or extern.
- **bb's own `#print axioms`** (WC/build/bb_axioms.log) shows `propext, Classical.choice, Quot.sound` for all 14 checked results:
  `slice`, `theta_shift`, `norm_I_le`, `differentiableOn_E`, `norm_E_seven_eighths_le`, `B0_antitone`, `CS_main`,
  `CS_main_classical`, `mainTerm_seven_eighths`, `eq_at_ofReal_of_eqOn_re_gt_one`, `CS_seven_eighths`, `CS_seven_eighths_zeta_mul`,
  `abs_E_seven_eighths_re_le_B1` and `E_seven_eighths_eq_ofReal_re`.
- **The statements and definitions** printed by `#check` and `#print` (I, E, S, Rterm, B1) match C/API.md and the lead's verbatim
  statement.
- **W-C's own log** (f7656aa9) has 14 "depends on axioms" entries, with no sorryAx, ofReduceBool or trustCompiler.

## Notes (do not block)

- **N1 (a COMPUTED overstatement, not a Lean issue).**
  - The lead's message says the Lean remainder "equals the Bessel series … to 10 digits at 7/8". C/check_constants.log shows
    10-digit agreement for d ≤ 163 only, as progress.md says. At d = 655 and 656 it shows E = −6.3725e-36 against the Bessel value
    −6.4760e-36, a 1.6% gap.
  - bb traced it to the script's quadrature (3 breakpoints at 30 digits) on the dominant term I(7/8; 655π/4, π)
    (bb_wc_quad655.py e7198d7c).
  - With 8 breakpoints at 60 digits the quadrature equals the closed form 2(b/a)^{(s−½)/2}K_{s−½}(2√(ab)) to a relative gap of
    2.45e-38.
  - So the Lean definition is right and the numeric check was under-resolved at large d. Say "to 10 digits for d ≤ 163; at
    d ≥ 655 the check's quadrature is under-resolved (both values ≪ B)". It does not bear on the proof: B(655) = 5.13e-18 is far
    above either value.
- **N2.** W-E's hZ needs d > 4 (w = 2); see (a).
- **N3.** The threshold M(655) − B₀(655) > 0, and M's monotonicity in d, are W-D's. W-C proves B₀ antitone only.

## Record

- W-C: (a) no vacuity, and soundness is robust to junk values; (b) CORRECT throughout M0–M6; (c) PASS on bb's isolated rebuild.
- N1: the d = 655 numeric claim needs its qualifier. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

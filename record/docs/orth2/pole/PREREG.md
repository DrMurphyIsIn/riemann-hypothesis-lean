# PREREG — ORTH-2 track "pole" (FULL). Written 2026-11-05 before any proof write-up and before any computation.

Lead file: PREREG_LEAD.md (class P; tests T-P1, T-P2; heuristics h1, h2). RULES.md and PLAN.md v1.1 (KT-ORTH2 draft, items
0–8 + 4′/6′/6″; bb O-2 Beurling addition) bind. Nothing here is progress on RH; conjecture1_proved = False.
Sources read at source THIS session before writing this file: Suzuki 1907.07302v2 (pp. 1–10, via alphaXiv full text: (1.10)–(1.13),
Thm 1.2 (θ > 1), Prop 3.1, Prop 3.2, (3.12), (3.13), §4; the RH-equivalence is only for the (ω,ν)-family, [8, Thm 2.4], and for K_θ
only (K-v) on [0, τ) is proved); CORE v18.4 (Derived sign lost); REVIEW_SYN2_WITNESSES W-2 addendum; laneB/b1 MEMO + certify_g2.py;
review_1104/EXOTIC.md #1; laneB/b2/BARRIER_MAP.md §2.5; orth1/PLAN.md §2–3. Record grep: no Bernstein-function / complete-monotonicity
/ Landau-singularity treatment of these kernels is on record (grep of the internal tree *.md, 2026-11-05).

## 0. Notation (K1-fixed throughout; no parameter is chosen against R or the zeros)

s = 1/2 − iz as in Suzuki. For a function F define the exponential kernel symbol G_F(s) := exp(−c (log F)′(s)), c = 2θ > 0, and its
"coefficient measure" μ_F := the measure on [0, ∞) with ∫ e^{−sx} dμ_F = G_F on Re s > 1 (atoms at log n for Dirichlet series,
continuous parts for rational factors). Suzuki: F = ξ gives μ_ξ = K_θ(x) e^{x/2} dx. The Γ-part symbol is
Γ_θ(s) := π^θ exp(−θ ψ(s/2+1)); γ(s) = (s−1) π^{−s/2} Γ(s/2+1), so exp(−2θ γ′/γ) = Γ_θ(s) · exp(−2θ/(s−1)) (W-2).

Sub-classes of the lead's class P, with hypotheses fixed HERE (any sub-class I close is one of these):
- P1 (pole dropped): symbol Γ_θ(s) · exp(−2θ ζ′/ζ(s)) [with shifts] or Γ_θ(s) alone [without]; θ > 0.
- P2 (pole kept as a finite-rank correction): the Hankel operator K_θ[t] of (1.1) written as K^Γ_θ[t] + (correction), with the
  claim that the correction is of finite rank; θ > 1.
- P3(H) (pole removed from ζ): F = D·ζ with D meromorphic on ℂ and
  (H0) μ_{Dζ} exists as a locally finite signed measure on [0,∞) whose Laplace transform converges absolutely on Re s > 1 to G_{Dζ}
       (true for D a Dirichlet polynomial, for D = s−1, and for products of these);
  (H1) Dζ is holomorphic and non-vanishing at every real point of (−2, ∞) (the pole at 1 is removed; no real zero or pole is added);
  (H2) D′/D is bounded on some vertical line Re s = σ′ with −2 < σ′ < 0.
  Named members: D = s − 1 (this is Suzuki's own K_θ: ξ = (s−1)π^{−s/2}Γ(s/2+1)ζ), D = 1 − p^{1−s} for a prime p (p = 2: the eta
  function), products of these. Both versions are in scope: the bare exponential G_{Dζ} (T-P2) and the Γ-completed kernel
  Γ_θ · G_{Dζ} (T-P1).
- P4 (pole relocated, my addition inside the lead's "K1-fixed modification of F"): F_β = ξ(s)/(s − β) with a fixed real β < 1
  (so G = exp(−2θ ξ′/ξ) · exp(2θ/(s−β))), bare (no Γ-part) and Γ-completed; the case β = 1/2 is the one that could reach RH.

## 1. Predictions (each with its falsifier)

(h1) PREDICT TRUE and PROVABLE for every θ > 0: ψ(w+1) − ψ(1) = Σ_{k≥1} (1/k − 1/(k+w)) = ∫_0^∞ (1 − e^{−wt}) Σ_{k≥1} e^{−kt} dt is a
Bernstein function; exp(−θ(ψ(w+1) − ψ(1))) = Π_k exp(−θ w/(k(k+w))) is a pointwise limit of Laplace transforms of probability
measures, hence the Laplace transform of a positive measure. Consequence: g^Γ_θ(x) e^{x/2} ≥ 0 for all x, all θ > 0 (bb's three
certified points are instances). Falsifier: an Arb-certified g^Γ_θ(x) < 0 at any x, any θ > 0.

(T-P1, P1) PREDICT: (a) PASSES (PROVED entrywise for all θ > 0 by h1 + λ_θ(n) ≥ 0); (b) FAILS: the only analytic content of
"μ ≥ 0" is Landau's theorem (the real abscissa of convergence is a singularity), and for P1 that abscissa is s = 1 (the pole is still
there on the Dirichlet side); the positivity holds verbatim for every Beurling system with Λ_P ≥ 0, RH-false ones included
(BDR-deletion), so no implication to ζ's zeros can follow from it; (c) DH fails at λ ≥ 0 (named). Verdict for P1: FAIL at (b).
Falsifier of the (b)-prediction: a PROVED implication from P1-positivity (pointwise or operator, stated sense) to a zero
constraint beyond Re s > 1.

(T-P1, P2) PREDICT: the pole correction at the kernel level is the convolution by N_θ(x) = −e^{x} √(2θ/x) J_1(2√(2θx)) (exact,
from Suzuki (3.12)), whose Hankel operator is NOT finite rank (a finite-rank Hankel operator with continuous kernel has a rational
symbol; exp(−2θ/(s−1)) is not rational). The only level at which the pole is finite rank is the logarithmic (explicit-formula)
level, where "positivity minus the pole term" is Weil's form R by definition: early stop (b), KT1/KT39 collapse, and Suzuki's
det(1 ± K[t]) route is state-type (NIP-1 N1 / KT80, Suzuki screw line) : early stop (a). Verdict: P2 is empty as stated, and its
intended content collapses. Falsifier: a finite-rank correction with a PROVED (b).

(h2 / T-P2, P3(H)) PREDICT TRUE as a THEOREM (Theorem C, "conservation of sign"): for every D in P3(H) and every c > 0, μ_{Dζ} is
NOT a non-negative measure; likewise the Γ-completed kernel Γ_θ · G_{Dζ} has a sign-changing inverse Laplace transform for every
θ > 0. Proof shape: if μ ≥ 0 then by Landau the transform is holomorphic on Re s > σ_c with σ_c a real singularity; by (H1) and
ζ(σ) ≠ 0 on (−2, 1] (ζ < 0 there), σ_c ≤ −2; then G is bounded on Re s = σ′; but |G(σ′+it)| ≥ (|t|/2π)^{c} e^{−O(1)} → ∞ by the
functional equation (and the Γ-part only costs a factor |t|^{−θ} < |t|^{−2θ}). Consequence: Suzuki's K_θ changes sign for EVERY
θ > 1 (the certified θ = 2 instance becomes a theorem), and NO K1-fixed pole removal keeps non-negative coefficients.
First negative coefficients (exact; to be CERTIFIED as balls at θ = 2):
  - D = 1 − 2^{1−s}: Dirichlet coefficient a(2) = −2θ log 2 (= −4 log 2 at θ = 2), the first non-positive one;
  - D = s − 1: continuous density −e^{x} √(2θ/x) J_1(2√(2θx)) on (0, log 2), negative on (0, x_1), x_1 = j_{1,1}²/(8θ), → −2θ at 0+;
  - P4 bare (β < 1): density 2θ(β − 1) x + O(x²) on (0, log 2), negative immediately to the right of 0.
Falsifier: a D in P3(H) with μ_{Dζ} ≥ 0 (Arb-certified non-negativity cannot show this for all x; a PROVED one would).

(P4, pole relocated) PREDICT: (b) PASSES and is PROVED: if the Γ-completed kernel K^{(β)}_θ := L^{−1}[exp(−2θ ξ′/ξ) exp(2θ/(s−β))] is
≥ 0 on [0,∞), then by Landau ξ has no zero with Re ρ > β (β = 1/2: RH). (a) is NOT derivable from the primes: the bare version is
negative near 0+ for every β < 1 (above), so the Γ-part would have to supply the sign, and (a) for β = 1/2 is at least as strong as
RH, i.e. a posited / RH-equivalent-type positivity (NIP-1 bin (C), KT39 zero-detector: an off-line zero β_0 makes the kernel
oscillate with amplitude e^{(β_0−1/2)x} against the planted term's e^{2√(2θx)} growth; on DH it fails THROUGH the zero, not at
the Euler-product axiom, so closure rule (i) FAILS). Deciding computation C5 (θ = 2, β = 1/2): scan K^{(1/2)}_2 on (0, 3] and
certify the sign at the most negative scanned point. Outcome A (a certified negative value): (a) is FALSE at θ = 2, P4(θ=2)
closes. Outcome B (positive on the whole scan): P4 stays OPEN as an RH-sufficient positivity that is not derived; I report it as
such, with no claim either way. My guess: A with probability about 0.6.

## 2. Controls for item 6′(b) (a control that FAILS each clause, and one that passes (b))

- P1 (predicted): passes (a), fails (b). P3 (predicted): fails (a), passes (c). So T-P1 separates its clauses on named objects.
- Suzuki's (ω,ν)-family K^{ω,ν}: passes (b) by [8, Thm 2.4] (CITED-READ of the citing sentence, 1907.07302 p. 2) and fails (a)
  (coefficients of ζ(s−ω)/ζ(s+ω) carry μ; EXOTIC :68–69). So (b) is passable by a known object and the test is not vacuous.
- T-P2's control: the P1 symbol (pole NOT removed) has non-negative coefficients (PROVED), so "pole removed ⇒ sign-changing" is
  failable by the un-removed case.

## 3. Calibration route (closure rule (i)–(v) + bb O-2 Beurling), to be filled per sub-class in MEMO

For P1 (the only sub-class with a positive kernel): (i) DH fails at λ ≥ 0 (no Euler product); EP5 = ζ_{ℚ(√−5)} has Λ_K ≥ 0 and the
pole, so its P1 kernel is positive and RH-blind (consistent with (ii) trivially); (iii) W: no Euler product, fails at the
Euler-product step, i.e. the mechanism detects the Euler product, not the zeros; (iv) W_T: fails at the same Euler-product step, NOT
at DOM ⇒ closure rule (iv) FAILS; (v) undefined (no lift); Beurling / BDR-deletion: Λ_P ≥ 0 ⇒ positive kernel on an RH-false object
⇒ the positivity is RH-blind, named. For P3/P4 the kernel is sign-changing / not derivable, so the calibration is of the (b)
implication: Landau's "no zeros on Re s > σ_c" holds for every object, hence detects nothing object-specific.

## 4. Computations (all Arb, python-flint 0.9.0, [local Python]; ≤ 4 workers; prec 80–100 bits)

Pipeline: laneB/b1/certify_g2.py's Bromwich inversion (acb_calc_integrate with holomorphy guard; explicit tail bound), generalised to
a symbol argument; ζ′/ζ by acb_series.zeta (rigorous), Bessel by acb.bessel_j / bessel_i.
- C1 [consistency, not deciding] h1: certify g^Γ_θ(x) > 0 at x ∈ {1/2, 1, 2}, θ ∈ {3/2, 2, 3}.
- C2 [consistency] Theorem C at D = s−1: certify one negative value of g_θ (= K_θ before log 2) for θ ∈ {3/2, 3} (scan, then certify).
- C3 [T-P2 certificates, θ = 2]: balls for −4 log 2; the (s−1) density at x = 1/10; x_1 = j_{1,1}²/16; the P4-bare density at x = 1/10,
  β = 1/2 (predicted ≈ −0.2).
- C4 [consistency] Γ-completed eta kernel at θ = 2: scan (log 2, 3], certify one negative value if the scan finds one; if none is
  found the theorem still stands (existence only) and I say so.
- C5 [DECIDING for P4 at θ = 2] as in §1.
- C6 [consistency] growth of |G_{(s−1)ζ}(−1+it)| at t ∈ {10, 100, 1000}, θ = 2: certified balls, predicted ≈ (t/2π)^4 · O(1).
Budget: well under 8 CPU-h (expected < 1 CPU-h). Every number reported is a ball or labelled COMPUTED.

## 5. What would change the verdict

T-P1 NO for class P unless a PROVED (b) appears for P1/P2 or outcome B of C5 is upgraded to a PROVED (a) (which would be a proof of
RH and is not expected). T-P2: sign-changing for all of P3(H), PROVED, unless the Landau argument has a gap (bb will check).
md5 of this file is sent to the lead before C5 runs (item 6″).

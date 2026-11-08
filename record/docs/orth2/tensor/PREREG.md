# PREREG (tensor gate, ORTH-2): written before the proof it decides. Do not edit; amendments go to PREREG_AMEND.md.

Date: 2026-11-05. Track: tensor (one-memo gate G-T, lead file PREREG_LEAD.md 6a261795). conjecture1_proved = False.
Nothing here is progress on RH.

## 0. Prior record consulted (CITED-RECORD; cited again in MEMO.md)

- wall1/B/amplification.md:253–266: the classical argument from 3 + 4cos θ + cos 2θ ≥ 0, with the explicit accounting
  4/(σ−β) ≤ 3/(σ−1) + C′ log t, "and nothing more"; information radius 1/log t from the pole's line.
- wall2/F2/ladder.md:225–230 (rung Z1): dlVP PROVED from Euler product with log-coefficients ≥ 0 plus growth; DMV
  (Beurling) satisfies it and has zeros on σ = 1 − a/log(|t|+2) (Broucke §6.2 CITED-READ there); :74–75: DMV satisfies dlVP.
- dq1/S2/memo.md:476–480, :740–743: Rankin–Selberg / dlVP positivity of L³(σ)L⁴(σ+it)L(σ+2it); reach is the edge σ = 1 only.
- dq1/S1/memo.md:728–731: the only unconditional tools for Re(ξ′/ξ) > 0 are the 3–4–1 inequalities; they use Λ(n) ≥ 0;
  DH's and EP5's −F′/F coefficients have mixed signs (SEARCH-2 M2 §2 B2, COMPUTED there).
- dq1/S3/memo.md:556–560, :735–738: Rankin–Selberg puts ζ_K into every member of a family; positivity then acts only near Re s = 1.
- dq1/Y4/memo.md:420: Rankin–Selberg, Landau, dlVP listed as level-1 arithmetic positivities.
- review_1104/AUDIT.md:207: [local engine dir] wave 1 "amplify (tensor powers / Theorem A cone)" recorded dead (different object:
  a cone in a Hodge-index setting, not Dirichlet-series tensor powers; cited for completeness).
- orth2/REVIEW_ORTH2_KT.md (bb): tensor nit "name the shape (1 − c/log|t|, constant only improvable)"; O-2 recommends
  BDR-deletion / Beurling calibration for tensor; cross-track note: Landau's first real singularity for exp(−cζ′/ζ)-type series is the
  pole at s = 1.
- CORE.md v18.4 :104–127 (Derived sign lost) (i)/(ii)/(iii); closure rule :38–50.
No prior treatment of Deligne's Weil I tensor-power mechanism over Spec ℤ was found in the internal tree (grep: "Weil I", "tensor power",
"Deligne": only Weil II monodromy mentions in par1/PLAN.md:96 and Faltings/Deligne RR in next1104/he). This gate is the first.

## 1. Class hypotheses (fixed now)

**Class T** (the lead's class, made explicit). A family (L_k)_{k≥1} of Dirichlet series
  L_k(s) = Π_{i=1}^{m_k} ζ(s + a_i)^{c_i} · Π_{j=1}^{n_k} L(s + b_j, χ_j)^{d_j} · G_k(s),
finite products, with
  (T1) exponents c_i, d_j ∈ ℝ, shifts a_i, b_j ∈ ℂ, χ_j primitive non-principal Dirichlet characters; G_k a finite product of
       factors ζ(ms + a)^{e}, L(ms + b, χ)^{e} with integer m ≥ 2 (Rankin–Selberg denominators such as ζ(2s)^{−1});
  (T2) non-negative Dirichlet coefficients: L_k(s) = Σ_n λ_k(n) n^{−s} with λ_k(n) ≥ 0, λ_k(1) = 1, absolutely convergent on
       some half-plane (this is the hypothesis Landau's theorem needs);
  (T3) K1: the exponents, the shift structure, and the characters are fixed without R or the zeros. Imaginary parts of shifts may
       be multiples τ_i t of one free real parameter t (the dlVP shape ζ(s)³ζ(s+it)⁴ζ(s+2it) is in class), which is then
       specialised to a zero's ordinate after the inequality is derived; the exponents and the τ_i do not depend on the zeros.
  (T4) "Rankin–Selberg and symmetric-power constructions" of Eisenstein series E(·, 1/2 + it) are in class because their
       L-functions are such products (Satake parameters p^{±it}): L(s, Sym^k E_t) = Π_{j=0}^k ζ(s + i(k−2j)t);
       L(s, Sym^a E_t × Sym^b E_t) is a product of shifted ζ's over the Clebsch–Gordan decomposition (PROVED in the memo from
       the Satake parameters). Cusp-form Rankin–Selberg products are NOT in class (their coefficients are not built from ζ).

**Sub-class T₀** (where the quantitative theorem will be proved). Class T with, in addition,
  (T0.1) all ζ-shifts purely imaginary: a_i = iτ_i t, τ_i ∈ ℝ, with c_i ≥ 0, and symmetric (τ ↔ −τ with equal exponent), so L_k is
         real on the real axis; let c_0 := Σ_{i: τ_i = 0} c_i (pole mass);
  (T0.2) Dirichlet twists with d_j ≥ 0 and purely imaginary shifts;
  (T0.3) G_k with log-derivative bounded on Re s ≥ 1 uniformly in the family's free parameter t (true for every ζ(ms+·)^{e}, m ≥ 2).

## 2. The gate test (decidable, failable by success; KT-ORTH2 item 6′ in bb's reworded form (a)+(b))

For a family (L_k) in class T and a zero ρ = β + iγ of ζ (γ ≥ 14), define
  (Q1) σ_c(L_k) = abscissa of convergence of L_k (= first real singularity, by Landau);
  (Q2) w_k(γ) = the zero-free width that the non-negativity of L_k, combined with the standard Hadamard-product bounds for ζ
       and L(·,χ) on Re s > 1 (the only known route from Re s > 1 to the strip), yields for ζ at height γ: the largest δ such that the
       derived inequality forbids β > 1 − δ.
**Test G-T.** The family is LIVE iff (L1) σ_c(L_k) is a point determined by a zero of ζ (i.e. a real singularity of L_k lies at
  ρ − a_i for some zero ρ and some i), for some k; or (L2) w_k(γ) · log γ → ∞ as k → ∞ for fixed γ (the k-limit beats the
  classical shape). Otherwise the family FAILS.
  (a) No false closure: a construction meeting the goal (Landau / first-singularity bounds forcing Re ρ ≤ 1/2 + o(1) as k → ∞)
      forces w_k(γ) → 1/2 for every fixed γ, hence passes (L2).
  (b) Non-vacuity: positive control = Deligne's own family F^{⊗2k} over a curve over F_q, where the analogues of (Q1)/(Q2) give
      |α| ≤ q^{w/2 + 1/2k} → q^{w/2} (passes the function-field analogue of (L2)). Negative controls, predicted to FAIL: the dlVP
      triple (3,4,1); the Fejér family P_k(θ) = Σ_{|j|≤k}(k+1−|j|)cos(jθ); the symmetric-power family Sym^k E_t × Sym^k E_t.

## 3. Predictions (falsifiable; outcomes reported as registered)

  P1 (Theorem A, class T). For every non-trivial member of class T whose shifts are not fitted to the zeros (T3), σ_c(L_k) is a
     real point 1 − a_i (a_i real, pole-type singularity of a ζ-factor) or a real zero of a Dirichlet L-factor; it is never a point
     ρ − a_i with ρ a zero of ζ, because ζ has no real zeros in (0,1) and Im a_i ≠ γ by (T3). Hence (L1) FAILS for all of class T.
     Falsified by: a member with a real singularity at ρ − a_i, shifts fixed without the zeros.
  P2 (Theorem B, sub-class T₀). For every member of T₀ and every zero ρ with γ ≥ 14: w_k(γ) ≤ 1/(C_H log γ) where C_H is the
     absolute constant in Re(−ζ′/ζ)(σ+it) ≤ Re 1/(s−1) − Σ_{ρ∈S} Re 1/(s−ρ) + C_H log(|t|+2) (σ > 1, S any set of zeros).
     Uniform in k: the k → ∞ limit does not improve the shape; for the Fejér and symmetric-power families w_k(γ) log γ DECREASES
     in k (prediction: like 1/k). Falsified by: a T₀ member with w_k(γ) log γ unbounded in k.
  P3 (Theorem B′, shared positivity). Every T₀ non-negativity statement holds verbatim for the DMV Beurling zeta ζ_P (Λ_P ≥ 0),
     which has zeros on σ = 1 − a/log(|t|+2) (CITED-RECORD wall2/F2/ladder.md:229). So no argument using only T₀ non-negativity
     (all k) plus properties shared with ζ_P can force Re ρ ≤ 1/2 + o(1). This is closure rule (i) BDR-deletion applied to the class.
  P4 (Weil I steps without analogue over Spec ℤ; to be read at source or in a labelled exposition). Prediction: two steps.
     (N1) the dictionary "global zeros of the fibre = local Frobenius eigenvalues of a sheaf on the base" (Lefschetz pencil /
          the sheaf R^{n−1}f_*ℚ_ℓ), which makes Landau's local-from-global conclusion bite on the zeros; over Spec ℤ the zeros of ζ
          are global and no Euler product in class T has them as local data;
     (N2) rationality with a cohomological formula for the poles of L(U, F^{⊗2k}, t): finitely many zeros, poles exactly at
          |t| = q^{−(kβ+1)} (H²_c = coinvariants, computed by invariant theory from big monodromy), so the convergence radius is
          read off with NO growth penalty; over ℤ the only route to the strip is the Hadamard product, whose penalty C_H log t per unit
          exponent mass (infinitely many zeros, ≍ log t per unit height, plus Γ′/Γ ≍ log t) is what caps w_k.
     The lead's third candidate (finitely vs infinitely many eigenvalues) is the mechanism of (N2)'s penalty, not a separate step.
  P5 (Derived sign lost). The class does not avoid (ii): the sign (non-negativity on Re s > 1) reaches the strip only through the
     completion (pole term c_0/(σ−1) with the wrong sign, archimedean Γ′/Γ in C_H). It does not avoid (i) in the Beurling sense: the
     positivity is a property of every Euler product with Λ ≥ 0 (prime-blind), per P3. Not "out of scope": the sign is for a
     ζ-indexed object.
  P6 (Calibration). DH: FAILS at "no Euler product": Λ_DH(n) has mixed signs so the log-coefficients of the DH analogue of L_k are
     not non-negative (CITED-RECORD dq1/S1:730; a small COMPUTED check will be shown). EP5 (ℚ(√−5), End(E) target): the T₀ positivity
     HOLDS for ζ_{ℚ(√−5)} (Λ_K ≥ 0) and the construction does not fail on EP5 at any RH-type step, i.e. it does not separate the EP5
     target from ζ_K (S4-type failure, recorded as such; the mechanism is not a sign source, so S4's "must FAIL at a named step" is
     reported as NOT MET and the gate verdict is NO independently of it). BDR-deletion / DMV: positivity holds, RH false: the
     sharpest calibration (P3). W (Weng rank 2): no Euler product, no T₀ positivity: the mechanism is inapplicable (not a failure at an
     RH-type step; recorded).

## 4. What would count as a live family (stop condition)

A member of class T passing (L1) or (L2) of §2 under the stated hypotheses; or a PROVED analogue over Spec ℤ of (N1) or (N2)
inside class T. If found: report and stop. Expected outcome: NONE; gate verdict NO; class T closes under (T1)–(T3) by Theorems A, B, B′
(early stop (a) applies to T₀ via the recorded closed obstruction closure rule (i)); constructions outside (T1)–(T3) reported OPEN.

## 5. Budget and method

Theory first. Numerics: Arb (python-flint 0.9.0, [local Python]), ≤ 0.1 CPU-h: (n1) certify the
λ-optimised constant κ(c_0, c_*, M) for the dlVP triple, Fejér P_k (k ≤ 64), Sym^k × Sym^k (k ≤ 64), showing κ_k log-scaled
decreasing; (n2) DH sign-mixing check on the first 60 log-coefficients (CERTIFIED signs). No Lean. No subagents.

# RK-2 track A0 (theory): PREREG (agent A0, 2026-11-06). Written BEFORE any proof write-up or deciding computation.

Binding: RULES.md; PLAN.md §4 (KT-RK2 DRAFT); PREREG_LEAD.md 3dbdc01d (not edited). Inputs read: W1C_memo c810a8ca, REVIEW_W1C,
Y1 §2 (C1)–(C9), rk1/MEMO.md 0ed07669 (version on disk now), CORE 066f9c35 (:30–32, :38–54 closure rule, :64, :104 Derived sign
lost), KT_INDEX 9859ad51 (KT53, KT60, KT62). Source read at arXiv (before this file; reading decides nothing): Hasanalizade–Shen–Wong,
"Counting zeros of Dedekind zeta functions", arXiv:2102.04663v3, Cor. 1.2 and p. 3 (ξ_K entire of order 1, FE). conjecture1_proved = False.

Notation. ℓ := log|D|, D < 0 fundamental; R_K as rk1/MEMO.md §2.1; V_L = C_c^∞(−L, L); x := ηL; θ(x) := 1 − e^{−4x} − 4x e^{−2x} (W1C).
Class C (the D-uniform input class): coefficient sequences c(p^k) = (1 + ε_p^k) log p, ε_p ∈ {−1, 0, 1}, with Ω_K's conductor term ℓ,
Γ_ℂ density and ζ_K's pole terms. Every R_K is R_c for one c ∈ C. Members used: all-split (ε ≡ 1, c = 2Λ) and all-inert (ε ≡ −1).

## 1. What I will try to prove (statements fixed now; constants are predictions)

T-C (certification law, A0(a)). For every complex g ∈ V_L and every c ∈ C:
  R_c(g) ≥ (ℓ − F(L))‖g‖², F(L) := 2 log 2π + 2γ + 4 log 2 + 2(sinh L − L) + 2Λ̄(L),
  Λ̄(L) ≥ λ_max(P^ζ_L) from a Schur test with weight cosh(v/2), evaluated with exact Arb prefix sums of Λ(n) and Λ(n)/n.
  Inputs: Λ_K ∈ [0, 2Λ] (no χ-cancellation), Ω_K increasing (rk1 :213), odd pole ≥ −2(sinh L − L)‖g‖², parity decoupling.
  L_cert(D) := sup{L ≤ L_max : F(L) ≤ ℓ} (0 if none). Range: L ≤ L_max = 8 (all D with ℓ ≤ F(8)); F monotone, so a grid suffices.
  Predictions: F(0+) = 7.6028 (law vacuous for |D| < ~2000); F(L)/e^L ∈ [2.7, 4.0] on L ∈ [3, 8]; L_cert = log ℓ − c_C with
  c_C ∈ [0.9, 1.5] for ℓ ∈ [10², F(8)], c_C → log 3 asymptotically.

T-D (detection law, A0(b)). β = ½ + η real zero of L(s, χ_D), 0 < η < ½; g_η := sinh(ηv)·1_[−L,L] (odd).
  (Iso_K): every non-real zero of ζ_K off Re s = ½ is absent. Then for every a > ½, R_K(g_η) ≤ η^{−2}[−½(sinh 2x − 2x)² +
  4a cosh²x·Ξ_rest(a)], Ξ_rest(a) := ½ℓ − log 2π + ψ(½ + a) + 1/(½ + a) + 1/(a − ½) − 1/(a − η) − 1/(a + η),
  using only Λ_K ≥ 0 (drop −ζ_K′/ζ_K(σ) ≥ 0) and ξ_K′/ξ_K(σ) = Σ_ρ 1/(σ − ρ) (to be PROVED from order 1 + FE, HSW p. 3).
  (∗_K): (sinh 2x − 2x)² > 8a cosh²x Ξ_rest(a) [+ 8η² cosh²((η + η_max)L) S_far] ⇒ R_K indefinite on V_{L′}, L′ > L.
  A′_K (far field): (Iso_K) replaced by: no off-line non-real zero with |γ| < h; above h, S_far bounded with HSW Cor. 1.2 (n_K = 2).
  Predictions: closed form ηL_det ≤ max{2, ½ log(C·ℓ)} with C ∈ [4.5, 7] valid for all η, ℓ ≥ 5; asymptotically ηL_det =
  ½ log(4aℓ/θ²) → ½ log(2ℓ) + o(1) as η → ½, a → ½; far-field threshold h₀(D, ½) ∈ [1.5, 6]·ℓ.

T-G (comparison, A0(c)). For every η ∈ (0, ½) and every ℓ ∈ [F(0+), F(8)]: L_det(D, η) − L_cert(D) ≥ c₀ > 0.
  Prediction: c₀ ∈ [1.3, 2.8]; asymptote log 6 ≈ 1.79 (= log(c_det·c_cert), c_det = 2, c_cert = 3). Leading terms: L_cert ~ log ℓ
  (coefficient 1); L_det ~ (2η)^{−1} log ℓ (coefficient 1/(2η) ≥ 1): equal leading term only as η → ½ (the Siegel case).
  NO OVERLAP predicted. (If certified L_cert ≥ L_det anywhere: STOP, report to the lead, claim nothing.)

T-O (class ceiling; early stop (a), first half). There are explicit G(L) and test functions such that the all-inert (and/or
  all-split) member of C is indefinite on V_{L′} (L′ > L) whenever ℓ < G(L). Hence NO law valid on all of C certifies L with
  G(L) > ℓ. Predictions: G(L)/e^L ∈ [0.6, 1.5] on L ∈ [2, 8]; L_univ ≤ log ℓ + c_O, c_O ∈ [−0.6, 0.6]; and L_det(D, η) − G^{−1}(ℓ)
  ≥ c₁ > 0 on the range, c₁ ∈ [0.3, 1.2], asymptote log 2. The "every cancellation input is circular" half is NOT claimed as a
  theorem; only the PROVED necessary condition (exceeding G^{−1} at D requires an input excluding the all-inert pattern up to e^{2L}).

## 2. Failing controls (all run; each says how it can fail)

FC1 (lead 6′(b)). L_cert ≤ every RK-1 certified cell; L_cert ≤ L* = 1.493945 on EP5's data. Prediction: L_cert = 0 (vacuous) for
  D ∈ {−3, −4, −20, −23} (ℓ ≤ 3.14 < 7.6), so FC1 passes VACUOUSLY; EP5 fails the class-C input (c(6) = log 36 ≠ 0) and, with the
  |c|-generalisation, is vacuous at ℓ = log 20. Registered as WEAK (ORTH-1 G-C lesson): it cannot fail for this law.
FC2 (sharp). F(L) ≥ G(L) at every grid L (the law must hold on the counterfeits, which are in C). Fails if F < G anywhere.
FC3 (lead's detection control). The (∗)-law formula at EP5's zero 0.932970 + 15.668250i (Γ_ℂ, q = 20) and DH's 0.808517 +
  85.699348i (Γ_ℝ(s+1), q = 5), height-γ₀ form with mirror term and Arb Ξ_F: L_det must be ≥ the certified-positive windows
  1.45 (EP5, rk1 E2) and 1.75 (DH, gate3 N ≤ 128). Prediction: PASS with L_det ≥ 3 for both (WEAK: hypotheses (Iso) fail there).
FC4 (sharp; planted zero, KT item 5). For D ∈ {−3, −4, −20, −23, −163, −1003 or nearby fundamental, ~−10^5, ~−10^8, ~−10^12}
  compute R_K(g_η) on the PRIME side in Arb (pole + Γ_ℂ term in position space + finite prime sum), for η ∈ {0.1, 0.3, 0.45}:
  (i) R_K(g_η) ≤ η^{−2}·4a cosh²x·Ξ̄_K(a) (the T-D inequality, true under GRH for K) at every computed L — a violation means a
      derivation error (or a GRH counterexample; then STOP);
  (ii) planted-zero form R_K(g_η) − 2S_η² < 0 at L = 1.001·L_det(D, η) (refusal at L_det); fails if ≥ 0;
  (iii) its first crossing L_pl ≤ L_det; prediction L_pl/L_det ∈ [0.4, 1.0].
FC5. The same prime-side evaluator on the all-inert/all-split members at ℓ = G(L) − 0.01 gives R < 0 (ceiling witness) and on the
  true K gives R_K(g)/‖g‖² ≥ ℓ − F(L) (law consistency). Either failing falsifies T-C or the evaluator.

## 3. Sub-class to close (hypotheses fixed now)

Class 𝓛_C: certification laws whose conclusion R ≥ 0 on V_L is proved from inputs that hold for EVERY c ∈ C at conductor |D|
(Γ_ℂ, Ω_K, pole, Y1/RK reduction). Claim to test: sup over 𝓛_C ≤ G^{−1}(ℓ) < L_det(D, η) for all η, ℓ in range (early stop (b)
for 𝓛_C RELATIVE TO T-D). Not claimed: that the true detection threshold is ≥ G^{−1} (detection sharpness is OPEN); KT60 outcome
predicted (α): A0's laws conclude nothing about a real zero β₁.

## 4. Labels, compute, outputs
PROVED / CITED-READ (HSW at arXiv) / CITED-RECORD / CERTIFIED (python-flint 0.9.0, [local venv]) / COMPUTED.
OPENBLAS/OMP/MKL = 1, ≤ 4 workers, ≤ 6 CPU-h, outputs < 50 MB in rk2/A/. Scripts: a0_law.py (T-C, T-G, T-O grids),
a0_eval.py (prime-side R(g) evaluator; FC2/FC4/FC5), a0_fc3.py (EP5/DH). Any change of plan goes in PREREG_AMEND.md first.

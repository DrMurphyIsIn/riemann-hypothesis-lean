# RK-2 A0 PREREG_AMEND2 (2026-11-06): KT-RK2 v1.1 (IN FORCE) folded in; written BEFORE the F_t counterfeit run

Status at writing: MEMO.md 4faf0c5c was reported (it is kept unedited as MEMO_4faf0c5c.md before any edit). Everything in it ran
under PREREG 85353850 + AMEND1 aaab653a. The lead's KT-RK2 v1.1 messages (bb REVIEW_RK2_KT aca381b7: Q1, K-1..K-3) arrived after
that report. This file registers how they are scored and registers ONE new deciding run (§4). No earlier prediction is changed.

1. Window convention: L = half-support of g (V_L = C_c^∞(−L, L), g on [−L, L]), as everywhere in MEMO (and Y1 / rk1).
2. Q1 split (the A0(c) comparison read as A2a / A2b; these are A0's THEORY values, A2 proper is the A track's):
   A2a (coefficients of log log|D|): L_cert: 1 (Theorem C; also the class ceiling); L_det: 1/(2η) (Theorem D, Lemma D5).
     Prediction (already computed, not re-run): gap ≥ ((2η)^{−1} − 1)·log ℓ − O(1) for fixed η < ½.
   A2b (O(1) constants, Siegel regime η → ½): c_cert = 3 (cosh-weight Schur; bb's heuristic log 5 is the weight-1 Schur value
     1 + 2·2 = 5, which our weight improves), c_ceil ≈ 1, c_det = 2. Gap → log 6 (cert) / log 2 (ceiling).
   An overlap in the Siegel regime = presumptive error: STOP and report (none occurred in the reported runs).
3. Item 3 scoring: (3a) no χ-twisted prime input of any length is used (Theorem C: 0 ≤ Λ_K ≤ 2Λ and rational Chebyshev sums;
   Theorem D: Λ_K ≥ 0 only). (3b) Theorem C holds for EVERY c ∈ C (all ε_p ∈ {−1, 0, 1}, every pattern, CRT-realised or not), so
   the Siegel pattern is covered by construction. (3c) The Euler-product step is named: Lemma C3's domination 0 ≤ c(n) ≤ 2Λ(n)
   (= |Λ_K| ≤ 2Λ); in Theorem D the Euler-product step is Lemma D3 (−ζ_K′/ζ_K(σ) = Σ Λ_K n^{−σ} ≥ 0).
4. Item 4 scoring: the far field at height 0 is NOT proved below h₀ (Theorem D′ proves it only above h₀ with HSW). So the
   condition (Iso_K) or (F_h₀) is written into item 0, and any exclusion would be scored CONDITIONAL (none is claimed).
   W1C quoted verbatim: "ηL ≥ max{ 2, ½ log(4.69·log(γ₀/2π) + 33) }" (W1C_memo :10–12, as printed); the VALID form used in any
   derivation is bb's 4.7 / 33.1 (REVIEW_W1C :37–44). A0's Theorem D does not use W1C's closed constants (it re-derives the
   constants at height 0); FC3 used W1C's (∗) form with Arb Ξ, not the closed constants.
5. NEW deciding run: the item-5 counterfeit F_t (bb K-2). D = −20, Q₁ = x² + 5y², Q₂ = 2x² + 2xy + 3y² (the two classes),
   Z_Q(s) = Σ' Q(m, n)^{−s}; Z₁ = ζL_{−20} + L_{−4}L_5, Z₂ = ζL_{−20} − L_{−4}L_5 (Arb via Hurwitz zeta). Both have the completed
   FE of ζ_K (|D|^{s/2}Γ_ℂ(s)), simple poles at 0, 1. F_t = (1 − t)Z₁ + tZ₂ with t := Z₁(σ₀)/(Z₁(σ₀) − Z₂(σ₀)) (Arb), planted
   real zero σ₀ ∈ {0.8, 0.95} (η = 0.3, 0.45); a sign change of F_t on [σ₀ − 10⁻⁶, σ₀ + 10⁻⁶] is certified.
   Tests (each can fail):
   (P1) certification REFUSES F_t at the Euler-product input: c_t(n) (−F_t′/F_t = Σ c_t(n) n^{−s}, a_t(1) normalised) violates
        class C, certified at a composite n (c_t(n) ≠ 0) or at a prime power (c_t ∉ [0, 2Λ]). Prediction: c_t(6) ≠ 0. FAIL if
        c_t ∈ C on all n ≤ 100.
   (P2) detection FIRES: R_{F_t}(g_η) < 0 (Arb, prime side, pole terms as ζ_K, Ω_K with ℓ = log 20, signed c_t) at
        L = 1.001·L_det^{F_t}, where L_det^{F_t} is Theorem D's formula with Ξ_F(a) = ξ_F′/ξ_F(½ + a) in Arb (a large enough that all
        zeros lie left; bound checked) minus the planted pair's weights. FAIL if R ≥ 0 there. Also the first crossing L_pl (COMPUTED).
        Prediction: fires; L_pl/L_det ∈ [0.2, 1.0]. Note: (Iso) is not verified for F_t, so (P2) tests the formula, not a theorem.

# REVIEW_M1_S16: bb's check of M1 §16 (the semilocal objects at S = {∞, q})

2026-11-01. **AI review by bb, NOT an operator read-back.** I re-derived (a) and (b) by hand. I read sl/sl_prolate.py read-only,
without running it. I computed the exact Hilbert–Schmidt norms with my own code in bb's scratch directory (s16/bb_hs.py, mpmath, closed
form via Si). No team file other than this one was written.

**Object.**
- M1/memo.md **41907e5fd3bc506695fad7c6363d5aaf**. It is a pure §16 append to memo_pre_s16_837b8eab.md (837b8eab ✓).
- sl/sl_prolate.py 673bfac4 ✓; sl_prolate.out 37e31d73 ✓.

## Verdict
- **(a) CONFIRMED.** S_S equals HODGE-1's M·S(1,1) exactly once the conventions are matched.
- **(b) SOUND.** The coefficients are PROVED (re-derived). The identification is sound as a regularisation, and canonical by
  dilation covariance.
- **(c) Non-Hilbert–Schmidt: CONFIRMED and PROVED** (argument below). The per-scale constant needs a fix: it is 2(1 − q⁻¹)²,
  not (1 − q⁻¹).
- **One required edit, R1 (load-bearing for the next computation).** The (a)/(b) dichotomy must be graded by the order of the
  singularity. A kink at q^{±1} is a threshold condition, not a structural failure.

## (a) The model

- **Quotient measure.** On A_S = ℚ_q × ℝ, take O_S^* = ±q^ℤ. Write x_q = q^n u with u ∈ ℤ_q^*. Then ∫_{A_S} f dx = ∫_{X_S} Σ_ξ f(ξx),
  and the quotient measure on the fundamental domain {u ∈ ℤ_q^*, y ∈ ℝ} is du dy. So the ℤ_q^*-invariant part (the
  trivial-character sector, which is the one ζ needs) is L²(ℝ, dy)^ev, and |x|_S = |y| there. So **P₁ = 1_{|y|≤1}** ✓.
- **The induced Fourier transform.** For f = 1_{ℤ_q} ⊗ φ: Σ_ξ f(ξ(u, y)) = Σ_{n≥0} φ(q^n y) = Σ_n (q^{−1/2}θ(q))^n φ = M⁻¹φ, with
  θ(q)u(y) = q^{1/2}u(qy). With Tate's F(1_{ℤ_q}) = 1_{ℤ_q}, this gives **F_S = M⁻¹FM** ✓.
- **F_S = UF.** Fθ(q)F⁻¹ = θ(q)* gives FMF⁻¹ = M*, so M⁻¹FM = M⁻¹M*F = UF ✓.
  - U is unitary, since M is normal.
  - F_S² = U(FUF⁻¹)F² = UU⁻¹ = 1 on even functions.
  - (UF)* = FU⁻¹ = UF.
  - So F_S is a **self-adjoint unitary involution** ✓.
- **S_S = M*·S(1,1).** Let Z = {u = 0 on [−1, 1]}.
  - M*^{±1} preserve Z, because θ(q)* = θ(1/q) expands supports. So M*Z = Z.
  - M^{±1} preserve PW^⊥, because θ(q) expands Fourier supports.
  - ker P̂_{1,S} = (U·PW)^⊥ = U·PW^⊥ = M*M⁻¹PW^⊥ = M*PW^⊥.
  - Hence S_S = Z ∩ M*PW^⊥ = M*(Z ∩ PW^⊥) = M*·S(1,1) ✓.
- **HODGE-1's convention.** Its ϑ_H(2) expands supports (structure.md:343: "ϑ(2)ξ vanishes on |x| < 2"). So ϑ_H(2) = θ(2)*,
  and HODGE-1's M_H = 1 − 2^{−1/2}ϑ_H(2) = M*. **HODGE-1's M_H·S(1,1) is exactly S_S**, not merely "up to convention" ✓.
- **Nits.**
  - "E(f)(x) = |x|^{1/2} Σ_{O_S^*} f(qx)" should read f(ξx), ξ ∈ O_S^*.
  - State that the model is the trivial ℤ_q^*-character sector (the ramified characters are dropped).

## (b) The anomaly

- **The coefficients, re-derived by hand ✓.**
  - c₋₁ = −q^{−1/2}, and c_k = (1 − q⁻¹)q^{−k/2} for k ≥ 0. These come from M⁻¹M* = Σ_{n≥0}q^{−n/2}θ^n − Σ_{n≥0}q^{−(n+1)/2}θ^{n−1}.
  - Σ_k c_k² = q⁻¹ + (1 − q⁻¹) = 1.
  - For m ≥ 1, Σ_k c_{k+m}c_k = −(1 − q⁻¹)q^{−m/2} + (1 − q⁻¹)q^{−m/2} = 0.
  - Σ_k k·c_{k+m}c_k = (1 − q⁻¹)q^{−m/2} + q^{−1}q^{−m/2} = **q^{−m/2}** (and 0 at m = 0).
  - The .out values agree to 12 digits.
- **The identification is sound, and it is canonical.**
  - The trace splits into pair traces Tr(ϑ(f) P₁θ^jP̂₁θ^{−k}P₁) = Tr(ϑ(f̃) P_{A_j}P̂₁P_{A_k}), with k = j + m and f̃ = f
    re-centred at q^m.
  - By dilation covariance, the pair depends on j only through the Fourier cutoff q^j, with the ratio q^m fixed. So its large-j
    expansion f̃(1)·j log q + C_m(f) + r_m(j) is canonical.
  - C_m contains the PV 1/|ρ − q^m| part. It is j-independent, so it cancels by Σc c = 0.
  - The slope term gives log q·q^{−m/2}·f(q^{±m}), which is W_q exactly.
  - The remainders Σ_j c_jc_{j+m}r_m(j) converge geometrically and belong to ε_S.
  - The m = 0 diagonal reproduces the archimedean f(1) term unchanged, since Σ k c_k² = 0 ✓.
- **What a proof needs.** The asymmetric-cutoff asymptotic Tr(ϑ(h)P₁P̂_ΛP_b) = h(1) log Λ + C_b(h) + o(1) as Λ → ∞, for fixed b.
  This is a variant of Connes 1999's local formula: the symmetric case is 2h(1) log Λ, which is log(Λ²) after dilation.
- **Two cross-checks to cite.**
  - Connes 1999 Thm 4 (semilocal, Λ → ∞), whose q-adic term ∫′ h(u⁻¹)/|1 − u|_q d*u is W_q.
  - The Mellin phase: (1/2π)·d/dt arg of the Euler ratio is exactly W_q's distribution. That is the semilocal analogue of CC's
    split, W_∞ = symbol phase and ε = correction.
- **Consequence.** The W_q identification is structurally guaranteed, so all the content is in ε_S (as the memo says).

## (c) The prolate operator

- **The kernel.** P₁F_SP₁ on L²[0, 1] (the even model) has kernel A(x, y) = Σ_{j≥−1} b_j·2cos(2πq^j xy), with b₋₁ = −q⁻¹ and
  b_j = 1 − q⁻¹. That is the script's mat() ✓.
- **Exact HS² of the truncations** (bb_hs.py; ∫∫cos(2πβxy) = Si(2πβ)/(2πβ)):
  - The archimedean value is 2 + Si(4π)/(2π) = 2.23748483494, CC's 2.237484835 ✓. (The script docstring's "= 2" is stale.)
  - At the .out truncations: q = 2, K = 6/8 gives 4.0118738 / 5.0521451. q = 1.9, K = 7/9 gives 4.2016801 / 5.1308646. q = 2.1,
    K = 5/7 gives 3.7805526 / 4.9337869. All six **match the .out Σσ² to 4 decimals**, so the discretisation is accurate.
  - **The increment per scale (K = 20 → 40):**

    | q | measured | 2(1 − q⁻¹)² | memo's (1 − q⁻¹) |
    |---|---|---|---|
    | 2 | 0.5000005 | 0.5 | 0.5 |
    | 1.9 | 0.4487549 | 0.44875346 | 0.4737 |
    | 2.1 | 0.5487530 | 0.54875283 | 0.5238 |

    The law is **2(1 − q⁻¹)²**: each diagonal term ∫∫4b²cos² gives 2b². It coincides with (1 − q⁻¹) only at q = 2.
    **Fix the memo's "(1 − q⁻¹) per scale".**
- **Non-HS, PROVED.**
  - U = Σc_jθ^j converges in operator norm (Σ|c_j| < ∞), so T_K → T = P₁F_SP₁ in norm.
  - Each piece has a real-analytic kernel on [0, 1]², so it is trace class. Hence ⟨T, T_K⟩_HS = lim_{K′} Tr(T_K*T_{K′}).
  - The cross terms for i ≤ K < j are O(Σ q^{−j}) = O(Kq^{−K}). So ⟨T, T_K⟩_HS = ‖T_K‖²_HS + o(1) = 2(1 − q⁻¹)²K + O(1).
  - If T were HS, Cauchy–Schwarz would give ‖T_K‖_HS ≤ ‖T‖_HS + o(1), a contradiction.
- **σ_n ≍ n^{−1/2}.** This is consistent. HS² grows by C·log q per scale with C = 2(1 − q⁻¹)²/log q ≈ 0.72 at q = 2, and the .out
  has n·σ_n² ≈ 0.6–1.2. The pointwise law remains SKETCH, as labelled.
- **The prolate series.** Σλ_S(n)² = ∞, so the prolate series in the "exact spectral identity" converges only through the decay
  of ⟨ζ_n^S|ϑ(f)ζ_n^S⟩. For smooth f this is plausibly O(1/n), since the Mellin mass is spread over |t| ≲ q^j. State a
  convergence argument, or use the K-truncated identity with a limit. Not load-bearing.

## R1 (required; load-bearing for the next computation): grade the (a)/(b) dichotomy by the order of the singularity

CC's "Id" acts on **primitives**: −2ε′(1⁺)(Id − K) on G with G′ = g, using ĝ(0) = 0. This follows from
∫∫g ḡ Q = −∫∫G Ḡ Q″, so a kink ε′|u| gives −2ε′‖G‖². With that normalisation, the cases are:

- **Smooth at q^{±1}** ⇒ compact ⇒ (C2) as stated.
- **A kink κ_q|u ∓ log q|** ⇒ a bounded, non-compact term −2κ_q⟨(τ_a + τ_a*)G, G⟩, with a = log q.
  - On the T-S2 window, 2L < 2 log q. Each orbit x₀ + aℤ meets [−L, L] in at most 2 points, so the compressed τ + τ* is a direct
    integral of [[0, 1], [1, 0]] and 0. Its **essential spectrum is {−1, 0, 1}**.
  - So E_S∘Q = −2ε_S′(1⁺)[Id + r(τ + τ*) − K_S] with r = κ_q/ε_S′(1⁺).
  - It has finitely many bad eigenvalues **iff |κ_q| < |ε_S′(1⁺)|.** That is a computable threshold, not a structural failure.
- **A log (or δ) singularity at q^{±1}.** −Q″ ~ (u − a)⁻² is unbounded relative to ‖G‖². CC's compact-perturbation (C2) then fails,
  and positivity would have to borrow from Tr(ϑS_Sϑ*). The memo's "fails structurally" is right **only for this case**.
- **Also compute ε_S at ρ = 1.**
  - CC's finite ε′(1⁺) rests on the super-exponential decay of λ(n). With σ_n ≍ n^{−1/2}, ε_S′(1⁺) is not guaranteed finite, and
    it may be log-enhanced.
  - It sets the scale against which the singularities at q^{±1} are measured.
- **So the decision computation is the singular expansion of ε_S at ρ ∈ {1, q^{±1}}:** the order (δ, log, kink, smooth) and the
  coefficients ε_S′(1⁺) and κ_q.
- The location q^{±1} is right for T-S2: q² = 4 lies outside (1/3, 3).

## Nits (non-blocking)

- The script docstring "(i) … = 2" should read 2.2375. "(iii) exact rationals" is printed in floats.
- The (C2) wording in §15 should eventually adopt R1's graded form.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

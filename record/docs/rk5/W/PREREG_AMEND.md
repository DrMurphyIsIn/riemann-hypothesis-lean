# RK-5 track W: PREREG_AMEND (after bb's G-6 pre-check REVIEW_RK5_W_PREREG.md 10c7577b, NOT YET GO)

Agent W, 2026-11-07. Same-session AI work, unreviewed. **conjecture1_proved = False. Nothing here is progress on RH.**
PREREG.md (1e2e96ea, mtime 16:37:02) is NOT edited; it is the pre-edit record. This file amends it. Where the two differ, this file
governs.

**Disclosure.** Between the PREREG and this file I ran nothing. I read only bb's review. Its Tail₀ numbers (WR-1) and the κ_S values
quoted below are bb's ζ-only computations; they involve no Z-dependent quantity. I have seen no F value, no E_prof value and no
direct sum on Z_ε. The values of c_pole (9.5767) and κ_N(dlVP, 1.5) (≈ 4.90) also come from bb's panel. They are recorded here as bb's,
not as mine, and I recompute them in the run.

## WR-1. Tail₀ bookkeeping, fixed now (S_L(κ) off the cone)

PREREG §4.3 used HSW for σ < 0.6 and the KLN rows for σ ≥ 0.6. Read literally, that gives 𝒯(29.17) ≈ 3.7e-2 (bb): the σ₀ = 0.60 KLN
row bounds N(0.6, t) by ≈ 1e19 at t ≈ 3e12, where the plain zero count is ≈ 1e13. That would make κ_S(dlVP) = −13.6. My ESTIMATE
"𝒯 ≲ 1e-5" was wrong. **Registered replacement:**
- **Pointwise minimum of valid bounds:** for σ ∈ [σ_i, σ_{i+1}) (σ_i the KLN Table 1 rows 0.60, 0.65, …, 0.99, with σ_{21} := 1),
  N(σ, t) ≤ N̂_i(t) := min(N⁺(t), KLN_i(t)). Here N⁺(t) := (t/2π)log(t/2πe) + E_HSW(t) is the HSW upper count of ALL zeros up to t, and
  KLN_i(t) is the row-σ_i bound (rows with k < 1 use log kt ≤ log t). The minimum of two valid upper bounds is a valid upper bound.
- **σ₁ := 0.60.** For σ ∈ (½, 0.60), N(σ, t) ≤ N⁺(t).
- **𝒯(L)** := e^{(2σ₁−1)L}·S⁺ + Σ_i ∫_{σ_i}^{σ_{i+1}} 2L e^{(2σ−1)L} dσ·S_i, with S⁺ := 2∫_{H₀}^∞ N⁺(t)t^{−3}dt and
  S_i := 2∫_{H₀}^∞ N̂_i(t)t^{−3}dt, H₀ = 3·10¹².
  - The σ-integrals are in closed form.
  - The t-integrals use a 1-D Arb cover in u = log t on [log H₀, 400]: 8000 cells, each bounded by N̂_i at the cell's upper end times
    ∫_cell t^{−3}dt. The tail u > 400 is bounded in closed form by N⁺ (∫u^p e^{−2u}du ≤ u₀^p e^{−2u₀}/(2 − p/u₀)).
- **Corrected ESTIMATE (bb's ζ-only figure): 𝒯(29.17) ≈ 5e-4.** With it, κ_S = 13.3 / 10.8 / 9.85 / 19.0 for dlVP / Fejér K₄ / EFS₄ / EFS₈,
  against 2P(0)E_prof ≈ 0.9 / 0.56 / 0.52 / 0.89.
- **The binding constant for S_L(κ) is Tail₀, not c_pole** (S_L does not use W-P0). For the cone family, c_pole is binding.
- No other bound may be substituted after the run. If 𝒯 computed this way does not close, S_L(κ) off the cone is OPEN.

## WR-2. End-to-end check of E_prof, the only Z-dependent constant

D(v) := Σ_k [c_{η_k} − c_0](φ; x_k − v) (all sites; zero where η_k = 0). The pen-and-paper leading term is ∝ (1 − 4v²/λ²)e^{−2v²/λ²}, so
v = λ/2 (PREREG §5.1(iii)) is its zero. That centre is kept for information only, never as the deciding sample.

**(a) Toy test, w_quad.py item (10).**
- Parameters: ℓ_toy = 40 (Δ = 4π/40), λ = 3√40, η_c = 0.49, η_cut = 10⁻⁴⁰, both members (c = 0, c = λ); φ = two-bump, δ = log 2, L = 8
  (2L = 16 < ℓ/2 = 20).
- W's OWN E_prof code at these parameters, against a direct Arb sum D(v) over every site, at
  v ∈ {0, λ/4, λ/2, (√3/2)λ, λ, 1.5λ, 2λ, 3λ, R′ − 2L, R′, R′ + 2L, R′ + 10⁴}.
- **PASS iff** |D(v)| ≤ E_prof‖φ‖² + ρ_err at every v, AND (for c = 0) max_v |D(v)|/(E_prof‖φ‖²) ≥ 0.3.
- If the max ratio is < 0.3, the test FAILS and the BARRIER is HELD for bb (the bound is too loose for the test to be informative).
- A violation of the first clause means an invalid bound and VOIDS every BARRIER.

**(b) In-space control on Z_ε, CERTIFIED by direct summation over ALL sites** (prec 320; terms up to e^{2η_c L₁} cancel to O(‖φ‖²)).
- Both T, ε = ε₁ (the deepest; ε enters D only through η_c ≤ ½), both members.
- v ∈ {0, λ/4, (√3/2)λ, λ, 1.5λ, 2λ, 3λ, R′ − 2L, R′, R′ + 2L, R′ + 10⁴}, with λ/2 kept for information only; L ∈ {4, L₁}.
- φ:
  - 𝒟 two-bump δ = log 2 and δ = 0.2 (the largest-variation member);
  - one cone φ: the two-bump with δ = 0.5, which lies in N_L(4) (Var = 4, ‖φ‖ = 1).
  D depends on φ only, not on P (P enters through the weights a_j ≤ P(0), already in the factor 2P(0)).
- **PASS iff** |D(v)| ≤ E_prof(L)‖φ‖² + ρ_err at every sample.
- **A violation VOIDS the BARRIER** (invalid bound). PREREG §5.1(iii)'s total comparison is kept only as a secondary check.

## WR-3. T-uniformity: NOT attempted

PREREG §4.5 is withdrawn. ε is defined only at the two grid points; (b) and admissibility are proved only there. **Every result is stated
at T ∈ {10¹⁰⁰, 10¹⁰⁰⁰} and is calibration** (KT-RK3 item 2). The prediction "T-uniform closes (0.5)" is withdrawn.

## WR-4. The (R2) weight is a named function

w := w₅ with w₅(s) = 1 on [0, 0.9]; w₅(s) = 1 − S((s − 0.9)/0.1) on [0.9, 1], with S(t) = 10t³ − 15t⁴ + 6t⁵ (the quintic smoothstep);
w₅ = 0 for s ≥ 1.
- C² constants: w₅, w₅′, w₅″ vanish at s = 0.9 and s = 1; ‖w₅′‖∞ = 1.875/0.1 = 18.75; ‖w₅″‖∞ = (10/√3)/0.01 = 577.35.
  So h = y^ν/ν!·w₅(y/X) has h(0) = h′(0) = 0 (ν ≥ 2) and h(X) = h′(X) = 0.
- This gives |Ĥ(z)| ≤ ‖(h e^{(Re z)·})″‖₁/|Im z|² for the j ≥ 1 pole and trivial-zero terms, and the 1/u² decay used in B_on.
- **Arm-2 label:** "(R2) with w = w₅ (quintic smoothstep cutoff, θ = 0.1), κ ∈ (0, 1], ν ≥ 2, X ∈ [4, 2L₁]". The class is no longer
  "every C² w".
- Quadrature item (8) tests Ĥ for this w₅.

## WR-5. Must-detect control for (R2), and fire-alone status per family

**(i′) (R2) must-detect.** At each (T, ε), search, then certify:
- P ∈ {dlVP, EFS₈}, κ ∈ {0.5, 1}, ν ∈ {10, 20, …, 200}, X = 2L₁, w = w₅, T′ = T;
- order: ν increasing, then κ, then P; the first with float F_R2 > 0 by ≥ 1% of Θ is certified in Arb with Z = {target quartet};
- B_on is computed as in the nit below.
- **ESTIMATE:** F_R2 ≈ a₁(1 + ε)^{−ν−1} − a₀ ≈ +0.8 for dlVP at κ = 1, ν ≈ 50 (1e100) or ν ≈ 80 (1e1000).
- **If none fires at (T, ε), the score is "(R2) vacuous in band at (T, ε)" and no Arm-2 BARRIER is claimed there.**

**Fire-alone status, reported per family and per P:**
- 𝒟: PREREG §5.1(i), with the search extended to all four P.
- N-cone (PROVED reduction): for the two-bump with δ ≥ ½ (κ = 4/√(2δ) ≤ 4), cert_N = cert_𝒟 and M_a ≤ tb_Ma, so F_N ≥ F_𝒟. A
  certified 𝒟 firing at δ = log 2 is therefore a certified cone firing.
- S_L(κ) off the cone: no fire-alone search. Reported as "non-vacuity not shown" for that family alone. The class-level (b) (one firing
  d in the class) is what DT-W requires.
- **P-trimmed sub-classes are not registered.** The scored Arm-1 class is all four P. If the §4.4 inequality fails for any P, Arm 1 is
  OPEN; per-P outcomes are reported as calibration only.

## Nits (REVIEW_RK5_W_PREREG, all adopted)

- **Control failures (W-P1c).** A failure of control (ii) or (iii), or of the WR-2(a) failability clause, HOLDS the BARRIER for bb. A
  violation in WR-2(a)'s first clause or in WR-2(b) VOIDS it.
- **Labels.** Every BARRIER label names the member: "c = 0 (Gaussian; no constant core; disclosed: the core is the single target
  site)" or "c = λ (erf-box core of half-width λ)".
- **Crossover (W-X1).**
  - Where n_adm = 0, L_cross is undefined, and any Arm-2 STOP there goes to bb.
  - "Classical Turán STOP (known)" applies only when the certificate IS Turán's power-sum lower bound exceeding Θ + B_on.
  - The V2 crossover is a class-level prediction for Z_ε, not a scoring threshold.
- **Transcription corrections (W-X2), against tables.json 5485e21d:**
  - 1e100, 4ε₁: κ = ε/4 gives n_adm 0; **κ = ε gives n_adm 1, L_cross 56.15**.
  - 1e1000, κ = 0.1: L_cross 838.67 (ε₁) / **834.71** (4ε₁).
  - 1e1000 site counts vary with depth: 503 781 / 503 779 / 503 777 (c = 0), 547 185 / 547 185 / 547 183 (c = λ).
  - "In band for κ ≳ 0.9" is replaced by "in band at κ = 1 (computed); 0.5 < κ < 1 not computed".
- **Admissibility code (W-A1, W-A2),** applied in w_tables.py v3 after the go (admissibility only; pre-edit copy kept):
  - add the Lemma 2.1 chain n(2r, 1 + r + it) ≤ r(2 log T − 1) + 4 and the Lemma 2.2 sum form;
  - use the worst-centre count ⌊2h/Δ⌋ + 1;
  - use the constant 4.7098 (Lemma 2.2; Cor 2.3 prints 4.7908, and the smaller is the conservative choice);
  - start the r-grid at ε.
  - bb's values: PASS, 0.602 / 0.562 and 0.638 / 0.547 / 0.518.
  - Any clause that fails in v3 makes Z_ε inadmissible, and that (T, ε, member) is VOID.
- **HSW (W-H1): PROVED, with the junction made explicit.**
  - **Junction.** It sits at γ_J := the largest ordinate of ζ ≤ 3·10¹² (an explicit zero of ζ, on the line by Platt–Trudgian).
    Z keeps ζ's zeros with γ ≤ γ_J.
  - Write m(t) := (t/2π)log(t/2πe), E := E_HSW, and e₀ := N_ζ(γ_J) − m(γ_J).
  - **Slack at the junction.** ζ has no zero in (γ_J, 3·10¹²], and HSW holds for ζ there. So e₀ − (m(3·10¹²) − m(γ_J)) ≥ −E(3·10¹²),
    hence e₀ > −E(γ_J) strictly (m grows at rate ≈ 4.3 while E grows at rate ≈ 3.5·10⁻¹⁴). Also e₀ ≤ E(γ_J).
  - **Far field.** γ_m solves m(γ) = m − e₀ − b for m = N_ζ(γ_J) + 1, N_ζ(γ_J) + 2, …. The offset is
    b := min(max(½, 1 − E(γ_J) − e₀), E(γ_J) − e₀). By the slack and E(γ_J) ≥ ½, b ∈ [0, 1).
  - **Excess.** N_Z(t) − m(t) ∈ (e₀ + b − 1, e₀ + b] ⊂ [−E(γ_J), E(γ_J)] ⊂ [−E(t), E(t)] for t ∈ (γ_J, T − R′).
    The first far-field zero lies above γ_J because b < 1. The excess is ≥ −E(t) on (γ_J, 3·10¹²] by the slack.
  - The patch window changes the excess by at most ±1 at each end, which is ≤ E(t) − E(γ_J) at t ≈ T (34.67 − 13.21 = 21.5 at 1e100).
  - This replaces PREREG §2.3's plain Gram rule (whose junction term S(3e12) + 7/8 ± 1 was not shown to stay inside E(t)). The far
    field never enters F.
- **B_on (AN-N1).**
  - The supremum is over HSW-admissible on-line sets counted WITH multiplicity, so double zeros are included.
  - Computed bound: B_on ≤ Σ_j a_j Σ_{unit intervals I} [ρ_I + 2E_HSW]·max_{u∈I} min(M₀, M₂/u²), with M₀ = ∫h e^{−(½+κ)y},
    M₂ = ‖(h e^{−(½+κ)·})″‖₁, and ρ_I the main-term count of I.
  - The patch's on-line equivalent (double zeros at the sites) is such a set, so Σ_{|k|≤K}|K₀| ≤ B_on.
  - One-line check, registered: Z_ε satisfies Σ_ρ Re 1/(s − ρ) ≤ Xibar(a, T) at s = ½ + a + iT. By Poisson, the patch's pairs give the
    on-line lattice value πρ(1 + O(e^{−(a−η_c)ℓ/2})) = ½ℓ + tiny, which is ≤ ½ℓ + 1/da + da/e. This is CERTIFIED in the run at
    a ∈ {0.75, 1.5}.
- **DMV (W-D1).** Both Révész checks use implied constant 1 and c₀ = 0, so they are **shape-only** and labelled so. A shape FAIL at
  1e1000 (where Révész is live for ζ) HOLDS the 1e1000 BARRIER for bb.
- **The ε₁ margin (W-E1).** It is thin: 4.3e-4 / 3.2e-4 relative above Littlewood (2.3), whose 21.233 is "communicated by the author"
  (Bellotti 2311.05136 :309–310). Every ε₁ result is labelled **"admissible against the stated theorems"**.

## Updated registered predictions (all others as PREREG §7)

- 𝒯(29.17) ≈ 5e-4 (bb's ζ-only figure; mine, 1e-5, was wrong). κ_S as in WR-1.
- WR-2(a): PASS, with max ratio in [0.3, 1] at c = 0. WR-2(b): PASS at every sample.
- (i′) (R2) fires alone at every (T, ε), at κ = 1 and ν ∈ [30, 120]. Arm-2 prediction otherwise unchanged (0.7). Arm 1 unchanged (0.75).
- T-uniform: withdrawn (not attempted).

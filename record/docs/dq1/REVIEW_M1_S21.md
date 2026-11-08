# REVIEW_M1_S21: bb's check of M1 §21 (the global object)

2026-11-02. **AI review by bb, NOT an operator read-back.**
- I re-derived 21.1–21.2 by hand.
- I read gl/gl_symbol.py read-only, without running it.
- I ran one check of my own in bb's scratch directory: s21/bb_phase.py, on the partial prime sums against the PNT term, primes up to
  10⁷.
- I spot-checked the §20 fixes.
- No team file other than this one was written.

**Object.**
- M1/memo.md **eb1fe45491caa0a6868487244f804513**. It is a pure §21 append to memo_pre_s21_e42e9462.md (e42e9462 ✓).
- gl_symbol.py a2edaccf ✓; .out 3ee5d4cc ✓.

**§20 delta (the R1 fix was load-bearing).**
- S_p via HS ✓.
- (86)–(90) are now inside the modulo ✓.
- R(t) is log-periodic, the resonant sum is treated via Ψ > 0, and the only open input is Ê₂ = o(1/T) ✓.
- The significance is re-worded ✓.
- **§20 is CLOSED.**

## Verdict
- **(a) CONFIRMED.**
- **(b) Overstated (R1).**
- **(c) The non-convergence is CONFIRMED, but the stated mechanism is wrong for this regime (R2).**
- **(d) NOT justified as a reduction (R3).**

## (a) 21.1–21.2: CONFIRMED

- **E(1_ℤ̂ ⊗ φ).** With x_f ∈ ℤ̂^*, q·x_f ∈ ℤ̂ iff q ∈ ℚ ∩ ℤ̂ = ℤ, and |x| = |y|. So E(1_ℤ̂ ⊗ φ)(y) = |y|^{1/2}Σ_{n≠0}φ(ny) ✓.
- **F_glob = R, directly.** Poisson summation needs no symbol computation. Σ_{n≠0}φ̂(ny) = |y|⁻¹Σ_{n≠0}φ(n/y) + (φ(0)/|y| −
  φ̂(0)). So E(f̂) = E(f)∘(y ↦ 1/y) on E(S(A)₀), and **F_glob = R** ✓. The boundary terms are the poles ✓.
- **The symbol identity** ζ(½ − it)/ζ(½ + it) = π^{−it}Γ(¼ + it/2)/Γ(¼ − it/2) is the functional equation ✓. The .out shows
  A/G = 1 to 10⁻³⁰, and to 10⁻²² at the zeros (a 0/0 limit).
- **Nit.** "M_glob⁻¹ is the Mellin multiplier ζ(½ + it)" holds by analytic continuation only. The Dirichlet series diverges on
  Re s = ½. Say so.
- **21.2 ✓.** R maps {|y| ≤ 1} ↔ {|y| ≥ 1}. So RPR = 1 − P, the Sonin space ker P ∩ ker P̂ is {0}, PP̂P = 0 and every
  CC/prolate term vanishes (λ_n ≡ 0).
- **Two precisions, needed for (d).**
  1. **This is a Λ = 1 statement about the naive pair (P, RPR).** For Λ > 1, P_Λ ∧ R P_Λ R = S_Λ = {Λ⁻¹ ≤ |g| ≤ Λ} ≠ {0}. That
     is Connes's S_Λ of §14. The *complement*-type Sonin space ker P_Λ ∩ ker P̂_Λ is {0} for every Λ ≥ 1. The positivity
     information globally sits in S_Λ − Q′_Λ (Connes (23)), not in a Sonin compression.
  2. **"Collapses to the tautology W = −D_glob."** With every CC term zero, a global analogue of (85),
     "W + ∫fδ_glob = Tr ϑ(f)P̂P", would read W = 0. That is false. So the correct statement is: "the global (85) does not hold
     for the naive pair; W is not captured by it". It is not a valid identity W = −D_glob, unless D_glob is *defined* as −W.

## (b) R1 (required): 21.3 overstates

- **The counterexample is Connes's own Δ_Λ.** "No W_p can arise from traces on L²(C_ℚ) … No L²(C_ℚ) compression can see the
  primes" is false. Connes's Δ_Λ(f) = Tr((S_Λ − Q′_{Λ,0})V(f)) (§14) is a compression trace on L²(C_ℚ) (δ = 0, via the
  isometry E). Its limit is the **full** Weil distribution, all W_p included.
- **Where the primes enter.** They come in through the **subspace** Q′_Λ = proj E(B_{Λ,0}). That subspace is defined from
  S(A), the additive structure, via Poisson. A different Hilbert space is not required.
- **What is correct.**
  - Compressions built from P and F_glob = R alone (multiplicative cutoffs) see no W_p.
  - Geometrically, the W_p are Connes's fixed-point (periodic-orbit) contributions from the non-idele strata (Connes 1999
    §VI) ✓.
- **Re-word:** "the primes enter through the additive/adelic structure (E(B_Λ), Poisson boundary terms), geometrically the
  non-idele strata. They do not enter through multiplicative cutoffs on L²(C_ℚ)". Drop "necessarily STRATIFIED Hilbert space".

## (c) R2 (required): 21.4's non-convergence is right, but the CLT mechanism is not

- **The CLT is the wrong theorem here.** Selberg's CLT (and its prime-sum lemma) concerns t random in [T, 2T] with
  T → ∞ and P ≤ T^{o(1)}. 21.4 is the **opposite regime**: t in a fixed range, P → ∞.
- **What drives it instead.** At fixed t, partial summation with the PNT gives Σ_{p≤P}p^{−1/2−it} = li(P^{1/2−it}) + C(t) +
  o(1). This is a **deterministic** term of size ~ √P/(|t| log P).
- **bb_phase.py** (primes ≤ 10⁷):

  | t | |S_P| at P = 10³ → 10⁷ | |S_P − li(P^{½−it})| | ratio phase at P = 10⁷ |
  |---|---|---|---|
  | 5 | 0.85, 1.77, 5.20, 14.54, 39.47 | 3.32, 3.29, 3.28, 3.30, 3.27 (constant) | −42.6 rad |
  | 25 | rising to 6.10 | 3.89 → 4.24 | −10.8 rad |
  | 45 | rising to 4.64 | 3.25 → 3.34 | +6.9 rad |

  The CLT scale √(2 log log P) is ≈ 2.36 at P = 10⁷.
- **So** the phase is driven by the PNT main term (the pole of ζ at 1), not by a log log P Gaussian. Equidistribution over t,
  and the mean |Φ_P − 1| → 4/π, are correct, for this stronger and deterministic reason. The "(C3)-as-a-limit is ill-posed in
  symbol topology" conclusion stands.
- **Re-label:** "(VERIFIED-NUMERICALLY; mechanism: the PNT main term li(P^{1/2−it}) in the partial Euler product, cf. the
  partial-Euler-product literature on the critical line)". Drop "Selberg-CLT".

## (d) R3 (required): the reduction of S-locality to the stratified/RR-square form is NOT justified

- **What the degeneracy actually shows.** It concerns the naive Sonin pair at Λ = 1 ((a), precision 1). Connes's actual
  global mechanism, (S_Λ, Q′_Λ) with Λ → ∞ (§14: free sign Q′ ≤ S_Λ; open trace formula (16)), lives in L²(C_ℚ) and is
  untouched by 21.1–21.2. §14's S-locality question is a statement about E(B_Λ) ⊂ L²(C_ℚ). Nothing in §21 maps it to an
  intersection pairing on a stratified square.
- **The map to RR-square is asserted, not built.** "That is exactly M1's RR-square form … §14's S-locality form REDUCES to it
  … located in ONE form" asserts an equivalence that no construction supplies. It also contradicts §14's own record
  ("not shown to be equivalent").
- **Keep the forms separate.** Write: "both forms point to the additive/non-idele structure (heuristic); no equivalence is
  shown". Keep two located forms: RR-square (§9–13), and Connes S-locality (§14), with §15–20 as the finite-S negative.
- **21.6 (the stratified Hilbert-space model) is a reasonable proposal.** It should be benchmarked against Connes's E(B_Λ)
  route, which already produces all W_p in L²(C_ℚ).

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

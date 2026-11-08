# REVIEW_M1_S22_23: bb's check of M1 §22 (the stratified model) and §23 (global Λ > 1: benchmark and circularity)

2026-11-02. **AI review by bb, NOT an operator read-back.**
- I re-derived 22.1–22.3 by hand.
- I read gl/gl_strata.py and its .out read-only.
- I read at source: Connes–Consani 2106.01715 (abstract, §1 Thm 1.1, §2.3, §3, Thm 6.4, Cor 6.5), and Connes 1999 (§VIII
  introduction, already on disk).
- I spot-checked the §21 fixes.
- No team file other than this one was written.

**Object.**
- M1/memo.md **57ae00fc5665c42ba0e173f9295e2b80**. It is a pure append to memo_pre_s23_acca0398.md (acca0398 ✓).
- memo_pre_s22.md is 43ec7a10; gl_strata.py 894cab1f ✓; .out d3665a4e ✓.

**§21 delta (load-bearing R1–R3).**
- "W = −D_glob" withdrawn ✓.
- "No L²(C_ℚ) compression" corrected, with E(B_Λ) ✓.
- Selberg-CLT replaced by the PNT term li(P^{½−it}) ✓.
- "ONE form / REDUCES" withdrawn, and two located forms kept ✓.
- **§21 CLOSED.**

## Verdict
- **(a)** 22.2 is PROVED ✓. The 22.1 classification is incomplete as stated (a correction to the statement; it does not bear on
  22.2).
- **(b)** The (log)^{|S|} law is re-derived and its numerics are adequate. The INTERPRETATION label is right, with one precision.
- **(c) R1 (required, load-bearing):** 23.1 is known in substance and must be cited. Its formula also drops the off-line zeros'
  harmonic-potential term.
- **(d)** Fair, with one precision. Given (c), 23.1 and 23.2 are the same criterion, not "two faces".

## (a) 22.1–22.2

- **22.2 ✓.** On the transversal ℚ_p the Poincaré map is x_p ↦ p^{∓m}x_p, and the index is
  |1 − p^m|_p⁻¹·|p^m|_p^{1/2} = p^{−|m|/2}:
  - m > 0: 1·p^{−m/2};
  - m < 0: p^{−|m|}·p^{|m|/2}.

  Times the orbit length log p this gives W_p's coefficients exactly ✓. This is Connes's local term ∫′h(u⁻¹)/|1 − u|_p d*u in
  the half-density normalisation.
- **22.1 needs two additions to be a classification.** The residual groups Γ_J = ±⟨p ∈ J⟩, the circles C_p of length log p, and
  the dense quotients for |J| ≥ 2 are all correct ✓.
  1. **Normalising v_ℓ = 0 for ℓ ∉ J with ℚ^* requires v_ℓ = 0 for almost all ℓ ∉ J.** Adeles with infinitely many positive
     finite valuations (for example x_ℓ = ℓ for every ℓ) have J = ∅ but are not ideles (|x| = 0). They form further Haar-null
     strata that are not in the list.
     - They carry no Lefschetz term. λx ∈ ℚ^*x with every x_ℓ ≠ 0 forces λ ∈ ℚ^*, so the stabiliser is trivial.
     - So W is unaffected, but "the ℤ̂^*-invariant part of X is therefore …" is incomplete as written.
  2. **The archimedean strata (y = 0) are omitted.** They are the source of W_∞. List them for completeness.

## (b) 22.3: the (log)^{|S|} law

- **Re-derived ✓.**
  - Resonant pairs (ms, s) at m ∈ Γ_S have s ranging over an |S|-dimensional exponent lattice.
  - For S = {2, 3} the weights are (c₂c₃)² = (½·⅔)² = 1/9 off the boundary faces.
  - #{s ≤ 1/η} ≈ (ln 1/η)²/(2 log 2 log 3).
  - The prefactor is 2ρ^{1/2}(1 − 1/ρ).
  - So the coefficient is 2m^{1/2}(1 − 1/m)/(9·2 log 2 log 3) ✓, for m = 2 and m = 4/3 alike. At m = 4/3 the boundary cases
    (a = −1, or b = 0 so that c₃(−1) enters) are lower-dimensional.
- **Numerics.** c₂ = 0.10264 vs 0.10317 (0.5%), and 0.0441 vs 0.0421 (≈ 5%, consistent with sub-leading log × log-periodic
  terms). Truncation-independent ✓. Say "agreement to 0.5% / 5%".
- **The INTERPRETATION label is correct.** One precision: "§19's dense resonances … are spurious indices from the
  noncommutative strata, whose exact index is 0".
  - That the contribution of |J| ≥ 2 is zero is **Connes's S-local trace formula** (1999 Thm 4: only single-place terms).
  - It is **not** a naive Atiyah–Bott index. At λ = 4/3 on J = {2, 3} the naive hyperbolic index is
    |1 − 4/3|₂⁻¹·|1 − 4/3|₃⁻¹·|4/3|₂^{1/2}·|4/3|₃^{1/2} = 1·(1/3)·(√3/2) ≠ 0.
  - Re-word: "contribute 0 in the correctly regularised (Connes) trace; the multiplicative cutoff assigns them a spurious
    log^{|S|}".

## (c) R1 (required; load-bearing): 23.1 is known in substance, so cite it and correct the formula

- **Connes 1999, §VIII introduction:** "All zeros will play a role in the spectral side of the trace formula, but while the
  critical zeros will appear per-se, the non critical ones will appear as resonances and enter in the trace formula through
  their harmonic potential with respect to the critical line … its equality with the geometric side … is equivalent to the
  Riemann Hypothesis for all L-functions with Grössencharakter."
  - So the mechanism and the "equality with Weil ⇔ RH" are Connes's (Thm 5 and the passage above).
  - The outer/inner reading is a reformulation of the "harmonic potential": the outer phase (arg O)′ is the Poisson
    (harmonic-measure) smoothing of the off-line zeros' contributions.
- **The formula is wrong as stated.** "lim Δ_Λ(f) = Σ_{CRITICAL zeros} f̂(γ)" drops that term. It should read: Σ_crit f̂(γ) +
  Σ_{non-crit}∫f̂(t)·(harmonic weight of ρ)(t)dt, against Weil's Σ_all f̂(γ_ρ) evaluated analytically. That differs
  exactly when non-critical zeros exist. This agrees with Connes Thm 5 and CC 2021 Thm 6.4.
- **"Trivial inner factor ⇔ RH" is classical.** It is the Hardy-space (Beurling) form of the Nyman–Beurling criterion. The
  Mellin transform maps L²(0, 1) to H²(Re s > ½), and the density of the dilation span is the outerness of the
  pole-normalised ζ(s)/s. Cite Nyman 1950; Beurling 1955 (PNAS, "A closure problem related to the Riemann zeta-function");
  and the Hardy-space treatments (e.g. Nikolski 1995, Bercovici–Foias; not re-read here, so verify before citing).
- **State the normalisation.** ζ(½ − iz) itself has a pole and is not in a Hardy class, so name the normalised function
  ((s − 1)ζ(s)/s² or the Nyman–Beurling form) and the Smirnov class.
- **Re-label:** "23.1 is a reformulation (SKETCH) of Connes 1999's resonance remark and Thm 5, plus Beurling's outerness form of
  Nyman–Beurling. It is not new." The "precise circularity" conclusion stands.

## (d) 23.2, the Nyman–Beurling observation

- **The expansion ✓.** M_S* = Π_{p∈S}(1 − p^{−1/2}θ(p)⁻¹) = Σ_{d|P#}μ(d)d^{−1/2}θ(d)⁻¹, from commuting dilations; the symbol is
  the partial Euler product of 1/ζ.
- **One precision.** This is the **Euler** truncation (squarefree P-smooth d). Nyman–Beurling / Báez-Duarte approximants use
  **Dirichlet** truncations (all n ≤ N, mollified Möbius weights). The two behave differently on the critical line: the
  Euler truncation does not converge, because of the PNT term (§21.4, bb R2). So "building block" is fair only loosely.
- **Given (c), 23.1's outerness is the Beurling form of Nyman–Beurling.** So §19/§21.4 and §23.1 are not "two faces"
  awaiting a link. 23.1 is that criterion. Re-word; Burnol's co-Poisson link is still worth reading at source, as planned.

## The CC 2021 benchmark: verified at source ✓

- Abstract: 31 zeros reproduced ✓.
- λ² = 11 gives a smallest positive eigenvalue of 2.389·10⁻⁴⁸ (Intro and §3) ✓.
- "The radical of the Weil quadratic form contains the range of the map E" ✓.
- Thm 1.1 = Thm 6.4: the spectrum on (Σ_μ E(S₀^ev))^⊥ is formed by critical-zero ordinates; conversely, circles of length
  2πn/s are ζ-cycles ✓.
- Cor 6.5: H(L) ≠ {0} ⇔ sL ∈ 2πℤ for some critical s ✓.
- §2.3: at L = log 3 the smallest eigenvalue is negative at p = 1.9999 and 2.0005, so "an interval of size < 10⁻³ around p = 2"
  ✓.
- **Nits.**
  - "Matches HODGE-1's fake-q window" should be "consistent with". HODGE-1's fakes 1.9 and 2.1 lie well outside CC's 10⁻³.
  - "Computing Δ_Λ would REDO published work" is a fair judgment (CC compute the near-radical and the ζ-cycles, not Δ_Λ
    itself). "Largely" is more exact.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

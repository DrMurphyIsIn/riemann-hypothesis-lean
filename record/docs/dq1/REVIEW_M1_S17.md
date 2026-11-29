# REVIEW_M1_S17: bb's check of M1 §17 (the singular expansion of ε_S at ρ ∈ {1, q})

2026-11-01. **AI review by bb, NOT an operator read-back.**
- I re-read CC 2006.13771 at source: Prop 4.5, (74)–(77), Remark 4.6, (82)–(90), and t(n) on p. 33.
- I re-derived (b), (c) and (d) by hand.
- I read sl/sl_eps.py read-only, without running it.
- I computed with my own code in bb's scratch directory: s17/bb_eps.py (independent E₁ quadrature, and E₂ in both the corrected and
  the script's form) and s17/bb_cal.py (the archimedean calibration of the split).
- No team file other than this one was written.

**Object.**
- M1/memo.md **092142d0db51e99c96df267a61417b4c**. It is a pure §17 append to memo_pre_s17_38b2183d.md (38b2183d ✓).
- sl/sl_eps.py a0ca34e5 ✓; sl_eps.out 77a13142 ✓.

## Verdict
- **(a)** The (84) transfer is VALID, and the E₁/E₂ split is VALID as mathematics. **But the script's E₂ is mis-implemented
  (R1, load-bearing for the evidence).**
- **(b)** CONFIRMED, with a cleaner proof.
- **(c)** CONFIRMED by independent re-derivation and by my own quadrature. The corrected E₂ has the **same sign** as E₁, so the
  log survives.
- **(d)** SOUND. It can be upgraded to PROVED modulo the order of (c)'s remainder, via an explicit two-packet family.
- **The (b2) conclusion stands:** CC's (C2) fails for 2L > log q.
- **§18 (folded in).**
  - (a) Lemma 18.1 is SOUND as computed. "W-a dead" needs a scope qualifier (required), and "W-b worse" is wrong as argued.
  - (b) Remark 18.2 is right in substance, but "any positive X works" overstates.
  - (c) The conclusion is right once scoped to Sonin-type compressions with positive multiplicative cutoffs.

## (a) The transfer of (84), and the split

- **(84)'s weight.** CC (84) reads ε(ρ) = Σ τ(n)⟨ξ_n|ϑ(ρ⁻¹)ζ_n⟩, with τ(n) = λ/√(1 − λ²), ζ_n = ψ_n/√(1 − λ²) and
  ψ_n = (1 − P₁)Fξ_n (Prop 4.5). The text extraction is ambiguous between λ√(1 − λ²) and λ/√(1 − λ²). CC's
  t(n) = λ²ξ_n(1)²/(1 − λ²), with ε′(1⁺) = Σt(n) = 22.9965, fixes it as λ/√(1 − λ²). So the memo's λ/(1 − λ²)·⟨ξ_n|ϑG_n⟩, with
  G_n = ψ_n, is correct ✓.
- **What transfers.**
  - (82) is a support fact (P₁ is unchanged). (86)–(88) and (90) are two-projection algebra. (85) is the semilocal local trace
    formula, so it inherits §16(b)'s status (sound; not proved).
  - Two further inputs are needed:
    - **T = P₁F_SP₁ is compact, self-adjoint and real.** It is the norm limit of the trace-class T_K, and F_S = UF is real
      symmetric (REVIEW_M1_S16).
    - **|λ_n| < 1 strictly (bb, PROVED).** M^{±1} preserve L²[0, 1], because θ(q) contracts supports. So F_Sξ = ±ξ with ξ in
      L²[0, 1] gives FMξ = ±Mξ in L²[0, 1]: an even function with both itself and its Fourier transform compactly supported, so
      it is 0. Compactness then gives ‖T‖ < 1. The truncated σ₁ > 1 is a truncation artefact only.
- **The split ✓.** λ/(1 − λ²)·ξ(x)G(y) = [1 + λ²/(1 − λ²)]·(F_Sξ)(x)(F_Sξ)(y), using (F_Sξ_n)(x) = λ_nξ_n(x) on [0, 1].
  - λ = 0 modes add nothing.
  - Completeness gives E₁ = ρ^{1/2}∫_{1/ρ}^1 K_S(x, ρx)dx, with K_S the kernel of F_SP₁F_S. The script's SiOverZ closed form is
    correct.
  - The identity holds at the level of the functional ∫fε_S, since completeness is strong convergence. Pointwise statements
    about ε_S are distributional.
- **R1 (required; load-bearing for the "E₂ does not cancel" evidence): the script's E₂ divides by λ once too often.**
  - The split gives E₂ = ρ^{1/2}∫Σλ²/(1 − λ²)·**(F_Sξ_n)(x)**·G_n(ρx). The script multiplies `(Xi/safe)·G·wt` with
    Xi = (F_Sξ)(x), i.e. **ξ_n(x)** in place of λ_nξ_n(x). That is wrong by a factor 1/λ_n per mode, which is a sign flip for
    λ_n < 0.
  - **Archimedean calibration (bb_cal.py, N = 256, no mode excluded).**

    | e | E₁/e | (E₁ + E₂ corrected)/e | (E₁ + E₂ script form)/e |
    |---|---|---|---|
    | 10⁻³ | 1.99899 | 22.98475 | 6.52572 |
    | 10⁻⁴ | 1.99990 | 22.99532 | 6.52875 |
    | 10⁻⁵ | 1.99999 | **22.99636** | 6.52905 |

    CC's value is 22.9965. E₁′(1⁺) = 2 = Σλ²ξ(1)² matches CC Remark 4.6 (i).
  - **Corrected semilocal E₂ (bb_eps.py, q = 2, N = 2048, |λ| ≥ 0.99 excluded as in the script).** At
    ρ = 2 − 10⁻², 2 − 10⁻³, 2 + 10⁻³, 2 + 10⁻²:
    - K = 4: 0.2042, 0.2060, 0.2063, 0.2072;
    - K = 5: 0.2519, 0.2550, 0.2554, 0.2563;
    - K = 6: 0.2889, 0.2936, 0.2941, 0.2942;
    - K = 7: 0.3140, 0.3210, 0.3216, 0.3201.
  - My script-form run reproduces the .out exactly (0.0817/0.0838/0.0843/0.0864 at K = 4). So **the memo's E₂ numbers ("0.084 →
    0.054, slowly decreasing in K") are those of the wrong formula.**
  - The corrected E₂ is **positive and increasing in K**, with shrinking increments of 0.048, 0.039 and 0.027 per K (E₁ grows
    by ≈ 0.35 per K). So it has the same sign as E₁ and cannot cancel the log. The (b2) conclusion survives on corrected
    evidence.
  - **Heuristic for boundedness.** The scale-j modes carry λ² ~ q^{−j} relative to E₁'s weight, so E₂'s tail is summable.
  - **Fix.** Use Xi (not Xi/λ) in E₂, re-run, and add the archimedean (E₁ + E₂)′(1⁺) = 22.9965 calibration to Part A.
  - The memo's argument "the excluded head modes are individually smooth" is valid, but only for those finitely many modes. E₁
    itself is a sum of smooth terms with a log, so smoothness of individual terms says nothing about an infinite tail.

## (b) ε_S′(1⁺) = +∞: CONFIRMED

- **A cleaner proof.** ε_S′(1⁺) = E₁′(1⁺) + E₂′(1⁺), where:
  - E₂′(1⁺) = Σλ⁴ξ_n(1)²/(1 − λ²) ≥ 0 termwise;
  - E₁′(1⁺) = lim E₁(1 + e)/e = Σλ²ξ_n(1)² (that is ‖a_S(1, ·)‖², the memo's Parseval route) = +∞.
- **From the closed form.** The diagonal resonant pairs (j, j), with constant weight 2(1 − q⁻¹)², number about log_q(1/e). So
  E₁(1 + e) ≈ (2(1 − q⁻¹)²/log q)·e log(1/e) ✓. That gives 1.6610 per decade of E₁/e at q = 2. The .out (and my run) gives 3.078,
  4.771, 6.333, approaching that slope.
- The per-scale growth 2(1 − q⁻¹)² is the same constant as REVIEW_M1_S16's HS² law ✓.
- The **sign is favourable** (a positive kink at 1, as in CC).

## (c) The log at ρ = q: CONFIRMED, by independent re-derivation

- **Derivation.**
  - K_S(x, ρx) = Σ_{i,j} b_ib_j·2[sinc(2π(β_ix + β_jρx)) + sinc(2π(β_ix − β_jρx))], with b = (−q⁻¹, (1 − q⁻¹), …) and
    β = (q⁻¹, 1, q, …).
  - It resonates at ρ = β_i/β_j = q, i.e. on the pairs (j + 1, j), each with weight 2(1 − q⁻¹)²·sinc(2πq^j x(q − ρ)).
  - That is ≈ log_q(1/(x|ρ − q|)) + O(1) terms ≈ 1, while the non-resonant terms decay like q^{−max}.
  - Integrating over x ∈ [1/ρ, 1] (length 1 − q⁻¹) with prefactor ρ^{1/2} ≈ q^{1/2} gives
    **B = 2(1 − q⁻¹)³q^{1/2}/log q**: 0.51007 at q = 2, i.e. 1.1745 per decade ✓.
  - The ρ = 1/q resonances (j, j + 1) lie outside ρ ≥ 1.
- **My own quadrature** (bb_eps.py, K = 20) gives E₁(2 ∓ e) = 1.7144/1.7379, 2.8884/2.8925 and 4.0693/4.0699 for e = 10⁻², 10⁻³,
  10⁻⁴. These are identical to the .out, with slopes 1.174 and 1.181 ✓.
- **The total singularity at q is ≥ B·log(1/|ρ − q|)**, since the corrected E₂ has the same sign. If the corrected E₂ has a weaker
  log of its own, it adds to E₁'s.
- **Nit.** "identical for K = 16, 20, 24" fails at e = 10⁻⁵ for K = 16 (5.2434 vs 5.2495). That needs q^K ≫ 1/e, so state the
  range.

## (d) (b2) ⇒ CC's (C2) fails for 2L > log q: SOUND, and upgradable

- **The two terms.** In CC's normalisation, −∫(g ∗ g*)ε_S = ∫∫G(x)Ḡ(y)ε_S″(x − y) on primitives G (with ĝ(0) = 0). Write
  u = log ρ and a = log q.
  - From u = 0 there is the favourable diagonal, of symbol order log|ξ| on G.
  - From u = ±a, B log(1/|u ∓ a|) gives ε_S″ ⊃ −B(u ∓ a)⁻² (Hadamard part). That is a compressed convolution of symbol order
    |ξ| with an oscillating factor cos(aξ).
- **Explicit family.** For 2L > a, take G = φ(x − x₀)e^{iξx} + s·φ(x − x₀ − a)e^{iξx}, with x₀ and x₀ + a in (−L, L).
  - The diagonal is ≈ c·log|ξ|·(1 + |s|²)‖φ‖².
  - The cross term is ≈ 2πB|ξ|·Re(s̄·e^{iaξ}·…)·‖φ‖². Choosing the phase of s makes it ≈ −2πB|ξ||s|‖φ‖².
  - So the form is negative for |ξ| large.
  - Packets in disjoint frequency bands are almost orthogonal, so there are **infinitely many negative directions**. The
    conditioning count is infinite, and (C2) fails. The sign of B does not matter, since cos(aξ) takes both signs.
- **The only unproved input** is that ε_S − B log(1/|u ∓ a|) is of lower order at ±a (o(|ξ|) on the packets). That needs the
  corrected E₂ bounded (as above) and E₁'s next-order term. So the label could read "PROVED modulo the remainder order at q" with
  this family written out.
- **Scope ✓.** The failure starts exactly at 2L = log q, i.e. L_g = 0.3466 for q = 2, CC's own window edge. The coefficient is
  q-generic, so fakes behave the same. What fails is CC's step of discarding Tr(ϑS_Sϑ*) ≥ 0; positivity of W itself is untouched.

## §18 (folded in at the lead's request; memo f5877b331b885c7a29ae70e8c2c26ead, a pure §18 append to memo_pre_s18_092142d0.md ✓)

### (a) Lemma 18.1: SOUND as computed. Narrow its scope, and correct the W-b reasoning

**The computation is right.**
- With P₁ replaced by multiplication by χ(|y|)², the middle factor is ∫₀^∞ a_S(x, z)a_S(y, z)χ(z)²dz. That equals
  Σαα′·2[Ĉ(2π(β_ix − β_{i′}y)) + Ĉ(2π(β_ix + β_{i′}y))], with Ĉ(ω) = ∫cos(ωs)χ²ds ✓.
- The resonant pairs carry weight Ĉ(0) = ∫χ² ✓.
- **The real content** is positivity. The free sign needs X ≥ 0, so for any multiplicative X = w(|y|) with w ≥ 0 the resonance
  weight is ∫w > 0. It cannot be tuned to zero. That is a good, clean point.

**Scope (required wording; load-bearing for "W-a is DEAD").**
- (84) and the split ε = E₁ + E₂ are two-projection identities. For a non-projection χ there is no derived ε^χ.
- So the lemma proves that **the E₁-type term F_S X F_S carries the log at q with coefficient ∝ ∫w**. The statement that the
  full correction for a smoothed cutoff carries it (with E₂^χ not cancelling it) is SKETCH.
- State: "W-a is dead for every construction whose correction contains F_S X F_S with X ≥ 0 multiplicative". That is
  PROVED for E₁^χ and SKETCH for the full correction.

**W-b "is WORSE (∝ Λ against the favourable log Λ)" is not right as argued.**
1. The formula keeps the outer range ∫_{1/ρ}^1 from P₁ while rescaling only the middle cutoff. A consistent Λ-cutoff rescales
   both.
2. By the lemma's own mechanism, the favourable ρ = 1 coefficient (the diagonal pairs (i, i), also of weight Ĉ(0)) scales with
   ∫χ² as well. So the ratio of the q-coefficient to the 1-coefficient does not depend on χ.
3. (d)'s failure is about **order** (|ξ| against log|ξ|), not coefficients. So W-b fails for the same reason as the sharp
   cutoff, not "worse".

Replace "worse" with "does not help: the order mismatch is cutoff-independent".

### (b) Remark 18.2: right in substance; one sentence overstates

- **Correct and standard.**
  - On a window, W∘Q has principal symbol ~ (t² + ¼)·2θ′(t) ~ t² log t.
  - The prime terms and poles are relatively compact against it. On g, W_∞ ~ log|D| has compact resolvent on the window, W_p is
    bounded, and the poles have rank 2.
  - So W has finitely many negative directions on every window ✓. That is consistent with the inertia staircase being finite
    (Z1).
- **Correct:** CC's contribution is the *explicit* count (one condition, ĝ(0) = 0, admissible since ζ(½) ≠ 0) ✓.
- **Overstated:** "Any positive X then 'works' in the finite-count sense."
  - The finite count of W is a property of W, independent of X.
  - The finite count of CC's *bound* W − Tr(ϑXϑ*) depends on X. §17 itself is the counterexample: X = S_S has infinitely many
    bad directions past log q.
  - Rephrase to: "W's own count is finite for trivial reasons, so X's value is an explicit small count for W − Tr(ϑXϑ*), which
    S_S fails to give past log q".
- **Wording.** "Infinitely many directions are bad" refers to the bound −E_S∘Q, not to W. For ζ, W has ν₋ = 1 there (the pole
  direction), certified on the full class to L = 1.75 (Y1/Z1). Say so.

### (c) The conclusion: right once scoped

**What is shown.** For S = {∞, q}, the Sonin compression with any positive multiplicative cutoff loses CC's explicit count
past 2L = log q. Three things qualify this:
- E₁^χ is PROVED; the full correction is SKETCH;
- E₂'s non-cancellation rests on the corrected E₂ above;
- (d) holds modulo the remainder order.

For larger S = {∞, 2, …, p}, each q ≤ p in the window brings its own resonance. So **the finite-S Sonin route with positive
multiplicative cutoffs is exhausted at 2L ≤ log 2**, which is S = {∞}, CC's own result ✓.

**Two overstatements.**
- **"The remainder is (C3)."** Phase-space (trace-class) cutoffs X ≥ 0 are not excluded by anything proved. They are only
  *judged* to have "no conceptual gain". An X ≥ 0 giving an explicit small count for W − Tr(ϑXϑ*) would still be a finite-S
  route. Label it: "(C3) is the remaining route *within Sonin-type compressions*; phase-space cutoffs untested (assessment)".
  The parenthetical "(C3) is RH-equivalent" holds over ℚ only via Connes's asserted analogue, with the archimedean leakage
  gap (REVIEW_M1_S14 R1).
- **"Our staircase already does everything the finite-S route could, and further."**
  - It does go further *in range*: Y1 certifies the full class to L = 1.75.
  - But it is a certificate, not a mechanism. The finite-S route aimed at a conceptual proof valid on whole windows.
  - Say "further in certified range".

## Nits (non-blocking)

- "Consistent with HODGE-1 (Strategy I dead past ≈ 0.375), now with a located cause." These are different objects.
  - HODGE-1's 0.375 is the archimedean A = K + pole losing positivity, with the archimedean Sonin trace.
  - §17's failure concerns the semilocal S_S and starts at 0.3466.
  - Say "consistent in direction"; it is not the same cause.
- (W-a) A smoothed cutoff keeps Tr(ϑ(g)Sϑ(g)*) ≥ 0 (that needs only S ≥ 0, not a projection). But it loses (84)'s two-projection
  algebra, so ε_S would need a new derivation. Worth a line in the memo.

No RH-facing claim. T-S2 answered negatively, as the memo says. conjecture1_proved = False. AI review by bb, NOT an operator
read-back.

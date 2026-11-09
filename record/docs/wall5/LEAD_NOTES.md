# WALL-5 lead's notes: structure seen in WALL-3 B's twist (session e4, 2026-10-15)

These are the lead's own derivations, offered as targets for WALL-5. Each is HEURISTIC until a track checks it and bb
reviews it. conjecture1_proved = False. Nothing here is progress on RH.

## N1. N sees only singularities; zeros live on the prime side
- For a Beurling system, N(x) − Ax is governed by the singularities of ζ_P(s)x^s/s (Perron/Mellin), not by its zeros.
- A zero ρ0 of ζ_P is a log-singularity of log ζ_P. It therefore shows up in π_P, ψ_P and M_P as an oscillation of
  size x^{β0}, and is invisible to N except through what it costs elsewhere.
- So "plant a zero but keep N regular" means: make the prime side oscillate at x^{β0} while ζ_P = exp(prime series)
  stays analytic, with controlled growth, in Re s > θ.
- WALL-3 B's Lemma 1 (absolutely convergent Euler perturbations cannot plant zeros) is the statement that this needs
  the conditionally convergent regime.

## N2. The twist's tradeoff, with η = sup Re of ζ's zeros
- ζ_TW = ζ(s)·G(s), with G = 1/(ζ(s+1−ρ0)ζ(s+1−ρ̄0)).
- G's singularities are at s = ρ' − 1 + ρ0, i.e. at Re = Re ρ' + β0 − 1 ≤ η + β0 − 1.
- Heuristic mean-square exponent: θ_ms = β0 − 1 + η.
  - Under RH (η = 1/2) this is θ_ms = β0 − 1/2: B's "mean-square error exactly x^{β0−1/2}". Pointwise, B gets the
    larger 1/(4−2β0) from vertical growth.
- The zero beyond its line needs β0 > (1+θ)/2, i.e. θ < 2β0 − 1. In mean square this reads η < β0.
- θ < 1/2 needs β0 − 1 + η < 1/2, i.e. β0 < 3/2 − η.
- Both together need η < β0 < 3/2 − η, which is possible iff **η < 3/4**.
- **Conjectured consequence:** a CONSTRUCTIVE, unconditional twist with θ < 1/2 and a zero beyond its line needs
  quasi-RH for ζ at some η < 3/4.
  - The project's 7/8 (unrefereed replay) and Liu's 0.874957 (unrefereed preprint) do NOT suffice; pointwise
    θ is worse still.
  - The threshold 3/4 is the natural line (1+θ)/2 at θ = 1/2, the same 3/4 that appears in F2's frontal target.
    Coincidence or structure? To check.
- The non-constructive dichotomy (ζ itself, if RH fails) is unaffected.

## N3. The twist sits ON the "Beurling-RH(θ)" line in mean square
- With η = 1/2, θ_ms = β0 − 1/2, i.e. β0 = θ + 1/2 exactly. That is the boundary of B's conjecture Beurling-RH(θ):
  β ≤ θ + 1/2. Pointwise it sits strictly inside.
- So twists are extremal for that conjecture, and refuting it needs a non-twist construction.
- At θ = 0 the conjecture is RH, so a proof for all discrete systems is RH-hard.
- A COUNTEREXAMPLE at some θ > 0, i.e. a discrete system with a zero beyond θ + 1/2, would show that RH's θ = 0 case
  is not a uniform-in-θ phenomenon, and that integrality, the functional equation or the archimedean place must
  enter at θ = 0.
- In the continuous (extended) Beurling world, planting a zero pair by a smooth prime density
  dΠ = (1 − 2u^{β0−1}cos(γ0 log u))du/log u makes ζ_P ≈ (s−ρ0)(s−ρ̄0)/(s−1)·(entire-ish).
  - Then the obstruction to small θ is the polynomial vertical growth from the planted factor, not any other
    singularity.
  - This is presumably why Broucke's extended-sense examples sit exactly on (1+θ)/2. To check against Broucke
    2409.10051 §6.1.

## N4. Function fields vs Q: the archimedean place
- Over F_q, objects with an FE, an Euler product with non-negative integer place counts, and an off-line zero EXIST
  (WALL-3 E's genus-2 fake, verified by bb and certified by T). So the formal analogue of the Selberg axioms does not
  force RH there; geometry (C×C) does.
- Over Q, the Selberg-class axioms conjecturally DO force GRH.
- The visible difference: the FF fakes have no archimedean place and are periodic in t (all log Nv ∈ (log q)Z).
- Conjecture to test: an FE with Γ-factors of positive degree forces non-lattice frequencies (Kaczorowski–Perelli
  degree theory: degree 0 means Dirichlet polynomials; periodicity is "degree-0-like"), so it EXCLUDES FF-type fakes.
- If that holds:
  - the Γ-factor is NECESSARY for any Selberg-axiom mechanism, since FF fakes refute anything without it;
  - but it is NOT SUFFICIENT, since DH and EP5 have it and fail RH;
  - the paper's finding that the archimedean end is DH-blind (Gate 10) fits the "not sufficient" half.

## Update after bb's in-session analysis (2026-10-15)
- **N2 corrected.** The η < 3/4 derivation is right for the MEAN-SQUARE exponent only. The KT14 slot and Broucke's
  (F) use the POINTWISE N-error exponent, which is larger: B's 1/(4−2β0) = 0.435 under RH, against θ_ms = 0.35.
  - So η < 3/4 is a NECESSARY condition (mean square). The true constructive threshold is STRICTER and must be
    re-derived from the pointwise Perron bound as a function of (η, β0). That is D1(a)'s job.
  - The 3/4 coincidence with F2's frontal target is an OBSERVATION only, until a mechanism links them.
  - If η > β0, ζ's own zeros in (β0, η] are also zeros of TW beyond its line. That doesn't hurt existence, but
    "single off-line pair" stays conditional on RH.
- **N4 upgraded (lattice case): PROVED (elementary; bb's argument, to be written out by D2).**
  - Suppose the frequencies λ_n = q^{k_n} lie in a lattice. Then F is periodic in t (2π/log q), and by analytic
    continuation it is bounded on any pole-free vertical line.
  - On σ ≪ 0 the FE gives |F(σ+it)| = |γ(1−s)/γ(s)|·|F(1−σ−it)|. Here |F(1−σ−it)| ≥ c > 0 (the leading term
    dominates), and the Γ-ratio grows like |t|^{d(1/2−σ)} with d > 0. That is a contradiction unless F ≡ 0.
  - So no nonzero lattice-frequency Dirichlet series admits an FE with Γ-factor of positive degree. No Euler product
    and no Kaczorowski–Perelli are needed.
  - **Genuinely open:** non-lattice but degenerate frequency sets (finitely generated groups of rank ≥ 2;
    "almost-lattice" Beurling norms).

## N5–N7 (lead, 2026-10-15, second pass; HEURISTIC, sent to D1/D2)
- **N5 (D2, finite rank).** If the frequencies generate a group of rank r < ∞, then F(s) = Φ(p_1^{−s},…,p_r^{−s}).
  - On a vertical line the point (p_j^{−s}) follows a dense Kronecker flow on a torus.
  - If Φ continues meromorphically near that torus, the flow returns near regular points, so |F| stays bounded along
    some t_k → ∞. That contradicts the positive-degree Γ-FE growth: the lattice argument, one dimension up.
  - THE CATCH: F may continue in s while Φ has a natural boundary in C^r. Does a finite-rank Dirichlet series with an
    FE force Φ to continue? This is an open, possibly new question.
- **N6 (D1, continuous world).**
  - Planting only the zero pair leaves |t|² vertical growth, which plausibly gives Broucke's (1+θ)/2.
  - Compensating LEFT singularities (at Re s = −a) could make ζ_P decay on vertical lines, and so allow θ ≈ 0 with an
    off-line zero. If so, the continuous world has no RH-type constraint at small θ, and discreteness/integrality is
    essential.
  - Constraints: unit mass at 1 (ζ_P → 1), positivity of dΠ, and dN = exp*(dΠ) being a measure.
- **N7 (logical; conditional on B's Perron bound).** "Zeros at Re ≤ (1+θ)/2 for ALL Beurling systems" is not a
  theorem, unconditionally. If RH fails, ζ violates it; if RH holds, TW does. So Broucke's line is not a universal
  zero bound.

## bb's analysis of N5–N7 (2026-10-15, in-session)
- **N5 is OPEN, and the torus route is likely fatal.**
  - Left of absolute convergence, F's values come from the 1-D continuation in s, not from Φ on the torus, so
    nothing forces boundedness.
  - Estermann (1928), with Dahlquist and Kurokawa: Euler products ∏h(p^{−s}) with polynomial h generally have a
    NATURAL BOUNDARY at Re s = 0 unless h is cyclotomic. So "Φ continues meromorphically" is typically false.
  - **Proposed route:** Bochner (1958) / Chandrasekharan–Narasimhan (1962), FE ⇔ modular relation for general λ_n.
    Show that a positive-degree Γ-FE forces Σ_{λ_n≤X}|a_n| (or a Riesz mean) ≫ X^c. Then contradict finite rank,
    which allows only ≍ (log X)^r frequencies up to X.
- **N6 is a QUESTION; read the literature first.**
  - Sources: Broucke–Debruyne–Vindas (Adv. Math. 2020), Hilberdink's Beurling-RH papers, Zhang (2007).
  - Extra constraint: ζ_P is zero-free and pole-free in Re s > 1 apart from s = 1, by dΠ ≥ 0 and the convergence of
    the Euler product. Compensating left singularities cannot fix anything in Re s ≥ θ.
- **N7 is VALID as a dichotomy, conditional on** B's Perron bound (review pending) and on TW being a genuine Beurling
  system after the small-prime fix (dN ≥ 0).
  - Framing: Broucke never claimed (1+θ)/2 as a universal zero bound (his §6: it is where density stops). So N7
    refutes a HEURISTIC, not a published claim; it is consistent with Broucke §6.
  - Status held until the B review lands.

## bb's B review (2026-10-15): N7 settled; TW passes integrality
- **N7 SETTLED.** "The heuristic 'all Beurling zeros ≤ (1+θ)/2' is false", conditional on B's Perron bound, which the
  independent review found SOUND under RH (θ = 1/(4−2β0)). Existence is non-constructive. Consistent with Broucke §6.
- **TW passes integrality.** Its support is exactly ℕ (frequencies log n), it inherits ζ's VK growth and it has positive
  weights. So it PASSES track P's integrality and positivity steps and still has an exact zero at 0.85.
  - Conditional on RH, integer FREQUENCIES + positivity + EP + (R) + θ<1/2 + density do not force the empty step.
  - What TW lacks is integer COEFFICIENTS and the FE.
  - **The uncalibrated core (CORRECTED wording, bb):** under RH, the uncalibrated core shrinks to mechanisms using
    integer coefficients, a Γ-FE, or (F) at θ ≤ (3−√5)/2 ≈ 0.382, any one of them. Unconditionally, only the slot's
    non-emptiness is known (the non-constructive dichotomy, on which no mechanism can be run).
- **TW's proved range:** θ ∈ ((3−√5)/2, 1/2) = (0.382, 1/2), with the beyond-line threshold β0 > 0.691. KT24's
  untouched range: θ ≤ 0.382 (TW), θ ≤ 0.438 (TWI).

## N8 (lead, 2026-10-15): the measure version of Beurling-RH(θ) looks FALSE, with an explicit example (HEURISTIC until D1 checks it, T certifies it and bb reviews it)
- **Construction.** A continuous system with prime density dΠ = (1 − 2u^{β0−1}cos(γ0 log u)) du/log u on [u0, ∞).
  - Here u0 ≥ 2^{1/(1−β0)}, so the density is ≥ 0 (u0 = 103 at β0 = 0.85). The generalized integers are dN = exp*(dΠ).
  - So dN is a positive measure, and its Euler product holds formally.
- **Exact formula.** With v0 = log u0 and Re s > 1:
  log ζ_P(s) = E1((s−1)v0) − E1((s−ρ0)v0) − E1((s−ρ̄0)v0).
  It agrees with direct quadrature to 1e−17 (`wall5/n8_continuous.py`).
- **Properties.** These follow because −E1(w) = γ + log w − Ein(w), where Ein is entire.
  - ζ_P is meromorphic on C. Its only pole is a simple one at s = 1, and its only zeros are simple ones at ρ0 and ρ̄0.
  - E1(w) ~ e^{−w}/w as |w| → ∞ (with |arg w| < 3π/2), so ζ_P(s) − 1 ≪_σ u0^{1−σ}/|t| on every vertical line.
  - So ζ_P has NO vertical growth. The planted factor's growth (N3's |t|²) is exactly cancelled by the entire part.
    N3 was wrong on this point.
- **The N-error.** In Perron's formula, (ζ_P − 1)x^s/s ≪ |t|^{−2} on every line, so the contour moves to Re s = −a for
  any a. That gives N(x) = 1 + Ax + B + O_a(x^{−a}) for every a > 0, i.e. F_θ for every θ > −∞ (constants ~ exp(c u0^a)).
- **(R).** The Möbius measure is exp*(−dΠ), and its total variation is at most dN. This is the measure analogue of
  |μ| ≤ 1.
- **Conclusion (to check).** This is a positive-measure Beurling system with EP, (R) and N-error O(x^{−a}) for all a,
  with a zero at 0.85 + 14.13i. That would make the measure version of Beurling-RH(θ) FALSE for every θ,
  unconditionally and constructively.
- **Reconciliation with Broucke.** (1+θ)/2 is where DENSITY stops (≍T zeros). A finite set of zeros is unconstrained
  in the continuous world, and β0 can be anything < 1 by taking u0 large.
- **Consequence.** Whatever forbids such zeros (if anything does) is DISCRETENESS. The real question is the discrete
  version.
  - Hilberdink's max(α, β) ≥ 1/2 does not forbid this example, since its prime error exponent is 0.85.
  - So the D1(c)/(d) target is a discrete system with N = Ax + O(x^{θ}), θ small, and one off-line zero. ζ itself has
    α = 0, so small α is not the obstruction.
- **Likely known.** This is a natural exercise (cf. Diamond–Zhang's book, chapter on examples). D1 should check the
  literature before calling it new.
- **Numerics (COMPUTED, mpmath 30 digits).** |ζ_P(ρ0 + 1e−12)| = 8e−12. |ζ_P − 1| at t = 50/200/1000/5000 is
  0.055/0.013/0.0026/0.0005 on σ = 0.6, and 1.1/0.2/0.04/0.008 on σ = 0.

### bb's in-session check of N8 (2026-10-15): HOLDS, with one correction
- **Verified.** The Mellin identity is exact (to 2e−30). The density's minimum over [u0, 1e6] is 0.0397 > 0. There
  is a simple pole at 1 (residue ≈ 0.1227). The only zeros are ρ0 and ρ̄0.
- **CORRECTED growth claim.** For each σ, ζ_P(σ+it) − 1 ≪_σ |t|^{−1} as |t| → ∞, with implied constants
  exp(O(u0^{1−σ})). For |t| below about u0^{1−σ}, ζ_P can be astronomically large (≈ 1e172 at σ = −3, t = 1e5). The
  earlier "≪ u0^{1−σ}/|t| in every strip" is withdrawn.
- **Perron shift: holds.** N = Ax + B + O_a(x^{−a}), with constants exp(O(u0^{1+a})).
- **Stronger consequence.** F holds at θ = 0 in the usual sense (B = O(1)). So the MEASURE version of Beurling-RH(θ)
  FAILS EVEN AT θ = 0, unconditionally and constructively, for positive-measure systems.
- **Novelty.** Not claimed. Check Diamond–Zhang (2016) and Hilberdink–Lapidus first (D1).
- **Still pending:** T's Arb certification and D1's memo. The status is "bb in-session check", not a full referee review.

## N9 (lead, 2026-10-15): reweighting ζ's primes. A proved coefficient lemma and a heuristic θ bound (HEURISTIC part to D1; to bb)
Setting: Λ_P(p^k) = w_{p^k}·Λ(p^k), so ζ_P = ζ·G with log G = Σ e_{p^k} p^{−ks}/k, where e = w − 1. This covers TW
(real w) and TWI-type systems (integer multiplicities: e_{p^k} = m_p − 1 ∈ ℤ). Let ρ0 be a zero of ζ_P that is NOT a
zero of ζ.

**Lemma N9.1 (PROVED, elementary).**
- (a) If Σ |e_{p^k}| p^{−k(β0−ε)} < ∞ for some ε > 0, then G is holomorphic and non-zero near ρ0, so ζ_P(ρ0) ≠ 0.
  This is WALL-3 B's Lemma 1. So that sum diverges for every ε > 0.
- (b) **Real weights:** V(σ) := Σ |e_{p^k}|² p^{−2kσ} = ∞ for every σ < β0 − 1/2. Proof by Cauchy–Schwarz:
  Σ|e|p^{−kβ0'} ≤ V(σ)^{1/2} (Σ p^{2k(σ−β0')})^{1/2}, and the last sum converges iff σ < β0' − 1/2. Then apply (a).
- (c) **Integer weights:** V(σ) = ∞ for every σ < β0/2. Proof: |e| ≤ |e|² for e ∈ ℤ, and p^{−kβ0'} ≤ p^{−2kσ} when 2σ ≤ β0'.
  Then apply (a).

**Heuristic step (to rigorise, D1).**
- V(σ) is the mean-square "variance" of log G on the line σ (Montgomery–Vaughan / Carlson, with log G a
  Dirichlet series).
- V(σ) = ∞, with power growth of the partial sums, should force super-polynomial mean of |G|² on Re s = σ. By
  Plancherel for N − Ax, that would give **θ_2 ≥ σ**.
- If it holds:
  - **Real reweightings of ζ's primes:** θ_2 ≥ β0 − 1/2, i.e. β0 ≤ θ_2 + 1/2. That is the mean-square Beurling-RH line,
    for every real reweighting, and TW attains EQUALITY (θ_2 = β0 − 1/2, proved under RH). This is the structural
    reason twists are extremal (D1(d)): Cauchy–Schwarz is tight when e_p ∝ p^{β0−1}, which is TW's shape.
  - **Integer reweightings (support ⊂ ℕ, integer multiplicities):** θ_2 ≥ β0/2, i.e. β0 ≤ 2θ_2.
    - For θ_2 < 1/2 this is STRICTLY stronger than θ_2 + 1/2. So the discrete conjecture would hold with room in this
      class, and at ζ strength (θ_2 → 0) no zero can be planted at all.
    - Consistent with TWI: 1/(3−β0) = 0.465 ≥ β0/2 = 0.425 at β0 = 0.85.
- **What it does NOT cover:** discrete systems whose primes are not ordinary primes (no "relative to ζ"
  decomposition), and the case where ζ itself has off-line zeros (then G = 1 works).
  - So the open part of the discrete conjecture is "non-arithmetic" discrete systems. Constructing ANY discrete system
    with θ < 1/2 that is not derived from ζ or L-functions seems to be open in Beurling theory itself (FROM MEMORY; D1
    should check Hilberdink, Broucke–Debruyne–Vindas, Zhang).
- **Rigour gaps:**
  - from log-variance to |G|² moments (it needs Gaussian/independence behaviour; the Euler-product structure helps);
  - G's finite order in σ < 1/2, where 1/ζ is uncontrolled;
  - the mean-square versus pointwise θ.

### bb's in-session analysis of N9 (2026-10-15)
- **Lemma N9.1 (a)–(c): CORRECT**, prime powers included.
  - (c) needs e_{p^k} = m_p − 1 for every k. That holds when Λ_P(p^k) = m_p log p, which is the Beurling case with
    integer multiplicities. Also, m_p ≥ 0 gives e ≥ −1.
- **The heuristic as stated was FALSE.** V(σ) = ∞ alone is not enough: with V_P(σ) ~ c log log P, the random-phase
  mean of |G|² is ≈ (log T)^c and Plancherel can still converge.
- **REPAIRED.**
  - By (a), Σ|e|p^{−kβ'} = ∞ for every β' < β0. By partial summation the partial sums at β'' < β' reach
    P^{β'−β''−o(1)} along a subsequence.
  - Cauchy–Schwarz then gives V_P(σ) ≥ P^δ infinitely often, for any σ STRICTLY below the threshold (β0 − 1/2 for real
    weights, β0/2 for integer weights).
  - Corrected heuristic: "V_P(σ) ≥ P^δ infinitely often ⇒ (Gaussian/Bohr) θ_2 ≥ σ".
- **Extra rigour gap.** ζ and G are Euler products over the SAME primes, so their large values correlate. Analyse
  log ζ_P = Σ w Λ p^{−s} directly, not |ζ|²|G|² as if independent.
- **TWI alteration probability, stated explicitly.** From B's definition, ξ_p ≠ 0 with probability |2Re α_p| ≍ p^{β0−1}.
  So E V(σ) ≍ Σ p^{β0−1−2σ}, which diverges iff σ ≤ β0/2 (= 0.425 ≤ 0.465 = TWI's claimed θ).
  - Any version that alters a positive proportion of primes would give V = ∞ for all σ ≤ 1/2.
- **Literature already in B's table.**
  - Hilberdink JNT 2010 (via Révész 2207.00665 Rem. 7): max(θ, sup Re ρ) < 1/2 is impossible.
  - Neamah–Hilberdink 1901.06866: the two largest of the ψ, N and M exponents are equal and ≥ 1/2.
  - Neither forbids a discrete system with N-exponent θ < 1/2 and an off-line zero (ψ and M then carry β0). "Open" is
    still FROM MEMORY. D1 must check Hilberdink's "Well-behaved Beurling primes and integers" (JNT ~2005) and BDR.

### N9.1 KERNEL-CHECKED (2026-10-15, telperion-lean-n9)
- **File and check.** wall3/T/lean/N9Lemmas.lean: 16 theorems in namespace N9, with no sorry, admit or axiom.
  `#print axioms` gives [propext, Classical.choice, Quot.sound] for every theorem.
- **How it was checked.** Against the Mathlib in [local path] (v4.32.0), via leanlock, with
  `lake env lean`; log n9_run2.log. That project was not modified. The wall3/T/lean project has NO Mathlib of its own
  (the lead's brief was wrong).
- **Covered.**
  - (b) N91b and N91b_contra: general index ν injective with ν ≥ 1, which covers primes and prime powers.
  - (c) N91c and N91c_contra.
  - (a) lemma_a: pointwise exp(Σ e ν^{−s}) ≠ 0 under absolute convergence.
  - The TW local-coefficient identity: c_1 = 1 − 2Re α, c_k = |1−α|² ≥ 0.
- **NOT covered.** Holomorphy of G, ζ_P = ζ·G, ζ_P(ρ0) ≠ 0, the identification of log G, bb's partial-summation growth
  step, the heuristic θ_2 ≥ σ, TWI probabilities and the 1170 count. Mapping: wall5/T/N9_KERNEL.md.
- **Label.** KERNEL for the listed statements. Statement fidelity is lead-read and still needs bb.
- **bb statement-fidelity check (2026-10-15): FAITHFUL.** Final label (bb):
  - N9.1(b), (c) and the contrapositives: KERNEL.
  - (a): KERNEL pointwise only.
  - NOT kernel-checked: the ζ_P = ζ·G decomposition, holomorphy, the partial-summation growth step and the heuristic.
  - c_1 = 1 − 2Re α is stated at N9Lemmas.lean l.181.

### N8 CERTIFIED (ARB, 2026-10-15, wall3-T-telperion)
- **Certificates.** wall5/T/N8_continuous.cert.json, plus D1_R2_continuous.cert.json.
- **Method.** A branch-free form, ζ_P = e^γ v0 (s−ρ0)(s−ρ̄0)/(s−1) · exp(Ein(a) − Ein(b) − Ein(b̄)).
- **Results.**
  - A winding-1 zero box in [0.84, 0.86] × [14.12, 14.15].
  - Exactly one zero in [0.3, 1.5] × [1/20, 100].
  - With the pole counted, winding 0 on [0.3, 1.5] × [−1, 100].
  - Ball values of |ζ_P − 1| match the mpmath numbers.
  - Residue A = 0.122010758984.
- **Tooling caveat.** acb.expint ball widths are erratic in precision for |w| ~ 1e2. T now tries several precisions and
  keeps the tightest. This produced garbage balls, never false certificates.

## N10 (lead, 2026-10-15): does the discrete conjecture bifurcate on SUPPORT RIGIDITY? (HEURISTIC; to D1, then bb)
The surviving conjecture is "discrete Beurling-RH(θ)": integer multiplicities. But "integer multiplicities" is not
rigid when the g-prime POSITIONS are free. A unit atom at q can be moved to q·e^δ. Relative to the base, that is a
weight −1 at log q and +1 at log q + δ: integer weights, but nearly cancelling. So a discrete system with free positions
can emulate a small REAL-weight perturbation of its prime side. Two consequences to test.

**(a) Prop D(int) may need well-spaced support.** The integer energy bound β0 ≤ 2σ (D1 §D.1) counts each moved atom as
2 units of energy. For two atoms δ apart the Montgomery–Vaughan error term is O(1/δ), so the diagonal is not the mean
square. Question Q-A: which of (H1)–(H6) excludes near-coincident atoms? If none does, Prop D(int) is wrong as stated
for free supports, and must be restated for supports with a spacing condition (e.g. support ⊆ ℕ, as the Lean mapping
already says).

**(b) The position twist (test object).** Move ζ's primes: q_p = p·e^{δ_p}, multiplicity 1, with
δ_p ≈ −c·p^{β0−1}cos(γ0 log p + φ)/log p chosen so that the prime-side perturbation s·Σ δ_p p^{−s} + … has a log-singularity
at ρ0. Everything is discrete (all multiplicities 1), support not in ℕ.
- Position perturbations carry an extra factor s: q^{−s} − p^{−s} = p^{−s}(e^{−sδ} − 1) ≈ −sδ p^{−s}. So they are
  REAL-type at the N9.1 level: the Cauchy–Schwarz threshold for Σ δ_p² p^{−2σ} = ∞ is σ < β0 − 1/2 (real), not β0/2
  (integer). (PROVED-SKETCH; the N9.1 argument with e_p := s·δ_p, s bounded near ρ0.)
- But the factor s costs vertical growth, so pointwise θ may be worse than TW's, and even the mean-square θ is unclear:
  at height t the pair (log p, log p + δ_p) stops cancelling once |t|δ_p ≳ 1, i.e. p ≳ t^{1/(1−β0)}.
- No exact position twist exists: matching 1/(ζ(s+1−ρ0)ζ(s+1−ρ̄0)) prime by prime needs q = p·(…)^{−1/s}, which depends
  on s. So the planted zero is approximate (Rouché), like TWI's, and a Lemma-L-type statement is needed.

**Question Q-B (D1, construction + numerics).** Build the position twist at β0 = 0.85, sieve to 10^9 with controls:
- does a zero appear near ρ0 (mpmath; Arb box via T)?
- θ_ms and θ_pw, against TW (0.35 / 0.435 under RH) and against Prop D(int)'s floor β0/2 = 0.425.
Outcomes:
- θ ≈ 0.35: support rigidity is the operative notion, and the discrete conjecture bifurcates into (D-free: β ≤ θ+1/2,
  attained by position twists) and (D-arith: support ⊆ ℕ, β ≤ 2θ for controlled ratios).
- θ ≥ 0.425: integer multiplicity per se costs, regardless of support, and Prop D(int) extends to free supports. Then
  the mechanism behind it must be found (it is not the energy count).

**Question Q-C (logic).** (D-arith) at θ = 0 says: an integer-coefficient Euler product over ℙ with N = Ax + O(x^ε) has
no PLANTED zeros right of 0. For m_p ≡ 1 (ζ itself) this is vacuous: it concerns zeros of ζ_P that are not zeros of ζ.
So (D-arith) does NOT contain RH, and might be PROVABLE in general (not only for controlled ratios). State the exact
general conjecture and what a proof would need beyond N9.1(c) (KERNEL) + the Plancherel step.
- Kernel-level corollary already available (N91c_contra): planting a zero at Re β0 by altering integer multiplicities
  of ζ's primes forces Σ_{altered p} p^{−2σ} = ∞ for all σ < β0/2, i.e. ≫ x^{β0−ε} altered primes up to x.

### N10 Q-A resolved (2026-10-15): Prop D(int) already covers polynomially spaced dipoles (D1; bb concedes)
- (H1) requires polynomial log-separation y^{−A′}. Step 4 takes the MV window at Y ≍ y^{A′} ≫ 1/δ, where the ±1
  dipole no longer cancels, and (H5)'s all-height polynomial bound pays for the height. Plancherel's 1/|s|² weight is only
  polynomial, while the energy seen there is exp(y^c), so the window counts and nothing is overcounted.
- bb's dipole picture: a dipole is an effective real weight ≈ δ|t| at height t. Emulating TW's p^{β0−1} at height γ0 needs
  δ_p ≈ p^{β0−1}/γ0, which is polynomial spacing, inside (H1). bb's early read (θ < 1/2 via dipole transfer) is WITHDRAWN.
- Prediction (D1, HEURISTIC): the all-primes position twist has θ ≈ 1/2. Q-B's sieve arbitrates the uncontrolled case.
- Remaining escape: super-polynomially close atoms, which escape (H1) but cannot plant a zero at a fixed height (δγ0 too
  small). HEURISTIC.
- So "support rigidity" is NOT the operative notion for polynomially spaced systems; integer multiplicity costs by itself.
  The discrete conjecture does not bifurcate there. N10's premise is corrected.

## QUEUED NEXT ROUND (on the user's approval, 2026-10-15): formalise Mori's κ-extension on the Liu replay
- Premise: Liu Thm 21.1 = our kernel-checked `liu_zeta_zero_free`. Target: Mori's Props 3.1 (κ-extension, κ* =
  37495707/50000000) and 4.1 (row count), and the terminal inequality E < −1/(5·10⁹), giving θ = 43747851/50000000.
- Outcome either way: a kernel-checked improvement to the best QRH constant, or a located error in Mori.
- Full governance: read-back, grant, Comparator, as for the Liu nodes. Start when Q4, D1 and h11000 have landed, so the
  machine is not oversubscribed. bb's comparison: [auditor's tree]/review_mori_qrh/.

### N10 Q-B resolved (2026-10-15, D1; COMPUTED to 10^9; Arb request R3 pending): position twists give θ ≈ 1/2
- Construction: the EXACT position twist, a monotone transport of du/log u onto N8's density, q_p = T(p), every prime
  moved, multiplicity 1. It has an EXACT zero at ρ0 (float winding 1.0000; Arb pending).
- At 10^9: θ_ms ≈ θ_pw ≈ 1/2. sup|N − Ax|/x^{1/2} is flat at ≈ 0.10 over 2^15–2^29; slopes 0.48–0.50 at γ0 = 14.13 and
  21.02. Random-phase controls sit at the same N-floor with M-slope 0.51 against 0.846 planted, so the planted zero is
  detected while N is unaffected beyond the discretisation floor.
- This is the THIRD pre-registered outcome: not 0.35 (twist line) and not 0.425 (Prop D(int) floor), but the
  random-discretisation floor 1/2 (Broucke–Vindas). D1's prediction was right.
- Conclusion: free positions do not beat 1/2. There is NO support-rigidity bifurcation. N10's premise is withdrawn;
  integer multiplicity costs by itself, and the discrete conjecture stays a single OPEN statement.
- Side finding: the naive first-order tuning has a branched near-double pole at 2ρ0 − 1 (visible as x^{0.70}); higher
  orders matter. Next for D1: Hilberdink's spacing-free mean-value trick for (H1).
- **Scope decided by the user (2026-10-15, directly to bb): stop after the arithmetic.** Phase 2 (kernel-checked rational
  core, incl. the certified lower bound 11/27550000000 on the premise margin) + a one-page note (analytic steps unverified; a
  κ-extension of the OpenAI Lean = 42-file fork), then CLOSE. Phase 4 (conditional theorem) STRUCK: on the probe interface the
  hypothesis is equivalent to the conclusion (bb's referee). Phase 2b (κ-sweep) NOT chosen. Fork NOT authorised. Contrarian
  session's scale table and G1–G3 gate: mori/CONTRARIAN_NOTES.md.

## Tooling follow-ups recorded 2026-10-15 (not in any PR yet; low priority)
- `judge.py --heavy --build-plan` should REFUSE a `judge_via = heavy` node that has neither a `[compose]` table nor
  `heavy_build_targets`, so a manual dispatch cannot burn a 300-min runner on an infeasible monolithic replay (h11000 case).
- Design H11K_Compose once as the generic implication "ladder_of_bands (8 BandHyps) + ONE Turing-band statement → capstone",
  with the band statement as a binder, so every future Turing band is judged compositionally at one chunk closure.
- Template edge rule to decide at the next band: "place the top edge in the widest local gap" (contrarian).

### R3 status (2026-10-15, lead): Arb box for the exact position twist's zero NOT produced
- D1 requested it (position_twist.md "See T_REQUEST R3"); T never picked it up; wall5/T/ holds only D1_R2_continuous and
  N8_continuous certs. Not a routine box: the tail R − R_Y needs a prime-irregularity (Lemma-L-type) remainder, i.e. an explicit
  ψ(x) − x bound wired into arb_fakes. Not started (nothing new starts without the user's word).
- bb closes N10 Q-B as "COMPUTED (float, 1e9 sieve, winding 1.0000 on |s − ρ0| = 0.05; θ ≈ 1/2), NOT certified; R3 unfilled".
  Reopen if the user commissions R3. conjecture1_proved = False.

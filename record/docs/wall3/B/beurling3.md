# WALL-3 / B: a θ < 1/2 Beurling fake with a zero beyond (1+θ)/2 (task title: "a ζ-strength Beurling fake, or a theorem that none exists")

**Terminology (auditor fix 1).** "ζ-strength" means ζ's own θ = 0, as in the H review. None of the objects here is
ζ-strength. TW has θ = 0.435 at β0 = 0.85 (conditional on RH; θ ≤ β0 + ε unconditionally (elementary upper bound only)). The KT14 slot this track fills is
"θ < 1/2", stated as such.

2026-10-14. Track B of WALL-3. All AI work, not yet reviewed. **conjecture1_proved = False. This is not progress on RH.**

Labels: PROVED, COMPUTED (with the script), ARB, CITED-READ, CITED-ABS, FROM MEMORY, CONJECTURED, SPECULATIVE. "Under RH"
means assuming the Riemann hypothesis for ζ itself; that assumption is part of the label.

## 0. The short version

Verdict: **GO for the object as PLAN.md states it, CONDITIONAL on RH for ζ (existence unconditional only via a
non-constructive dichotomy). OPEN (with a sharper target) at true ζ strength.** No non-existence theorem is claimed (§0.1).

The PLAN asks for a Beurling system with an Euler product, (R), N(x) = Ax + O(x^θ) with θ < 1/2, and an off-line zero
with real part greater than (1+θ)/2. This track finds one, by twisting ζ. Write ρ0 = β0 + iγ0 and α_p = p^{ρ0−1}. Then:

- **TW (real weights).**
  - Definition: ζ_TW(s) = ζ(s) / (ζ(s+1−ρ0) ζ(s+1−ρ̄0)), up to a finite correction at the small primes.
  - It is an Euler product over the ordinary primes, with positive prime weights 1 − 2Re(α_p^k).
  - Its generalized integers are the ordinary integers n, with real weights a(n) > 0.
  - Under RH it has (R), a simple zero exactly at ρ0, and:
    - N = Ax + O(x^{θ+ε}) with θ = 1/(4−2β0), pointwise (PROVED, conditional on RH; θ ≤ β0 + ε unconditionally (elementary upper bound only));
    - the error is exactly x^{β0−1/2} in mean square, with a matching Ω (PROVED, conditional on RH).
  - For β0 ∈ ((5−√5)/4, 1) = (0.691, 1), this θ is below 1/2 and β0 > (1+θ)/2.
- **TWI (integer multiplicities, random).**
  - Each ordinary prime is kept, deleted or doubled (m_p ∈ {0, 1, 2}), with E m_p = 1 − 2Re α_p.
  - This is a genuine discrete Beurling system. Its integers are the ordinary integers with integer multiplicities.
  - Almost surely its zero is exactly at ρ0.
  - Under RH plus a standard random-series lemma (Lemma L, sketched, not written out), N = Ax + O(x^{1/(3−β0)+ε}).
  - This is beyond the line for β0 ∈ ((7−√17)/4, 1) = (0.719, 1).
- **Non-constructive existence (§3.3).** If RH fails, ζ itself is such an object; if RH holds, TW is.
  - This only shows that the KT14 "θ < 1/2" slot is provably non-empty. It cannot be run as a calibration object.
  - Its TW half rests on the Perron bound (iii-c), which awaits the referee.
- **Numerics (COMPUTED, up to x = 1e9, with no-zero controls in the same sampler).** At β0 = 0.85:
  - TW has an effective error exponent of 0.39–0.41 across four values of γ0;
  - TWI has 0.38–0.48 across four seeds, and its no-zero control 0.31–0.54;
  - the natural line is then about 0.70–0.74, well below 0.85;
  - the planted zero shows up in the Möbius sum M_P as a steady x^{0.85} term, which is absent in every control.

**What this does NOT give is ζ strength (θ = 0).**
- Every construction here (and the one in the literature, BDR 2023 below) satisfies **β ≤ θ + 1/2**.
- At θ → 0 that line and (1+θ)/2 meet at 1/2, so the margin by which the zero passes the natural line shrinks to 0.
- **The "missing object" in PLAN.md is therefore mis-specified for θ < 1/2.**
  - (1+θ)/2 is not where zeros stop. It is the line where density theorems stop (Broucke 2024 §6).
  - The real ζ-strength target is a zero beyond θ + 1/2.
  - At θ = 0, a theorem forbidding such zeros for all systems is a statement that contains RH.
  - So KT14 at ζ strength cannot be calibrated by any object this track can build. Section 5 gives the precise statements.

## 0.1 Auditor framing (binding notes, applied)

**(a) Construction obstructions, which are about methods.** None of these is a non-existence theorem.
- Lemma 1 (§2.3, PROVED): absolutely convergent Euler perturbations cannot plant zeros.
- BDR's Landau argument (CITED-READ): adding primes alone cannot do it either.
- Broucke–Vindas/BDR (CITED-READ): random discretisation of a continuous system leaves an error of order x^{1/2}.
- The twist and variance barriers (§2.4): these are HEURISTIC.

**(b) Non-existence theorems.** None is claimed here, and none is known to me or to the literature helper.
- The only theorem in this direction is Hilberdink's max(α, β) ≥ 1/2 (CITED-ABS; for discrete systems only).
- It places zeros or singularities *at or right of* 1/2, so it is a lower bound, not a prohibition.
- The conjecture Beurling-RH(θ) in §5 is CONJECTURED. It would be a (b)-type statement, and it contains RH.

**"(F) intact" is NOT claimed.**
- Planting the zero does cost (F). The N-error exponent rises from 0 (ζ) to at least β0 − 1/2.
- That cost is PROVED (conditional on RH): in TW the error is Ω(x^{β0−1/2−δ}) (§3.1 (iii-b)).
- What survives is (F) at some θ < 1/2, which is weaker than (F) at θ = 0.

**Track T certification (ARB).** wall3/T/certs/B_twist_REAL*.cert.json; provenance "Arda main 2dfc6eeee"
(arb_fakes); certs wall3/T/certs/B_twist_REAL.cert.json and B_twist_REAL_all_*.cert.json; T's helper
scripts are on the unpushed local branch wall3/telperion-certs.
- **What is certified.** For every TW run in §4 (β0 = 0.6, 0.75, 0.85 × four γ0, and 0.95). Hence **5 beyond-line
  objects are certified** with a full zero count: β0 = 0.75, and 0.85 × four γ0. β0 = 0.6 is not beyond the proved
  line, and β0 = 0.95 has no zero-count certificate.
  - Bookkeeping note: the γ0 = 21.02 cert records `contains_B_float: false`. That is a bug in the cert: it compared
    against the γ0 = 14.13 value. My A = 1.0401602106664787 lies inside the ball 1.04016021066648 ± 8.8e-15.
  - a winding-1 zero box around ρ0;
  - except at β0 = 0.95 (not run), exactly one zero and no poles in [~0.7, 1.5] × [1/20, 100];
  - the residue A, matching mine to 1e-14.
- **No Euler tail is needed** for these certificates, because the closed form absorbs it.
- **What is not certified.** No rigorous boxes exist for TWI: it has no closed form, and its remainder hypothesis is the
  open (F) statement itself. No T_REQUEST was filed for TWI for that reason.

**T's caveat, adopted.** Every θ marked "under RH" is **CONDITIONAL**.
- Unconditionally, the poles of ζ_TW at ρ0 − 1 + ρ_ζ are only known to lie at Re < β0. So the unconditional θ of TW is
  close to β0, and its line (1+θ)/2 is above β0.
- Unconditional existence rests only on the dichotomy of §3.3, which is non-constructive.

**Error hunt (COMPUTED, errhunt.py → out/errhunt.txt).**
- H1, independent coefficients: a_TW = 1 ∗ g, with g built directly from the local polynomial. It agrees with the sieve
  to 9e-16 for n ≤ 1e6. My first version of this check had a bug (untwisted primes not zeroed) that showed a spurious
  mismatch of 239; fixed and re-run.
- H2, float accumulation: cumsum minus math.fsum is 5e-4 at x = 1e8. That is negligible against |E| ~ 1e3.
- H3, pipeline sanity: plain ζ through the same code gives a block sup of |⌊x⌋ − x| equal to exactly 1.
- H4: N(1e8) − A·1e8 = −896, against x^{0.4} = 1585, so it is consistent.
- The exact residue A for TW is confirmed independently by T (ARB).

**Plots (auditor note 3).**
- out/fig_N_M_b0.85.png and out/fig_N_M_b0.75.png show, for every seed, γ0 and control, the per-block sup|N−Ax|/x^{1/2}
  and sup|M_P|/x^{β0}.
- M_P/x^{β0} is flat for every planted run and decays roughly like x^{−0.35} for every control. N/x^{1/2} decays for both.
- **One honest flag:** at the same x, TW's N-error is about 1.5–2x that of its phase control RCTRL. The planted zero
  does inflate N's amplitude in this range; it does not change the decay. TWI and ICTRL overlap.

## 0.2 Unconditional upper bound on TW's θ (PROVED, elementary; from the review)
- Write ζ_TW = ζ·G, where G = Σ g(m) m^{−s} is multiplicative.
  - For p ≥ x1: g(p) = −2Re α_p, g(p²) = |α_p|², and g(p^k) = 0 for k ≥ 3.
  - The small primes contribute C(s), whose coefficients are bounded by 2^{ω(m)}·m^{β0−1}·O(1).
- So |g(m)| ≪ 2^{ω(m)} m^{β0−1}.
- N(x) = Σ_{m≤x} g(m)⌊x/m⌋ = x Σ_{m≤x} g(m)/m + O(Σ_{m≤x}|g(m)|).
- The second term is ≪ x^{β0+ε}. The tail x·Σ_{m>x} g(m)/m is absolutely convergent and also ≪ x^{β0+ε}.
- Hence N = Ax + O(x^{β0+ε}) unconditionally. This is an UPPER bound. The true exponent is β0 − 1 + Θ_ζ, where
  Θ_ζ = sup Re ρ_ζ.

## 1. Literature

A literature helper subagent downloaded primary sources into refs/. The items below are labelled by what *I* read.

| source | what it says (relevant part) | label |
|---|---|---|
| Broucke 2024, arXiv 2409.10051, §1 and §6.1 | (1+θ)/2 is the optimal range for **zero-density estimates**. For θ = 0 this is shown by ζ; for θ ≥ 1/2 by the Thm 6.3 system (zeros on (1+θ)/2); for θ < 1/2 there is only the extended-sense system ζ((s−θ)/(1−θ)), whose multiplicities n^{θ/(1−θ)} are unbounded, so (R) fails. Broucke states only that the range "should be optimal for any θ". Nothing about single zeros beyond (1+θ)/2. | CITED-READ |
| Broucke–Debruyne–Révész 2023, arXiv 2309.01567 ("BDR"), §1 and §5 | **The closest construction in the literature.** Thm 1.3, under RH: [α,β]-systems (ψ-exponent α, N-exponent β) exist for α = 1/2 with any β ∈ [0, 1/2), and for 1/2 < α < 2/3 with 2α/(α+2) ≤ β < 1/2. Method: classical primes ∪ P^{1/β}, minus a random subset P_S of the primes with density ~ u^{α−1}dπ(u). Then log ζ_S = log ζ(s+1−α) + O(√log t) on Re s ≥ α/2 + ε, so ζ_{α,β} = ζ(s)ζ(s/β)/ζ_S(s) has a **real** zero at s = α. Also in §5: adding primes alone cannot give α > 1/2 > β (a Landau-singularity argument), and N is bounded by the hyperbola method, which costs β ≥ 2α/(α+2). Remark 5.3(2): better tools than the hyperbola method "might give rise to a larger region". | CITED-READ (§5 in full, §1) |
| Hilberdink, J. Number Theory 112 (2005) | Every [α,β]-system has max(α,β) ≥ 1/2 ("uncertainty principle"). **Discrete systems only:** it fails in the extended sense, where (Li x, x) is a [0,0] system (2102.08478 fn. 6; 2309.01567 p. 4; per the helper). Proof idea (the helper's SECOND-HAND inference): Perron at points with no generalized integer nearby, plus a diagonal mean-square lower bound. | CITED-ABS (stated in BDR §1 and Broucke–Hilberdink §1; full text blocked) |
| Hilberdink–Lapidus, math/0410270, Thm 2.3 and the "Case A" discussion after it (p. 14 of the arXiv text) | **CITED-READ (by me, after review).** Thm 2.3: in an [α,β]-system, ζ has zero order on σ > max(α,β). Case A (α > β): the text asserts "there must be infinitely many zeros on, or arbitrarily close to, the line Re s = α". The parenthetical proof only shows that ζ cannot be zero-free in every strip to the left of Re s = α, i.e. at least one zero with Re = α (or zeros accumulating there). **TW contradicts "infinitely many" literally** (conditional on RH, it is an [β0, θ]-system whose zeros in Re s > 1/2 are exactly one conjugate pair). So the claim as worded is wrong; "at least one" is what is proved. Not cited either way in the arguments above. | CITED-READ |
| Révész 2207.00665, Remark 7 | θ0 := max(θ, sup Re ρ) < 1/2 is impossible (Hilberdink, JNT 2010). This is a lower bound only. | read by the helper (CITED-READ, theirs); not read by me |
| Neamah–Hilberdink, arXiv 1901.06866, Thm 1 | Of the ψ, N and M_P exponents (α, β, γ), the two largest are equal and ≥ 1/2. | CITED-READ (statement only) |
| Broucke–Debruyne–Vindas 2020, arXiv 2004.11501 | A system with π = Li + O(√x) (RH for the primes) and N = ρx + Ω±(x exp(−c√(log x loglog x))). This is "RH for primes, wild integers", the opposite regime. | CITED-READ (abstract and §1) |
| Broucke–Vindas, arXiv 2102.08478 | The random approximation procedure, and [0, 1/2]-systems. Random discretisation always leaves an error of order x^{1/2} in N (Thm 3.1, via H's README). BDR §5 repeats that "a direct application ... will always yield an error term of at least O(x^{1/2})". | CITED-READ (via H's README and BDR) |
| Zhang 2007 | The first unconditional system with both errors O(x^{1/2+ε}). | SECOND-HAND (BDR §1) |
| Diamond–Montgomery–Vorhauer 2006 | θ ∈ (1/2, 1); zeros near σ = 1 along 1 − a/log t. | CITED-READ via Broucke §6.2 (as in H's README) |
| Broucke–Hilberdink (Acta Arith.), "An omega-result for Beurling generalized integers" | If ψ = x + O(x^α) with α < 1/2, then N − ρx = Ω(x^{1/2} e^{−(log x)^β}) for every β > 2/3. | CITED-READ (abstract) |
| Diamond–Zhang book (2016); Kahane 1997/98; Révész 2207.00665 | Not read for this question. Révész's file is in H's refs/ and was not re-read here. | not used |

**Answers to the literature questions.**

1. **Best θ with an irregular ψ.**
   - Under RH, BDR give θ down to 0 with α = 1/2. With α > 1/2 they give θ ≥ 2α/(α+2) > 0.46 (CITED-READ).
   - Unconditionally, no system with θ < 1/2 is known to me. BDR say random approximation cannot produce one
     (CITED-READ).
2. **Is (1+θ)/2 a bound on where zeros can sit?** No. It is the sharp range for **density** estimates (Broucke §6,
   CITED-READ). I found no theorem placing individual zeros left of (1+θ)/2. TW shows (under RH) that no such theorem
   exists for θ ∈ ((3−√5)/2, 1/2) = (0.382, 1/2), and the dichotomy in §3.3 shows it unconditionally for some θ < 1/2.
3. **"RH for both" systems.**
   - Zhang (SECOND-HAND), and Broucke–Vindas with [0, 1/2], give both errors at about x^{1/2}.
   - BDR give [1/2, β] for every β < 1/2 under RH. That system is the "no off-line zero" control class.
   - BDR's α > 1/2 systems are exactly the "perturbed to plant a zero" case. The zero is real (at α) and lies
     **left** of (1+β)/2: with β ≥ 2α/(α+2) and α < 2/3 one has (1+β)/2 > α (PROVED, elementary).
   - So the literature planted a zero but did not get it past the line. TW/TWI do, by planting a complex zero (deleting
     and also doubling primes) and by replacing the hyperbola method with Perron + Lindelöf.

## 2. Theory: where can a planted zero hurt N?

### 2.1 Zeros do not enter N (PROVED, standard)
- N_P(x) = (1/2πi)∫ζ_P(s)x^s ds/s picks up only the **poles** of ζ_P.
- A zero ρ0 is a pole of 1/ζ_P and of ζ_P'/ζ_P. It forces x^{β0} into M_P and ψ_P, not into N_P.
- So (F) at θ constrains the zeros only through how ζ_P is built: an Euler product with positive weights, and
  discreteness.

### 2.2 In the extended (measure) sense the object is trivial (PROVED, elementary)
- H's continuous BZ has ζ_C = s/(s−1)·(s−ρ)(s−ρ̄)/((s−ρ+1)(s−ρ̄+1))·e^{E(s)}, with E entire and bounded on vertical
  strips.
- So ζ_C − A/(s−1) is meromorphic on C, with poles only at ρ−1 and ρ̄−1 (Re = β−1 < 0).
- The prime measure is positive. A zero at 0.85 then coexists with continuation of N far below 1/2.
- **The whole difficulty is discreteness.** BDR §5 says the same: continuous-then-discretise always leaves an error of
  order x^{1/2} (CITED-READ).

### 2.3 Obstruction lemma: absolutely convergent perturbations cannot plant zeros (PROVED)

**Lemma 1.**
- *Setup.* Let ζ_P(s) = ∏_p L_p(p^{−s}) be an Euler product over the ordinary primes, with
  log L_p(z) = Σ_k w_{p,k} z^k/k and all w_{p,k} ≥ 0 (positive prime weights).
- *Hypothesis.* Suppose ζ_P = ζ·H, where H = Σ h(n) n^{−s} converges absolutely on Re s > σ_a, with σ_a ≥ 0.
- *Conclusion.* The zeros of ζ_P in Re s > σ_a are exactly the zeros of ζ there.

*Proof.*
1. Absolute convergence gives Σ_p |H_p(p^{−s}) − 1| < ∞. So H = ∏ H_p converges absolutely, and it vanishes only where
   some H_p(p^{−s}) = 0.
2. H_p(z) = (1−z) L_p(z) is analytic on |z| < p^{−σ_a} ≤ 1. Let R be the radius of convergence of log L_p.
3. By Pringsheim, log L_p is singular at z = R. Suppose R < p^{−σ_a}. Then L_p is analytic at R (since R < 1), and on
   [0, R) it equals exp(an increasing series), which is ≥ 1. So L_p(R) ≥ 1 is finite and nonzero, and log L_p is analytic
   at R. That is a contradiction.
4. Hence log L_p converges on |z| < p^{−σ_a}, and L_p has no zeros there. So H_p ≠ 0 for Re s > σ_a. ∎

**Consequence.**
- A zero planted at β0 needs the perturbation to be **conditionally** convergent there: Σ_{p≤x} |w_p − 1| ≫ x^{β0−ε}.
- Its cancellation then comes from the arithmetic of the base primes. That is what puts a floor under θ (§2.4).
- BDR's Landau argument (adding primes cannot create a real singularity that becomes a zero) is the real-point case of
  the same phenomenon (CITED-READ).

### 2.4 The two barriers (heuristic; CONJECTURED as general statements)

**The twist barrier, β0 ≤ θ + 1/2.**
- To plant ρ0 by reweighting the primes of a discrete base Q, the weights must be ≈ 1 − 2Re p^{ρ0−1}.
- log ζ_P then contains −Σ_p 2Re(p^{ρ0−1}) p^{−s}. This is singular at ρ0 (good), and also wherever the base's prime
  measure is irregular, shifted by ρ0 − 1. That is Re = β0 − 1 + α_Q, where α_Q is the ψ-exponent of Q.
- If θ_Q < 1/2, Hilberdink forces α_Q ≥ 1/2 (CITED-ABS). So θ_P ≥ β0 − 1/2.
- TW attains equality (§3.1: poles of ζ_TW on Re s = β0 − 1/2, PROVED (conditional on RH)).
- This is exactly what keeps the zero no further than θ + 1/2. Iterating twists does not help, because the ψ-exponent
  of any base with θ < 1/2 is ≥ 1/2 again.

**The variance barrier, θ ≥ β0/2, for integer multiplicities.**
- Integer weights m_p can match a target 1 − 2Re α_p only on average.
- The deviation has variance ≈ |2Re α_p| ≈ p^{β0−1} per prime. Its Dirichlet series behaves like a random series that
  converges exactly for Re s > β0/2.
- Every integer construction here, and BDR's (whose bounds live on Re s ≥ α/2 + ε, CITED-READ), sits at this barrier.
- With θ = β0/2, "beyond the line" needs β0 > 1/2 + β0/4, i.e. β0 > 2/3, i.e. **θ > 1/3**.
- So integer-multiplicity sparse perturbations of ζ cannot (heuristically) give a beyond-line zero with θ ≤ 1/3.

## 3. The constructions

### 3.1 TW, the real-weight twist (twist.py, kind REAL)

**Definition.**
- Let x1 = 2^{1/(1−β0)}, so that 2p^{β0−1} < 1 for p > x1.
- For p ≥ x1, L_p(z) = (1−α_p z)(1−ᾱ_p z)/(1−z). For p < x1, L_p = 1/(1−z).
- Then **ζ_TW(s) = ζ(s) · [ζ(s+1−ρ0) ζ(s+1−ρ̄0)]^{−1} · C(s)**, where
  C(s) = ∏_{p<x1} [(1−α_p p^{−s})(1−ᾱ_p p^{−s})]^{−1}.
  - C is analytic and nonzero on Re s > β0 − 1, and bounded on Re s ≥ β0 − 1/2.

**Claims.**

| claim | status |
|---|---|
| (i) Euler product. Prime weights at p^k are 1 − 2p^{k(β0−1)}cos(kγ0 log p) ≥ 1 − 2p^{β0−1} > 0 for p > x1, and 1 below x1. Coefficients: a(p) = 1 − 2Re α_p, a(p^k) = \|1−α_p\|² for k ≥ 2, all > 0. | PROVED. COMPUTED: a ∗ μ_P = δ to 4e-16 for n ≤ 3000; min a(n) over n ≤ 1e9 is 2.2e-4 > 0 |
| (ii) (R). The coefficients of 1/L_p are h_k − h_{k−1}, with h_k = Σ_{i≤k} α^i ᾱ^{k−i}, so \|μ_TW(p^k)\| ≤ 2k+1 and \|μ_TW(n)\| ≤ d(n)² ≪ n^ε. | PROVED. COMPUTED: max\|μ_TW\| = 14.1 for n ≤ 1e9 |
| (iv) ζ_TW(ρ0) = 0, simple. 1/ζ(w) has a simple zero at w = 1; ζ(ρ0), ζ(1+2iγ0) and C(ρ0) are finite and nonzero; ζ_TW'(ρ0) = ζ(ρ0)C(ρ0)/ζ(1+2iγ0). | PROVED for every β0 ∈ (1/2, 1) under RH (needed only for ζ(ρ0) ≠ 0). ARB (out/arb_zero.txt) for ρ0 = 0.85 + 14.134725i: ζ(ρ0), ζ(1+2iγ0), C(ρ0) and ζ_TW'(ρ0) = 1.9713 + 0.2639i, all enclosures exclude 0. Float winding on \|s−ρ0\| = 0.05 is 1.0000 |
| Zero set in Re s > β0 − 1/2: {ρ0, ρ̄0} ∪ zeros(ζ). Under RH the latter are on 1/2 < (1+θ)/2. | PROVED (conditional on RH) |
| Poles of ζ_TW in Re s > 0: s = 1 and s = ρ0 − 1 + ρ_ζ, ρ̄0 − 1 + ρ_ζ. Under RH all of the latter are on Re s = β0 − 1/2 =: θ0, and they are genuine (ζ ≠ 0 there, since 0 < θ0 < 1/2). | PROVED (conditional on RH) |
| (iii-a) **Mean-square F at θ0 exactly.** ∫_X^{2X} \|N − Ax\|² dx ≪ X^{1+2θ0+ε}. Proof: Plancherel for Ê(s) = ζ_TW(s)/s − A/(s−1) on Re s = θ0 + ε, using ∫_T^{2T}\|ζ(σ+it)\|² dt ≪ T^{2−2σ} (0 < σ < 1/2, from the functional equation) and 1/ζ(w) ≪ \|t\|^ε on Re w ≥ 1/2 + ε (RH; Titchmarsh 14.2, FROM MEMORY). | PROVED (conditional on RH) (standard Plancherel argument, sketched here, not written out line by line) |
| (iii-b) **Ω.** N − Ax ≠ O(x^{θ0−δ}) for any δ > 0, because Ê has poles on Re s = θ0. | PROVED (conditional on RH) |
| (iii-c) **Pointwise F.** N = Ax + O(x^{1/(4−2β0)+ε}) (conditional on RH; unconditionally only θ ≤ β0 + ε, by the elementary bound of §0.2). Proof: truncated Perron (a(n) ≤ 4^{ω(n)} ≪ n^ε gives error x^{1+ε}/T), shifting to Re s = σ0 = θ0 + ε with \|ζ(σ0+it)\| ≪ \|t\|^{1/2−σ0+ε} (Lindelöf, from RH) and G ≪ \|t\|^ε. The vertical integral is ≪ x^{σ0} T^{1/2−σ0+ε}. Balancing gives the error x^{1/(3−2σ0)}. | PROVED (conditional on RH) (written out to this level, not further) |
| (iii-d) Pointwise F at θ0 = β0 − 1/2 itself (the sawtooth sum Σ g(m)ψ(x/m) with square-root cancellation). | CONJECTURED |
| **Beyond the line:** β0 > (1 + 1/(4−2β0))/2 ⇔ 4β0² − 10β0 + 5 < 0 ⇔ β0 > (5−√5)/4 = 0.6910. Example: β0 = 0.85 gives θ = 0.4348, line 0.7174, zero 0.85. With the conjectured θ0 the zero is beyond the line for every β0 > 1/2, by θ0/2. | PROVED (conditional on RH) (pointwise version); CONJECTURED (θ0 version) |

**What TW lacks.**
- Integer multiplicities: its weights a(n) are real in (0, 4).
- A functional equation.
- An Arb certificate of the full zero set in a box. The zero set follows from the formula, given RH and the classical
  zero-free facts, not from a box count.

### 3.2 TWI, the integer-multiplicity twist (kind INT)

**Definition.**
- Independently for each prime p ≥ x1, set ξ_p = −sgn(Re α_p) with probability |2Re α_p|, and ξ_p = 0 otherwise.
- The generalized primes are the ordinary primes p with multiplicity m_p = 1 + ξ_p ∈ {0, 1, 2}.
- The generalized integers are the ordinary integers n with multiplicity a(n) = ∏ C(m_p + k − 1, k) ∈ Z≥0.

**Decomposition.** ζ_TWI = ζ_TW · B(s) · exp(R(s) + R_2(s)), where:
- R(s) = Σ_p (ξ_p − Eξ_p) p^{−s}, with independent mean-zero terms of variance ≤ 2p^{β0−1};
- B(s) = [ζ(2s+1−ρ0) ζ(2s+1−ρ̄0)]^{−1/2} · (an absolutely convergent factor) comes from the prime squares. Its
  branch points are at ρ0/2, ρ̄0/2 and to the left;
- R_2 collects the higher-power noise.

**Claims.**

| claim | status |
|---|---|
| (i) Euler product; integer multiplicities; generalized integers ⊂ N. (R): μ_TWI(p) ∈ {0, −1, −2}, μ(p²) ∈ {0, 1}, so \|μ_TWI(n)\| ≤ 2^{ω(n)}. | PROVED. COMPUTED: max\|μ\| = 16 for n ≤ 1e9 |
| R converges a.s. on Re s > β0/2 (Kolmogorov: Σ Var·p^{−2σ} < ∞). Hence, a.s., ζ_TWI has exactly the zeros {ρ0, ρ̄0} ∪ zeros(ζ) in Re s > β0/2, with ρ0 simple. | PROVED (the zero at ρ0 a.s.; the rest of the zero set as for TW, under RH) |
| **Lemma L.** a.s., sup_{\|t\|≤T} \|R(σ+it)\| ≪ √(log T), uniformly on Re s ≥ β0/2 + ε. Route: Bernstein's inequality on dyadic prime blocks, a t-net, and Borel–Cantelli. This is the analogue of BDR (5.5) and Broucke–Vindas Thm 1.2 for independent Bernoulli thinning. | SKETCHED, not written out. Treat as CONJECTURED until written |
| (iii) Pointwise F: N = Ax + O(x^{1/(3−β0)+ε}), by the Perron argument of §3.1 at σ0 = β0/2 + ε. B is bounded there, since Re(2s+1−ρ0) > 1. | PROVED (conditional on RH + Lemma L); a GAP until Lemma L is written; θ ≤ β0 + ε unconditionally (elementary upper bound only) |
| Heuristic (pointwise) θ = β0/2. | CONJECTURED |
| **Beyond the line:** (2β0−1)(3−β0) > 1 ⇔ β0 > (7−√17)/4 = 0.7192. At β0 = 0.85: θ = 0.4651, line 0.7326. | PROVED (conditional on RH + Lemma L); a GAP until Lemma L is written; θ ≤ β0 + ε unconditionally (elementary upper bound only) |

**Comparison with BDR.** TWI with γ0 = 0 (deletions only, a real zero) is BDR's construction, minus their P^{1/β}
factor, plus Bernoulli instead of B–V sampling. Two changes put the zero past the line:
- a complex ρ0, which needs doubling as well as deleting;
- Perron + Lindelöf in place of the hyperbola method. In the real-zero case this already improves BDR's β ≥ 2α/(α+2)
  to β = 1/(3−α), under RH + Lemma L. That is a modest by-product, and unreviewed.

### 3.3 Non-constructive existence: a dichotomy (PROVED, given (iii-c))

**Claim.** There is a system with all of the following:
- an Euler product over the ordinary primes, with positive weights;
- (R);
- N = Ax + O(x^{θ+ε}) with θ < 1/2;
- zero density N(σ,T) = o(T) for every σ > 1/2;
- a zero with real part > (1+θ)/2.

**Case 1: RH fails.** Then ζ itself qualifies:
- Euler product with prime weights 1;
- (R), since |μ| ≤ 1;
- θ = 0, since N(x) = ⌊x⌋ = x + O(1);
- zero density o(T) for every σ > 1/2 (classical, unconditional; FROM MEMORY);
- a zero at Re ρ > 1/2 = (1+0)/2.

**Case 2: RH holds.** Then TW with β0 = 0.85 qualifies:
- θ = 0.435, by (iii-c), conditional on RH;
- under RH, its zeros in Re s > 1/2 are exactly ρ0 and ρ̄0, so N(σ,T) ≤ 1 = o(T) for every σ > 1/2. The planted pair is
  its only off-line zero;
- under RH, its poles other than s = 1 are at ρ0 − 1 + ρ_ζ and ρ̄0 − 1 + ρ_ζ. These lie on Re s = β0 − 1 + Re ρ_ζ =
  β0 − 1/2 = 0.35, which equals its mean-square θ0 and lies left of its pointwise θ = 0.435. Unconditionally they lie
  only at Re s < β0. Unconditionally, θ ≤ β0 + ε (elementary upper bound, §0.2); the true value is β0 − 1 + Θ_ζ.

**Therefore** an object with EP + (R) + θ < 1/2 + density + a zero beyond (1+θ)/2 exists **unconditionally but
non-constructively**. (With integer multiplicities in both branches, the same holds modulo Lemma L.)

**Scope, per the auditor.**
- Nobody can say which branch holds, so the dichotomy cannot be used as a calibration object: no mechanism can be tested
  on it. Its only value is that the KT14 "θ < 1/2" slot is provably non-empty.
- The usable calibration objects are TW (conditional on RH) and TWI (conditional on RH + Lemma L).
- Case 2 rests on RH plus my Perron bound (iii-c), which I label PROVED but is unreviewed. So "exists unconditionally"
  stands or falls with the referee's verdict on (iii-c).

## 4. Numerics (COMPUTED: twist.py, runall.sh, summary.py → out/summary.txt; arb_zero.py → out/arb_zero.txt)

**Method.**
- Exact multiplicative sieve over all n ≤ X = 1e9, in float64. Integer multiplicities are exact.
- E(x) = N(x) − Ax, with the **exact residue A** (mpmath ζ(2−ρ0), no fitting).
- Per dyadic block: sup over real x, RMS, and fitted slopes on blocks 2^16–2^29. Also M_P = Σ μ_P.
- Controls in the same sampler:
  - RCTRL: TW with random phases, so the same magnitudes and no planted zero;
  - ICTRL: TWI with fair random signs, so the same noise level and no drift or zero.
- BLAS pinned to one thread; at most 2 processes; swap stayed at 0.

| object | β0 | γ0 / seed | slope sup\|E\| | slope RMS | sup\|E\|/x^{θ_heur} (last 3 blocks) | slope M_P | M_P/x^{β0} (last 3 blocks) |
|---|---|---|---|---|---|---|---|
| TW | 0.85 | γ0 = 14.13 / 21.02 / 30.42 / 50 | 0.405 / 0.412 / 0.394 / 0.391 | 0.40 / 0.40 / 0.39 / 0.40 | 1.98 / 2.44 / 1.89 / 1.20 (θ_heur 0.35) | 0.85 / 0.85 / 0.85 / 0.83 | 0.069 / 0.034 / 0.021 / 0.010 |
| RCTRL | 0.85 | seeds 1, 2 | 0.345 / 0.439 | 0.32 / 0.50 | 0.97 / 1.19 | 0.50 / 0.51 | 0.000 |
| TWI | 0.85 | seeds 1–4 | 0.378 / 0.461 / 0.475 / 0.469 | 0.34–0.49 | 0.57 / 0.99 / 0.61 / 0.82 (θ_heur 0.425) | 0.85 (all) | 0.068–0.070 |
| ICTRL | 0.85 | seeds 1–4 | 0.427 / 0.543 / 0.468 / 0.314 | 0.23–0.61 | 0.68 / 1.03 / 0.55 / 0.41 | 0.46–0.50 | 0.000–0.001 |
| TW | 0.60 / 0.75 | γ0 = 14.13 | 0.168 / 0.301 | 0.17 / 0.30 | (θ_heur 0.10 / 0.25) | 0.61 / 0.75 | 0.46 / 0.15 |
| TWI / ICTRL | 0.75 | seeds 1, 2 | 0.357, 0.403 / 0.399, 0.389 | | | 0.75 / 0.49 | 0.16 / 0.006 |
| TW, TWI | 0.95 | | 0.87 (pre-asymptotic, see below) | | | 0.99 | |

**Reading.**
1. **The zero is where theory puts it.**
   - M_P carries a stable x^{β0} term in every planted run (slope 0.847–0.851 at β0 = 0.85, and 0.748/0.747 at 0.75).
   - In every control M_P has slope about 0.5.
   - N carries no x^{β0} term.
2. **TW's N-error exponent is 0.39–0.41 at β0 = 0.85,** stable across γ0.
   - This is between the conjectured 0.35 and the proved bound 0.435.
   - sup|E|/x^{0.35} grows slowly (1.7 → 2.5 over 2^12–2^29). That is consistent with a (log x)^{~0.5} factor or with
     an exponent of about 0.40; the two cannot be told apart at 1e9.
   - Either way θ_eff < 1/2. sup|E|/x^{1/2} falls monotonically, 0.48 → 0.14.
   - The line (1+θ_eff)/2 ≈ 0.70 < 0.85.
   - The phase control RCTRL has a similar exponent (0.35–0.44). The planted zero does not inflate N.
3. **TWI vs ICTRL are statistically indistinguishable in N.**
   - Both fluctuate as x^{0.425}·(0.4 to 1.8), with no trend.
   - The fitted slopes scatter by ±0.1 between seeds (0.31–0.54). This is the x^0.7 lesson again: single-seed slopes
     are not evidence.
   - The pooled reading, θ_eff ≈ 0.43 ± 0.08, puts the line at about 0.72 < 0.85.
4. **β0 = 0.95 is pre-asymptotic at 1e9 and is not evidence either way.**
   - Here x1 = 2^20. The small-prime factor C(s) is enormous on Re s ≈ 0.45 (|log C| up to Σ_{p<1e6} 2p^{−1/2} ≈ 290).
   - E then grows like x^{0.87} in both TW and TWI, while ICTRL (no drift) is normal at 0.28–0.35.
   - A tapered variant (twT_*.json: small primes twisted with |α| capped at 0.45) is worse (slope 0.93 at β0 = 0.85).
     It is kept only as a record. The large constants come from the twist of the small primes.

## Review applied (lead, 2026-10-14)
- Kill tests renamed KT20 → **KT24**, KT21 → **KT25**.
- Provenance: Arda main 2dfc6eeee, plus cert paths.
- Every RH-dependent θ is marked "(conditional on RH)", with the unconditional θ beside it (later corrected to the upper bound θ ≤ β0 + ε; see Review applied (bb)).
- Dichotomy scope made explicit (§3.3).
- "ζ-strength" is reserved for θ = 0.
- Ingredient table added (§5).

## Review applied (bb, REVIEW_wall3_B_2026-10-14.md)
Verdict: core claim holds; Perron bound (iii-c) SOUND under RH (independently re-derived); independent rebuild to 1e7
matches to 3 decimals; float argument principle finds one zero at ρ0 and the 13 predicted poles at Re 0.35.
- 0. Integrality correction: TW has integer FREQUENCIES (support N, VK growth, positive weights) but not integer
     COEFFICIENTS. The ingredient column is split; KT24's "not touched" list is updated.
- 1. TW's proved range is θ ∈ ((3−√5)/2, 1/2) = (0.382, 1/2), with the beyond-line threshold at β0 > 0.691. KT24's
     untouched range is θ ≤ 0.382 (TW) and ≤ 0.438 (TWI); the earlier "θ ≤ 1/3" was the heuristic variance barrier
     and is kept only in §2.4.
- 2. "Unconditional θ ≈ β0" is replaced by "θ ≤ β0 + ε unconditionally (upper bound only)". See §0.2.
- 3. KT25 is restated in terms of the mean-square infimal exponent (equality case); the tautological bullet is dropped.
- 4. §5's "PROVED unconditionally" now reads "non-constructive, given the Perron bound (iii-c)".
- 5. 5 beyond-line objects are certified; the γ0 = 21.02 cert flag is a bookkeeping bug; TWI's θ is a GAP until
     Lemma L is written (the referee expects it to hold); Hilberdink–Lapidus Case A has been read and is corrected.

## 5. Verdict, kill tests, and what remains open

**GO, in PLAN.md's own terms.**
- TW (real weights, under RH) and TWI (integer multiplicities, under RH + Lemma L) are Beurling systems over the
  ordinary integers. Each has an Euler product with positive weights, (R), N = Ax + O(x^θ) with θ < 1/2, and a simple
  zero at ρ0 = 0.85 + 14.13i, beyond (1+θ)/2.
- The proved θ values are 0.435 (TW) and 0.465 (TWI).
- Existence of such an object is PROVED unconditionally, non-constructive, given the Perron bound (iii-c) (dichotomy, §3.3).
- Numerically to 1e9, the effective θ is 0.40 (TW) and about 0.43 (TWI), with controls.

**What the objects lack:** the functional equation; ζ strength (θ = 0.435 / 0.465, conditional on RH, at β0 = 0.85;
≥ 0.35 even conjecturally; unconditionally only θ ≤ β0 + ε); integer COEFFICIENTS (TW); arithmetic coefficients (TWI); an
unconditional proof.

**Ingredient table (auditor fix 2).**

| object | Euler product | coefficients a(n) | (R) | FE | integer frequencies | integer coefficients | θ (N-error) | off-line zero |
|---|---|---|---|---|---|---|---|---|
| ζ | yes, weights 1 | 1 | yes | yes | yes | yes | 0 | none (RH) |
| BZ (H) | yes, real primes | 1 at generalized integers (real points) | yes | no | no | yes (1 at each point) | 1/2 (CONJECTURED) | 0.85 |
| DMV | yes | 1 at real points | yes | no | no | yes (1 at each point) | ∈ (1/2, 1) | near σ = 1 |
| TW | yes, over the ordinary primes. Local factor (1−αz)(1−ᾱz)/(1−z), α = p^{ρ0−1} complex, but the factor is a conjugate pair, so all prime weights 1 − 2Re(α^k) are REAL and > 0 (p ≥ x1) | REAL, positive, NON-integer: a(p) = 1 − 2p^{β0−1}cos(γ0 log p), a(p^k) = \|1−α\|² ∈ (0.25, 2.25) | yes (\|μ\| ≤ d(n)²) | **no** | **yes**: support exactly N (frequencies log n), positive weights, inherits ζ's Vinogradov–Korobov growth near σ = 1 | **no** (real weights) | 0.435 (conditional on RH); 0.35 mean square (conditional on RH); ≤ β0 + ε unconditionally (upper bound) | ρ0 = 0.85 + 14.13i (ARB) |
| TWI | yes; m_p ∈ {0,1,2} | non-negative INTEGERS on n ∈ N; random, not arithmetic | yes (\|μ\| ≤ 2^{ω(n)}) | **no** | yes (support ⊂ N) | yes, but random, not arithmetic | 0.465 (conditional on RH + Lemma L; GAP until Lemma L is written) | ρ0, a.s. |

TW adds θ < 1/2 relative to DMV/BZ, and also **integer frequencies** (correction from bb).
- It therefore passes track P's integrality and positivity steps and still has a zero at 0.85. No earlier object does
  that.
- It lacks integer coefficients and the FE.

**Kill tests (numbers assigned by the lead: KT24, KT25).**
- **KT24 (beyond-the-density-line test).**
  - Any mechanism that derives "no zero with Re > (1+θ)/2" from EP + (R) + F_θ (θ < 1/2), even with density, positive
    weights, integer multiplicities and generalized integers ⊂ N, is refuted:
    - by TW (conditional on RH), for mechanisms using only EP + (R) + F at θ < 1/2 + density (+ positive weights);
    - by TWI (conditional on RH + Lemma L), which in addition has integer multiplicities and generalized integers ⊂ N.
  - The dichotomy only shows the slot is non-empty; it is not a test object.
  - **Not touched:**
    - mechanisms that use the functional equation;
    - mechanisms that use integer COEFFICIENTS (TW has real weights; TWI's integers are random, not arithmetic).
      Mechanisms that use only integer frequencies (support in N) plus positivity ARE refuted by TW (conditional on RH);
    - mechanisms that need θ ≤ 0.382 (TW's proved range ends at (3−√5)/2) or θ ≤ 0.438 (TWI, conditional on RH +
      Lemma L), and in particular θ = 0.
- **KT25 (twist line), restated precisely after review.**
  - Define θ_2 := the infimal exponent with ∫_X^{2X}|N − Ax|² dx ≪ X^{1+2θ_2+ε} (mean-square θ).
  - Statement refuted (conditional on RH): "every system with EP + (R) + positive weights + θ_2 < 1/2 has all zeros at
    Re s < θ_2 + 1/2 (strict)".
  - The refuting object is TW, which has θ_2 = β0 − 1/2 exactly (PROVED conditional on RH, via (iii-a) + (iii-b)) and a
    zero at β0 = θ_2 + 1/2. This is the equality case only.
  - The earlier bullet "output β ≤ θ + 1/2 + c is too weak" was a tautology and is dropped.
  - For the pointwise θ, KT25 says nothing unless (iii-d) is proved.

**New precise statement (CONJECTURED; falsifiable).**
- **Beurling-RH(θ):** every discrete Beurling system with EP, (R) and F_θ, θ < 1/2, has all zeros at Re s ≤ θ + 1/2.
- It is vacuous for θ ≥ 1/2, consistent with DMV, Broucke Thm 6.3, BZ and BDR, attained by TW, and it implies RH at
  θ → 0.
- Evidence: the twist and variance barriers (§2.4). Nothing proves it, and a counterexample for some θ ∈ (0, 1/2) would
  be a genuinely new object. Searching for one is the natural next step for this track.
- The ζ-strength (θ = 0) calibration object KT14 ultimately needs is a zero beyond θ + 1/2. I have no construction for one, and
  the barriers of §2.4 say every perturbation of ζ fails. **OPEN.**

**Not established here:**
- the pointwise θ0 = β0 − 1/2 (TW) and θ = β0/2 (TWI);
- Lemma L in full;
- anything unconditional beyond §3.3;
- any statement about ζ.

The review of this report has not happened. Nothing here should be promoted before bb's review.

## Files
- `twist.py`: the constructions (REAL, RCTRL, INT, ICTRL; TWIST_TAPER=1 for the tapered variant), the sieve, the exact
  residues, and the block statistics.
- `runall.sh`: the 1e9 batch (two lanes, swap guard).
- `summary.py` → `out/summary.txt`: the table in §4.
- `errhunt.py` → `out/errhunt.txt`: the error hunt (§0.1).
- `plots.py` → `out/fig_N_M_b0.85.png`, `out/fig_N_M_b0.75.png`: N and M_P for every seed and control.
- `arb_zero.py` → `out/arb_zero.txt`: the Arb enclosures (python-flint, venv wall2/T/venv).
- `out/tw*_X1e+09.json`: the raw per-block data.
- `refs/`: the downloaded sources (2309.01567 BDR, 2004.11501 BDV, 1901.06866 Neamah–Hilberdink, the Broucke–Hilberdink
  omega paper, math/0410270 Hilberdink–Lapidus, an OWR 2017 report).

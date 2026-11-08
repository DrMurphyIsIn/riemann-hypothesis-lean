# WALL-5 / D1: N10, support rigidity and the position twist

2026-10-15. Track D1, answering LEAD_NOTES §N10. All AI work, not reviewed. **conjecture1_proved = False. This is not
progress on RH.** Labels as in frontier.md. Prop D and (H1)–(H6) refer to frontier.md §D.1.

## Q-A. Does Prop D(int) need well-spaced support?

**Answer: it already assumes polynomial spacing, in (H1). Within that assumption it does NOT need support ⊆ ℕ, and
near-coincident atoms are handled, not excluded.** (PROVED, by re-reading the proof.)

The worry was this. A unit atom moved from log q to log q + δ is, relative to the base, a weight −1 at log q and +1
at log q + δ. The Montgomery–Vaughan error for that pair is O(1/δ), so the diagonal might not be the mean square.

Here is what the proof actually does with such a pair.
- **(H1) is the spacing condition.** It requires consecutive support points in [y/2, 4y] to be log-separated by
  ≥ y^{−A′}, for some fixed A′. So pairs with δ ≥ y^{−A′} are allowed; only super-polynomially close pairs are
  excluded.
- **Step 4 chooses the frequency window to resolve the pair.** It integrates over τ ∈ [Y, 2Y] with Y = C·y^{A′}.
  Montgomery–Vaughan's error per atom is O(1/δ_n) ≤ O(y^{A′}), which is ≤ Y/2. So on that window the diagonal *is*
  half the mean square. At frequencies τ ≫ 1/δ the two atoms of the pair no longer cancel, and they are counted as
  2 units of energy.
- **This is affordable only because of (H5).** Step 2 bounds the smoothed sum S(τ) ≪ y^{σ′} log τ at the high
  frequency τ ≍ y^{A′}. That needs H = log F to be polynomially bounded *at all heights*, which (H5) supplies.
  - So the cancellation the lead has in mind is real at low frequency (τ ≪ 1/δ) and is simply not used.
  - The proof looks only at high frequency, where integrality bites. What it costs is a growth hypothesis at height
    y^{A′}.
- **Support ⊆ ℕ is not used by the proof.** The Lean statements N91b/N91c are indexed by ν : ι → ℕ, so the
  *kernel-checked* arithmetic covers ℕ-supports only (frontier.md, Lean mapping). But Steps 1–6 use only (H1)'s count
  and separation. The Lean restriction is a limitation of the statement, not of the argument.
- **Restated plainly.** Prop D(int) holds for any support satisfying (H1): ≤ y^{κ+o(1)} atoms in [y,2y], polynomial
  log-separation y^{−A′}, bounded integer perturbations c_p ∈ ℤ, and β0 > 1/2. The conclusion is σ ≥ β0/2 for any
  κ and A′. **No further restatement is needed.**
  - What is NOT covered: supports with super-polynomially close atoms. Then Y would have to be super-polynomial in y,
    and (H5)'s polynomial bound would no longer make S(τ) small relative to Y. That case is genuinely open, and a
    position twist with δ_p ≥ p^{−A} never enters it.

**Dipole effective weight (bb's suggested calculation; PROVED, elementary).**
- A moved prime contributes q^{−s} − p^{−s} = p^{−s}(e^{−δ_p s} − 1).
  - For |s|δ_p ≪ 1 this is ≈ −δ_p·s·p^{−s}, an effective *real* weight of size δ_p|t| at height t.
  - For |t|δ_p ≫ 1 it is a full ±1 pair, i.e. integer energy 2.
- **Emulating TW's weight p^{β0−1} at the planted height γ0 needs δ_p ≈ p^{β0−1}/|ρ0|.** Our exact tuning has
  δ_p ≈ 2p^{β0−1}/|ρ0|·cos(…); the factor 2 carries the conjugate pair. This is POLYNOMIAL spacing, well inside (H1),
  with A′ = 1.
- **At heights ≫ 1/δ_p ≍ p^{1−β0}|ρ0| the moved primes act as full ±1 perturbations.** Moving every prime therefore
  gives Σ_{[y,2y)}|c|² ≍ y/log y, hence σ ≥ 1/2 for any controlled version (Step 6).

**The super-polynomial caveat is closed for *planting* (PROVED, elementary; this upgrades bb's HEURISTIC label).**
- Suppose δ_p ≪_A p^{−A} for every A. Then Σ_p|q_p^{−s} − p^{−s}| ≤ Σ_p|s|δ_p p^{−σ}e^{|s|δ_p} converges absolutely
  and locally uniformly on every half-plane. So log(ζ_P/ζ) is analytic and finite there. This is an absolutely
  convergent perturbation, so by B's Lemma 1 argument (frontier.md §2.3 in B) it **plants no zero**.
- More generally, a log-singularity at ρ0 needs Σ_p|δ_p|p^{−β0} = ∞, i.e. δ_p ≳ p^{β0−1−ε} on average along a
  subsequence (abscissa of absolute convergence).
- So **every position system that plants a zero at β0 has its planting dipoles polynomially separated**,
  δ_p ≥ p^{β0−1−ε} for many p, which is (H1)'s range.
- (H1) can still fail through *accidental* near-coincidences of a moved q_p with some other prime. That is a
  genericity issue, removable by an arbitrarily small extra shift, and it is irrelevant to planting.
- So the N8 / dipole-limit transfer route is closed for planting zeros, not merely uncontrolled. Only uncontrolled
  constructions remain, and Q-B tests those.

**Log.** bb's early read ("dipole limits transfer N8, free-position discrete conjecture likely false, θ < 1/2") was
withdrawn by bb after reading Step 4 (lead, 2026-10-15). That is pending Q-B's sieve for the uncontrolled case.

**Consequence for N10's bifurcation (PROVED for controlled constructions).** A position twist cannot beat β0/2 by
any *controlled* route. Moving a prime p to p·e^{δ_p} is c = −1 at p and +1 at q_p, both integers. So whenever
F = ζ_P/ζ satisfies (H3)–(H5) on Re s > σ, Prop D(int) gives σ ≥ β0/2.

Moreover, Step 6 gives more than β0/2 when many atoms are perturbed: σ ≥ (1/2)·limsup log(Σ_{[y,2y)}|c_n|²)/log y.
- A position twist that moves *every* prime has Σ_{[y,2y)}|c|² ≍ y/log y, so any controlled version needs **σ ≥ 1/2**.
- Moving only a sparse set of primes requires δ = O(1) to keep the low-frequency strength y^{β0}. That is TWI
  (delete and re-insert), so it is back at β0/2.

So N10's alternative "θ ≈ 0.35 via position twists" can happen only through an *uncontrolled* ratio, which Q-B
tests numerically. HEURISTIC prediction, stated before running anything: the all-primes position twist has
**θ_ms ≈ θ_pw ≈ 1/2**. At height t, every prime with t·δ_p ≳ 1 (i.e. p ≲ t^{1/(1−β0)}) is effectively at a random
position. ζ_P then behaves like a random Beurling system there: infinite order below 1/2, as Broucke–Vindas Rem. 3.4
(CITED-READ) say for their random systems.

### Q-A addendum: does Hilberdink's spacing-free trick remove (H1)? (PROVED, by inspecting the mechanism)

Source: Hilberdink JNT 112 (2005), proof of Thm 1, pp. 336–340. READ by me from the user-supplied PDF, and by bb (notes
in [auditor's tree]/refs/HILBERDINK2005_NOTES.md).

**What his trick does.** Hilberdink avoids Carlson's spacing hypothesis n′ > n + n^{−A} (his (3.1)) in two ways.
- **(i) A positivity identity.** Summing ∫_0^{T}|N_N(σ+it)|² over T = 2r − 1, r ≤ R, uses
  Σ_{r≤R} sin((2r−1)x) = sin²(Rx)/sin x ≥ 0 for 0 < x = log(n/m) < log 2. So the near-diagonal cross terms
  a_n a_m (mn)^{−σ} S_{m,n}(T) sum to something **≥ 0** after averaging. This holds because the coefficients of ζ_N
  are multiplicities, hence ≥ 0.
- **(ii) A gap choice.** He picks truncation points N with (N − 1/N, N + 1/N) ∩ 𝒩 = ∅ for the Perron step.

**Why it does not transfer to Prop D.**
- Prop D's energy step concerns the *signed* perturbation c_n = w_n − b_n. For a dipole (−1 at p, +1 at q = pe^δ),
  c_p c_q = −1. The cross term is then −Σ_r sin((2r−1)δ)/δ = −sin²(Rδ)/(δ sin δ) ≈ −R² for Rδ ≪ 1, which exactly
  cancels the diagonal R²·(1 + 1).
- So for signed coefficients the positivity identity gives nothing below heights ≍ 1/δ. That is precisely Prop D's
  Step 4 window Y ≍ y^{A′}.
- Ingredient (ii) is not needed at all, since Prop D uses smooth weights.
- **(H1) is therefore not removed by this route.** It is also not needed for planting (above): planting dipoles are
  automatically polynomially separated.

**What remains, and a genericity remark (PROVED, sketch).** Support points that violate y^{−A′}-separation
*accidentally*, without planting, can be absorbed into the base B. Their pairs contribute Σ min(2, |t|δ)p^{−σ}. This
keeps F analytic and zero-free, but costs growth exp(O(Σ_{bad p ≤ |t|^{o(1)}} p^{−σ})).
- So Prop D(int) holds if the "bad" set is sparse enough that Σ_{bad p ≤ X} p^{−σ} ≪ log X. Then (H5) survives. This is
  a mild genericity condition, satisfied after an arbitrarily small extra shift of the moved points.
- **Net statement:** Prop D(int) = (H1)–(H6), or (H2)–(H6) plus this sparse-exception version of (H1).

**Hilberdink–Lapidus Thm 2.3 (Hilberdink's Theorem A) as a source for (H5).** It gives zero order (≪ |t|^ε) of
ζ_P, 1/ζ_P on σ > max(α, β) (CITED-READ, as quoted in Hilberdink 2005 p. 336).
- For a planted system α ≥ β0, so it covers only σ > β0. It does **not** supply (H5) in the strip σ < β0 where
  Prop D operates.
- It is a valid citation for the general principle (θ-regularity ⇒ zero order where the series is controlled), not for
  the hypothesis Prop D needs.

## Q-B. The position twist: construction, numerics, outcome

### Outcomes, fixed before the 10^9 runs (as N10 asks)
- **θ ≈ 0.35 (TW-like).** Support rigidity is the operative notion. The discrete conjecture splits into D-free
  (β ≤ θ + 1/2, attained by position twists) and D-arith (support ⊆ ℙ or ℕ, β ≤ 2θ).
- **θ ≈ 0.425 (the Prop D(int) floor).** Integer multiplicity costs regardless of support, at the same price as
  TWI.
- **θ ≈ 1/2.** Moving every prime is worse than reweighting: the high-frequency "random-system" floor. This is the Q-A
  prediction.
- **Anything showing an x^{c} term with c > 1/2 that is absent from the controls** means a construction defect, not a
  property of support. That is exactly what happened with the first-order tuning below.

### Construction (PROVED, sketch)
- **First-order tuning (PT1, kept as a diagnostic).** Set q_p = p·e^{δ_p} with δ_p = K(p) log p/p, where
  K(u) = 2Re[Ei(ρ0 ln u) − Ei(ρ0 ln 2)].
  - Integrating by parts gives Σδ_p p^{−s} ≈ (1/s)[E1((s−ρ0)L) + E1((s−ρ̄0)L)]. So the first-order term
    −sΣδ_p p^{−s} is *exactly* log(s−ρ0) + log(s−ρ̄0) + entire. The 1/s from the integration by parts absorbs the
    factor s that N10 worried about.
  - **But the second order is fatal.** p^{−s}(e^{−sδ_p} − 1) ⊇ (s²/2)δ_p²p^{−s}, and δ_p² contains
    2Re(base²)·log²p/p² ~ Re(p^{2ρ0−2})/ρ0². This gives log ζ_P a singularity at the complex point s = 2ρ0 − 1 =
    0.70 + 28.27i, with coefficient s²/(2ρ0²) ≈ 2: a branched, near-double pole.
  - (The real point 2β0 − 1 = 0.70 also appears, with coefficient ≈ 0.0025, which is negligible.)
  - Higher orders add singularities at 1 − k(1−β0) + (shifts).
- **Exact tuning (PT2): the monotone transport map.**
  - Let T: [103, ∞) → [103, ∞) push du/log u forward onto N8's target (1 − 2Re v^{ρ0−1})dv/log v, which is ≥ 0.04 on
    [103, ∞). Concretely, li(T(u)) − K_T(T(u)) = li(u), where K_T(v) = 2Re[Ei(ρ0 ln v) − Ei(ρ0 ln 103)]. This is solved
    by Newton's method; the CDF residual is ≤ 4e−16·p.
  - Put q_p = T(p) for p ≥ 103 and leave the smaller primes unmoved. All multiplicities are 1, and the support is not
    ⊆ ℕ.
  - Then **ζ_P = ζ_small · ζ_Π · e^{R}**, exactly:
    - ζ_Π is N8's continuous system with u0 = 103;
    - ζ_small = ∏_{p<103}(1−p^{−s})^{−1};
    - R(s) = ∫T(u)^{−s}d(π − li)(u) + (prime powers).
  - **The zero at ρ0 is EXACT** (ζ_Π's simple zero), provided R is analytic near ρ0. R's singularities come from ζ's
    zeros transported: they sit at ρ' − k(1−β0) + (combinations of iγ0), all with Re ≤ 1/2 when the relevant ζ-zeros
    lie on the critical line, as they do at these heights. So the lead's "no exact version / Rouché-approximate" is
    **refuted**: the exact transport has an exact zero.
  - Under RH, ζ_P has no singularity in Re s > 1/2 besides s = 1, and no zero there besides ρ0 and ρ̄0.

### Zero check (COMPUTED, `pt_zero.py` → `out/pt_zero_g14.1347.txt`)
- R_Y (the decomposition truncated at Y, closed-form tail) converges on the centre and on the circle |s − ρ0| = 0.05.
  Successive differences are 4.7e−3, 1.1e−3 and 8.3e−4 for Y = 1e6, 1e7 and 1e8. |R| ≤ 0.08 and smooth.
- The winding of ζ_P around the circle is **1.0000**, and |ζ_P| on the circle lies in [0.092, 0.117].
- This is COMPUTED, not ARB. An Arb box needs a rigorous bound on the tail R − R_Y, which is a prime-irregularity
  (Lemma-L-type) remainder hypothesis. See T_REQUEST R3.

## Q-C. (D-arith) at θ = 0: exact statement, RH, and what a proof needs

**Statement (CONJECTURED).**
- *Setting.* Let m: ℙ → ℤ≥0 be bounded, and let P_m be the Beurling system with Euler product
  ζ_{P_m}(s) = ∏_p (1 − p^{−s})^{−m_p}. Its support is ⊆ ℙ, with integer multiplicities.
- *Hypothesis.* N_{P_m}(x) = Ax + O(x^{θ+ε}) pointwise, for every ε > 0, with 0 ≤ θ < 1/2.
- *Relative divisor.* Put F_m := ζ_{P_m}/ζ. It is meromorphic on Re s > θ, since ζ_{P_m} is analytic there and ζ is
  meromorphic on ℂ. A **planted zero** is a zero of F_m: a point where ord ζ_{P_m} > ord ζ.
- **(D-arith(θ)):** F_m has no zeros in Re s > 2θ.
- **(D-arith(0)):** if N_{P_m} = Ax + O(x^ε) for every ε, then F_m has no zeros in Re s > 0.
  - A weaker variant, F_m has no zeros in Re s > θ + 1/2 (the Beurling-RH line), is implied by D-arith(θ) whenever
    θ < 1/2.

**Phrasing matters (bb).** D-arith is stated for PLANTED zeros, i.e. zeros of F_m = zeros of ζ_{P_m} that are not zeros of ζ. Phrased as "all zeros of every arithmetic-position integer system with θ = 0", the class contains ζ itself (m ≡ 1), and the statement would CONTAIN RH. Only the planted-zero phrasing avoids it.

**It does NOT contain RH (PROVED as a logical point).** The reason is that the statement only sees ζ's zeros as poles
of F_m, and says nothing about poles.
- **RH is not an instance.** For m ≡ 1, F_m ≡ 1, so the statement is vacuous. For any m, D-arith constrains only
  zeros of ζ_{P_m} that ζ does not have. ζ's own zeros are poles of F_m, unless ζ_{P_m} also vanishes there.
- **Neither direction is known to me.**
  - Does a failure of RH produce a D-arith counterexample? Natural candidates go the wrong way. BDR-deletion under a
    zero ρ* with Re ρ* > 1/2 gets *extra poles* at ρ* + α − 1, which raise θ instead of planting anything. An F_m that
    inherits ζ's zeros would need m_p ≈ 2 on a positive proportion of primes, which forces a double pole at 1 and so
    N ≠ Ax.
  - Does D-arith imply RH? Same reason: RH-zeros are poles of F_m, which D-arith does not constrain.
- **With support ⊆ ℕ the statement still avoids RH.** Allowing Beurling primes at p^k lets F contain ζ(ks), whose
  zeros sit at Re ρ*/k. Then 2θ = 2/k > Re ρ*/k for any Re ρ* < 2, so no RH-dependent violation arises.

**What a general proof needs beyond N91c_contra (KERNEL) and the Plancherel step.**
- **(i) Available.** N91c_contra, kernel-checked: planting at β0 forces Σ_{altered p} p^{−2σ} = ∞ for σ < β0/2.
  bb's partial summation upgrades this to ≫ y^{β0−ε} altered primes in [y, 2y] infinitely often. That upgrade is not
  kernel-checked.
- **(ii) Available only under (H4)–(H5).** The Plancherel/Prop D step is the high-frequency energy inequality
  Σ_{[y,2y)}|c_p|² ≪ y^{2σ′}. It needs log F_m polynomially bounded and analytic on Re s > σ.
- **(iii) The missing input: control of the relative divisor of F_m in the strip 2θ < Re s < (1+θ)/2.** With θ < σ we
  know ζ_{P_m} is analytic and polynomially bounded there. But log F_m can still be large and singular, in two ways:
  - (a) ζ_{P_m} may have zeros that ζ lacks, possibly very many;
  - (b) ζ_{P_m} may fail to vanish at some of ζ's critical zeros, which become poles of F_m on Re = 1/2 ≥ β0/2.
- **The energy accounting shows (b) is affordable (HEURISTIC, frontier.md §D.3).** Integer energy y^{β0} at height
  ≈ y can be carried by about y^{β0} poles of F on Re = 1/2, out of the ≍ y log y available. So a proof must exclude a
  sparse integer perturbation whose prime sum Σ c_p p^{−s} has log-singularities at about T^{β0} of ζ's zeros.
- **Why sparse perturbations behave, and what would close the gap.** A sparse set E of density p^{β0−1} carries
  singularities only at *shifted* zeros ρ' + β0 − 1, as BDR's (5.5) shows for random E and as TW shows exactly.
  Singularities at ρ' itself need positive-density weights.
  - This suggests the missing lemma: **a sparse integer prime sum cannot be singular on ζ's critical zeros**. Its
    quantitative form would be a relative zero-density estimate N_{F_m}(σ, T) ≪ T^{1−δ} for σ > 2θ. With such an
    estimate, Prop D's energy count, in a Littlewood/Jensen L¹ form, would close the argument.
  - No such estimate exists. Broucke's density theorem (Thm 1.2, CITED-READ) stops at (1+θ)/2. His ζ_θ shows that
    absolute density estimates fail on that line in the extended class. The *relative* question, F_m rather than
    ζ_{P_m}, is not addressed there.
- **Verdict on Q-C (revised after bb's assessment).** The missing input splits into two named gaps. Both are OPEN.
  - **Gap (a): 2θ < σ ≤ 1/2.** This is the live part whenever θ < 1/4, including θ = 0.
    - *Why counting fails.* Jensen/Littlewood applied to F_m counts zeros minus poles, plus growth. On Re = 1/2 > 2θ
      there are ≍ T log T critical zeros of ζ, and F_m *may* have a pole at each one where ζ_{P_m} fails to vanish.
    - *Correction to bb's wording.* F_m does not automatically have poles there. In every controlled construction
      (TW, BDR-deletion), ζ_{P_m} vanishes at ζ's zeros and F_m is pole-free. But poles cannot be excluded a priori,
      and there are up to ≍ T log T possible poles, which cannot be excluded. That pole budget masks any zero count, and a method cannot assume a cancellation it cannot prove (wording accepted by bb). So N_{F_m}(σ,T) ≪ T^{1−δ} is out of reach for counting
      methods in principle.
    - *Now a literature theorem (CITED-READ: Hilberdink, Correction, JNT 269 (2025), Thm 1+; read by bb, statement
      checked by D1).* For any discrete system with N = ρx + O(x^β), β < 1/2, ν_P(σ) ≥ 1/2 − σ on (β, 1/2). That is,
      ∫_0^T|ζ_P(σ+it)|² is not O(T^{2−2σ−ε}): the mean square is FE-sized left of 1/2. So for θ < 1/2 **no
      Lindelöf-on-average or mean-value counting approach can work anywhere in (θ, 1/2)**, independently of the
      pole-budget obstruction above. Gap (b) is untouched, since lower bounds below 1/2 say nothing above it.
    - *HEURISTIC interpretation.* Discreteness with β < 1/2 forces FE-like mean-square growth below 1/2 without any
      FE. That is consistent with "integer multiplicity and the FE play overlapping roles" in the uncalibrated core.
    - *What would be needed.* "A sparse integer prime sum is not singular at ~T^{β0} of ζ's critical zeros" is a
      statement about prime sums *at* ζ's zeros. It has the flavour of linear independence or GSH-type
      zero-independence: not RH, and not provable with current tools.
  - **Gap (b): σ > max(1/2, 2θ).** Plausible in principle, but it needs a Lindelöf-on-average mean square
    ∫_T^{2T}|ζ_{P_m}(σ+it)|²dt ≪ T^{1+o(1)}, which (F) does not supply. Checked:
    - *What (F) gives.* (F) approximates ζ_{P_m} by Σ_{n≤x}a_n n^{−s} only with error ≪ |t|x^{θ−σ}, so it needs
      x ≍ T^{1/(σ−θ)}. Montgomery–Vaughan then gives ≪ (T + x)Σ|a_n|²n^{−2σ} ≍ T^{1/(σ−θ)} > T for σ > 1/2.
      Plancherel from θ_2 < σ gives only ≪ T². So bb's exponent is CONFIRMED.
    - *The alternative via ζ·F_m* needs moments of 1/ζ on 1/2 < σ < 1. These are known essentially only under RH: on
      RH, ∫_T^{2T}|ζ(σ+it)|^{−2}dt ~ T·ζ(2σ)/ζ(4σ) (FROM MEMORY: Titchmarsh ch. 14; bb and D1, not re-read). No unconditional
      mean value exists while zeros with Re > 1/2 are not excluded.
    - *ζ gets its mean value from its FE / approximate functional equation.* A general P_m lacks one.
    - *The trivial regime.* If Σ_p|e_p|p^{−σ} < ∞, then F_m is zero-free on Re s > σ by N9.1(a) (KERNEL pointwise;
      absolutely convergent product). So the estimate is non-trivial exactly where F_m's series does not converge
      absolutely.
  - **Framing.** (D-arith(θ)) is well-posed, does not contain RH (planted-zero phrasing), and is PROVED for controlled
    ratios. The general case is not obviously RH-hard, but **requires either an FE-type mean value (gap b) or prime-sum
    / zero independence (gap a)**.
  - **Plain consequence.** Integer multiplicity plus ζ-strength (F) does not, by any route visible here, suffice
    without an FE-type input. This matches W's core, where the Selberg-class FE is the other disjunct.

### Review applied (bb), N10 round
- bb's early read on Q-A ("Prop D(int) needs explicit spacing; dipole limits transfer N8") was withdrawn after
  reading Step 4. The dipole effective-weight calculation and the super-polynomial caveat were added and upgraded to
  PROVED (absolute convergence ⇒ no planting).
- Q-C is phrased for PLANTED zeros, with an explicit note that the all-zeros phrasing contains RH.
- Q-C's missing input is restated as gaps (a) and (b), following bb's assessment, with one correction (poles are not
  automatic, only not excludable). bb's partial-summation exponent is checked; the 1/ζ-moment claim is labelled FROM MEMORY
  (Titchmarsh ch. 14; bb and D1, not re-read).

### Q-B result (COMPUTED, `position_twist.py` → `out/pt_*X1e+09.json`, `out/pt_lane*.log`)

Sieve to 10^9. The generalized integers n′ = n·e^{Δ(n)} are computed exactly, sorted, and counted for
x ≤ X·e^{min Δ} (≈ 5.6–8.5·10^8). A is the exact residue with the closed-form tail. BLAS is pinned, two lanes, swap 0.

| object | γ0 | sup\|N−Ax\|/x^{1/2}, blocks 2^15…2^29 | RMS / sup slope (2^22+) | M_P slope | reading |
|---|---|---|---|---|---|
| **PT2** (exact transport) | 14.1347 | 0.149 → 0.100, flat within ±25% | 0.490 / 0.484 | **0.846** | zero present; θ ≈ 1/2 |
| **PT2** | 21.0220 | 0.133 → 0.095 | 0.500 / 0.499 | **0.846** | the same |
| RPH, seed 1 (random-phase moves, no zero) | — | 0.18 – 0.29, flat | 0.469 / 0.458 | 0.518 | the same N-floor, no zero |
| RPH, seed 2 | — | 0.20 – 0.32, flat | 0.464 / 0.481 | 0.513 | the same |
| ID (T = identity, i.e. ζ) | — | → 0 (≤ 0.006) | — | 0.519 | pipeline exact |
| PLANT (first-order tuning) | 14.1347 | 0.66 → 5.36 (growing); sup/x^{0.7} = 0.096 flat | 0.741 / 0.739 | 0.854 | the 2ρ0 − 1 defect (Q-B construction) |

**Reading.**
- **Outcome: θ_ms ≈ θ_pw ≈ 1/2.** This is the third pre-registered outcome and the Q-A prediction. It is not 0.35
  (TW) and not 0.425 (the Prop D(int) floor).
  - The late-block slopes are 0.48–0.50 for both planted heights.
  - The slight early decline of sup/x^{1/2} (0.15 → 0.10) bounds θ ≥ ~0.47 on this range.
  - Single-object slopes are not evidence on their own (±0.05). But the random-phase controls sit at the same exponent,
    and both planted heights agree.
- **The planted zero is real** (M slope 0.846 ≈ β0, against 0.51–0.52 in all controls). It is **invisible to N** (N1
  again).
- **Interpretation.** Moving every prime costs the full random-discretisation floor x^{1/2}. At height t, primes with
  t·δ_p ≳ 1 behave as randomly placed. The position twist is a discrete system (integer multiplicities, free
  positions) with a zero at 0.85 beyond its line 0.75, but at θ = 1/2, where Beurling-RH(θ) is vacuous.
- **N10's bifurcation is NOT observed.** Free positions do not emulate real weights below 1/2: neither controlled
  (Q-A: σ ≥ 1/2 when every prime moves) nor, in this uncontrolled exact-transport construction, numerically.
  - Moving only a sparse set needs δ = O(1) (TWI-like), which is back at β0/2.
  - So "integer multiplicity costs regardless of support" is the operative reading for every construction tried. The
    mechanism is the high-frequency energy count of Q-A, not support rigidity.
- **Which object carries the x^{0.70} term (for the record, bb's question).** Only the **first-order tuning PLANT**
  carries the branched near-double pole at 2ρ0 − 1 = 0.70 + 28.27i. The **exact transport twist PT2 does not.**
  - *Analytic reason (PROVED, sketch).* For PT2 the continuous part is exactly ζ_Π (N8). The pushforward of
    du/log u under T is the target density, so there is no second-order term s²δ²/2 to produce a 2ρ0 − 1 singularity.
    The remainder R carries only transported ζ-zero singularities, with Re ≤ 1/2. PLANT has the s²δ_p²/2 term with
    coefficient ≈ s²/(2ρ0²) ≈ 2 at s = 2ρ0 − 1.
  - *Numerical verification (COMPUTED, same sampler, 10^9), PT2 vs PLANT at γ0 = 14.1347:*
    - sup/x^{0.7} in the last block: **0.002 vs 0.096**;
    - sup/x^{1/2} over 2^15…2^29: **flat 0.15 → 0.10 vs growing 0.66 → 5.36**;
    - N slopes (RMS/sup, 2^22+): **0.490 / 0.484 vs 0.741 / 0.739**;
    - M slopes: **0.846 vs 0.854**. Both carry the zero at 0.85, so the difference in N is the pole, not the zero.
    - The second PT2 height (γ0 = 21.02) agrees: sup/x^{0.7} = 0.002, N slopes 0.50, M slope 0.846.
  - So the flat sup|N − Ax|/x^{1/2} ≈ 0.10 reported for PT2 is consistent: PT2 has no x^{0.70} term.
- **Not established.** A proof that the true θ of PT2 is 1/2 (the natural statement is Ω(x^{1/2−ε}), cf.
  Broucke–Vindas Thm 3.1 (3.6)). Uncontrolled position systems other than full transport remain open.

### Review applied (bb), Hilberdink 2005 round
- Hilberdink 2005 was READ, by bb and by D1 (Thm 1 proof, pp. 336–340).
  - His spacing-free trick relies on non-negative coefficients (the Fejér-type sin²/sin ≥ 0 identity) and does not
    transfer to Prop D's signed perturbations. So (H1) stays, and a sparse-exception variant is recorded.
  - Theorem A (Hilberdink–Lapidus Thm 2.3) is cited for zero order on σ > max(α, β) only. That is outside Prop D's
    strip for planted systems.

- (N10 round, cont.) bb accepted the gap-(a) correction; the wording is now "up to ≍ T log T possible poles, which cannot be excluded". The 1/ζ-moment claim is relabelled FROM MEMORY (Titchmarsh ch. 14; bb and D1, not re-read). Holding for bb's N10 review, which waits on T's R3 box.
- (Hilberdink 2025 Correction round) Thm 1+ is cited in gap (a) as a literature theorem (mean square on (β, 1/2) is Ω(T^{2−2σ−ε}) for discrete β < 1/2 systems), with a HEURISTIC interpretation line. Gap (b) is unchanged.

**Dated note (2026-10-15, lead; bb-checked, [auditor's tree]/review_wall7/PARTNER_SYNTHESIS_3_1.md; origin: Riemann Research
Partner, tagteam/SYNTHESIS_2026-10-15.md §3.1).** The remark above that "with support ⊆ ℕ the statement still avoids
RH" is right about ζ's zeros but missed the Dedekind instances. The ideal system of K = ℚ(√D) (g-primes at the norms of prime
ideals: multiplicity 2 at split p, 1 at ramified p, 1 at p² for inert p) is an ℕ-support instance with bounded integer
multiplicities, ζ_P = ζ_K exactly, N_P(x) = ρ_K x + O(x^{1/3}) (Landau), so θ_K ≤ 1/3, and relative divisor F = ζ_K/ζ = L(s, χ_D),
entire. The ℕ-support form of D-arith(1/3) therefore asserts L(s, χ_D) ≠ 0 on Re s > 2/3 for EVERY fundamental D: quasi-GRH for
all quadratic characters, Siegel-hard, a KT53(b) statement. So "the general case is not obviously RH-hard" must be qualified: the
ℕ-form is at least Siegel-hard. The strict ℙ-support cousin m_p = 1 + χ_D(p) has ζ_P = ζ_K · ∏_{p inert}(1 − p^{−2s}) with counting
error of exact order x^{1/2}(log x)^{−3/2} (Selberg–Delange tail; bb re-derived), so θ = 1/2, outside D-arith's hypothesis; by
Chebotarev no Dedekind instance enters the strict ℙ-class with θ < 1/2, whose only possible instances are synthetic systems.
Proposed KT58 (Dedekind instance test; to be numbered when a round is open): any conjecture or mechanism about integer-multiplicity
systems with support ⊆ ℕ must be run on the ideal system of ℚ(√D) with θ_K = 1/3; if it constrains F = L(s, χ_D) in Re s > 2/3 it
has made a Siegel-zero claim and goes to KT53(b). Pre-edit copy: out/position_twist_pre_kt58note.md. conjecture1_proved = False.

**Dated note 2 (2026-10-15, lead; REVISED the same day to match the WALL-8 gate as recorded by bb, md5 c4d54427a229b343c4e7f3ea82ea1b96
(PP(γ₁) passage at :59–73); the first version of this note cited gate c95d7042, which was never recorded, and overstated the conditionality; pre-edit copies
out/position_twist_pre_pp_note.md (before note 2) and out/position_twist_pre_note2fix.md (first version of note 2)).**
The remark above that "in every controlled construction (TW, BDR-deletion; "controlled" = Prop D's controlled-ratio class), ζ_{P_m} vanishes at ζ's zeros and F_m is pole-free" has a
counterexample: the WALL-8 object **PP(γ₁)** (BDR-deletion's recipe with the sign reversed and a p^{±iγ₁} twist; m_p ∈ {0,1,2,3}) has,
ALMOST SURELY AND UNCONDITIONALLY (partial summation against the deterministic Broucke–Vindas bound; bb's correction),
F_m = ζ(s+½−iγ₁)ζ(s+½+iγ₁)e^R with R holomorphic on Re s > 1/4, hence simple POLES of F_m at ρ₁, ρ̄₁. What is CONDITIONAL is only its
membership in D-arith's class θ < 1/2 and in Prop D's controlled class (whose ratio bound for PP is exactly what C1 supplies): C1 (BDR's (5.5)-type discrepancy transferring to the oscillating densities) gives R ≪
√log(|t| + 2), hence θ_ms ≤ 1/4 + ε (with (M2)), and θ_pw ≤ 2/5 + ε [C2: Titchmarsh §7.2 mean square left of 1/2 and §7.6 fourth moment
right of 1/2, FROM MEMORY; Perron contour at σ₀ → 1/4⁺ with Hölder (2,4,4); bb re-derived the chain]. Not computed (WALL-8 T's sieve is
COMPUTED consistency evidence only). The poles sit at Re s = 1/2 ≤ 2θ_ms (PROVED a.s., since θ_ms ≥ 1/4), with equality under C1 and
(M2), so S2 (in Prop D's controlled class the whole divisor of F_m lies in Re s ≤ 2σ) is sharp for poles as BDR-deletion makes it sharp
for zeros; D-arith itself is not violated. Consequence for gap (a): the pole budget is REALISABLE one pair at a time at cost θ = Re ρ/2,
not merely "not excludable" (CONDITIONAL on C1 and (M2) for θ_ms = 1/4, and on C1, C2 for θ_pw < 1/2; bb). (WALL-8 B: KT59 = divisor-control conditions; S: KT60 "Siegel first" = KT53(b) as a pre-run declaration,
with KT58 its conjecture-side companion.) Citation updated to the recorded gate c4d54427 with bb's two precisions (pre-edit copy
out/position_twist_pre_note2cite.md).
conjecture1_proved = False.

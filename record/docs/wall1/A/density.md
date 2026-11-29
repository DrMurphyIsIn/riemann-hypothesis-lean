# WALL-1 track A: do zero-density estimates carry Euler-product specificity to the line?

2026-10-14. Track A of WALL-1 (see `../PLAN.md`). This is research documentation, not progress on RH.
**conjecture1_proved = False.** Everything here is same-session AI work and nobody has reviewed it. The
numerics are unverified until another session re-runs them.

Labels: PROVED (argument given here, elementary unless said otherwise), COMPUTED (script path),
CITED-READ (read in the source text, file in `refs/`), CITED-ABS (abstract or a secondary source only),
FROM MEMORY, CONJECTURED, SPECULATIVE.

Scripts are in this directory and outputs in `out/`. Sources read are in `refs/` (pdf plus pdftotext `.txt`):

| file | what it is |
|---|---|
| `refs/1204.6297` | Y. Lee, *On the zeros of Epstein zeta functions*, Forum Math. 2014 (arXiv 2012) |
| `refs/1811.01613` | Y. Lee, *On the zeros of Epstein zeta functions near the critical line* (arXiv 2018) |
| `refs/2409.10051` | F. Broucke, *On zero-density estimates for Beurling zeta functions* (arXiv 2024) |
| `refs/2209.01689` | Sz. Révész, *The Carlson-type zero-density theorem for the Beurling ζ function* (arXiv 2022) |
| `refs/1910.08274` | A. Simonič, *Explicit zero density estimate for ζ near the critical line* (arXiv 2019); has Selberg's mollifier in full |
| `refs/1506.05716` | M. Righetti, *On the density of zeros of linear combinations of Euler products for σ > 1* |
| `refs/matsumoto_survey` | K. Matsumoto, *A survey on the theory of universality for zeta and L-functions* |
| `refs/bombieri_clay` | E. Bombieri, *Problems of the Millennium: the Riemann Hypothesis* (Clay essay) |

---

## 0. Verdict

**PARTIAL, leaning CONFIRMED.** The lead's hypothesis is correct in substance and wrong in two details.
It also needs one qualification that matters for the paper.

1. **Correct.** Zero-density estimates are specific to a single Euler product, and that specificity reaches
   every σ > 1/2. Lee states (with one step proved only by reference) that it also reaches a window that
   shrinks onto the line as T grows. For ζ, Selberg gives
   N(σ,T) ≪ T^{1−(σ−1/2)/4} log T, which is o(T) at every fixed σ > 1/2. EP5 and EPQ2 have ≍ T zeros in
   every strip 1/2 < σ1 < Re s < σ2 < σ(Q) (Lee 2012, Thm 1.3, which names x²+5y² and 2x²+2xy+3y²
   explicitly). DH has ≫ T zeros in every strip inside (1/2, 1): Kaczorowski–Kulas 2007, more generally
   Nakamura–Pańkowski 2012, via joint universality plus the Rouché argument. Neither primary was read; this
   is CITED-ABS / second-hand via Matsumoto's survey. So "known analytic crossings stop at a quasi-RH region" (B12) is incomplete.
   One known analytic mechanism crosses all the way to the line, but only in measure.
2. **Detail 1: the attribution.** Bohr–Landau 1914 *state* N(σ,T) = **O(T)**, not o(T) (CITED-READ,
   Bombieri's Clay essay). The *statement* O(T) is **ζ-blind**: Littlewood's lemma plus Jensen plus a mean
   square give it for EP5, EPQ2 and DH too, and those functions do have ≍ T zeros (§2.1, PROVED).
   *Bohr–Landau's proof*, however, already used the ζ-specific ingredient: the Möbius mollifier
   Σ_{n≤X} μ(n)n^{−s} "was invented by Bohr and Landau" (Kadiri–Lumley–Ng, JMAA 2018, §2.2; CITED via the
   review, not read by this track). So the ζ-specific step is the μ-mollifier (Bohr–Landau 1914). It
   yields o(T) (Lemma A/B below), and with X a power of T it gives the power savings of Carlson 1920 and
   Selberg 1946.
3. **Detail 2: what the specificity is.** The ζ-specific ingredient is not "an Euler product" as such. It
   is the conjunction of:
   - (R) **a Ramanujan bound for the reciprocal**, i.e. the coefficients of 1/F are ≪ n^ε (μ(n) for ζ);
   - (F) **frequency regularity**, i.e. log n with no large clusters of equal or nearby norms.

   Broucke 2024, Thm 1.3 (CITED-READ) proves a density estimate for *any* Dirichlet series over generalised
   integers with these two properties plus routine growth and second-moment bounds (of F and of F′). No
   Euler product and no functional equation are needed.
   - EP5 and DH satisfy everything except (R).
   - FF objects satisfy (R) but violate (F) maximally.
   - A Ramanujan Euler product is sufficient for (R) but not necessary. F = ζ(s)(1 + c·6^{−s}) with
     |c| < 1 has non-multiplicative coefficients, yet 1/F = (1/ζ)·Σ_k (−c)^k 6^{−ks} has bounded
     coefficients (PROVED; the example is from the review).
   - The converse question, whether a non-trivial density estimate forces an Euler product, is posed by
     Kaczorowski–Kulas 2007 (Monatsh. 150, 217–232). By their abstract they settle it in degree one of the
     extended Selberg class (CITED-ABS, unread). This is the literature support for the phrase
     "single-Euler-product specificity".
4. **The qualification.** Density is robust, not sharp. It holds for the Beurling Euler products of
   Diamond–Montgomery–Vorhauer (DMV), via Broucke Thm 1.2 (CITED-READ via Broucke §6.2):
   - DMV systems exist only for θ ∈ (1/2, 1);
   - they have infinitely many zeros near σ = 1, and density estimates for α ≥ (1+θ)/2;
   - so they violate the RH-analogue *at their natural abscissa (1+θ)/2 > 3/4*. They say nothing directly
     about Re s = 1/2.

   So density is a property of the class "(R) + (F) + moments", not of ζ. It separates single Euler
   products, and (R)+(F) series generally, from *sums* of Euler products (EP5, EPQ2, DH) at every
   σ > 1/2. It does not separate ζ from RH-violating Beurling Euler products.

   The sharper framing:
   - DMV has an Euler product but **no functional equation and no integrality**;
   - EP5, EPQ2 and DH have a functional equation but **no Euler product**;
   - ζ has both (PROVED, elementary).
5. **Function-field calibration.** The *statement* has an exact FF analogue. In FF, L²-mollifiability at
   σ0 holds exactly when there are no zeros with Re s > σ0 (Beurling/Jensen; PROVED, COMPUTED). The
   *proof* has none: the mean-value step fails for curves and fakes alike (COMPUTED). So kill test 2 is
   **vacuous** for the density mechanism: the FF statement is RH for the curve (a collapse), and the FF
   proof has no analogue. In FF the density half *is* RH, and the amplification half is free (periodicity
   in t).
6. **The decomposition** RH = [density] + [amplification] is logically correct. It is exactly the structure
   of Bagchi's proof that strong recurrence implies RH (FROM MEMORY). It is a reformulation and gives no
   leverage by itself: given the density theorem, amplification is equivalent to RH, and it holds
   vacuously under RH. Calibration table (§5):

   | object | density | amplification |
   |---|---|---|
   | EP5, EPQ2, DH | fails | holds (strong universality) |
   | DMV Beurling systems | holds | fails |
   | ζ | proved | open (it is RH) |
   | FF fakes | fails | free |

---

## 1. Exact statements and sources

Notation: N(σ,T) is the number of zeros ρ = β + iγ with β > σ and 0 < γ ≤ T. N(σ1,σ2;T) is the number in
σ1 < β < σ2. N(T) ~ (T/2π) log T is the total count.

### 1.1 ζ

- **Bohr–Landau 1914: N(σ,T) = O(T) for fixed σ > 1/2.** CITED-READ, Bombieri's Clay essay
  (`refs/bombieri_clay.txt` l.297–299): "The prototype result goes back to Bohr and Landau in 1914, namely
  N(α,T) = O(T) for any fixed α with 1/2 < α < 1." Since N(T) ≍ T log T, this says that 100% of zeros lie in
  |β − 1/2| < ε. The original paper was not read. Kadiri–Lumley–Ng (JMAA 2018) give it as O(T/(σ−1/2)).
  They also state that the Möbius mollifier Σ_{n≤X} μ(n)n^{−s} "was invented by Bohr and Landau". So
  Bohr–Landau's *proof* uses the ζ-specific ingredient (R), even though their *statement* O(T) is ζ-blind
  (§2.1). CITED via the review; this track did not read the KLN pdf.
- **Carlson 1920: N(σ,T) ≪ T^{4σ(1−σ)+ε}.** CITED-READ, Bombieri l.300–301. The exponent is < 1 for σ > 1/2.
  This is the first power saving, and it is o(T).
- **Selberg 1946: N(σ,T) ≪ T^{1−(σ−1/2)/4} log T, uniformly for 1/2 ≤ σ ≤ 1.** CITED-READ, Simonič
  (`refs/1910.08274.txt`, abstract and eq. (3), citing [Sel46, Thm 1]). Simonič notes that it "supersedes
  Ingham's bound for σ − 1/2 ≪ log log T / log T". Jutila improved 1/4 to 1 − ε, Conrey announced 8/7 − ε,
  and 2 in place of 1/4 would give the density conjecture (all CITED-READ, Simonič p.2). The important
  feature is that the power of log T matches N(T). So at σ = 1/2 + G/log T the bound is
  ≪ e^{−G/4}·T log T: a proportion e^{−G/4} of all zeros.
- **Ingham 1940: N(σ,T) ≪ T^{3(1−σ)/(2−σ)} log⁵ T.** CITED-READ, Simonič eq. (2) and Bombieri l.306.
- **Huxley 1972:** A(σ) ≤ 3/(3σ−1). This gives the density hypothesis for σ ≥ 5/6, and with Ingham the
  uniform exponent 12/5. **Guth–Maynard 2024:** A(σ) ≤ 15/(3+5σ), so N(σ,T) ≪ T^{30(1−σ)/13+o(1)}.
  CITED-ABS (Tao et al., expdb blueprint, zero-density chapter, via WebFetch).

### 1.2 The fakes: ≫ T zeros in strips

- **EP5 = E(s, x²+5y²) and EPQ2 = E(s, 2x²+2xy+3y²): covered by name.** CITED-READ, Lee 2012
  (`refs/1204.6297.txt` l.137–181):
  - *Voronin 1976* (Thm 1.1 there; Trudy MIAN 142): for class number > 1 and 1/2 < σ1 < σ2 < 1, the strip
    has ≥ cT zeros with |Im s| < T.
  - *Davenport–Heilbronn 1936*: infinitely many zeros in Re s > 1.
  - *Bombieri–Mueller 2008* (Thm 1.2 there): exact order T in 1 < σ1 < σ2 < σ(Q_i) for exactly
    Q1 = m²+5n² and Q2 = 2m²+2mn+3n².
  - **Lee's Thm 1.3:** E(s,Q) has cT + o(T) zeros in σ1 < Re s < σ2 for any 1/2 < σ1 < σ2. Here c > 0 if
    σ1 ≤ 1, and "in the special cases Q1(m,n) = m²+5n² and Q2(m,n) = 2m²+2mn+3n², we have c > 0 provided
    that 1/2 < σ1 < σ(Q_i)".
  - **Lee's Thm 1.4:** on any single line Re ρ = σ0 > 1/2 there are only o(T) zeros. So the zeros fill the
    strip with a continuous density.

  EP5 is Q1 and EPQ2 is Q2 (the two reduced forms of discriminant −20, class number 2). **Both are covered
  by Lee Thm 1.3 and Voronin Thm 1.1.**
- **EP5/EPQ2 near the line: "unconditional per Lee, with the proof of one step given only by
  reference".** Lee 2018 (`refs/1811.01613.txt`, Thms 1.2–1.4; published J. Math. Anal. Appl. 487 (2020)
  123973, CITED-ABS). Thm 1.4 is conditional on Conjecture 1.1. Conj. 1.1 for J = 2, θ < 1/13 is Thm 1.2,
  and **Thm 1.2 is stated without proof** in the arXiv version ("since its proof is straightforward from
  [5], we state it without a proof"). Whether the journal version contains a proof is unchecked. So the
  following is **not established here**. For J = 2 (class number 2 or 3) and 0 < θ < 1/13, Lee states:

  N_F(1/2 + (log T)^{−θ}; T, 2T) = (1/(4π^{1+J/2}√ξ)) · T(log T)^θ / √(θ log log T) · (Σ_ℓ ∫_{R_ℓ} u_ℓ e^{−Σu_j²/ξ_j} du) + O(T(log T)^θ/(log log T)^{5/4}).

  The constant is positive. If Thm 1.2 holds, EP5 and EPQ2 have ≍ T(log T)^θ/√(log log T) zeros with
  β > 1/2 + (log T)^{−θ}. Related: Lamzouri–Lee (arXiv:2010.10490) prove Hejhal-type asymptotics for
  combinations of *distinct primitive* L-functions. EP5's ζ_K factor is not primitive, so whether that
  result applies to EP5 is unclear (CITED-ABS via the review).
- **Hejhal** (J = 2, almost all coefficient angles α), as reported by Lee 2018 eq. (1.3): for
  σ1 = 1/2 + G/log T with (log log T)^κ ≤ G ≤ (log T)^{1−δ},

  T log T/(G√(log log T)) ≪ N_F(σ1, ∞; T, 2T) ≪ T log T/(G√(log log T)).

  CITED-READ in the secondary source only; Hejhal IMRN 2000 and CRAS 2004 were not read. Lee says it is
  open whether a *given* class-number-2 Epstein function satisfies (1.3).
- **DH: ≫ T zeros in every strip 1/2 < σ1 < σ2 < 1.** CITED-READ in Matsumoto's survey
  (`refs/matsumoto_survey.txt` l.590–640 and l.1460–1530). The chain:
  - *Theorem 11*: strong universality in D(a,b) ⇒ N(T;σ1,σ2;φ) ≥ CT. The proof is quoted there: take the
    target f(s) = s − σ0, then apply Rouché on a positive-lower-density set of τ.
  - *Theorem 30* (Gonek; Kaczorowski–Kulas 2007): hybrid joint universality for pairwise non-equivalent
    Dirichlet characters.
  - *Theorem 31* (Nakamura–Pańkowski 2012, Monatsh. 165): L = Σ P_j L_j, with r ≥ 2, the P_j Dirichlet
    series absolutely convergent on Re s > 1/2, at least two of them nonvanishing, and the L_j hybridly
    jointly universal ⇒ L is strongly universal in D(1/2,1). "As a corollary ... N(T;σ1,σ2;L) ≥ CT."

  DH = ((1−iκ)/2) L(s,χ) + ((1+iκ)/2) L(s,χ̄), with χ ≠ χ̄ non-equivalent mod 5 and both coefficients
  nonzero constants. **So DH is covered by Kaczorowski–Kulas 2007, which is the primary result for constant
  or Dirichlet-polynomial coefficients; Nakamura–Pańkowski 2012 (Thm 31) generalises it to Dirichlet-series
  coefficients. In both cases Theorem 11 supplies the zero count.** Matsumoto: "Kaczorowski and Kulas
  applied Theorem 30 to show a theorem similar to Theorem 11 for such linear combinations". **Neither
  primary was read** (both paywalled), so this claim is CITED-ABS / second-hand via the survey. The
  Kaczorowski–Kulas abstract (CITED-ABS, via the review) also poses the converse question: does a
  non-trivial density estimate force an Euler product? It answers that question in degree one of the
  extended Selberg class.
  Bombieri–Ghosh, *Around the Davenport–Heilbronn function* (Russ. Math. Surveys 66, 2011) is CITED-ABS:
  its keywords include "reciprocals of Dirichlet series, estimates of coefficients", the very ingredient of
  §2. Its text was not retrieved (mathnet.ru refused the connection).
- **The same theorem covers EP5 and EPQ2 independently.** Each is ζL(χ₋₂₀) ± L(χ₋₄)L(χ₅), i.e. a constant
  combination of the two class-group Hecke L-functions of Q(√−5), for which Voronin's joint universality
  holds (Lee Thm 1.1 attributes the result to "a joint universality of Hecke L-functions", 1811.01613 p.2).
  CITED-READ.
- **Bombieri–Hejhal 1995** (Duke 80): assume GRH for each L_j and a weak spacing hypothesis. Then almost
  all zeros of F = Σ b_j e^{iα_j} L_j are simple and on the line. CITED-READ as stated in Lee 2012 p.3 and
  Lee 2018 p.2; the primary was not read.

  What this means for density-type separation: in the **proportional** sense (N_off/N(T)), ζ and the
  combinations are *not* separated. Both have 0% of zeros at any fixed distance from the line:
  unconditionally for ζ (Selberg), and conditionally but expectedly for F. The separation is in the
  **absolute** count: o(T) (power saving) for ζ against ≍ T for F. It is absolute counts that Littlewood's
  lemma controls. Bombieri–Hejhal therefore says the fakes look like ζ at the 1/log T scale, so no density
  argument can separate them there. §3.3 says where the separation does reach.

### 1.3 Beurling systems (new, relevant to §2 and §5)

- **Broucke 2024, Thm 1.2** (CITED-READ, `refs/2409.10051.txt` l.110–125). For a Beurling system with
  N_P(x) = Ax + O(x^θ), uniformly for α ≥ (1+θ)/2,

  N(ζ_P; α, T) ≪ T^{4(1−α)/(3−2α−θ)} (log T)⁹.

  For θ = 0 this recovers Titchmarsh's N(σ,T) ≪ T^{4(1−σ)/(3−2σ)+ε} *without any functional equation*.
  The range α ≥ (1+θ)/2 is optimal (θ = 0: ζ itself; θ > 1/2: proved in his §6).
- **Broucke 2024, Thm 1.3 + Remark 4.4** (CITED-READ, l.128–160, 712–728). The same estimate holds for a
  general Dirichlet series F = 1 + Σ a_j n_j^{−s} over generalised integers with:
  - (F) local frequency regularity N(x + x^θ) − N(x − x^θ) ≪ x^{θ+ε};
  - (A) a_j ≪ n_j^ε;
  - (R) **G = 1/F = 1 + Σ b_j n_j^{−s} with b_j ≪ n_j^ε**;
  - polynomial growth and a second moment ≪ T^ε on Re s = (1+θ)/2 (Remark 4.4 replaces the positivity
    assumptions with these).

  Broucke states that the mean-value theorem "relies on the separation of the frequencies log n", and he
  uses a cluster-counting factor χ(x,λ) for general frequencies (his Thm 2.1, from Debruyne–Broucke).
- **Diamond–Montgomery–Vorhauer 2006** (Math. Ann. 334). For every θ ∈ (1/2,1) there is a Beurling system
  with N(x) = Ax + O(x^θ) whose ζ has infinitely many zeros on σ = 1 − a/log(|t|+2), and
  N(ζ_DMV; α, T) = Ω(T^{2λ(1−α)}) with λ < 1/(2(1−θ)). CITED-READ via Broucke §6.2 (l.1459–1478) and Révész
  (`refs/2209.01689`, introduction: "under Axiom A RH may still fail"). The primary was not read.
  - Qualifier: DMV systems exist only for θ > 1/2, so "RH-violating" means violating the RH-analogue at the
    natural abscissa (1+θ)/2 > 3/4.
  - DMV satisfies Broucke Thm 1.2 directly: a_j ≡ 1, b_j = μ_P, and (1.2) gives (F).
  - DMV lacks a functional equation and integrality.

---

## 2. The ζ-specific ingredient

### 2.1 What is ζ-blind: O(T)

**Claim (PROVED, sketch).** Let F be a Dirichlet series with:
- F(s) → a(1) ≠ 0 as Re s → ∞;
- finite order in the strip;
- (1/T)∫_T^{2T} |F(σ0+it)|² dt = O(1) for some σ0 > 1/2.

Then N_F(σ; T, 2T) = O_σ(T) for σ > σ0.

*Proof.* Apply Littlewood's lemma on [σ0, a] × [T, 2T] with a large (the form is in Simonič §4.2):

2π ∫_{σ0}^{a} n_F(τ) dτ = ∫_T^{2T} log|F(σ0+it)| dt − ∫_T^{2T} log|F(a+it)| dt + O(log T).

The a-integral is O(1), because log F(a+it) is an absolutely convergent Dirichlet series with constant
term log a(1). Jensen gives ∫ log|F| ≤ (T/2) log((1/T)∫|F|²) = O(T). Finally n_F(τ) is decreasing. ∎

This applies to EP5, EPQ2 and DH. Their coefficients are bounded on average and they have polynomial
growth, so the mean square at σ0 > 1/2 is finite by the mean-value theorem. So Bohr–Landau's statement is
satisfied by the fakes, and it is sharp for them, since they have ≍ T zeros. This is consistent with Lee's
remark that Voronin's lower bounds are "of the same order as the more easily proved upper bounds".
CITED-READ. **O(T) carries no Euler-product specificity.**

### 2.2 What is ζ-specific: mollifiability, and the reciprocal Ramanujan bound

The gain from O(T) to o(T) comes from **mollification**: multiply F by a Dirichlet polynomial M that makes
FM close to 1 in mean square. Littlewood's lemma applied to FM gives

2π ∫_{σ0}^{a} n_F(τ; T, 2T) dτ ≤ (T/2) · log( (1/T)∫_T^{2T} |FM(σ0+it)|² dt ) + O(log T),

and (1/T)∫|FM|² ≥ |a(1)M(1)|² = 1 always, because the constant term is orthogonal to the rest.

**Definition.** F (normalised so that a(1) = 1) is **L²-mollifiable at σ0** if

inf_{M Dirichlet polynomial, M(1)=1} B(FM − 1; σ0)² = 0,

where B(g; σ0)² = lim (1/T)∫_T^{2T} |g(σ0+it)|² dt is the Besicovitch mean square.

**Lemma A (PROVED, sketch).** If F is L²-mollifiable at σ0, then N_F(σ; T, 2T) = o(T) for every σ > σ0.
*Proof.* Take M with B(FM−1)² < ε. Then (1/T)∫|FM|² = 1 + B(FM−1)² + o(1) ≤ 1 + 2ε, because the
cross-term mean is the constant coefficient of FM − 1, which is 0. So ∫_{σ0}^{a} n_F ≤ (T/4π) log(1+2ε) +
O(log T), and ε is arbitrary. ∎

**Lemma B (PROVED).** ζ is L²-mollifiable at every σ0 > 1/2.
*Proof.* Use the finite Euler product M_x = ∏_{p≤x}(1 − p^{−s}). Then ζM_x − 1 = Σ_{n>1, n x-rough} n^{−s}
has Besicovitch norm² equal to Σ_{n>1, x-rough} n^{−2σ0}, the tail of a convergent series. This tends to 0
as x → ∞. The norm is the coefficient sum by the mean-value theorem: approximate
ζ = Σ_{n≤T} n^{−s} + O(T^{−σ}), then apply Montgomery–Vaughan, ∫|Σ a_n n^{−it}|² = Σ|a_n|²(T + O(n)),
whose off-diagonal error is Σ|a_n|² n^{1−2σ0} = o(T) for σ0 > 1/2. ∎

**COMPUTED check** (`a2_q_mollifier.py` (a), `out/a2_q_mollifier.txt`), σ0 = 0.75, t ∈ [400, 800]:

| x | 2 | 3 | 5 | 7 | 11 | 13 |
|---|---|---|---|---|---|---|
| direct t-mean of \|ζM_x − 1\|² | 0.632 | 0.336 | 0.226 | 0.163 | 0.131 | 0.108 |
| rough-number ℓ² | 0.689 | 0.364 | 0.242 | 0.175 | 0.143 | 0.118 |

They agree to about 8%, with the finite-T off-diagonal error expected.

Selberg's 1946 power saving is the quantitative form of the same thing. His mollifier is
λ_X(n) = (μ(n) n^{2σ}/φ_{2σ}(n)) · (Σ_{m≤X/n, (m,n)=1} μ²(m)/φ_{2σ}(m)) / (Σ_{m≤X} μ²(m)/φ_{2σ}(m)), with
X = T^{1/6−ε}. The mean square reduces through the gcd identity
Σ_{n,m≤X} λ(n)λ(m)(n,m)^{2σ}/(nm)^{2σ} = (Σ_{k≤X} μ²(k)/φ_{2σ}(k))^{−1} to

(1/T)∫|ζS_X|² ≤ 1 + O(X^{1−2σ}),

hence the bound T^{1−(σ−1/2)/4}. CITED-READ: Simonič §4.1, Lemmas 8–9, Prop. 2. Every step uses:
- (R) |λ_X(n)| ≤ n^{2σ}/φ_{2σ}(n) ≤ ζ(2σ), i.e. **bounded coefficients of the truncated 1/ζ**
  (μ, and multiplicativity of φ);
- (F) the mean-value theorem with **distinct, separated frequencies log n** (Simonič Thm 7, a weighted
  second moment that gives the gcd structure (n,m)^{2σ}).

**Why it fails for EP5, EPQ2 and DH (PROVED, given the cited lower bounds).**
- *Contrapositive of Lemma A.* EP5 and EPQ2 (Lee Thm 1.3) and DH (Kaczorowski–Kulas / Nakamura–Pańkowski
  plus Thm 11, second-hand) have
  ≫ T zeros in every strip just right of σ0. So **they are not L²-mollifiable at any σ0 ∈ (1/2, σ(Q))**
  (DH: σ0 ∈ (1/2, 1)). No Dirichlet polynomial whatever, Euler-type or not, makes FM close to 1 in mean
  square.
- *Which hypothesis fails.* In Broucke's Thm 1.3 it is (R). If b_j ≪ n^ε, then 1/F converges absolutely
  on Re s > 1, so F has no zeros there. But EP5 and EPQ2 have zeros in Re s > 1 (Davenport–Heilbronn 1936;
  Bombieri–Mueller 2008), and so does DH (CITED, paper G3). So (R) fails. The other hypotheses hold: (A),
  (F) (ordinary integers), polynomial growth, and the second moment on Re s = 1/2 (F is a combination of
  L-functions with the Lindelöf-on-average second moment). EPQ2 has a(1) = 0, so it lies outside the
  normalisation of Thm 1.3 and is covered by Lee directly.
- *Sharp form of ¬(R) (PROVED modulo standard Bohr theory; from the review).*
  - G = 1/F is analytic exactly on Re s > σ*, where σ* is the sup of the real parts of the zeros.
  - G is bounded on Re s ≥ σ* + δ.
  - Bohr's theorem and Bohnenblust–Hille give σ_c(G) = σ_u(G) = σ* and σ_a(G) ∈ [σ*, σ* + 1/2].

  Hence the **partial sums of b should grow like x^{σ*}**, and limsup log|b_n|/log n lies in the sharp
  range **[σ* − 1, σ* + 1/2]**. The review computed σ*(EP5) ≈ 1.1339 and σ*(DH) ≈ 1.1204 (COMPUTED by the
  review, `[auditor's tree]/review_wall1_A/r1_sigma_star.py`).
- *COMPUTED, finite-N data only* (`a3_reciprocal_coeffs.py`, `out/a3_reciprocal_coeffs.txt`). The
  inverse coefficients of ζ are bounded (μ). Those of Q1/4 are divisor-sized (max|b| = 16 at both
  N = 5·10⁴ and 2·10⁵). Those of EP5/2 and DH grow, with max|b| = 4330 and 383 on (10⁵, 2·10⁵]. The local
  exponents are **pre-asymptotic**: they are still rising at N = 10⁶ (review, `r2_inverse_coeffs.py`). They
  are not estimates of any limit and are not quoted as growth exponents. The proof of ¬(R) is the abscissa
  argument above.
- *COMPUTED, weak.* The optimal length-X mollifier, ℓ² proxy (`a2_q_mollifier.py` (b)), at X = 150:

  | σ0 | ζ | Q1 | EP5 | DH |
  |---|---|---|---|---|
  | 0.75 | 0.049 | 0.108 | 0.469 | 0.096 |
  | 0.9 | 0.0088 | 0.020 | 0.117 | 0.020 |

  EP5 decays visibly more slowly than ζ and Q1. **DH is not distinguishable from Q1 at X ≤ 150.** That is
  expected: Jensen bounds the positive limit for DH below only by about exp(4π·(off-line zero density)·
  (mean β − σ0)) − 1, which is small because DH's off-line zeros are sparse. (The EPQ2 row of the output is
  a normalisation artefact; see the script's caveat.) These finite-X numbers are illustrations, not
  evidence. The evidence for non-mollifiability is the cited zero counts.
- *A direct t-integral check of the proxy for EP5* (`a2` (c)). For the optimal X = 20 mollifier at
  σ0 = 0.75, the direct t-mean of |EP5·M − 2|²/4 over t ∈ [300, 600] (6000 points) is 0.799. The ℓ² proxy
  is 0.820. They agree to 3%, so the Besicovitch/ℓ² identity holds for EP5 as well (COMPUTED). (F) is not
  where EP5 fails.

**Summary of §2.**
- The Euler product supplies (R): a mollifier with bounded coefficients (μ), equivalently a finite Euler
  product whose rough-number tail is square-summable on σ > 1/2.
- The integers supply (F): the mean-value theorem that turns the t-mean into the diagonal coefficient sum.
- EP5, EPQ2 and DH have (F) and lack (R). Their 1/F has no Ramanujan-bounded Dirichlet coefficients, so no
  Dirichlet polynomial mollifies them.
- An Euler product is sufficient for (R) under a Ramanujan hypothesis on the local factors, but not
  necessary. Counterexample (PROVED; from the review): F = ζ(s)(1 + c·6^{−s}) with |c| < 1. Its
  coefficients are not multiplicative, and 1/F = (1/ζ)·Σ_k (−c)^k 6^{−ks} has bounded coefficients.
  Whether density in turn forces an Euler product is the Kaczorowski–Kulas 2007 question, settled in
  degree one (CITED-ABS, unread).

---

## 3. Function-field calibration

FF setting: Z(T) = P(T)/((1−T)(1−qT)) with T = q^{−s}. The line Re s = σ0 is the circle |T| = r = q^{−σ0},
and the t-mean over a period is the normalised L² norm on the circle. All zeros are periodic in t with
period 2π/log q. So any zero with Re s = β > σ0 contributes ≍ T zeros to N(σ0, T), and the *total* count
is also ≍ T. In FF, "o(T) off-line zeros" is already "no off-line zeros".

### 3.1 The statement transfers exactly: mollifiability ⇔ RH in FF (PROVED, COMPUTED)

In Littlewood/Jensen the pole at T = 1/q is periodic in t and contributes ≍ T. Over Q the pole at s = 1
contributes only O(log T). So in FF the mollifier must contain (1 − qT), and mollifiability at σ0 becomes
cyclicity of G = P/(1−T) in H²(|T| < r). With M(0) = 1, Beurling's theorem with the normalisation
constraint gives

inf ‖ZM − 1‖² = ∏_{zeros z of P, |z|<r} (r/|z|)² − 1 = ∏_{Re ρ > σ0} q^{2(Re ρ − σ0)} − 1.

This is Jensen's formula with equality: the mollifier distance measures the off-line zeros exactly.

COMPUTED (`a1_ff_mollifier.py` (A), `out/a1_ff_mollifier.txt`), q = 5. Columns give the min over M of
degree ≤ K; the last column is the Beurling value.

Genus-1 curve a = 2 (RH true): limit 0 at every σ0 > 1/2.

| σ0 | K = 4 | K = 16 | K = 64 | Beurling |
|---|---|---|---|---|
| 0.55 | 0.209 | 1.9e-2 | 1.2e-3 | 0 |
| 0.60 | 0.106 | 2.0e-3 | 2.3e-5 | 0 |
| 0.75 | 1.1e-2 | 9.1e-7 | 1.4e-9 | 0 |

FK5 (zeros at Re s = 0.799 and 0.201):

| σ0 | K = 4 | K = 16 | K = 64 | Beurling |
|---|---|---|---|---|
| 0.55 | 1.288 | 1.229 | 1.229 | 1.229 |
| 0.60 | 0.969 | 0.898 | 0.898 | 0.897 |
| 0.70 | 0.499 | 0.377 | 0.375 | 0.375 |
| 0.75 | 0.338 | 0.185 | 0.175 | 0.171 |
| 0.85 | 0.134 | 1.1e-2 | 4.6e-3 | 0 |

So the FF analogue of "mollifiable at every σ0 > 1/2":
- accepts every true curve;
- rejects FK1, FK2, FK4, FK5 and DH1–DH3, since each has a zero with Re s > 1/2 (PROVED by the formula; only
  FK5 and the curve were COMPUTED);
- accepts FK3, which is on the circle and so must be killed by effectivity, as kill test 2 requires.

**But in FF the statement is RH itself.** It is a collapse in the sense of kill test 1. It gives no sign
that is not equivalent to the conclusion.

### 3.2 The proof does not transfer: the frequency collision (PROVED, COMPUTED)

The Q-proof of Lemma B uses the identity "Besicovitch norm² = Σ over integers of |coefficient|²·n^{−2σ0}",
i.e. orthogonality of n^{−it} for *distinct* n. In FF all q^n-ish effective divisors of degree n have the
same norm. The t-mean sees only the **grouped** coefficients C_n = Σ_{deg D = n} c(D), and the per-divisor
diagonal Σ_D |c(D)|² q^{−2σ0 deg D} is not the norm.

COMPUTED (`a1` (B)). Take the FF Euler mollifier M_x = ∏_{deg v ≤ x}(1 − T^{deg v}), so that
ZM_x − 1 = Σ over x-rough effective divisors. At σ0 = 0.6:

| | x = 1 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| curve: per-divisor ℓ² | 0.85 | 0.38 | 0.11 | 0.044 | 0.018 |
| curve: true circle norm | 1.17 | 3.35 | 1.4e2 | 2.2e9 | 5.6e32 |
| FK5: per-divisor ℓ² | 0.38 | 0.24 | 0.097 | 0.041 | 0.018 |
| FK5: true circle norm | 0.20 | 0.58 | 32 | 9.8e7 | 1.5e30 |

At σ0 = 1.1 (convergent region) the true norm also → 0 (1.7e-3, 1.6e-3 at x = 8).
- The per-divisor ℓ² → 0, exactly as over Q.
- The true norm **explodes for σ0 < 1, for the curve and for FK5 alike.**
- The mechanism: R_n = 0 for 1 ≤ n ≤ x, while the pole at T = 1/q forces the analytic continuation to carry
  the principal part A/(1 − qT), with A ∝ the Mertens product ≈ 1/x. On the circle this gives
  ‖·‖² ≳ |A|² Σ_{n≤x} q^{2n(1−σ0)}, which grows exponentially in x (PROVED in sketch).

This is the precise FF failure point: **frequency collision.** In Broucke's language, hypothesis (F) fails
maximally. The cluster N(q^n + λ) − N(q^n − λ) is ≍ q^n for every λ ≥ 0, i.e. N(x + x^θ) − N(x − x^θ) ≍ x,
not ≪ x^{θ+ε}, for every θ < 1. (R), on the other hand, holds for curves and for FK5: FK5 has a genuine
abstract Euler product with positive integer a_d, so its Möbius function on its free monoid is bounded by 1.

### 3.3 Is the density mechanism FF-blind as a test?

**Yes, in the strongest sense, and asymmetrically.**
- The *statement* (mollifiability at every σ0 > 1/2) transfers to FF, where it is equivalent to RH for the
  curve. It passes kill test 2 only as RH passes it.
- The *proof* has no FF analogue: its load-bearing step (F) fails for every FF object, true or fake.
- So **kill test 2 is vacuous for the density mechanism**: the statement can be run, but it is RH for the
  curve, and there is no FF proof to test.

What this implies:
1. The density mechanism's ζ-specificity is **archimedean / ordering-theoretic**. It uses:
   - injectivity of the norm map on Z_{>0} together with 1/n spacing of the log-frequencies (F);
   - Q-linear independence of the log p, which gives the Besicovitch orthogonality the mean-value theorem
     needs.

   Neither has an FF counterpart, where all frequencies are multiples of log q.
2. Kill test 2 is the wrong calibration for density-type mechanisms. A mechanism can be genuinely
   ζ-specific at the line (in measure) and still have no FF shadow. Scope: the paper's guards are stated
   for Weil–Grothendieck-type constructions, and density is outside that mould. That is consistent with
   the paper's scope clause that "an analytic proof need not supply intersection numbers".
3. **The Weil dictionary anti-aligns the two brackets (PROVED for the FF facts; the interpretation is
   SPECULATIVE).** In FF:
   - density (o(T) off-line) ⇔ RH, which is the hard half, proved by geometry (Hodge index on C×C);
   - amplification is free: one off-line zero implies ≍ T by exact periodicity in t, which comes from all
     frequencies lying in Z·log q, i.e. from the base Spec F_q.

   Over Q it is the other way round:
   - density is proved, free from (F) + (R);
   - amplification is the hard half, since there is no exact period.

   The absolute point Spec k that the paper's heuristic asks for (M1, O42) is in this light *the source
   of exact periodicity*. Exact periodicity is the very thing that destroys (F). SPECULATIVE.

---

## 4. The density mechanism against kill tests 1–13

Candidate D: "N(σ,T) = o(T) (with power saving) at every σ > 1/2, from mollifiability, i.e. from (R) + (F)".

| test | result | reason |
|---|---|---|
| 1 derivation | **pass** | Proved (Bohr–Landau–Carlson–Selberg), not RH-equivalent, inserts no Weil form. Its only positivity is Jensen (log mean ≥ mean log) and \|FM\|² ≥ 0. The FF analogue of the statement *is* a collapse (§3.1); the Q statement is strictly weaker than RH. |
| 2 positions (FF) | **vacuous** | FF statement ⇔ RH: accepts curves, rejects FK1/2/4/5 and DH1–3, accepts FK3 (left to effectivity). The FF proof fails for all objects at (F) (§3.2). No FF content to calibrate. |
| 3 effectivity ≠ sign | **pass** | The ingredient is (R), which FK5 *has* (bounded Möbius on its monoid). FK5 is excluded only through (F) and the FF statement, so density does not locate its content in effectivity. |
| 4 DH | **pass** | DH has ≫ T zeros in every strip of (1/2,1) (Kaczorowski–Kulas 2007 / NP 2012 + Thm 11; CITED-ABS, second-hand). The proof fails at a definite step: (R). 1/DH has abscissa σ* ≈ 1.120 > 1, so its partial sums grow like x^{σ*} (PROVED modulo Bohr theory; σ* computed by the review). |
| 5 band | **N/A, fails as sign** | D is not a quadratic form on test functions. It says nothing about how the prime terms cancel the ≈ 2Lr0/π archimedean negative directions on a window. |
| 6 twists | **fails (saturation)** | D holds for ζ, for all Dirichlet twists (density for L(s,χ)), and for random completely multiplicative twists (their Euler products converge a.s. on σ > 1/2, FROM MEMORY, Helson-type), with the same exponents. It is robust under small perturbations, not saturated at first order. |
| 7 derived Δ², end constant | **N/A, fails** | No geometry and no Δ². The only archimedean input is the second moment / approximate formula. |
| 8 semilocal Gram residual | **N/A, fails as sign** | Gives no zero positions and no sign. |
| 9 structural no-gos | **pass (vacuous)** | Analytic; none of the listed no-gos applies. |
| 10 Riemann–Roch clause | **N/A** | |
| 11 exactness | **fails as sign (correctly)** | D has slack, a power saving T^{−(σ−1/2)/4}, and holds for DMV Beurling Euler products, which violate the RH-analogue at their natural abscissa (1+θ)/2, θ > 1/2 (§1.3). A uniformly robust inequality cannot be the exact sign. This is why it reaches the line only in measure. |
| 12 EP5/EPQ2 | **pass** | Lee 2012 Thm 1.3 names both: c > 0 on 1/2 < σ1 < σ(Q_i). D fails for them at (R). Near the line, Lee 2018 Thm 1.4 (J = 2, θ < 1/13; unconditional per Lee, but it rests on Thm 1.2, whose proof is given only by reference) gives ≍ T(log T)^θ/√(θ log log T) zeros beyond 1/2 + (log T)^{−θ}. |
| 13 reaching the line | **pass as worded, in measure** | D constrains every fixed σ > 1/2, and a window shrinking onto the line (§4.1). Kill test 13 as worded only kills mechanisms that constrain "a region near Re s = 1 or a quasi-RH half-plane", so D passes, though it gives no pointwise statement. The test needs amending (§6). |

### 4.1 How close to the line the separation reaches (PROVED from the cited statements)

Take σ_T = 1/2 + (log T)^{−θ}.
- **ζ** (Selberg, uniform in σ): N(σ_T, 2T) ≪ T log T · exp(−(log T)^{1−θ}/4), which is o(T) for every
  θ < 1.
- **EP5, EPQ2** (Lee 2018 Thm 1.4 for 0 < θ < 1/13; this rests on Thm 1.2, which is stated without
  proof): N(σ_T; T, 2T) ≍ T(log T)^θ/√(log log T).

So the ζ-versus-fake separation is **stated by Lee, but not established here, in the shrinking region
β − 1/2 ≥ (log T)^{−1/14}**. What is established (Lee 2012) is separation at every fixed σ > 1/2. For almost all coefficient angles (Hejhal, J = 2) it extends to
σ1 = 1/2 + G/log T with G ≥ (log log T)^κ. The bounds are ζ ≪ e^{−G/4} T log T against
F ≍ T log T/(G√(log log T)); these cross at G ≈ 2 log log log T.

At the scale G = O(1), i.e. β − 1/2 ≍ 1/log T, Selberg's bound (a proportion e^{−G/4}) is weaker than what
the combinations actually have (a proportion ≍ 1/(G√(log log T)) → 0). **Nothing proved separates them
there.** So density reaches the line in the sense of every fixed σ > 1/2 and of windows of width down to
about (log log T)^κ/log T, but not at the 1/log T scale.

---

## 5. The decomposition RH = [density] + [amplification]

Here **Amp** is the statement: if ζ(ρ) = 0 with β > 1/2, then there are σ' > 1/2 and c > 0 with
N(σ',T) ≥ cT for all large T.

**Logic (PROVED).**
- RH ⇒ Amp, vacuously.
- Density (Carlson/Selberg: N(σ',T) = o(T)) + Amp ⇒ RH, by contradiction.

Since density is a theorem, **RH ⇔ Amp**. The decomposition is correct.

**It is exactly Bagchi's.** FROM MEMORY, not re-read: Bagchi 1981 proved that RH holds iff ζ is strongly
recurrent, i.e. ζ(s+iτ) ≈ ζ(s) uniformly on compacts of the strip for a positive lower density of τ. The
(⇐) proof: strong recurrence plus one off-line zero gives, by Rouché, zeros near ρ + iτ for a positive
density of τ, so ≫ T zeros near β. That contradicts N(σ,T) = o(T). Strong recurrence is an amplification
mechanism, and **its proof needs the ζ-specific density theorem (Carlson-level o(T), not Bohr–Landau
O(T))** to close.

**Is it non-trivial?** Only partly.

(a) **Amp is a reformulation, not leverage.** Given the theorem, Amp is RH-equivalent. It holds vacuously
under RH, so a proof of Amp "by assuming no off-line zeros" is the RR-windows collapse again: kill test 1
applies to any route that obtains Amp from RH-type information.

(b) **The specificity sits entirely in the density bracket. Amp is fake-blind and even fake-true.**
Calibration (sources in §1):

| object | density o(T) at all σ > 1/2 | Amp | RH |
|---|---|---|---|
| ζ | **proved** | open (⇔ RH) | open |
| EP5, EPQ2, DH | **fails** (Lee; NP + Thm 11) | **holds**: strong universality gives ≫ T zeros in every strip | fails |
| DMV Beurling systems, θ ∈ (1/2,1) only | holds for α ≥ (1+θ)/2 (Broucke Thm 1.2) | **fails**: off-line zeros exist (on σ = 1 − a/log t), yet o(T) of them in every strip | fails ("line" (1+θ)/2) |
| FF curve | holds (⇔ RH) | free (periodicity) | holds |
| FK5 | fails | free (periodicity) | fails |

So:
- **Amp cannot follow from "Euler product + regular integers".** (Qualifier: DMV violates the RH-analogue
  only at its natural abscissa (1+θ)/2 > 3/4. A pointwise mechanism must use the Euler product *and*
  something DMV lacks, such as the functional equation or integrality of the norms.) DMV systems have both, plus density, and
  violate Amp. Track B should take DMV as a calibration fake for amplification. The cleaner fake would be a
  Beurling system with θ < 1/2 and an off-line zero beyond (1+θ)/2; we do not know whether one is known
  (Broucke only proves range optimality for θ > 1/2). CONJECTURED to exist; UNVERIFIED.
- **Amp for EP5/DH comes from universality**, i.e. from the *absence* of an Euler-product constraint. Joint
  universality of two independent L-functions makes zeros of the sum unavoidable. For ζ, universality holds
  only for nonvanishing targets, and closing that gap for the target ζ itself (strong recurrence) is RH.
- **The non-trivial content of the decomposition** is therefore a *localisation*, not a reduction. Every
  mechanism that is specific to a single Euler product and reaches the line must be at least as strong as
  density, which is known. What is missing is a mechanism that is pointwise and that fails for DMV-type
  Euler products while holding for ζ. Track B owns that question.

---

## 6. Amendment text (replaced by the review's §5 text; paper.tex not edited)

**B12: the review's corrected text, verbatim** (bb, `[auditor's tree]/review_wall1_A/REVIEW_wall1_A_2026-10-14.md` §5).
This replaces track A's pre-review draft, which is kept in `out/density_prereview_2026-10-14.md`.

> One classical family carries single-Euler-product specificity all the way to Re s = 1/2, but only in measure.
> Bohr–Landau's bound N(σ,T) = O(T) is satisfied, and is sharp, for Davenport–Heilbronn, EP5 and EPQ2. The
> ζ-specific step is their mollifier Σ μ(n)n^{−s}: it gives N(σ,T) = o(T), with power savings
> N(σ,T) ≪ T^{1−(σ−1/2)/4} log T (Carlson; Selberg), at every σ > 1/2. EP5 and EPQ2 have cT + o(T) zeros, c > 0,
> in every strip 1/2 < σ1 < Re s < σ2 with σ1 < σ(Q) (Lee 2014, Thm 1.3, which treats x²+5y² and 2x²+2xy+3y² by
> name). DH has ≫ T zeros in every strip inside (1/2,1) (Kaczorowski–Kulas 2007; Nakamura–Pańkowski 2012). For
> class number 2 the separation persists to Re s ≥ 1/2 + (log T)^{−θ}, θ < 1/13 (Lee, JMAA 2020; that range
> rests on a step Lee proves only by reference). The operative hypotheses are analytic, not arithmetic
> (Broucke 2024): Ramanujan-size coefficients of 1/F, which EP5, EPQ2 and DH provably lack because they vanish
> in Re s > 1, and well-spaced frequencies for the mean-value theorem. The latter fails for every
> function-field object, so kill test 2 is vacuous here. Kaczorowski–Kulas ask whether a non-trivial density
> estimate forces an Euler product and answer it in degree one. The mechanism gives no pointwise statement and
> no sign. It is robust, not exact: it holds for the Beurling Euler products of Diamond–Montgomery–Vorhauer,
> which violate the RH-analogue at their natural abscissa. What stops short of the line is therefore not
> Euler-product specificity but the passage from density zero to empty. Given the density theorem, that passage
> is equivalent to RH. The requirement on the missing piece becomes: *carry single-Euler-product specificity
> to Re s = 1/2 pointwise, using an input that RH-violating Beurling Euler products lack (a functional
> equation, integrality), not merely in measure.*

**Kill test 13.** The review's §5 accepts track A's wording after its fixes 3 and 4: the DMV
natural-abscissa qualifier, and "has no function-field test" replaced by "has a vacuous function-field
test (statement ⇔ RH; proof degenerates)". The amended wording:

> State where the candidate's ζ-specificity lives relative to s = 1, and whether it constrains zeros
> pointwise or only in measure. If it holds only where the Euler product converges, or crosses the pole but
> constrains only a region near Re s = 1 or a quasi-RH half-plane, it does not reach the line. If it reaches
> the line only in measure, as zero-density estimates do, it is at most as strong as the known density
> theorems; it must then also supply the step from density zero to empty, and that step must fail for
> Diamond–Montgomery–Vorhauer-type Beurling Euler products, which have the Euler product, regular integers
> and density estimates but off-line zeros (violating the RH-analogue at their natural abscissa (1+θ)/2,
> θ > 1/2). A mechanism that reaches the line in measure has a
> vacuous function-field test (statement ⇔ RH; proof degenerates). *Killed:* infinite divisibility and positive-definiteness built from the Euler product;
> Gonek's approximants; Maass–Selberg positivity (heuristically, B11b); zero-density estimates (reach the
> line in measure only; not a sign).

## 7. Open items, caveats and checks for bb

1. Primary sources **not read**:
   - Bohr–Landau 1914; Carlson 1920; Selberg 1946 (read through Simonič); Voronin 1976.
   - Nakamura–Pańkowski 2012; Kaczorowski–Kulas 2007; Bombieri–Ghosh 2011; Bombieri–Hejhal 1995;
     Hejhal 2000/2004; DMV 2006; Bagchi 1981.

   In particular, DH's coverage rests on Matsumoto's survey statements of Kaczorowski–Kulas 2007 (the
   primary result) and Nakamura–Pańkowski Thm 31. The review confirmed that the survey's hypotheses apply
   verbatim, but neither primary was read.
2. Lemma A/B and the O(T) claim are standard, but they are written here as sketches. The arg-term
   O(log T) in Littlewood's lemma needs the usual finite-order bounds, assumed for EP5/EPQ2/DH.
3. The a2 (b) finite-X numerics do not discriminate DH from Q1. Non-mollifiability rests on the cited zero
   counts, not on those numerics.
4. EP5 direct-integral check of the ℓ² proxy (`a2` (c)): 0.799 direct against 0.820 proxy (done; §2.2).
   The ζ check (`a2` (a)) agrees to about 8% at T = 400.
5. Open question for B: is there a Beurling system with θ < 1/2 and a zero beyond (1+θ)/2? That would be
   the sharpest fake for amplification.
6. Not checked: whether the B11b-type "Eisenstein near Re s = 1" survey category, or Sarnak's
   nonvanishing, interacts with density. Not needed for this track.

---

## Review applied (2026-10-14)

Independent AI review by session bb: `[auditor's tree]/review_wall1_A/REVIEW_wall1_A_2026-10-14.md`.
Verdict PARTIAL-CONFIRMED stands; no correction forced a change to it. The pre-review copy is
`out/density_prereview_2026-10-14.md`. Changes:

1. **DH citation.** The primary is now Kaczorowski–Kulas 2007, with Nakamura–Pańkowski 2012 as the
   generalisation. Both are marked unread, so the claim is CITED-ABS / second-hand via Matsumoto (§0 item 1,
   §1.2, §2.2, §4 KT4 row, §7 item 1).
2. **Lee 2018.** Relabelled "unconditional per Lee, with the proof of one step given only by reference".
   Thm 1.2 is stated without proof; published as JMAA 487 (2020), and whether that version has the proof is
   unchecked. The (log T)^{−1/14} region is no longer presented as established (§0 item 1, §1.2, §4 KT12
   row, §4.1). Lamzouri–Lee noted (primitive-L hypothesis; applicability to EP5 unclear).
3. **Bohr–Landau attribution.** The statement O(T) is ζ-blind, but their proof introduced the μ-mollifier
   (Kadiri–Lumley–Ng). Rephrased in §0 item 2 and §1.1.
4. **(R) for EP5/DH.** Added the sharp abscissa form: partial sums ~ x^{σ*}, limsup log|b_n|/log n in
   [σ*−1, σ*+1/2], with the review's σ* ≈ 1.1339 (EP5) and 1.1204 (DH). Removed the 0.69 / 0.49 growth
   exponents: they are pre-asymptotic and still rising at N = 10⁶ (0.730 / 0.525 per the review). Only the
   max|b| finite-N data are kept, labelled as such (§2.2, §4 KT4 row).
5. **FF / kill test 2.** "Not runnable" / "cannot be run" became "vacuous" (§0 item 5, §3.3, §4 table).
6. **DMV.** Added the qualifier that DMV exists only for θ > 1/2, so "RH-violating" means at (1+θ)/2. Added
   the framing that DMV lacks a functional equation and integrality, the fakes lack an Euler product, and
   ζ has both (§0 item 4, §1.3, §4 KT11 row, §5).
7. **Euler product sufficient but not necessary for (R).** Added the counterexample ζ(s)(1 + c·6^{−s}),
   |c| < 1, replacing the earlier FROM MEMORY remark (§0 item 3, §2.2 summary).
8. **Kaczorowski–Kulas converse.** Added as CITED-ABS (unread): they ask whether a density estimate forces
   an Euler product, and settle it in degree one (§0 item 3, §1.2, §2.2).
9. **Amendment text.** §6's B12 draft is replaced by the review's §5 text, verbatim and attributed. The
   KT13 wording keeps track A's text with the review's fixes 3 and 4 applied.
10. **Broucke Remark 4.4.** Noted that the moment condition is on F′ as well as on F (§0 item 3).


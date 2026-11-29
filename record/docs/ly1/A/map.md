# LY-1 / A: literature map for "Lee-Yang on the prime torus"

2026-10-13, agent `ly-literature`. Labels: PROVED (cited theorem, or proved here), COMPUTED (here, reproducible),
CITED (stated in a source I read), UNVERIFIED (primary text not read), CONJECTURED. conjecture1_proved = False.
Sources are in `A/refs/` (PDF and extracted text). Checks are in `A/scripts/` (`chk.py`, `z3.py` and their `.out` files).

**Summary (6 lines)**
1. The lead's derivation holds, with three corrections. ACV gives a Lee-Yang (LY) polynomial only after a monomial change of variables, not in the prime coordinates. The archimedean coordinate is frozen only in windows |Δt| ≪ √t. "Lee-Yang at coupling 0.28" is a restatement of the bound Λ ≤ 0.28, and Polymath15's 0.22 is better.
2. The programme is old. Kac, Newman (1975) and Ruelle asked for an Ising system behind ζ. Knauf's chain is a proved ferromagnet with Z = ζ(s−1)/ζ(s), but the Riemann zeros enter as Fisher-type singularities in complex temperature, past its phase transition, where no Lee-Yang theorem applies. Nothing on Bost-Connes and Lee-Yang exists.
3. A torus-wide Hermite-Biehler (HB) property is false for ζ's lifts, and this is elementary (PROVED here). For Dirichlet truncations it fails from N = 3, through Bohr zeros on 1/2 < σ < 0.7879, at every height, and in particular when N ≤ √(t/2π). COMPUTED: the Gonek-Montgomery ζ_3 has a zero at 0.76280 + 1020.288i.
4. For holomorphic Euler-product truncations, the torus minimum factorises over primes. Near the line, torus-wide HB holds iff 2Σ_{p≤X} log p/(√p − 1) < log(t/2π), so X ≲ (log t)²/16. It fails in the AFE regime and fails in the X → ∞ limit at every height.
5. The torus-wide condition is invariant under z_p → e^{iθ_p} z_p. It therefore sees only "completely multiplicative and unimodular", which is the position-blind sup version of the gate-5 innerness. Along the actual curve it is Lagarias's Re ξ'/ξ > 0. In the N → ∞ limit it is Bagchi's framework, where RH ⇔ strong recurrence, a known reformulation.
6. Most promising next step: a theorem-sized question, "RH above height exp(S_X) for the holomorphic Euler model", plus measuring the gap between worst-phase and actual-curve behaviour. B's questions are in §11. My Gate 0 prediction: NO-GO as phrased, because torus-wide HB fails for ζ as well as for DH.

---

## 0. Re-verification of the lead's "structure" section

**Step 1, Bohr lift: correct up to a sign.**
- With s = ½ + ix and z_p = p^{−ix}: n^{−s} = n^{−1/2} z^{α(n)}, and |z_p| = e^{(Im x) log p} = p^{Im x}.
- Re s = ½ − Im x. So Im x < 0 ⇔ |z_p| < 1 ⇔ Re s > ½, and the line maps into the torus.
- The direction is z_p = e^{ix(−log p)}, so ℓ = −(log p)_p is all-negative. Replacing x by −x makes it all-positive, so this is harmless.
- PROVED (elementary). The image of the line is dense in every finite sub-torus (Kronecker; the log p are Q-independent).

**Step 2, Lee-Yang, Kurasov-Sarnak (KS) and ACV: correct as stated, but ACV needs care.**
- Read in full: Alon-Cohen-Vinzant, arXiv:2303.03201 (J. Funct. Anal.).
- The forward direction (LY ⇒ real-rooted along positive directions) is in their introduction.
- Thm 1.1: every real-rooted f = Σ c_j e^{λ_j x} equals e^{λ_0 x} p(e^{ixℓ̃}) for some LY polynomial p in n = dim_Q(frequencies) variables.
- p is obtained by a **monomial substitution q(z) = p(z^A) adapted to a cone around ℓ** (Lemma 2.6). So the LY polynomial is generally not the polynomial in the original (prime) coordinates.
- What holds in the original coordinates is **Cor. 3.3**: for Q-independent ℓ, real-rootedness ⇔ the punctured line {tℓ : t ≠ 0} misses the amoeba ⇔ no zeros on any slice torus |z_j| = e^{tℓ_j}.
- So for a Dirichlet polynomial in prime coordinates, "zero-free on the whole slice tori" is **equivalent** to real-rootedness by Kronecker and Levin's lemma. It is not stronger.
- Asking for no zeros in all of D^n ∪ E^n (every direction, not just the ray) is strictly stronger than needed. Alon-Kummer (arXiv:2507.16029, intro read) call the cone version "essentially Lee-Yang".

**Step 3, functional equation and archimedean coordinate: correct, with a regime caveat.**
- Gonek-Montgomery's object is ζ̃_N(s) = F_N(s) + χ(s)F_N(1−s), F_N = Σ_{n≤N} n^{−s}. IMRN 2013(20) 4712-4733, DOI 10.1093/imrn/rns182. Abstract read on OUP; the paper itself UNVERIFIED.
- Since F_N(1−s) lifts to A(1/z), the lifted model is A(z) + w·A(1/z). It is self-inversive under (z, w) → (1/z̄, 1/w̄).
- Stirling (Gonek, arXiv:0704.3448, eq. (37), read) gives χ(σ+it) = (τ/2π)^{1/2−σ−it} e^{i(t+π/4)}(1+O(1/τ)). So |χ| = (t/2π)^{Im x}, exactly the law of |z_p| with p replaced by Q = t/2π. ✓
- Caveat: θ''(t) = 1/(2t), so the archimedean frequency log(t/2π) is constant only on windows |Δt| ≪ √t. In such a window the curve visits a negligible part of the π(N)-torus when N ≍ √t.

**Step 4, correction on universality: correct.**
- The Euler product converges absolutely, hence is non-zero, on {Σ p^{−1/2}|z_p| < ∞}.
- On the slice tori 1/2 < σ < 1 it converges for almost every phase vector and is non-zero there (Bohr-Jessen and Bagchi; UNVERIFIED in primary).
- On the torus itself it diverges.
- Gonek-Hughes-Keating's hybrid formula ζ = P_X Z_X (cited in arXiv:2211.11042, read) is the same point: the zeros sit in Z_X, which is not a function on the torus.

**Step 5, Newman lineage: correct in substance, overstated in one place.**
- Newman 1976 (Proc. AMS 61, 245-251) characterises the even probability measures ρ for which H_{ρ,λ} has only real zeros for every λ ∈ ℝ: two-point masses, or the density (20), a perturbation of φ⁴ = Lee-Yang single-spin measures. He shows Φ is not of this form, so Λ > −∞, and conjectures Λ ≥ 0.
- Read via Newman-Wu, arXiv:1901.06596 (Bull. AMS 57 (2020)), Thm 9-10. The primary text is UNVERIFIED (AMS bot wall).
- e^{λu²} is a ferromagnetic self-coupling J_ii = λ. By Newman 1974 (CPAM 27, 143), Newman-Wu Thm 11, a single-spin measure with the one-variable LY property keeps it under every ferromagnetic pair coupling.
- So "Φe^{λu²} is a Lee-Yang single-spin measure for λ ≥ Λ" is correct, but it is a **restatement** of Λ ≤ λ.
- The best published bound is Polymath15's Λ ≤ 0.22 (cited in arXiv:2002.00342 §1.3, read), so "coupling 0.28" is not the frontier. Platt-Trudgian's 0.2 is UNVERIFIED.
- Knauf's ζ-ratio: VERIFIED below (§2).

**Step 6, regime: correct.** The approximate functional equation (Hardy-Littlewood, quoted as Gonek eq. (34)) uses Σ_{n≤X} + χΣ_{n≤t/2πX}. The symmetric choice is X = √(t/2π).

---

## 1. Newman, de Bruijn, and the "Ising system behind ζ" programme

- **CITED (read):** Kac's commentary in Pólya's *Collected Papers II*, pp. 424-426, as quoted by Iurato (arXiv:1410.6450 §3.2).
  - Pólya's 1926 Hilfssatz II was "one essential ingredient" of the Lee-Yang proof (Yang to Kac).
  - Kac proved the equal-coupling case by Pólya's method.
  - Pólya's paper "takes one to within a hair's breadth of Riemann's hypothesis".
- **CITED (read):** Degli Esposti-Isola-Knauf (arXiv:math-ph/0606020, CMP 2007): "Several mathematicians, beginning with Kac …, Newman [Gaussian correlation inequalities for ferromagnets, Z. Wahrsch. 33 (1975) 75-93] and Ruelle [Bull. AMS 19 (1988) 259], conjectured the existence of an Ising spin system related to the Riemann zeta function."
  - So the programme was posed. Newman 1975's exact wording is UNVERIFIED.
- **Ruelle 1988 (read, IHÉS PDF):** he calls the circle theorem "a beautiful failure … isolated in mathematics. One might think of a connection with zeta functions (and the Weil conjectures) … But the miracle has not happened."
- **Camia-Stein on Newman's work (arXiv:2002.00342 §1.3, read):** "attempts to carry out this program have been unsuccessful". They point to Knauf's 1999 review (Rev. Math. Phys. 11, 1027).
- **Newman 1991, "The GHS inequality and the Riemann hypothesis"** (Constr. Approx. 7, 389-399, DOI 10.1007/BF01888165).
  - Abstract only, via a search snippet: proves V′ is convex on [0, ∞) for a function V tied to Ξ. This is a GHS-type (Ellis-Monroe-Newman) ferromagnetic property of ξ's kernel. Its "possible relevance … to RH is discussed".
  - Definition of V: UNVERIFIED. This is the one *proved* ferromagnetic-type property of Φ that I found.
- **Newman-Wu, CMP 369 (2019) 153 (arXiv:1708.08820, read).**
  - Thm 7: LY (pure imaginary zeros, PIZ) plus a sub-Gaussian bound is preserved under weak limits, with uniform tails.
  - Thm 11 (Goldberg-Ostrovskii): no PIZ law has tails strictly between Gaussian and exp(−c|x|^{1+ε}).
  - Complex Gaussian multiplicative chaos (GMC) fails PIZ.
  - Relevance: Saksman-Webb identify mesoscopic ζ on the line with a complex-GMC-type limit (UNVERIFIED). Newman-Wu show that this two-component, log-correlated class does not inherit Lee-Yang.
- **Kozitsky-Holovatch, arXiv:2607.16958 (abstract read):** the first example where the ferromagnetic coupling *induces* LY although the single spin lacks it. Lieb-Sokal sufficiency is therefore not necessary. This is the only recent sign that "coupling creates LY". It has not been connected to ζ.
- **Rodgers-Tao** (Forum Math. Pi 8 (2020) e6, arXiv:1801.05914): a grep of the full text finds no Lee-Yang or Ising content. Their mechanism is heat-flow zero dynamics, i.e. Dyson Brownian motion relaxation.
- **Polymath15:** not read, and to my knowledge no Lee-Yang content (UNVERIFIED).
- **Cardon** (Proc. AMS 133 (2005) 1349, read).
  - Lee-Yang-style exponential sums h_n(z) = ΣG(±ia_1 ± … ± ia_n)e^{iz(±b_1±…)} with infinitely many frequencies in the limit have real zeros. Proof "similar to the Lee-Yang circle theorem" (his Manuscripta Math. 113 (2004) 307).
  - This gives an infinite-frequency LY-type family by Hurwitz limits. It does not reach Φ.

**Status.** "Φ is a Lee-Yang/ferromagnetic limit" was posed (Kac, Newman, Ruelle), but it is unrealised. No decomposition of Φ as a marginal of a ferromagnet of LY spins is known. The known LY-equivalent statement is Λ ≤ 0, which is RH.

## 2. Knauf's number-theoretical spin chain and the Farey chains

**PROVED (cited, read in the 1997 preprint of Knauf, CMP 196 (1998) 703, DOI 10.1007/s002200050441; abstracts for the rest).**
- Knauf, CMP 153 (1993) 77, DOI 10.1007/BF02099041: "the quotient ζ(s−1)/ζ(s) … is the partition function of a ferromagnetic spin chain for inverse temperature s".
  - Z_k(s) = Σ_{σ∈{0,1}^k} h_k(σ)^{−s}, built from the "Pascal triangle with memory" (Stern-Brocot denominators).
  - Z_k → ζ(s−1)/ζ(s) only for Re s > 2.
  - Ferromagnetism means the Fourier coefficients j_k(t) of −H_k are ≥ 0 for t ≠ 0. These are **many-body** interactions.
- Contucci-Knauf, Forum Math. 9 (1997) 547, DOI 10.1515/form.1997.9.547: exactly one phase transition, at β_cr = 2, where the magnetisation jumps from 1 to 0.
- Fiala-Kleban-Özlük (arXiv:math-ph/0203048), Kleban-Özlük (CMP 203 (1999), cond-mat/9808182), Contucci-Kleban-Knauf (math-ph/9811020): the Farey chains share the free energy and are governed by the Farey-map transfer operator.

**What is said about Lee-Yang and RH (read).**
- Knauf 1998 §1: "The ferromagnetic property is of interest in the context of the Riemann Hypothesis, since the Lee-Yang Theorem … shows that the partition function of a ferromagnetic Ising system has a zero-free half plane."
- His actual RH route is different. Z̃_k(s) = Σ λ(h_k(σ)) e^{−sH_k} (Liouville twist) numerically approximates Z̃(s) = Σ λ(n)φ(n)n^{−s} for Re s > 3/2. A proof of convergence there would imply RH.
- He reduces this to spectral radii of Markov chains, and then to a conjecture that certain 3-regular graphs are Ramanujan. This is unproved.
- Contucci-Kleban-Knauf hope that "its ferromagnetic character together with a version of the Lee-Yang theorem could shed a light on the location of the zeroes". Kleban-Özlük state the same hope.
- None of these papers proves a Lee-Yang or Fisher-zero result for the chain.

**Assessment (mine; elementary, PROVED).** The Lee-Yang theorem controls zeros in the **field** h for pair ferromagnets (Lieb-Sokal; Newman-Wu Thm 1).
- In Knauf's chain the Riemann zeros are **poles** of Z at s = ρ and zeros at s = ρ + 1, in complex **inverse temperature**. That is the Fisher plane.
- They lie in Re s < 2, beyond the phase transition, where Z_k → Z fails and Z exists only by continuation.
- The interactions are many-body, and the Liouville twist couples to Ω(h_k(σ)), not to the magnetisation.
- So no Lee-Yang theorem applies. This is the same obstruction as the lead's step 4: the zeros live past a divergence and are reached only by continuation.

## 3. Bost-Connes and the primon gas

- Bost-Connes: Z(β) = ζ(β), with a symmetry-breaking transition at β = 1 (from memory; UNVERIFIED in primary).
- Julia's primon gas: free bosons with energies log p, Z = ζ(β). The fermionic version gives ζ(β)/ζ(2β). Source: Schumayer-Hutchinson, arXiv:1101.3116 §, read.
- A search for "Bost-Connes" with "Lee-Yang" returned nothing relevant. **I found no Lee-Yang or Fisher-zero result for Bost-Connes.**
- Julia (Physica A 203 (1994) 425) reportedly maps Fisher zeros of a grand-canonical primon gas to zeros of L-functions (search snippet; UNVERIFIED).
- Structural reason (PROVED, elementary): these are free (product) systems. Their partition function is the Euler product, which is non-zero wherever it converges (β > 1). The zeros appear only after continuation past the Hagedorn point. Nothing in Lee-Yang theory constrains a continuation of a free gas.
- Arias de Reyna's precise form (arXiv:2402.10604, abstract read): RH ⇔ μ = −Σ Λ(n)n^{−1/2}(δ_{log n} + δ_{−log n}) + 2cosh(x/2)dx is tempered.

## 4. Fourier quasicrystals, Lee-Yang polynomials, and infinitely many frequencies

**Finite-frequency theory, read.**
- Kurasov-Sarnak (arXiv:2004.05678, J. Math. Phys. 61 (2020) 083501).
  - A stable pair P, Q = ηz^ℓ P^ι gives F(s) = P(b^{−s}), a finite Dirichlet series in "primes" b_j, with functional equation F(−s) = η^{−1}b^{ℓs}G(s).
  - Its zeros lie on the line, and log-differentiation gives an explicit-formula-type crystalline measure.
  - This is literally "ζ with finitely many primes and a pure-exponential gamma factor". The archimedean factor b^{ℓs} has a **constant** frequency, while ζ's χ chirps.
  - KS also remark that Guinand's prime-number example "does not give a Fourier quasicrystal, even assuming the Riemann hypothesis".
- Olevskii-Ulanovskii (CRAS 358 (2020) 1207, DOI 10.5802/crmath.142; abstract): an ℕ-valued Fourier quasicrystal is the same thing as the zero set of a real-rooted exponential polynomial.
- ACV Cor. 1.4: these are exactly μ_{p,ℓ} for LY polynomials p.
- Lev-Olevskii (Invent. Math. 200 (2015) 585, arXiv:1312.6884): uniformly discrete support and spectrum ⇒ a Poisson comb.
- Alon-Vinzant (arXiv:2307.13498): gap distributions; random LY polynomials give CUE gaps.
- Alon-Kummer-Kurasov-Vinzant (arXiv:2407.11184, Invent. Math.): higher-dimensional quasicrystals.

**Infinitely many frequencies (read, Favorov).**
- arXiv:2311.02728, 2408.09563, 2411.07190 and 2504.03365 extend Olevskii-Ulanovskii to **absolutely convergent Dirichlet series with bounded spectrum** and only real zeros, and to almost periodic entire functions of exponential type with zeros in a strip.
- Gonçalves (arXiv:2312.11185) classifies Fourier summation formulas through Hermite-Biehler functions and de Branges spaces.
  - Under RH, the **difference** of Guinand's explicit formulas for two L-functions gives a crystalline pair. This cancels the log t density.
- Vedana (arXiv:2608.10121) extends the classification to strips, so that off-line zeros become an off-axis measure η. The Selberg class fits.
- **No LY-polynomial (ACV-type) representation with infinitely many variables was found.** The closest is Cardon's Hurwitz limits (§1).

**What exactly fails for ζ (PROVED, standard facts).**
- (i) The spectrum {log n} is unbounded, and Ξ is of order 1 and infinite type, so it is not almost periodic of exponential type.
- (ii) The series is not absolutely convergent on or near the line.
- (iii) The zero density is (1/2π) log(t/2π), not bounded. So the zero measure is not a quasicrystal, and Guinand's measure is not tempered in |μ̂| (KS remark).
- (iv) The archimedean factor is a chirp, not an exponential.

Every infinite-frequency extension found needs bounded spectrum and absolute convergence. ζ violates both.

## 5. Multivariate stability: Borcea-Brändén

- Borcea-Brändén, "The Lee-Yang and Pólya-Schur programs" I (Invent. Math. 177 (2009) 541) and II (CPAM 62 (2009) 1595, arXiv:0809.3087; intro read):
  - complete characterisation of linear stability preservers;
  - the multivariate Laguerre-Pólya class as locally uniform limits of stable polynomials.
- Part III (arXiv:1107.1809): Bargmann-Fock spaces.
- Dimitrov (arXiv:1311.0596) gives necessary and sufficient conditions for an LY measure, answering a question of Pólya.
- Classical: Pontryagin's Hermite-Biehler theorem for quasi-polynomials (1942; from memory, UNVERIFIED).
- **Not found:** a stability theory in infinitely many variables, or a notion of "stable Dirichlet series", beyond Hurwitz limits.
- KS's Lee-Yang pairs (their eq. (6)) are the bridge: Lee-Yang partition functions are self-dual stable polynomials.

## 6. Bohr lift and the infinite polydisc

- Hedenmalm-Lindqvist-Seip (Duke 86 (1997) 1-37) and Bayart (Monatsh. 2002): H^p of Dirichlet series ≅ H^p(T^∞).
  - Point evaluations are bounded on D^∞ ∩ ℓ².
  - The reproducing kernel is k_s(w) = ζ(s + w).
  - Source: Saksman-Seip, arXiv:1601.01616, read. The primaries are UNVERIFIED.
- ζ(s + 1/2) sits exactly at the H² boundary (Σ 1/n diverges).
- Seip, Math. Z. 274 (2013) 1327: zeros of H² functions (cited, not read).
- Saksman-Seip Problem 2.3: are zero sets of H^p (p < 2) functions Blaschke? This is open.
- Nikolski, Ann. Inst. Fourier 62 (2012) 1601, and Dan-Guo (arXiv:1908.03113, intro read): Beurling's periodic-dilation completeness ⇔ cyclicity in H²(D_2^∞).
  - A sufficient condition: f holomorphic on (1+ε)D^∞ and non-vanishing.
  - The RH links run through Nyman / Báez-Duarte / Noor (H²(D) version). Cyclicity is not real-rootedness.
- **Bagchi** (Acta Math. Hungar. 50 (1987) 227; via the Matsumoto survey, arXiv:1407.4216):
  - **RH ⇔ strong recurrence**: ζ is approximated by its own vertical translates on compacta of 1/2 < σ < 1 with positive lower density.
  - The random Euler product (the torus-wide lift on interior slices) is almost surely non-zero.
  - This is the existing N → ∞ "Lee-Yang on the prime torus" theorem: hull-wide non-vanishing holds almost surely, and RH says ζ's own orbit is typical. It is a reformulation.

## 7. Gonek-Montgomery, Gonek's Euler-product model, and the regime

**CITED (abstract read; Roy-You, arXiv:2411.08364, read).**
- For N ≥ 3, 100% of the zeros of ζ̃_N are on the line, and when N ≤ T^{o(1)} they are simple.
- Spira proved full RH for ζ̃_1 and ζ̃_2.
- GM also determine "critical strips" and counts in rectangles (details UNVERIFIED).

**Hermite-Biehler mechanism (my reconstruction, consistent with the abstract; GM's proof UNVERIFIED).**
- Off-line zeros need |F_N(s)| = |χ(s)||F_N(1−s)|. For σ > ½, |χ| = (t/2π)^{1/2−σ} → 0.
- So off-line zeros shadow zeros of F_N with σ > ½.
- By Gonek-Ledoan (arXiv:0807.0019, Thm 2, read), F_N has (T/2π) log N + O(N) zeros up to T in total, against ≍ (T/2π) log T zeros of ζ̃_N.
- So "exceptional = o(all)" ⇔ log N = o(log T) ⇔ N ≤ T^{o(1)}, which is exactly GM's hypothesis.
- At N = √(t/2π) the same count allows up to about half the zeros off the line. The HB mechanism gives nothing in the AFE regime.

**COMPUTED (`z3.py`).** ζ̃_3 has the off-line zeros 0.762804505 + 1020.288157515i and 0.688028332 + 1055.784007641i, with |ζ̃_3| < 2e−28 at both. They are seeded from zeros of F_3 = 1 + 2^{−s} + 3^{−s}.
- Bohr's edge for F_3 is 2^{−σ} + 3^{−σ} = 1, i.e. σ = 0.7878849.
- PROVED (Kronecker plus Rouché via Levin's lemma, ACV Lemma 3.2): ζ̃_N has infinitely many off-line zeros for every N ≥ 3. This is consistent with GM's 100%.

**Gonek's Euler model** (arXiv:0704.3448, Trans. AMS 364 (2012); §§5-6 read).
- ζ_X(s) = P_X(s) + χ(s)·conj(P_X(s)) satisfies RH for t ≥ C_0 (Thm 6.2).
- The proof is *trivial*: |P_X| = |conj P_X|, so a zero forces |χ| = 1, hence σ = ½ (Lemma 6.1). The construction is non-holomorphic.
- He rejects the holomorphic P_X(s) + χP_X(1−s) as "not a good guess" for approximation reasons (P_X(1−s) is large for σ > ½).
- His slogan: "the Euler product prevents the zeta-function from having zeros off the line, the functional equation puts them on it."
- Under RH, short Euler products approximate ζ for σ ≥ ½ + C log log t/log X (Thm 5.1).

## 8. Lagarias, de Branges, and gates 4/5

- Lagarias, Acta Arith. 120 (2005) 159 (arXiv:math/0601653): ξ(s+h) ± ξ(s−h) have only real zeros for |h| ≥ ½ unconditionally, and for all h ≠ 0 under RH.
- Lagarias, "Hilbert spaces of entire functions and Dirichlet L-functions" (Frontiers I, 2006): under RH a de Branges space exists whose operator has the zeros as spectrum. Search-level only.
- Conrey-Li (IMRN 2000(18) 929, arXiv:math/9812166, read): de Branges's positivity conditions, which would imply GRH, **fail** for the de Branges spaces of ζ and L(s, χ_4). This is a known blocker of the closest classical "positive Hermite-Biehler structure" route.
- **Relation to gate 5** (g5_dladder_structures §0, read). There, E_d HB ⇔ B_d inner ⇔ ξ ≠ 0 on Re s > σ.
  - The truncation analogue is E_N(z) ∝ F_N(½ − iz) (with the χ half-factor). It is HB ⇔ F_N is zero-free on σ > ½. By ACV Cor. 3.3 / Bohr, that holds ⇔ the lift A_N is zero-free on all interior slice tori.
  - This fails unconditionally for N ≥ 3 (§7).
  - The product structure removes that failure mode (§9). What remains is an archimedean-versus-prime inequality whose linearisation at the line is the gate-4/5 time delay with **phases taken at their worst case**.
  - So torus-wide HB is the **position-blind (sup-norm) version of gate-5 innerness**. Along the true curve it is Lagarias's Re ξ'/ξ > 0 on σ > ½ ⇔ RH (g4 §1.2).
- **Function-field filter.** Over F_q all log N(v) ∈ ℤ log q, so the prime torus collapses to one variable: ACV's n = dim_Q = 1. "Lee-Yang on the torus" becomes the Schur-Cohn condition on P_C(u), which is equivalent to Weil's RH (g5 T5).
  - So over F_q the torus property is position-sensitive but equivalent to RH. Over Q it is position-blind and false.
  - The function-field zeta is exactly a one-variable KS stable pair (constant gamma factor q^{g(1−2s)}).

---

## 9. Torus-wide Hermite-Biehler for ζ's lifts: what is already decided (PROVED here, elementary)

Setting: L(z, w) = A(z) + w·A^♭(z), where A^♭(z) = A(1/z) and |w| is free on the slice. On the slice tori, |z_p| = p^{−y}, |w| = Q^{−y}, y = σ − ½ > 0, Q = t/2π.

**Lemma A (connectedness).**
- Let m_y and M_y be the minimum and maximum of |A(z)|/|A^♭(z)| over the slice torus.
- The slice carries a zero of L for some phase of w ⇔ Q^{−y} ∈ [m_y, M_y].
- Proof: the ratio is continuous on a connected set (the zeros of A^♭ have real codimension 2), and the phase of w is free. ∎

**Theorem B (Dirichlet truncation).**
- Let σ_N be Bohr's edge, the supremum of the real parts of the zeros of F_N. Then m_y = 0 for every ½ < σ < σ_N.
- σ_3 = 0.78788 exactly (triangle inequality).
- For N > 3 the phases of composite terms are tied to those of the primes, so σ_N must be computed (B1). Montgomery gives σ_N > 1 for N large.
- The aligned point z_p = p^{−y} gives F_N(σ)/F_N(1−σ) ≥ N^{1−2σ}, since n^{1−2σ} ≥ N^{1−2σ}.
- So **whenever N ≤ √(t/2π)**, M_y ≥ N^{1−2σ} ≥ Q^{½−σ}.
- Hence a slice zero exists at every height in the AFE regime. Torus-wide HB fails for ζ's truncations exactly as it would for any non-product coefficient vector.
- Montgomery (1983, via Gonek-Ledoan Thm 1) places zeros of F_N up to σ ≈ 1 + (4/π − 1) log log N/log N.

**Theorem C (holomorphic Euler truncation E_X(z) = ∏_{p≤X}(1 − z_p p^{−1/2})^{−1}).**
- The ratio factorises over primes. With a_p = p^{y−1/2} and b_p = p^{−y−1/2}:
  - m_y = ∏_{p≤X}(1 − a_p)/(1 − b_p) > 0;
  - M_y = ∏(1 + a_p)/(1 + b_p) > 1 > Q^{−y}.
- The per-prime ratio is monotone in cos θ_p. COMPUTED: a grid over T³ matches the product formula to all printed digits (`chk.out`).
- So a slice zero exists ⇔ m_y ≤ Q^{−y}.
- Near the line, log m_y = −y·S_X + O(y²) with S_X = 2Σ_{p≤X} log p/(√p − 1).
- **Torus-wide HB near the line holds iff S_X < log(t/2π).** COMPUTED:
  - X = 10 needs t/2π ≥ 8.2·10⁴;
  - X = 100 needs ≥ 4·10¹⁷;
  - X = 1000 needs ≥ 1.3·10⁵⁶;
  - asymptotically X ≲ (log t)²/16.
- As X → ∞, m_y → 0 for every y < ½, since Σ p^{y−1/2} diverges. So **the limit fails at every height**.

**Corollary D (twist invariance).**
- m_y and M_y are invariant under z_p → e^{iθ_p}z_p.
- So a torus-wide statement holds for ζ iff it holds for every unimodular completely-multiplicative twist, including every L(s, χ) with the same gamma factor.
- It can separate "Euler product" from "not" (DH has m_y = 0, and zeros with β > 1 by Saias-Weingartner, per g5). It cannot see anything finer. This is the gate-5 "position-blind" verdict, on the torus.

## 10. Synthesis

**(a) What the programme has been tried as, and how far it got.**
- (1) Kac / Newman / Ruelle: "find the Ising system behind ζ". Never realised. Ruelle in 1988: "the miracle has not happened."
- (2) Newman 1976: Λ, the Lee-Yang reading of the heat flow. Λ ≥ 0 is proved (Rodgers-Tao) and Λ ≤ 0.22 (Polymath15). LY at coupling λ ⇔ Λ ≤ λ, a restatement.
- (3) Knauf / Contucci / Kleban: a proved ferromagnet with Z = ζ(s−1)/ζ(s). The route to RH went through Markov spectral radii and Ramanujan graphs (open). Lee-Yang is inapplicable: Fisher plane, many-body, past the transition.
- (4) Kurasov-Sarnak / ACV / Olevskii-Ulanovskii: the full theory for finitely many frequencies. Infinite frequencies are reached only with bounded spectrum (Favorov). ζ is excluded on four counts.
- (5) Gonek-Montgomery and Gonek: HB models with 100% on the line (N ≤ T^{o(1)}), and a trivially-RH non-holomorphic Euler model.
- (6) Bagchi: the N → ∞ torus picture, where RH ⇔ strong recurrence.

**(b) Precise open questions.**
- Q1 (UNTESTED as far as I found): RH for the **holomorphic** Euler model P_X(s) + χ(s)P_X(1−s) above height exp(S_X). Theorem C proves the near-line part. The all-y condition and the low region remain.
- Q2 (UNTESTED): along the actual curve, where is the first off-line zero of the holomorphic Euler model as a function of X? Is it governed by extreme values of Σ_{p≤X} log p·p^{−1/2}cos(t log p) against ½ log(t/2π)? Here the worst-phase threshold is X ≍ (log t)² and the typical-phase threshold is X ≍ t^c.
- Q3 (UNTESTED): is there a sign-definite "Lee-Yang pair" structure, KS-style (P, Q = ηz^ℓP^ι, both stable), for the Euler factors with a chirped archimedean variable? That is, a cone K (Alon-Kummer) adapted to the curve rather than to a ray.
- Q4 (open, known): Knauf's Ramanujan-graph conjecture; Saksman-Seip Problem 2.3; an infinite-variable ACV theorem.

**(c) Do known results block it?**
- Yes for the torus-wide form, by elementary facts:
  - Bohr/Kronecker plus the triangle inequality (Theorem B; GM's own N ≥ 3);
  - the product formula (Theorem C);
  - for N → ∞, divergence of Σp^{−1/2} (m_y → 0), with Bagchi showing that the a.s. hull statement is a reformulation.
- Conrey-Li block the de Branges-positivity version.
- Newman-Wu (GMC) caution that log-correlated two-component fields do not inherit Lee-Yang.
- Nothing blocks the **curve-restricted** form, which is RH itself.

**(d) Most promising concrete next step.** Pursue Q1 and Q2 together.
- Q1 is a modest new theorem candidate: the holomorphic Euler model satisfies RH above an explicit height.
- Q2 measures how much of the worst-phase loss is recovered by actual Diophantine phases.
- If the off-line zeros of the model track extreme values of the prime sum, the torus mechanism reduces to extreme-value theory of Re ζ'/ζ-type sums. That ties it to gates 4/5 and is honest about the limits.
- A curve-adapted cone (Q3) is the only route I see that is not position-blind. It needs a stable-pair identity that I have not found in the literature.

## 11. Questions for B (exact computations)

**B1.** For N = 2..40, compute σ_N = sup{σ : min over the slice torus of |A_N(p^{−(σ−½)}u)| = 0}.
- Do it by optimising over u ∈ T^{π(N)}.
- Compare with Gonek-Ledoan's β_N (root of Σ_{2≤n≤N} n^{−σ} = 1) and with real parts of actual zeros of F_N up to t = 10⁵.
- Confirm Theorem B: for N ≤ √Q there are slice zeros for every σ < σ_N.

**B2.** For the Euler model, tabulate m_y exactly (product formula) for X ∈ {10, 30, 100, 10³, 10⁴, 10⁶}, y ∈ (0, ½).
- Find t*_X = 2π·sup_y m_y^{−1/y}, the height above which the full torus-wide HB holds.
- Compare with exp(S_X). Check whether the all-y supremum is attained as y → 0.

**B3.** On the actual line, locate off-line zeros of the holomorphic Euler model ζ^hol_X(s) = ∏_{p≤X}(1 − p^{−s})^{−1} + χ(s)∏_{p≤X}(1 − p^{s−1})^{−1}.
- Range: X ∈ {2, 3, 5, 7, 11, 30, 100}, t ≤ 10⁵, plus windows at 10⁸ and 10¹².
- At each off-line zero, record the prime sum S(t) = 2Σ_{p≤X} log p·Re[p^{−1/2−it}/(1 − p^{−1/2−it})] and ½ log(t/2π) − S(t).
- Does every off-line zero occur where S(t) exceeds log(t/2π) (the "aligned-phase" prediction)?

**B4.** Run the same search for the GM Dirichlet model ζ̃_N.
- Fixed N = 3..10, t ≤ 10⁵: count and plot off-line zeros against zeros of F_N with σ > ½.
- AFE regime N = ⌊√(t/2π)⌋ in windows [T, T+500], T ∈ {10⁴, 10⁶, 10⁸}: report the off-line zeros and their distance from ½. These are artefacts of truncation; the true ζ has none there.

**B5.** Controls.
- DH: same as B1/B4. Expect m_y = 0 already at σ > 1.
- A Rademacher or Steinhaus random **multiplicative** twist: by Corollary D, torus quantities are identical to ζ's. Check numerically.
- Random non-multiplicative ±1 coefficients.
- This tests directly whether "Euler product" is the only thing the torus sees.

**B6.** Function-field control (e9 curves and fakes): Schur-Cohn on P_C(q^{−1/2}z), one variable.
- Verify that torus-wide equals Schur-Cohn, and that a fake fails it, the position-sensitive case.
- Contrast with B5, where ζ and its twists cannot be separated.

**B7 (heat parameter, optional).** For the Euler model replace χ by χ·e^{λ(·)} via the heat flow on the truncated Ξ, or add the Gaussian factor in u.
- Does increasing λ lower t*_X?
- Is there a λ-threshold related to Λ? My expectation is no clean link, since the torus quantity is twist-invariant and Λ is not.

## Citation status

**Read in full or in the relevant sections (local text in refs/):**
- ACV 2303.03201; Alon-Kummer 2507.16029 (intro); KS 2004.05678; Newman-Wu 1901.06596 and 1708.08820; Camia-Stein 2002.00342.
- Knauf 1998 (MIS preprint); Degli Esposti-Isola-Knauf math-ph/0606020; Contucci-Kleban-Knauf math-ph/9811020; Kleban-Özlük cond-mat/9808182.
- Ruelle 1988; Iurato 1410.6450 (Kac passage); Cardon 2005.
- Gonek 0704.3448 (§§1-6); Gonek-Ledoan 0807.0019; Roy-You 2411.08364; Conrey-Li math/9812166.
- Saksman-Seip 1601.01616; Dan-Guo 1908.03113 (intro); Gonçalves 2312.11185 (parts).
- Favorov 2311.02728, 2408.09563, 2411.07190, 2504.03365 (abstracts and intros); Arias de Reyna 2402.10604 (abstract).
- g5_dladder_structures.md; g4_axis_half.md (§§1-5).

**Abstract or listing only:** GM IMRN 2013; Newman 1991 (GHS); Contucci-Knauf 1997; Knauf 1993; Olevskii-Ulanovskii; Lev-Olevskii; Kozitsky-Holovatch; Bagchi 1987 (via survey); Lagarias 2005/2006.

**UNVERIFIED:** Newman 1976 and Newman 1975 primaries; Kac's comments (primary); Bost-Connes specifics; Julia 1994; Platt-Trudgian; Saksman-Webb; Pontryagin 1942; Bohr-Jessen; Seip 2013; HLS 1997 and Bayart (primaries).

**Excluded as unreliable:** arXiv:2211.17269 (claims Newman's conjecture "true" in a contradictory form; math.GM) and arXiv:2411.16777 (claims an equivalence between ζ zeros and a 2D Ising model).

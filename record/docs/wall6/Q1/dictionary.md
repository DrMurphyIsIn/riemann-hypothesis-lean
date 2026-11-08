# WALL-6 / Q1: the quasicrystal dictionary for the calibration fakes

2026-10-15. Track Q1 of WALL-6 (lead: session e4; auditor: bb, through the lead). All AI work, by one
agent, same-session, **unreviewed**. **conjecture1_proved = False. Nothing here is progress on RH.**

Labels: PROVED (argued here, elementary or standard, with the argument given); COMPUTED (script named); ARB (from the
certificates cited); CITED-READ (I read it in the file named); CITED-SECOND; FROM MEMORY; CONJECTURED; SPECULATIVE.

Primary sources downloaded to `refs/` and read in the parts cited:
- Lev–Olevskii, *Quasicrystals and Poisson's summation formula*, Invent. Math. 200 (2015), arXiv 1312.6884 (§§1–3).
- Kurasov–Sarnak, *Stable polynomials and crystalline measures*, J. Math. Phys. 61 (2020), arXiv 2004.05678 (§§1–2).
- Olevskii–Ulanovskii, *A simple crystalline measure*, arXiv 2006.12037 (§§1–3).

Not read here, and left to track Q2 so as not to duplicate it: Meyer's own papers, Olevskii–Ulanovskii *Fourier
quasicrystals with unit masses*, Alon–Cohen–Vinzant and Alon–Kummer–Kurasov–Vinzant, and Dyson's *Birds and Frogs*.
Anything I say about them is FROM MEMORY or CITED-SECOND (through Kurasov–Sarnak).

Script: `q1_dictionary.py` → `out/q1_dictionary.txt` (about 30 s, one process, BLAS pinned; it uses the harness read-only).

---

## 0. The short version

**Verdict: NO.** The quasicrystal lens gives no candidate of type (iii).

1. **The strict quasicrystal notions do not hold for ζ, even under RH.**
   - These notions are: crystalline measure, Fourier quasicrystal, uniformly discrete support and spectrum
     (Lev–Olevskii), and Meyer set.
   - Under RH, ζ's zero measure μ_ζ = Σ δ_γ is a positive tempered measure with locally finite support. But μ̂_ζ is
     not purely atomic: it has the archimedean absolutely continuous part and the 2cosh(x/2) pole term. Its atomic part
     has total variation ≍ e^{X/2} on [X, X+1], so |μ̂_ζ| is not tempered.
   - Kurasov–Sarnak say exactly this (CITED-READ, 2004.05678 p. 1): Guinand's explicit-formula example "does not give
     a Fourier quasicrystal, even assuming the Riemann hypothesis". §1.3 below checks it.
   - So none of these notions can be "the property ζ has and the fakes lack".
   - Where they do hold (function-field curves, Olevskii–Ulanovskii exponential polynomials, Kurasov–Sarnak
     stable-polynomial measures), the object is in degree 0. By D2's Theorem A and Prop 3 below, a positive-degree
     Γ-factor excludes them. That is KT30 and KT15(b) territory.
2. **The weakened notion that ζ does satisfy under RH is RH restated.**
   - The notion: a tempered measure on ℝ with locally finite support, whose Fourier transform off the origin is a
     locally finite discrete measure plus a smooth function (the Guinand–Arias de Reyna class 𝒬, §1.4; the definition
     and the ζ case of Prop 2 are due to Arias de Reyna, arXiv 2402.10604, Thm 3, CITED-READ).
   - Prop 2 states the equivalence in two forms:
     - t-side: the zero divisor, read in t = (s − 1/2)/i, lies on ℝ;
     - x-side: the normalised prime measure minus its pole term, e^{−x/2}(Π_F − r e^{x}dx), is tempered.
   - Each form is GRH_F, for ζ and for every fake alike. The ζ case is Arias de Reyna's Theorem 3 (2402.10604,
     CITED-READ); Prop 2 is its GRH_F generalisation.
   - This is outcome (ii).
3. **Every structural property of the explicit-formula Fourier pair that does not mention where the zeros are is
   shared with some certified fake.** Outcome (i). The properties checked:
   - discrete one-signed "Bragg" atoms on the arithmetic set {k log p};
   - integer multiplicities;
   - an archimedean absolutely continuous part of positive degree;
   - the T log T spectral density;
   - spectral density zero off the line;
   - local finiteness.

   The table in §3 names the fake for each.
4. **Twists as complex translations of part of the spectrum (§2.3, PROVED; corrected after review).**
   - F(s) ↦ F(s + c) translates the spectrum by −c and multiplies the prime side by e^{−cx}.
   - TW is not such a tilt of ζ. Its prime side is ζ's comb **perturbed** by decaying tilted copies:
     Π_TW = Π_ζ·(1 − 2Re e^{−cx}), with c = 1 − ρ0, so Re c = +0.15.
   - Such perturbations preserve support, eventual sign, local finiteness and counting. These are exactly the
     properties KT24/KT27 already cover. They do *not* preserve integrality of the weights or the Γ-FE.
   - Yet they plant an off-line zero. This is a reading of KT24/KT27 in quasicrystal language, not a new invariance
     principle.
5. **The only conjunction no fake in the library satisfies is P\*.** P\* means:
   - the prime side is a positive integer-multiplicity comb on {k log p};
   - plus a Γ-FE of positive degree;
   - plus a single pole (the only pole is a simple pole at s = 1);
   - plus Ramanujan.

   P\* is not a quasicrystal property. It is the WALL-3/4 uncalibrated core (integer coefficients + Γ-FE) in different
   words, and it contains every Dedekind zeta ζ_K, so KT26's silence applies.

   **Bug hunt: a refinement of KT26's calibration set, not a new obstruction (PROVED, elementary; COMPUTED check).**
   Drop the single-pole and Ramanujan clauses and P\* is refuted by
   G := ζ(s)·Z_fake(3^{−s}), where Z_fake is WALL-3 E's certified genus-2 fake. G has:
   - a Γ_ℝ FE (to 3e−30);
   - prime-side weights c(3^k)/log 3 = 1 + N_k ≥ 3 for every k (Lemma G0), and c(p^k)/log p = 1 elsewhere;
   - an off-line zero at 0.874791603842524 ± 1.18489515311715i.

   The price is a periodic row of poles on Re s = 1, which breaks axiom (ii), coefficients of size 3^k, which break
   Ramanujan, and b(3^k) ≍ 3^k/k, which breaks ϑ < 1/2 (§4.2). **Any one of {single pole, Ramanujan, ϑ < 1/2} excludes
   single-prime grafts (cf. Lemma G1).** No one clause is singled out.

**Classification of the candidates (§4):**
- (0): fails for ζ itself;
- (i): shared with a fake;
- (ii): ⇔ RH;
- (iii): neither — only P\*, which is neither new nor a quasicrystal property.

**Kill test KT43** (number assigned by the lead), the quasicrystal restatement test (§5).

---

## 1. Definitions, and the duality when zeros are off the line

### 1.1 The quasicrystal notions (CITED-READ unless marked)

- **Uniformly discrete (u.d.).** inf_{λ≠λ'} |λ − λ'| > 0. (Lev–Olevskii (1); Olevskii–Ulanovskii (1), which also
  allows Λ ⊂ ℂ.)
- **Crystalline measure.** A tempered distribution μ = Σ_{λ∈Λ} a_λ δ_λ with μ̂ = Σ_{s∈S} b_s δ_s, where Λ and S are
  discrete (locally finite) subsets of ℝ. (Kurasov–Sarnak, Definition (1), after Meyer; Olevskii–Ulanovskii §1, "following
  Meyer [M16]".)
- **Fourier quasicrystal (FQ).** A crystalline μ such that |μ| and |μ̂| are also tempered. (Kurasov–Sarnak, citing their
  ref. [22] §1.1.)
- **Lev–Olevskii Theorem 1** (Invent. 2015).
  - Hypotheses: μ is a measure on ℝ with u.d. support Λ, and it is tempered; μ̂ is a measure with u.d. support S.
  - Conclusion: Λ lies in a finite union of translates of a lattice, and S does likewise for the dual lattice.
  - Theorem 3 then makes μ a generalized Dirac comb Σ_j P_j Σ_{λ∈L+θ_j} δ_λ, with P_j trigonometric polynomials.
- **Meyer's theorem** (CITED-SECOND, as stated by Kurasov–Sarnak p. 1). If the a_λ take values in a finite set and |μ̂|
  is translation bounded, then μ is a generalized Dirac comb.
- **Olevskii–Ulanovskii Theorem 1** (2006.12037).
  - Setting: ψ, φ are exponential polynomials Σ b_j e^{2πiα_j z}, α_j ∈ ℝ, and φ has simple zeros forming a u.d. set
    Λ_φ ⊂ ℂ.
  - Conclusion: Σ_{λ∈Λ_φ} (ψ(λ)/φ'(λ)) f(λ) = Σ_{s∈S} a_s f̂(s), with S ⊂ ℝ locally finite of polynomial growth. It
    holds for **entire** f with f(x+iy) ∈ S(ℝ) for each y.
  - If Λ_φ ⊂ ℝ, the a_s are bounded, the formula holds for all f ∈ S(ℝ), and μ is crystalline (their Cor. 1–2).
  - **This is the exact degree-0 prototype of §1.2.** Complex nodes give a Poisson formula only against entire test
    functions, with possibly unbounded spectral weights. Real nodes give a genuine crystalline measure.
- **Meyer set** (FROM MEMORY). A relatively dense Λ with Λ − Λ uniformly discrete, equivalently Λ − Λ ⊂ Λ + F with F
  finite. In particular a Meyer set is u.d.
- **Dyson's suggestion** (FROM MEMORY, *Birds and Frogs*, 2009). Dyson proposed classifying 1-D quasicrystals, defined
  loosely as point distributions whose Fourier transform is also a point distribution, as a route to RH, on the
  grounds that the zeros form one under RH. §1.3 shows that this is true only in a loose sense.

### 1.2 The Fourier pair of an object F, with complex zeros (PROVED, standard)

**Notation.**
- **Prime side.** −F'/F(s) = ∫_0^∞ e^{−λs} dΠ_F(λ) for Re s > σ_a. Here Π_F = Σ c(λ) δ_λ (discrete case) or a
  measure (continuous case). For an ordinary Dirichlet series, λ = log n and c(log n) = Λ_F(n).
- **Pole term.** r is the residue of −F'/F at s = 1 (r = 1 if F has a simple pole there, r = 0 if F is entire there).
- **Normalised prime side minus its pole term:** ν_F := e^{−x/2}(Π_F − r e^{x} dx) on x > 0. Its Laplace transform is
  ∫ e^{−wx} dν_F = −F'/F(w + 1/2) − r/(w − 1/2), with w = s − 1/2.
- **Zero side.** div(F) = Σ m_ρ [ρ] on ℂ, with zeros counted + and poles −. In the spectral variable each point has
  γ_ρ := (ρ − 1/2)/i, so Im γ_ρ = −(β − 1/2). **An off-line zero is a point of the spectral divisor off the real
  t-axis.**

**Prop 1 (the duality with off-line zeros).**
- *Setting.* F has a Γ-FE of Selberg type (degree d) and finite order. Let g ∈ C_c^∞(ℝ) and h(z) = ∫ g(x) e^{izx} dx,
  an entire Paley–Wiener function.
- *Formula.* Σ_ρ m_ρ h(γ_ρ) = r[h(i/2) + h(−i/2)] + (1/2π)∫ h(t) Ω_F(t) dt − Σ_n Λ_F(n) n^{−1/2} g(log n)
  − Σ_n conj(Λ_F(n)) n^{−1/2} g(−log n).
  - Ω_F is the archimedean density, from Γ'/Γ.
  - The zero sum runs over the nontrivial zeros; the trivial ones are absorbed by Ω_F, as usual.
- *Why complex γ_ρ is harmless.* h is evaluated at complex γ_ρ by analytic continuation. The sum converges absolutely
  because the zeros lie in a strip |Im γ| ≤ c_F, where |h(z)| ≪_N (1+|z|)^{−N} e^{A|Im z|}, and because
  N_F(T) ≪ T log T.
- *Distributional form.* In x the same identity reads, in D'(ℝ):
  Σ_ρ m_ρ e^{(ρ−1/2)x} = r·2cosh(x/2) + A_F(x) − Σ_n n^{−1/2}(Λ_F(n) δ_{log n} + conj Λ_F(n) δ_{−log n}).
  - A_F is the Fourier transform of Ω_F/2π: smooth on ℝ∖{0}, with a distribution at 0.
- *The ψ form.* With g = 1_{[0, log y]} (smoothed), the same duality is the classical ψ_F(y) = r y − Σ_ρ y^ρ/ρ + …. Here
  y^ρ = y^{1/2}·e^{(ρ−1/2)log y}.
- **Answer to the brief's question.** Off-line zeros make the "zero measure" a measure on ℂ, supported on horizontal
  lines Im γ = −(β − 1/2). The Fourier duality is then a duality between:
  - an analytic functional on the Paley–Wiener space, i.e. evaluation of entire h at complex points;
  - the distribution Σ_ρ e^{(ρ−1/2)x}, whose off-line terms grow like e^{|β−1/2||x|}.

  It is *not* a Fourier pair of tempered measures on ℝ. Olevskii–Ulanovskii's Theorem 1(i) is the same phenomenon in
  degree 0: complex nodes, entire test functions only, unbounded spectral weights.

**Objects without an FE** (TW, TWI, N8, ζ_A, BZ, DMV).
- Only the one-sided version exists. Laplace-invert −F'/F along Re s = c > σ_a and shift to Re s = σ′, as far as
  continuation and growth allow.
- The residues are the divisor in Re s > σ′. The remainder is the line integral, which is O(e^{(σ′−1/2)x}) after
  normalisation.
- There is no canonical archimedean part. The "continuous part" of the pair is whatever is left in Re s < σ′.

**COMPUTED check of Prop 1 with complex zeros** (`q1_dictionary.py` part 2).
- Method: smoothed diffraction D(u) = Σ_ρ e^{−(γ_ρ/T0)²/2} e^{(ρ−1/2)u}, T0 = 400. It runs over the harness's complete
  zero multisets to |Im| ≤ 2000, with ρ, ρ̄, 1 − ρ̄ and 1 − ρ all included.
- Prediction: D(log n)/T0 = −c(n)/√(2πn) + O(1/T0).
- Results:
  - **ζ:** 3034 zeros, all on the line. Agreement is up to an O(1/T0) offset of 0.003–0.014, varying with n. That offset
    is the pole term 2cosh(u/2)/T0 **plus** the archimedean term (about −1/6 of the pole term at n = 6), not the pole
    term alone. (Corrected after review. bb closes the full formula, with both terms, to ≤ 2e−13 with independent zeros.)
  - **EP5:** 7974 zeros, 2128 of them off the line; atoms at 4, 5, 6, 9, 25 match.
  - **DH:** 4058 zeros, 336 off the line; agreement to 1e−4 at every n, with no pole term.
- This is a consistency check on the harness zero lists, not new mathematics.
- **The off-line zeros carry a large share of the atoms.** At EP5's n = 6 the off-line part is −0.704 of the total
  −0.578, and at DH's n = 3 it is +0.109 of +0.071. So the on/off split of the spectrum is not visible in the
  diffraction pattern at finite resolution. Only the whole divisor reproduces the atoms. The split depends on the
  smoothing, so it is real arithmetic but not canonical, and it should not be read as a structural statement.

### 1.3 ζ is not a Fourier quasicrystal, under RH or not (PROVED, elementary; consistent with Kurasov–Sarnak, CITED-READ)

Assume RH, so μ_ζ = Σ_γ δ_γ is a positive measure on ℝ with N(T) ~ (T/2π) log T. It is tempered, since its density is
log T.
- **μ̂_ζ is not purely atomic.** By Prop 1, off x = 0 it equals 2cosh(x/2) + A_ζ(x) − Σ Λ(n)n^{−1/2}(δ_{log n} +
  δ_{−log n}). The smooth part 2cosh(x/2) + A_ζ is not identically 0. So μ_ζ is not crystalline in the Meyer /
  Kurasov–Sarnak sense.
- **|μ̂_ζ| is not tempered.** On [X, X+1] the atoms have total mass Σ_{e^X ≤ n ≤ e^{X+1}} Λ(n)n^{−1/2} ≍ e^{X/2}. The
  smooth part cannot cancel atoms in total variation. So μ_ζ is not FQ.
- **Neither side is u.d.**
  - The zero gaps are ~2π/log γ → 0.
  - The x-support {log p^k} has gaps log(n+1) − log n → 0.
  - So Lev–Olevskii does not apply and μ_ζ is not a Meyer set. The support is relatively dense, but not u.d.
- **What survives is tempering after cancellation.** The signed combination "atoms − 2cosh(x/2)" is tempered, being
  the Fourier transform of a tempered measure minus A_ζ. That cancellation is ψ(y) − y = O(y^{1/2+ε}), i.e. RH (Prop 2).
- **Unit masses (Meyer's theorem, CITED-SECOND).** If the zeros are simple, μ_ζ has unit masses. Meyer's theorem
  would then force a Dirac comb if |μ̂_ζ| were translation bounded. It is not, as just shown, so there is no
  contradiction and no constraint. Unit-mass FQ theory (Olevskii–Ulanovskii; Q2's subject) lives on the
  exponential-polynomial, degree-0 side (§1.1).

### 1.4 The class that ζ does satisfy under RH

**Definition (class 𝒬; prior art: Arias de Reyna, arXiv 2402.10604, CITED-READ).** μ is a tempered positive measure
on ℝ with locally finite support, and μ̂ restricted to ℝ∖{0} is a locally finite discrete measure plus a C^∞ function.
- *Prior art.* Arias de Reyna proposes essentially this definition, to "make sense of Dyson's suggestion": Σδ_a − ρ_A(t)dt
  is tempered, with Fourier transform Σw(b)δ_b − ρ_B(x)dx (abstract and §1, read). His normalisation moves the
  archimedean density 2ϑ′(2πt)dt to the zero side, so that both sides are "discrete minus smooth". It is the same class
  up to that bookkeeping.
- (Renamed from "Guinand class G" after review, to avoid a collision with the calibrator G of §4.2.)
- Under RH, μ_ζ ∈ 𝒬 (Prop 1).
- Every Selberg-type F with GRH_F is in 𝒬.
- Without GRH_F, μ_F is not a measure on ℝ at all.

So **𝒬-membership ⇔ GRH_F** for every object of §3 with an FE. That is the content of the definition: 𝒬 demands
support in ℝ.

---

## 2. Three propositions

### 2.1 Prop 2: the prime-side tempering is RH_F (the GRH_F generalisation of Arias de Reyna's Theorem 3; direction (a) PROVED, elementary; direction (b) PROVED given Schwartz–Vladimirov, with hypotheses stated)

**Prior art (REQUIRED citation, after review; CITED-READ, refs/2402.10604.txt).**
- J. Arias de Reyna, *Explicit formula and quasicrystal definition*, arXiv 2402.10604 (v2, 13 March 2025), Theorem 3:
  RH ⇔ μ = −Σ Λ(n)n^{−1/2}(δ_{log n} + δ_{−log n}) + 2cosh(x/2)dx is a tempered distribution. If so, μ is the Fourier
  transform of Σ_γ δ_{γ/2π} − 2ϑ′(2πt)dt.
- His proof differs from the sketch below: one direction writes μ as a derivative of a polynomially bounded function,
  and the other pairs μ with a test function and finds a pole.
- That is the ζ case of Prop 2, two-sided. **Prop 2 below is presented as its GRH_F generalisation** to the objects of
  §3, one-sided for objects without an FE. Nothing in the ζ case is new here.

**Fact used.** A distribution ν supported on [0, ∞) is tempered iff its Laplace transform L(w) is holomorphic on
Re w > 0 and |L(w)| ≤ C(1+|w|)^N (1 + (Re w)^{−N}) there. (Schwartz's characterisation for distributions supported in
a closed cone; Vladimirov, *Methods of the theory of generalized functions*: FROM MEMORY. bb's review confirms the
statement up to convention.)
- Only the easy half is used for (a): a tempered distribution supported on [0, ∞) has a Laplace transform holomorphic
  on the open half-plane. That, plus uniqueness of meromorphic continuation, is elementary.
- The genuine Paley–Wiener–Schwartz direction is used only for (b).

**Statement.** For F as in §1.2, ν_F is tempered iff −F'/F(s) − r/(s−1) is holomorphic on Re s > 1/2, with the
polynomial bound above. Hence:
- **(a)** If div(F) has a point ρ with Re ρ > 1/2, other than a pole at 1 matching r, then ν_F is not tempered.
  - This direction is elementary: the Laplace transform has a pole at ρ − 1/2, inside Re w > 0.
- **(b)** Conversely, suppose div(F) ∩ {Re s > 1/2} ⊂ {1}. This direction is the genuine PWS / Schwartz–Vladimirov
  direction: holomorphy plus polynomial growth gives a tempered inverse Laplace transform, and injectivity of the
  Laplace transform identifies it with ν_F.
  - It needs extra hypotheses: finite order, the FE (or another source of growth control in the strip), and the local
    zero count N(T+1) − N(T) ≪ log T.
  - These give the partial-fraction bound F'/F(s) = Σ_{|γ−t|<1} 1/(s−ρ) + O(log|t|) (Jensen + Borel–Carathéodory;
    FROM MEMORY, standard), hence ≪ log|t|/(σ − 1/2). That holds in S♯, and for TW under RH.
- **Consequence.** "The normalised prime side minus its pole term is tempered" is GRH_F for objects with an FE, and
  "RH to the right of 1/2" for objects without one. The same holds for the t-side statement "the spectral divisor
  lies on ℝ".
- Both are **outcome (ii)**. No property *equivalent* to either can be a mechanism; KT1 already covers inserting the
  answer.
- The ψ form in §4.1 row 7 ("ψ_F − ry ≪ y^{1/2+ε}") is equivalent to tempering only through GRH_F. For ζ that is
  classical.

**COMPUTED illustration** (`q1_dictionary.py` part 1). The growth exponent of max_{[Y,2Y]} |ψ_F(y) − r y|, Y = 2^8…2^16:

| object | fitted exponent (all blocks / last 5) | divisor abscissa it should approach |
|---|---|---|
| ζ | 0.530 / 0.487 | 1/2 (RH) |
| EP5 | 0.868 / 0.863 | ≥ 0.933 (zeros to T = 2000); 1.011 known (fe.md, ARB) |
| DH | 0.678 / 0.663 | ≥ 0.898 (zeros to T = 2000) |
| ZP | 0.819 / 0.821 | 0.82388 (periodic row) |
| ZP5 | 0.813 / 0.734 | 0.79899 |
| H | 0.945 / 0.910 | 0.874792 |
| TW_raw / TW_fix | 0.687 / 0.705, 0.737 / 0.719 | 0.85 |
| FF (exact algebra: Σ_{k≤m} p_k against log 3^m) | 0.867 | 0.874792 |

- Finite range (n ≤ 2·10^5) under-reads the fakes whose leading term has a small amplitude:
  - TW's y^{ρ0}/ρ0 has |2/ρ0| ≈ 0.14 (track B sees 0.85 in M_P at 1e9);
  - DH's high zeros enter with weight 1/|ρ|.
- These are illustrations only. The point is that ζ alone sits at 1/2.

### 2.2 Prop 3: uniform discreteness forces degree 0 (PROVED, given CITED-READ inputs)

- **(a)** If F ∈ S♯ has degree d > 0, its zero count is (d/2π) T log T + O(T). (CITED-READ in S's sources: the
  Mukhopadhyay–Srinivas §1 statement quoted in selberg.md §1.2.) So the zero set, even when real, has mean gap → 0
  and is not u.d. Lev–Olevskii's hypothesis fails on the spectral side for ζ, DH, EP5, EPQ2, ZP, ZP5, H and SH alike.
- **(b)** Suppose a real tempered measure with u.d. support and u.d. spectrum arises as the zero measure of some F.
  - Lev–Olevskii Thm 1 makes the spectrum a finite union of lattice translates (pL + θ_j).
  - Then Σ_ρ e^{iγ_ρ x} is a generalized Dirac comb, and the prime side lies in a finite union of translates of the
    dual lattice.
  - That is a rank-1, periodic frequency set. By D2's Theorem A, F then has no Γ-FE of positive degree.
- So **the Lev–Olevskii rigidity regime is exactly D2's degree-0 regime.** True curves over F_q are its instances, and
  so is the FF fake (with complex nodes; §3).
- Excluding it is the "periodic exclusion" that KT30 declares redundant: it is also done by axiom (ii), by ϑ < 1/2 over
  ℚ and by finitely many frequencies.

### 2.3 Prop 4: twists are complex translations of the spectrum (PROVED, elementary)

- **The basic identity.** Let F_c(s) := F(s + c) for c ∈ ℂ. Then div(F_c) = div(F) − c, i.e. γ ↦ γ + ic in t, and
  Π_{F_c} = e^{−cx}Π_F. **Translating the spectrum by a complex amount is an exponential tilt of the diffraction
  pattern.**
- **The twist fakes are products of such tilted pairs.**
  - **TW = ζ·ζ_{1−ρ0}^{−1}·ζ_{1−ρ̄0}^{−1}.**
    - Prime side: Λ(n)(1 − n^{ρ0−1} − n^{ρ̄0−1}). That is ζ's comb times the multiplier 1 − 2e^{(β0−1)x}cos(γ0x),
      which → 1 as x → ∞.
    - Spectral divisor:
      ζ's zeros + {ρ0, ρ̄0} − (ζ's zeros + ρ0 − 1) − (ζ's zeros + ρ̄0 − 1) − {1} − {ρ0 − 1 − 2k, …}.
    - Under RH that is two negative copies of ζ's spectrum on Re s = 0.35, each of density T log T.
    - The planted zero ρ0 is the translate of ζ's pole at 1.
  - **SH = L_{0.3}·L_{−0.3}, with L = L(s, χ₋₄).** Prime side: χ(p^k) log p·(p^{0.3k} + p^{−0.3k}), the L comb times
    2cosh(0.3x). Spectrum: two copies of L's spectrum, translated by ±0.3 (under GRH for χ₋₄: on Im γ = ∓0.3, 100% off
    the line).
  - **SYM.** Four tilts, by ±(1 − ρ0) and their conjugates.
- **Sign convention (corrected after review).** With Π_{F_c} = e^{−cx}Π_F, TW's denominators use c = 1 − ρ0 and
  c = 1 − ρ̄0, so **Re c = 1 − β0 = +0.15 > 0**. The tilted copies e^{−cx}Π_ζ decay on x > 0. The earlier "Re c < 0" was
  a sign slip.
- **TW is a perturbation, not a tilt.** Π_TW = Π_ζ·(1 − e^{−cx} − e^{−c̄x}) = Π_ζ·(1 + O(e^{−0.15x})). So TW's prime
  side is ζ's comb times a multiplier → 1, plus (for TW_fix) finitely many changes at small x. The correct invariance
  class is **Π_F ↦ Π_F·(1 + O(e^{−δx})), with finitely many changes at small x**.
- **Consequence (restricted after review).** Such a perturbation preserves these prime-measure properties:
  - support {k log p};
  - sign, for x > log x1 (TW_fix: everywhere);
  - local finiteness and counting;
  - the absence of any continuous part.

  It does **not** preserve:
  - integrality of the weights (TW's are non-integral);
  - the Γ-FE (TW has none);
  - the spectral side (≍ T log T new poles at Re 0.35 under RH).

  It moves one pole of the base across Re s = 1/2 into the critical strip as a zero. **Any P that is a property of the
  prime measure alone and is stable under this class is shared with TW_fix.** That is KT24/KT27 restated in
  quasicrystal language; it adds no new invariance principle.
- **Growing tilts** (SH's p^{+0.3k}) destroy Ramanujan, which is why SH fails (iv).

---

## 3. The dictionary

Conventions:
- "x-support" is the support of the prime measure Π_F.
- "weights" are c(λ) = Λ_F, with sign, integrality of c/log p, and size.
- "Γ" is the archimedean factor: degree d and conductor q_F, or none.
- "spectral divisor" is div(F) in s. Its t-image is real iff all points lie on Re s = 1/2.
- "temp." asks whether the zero side is a tempered measure on ℝ_t with measure Fourier transform; by Prop 2 this is the
  same as ν_F tempered.
- "u.d." is asked for x-side / t-side.
- "count" is the zero-counting order.
- "QC" lists the quasicrystal notions that apply.

### 3.1 Prime side, archimedean part, and spectral divisor

| object | x-support | weights (sign; integral?; size) | Γ (d, q_F) | spectral divisor (zeros +, poles −) | source |
|---|---|---|---|---|---|
| ζ | {k log p}: arithmetic | Λ = log p > 0; c/log p = 1 ∈ ℤ; bounded by log n | Γ_ℝ(s); d = 1, q = 1 | zeros: on Re 1/2 under RH; pole 1; trivial zeros (absorbed by Γ) | classical |
| EP5 | log of ℕ, all n (not only prime powers; no EP) | real, both signs (2604 negatives for n ≤ 2e5, COMPUTED); non-integral; ≍ n^{β*−1}, β* ≥ 1.011 | Γ_ℂ(s); d = 2, q = 20 | pole 1; ≫ T off-line zeros, β spread over (0.5, 1.01] (ARB boxes; H lists) | H README; S §3.1 |
| EPQ2 | λ ∈ log(m/2^j), a semigroup in log ℚ, locally finite, plus an atom at λ = 0 from 2^{−s} (a(1) = 0) | real, both signs; non-integral | Γ_ℂ(s); d = 2, q = 20 | pole 1; ≫ T off-line zeros; a zero at σ ≈ 2.08 | H README |
| DH | log n, 5 ∤ n | real, both signs (33989 negatives of 2e5, COMPUTED); non-integral (κ irrational); unbounded (zeros in σ > 1, FROM MEMORY for DH) | Γ_ℝ(s+1); d = 1, q = 5 | entire; ≫ T off-line zeros (5 to T = 300, ARB; 84 to T = 2000, float) | H README; PR #740 |
| TW_raw | {k log p} | Λ(1 − 2Re p^{k(ρ0−1)}): real; non-integral; > 0 except at p = 23, 53 (k = 1) (ARB, T) | **none**: no FE (ARB, TW(1 − ρ̄0) ≠ 0) | ζ's zeros; ρ0, ρ̄0 (ARB); poles 1, ρ_ζ + ρ0 − 1, ρ_ζ + ρ̄0 − 1 (Re 0.35 under RH; Re < 0.85 unconditionally), ρ0 − 1 − 2k | B §3.1; S §3.4 |
| TW_fix | {k log p} | as TW_raw but weight 1 for p < 101.6: all > 0; non-integral | none | as TW_raw, plus pole lattices at ρ0 − 1 + 2πik/log p (Re −0.15) for the 26 primes p < 101.6: crystals | B; fakes_library |
| TWI | {k log p} (primes with m_p ≠ 0) | m_p log p, m_p ∈ {0, 1, 2}: ≥ 0, **integral**, random | none | a.s.: ρ0, ρ̄0 and ζ's zeros in Re s > β0/2; divisor undefined further left (natural boundary CONJECTURED, D1 §C) | B §3.2 (Lemma L GAP) |
| ZP | {k log p} | Λ, except c(2^k) = log 2·(1 − α^k − β^k), with α, β = 1.770, 1.130; non-integral (c = 2.9); size (2^k)^{0.824}; negative at powers of 2 | Γ_ℝ(s); d = 1, q = 4 | ζ's zeros + **two periodic rows** log₂α + 2πik/log 2 (Re 0.82388) and log₂β + … (Re 0.17612); pole 1 | S §3.2 (ARB) |
| ZP5 | {k log p} | Λ, except c(5^k)/log 5 = 1 − α^k − β^k ∈ **ℤ**, with α + β = αβ = 5; sign-indefinite (negative); ≍ 5^{0.799k} | Γ_ℝ; d = 1, q = 25 | ζ's zeros + periodic rows at Re 0.79899 / 0.20101; pole 1 | S §3.0 (ARB) |
| SH | {k log p}, p odd | χ₋₄(p^k) log p·2cosh(0.3 k log p): sign χ; non-integral; size p^{0.3k} (Ramanujan fails) | Γ_ℝ(s+1.3)Γ_ℝ(s+0.7); d = 2, q = 16, μ = (1 ± 0.3)/2 | entire; zeros ρ_L ± 0.3: two translated copies of L(χ₋₄)'s spectrum, all off-line under GRH(χ₋₄) | S §3.3 (ARB) |
| SYM | {k log p} | Λ(1 − 2Re p^{k(ρ0−1)} − 2Re p^{k(1−ρ0)}): real; non-integral; ≍ p^{0.15k} | Γ-**ratio**, degree −3 (non-Selberg) | ζ's zeros; ρ0, ρ̄0, 2 − ρ0, 2 − ρ̄0; poles 1, ρ_ζ ± (1 − ρ0) and conjugates (Re 0.35 / 0.65 under RH) | S §3.5 (ARB) |
| FF (genus-2 fake, q = 3) | (log 3)ℕ: **a lattice** | c(k log 3)/log 3 = N_k = 3^k + 1 − p_k = 2, 24, 56, 36, 2, 702, …: **positive integers** (Lemma G0, §4.2); size 3^k | **none** (degree 0; χ = 3^{2(1/2−s)}, q_F = 9) | periodic: zeros at Re 0.874792 / 0.125208, Im ±1.184895 + 5.719202k (4 per period); poles on Re 0 and Re 1, Im 5.719202k | E §3.3 (ARB roots) |
| H = ζ·P_fake(3^{−s}) | {k log p} | Λ, except c(3^k)/log 3 = 1 − p_k ∈ ℤ, sign-indefinite (−1 at k = 1); ≍ 3^{0.875k} | Γ_ℝ; d = 1, q_F = 81 | ζ's zeros + FF's periodic zero rows; pole 1 | D2 §3.2 |
| N8 | [v0, ∞) continuous, v0 = log 103 | density e^{x} − 2e^{0.85x}cos(γ0 x) > 0 on [v0, ∞); a.c., no atoms | none | **finite**: pole 1, zeros ρ0, ρ̄0 only (ARB, T) | LEAD_NOTES N8 |
| ζ_A (D1 §B.3) | atoms at v_j with cell length exp(−e^{v_j}): locally finite, super-exponentially dense, non-arithmetic | real, > 0, non-integral (cell masses) | none | as N8 (e^{H} entire, zero-free) | D1 §B.3 (PROVED, sketch) |
| BZ | log P_j (random reals, one per unit w-mass) and powers; gaps down to 5e−14 | 1 per point, ∈ ℤ, > 0 (Beurling) | none | in σ > 1/2: pole 1, zeros ρ, ρ̄ only (PROVED, every realisation); undefined for σ ≤ 1/2 | H README §3 |
| DMV | random real Beurling primes | 1 per point, > 0 | none | infinitely many zeros on σ = 1 − a/log(|t|+2) (CITED-READ via Broucke §6.2); divisor known only in a half-plane | H README §3 |
| **G = ζ·Z_fake(3^{−s})** (new, §4.2) | {k log p} | Λ, except c(3^k)/log 3 = 1 + N_k ∈ ℤ_{>0}: **all weights positive integers × log p** | Γ_ℝ; d = 1, q_F = 9 | ζ's zeros + FF's periodic zero rows; poles: double at 1, simple at 1 + 2πik/log 3 (k ≠ 0) and at 2πik/log 3 | here (PROVED + COMPUTED) |

### 3.2 Quasicrystal properties

| object | zero side: tempered measure on ℝ_t? (⇔ ν_F tempered, Prop 2) | u.d. x / t | count N(T) | crystalline / FQ / Meyer / LO | in 𝒬 (§1.4)? |
|---|---|---|---|---|---|
| ζ | under RH: yes; μ̂ = atoms + smooth (Prop 1) | no / no | (1/2π) T log T | no / no / no / hypotheses fail (§1.3) | ⇔ RH |
| EP5, EPQ2 | no: spectrum off ℝ; ν_F grows like e^{(β*−1/2)x} | no / no | (1/π) T log T (EPQ2: minus T log 2/π) | no / no / no / fail | no |
| DH | no | no / no | (1/2π) T log T | no | no |
| TW_raw, TW_fix | no (ρ0); the poles at Re 0.35 do not affect x > 0 | no / no | N_ζ(T) + 2 off-line zeros; ≍ T log T poles at Re 0.35 | no | no |
| TWI | no; the divisor is only defined on Re > β0/2 | no / no | as TW, a.s. | no | no |
| ZP, ZP5, H | no: rows at β = ϑ | no / no (ζ part); each row is u.d. | ζ's + ≍ T per row | no; each row ↔ an exponentially tilted Dirac comb on (log q)ℕ by Poisson (§3.3) | no |
| SH | no: the whole spectrum is on Im γ = ∓0.3 | no / no | (1/π) T log T, ≍ 100% off-line (under GRH(χ₋₄)) | no | no |
| SYM | no | no / no | N_ζ + 4 zeros; ≍ T log T poles at Re 0.35, 0.65 | no | no |
| FF | no: complex nodes, u.d. in ℂ | **yes / yes (in ℂ)** | ≍ T (4 per 5.7192) | the degree-0 Olevskii–Ulanovskii Thm 1(i) case: complex u.d. nodes, entire test functions, spectral weights e^{(β−1/2)x}·N_k unbounded. The true curve G2_F3 (RH by Weil) is a genuine generalized Dirac comb: FQ, Lev–Olevskii applies | no; the true curve is in it |
| N8, ζ_A | no (2 off-line points; ν_F ∋ −2e^{0.35x}cos(γ0 x)) | N8: continuous; ζ_A: no / finite | 2 zeros | no (x-side not atomic, or not u.d.) | no |
| BZ, DMV | no | no / no | BZ: 2; DMV: ≫ near σ = 1 | no | no |
| G | no | no / no | ζ's + ≍ T periodic | no | no |

### 3.3 Two exact identities behind the table (PROVED)

**Periodic rows ↔ combs (Poisson).**
- A row of zeros s_k = λ0 + 2πik/log q, k ∈ ℤ, contributes Σ_k e^{(s_k − 1/2)x} = e^{(λ0−1/2)x} Σ_k e^{2πikx/log q}
  to the x-side.
- By Poisson this is e^{(λ0−1/2)x}·log q·Σ_m δ(x − m log q).
- So a periodic off-line row is *exactly* a Dirac comb on (log q)ℤ, tilted by e^{(λ0−1/2)x}. This is the FF fake, the
  numerator of ZP / ZP5 / H, and G's graft.
- An on-line row (λ0 = 1/2, the true-curve case) is an untilted comb. That is the Lev–Olevskii / Theorem A crystal.

**The twist tilt.** Prop 4: TW's prime-side multiplier 1 − 2e^{(β0−1)x}cos(γ0x) is the Fourier-side image of the two
spectral translates by ρ0 − 1 and ρ̄0 − 1.

---

## 4. The key question

Which quasicrystal-type property P holds for ζ under RH and fails for every fake with an off-line zero?

### 4.1 Candidates, classified

The classes are: (0) fails for ζ itself; (i) shared with a fake; (ii) ⇔ RH; (iii) neither.

| # | property P | ζ under RH | shared with (certified fakes) | class | kill tests that already cover it |
|---|---|---|---|---|---|
| 1 | crystalline (μ, μ̂ both atomic, locally finite) | **fails** (§1.3) | true curves; KS / OU degree-0 measures | (0) | KT15(b) (u.a.p. objects: no zeros or ≫ T), KT30 (degree-0 exclusion redundant) |
| 2 | Fourier quasicrystal (\|μ\|, \|μ̂\| tempered) | **fails** (§1.3; KS, CITED-READ) | as 1 | (0) | as 1 |
| 3 | u.d. support and spectrum (Lev–Olevskii) | fails (Prop 3(a)) | FF (complex nodes) | (0) | KT30 via Prop 3(b) and Theorem A |
| 4 | Meyer-set spectrum | fails | FF rows; ZP / ZP5 / H rows individually | (0) | KT30 |
| 5 | unit masses + translation-bounded \|μ̂\| (Meyer's theorem) | fails (\|μ̂\| not translation bounded) | none relevant | (0) | KT15(b) |
| 6 | class 𝒬 (Guinand–Arias de Reyna): spectrum real, μ̂ = discrete + smooth | holds | none (each fake has an off-line zero) | **(ii)** by definition (§1.4) | KT1 (the answer inserted); KT13 |
| 7 | ν_F tempered, i.e. ψ_F(y) − ry ≪ y^{1/2+ε} | holds | none | **(ii)** (Prop 2) | classical RH ⇔ ψ = x + O(x^{1/2+ε}); KT1 |
| 8 | the explicit-formula distribution is positive definite | holds | none | **(ii)** (Weil's criterion; paper §2) | KT1, KT11 (exactness, margin e^{−57L²}) |
| 9 | atomic part of μ̂ on the arithmetic set {±k log p} | holds | TW_raw/fix, TWI, ZP, ZP5, H, SH, SYM, G | (i) | KT24 (TW: integer frequencies), KT27 |
| 10 | one-signed Bragg atoms (Λ_F ≥ 0) | holds | TW_fix, TWI, FF, N8, ζ_A, BZ, DMV, G | (i) | KT27 (a(n) ≥ 0 and Λ_F ≥ 0 on its list), KT21 (positivity–growth reach), KT33 |
| 11 | integer multiplicities, c/log p ∈ ℤ | holds | TWI (cond.), ZP5, H, FF, BZ, G | (i) | KT24 (TWI), KT3 (FK5), KT26 ϑ-addendum (ZP5, H) |
| 12 | 10 + 11: positive integer comb | holds | TWI (cond. RH + Lemma L), FF, BZ, G | (i) | KT24, KT3 |
| 13 | absolutely continuous archimedean part of positive degree (Γ-FE) | holds | DH, EP5, EPQ2, ZP, ZP5, H, SH, G | (i) | KT4 (DH and L(s, χ₅) have identical Γ), KT30 |
| 14 | spectral density (d/2π) T log T, matched to the archimedean part | holds | DH, EP5, EPQ2, ZP, ZP5, H, SH, G, and TW / SYM (zeros) | (i) | KT4, D2 §4 item 2 |
| 15 | off-line part of the spectrum has density zero (N(σ, T) = o(T)) | holds (density theorem) | TW, TWI, SYM, N8, ζ_A, BZ | (i) | KT27, KT28 (isolation), KT19 |
| 16 | 10 + 13 + discrete spectrum: the Selberg-trace-formula shape (positive geometric side + continuous identity term + discrete spectrum) | holds | no library fake. **Selberg zeta functions with an exceptional eigenvalue** (FROM MEMORY; confounded by order 2 and non-arithmetic lengths, as in gate0 and E's table) | (i), conditional on a FROM MEMORY calibrator | KT14 polygon; E's ingredient table row "FE + EP + density, no integrality" |
| 17 | 9 + 12 + 13 + one pole + Ramanujan (**P\***) | holds | **none known** | **(iii) formally** | KT26 (silent region: P\* ⊃ every Dedekind zeta ζ_K); KT27 escape clause; §4.2 |
| 17′ | P\* without "one pole" and Ramanujan | holds | **G** (§4.2) | (i) | KT26 calibration set, refined (§5): the positivity/single-pole trade-off, complementary to H |

### 4.2 Hunting the bug in the only (iii) entry

**What P\* says.**
- The prime side is Σ_{p,k} m_{p,k} log p·δ_{k log p}, with m_{p,k} ∈ ℤ_{≥0}. Equivalently, F is an Euler product
  over the rational primes whose von Mangoldt weights are non-negative integer multiples of log p.
- The continuous part is the Fourier transform of a positive-degree Γ-factor.
- F has a single pole, and Ramanujan holds.

**Why it is not new.**
- P\* is "integer coefficients + Γ-FE + EP", which is WALL-3 gate0's uncalibrated core (bb's wording: integer
  coefficients, or a Γ-FE, or (F) at θ ≤ 0.382).
- It is inside the Selberg-type world: every ζ_K (Λ_{ζ_K}(p^k) = log p·Σ_{𝔭|p, f_𝔭|k} f_𝔭 ∈ ℤ_{≥0}·log p)
  satisfies it. ("Products of ζ_K" is dropped after review: a product has a pole of order ≥ 2 at s = 1, which
  violates the single-pole clause in the sense G is judged by.)
- A mechanism deriving the empty step from P\* + density would prove GRH for every ζ_K whose density is known: all
  quadratic and abelian K (S §2.2(c)). By KT26 that is a bug unless the step that fails for a hypothetical bad ζ_K is
  named, and calibration is silent there.
- The quasicrystal literature read here never uses integrality of the weights except as "finitely many values" (Meyer's
  theorem). That needs |μ̂| translation-bounded, which ζ violates (§1.3). So the lens adds no new way to *use* P\*.

**Does any fake come close?** Yes: dropping two clauses, single pole and Ramanujan, gives a refuter. (G also breaks
ϑ < 1/2, which P\* does not list.)

**The object** (PROVED, elementary; COMPUTED in `q1_dictionary.py` part 3). G(s) := ζ(s)·Z_fake(3^{−s}), with
Z_fake(T) = P(T)/((1−T)(1−3T)), P = 1 − 2T + 9T² − 6T³ + 9T⁴ (WALL-3 E, bb-verified, T-certified).
- **FE.** Λ_G(s) = π^{−s/2}Γ(s/2)·3^{s}G(s) = Λ_G(1 − s), since 3^{(g−1)s}Z(3^{−s}) is FE-symmetric for g = 2.
  COMPUTED: |Λ_G(s)/Λ_G(1−s) − 1| ≤ 2.7e−30 at three points.
- **Euler product over ℚ with positive integer weights.** −G'/G = Σ Λ(n)n^{−s} + log 3·Σ_k N_k 3^{−ks}. So
  c(3^k)/log 3 = 1 + N_k = 3, 25, 57, 37, 3, 703, … ∈ ℤ_{>0}, and c(p^k)/log p = 1 for p ≠ 3.
  - Positivity for every k is **Lemma G0** below. (The earlier one-line justification is superseded: see "Review
    applied (bb, early)".)
  - **Lemma G0 (PROVED; the inputs are E's ARB root moduli and exact integer arithmetic).** N_m = 3^m + 1 − p_m ≥ 2 for
    every m ≥ 1, where p_m = Σ_{i≤4} α_i^m are the power sums of P's inverse roots. These N_m are the point counts.
    *Proof.*
    1. *Input (ARB, E §3.3; T `E_ff_fake.cert.json`).* The inverse roots form two conjugate pairs, with moduli
       r1 = 2.61445798887572… < 2.6145 and r2 = 1.14746536864035… < 1.1475.
    2. *Large m.* |p_m| ≤ 2r1^m + 2r2^m. The ratio f(m) := [2(2.6145/3)^m + 2(1.1475/3)^m] is decreasing in m. At m = 6,
       f(6) ≤ 2·319.5/729 + 2·2.29/729 < 0.885 < 1. So |p_m| < 3^m for every m ≥ 6, hence N_m ≥ 2.
       - Then N_m > 1. Since p_m ∈ ℤ (Newton's identities on P's integer coefficients), N_m is an integer, so N_m ≥ 2.
       - The cruder bound |p_m| ≤ 4r1^m (the lead's relay) needs 3^{0.125208m} > 4, i.e. m > 10.08, so m ≥ 11, not 9.
    3. *Small m.* For m ≤ 10, p_m is computed exactly from Newton's identities on the integer coefficients of P. The
       values are N_m = 2, 24, 56, 36, 2, 702, 3782, 8964, 12152, 32184, all ≥ 2 (COMPUTED, exact integer arithmetic).
       This covers m ≤ 5, and it overlaps step 2 on m = 6–10 as a cross-check.
    4. *Hence* G's weights at 3 are 1 + N_m ≥ 3 for every m. ∎
    - *Independent second route (PROVED).* N_m = Σ_{d|m} d·n_d, the standard relation between point counts and place
      counts for Z = Π_d (1 − T^d)^{−n_d}: take −T d/dT log Z. With E's EXACT n_d ≥ 0 for all d, this gives N_m ≥ 0
      directly. Lemma G0 does not rely on it.
    - Exact N_m are also ≥ 2 for every m ≤ 40 (COMPUTED). The minimum value 2 is attained at m = 1 and m = 5.
  - The coefficients of G are non-negative integers, since ζ and Z = Π(1 − T^d)^{−n_d} both have them.
- **Off-line zero.** s0 = 0.874791603842524 − 1.18489515311715i, with its conjugate and the periodic row.
  - COMPUTED: |G(s0)| = 4e−32, |ζ(s0)| = 0.891, and |G(s0 + 1e−8)|/1e−8 = 1.165, so the zero is simple.
  - **ARB (track T, ACCEPTED; `wall3/T/certs/Q1_G.cert.json`, script scripts/q1_G.py; arb_fakes, Arda main
    2dfc6eeee, used as a callable).**
    - The box [0.8747, 0.8749] × [1.1848, 1.1850] and its conjugate each have winding exactly 1, at 128 and 192 bits.
    - [3/5, 19/20] × [1/20, 13] holds exactly 5 zeros: the P-rows at Im ≈ 1.185, 4.534, 6.904, 10.253, 12.623, and no
      ζ zeros.
    - The FE ball Λ(s) − Λ(1 − s) contains 0 at 0.3+7.1i, 0.9+23.4i, 0.874+1.18i and 2+5i, with relative widths
      ≤ 2e−12.
    - P's own facts (Arb root moduli, exact n_d ≥ 0, KERNEL decide on n_1..n_12) are in E_ff_fake.cert.json.
- **What it lacks.**
  - **(ii):** poles at 1 (double) and at 1 + 2πik/log 3, 2πik/log 3 (k ≠ 0). COMPUTED: |G| = 1.5e6 at 1e−6 from
    1 + 2πi/log 3.
  - **Ramanujan:** a(3^k) ≍ 3^k.
  - **ϑ < 1/2:** b(3^k) = (1 + N_k)/k ≍ 3^k/k.
  - **Density:** ≍ T off-line zeros.
  - **(R):** ψ_G(y) − y carries y × (a periodic function of log y), from the pole row.
- **G versus D2's H = ζ·P_fake(3^{−s}): the distinction, stated explicitly (lead's request).**
  - Both graft E's fake onto ζ at the prime 3, but they keep different parts of it:
    - **G keeps the fake's full local zeta** Z_fake = P(T)/((1 − T)(1 − 3T)). Its local factor at 3 is
      P(T)/((1 − T)²(1 − 3T)).
    - **H keeps only the numerator.** Its local factor at 3 is P(T)/(1 − T).
  - Their weights at 3 differ by exactly the denominator's 1 + 3^k:
    - H: c(3^k)/log 3 = 1 − p_k, sign-indefinite (−1 at k = 1);
    - G: 1 + (3^k + 1 − p_k) = 1 + N_k > 0.
  - The 3^k term is what makes the weights positive, since it dominates |p_k| ≤ 4·2.614^k. It is also the pole row
    T = 1/3, i.e. Re s = 1. The extra 1 is the pole row on Re s = 0.
  - So **G gains positive integer Λ-weights and loses the single pole, and H keeps the single pole and loses
    positivity.** Both keep the Γ_ℝ FE, integer coefficients, the off-line zero rows at β = 0.874792, and the failures
    of ϑ < 1/2 and density.
- **Lemma G1 (PROVED (elementary); checked in-session by bb). The trade-off is forced for single-prime grafts.**
  - *Setting.*
    - Let F = ζ(s)·L(q^{−s}), where L is a power series with L(0) = 1, convergent near 0.
    - Write the full local factor at q as R(T) = L(T)/(1 − T), T = q^{−s}.
    - Suppose F has a zero at s0 with Re s0 = β > 1/2 coming from L, i.e. L(q^{−s0}) = 0, and suppose the prime-side
      weights at q are all ≥ 0.
  - *Conclusion.* F has a row of singularities at s = σ_R + 2πik/log q (k ∈ ℤ), with σ_R ≥ β. So axiom (ii) fails:
    - if L is rational (or meromorphic near the point T = ρ below), these are poles, ≍ T of them up to height T;
    - otherwise, an essential singularity or a natural boundary at T = ρ also breaks (ii), since F then has no
      meromorphic continuation across Re s = σ_R.
  - *Proof.*
    1. Weights ≥ 0 means log R(T) = Σ_k w_k T^k/k with all w_k ≥ 0.
    2. Let ρ be the radius of convergence of log R. Pringsheim: T = ρ is a singularity of log R. Since L(T0) = 0 at
       T0 = q^{−s0} with |T0| = q^{−β} < 1, log R is singular at T0, so ρ ≤ q^{−β}.
    3. On [0, ρ), R = exp(Σ w_k T^k/k) ≥ 1, so R has no zero at T = ρ. The singularity at ρ is therefore a pole of R
       (if R is meromorphic there) or worse.
    4. Since R(q^{−s}) is iT0-periodic in s with T0 = 2π/log q, that one singularity is the row
       s = σ_R + 2πik/log q, with σ_R := −log_q ρ ≥ β > 1/2.
    5. Since ρ < 1, the row is not ζ's single pole at T = 1. ∎
  - *Remark (redundant, kept for the record).* A Cesàro mean of w_kρ^k over the singularities on |T| = ρ gives the same
    conclusion: (pole multiplicity at ρ) ≥ (zero multiplicity at ρ). Step 3 makes it unnecessary.
  - *Cancellation (bb).* In F = ζ·L(q^{−s}), the row's poles could be cancelled only by zeros of ζ at the same points.
    - For 1/2 < σ_R < 1, the density theorem N_ζ(σ, T) = o(T) means ζ cancels only o(T) of the ≍ T row poles up to
      height T.
    - For σ_R ≥ 1 there is no cancellation at all, since ζ(1 + it) ≠ 0 and ζ ≠ 0 on Re s > 1.
    - So infinitely many poles survive in every case.
  - For G: ρ = 1/3, so σ_R = 1, with no cancellation; the row's k = 0 member doubles ζ's pole at s = 1.
  - So within single-prime grafts, "Λ ≥ 0 + an off-line zero" forces an infinite pole row (or worse) at Re ≥ β.
  - The row in turn forces a(q^k) ≍ q^{kσ_R} with σ_R > 1/2, and b(q^k) of the same size. So **single pole, Ramanujan
    or ϑ < 1/2: any one of them excludes single-prime grafts.** No one clause is singled out (corrected after review).
  - The same argument works for finitely many grafted primes, prime by prime. It says nothing about non-graft objects.
- **Reading.** Positivity *and* integrality of the Bragg atoms, together with a positive-degree Γ-FE and an Euler
  product over the rational primes, do not force RH. The off-line zeros are bought with a periodic row of poles on
  Re s = 1, i.e. a second, untempered comb of weight ≍ e^{x} on (log 3)ℕ.
  - The H-graft (D2) keeps one pole but loses positivity. G keeps positivity but loses the single pole. Both also
    fail Ramanujan and ϑ < 1/2.
  - **Single pole, Ramanujan or ϑ < 1/2: any one excludes single-prime grafts (cf. Lemma G1).** That, not one
    privileged clause, is what P\* uses against grafts beyond the formal triple (corrected after review).
  - G's facts were re-checked by bb: FE to 3e−41; N_m ≥ 2 and n_d ≥ 0 exact to m, d = 200 (n_5 = 0 the only zero);
    |ζ(s0)| = 0.891; pole rows on Re 1 and Re 0; a(3^k)/3^k → P(1/3)/(2/3) = 11/6.
  - (In S, ϑ < 1/2 already excludes G and H. G's contribution is that positivity of Λ does not rescue the formal
    triple + Γ either.)
  - Novelty is not claimed. G is the obvious combination of E's fake with D2's graft.

**After the hunt.** P\* stays (iii) only in the sense that no calibrator exists. That is KT26's built-in silence and the
WALL-3/4 uncalibrated core. **It is not a quasicrystal property, and the quasicrystal theorems read here never use it.**
So the honest classification of the lens is: (0) for every genuine quasicrystal notion, (ii) for the notions ζ
satisfies only under RH, and (i) for every structural property. **NO.**

### 4.3 What this means for Dyson's route (SPECULATIVE framing, FROM MEMORY attribution)

- A classification of 1-D Fourier quasicrystals cannot contain ζ's zeros under the standard definitions (§1.3).
- A classification of the larger class 𝒬 would contain ζ's zeros only under RH (§1.4). To be a route to
  RH it would have to produce μ_ζ from data *not* involving the zeros, i.e. from the prime side.
- On the prime side the only ζ-specific data are the arithmetic support, integral positive weights and the
  archimedean term (#9–#14, #17). Each of these, except the conjunction P\*, is carried by a certified fake.
- Prop 4 explains why the twists are invisible to any classification of prime measures that is stable under
  decaying perturbations Π ↦ Π·(1 + O(e^{−δx})).

---

## 5. Kill test KT43 (number assigned by the lead, 2026-10-15)

**KT43 (quasicrystal restatement test).**
- *Scope.* Any mechanism that derives the empty step, or RH, from a property P of the explicit-formula Fourier pair
  (zero divisor ↔ prime measure + archimedean part).
- *Dead if* any of the following holds.
  - (a) P is crystalline / FQ / u.d.-spectrum / Meyer-type. It fails for ζ (§1.3, Prop 3), and the objects that have
    it are degree 0 (KT30, KT15(b)).
  - (b) P implies "spectral divisor ⊂ ℝ_t", or tempering of the normalised prime side minus its pole term. That is
    GRH_F (Prop 2; KT1).
  - (c) P is a property of the prime measure alone, and it is stable under Π_F ↦ Π_F·(1 + O(e^{−δx})) with finitely
    many changes at small x (Prop 4). TW_fix then has P.
    - Any P involving the Γ-FE escapes (c) trivially, because TW_fix has no FE. Such P are handled by (d) and by KT4,
      KT26 and KT30.
  - (d) P is implied by a conjunction of (i)-rows of §4.1 that are all held by a single named fake. That fake has P.
- *Escape clause.* A surviving P must use the conjunction P\* (arithmetic support, integer non-negative weights,
  positive-degree Γ-FE, single pole, Ramanujan) jointly. No single fake holds every row of P\*, so (d) does not
  apply to it.
  - G = ζ·Z_fake(3^{−s}) has everything except {single pole, Ramanujan, ϑ < 1/2}.
  - So a surviving P must name which of these three it uses, and where.

  This escape is KT26's silent region and the WALL-3/4 uncalibrated core, restated.
- *Calibration.* The library entries of §3, plus G. G is not yet registered in `fakes_library`; its zero boxes are ARB
  (T, Q1_G.cert.json).
- *Kills no theorem.*
  - Lev–Olevskii, Kurasov–Sarnak and Olevskii–Ulanovskii are about degree-0 / Dirichlet-polynomial objects and say
    nothing about ζ.
  - The Weil / Guinand explicit formula is a theorem. KT43 only denies that its Fourier-pair *structure* separates ζ
    from the fakes.
- *It refutes only.*

**Addendum for KT26** (lead's call; reframed per bb).
- G is **a refinement of KT26's calibration set, not a new obstruction.**
- It sits next to S's ϑ-calibrators ZP and ZP5 and D2's H.
- It records the **positivity versus single-pole trade-off** (Lemma G1):
  - H keeps one pole and loses Λ ≥ 0;
  - G keeps Λ ≥ 0 (with integer weights) and loses the single pole.
- Both break ϑ < 1/2 and density. KT26's own conclusion is unchanged.

---

## 6. What is not established

- Prop 2's converse direction for objects outside S♯ needs the partial-fraction bound for F'/F. It holds for TW
  under RH; for TWI, BZ and DMV the divisor is only defined in a half-plane.
- The Paley–Wiener–Schwartz characterisation is FROM MEMORY (standard).
- DH having zeros in σ > 1 is FROM MEMORY (classical for Davenport–Heilbronn-type combinations). Nothing depends on it.
- The Selberg-zeta row (#16) is FROM MEMORY and confounded.
- G's zero boxes, its 5-zero count and its FE are ARB (T, Q1_G.cert.json). Lemma G0's inputs are E's ARB moduli and exact integers.
- Primary sources for Meyer's theorem, unit-mass FQs, Lee–Yang FQs and Dyson are Q2's, and were not read here.
- Nothing about ζ's zeros. Nothing here is progress on RH.

## 7. Reproduce

```sh
cd wall6/Q1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 q1_dictionary.py > out/q1_dictionary.txt    # ~30 s; harness read-only; numpy + mpmath
```

No Lean, no git. No harness, Telperion or fake-library file was modified; the fake library was only read, from branch
telperion/fake-library.

## Lead notes applied (2026-10-15)

Pre-change copy: `out/dictionary_pre_kt43.md`.
1. The kill test is renumbered KT37 → **KT43**. KT37 belongs to WALL-5, and Q2 holds KT38–42.
2. §4.2 now records the G versus H distinction explicitly: G keeps the fake's full local zeta and H only its numerator.
   That is why G gains positive integer Λ-weights and loses the single pole. Lemma G1 (Pringsheim) shows the
   trade-off is forced for single-prime rational grafts.
3. An Arb zero box for G is requested in `T_REQUEST.md` (boxes at 0.8748 ± 1.1849i with poles declared, a 5-zero
   count, an FE ball check). wall3-T-telperion has been notified. Everything else is held for bb's review.

## Review applied (bb, early) (2026-10-15)

Relayed by the lead. The full review is pending at [auditor's tree]/review_wall6_Q1/. Pre-change copy:
`out/dictionary_pre_bb_early.md`.

1. **Positivity of G's Λ-weights is now a PROVED lemma (Lemma G0, §4.2).**
   - bb's point is right: the weights at 3^m are the point counts N_m = 3^m + 1 − p_m, not place counts. N_5 = 2 is close
     to 0, so the earlier one-line "n_d ≥ 0, so N_k ≥ 0" was not presented as a proof. It is now an independent second
     route via N_m = Σ_{d|m} d·n_d.
   - Lemma G0 uses E's ARB root moduli: |p_m| ≤ 2r1^m + 2r2^m < 3^m for m ≥ 6. Exact integer N_m cover m ≤ 10.
   - **Correction to the relayed threshold:** the crude bound 4·r1^m < 3^m needs m ≥ 11, not m ≥ 9, since
     3^{0.125208·9} = 3.45 < 4. The sharper two-pair bound gives m ≥ 6. Either way the exact check covers the gap.
   - Result: 1 + N_m ≥ 3 for every m.
2. **Framing.** G is now presented, in §0 item 5, §4.1 row 17′ and §5, as a refinement of KT26's calibration set: the
   positivity versus single-pole trade-off, complementary to D2's H. It is not a new obstruction. KT43 is unchanged.
3. **Lemma G1 (bb in-session check: CORRECT). Three edits.**
   - (a) The Cesàro/circle step is marked redundant. The proof is now Pringsheim + "R ≥ 1 on [0, ρ), so no zero at ρ",
     which gives a pole or worse.
   - (b) A cancellation line is added: for 1/2 < σ_R < 1, ζ's zeros cancel only o(T) of the ≍ T row poles (density); for
     σ_R ≥ 1 there is none.
   - (c) "L rational" is dropped. A remark covers the non-rational case: an essential singularity or a natural boundary at
     ρ also breaks (ii).
   - The label is now "PROVED (elementary); checked in-session by bb". Pre-change copy: `out/dictionary_pre_G1edits.md`.
4. **G is certified (ARB, track T, Q1_G.cert.json):** winding-1 boxes, an exact count of 5, and the FE balls. §4.2 and §6
   are updated.
5. **N_m positivity for all m.** Lemma G0, entered in round 1 above, covers every m: dominance from m ≥ 6 (sharp) or m ≥ 11
   (crude 4r1^m; the relayed "m ≥ 9" is off by two, as noted in item 1), plus the exact check for m ≤ 10. So the interim
   wording "checked for m ≤ 6" is not needed.

## Review applied (bb referee) (2026-10-15)

Source: `[auditor's tree]/review_wall6_Q1/REVIEW_wall6_Q1_2026-10-15.md` (AI review by session bb, not a human
referee). It judged sha256 04c77c11…, and re-ran the script byte-identically. **The verdict NO stands.** Pre-change copy:
`out/dictionary_pre_bbreferee.md`.

1. **Prop 2.**
   - Attribution is split: (a) tempered ⇒ GRH_F is ELEMENTARY (the easy half of the Laplace characterisation plus
     uniqueness of continuation). (b) GRH_F ⇒ tempered is the genuine PWS / Schwartz–Vladimirov direction and needs
     finite order, the FE and the local zero count.
   - **Prior art cited (REQUIRED):** Arias de Reyna, arXiv 2402.10604, Thm 3, downloaded to refs/ and read (CITED-READ).
     It proves the ζ case and proposes the same quasicrystal definition. Prop 2 is now presented as its GRH_F
     generalisation, and §1.4's class is credited to him.
   - The class is renamed from "Guinand class G" to "class 𝒬", to avoid a collision with the calibrator G.
   - A note is added that row 7's ψ form is equivalent only through GRH_F.
2. **Prop 4.**
   - Sign corrected: TW's c = 1 − ρ0 has Re c = +0.15.
   - TW is now described as a decaying *perturbation* Π_ζ·(1 + O(e^{−δx})) of ζ's comb, not a tilt.
   - The claim "preserves every prime-side property" is restricted to support, eventual sign, local finiteness and
     counting. It is stated that integrality, the Γ-FE and the spectral side are not preserved.
   - Framed as KT24/KT27 in quasicrystal language, not a new invariance principle. Updated in §0 item 4, §2.3 and §4.3.
3. **G.** bb's re-checked facts are recorded: FE to 3e−41; N_m ≥ 2 and n_d ≥ 0 exact to 200; |ζ(s0)| = 0.891; pole rows
   on Re 1 and Re 0; a(3^k)/3^k → 11/6. "The single-pole clause is load-bearing" is replaced everywhere (§0 item 5,
   Lemma G1's corollary, §4.2 Reading) by "single pole, Ramanujan or ϑ < 1/2: any one excludes single-prime grafts
   (cf. Lemma G1)". §0's description of P\* now includes Ramanujan and defines "single pole" as simple at s = 1.
   "Drop the single-pole clause" is corrected to "drop the single-pole and Ramanujan clauses" (§0, §4.2).
4. **P\*.** "As do products of ζ_K" is dropped (a product has a double pole); the text says "every ζ_K".
5. **Duality numerics.** ζ's O(1/T0) offset is the pole term plus the archimedean term, varying 0.003–0.014, not the
   pole term alone. The check is labelled a consistency check on the zero lists, and the on/off split as non-canonical.
6. **KT43 reworded (REQUIRED).**
   - (c) now refers to properties of the prime measure alone, stable under Π_F ↦ Π_F·(1 + O(e^{−δx})) with finitely
     many changes (no sign or tilt claim). P involving the Γ-FE are routed to (d) and KT4/KT26/KT30.
   - (d) now reads "implied by a conjunction of (i)-rows all held by a single named fake". This removes the
     contradiction with the escape clause, since no single fake holds all of P\*.
   - Escape clause: "G has everything except {single pole, Ramanujan, ϑ < 1/2}; a surviving P must name which of these
     it uses and where."

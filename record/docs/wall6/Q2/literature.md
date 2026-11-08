# WALL-6 Q2: crystalline measures and Fourier quasicrystals, and what they can say about ζ

2026-10-15. Track Q2 (AI agent wall6-Q2). Lead: session e4. Auditor: bb, via the lead. All AI work, not
yet audited. conjecture1_proved = False. **This is not progress on RH.**

**Verdict: NO for the quasicrystal-classification route as a source of a new (iii) input.** Every theorem found falls
into one of three groups:
- its hypotheses fail for ζ even under RH;
- it takes as input a measure already supported on R, so using it for RH is circular;
- it is an explicit restatement of RH.

One published "proof of RH" in this area (Shaughnessy) was read and has fatal errors (§6). No category-(iii) input was
found. Kill tests KT38–KT42 are in §8 (numbers assigned by the lead, 2026-10-15).

Saved sources: `wall6/Q2/refs/` (arXiv PDFs and their `pdftotext -layout` outputs, named by arXiv id, plus
`dyson_birds_frogs.{pdf,txt}`).

Label conventions follow wall3/PLAN.md §Rules. "CITED-READ" means I read the stated part of the primary text myself.
For long papers I say which part; I read statements, and proofs only where noted.

---

## 0. Definitions (from the primary sources) and the one fact that does most of the work

**Definitions.** These follow Meyer as quoted by ACV and OU; Lev–Olevskii 1512.08735 §1.1; OU 2009.12810 §1.
- **Crystalline measure (Meyer).** μ is a tempered, discrete (locally finite support Λ) measure on R whose
  distributional Fourier transform μ̂ is also a discrete measure, with locally finite support S.
- **Fourier quasicrystal (FQ; Lev–Olevskii).** A crystalline μ such that |μ| and |μ̂| are also tempered, i.e.
  |μ|([−R,R]) and |μ̂|([−R,R]) grow at most polynomially. Wei 2610.10652 Def. 1.1 uses the same polynomial growth
  condition.
- **Uniformly discrete (u.d.).** inf |λ − λ'| > 0.

**ζ's measure.** Under RH, take μ_ζ = Σ_γ δ_{γ/2π}. The relevant identity is
- F( Σ_γ δ_{γ/2π} − 2ϑ'(2πt) dt ) = −Σ_n Λ(n) n^{−1/2} (δ_{log n} + δ_{−log n}) + 2 cosh(x/2) dx.
- This is Arias de Reyna 2402.10604, Thm 3. CITED-READ, whole paper, proof included.

**Definition of μ_ζ (revised per bb).** μ_ζ := Σ_γ δ_{γ/2π}, the sum over the ordinates of the nontrivial zeros with
multiplicity. It is the measure the explicit formula transforms **only under RH**.
- If RH fails, an off-line zero contributes φ̂ evaluated at a non-real point (a non-real exponential), not φ̂(γ/2π).
- So Σ_γ δ_{γ/2π} is then not the zero side of any Fourier identity. The unconditional zero side is the strip
  measure Σ_ρ δ_{(ρ−1/2)/i} (§5c).
- Accordingly, every statement below about "ζ's zero measure" is **under RH (and a fortiori)**.
  - If RH fails, the zero side is not even a measure on R, so ζ is trivially not a crystalline measure or FQ in the
    line sense.

**Fact F0 (PROVED; elementary).**
- **Spectral side.** The statement concerns the atomic measure M := Σ_n Λ(n) n^{−1/2}(δ_{log n} + δ_{−log n}), and is
  **unconditional as a statement about M**.
  - By the PNT and partial summation, Σ_{n≤x} Λ(n)/√n ~ 2√x, so |M|([−R, R]) ~ 4e^{R/2}.
  - Under RH, M is the atomic part of F(μ_ζ − 2ϑ'(2πt)dt). Its a.c. part is mutually singular with it, so the total
    variation of that transform is at least |M|. Hence, **under RH (and a fortiori)**, ζ's spectral side is not a
    tempered |·|-measure.
  - **Source.** Arias de Reyna 2402.10604 p. 2, CITED-READ: the measure Σ Λ(n) n^{−1/2}(δ_{log n} + δ_{−log n})
    "is not a tempered distribution because its mass in the interval [−x, x] is approximately … 4e^{x/2}". His
    Lemma 2 gives Σ_{n≤x} Λ(n)/√n = 2√x + O(log³ x) under RH. The ~ form needs only the PNT.
  - Kurasov–Sarnak p. 1 state the consequence (not an FQ even under RH) without the computation. So F0 is a known
    fact, cited, not new.
- **Zero side (under RH).** μ_ζ is a positive measure with μ_ζ([T, T+1]) ≍ log T, which is unbounded.
  - OU 2009.12810, Prop. 1 (CITED-READ, proof included): if μ ≥ 0 is tempered and μ̂ is a measure with |μ̂| tempered,
    then μ(a, b) ≤ C(1 + b − a).
  - So μ_ζ cannot be an FQ, nor even a positive measure with |μ̂| tempered. This holds independently of the
    a.c. term.
- **Spacing.** Gaps between zeros tend to 0 on average (≈ 2π/log T), and so do the gaps between the log n. Neither
  side is u.d., nor a finite union of u.d. sets.

**Who else says this.**
- Kurasov–Sarnak 2004.05678 p. 1, CITED-READ: Guinand's example from the explicit formula "does not give a Fourier
  quasicrystal, even assuming the Riemann hypothesis".
- Arias de Reyna p. 1, CITED-READ: "Among these Fourier quasi-crystals [KS, OU] there are none corresponding to the
  zeros of the zeta function."

**Consequence.** Every FQ structure theorem below whose hypotheses include
- |μ̂| tempered, or
- u.d. support or spectrum, or
- bounded density / almost-periodic set

**does not apply to ζ, even under RH.** The calibration fakes DH, EP5 and TW have the same failure: zero density
~ log T, and spectral total variation ≥ e^{R/2}. The FF fakes are the exception: they are genuine FQs (finite unions of
translated lattices; §1). So **FQ membership separates the function-field fakes from number-field objects. It does not
separate ζ from DH, EP5 or TW.**
- **The mechanism (revised per bb referee).** Over F_q the pole/archimedean term is itself **atomic on the same
  lattice** as the prime atoms, so it cancels atom by atom.
  - The transform of the FF zero measure is the comb on (log q/2π)Z with weights −Σ_j e^{imθ_j}, bounded by 2g.
  - It is not the positive integer comb N_m = q^m + 1 − Σ_j α_j^m. N_m contains the pole terms q^{m/2} + q^{−m/2},
    which are not |·|-tempered.
- For ζ the pole term 2cosh(x/2)dx is absolutely continuous, while the prime atoms sit at ±log n. Mutual singularity
  forbids any cancellation in total variation.
- **For DH and EP5 the claim rests on the spectral side only.** Their zero side lives in a strip, so the zero-side half
  of F0 is not meaningful for them. Their spectral failure is stronger: zeros with β > 1 give
  Σ_{n≤x} |c(n)|/√n ≥ x^{σ_a − 1/2} with σ_a > 1.

---

## 1. Lev & Olevskii

### 1a. "Quasicrystals and Poisson's summation formula", Invent. Math. 2015, arXiv 1312.6884
CITED-READ: §§1–3, statements and the lemmas of §3. The proofs of Thms 1–2 were not read.

**Hypotheses.**
- (2) μ = Σ μ(λ) δ_λ is a tempered measure with **u.d.** support Λ.
- (3) μ̂ = Σ μ̂(s) δ_s is a measure with **u.d.** support S.

**Theorems.**
- **Thm 1 (n = 1).** Λ lies in a finite union of translates of one lattice, and S likewise for the dual lattice.
- **Thm 2.** The same for positive μ on R^n.
- **Thm 3.** μ = Σ_j P_j Σ_{λ ∈ L+θ_j} δ_λ, with P_j trigonometric polynomials (a "generalized Dirac comb").
- The C. R. 2013 note is the announcement of these results (LO's ref. [15], "Our results were outlined in [15]"). I did
  not access it separately.

**Applied to ζ.**
- (b) **Fails** on both sides, under RH (and a fortiori): see F0. The non-u.d. spectral support is unconditional. There is no
  version with growing density: the u.d. hypothesis is essential. See 1b.
- (c) Blind, and inapplicable to ζ, DH, EP5 and TW alike.
  - It *does* apply to the FF fakes. For a curve over F_q the zero ordinates are {(θ_j + 2πk)/log q}, a finite union of
    translates of (2π/log q)Z. Its transform is a comb on (log q/2π)Z with bounded weights −Σ_j e^{imθ_j}. So these are
    exactly Thm 3 objects (PROVED, elementary; Poisson summation).
    - The positive integer comb N_m on (log q)N is the prime side *including* the atomic pole terms
      q^{m/2} + q^{−m/2}, not the transform. Revised per bb referee; see §0, "The mechanism".
  - This is the plan's "FF fakes are true crystals". It is a statement about lattices, and carries no positivity
    information.
- Class: **inapplicable** (neither (i), (ii) nor (iii)). It cannot be applied to ζ at all.

### 1b. "Quasicrystals with discrete support and spectrum", Rev. Mat. Iberoam. 2016, arXiv 1501.00085
CITED-READ: §§1–2 statements.
- **Thm 2.** There is a real signed measure with discrete closed (locally finite) support and spectrum such that Λ
  meets every arithmetic progression in finitely many points. Both μ and μ̂ are translation bounded.
- So **u.d. cannot be relaxed to locally finite**: rigidity dies exactly where ζ lives. This is the sharpness result.

### 1c. "Fourier quasicrystals and discreteness of the diffraction spectrum", Adv. Math. 2017, arXiv 1512.08735
CITED-READ: §§1–2 statements.
- **Thm 2.1.** Positive-definite μ, Λ u.d., S discrete closed ⇒ S is u.d. and μ is a Dirac-comb combination.
- **Thm 2.2 (R).** Λ u.d. and sup_x #(S ∩ [x, x+1]) < ∞ ⇒ the same conclusion.
- **Thm 2.3.** Λ − Λ u.d., S discrete ⇒ the same conclusion.
- **Thm 2.6 (pure point plus continuous μ̂).** If Λ is u.d., the discrete part of μ̂ is the transform of another
  measure with u.d. support.
- Every one of these needs **u.d. support**, which ζ's zeros do not have. The extension to a continuous component
  (2.6) still needs u.d. Λ. So it does not rescue the "atoms at log n plus the archimedean a.c. part" structure.
- Class: **inapplicable**.

---

## 2. Y. Meyer, crystalline measures (PNAS 2016, "Measures with locally finite support and spectrum")

**Access.** The PDF was not obtained. The PMC page was fetched through a summarising tool. So this section is
**CITED-ABS** level: abstract, definition, and the theorem list as rendered. The proofs were not read.
- Definition (as above): crystalline = locally finite support and spectrum, tempered.
- Theorem 1 (rendered): an odd crystalline measure on R whose support and spectrum are each Q-linearly independent
  on the positive side.
- Theorem 3 (rendered): the one-dimensional u.d.-both-sides rigidity, i.e. Lev–Olevskii.
- The rendering contains one ζ sentence:
  - "The Riemann–Weil explicit formula can be written μ̂ = ω + σ, where μ is a series of Dirac masses on the
    nontrivial zeros…; σ is a series of Dirac masses on log(p^m)."
  - "Guinand's formulas do not contain an integral term ω but are spoiled by a derivative of the Dirac mass at 0."
  - (CITED-ABS: tool rendering, not checked against the PDF.)
  - So Meyer himself records that ζ's spectral side carries the a.c. term ω, i.e. ζ is not crystalline in his sense.
- Also via Kurasov–Sarnak p. 1, CITED-READ of KS's statement of Meyer's theorem: if the a_λ take values in a finite set
  and |μ̂| is translation bounded, then μ is a generalized Dirac comb.
  - Hypotheses for ζ: the masses are multiplicities, a finite set if the zeros are simple, so that part plausibly
    holds. But |μ̂| translation bounded **fails** (F0).
- Class: **inapplicable**.

---

## 3. Kurasov & Sarnak, "Stable polynomials and crystalline measures", J. Math. Phys. 2020, arXiv 2004.05678
CITED-READ: §1 and §2 through Thm 1 and its setting. §3 (Liardet / additive structure) was not read in detail.

**Hypotheses.**
- P, Q is a **stable pair**:
  - both are D-stable, i.e. have no zeros in the open polydisc D^n;
  - Q(z) = η z^ℓ P^ι(z), with P^ι(z) = P(1/z̄)-type inversion;
  - P(0) = Q(0) = 1.
- b_1, …, b_n > 1.

**Construction.**
- F(s) = P(b_1^{−s}, …, b_n^{−s}) is a **finite Dirichlet series** in n generators, with functional equation
  F(−s) = η^{−1} b^{ℓs} G(s).
- Stability plus the FE puts **all zeros of F on Re s = 0**.
- The zero ordinates give a positive N-valued measure μ_P. Its transform, (29), is atomic on ±L_+ ∪ {0}, with
  L_+ = {k·ξ}, and the weights come from log P and log Q.
- **Thm 1:** μ_P is a positive crystalline measure, an FQ, and almost periodic.

**Applied to ζ.**
- (b) ζ is not of this form.
  - It has infinitely many generators (log p).
  - Its FE carries a Γ-factor, not a monomial b^{ℓs}. The Γ-factor is exactly what produces the a.c. term and the
    log T density.
  - Its natural "polynomial" in the p^{−s} is the Euler product, which is non-polynomial. Its Dirichlet-polynomial
    approximants have off-line zeros.
    - LY-1 Gate 0, CITED-READ of our own file ly1/gates/gate0.md: the GM ζ_3 off-line zero at
      0.762805 + 1020.288i was re-verified by the lead.
    - FROM MEMORY: the partial sums Σ_{n≤N} n^{−s} have zeros in σ > 1 for large N (Montgomery–Vaughan).
- (c) This is the **forward** direction: stable ⇒ real zeros. Its key hypothesis, D^n-stability, is a **torus-wide**
  condition, and the class of stable pairs is closed under torus rotation.
  - Put P_θ(z) = P(e^{iθ}z) and Q_{−θ}(z) = Q(e^{−iθ}z). Then (P_θ, Q_{−θ}) is again a stable pair:
    - rotations preserve D^n, so both are D-stable;
    - P_θ(0) = Q_{−θ}(0) = 1;
    - Q_{−θ}(z) = η e^{−iθ·ℓ} z^ℓ P(e^{iθ}/z) = η' z^ℓ P_θ^ι(z).
  - PROVED, one line from KS's (3), with P^ι(z) = P(1/z).
  - On the Dirichlet side, F_θ(s) = P(e^{iθ_1} b_1^{−s}, …) is the twist by a unimodular character on the generators.
  - That is exactly the twist invariance that killed LY-1 (Gate 0 item 3). A stability hypothesis for ζ's lift would
    hold or fail equally for every completely multiplicative unimodular twist, so it **cannot separate ζ from its
    twists**. LY-1 also showed that it **fails for ζ itself** from N = 3.
  - In one variable (n = 1), "stable pair + self-dual FE" for P(z) is the same as "all roots on |z| = 1". This is the
    shape of RH for a curve over F_q, and is a restatement there.
- Class: **(i)** for any infinite-variable/Euler-product extension (twist-blind, and false for ζ's lifts); **(ii)** in
  the one-variable function-field shape.

---

## 4. The converse: Olevskii–Ulanovskii, Alon–Cohen–Vinzant, Wei

### 4a. Olevskii & Ulanovskii, "Fourier quasicrystals with unit masses", C. R. 2020, arXiv 2009.12810
CITED-READ: the whole note except the last page of the proof of Thm 1.

**Hypotheses.**
- μ = Σ_{λ∈Λ} δ_λ, Λ ⊂ **R**.
- μ is an FQ: μ̂ = Σ a_s δ_s with S locally finite, and |μ̂| tempered.

**Statements.**
- **Thm 1.** Λ is the zero set of an exponential polynomial p(x) = Σ_{k≤n} b_k e^{iγ_k x} (γ_k real, finitely many)
  with real simple zeros.
- **Prop. 1.** Bounded density (see F0).
- **Cor. 1.** Λ is a finite union of u.d. sets.
- **Method.** ψ'/ψ(w) = α − 2πi Σ_{s<0} a_s e^{−2πiws} for Im w > 0. Then Phragmén–Lindelöf shows exponential type,
  and the Fourier expansion collapses to finitely many frequencies.

### 4b. Alon, Cohen & Vinzant, "Every real-rooted exponential polynomial is the restriction of a Lee–Yang polynomial", arXiv 2303.03201
CITED-READ: §1 (Thm 1.1, Example 1.3, Cor. 1.4).

**Hypotheses.** f(x) = Σ_{j=0}^{s} c_j e^{λ_j x}, a **finite** sum, **real-rooted**.

**Statements.**
- **Thm 1.1.** f = e^{λ_0 x} p(exp(ixℓ)) for a Lee–Yang polynomial p in n = dim_Q{Im(λ_j − λ_0)} variables, with ℓ
  Q-independent.
- **Cor. 1.4.** μ is an N-valued FQ ⇔ μ = μ_{p,ℓ} for a Lee–Yang p and ℓ ∈ R^n_+.

### 4c. Dongsheng Wei, "Fourier quasicrystals with positive integer masses are sections of Lee–Yang cycles", arXiv 2610.10652 (Oct 2026)
CITED-ABS: the abstract plus Definitions 1.1–1.2. The paper has a "Use of AI" section and is unrefereed.
- Integer-mass FQ measures (polynomial growth of Σ|c_ξ|) on R^d are real sections of effective Lee–Yang cycles.
- It answers Questions 1, 2 and 4 of AKKV 2407.11184 (CITED-ABS).

### 4d. (d) Does any converse run for Dirichlet series? NO. There are two independent obstructions, plus the LY-1 obstruction.

**1. Circularity (PROVED; logic).**
- OU, ACV and Wei all start from a measure **on R**. ACV starts from a function **assumed** real-rooted.
- Real-rootedness is never an output of the converse. It is the input: an FQ is a measure on the line by definition.
- To apply it to ζ one must first know that Σ δ_γ is a measure on R, i.e. RH.
- Unconditionally, the natural object Σ δ_{(ρ−1/2)/i} lives in a strip. Its theory (§5c: Favorov strip, Vedana)
  accommodates off-line atoms and so says nothing.

**2. Hypotheses fail even under RH (PROVED; F0).**
- |μ̂_ζ| is not tempered, and μ_ζ has unbounded density.
- So OU Thm 1 / ACV Cor. 1.4 / Wei cannot be invoked even conditionally to get a Lee–Yang structure for ζ.
- If one could, the conclusion would say ζ's zeros are those of a **finite** exponential polynomial (finitely many
  frequencies, bounded density). That is false.

**3. LY-1.**
- If one replaced the FQ class by an "infinite-variable Lee–Yang" class (n = dim_Q span{log p} = ∞, the Bohr torus),
  the Lee–Yang condition becomes torus-wide.
- It is then twist-invariant and fails for ζ's own lifts (LY-1 Gate 0, items 1–3).
- So **the LY-1 NO-GO already kills the converse route in the only form in which it could be posed for ζ.**
- Obstructions 1 and 2 kill it independently, and more cheaply.

**Class.**
- As a route to RH: **(ii)** (it needs real support, i.e. RH, as input).
- Its infinite-variable extension: **(i)** (twist-blind).

---

## 5. Theorems with growing density or exponential spectral growth (the ones ζ might satisfy)

### 5a. Arias de Reyna, "Explicit formula and quasicrystal definition", arXiv 2402.10604
CITED-READ: the whole paper, proof included.

**Thm 3.**
- RH ⇔ the measure −Σ Λ(n) n^{−1/2}(δ_{log n} + δ_{−log n}) + 2cosh(x/2) dx is a tempered distribution.
- If so, it is the transform of Σ δ_{γ/2π} − 2ϑ'(2πt) dt.

**Proof.**
- (⇒) Uses ψ(x) = x + O(√x log² x), which follows from RH.
- (⇐) Pairs with f_s(x) = 1/(4cosh(sx)). The result is Σ_k (−1)^k ζ'/ζ(1/2 + (2k+1)s) plus an explicit term, so
  temperedness ⇒ holomorphy on σ > 0 ⇒ no zeros right of 1/2.
- **A small gap in (⇐), and its fix (bb referee).**
  - The step "a zero ρ with β > 1/2 gives a pole at s = ρ − 1/2" ignores possible cancellation. A zero ρ' with
    ρ' − 1/2 = (2k+1)(ρ − 1/2), k ≥ 1, contributes (−1)^k m'/(2k+1) to the same residue.
  - **Fix:** pick ρ with β − 1/2 > (Θ − 1/2)/3, where Θ = sup β. Then every 1/2 + (2k+1)(ρ − 1/2) with k ≥ 1 lies
    right of Θ, where there are no zeros, so nothing cancels.
  - This does not affect the classification.

**The proposed definition.** He proposes a "quasicrystal" definition with densities subtracted on both sides,
Σ δ_a − ρ_A dt ↔ Σ w(b) δ_b − ρ_B dx, "to make sense of Dyson's suggestion".
- No classification theorem for this class exists in anything I found.

**Applied to ζ and the fakes.**
- (b) ζ satisfies it iff RH.
- (c) It "separates" ζ from DH, EP5 and TW only in the sense that each fake's analogous measure is non-tempered
  *because* each fake has zeros right of 1/2. The criterion is RH for each object, applied object by object.
  - This is Q1's PART 1 statistic ("normalised prime side minus pole term tempered"). Arias de Reyna is the primary
    reference for it.
- Class: **(ii)**, a restatement. It is the cleanest form of the plan's "caveat up front".

### 5g. Gonçalves, "A classification of Fourier summation formulas and crystalline measures", arXiv 2312.11185
CITED-READ: §1, Thms 1 and 4 statements, Remark 6, and the Guinand/ACM passage in §8. The proofs were not read.

**Hypotheses (Thm 4).**
- (μ, a) is an FS-pair with μ of locally finite support **on R** and deg(μ) ≤ 2 (quadratic decay).
- a(·) has **exponential growth**. This is the first framework I found that admits ζ's e^{R/2} spectral growth.

**Conclusion (Thm 4).**
- μ is a combination of four "phase-point" measures Σ δ_γ/φ_j'(γ) over φ_j(γ) ≡ 0 mod π.
- These come from Hermite–Biehler functions E_j = A_j − iB_j, with iA_j/B_j almost periodic in a half-plane.
- If μ ≥ 0, the representation is by a single HB function.

**Applied to ζ.**
- (b) Under RH for two even primitive characters χ_1, χ_2 of different moduli, Guinand's difference
  μ = 2π(Σ δ_{γ_1} − Σ δ_{γ_2}) is a CM-pair: the Γ-terms cancel and the spectrum is ±log n/2π. Gonçalves exhibits
  B_j(z) = ε^{−1/2}(N_j/π)^{−iz/2} Γ(1/4 − iz/2) L(χ_j, 1/2 − iz), which is HB **assuming RH**.
- The single-L-function version, with its a.c. term, is in his "ACM" class, also only under RH.
- (c) The **input** is a measure on R, so "zeros real" is again the input.
  - The output, that Ξ-type functions give HB functions E = B' − iB, is the classical de Branges–Lagarias
    reformulation (FROM MEMORY for the de Branges/Lagarias literature).
  - For B real entire of this growth, E = B' − iB is HB iff B has only real zeros (FROM MEMORY; standard Laguerre–Pólya
    reasoning).
- Gonçalves on Dyson, footnote 3, CITED-READ: "We do not share the same belief."
- Class: **(ii)**.

### 5c. Strip versions: Favorov 2408.09563 / Favorov–Değer 2605.10766 (CITED-ABS); Vedana 2608.10121 (CITED-READ: abstract and §1)

**Vedana's setting.**
- FS-pairs on a strip: μ = ν + η, with ν a strongly tempered measure on R and η = Σ b(γ_m) δ_{γ_m} **off the real line**.
- These correspond one-to-one with generating functions F, meromorphic in C_+ and almost periodic in a higher
  half-plane, whose poles are the off-real atoms.
- Abstract: "the Guinand–Weil explicit formula for every member of the Selberg class, including non-self-dual members,
  fits into our framework".

**Applied to ζ and the fakes.**
- (b) ζ satisfies it **unconditionally**: off-line zeros, if any, go into η.
- (c) **Blind.** The framework exists precisely to accommodate off-line atoms.
  - DH and EP5 satisfy the hypotheses of Theorem 1; TW does not as stated. Checked line by line in §5c′ below
    (resolving the open item of the first version).
  - RH ⇔ η = m_L(δ_{i/2} + δ_{−i/2}) ⇔ F's only pole in C_+ is i/2. That is a restatement.
    - For ζ and EP5, m_L = 1 (the pole at s = 1); for DH, m_L = 0. Corrected per bb referee from "η = 0 ⇔ no poles".
- Class: **(i)** as structure; **(ii)** for its RH-relevant clause.

### 5c′. Vedana's hypotheses checked line by line for DH, EP5 and TW (2026-10-15, follow-up)
CITED-READ: Vedana 2608.10121 §§1–3. That covers Definition 1, R-symmetry, real-antipodal splitting, Theorems 1–2,
Corollaries 3–5, and the §3 proof of Corollary 5. §§4–5 (the proofs of Theorems 1–2) were not read.

**What Theorem 1 needs** (verbatim structure from the paper):
- **(V1)** a: R → C locally summable, of **finite exponential growth**: Σ |a(λ_n)| e^{−α|λ_n|} < ∞ for some α.
- **(V2)** μ = ν + η admissible and strongly tempered on a strip |Im z| < σ_μ < ∞, with ord(μ) ≤ 2(k+1).
  - ν is a measure on R.
  - η is discrete, with atoms off R and finite limit points only on R.
- **(V3)** The summation identity Σ a(λ_n) φ(λ_n) = ∫ φ̂ dμ holds for all φ ∈ C_c^∞(R).
- **(V4)** R-symmetric: the atoms of η are closed under z ↦ z̄, with b(z̄) = conj b(z).
- **(V5)** Real-antipodal: μ is real-valued and a(−λ) = conj a(λ).

**What the Selberg-class proof (§3) uses.** Only these properties of L:
- a Dirichlet series absolutely convergent in a right half-plane;
- a functional equation Φ(s) = ω Φ(1−s) with Γ-factors;
- ξ_L of order 1 (for the orders of ν and η, via Stirling and Jensen);
- the symmetry of the zeros (for V4);
- −L'/L = Σ Λ_L(n) n^{−s} with coefficients of finite exponential growth (for V1).

The Euler product enters only through two inessential points:
- that Λ_L is supported on prime powers, which Theorems 1–2 never use;
- that the zeros lie in 0 ≤ Re s ≤ 1, which fixes the strip width at 1/2. Definition 1 allows any finite σ_μ.

The coordinate is γ_ρ = (1/2 − ρ)/i, so Im γ_ρ = β − 1/2: an off-line zero with β > 1/2 is a pole of F in C_+.

**DH** (project definition, search2/M1/common.py: period-5 coefficients [0, 1, κ, −κ, −1]).
- **Coefficients.** They are real and odd (a(4) = −a(1)). COMPUTED: read off the code.
  - So the Γ-factor is that of an odd character mod 5, Γ((s+1)/2)(5/π)^{s/2}.
  - DH is entire and of order 1, with Φ(s) = Φ(1−s). FROM MEMORY (Titchmarsh §10.25).
- **(V1)** a(1) = 1, so −DH'/DH = Σ c(n) n^{−s} converges absolutely for σ > σ_2, some finite σ_2.
  - Reason: 1/DH and DH' have absolutely convergent Dirichlet series once Σ_{n≥2} |a(n)| n^{−σ} < 1.
  - Hence |c(n)| ≪ n^{σ_2}, and a(±log n/2π) = c(n)/√n has finite exponential growth. PROVED (elementary).
  - The c(n) are real, and not supported on prime powers; Q1 reports 33989 negative c(n) for n ≤ 2·10^5. Theorem 1
    does not care.
- **(V2) Strip.** For σ > σ_1 we have |DH(s) − 1| < 1, so there are no zeros there; by the FE, none for σ < 1 − σ_1.
  - So all zeros lie in |Im z| ≤ σ_1 − 1/2 < ∞. PROVED (elementary).
  - DH has zeros with β > 1 (FROM MEMORY; Q1 reports sup β ≥ 0.898 from zeros to T = 2000), so the strip is wider
    than ζ's. Definition 1 allows this.
- **(V2) Orders.** N_DH(T) ≪ T log T, by Jensen and order 1. So Σ 1/(1 + |γ|²) < ∞ and ord(η) ≤ 2.
  - The archimedean density W_DH(t) = 2 log(5/π)^{1/2} + 2 Re (1/2)(Γ'/Γ)((1/2 + it)/2 + 1/2) is O(log |t|), so
    ord(ν) ≤ 2. PROVED (standard).
- **(V3)** Vedana's own derivation applies verbatim. It is the residue argument of his [36, Lemma 9].
  - Starting the contour at Re s = c > σ_2 instead of 1 + ε changes nothing, because the kernel φ̂((s − 1/2)/i)
    is entire and the term-by-term integrals do not depend on c.
  - The left-hand contour is mapped by the FE, giving the two-sided sum at ±log n/2π. m = 0 (DH is entire).
  - PROVED to the level of Vedana's own Corollary 5 proof. I did not write out the residue estimates on horizontal
    segments separately; they are the same as for any order-1 FE function.
- **(V4)** Real coefficients give zeros closed under ρ ↦ ρ̄. The FE gives closure under ρ ↦ 1 − ρ. Together these give
  closure under ρ ↦ 1 − ρ̄, i.e. γ_ρ ↦ conj(γ_ρ): R-symmetric, with b = −multiplicity, real. PROVED.
- **(V5)** μ is real-valued (W_DH real; b real). a is real and even, so antipodal. PROVED.

**Verdict for DH: it satisfies every hypothesis of Theorem 1** (and so Corollary 3's bijection applies).
- The generating function is F_DH(z) = −(1/2π)(DH'/DH)(1/2 − iz).
- It is almost periodic on Im z > σ_2 − 1/2 and meromorphic in C_+, with poles at its off-line zeros (Im z = β − 1/2 > 0).
- So the strip-classification framework contains DH, with nonzero η. **It is blind, confirmed** (no longer
  CONJECTURED).

**EP5** (Epstein zeta of x² + 5y²).
- Real coefficients r(n) (representation numbers). Entire apart from a simple pole at s = 1 (m_L = 1).
- FE with Γ(s) and conductor 20 (FROM MEMORY), order 1.
- After normalising the leading coefficient, the same bounded-strip and finite-exponential-growth arguments as for DH
  apply. Q1 reports off-line zeros with β up to 1.011.
- **Verdict: satisfies V1–V5, by the same argument as DH.** PROVED modulo the FROM-MEMORY FE.

**TW** (beurling3: ζ_TW = ζ(s) · [ζ(s+1−ρ_0) ζ(s+1−ρ̄_0)]^{−1} · C(s)).
- **No functional equation s ↔ 1 − s.** The shifted factors ζ(s+1−ρ_0) satisfy FEs centred at Re s = β_0 − 1/2,
  not at 1/2. Consequences:
  - **(V4) fails.** The divisor of ζ_TW consists of:
    - zeros at ρ_ζ and at ρ_0, ρ̄_0;
    - poles at s = 1 and at ρ_0 − 1 + ρ_ζ, ρ̄_0 − 1 + ρ_ζ, on Re s = β_0 − 1/2 (under RH);
    - Γ-type poles further left.
    It is not closed under ρ ↦ 1 − ρ̄: for example ρ_0 = 0.85 + 14.13i is a zero, but 0.15 + 14.13i is not. So η is
    not R-symmetric in Vedana's coordinates. PROVED.
  - **The archimedean term is not a real measure on R.** The Γ-terms of the shifted factors live naturally on the
    horizontal line Im z = β_0 − 1 (under RH).
    - They can be moved to R, since φ̂ is entire and the digamma poles sit at Im z ≤ β_0 − 3/2.
    - But the resulting density W_TW(t) is complex-valued, so (V5) fails as stated.
  - **The two-sided form of (V3) is not available.** Without an FE, the left contour does not become a prime sum at
    −log n/2π with conjugate weights. It becomes sums with complex weights n^{ρ_0 − 1}-type, so a is not obviously
    antipodal.
- **Verdict for TW: Theorem 1 does not apply as stated.**
  - Definition 1 (a general FS-pair on a strip) is plausibly satisfied by a suitably written explicit formula. That is
    CONJECTURED, and I did not derive TW's explicit formula.
  - Vedana's classification results are stated only for the R-symmetric real-antipodal subclass, so they say nothing
    about TW either way.
  - This does not affect calibration. Under KT14 a mechanism blind to DH is already dead, and DH (and EP5) are now
    checked members.
  - TW is the natural fake for the "no FE" direction. That direction is irrelevant here, because Vedana's framework
    is built around the FE symmetry.

**Net.**
- Vedana's strip classification contains ζ, DH and EP5 on equal terms. For DH and EP5 it necessarily has η ≠ 0.
- Its only RH-relevant clause is "η = m_L(δ_{i/2} + δ_{−i/2}) ⇔ F's only pole in C_+ is i/2", which is a
  restatement.
- Classification stands: **(i)** as structure, **(ii)** for the RH clause. The open item is resolved for DH and EP5.
  For TW the theorem is simply inapplicable, which does not matter for the verdict.

### 5d. Favorov, "Generalized Fourier quasicrystals, almost periodic sets, and zeros of Dirichlet series", arXiv 2311.02728
CITED-READ: §§1–4 through the statement of Thm 3.

**Hypotheses.**
- Thm 2: f is an **absolutely convergent Dirichlet series (exponential sum) with bounded spectrum** Ω, with zeros all
  real.
- Thm 3: |μ̂| tempered.

**Conclusions.**
- Thm 2: μ̂_A is pure point.
- §4: if |μ̂| is tempered, A is an almost periodic set (Krein–Levin), hence of finite density, and the zero set of an
  entire almost periodic function of exponential type.
- Thm 3: if additionally ∫_0^1 s^{−2}|μ̂|(0, s) ds < ∞, then f is an absolutely convergent exponential sum.

**Applied to ζ.**
- (b) ζ(σ + it) for σ > 1 has **unbounded** spectrum {log n}. Its zeros are not on any line, and the zero set of
  ζ(1/2 + it) is not almost periodic: its density is log t, against the finite density forced by Prop. 3.
- Fails on every count. Class: **inapplicable**.

### 5e. Bondarenko–Radchenko–Seip, "Fourier interpolation with zeros of zeta and L-functions", arXiv 2005.02996
CITED-READ: §1, §2.5, §5.3.

**Thm 1.1 (unconditional).**
- Every even f analytic in |Im z| < 1/2 + ε with an integrability condition is determined by
  - f̂(log n/4π), n ≥ 1, and
  - f^{(j)}((ρ − 1/2)/i) over the nontrivial zeros, with multiplicity.
- The formula is non-redundant.
- §2.5: every such interpolation formula yields a family of crystalline-type measures.
- §5.3.2: the construction extends to "Dirichlet series without Euler products".

**Applied to ζ and the fakes.**
- (b) Satisfied unconditionally (complex ρ allowed).
- (c) **Blind**: by §5.3.2 the construction does not need the Euler product, and it is insensitive to where the zeros
  sit in the strip.
- BRS, CITED-READ: their results add "further evidence to the common belief … that a classification of such measures
  would probably be very difficult to obtain."
- Class: **(i)**.

### 5f. Other FQ / crystalline structure papers
CITED-ABS unless stated. All papers below use the FQ definition (|μ̂| tempered) or translation-boundedness, so they are
inapplicable to ζ by F0.
- **Favorov.**
  - 2401.01121: a crystalline measure that is not an FQ (abstract and p. 1 CITED-READ).
  - 2211.16856: crystalline but neither almost periodic nor FQ.
  - 2503.19567 (with Boyvalenkov): growth of masses.
  - 2504.03365: zero measures of almost periodic entire functions in a strip have pure point transforms.
- **Mazáč–Richard–Strungaru 2605.23884.** Almost periodicity of a crystalline measure is characterised by translation
  boundedness. They give crystalline measures that are not FQ.
  - ζ's Guinand difference measure (§5g) is, under RH, a natural example of a crystalline measure that is not an FQ.
    Kurasov–Sarnak say this explicitly (p. 1).
- **Alon–Vinzant 2307.13498** (abstract CITED-ABS). Lee–Yang N-FQs have well-defined gap distributions, and there are
  sequences of random Lee–Yang FQs whose gap distributions converge to **CUE**.
  - So random-matrix local statistics are realised by bounded-density Lee–Yang crystals.
  - Local statistics therefore do not identify ζ (KT42).
- **Lawton–Tsikh** 2302.07464 / 2403.08659 / 2107.10611 (multidimensional FQs, toral almost periodic sets), Edwin–Lin
  2412.05485, AKKV 2407.11184. Downloaded; abstracts only. No ζ content.
- **Favorov 1503.00172** ("Fourier quasicrystals and Lagarias' conjecture"). Downloaded; abstract only.

---

## 6. Papers that relate the explicit formula / ζ zeros to quasicrystals: what exists

The arXiv search terms were "Fourier quasicrystal", "crystalline measure", "quasicrystal Riemann", "Guinand formula",
"Lee–Yang Fourier quasicrystal" and "Fourier interpolation zeros of zeta". The relevant hits, all read as stated
above:
- **Dyson 2009** (CITED-READ; the quasi-crystal passage in full).
  - Definition: "a pure point distribution that has a pure point spectrum."
  - Claim: under RH the zeros form a 1-D quasicrystal whose transform has point masses "one at each of the logarithms
    of ordinary prime numbers and prime-power numbers".
  - Proposal: "pretend that we do not know that the Riemann Hypothesis is true… enumerate and classify all point
    distributions that have a discrete point spectrum", then find the one "identified with the zeros".
  - He calls it "idle dreams" and "horrendously difficult".
  - Dyson's literal claim omits the a.c. archimedean term and the e^{x/2} pole term. Meyer, Kurasov–Sarnak and Arias
    de Reyna each correct this.
- **Arias de Reyna 2402.10604** (§5a): RH ⇔ temperedness. The precise form of Dyson's remark.
- **Kurasov–Sarnak** p. 1: Guinand's prime example is not an FQ even under RH.
- **Gonçalves 2312.11185** §8: Guinand differences as CM, under RH.
- **BRS 2005.02996**: unconditional interpolation bases.
- **Vedana 2608.10121**: the Selberg-class explicit formula in a strip framework.
- **Shaughnessy, "Quasicrystal Scattering and the Riemann Hypothesis", arXiv 2410.03673 v12 (quant-ph).**
  - CITED-READ: abstract and Appendix A, the "proof".
  - **It claims a proof of RH. The proof is invalid.** Errors found (PROVED, by inspection):
    1. **The pure-point form is assumed, not proved.** χ̂ is posited ("Guess A.2") to be pure point at γ/2π, with
       coefficients defined through a p_L-normalised truncation limit. Those coefficients are not Fourier
       coefficients of the distribution χ̂.
    2. **A tempered distribution is not a measure.** Prop. A.8 asserts that χ̂ ∈ S' is "locally finite as a measure"
       and that ∫_K |χ̂|² < ∞. Both are false for general tempered distributions, and the second is meaningless for
       χ̂ = Σ e^{−2πik log p}.
    3. **"One-dimensionality" is not a constraint.** Lemma A.7 says divergent mass would have "nowhere to go". That is
       not mathematics.
    4. **The step "c_m → 0 contradicts F²χ = χ(−·)" is a non sequitur.** A single Fourier mode's coefficient can
       vanish without breaking Fourier inversion.
    0. **(Found on re-reading for bb's note; this is the first fatal error.) χ is not tempered: Prop. A.5 is false.**
       - χ = Σ_p δ_{ln p} is a positive measure with χ([0, R]) = π(e^R) ~ e^R/R. A positive measure is tempered iff
         its mass grows polynomially (standard).
       - The "proof" bounds Σ_p |φ(ln p)| by C Σ_n (ln n)^{−N}. That series diverges for every N.
       - So χ ∉ S'. Then F²χ = χ(−·) (Theorem A.6), on which the whole argument rests, has no meaning. PROVED.
    5. **(Body, §4.2, eq. (17).) The Perron formula is for the wrong sum.** Perron applied to −ζ'/ζ gives
       Σ Λ(n) n^{−2πik}, with weights log p and including the prime powers. It does not give the unit-weight
       Σ_p p^{−2πik} that defines χ̂_L. The unit-weight sum is governed by log ζ, whose zeros give logarithmic branch
       points, not poles. So the "residue x^{ρ−1/2}/ρ per zero" decomposition (20)–(21) is not the transform of χ.
       PROVED (standard).
    5b. **(bb referee; the root computational error.) Eq. (17) conflates the momentum k with the contour variable.**
       - (17) sets s = σ + 2πik and integrates over s, so its right-hand side does not depend on k. With c > 1 it is
         just ψ(x).
       - Each residue −x^{ρ−1/2}/ρ is a k-free number, relabelled as "δ(k − γ/2π)" in (21). So the peaks are a
         relabelling, not a computation.
       - Correct Perron for Σ_{n≤x} Λ(n) n^{−2πik} gives the main term x^{1−2πik}/(1−2πik) and zero terms
         −x^{ρ−2πik}/(ρ−2πik). These are smooth functions of k.
       - The "+1" main term of (21) is the k = 0 value of a term that grows like √x/|1−2πik| after normalisation.
       - **bb's numerics** ([auditor's tree]/review_wall6_Q2/numerics_q2.out, N3; COMPUTED by bb, not re-run by Q2):
         - A(x,k) = Σ_{p≤x} p^{−2πik}/√x has |A| = 1.09 → 13.71 at k = γ_1/2π, and 0.91 → 15.56 at k = 2, for
           x = 10^4 → 10^7.
         - So it grows like √x/log x at **every** k, and equals the li main term to O(0.3). (21) predicts O(1).
       - The on-line zero ρ_1's own contribution at its "peak" is about 2/log x → 0. So the paper's own step (b),
         "c_m → 0 contradicts F²χ = χ(−·)", would exclude the verified on-line zero γ_1. **The argument refutes itself
         on ζ.**
       - Related (bb): with unit or Λ weights, a zero pairs with φ̂ at a complex frequency even when β = 1/2. So
         Lemma A.7's "peaks lie on the real line" is false for the object the paper defines. Only Arias de Reyna's
         n^{−1/2} weighting puts the zeros on the real axis under RH.
  - **Which steps use which inputs** (the body §§2–4 was read for this):
    - The Euler product is used only to link −ζ'/ζ to primes, and that link is mis-stated (error 5).
    - The FE is used in two places:
      - the leftward contour shift (bounds on ζ'/ζ for σ ≪ 0, and the trivial zeros);
      - Theorem A.9(b), which turns "β ≤ 1/2" into "β = 1/2" via ρ ↦ 1 − ρ̄.
    - Steps A.6–A.8 use no property of ζ at all.
  - **Calibration on DH (FE plus off-line zeros), run first.**
    - **The input.** The verbatim analogue of χ is the comb of −DH'/DH: Σ c_DH(n) δ_{log n}, real weights, Dirichlet
      series absolutely convergent for σ > σ_2 (§5c′).
      - DH has no primes. That is a mismatch with ζ's χ, but it is not one the argument can detect: no step after
        §2 uses that the support is prime.
    - **Steps that go through verbatim:**
      - Perron plus the leftward contour shift: DH's FE and order 1 give the same bounds, with trivial zeros from
        Γ((s+1)/2).
      - Residues x^{ρ−1/2}/ρ at every zero of DH.
      - A.6 (true for any tempered distribution).
      - A.7–A.8: no ζ-specific input.
      - A.9(b): DH's FE gives ρ ↦ 1 − ρ̄, as checked in §5c′.
    - **Conclusion of the verbatim run:** "every zero of DH has β = 1/2".
      - This is false. DH has the off-line zero ρ = 0.808517182456637385553… + 85.699348485377592171…i.
      - ARB box, Arda main telperion/examples/quasicrystal/zoo_data/dh_zeros.json (rigorous segment winding, #740).
      - Supplementary float check (COMPUTED): wall1/C/out/validate_zeros.txt. Two independent evaluators
        agree to 1.8e-39, residual |f(ρ)| = 1.8e-34, FE relative error 4e-34.
      - So **the argument, run verbatim on DH, removes DH's off-line zeros. It is refuted by DH**, independently of
        errors 0–5.
    - (The DH comb is not tempered either: its summatory function grows like x^{sup β}, with sup β > 0.8. So DH
      already fails at A.5, exactly as ζ does. The argument does not notice this in either case.)
  - **TW, second.**
    - **What can be stated.** ζ_TW has no FE s ↔ 1 − s. Two steps survive:
      - The leftward contour shift: each of ζ'/ζ(s), ζ'/ζ(s+1−ρ_0) and ζ'/ζ(s+1−ρ̄_0) has FE-type bounds on its own.
      - The "β ≤ 1/2 from bounded coefficients" half of A.9, together with A.9's alternative clause ("non-vanishing of
        c_m required by self-duality"). Neither uses the FE.
    - **What cannot be stated.** The FE half of A.9(b).
    - **The stateable half alone is already refuted.**
      - It asserts that ζ_TW has no zero with β > 1/2. But ρ_0 = 0.85 + 14.134725i is a zero **unconditionally**: it comes from
        the pole of ζ(s+1−ρ_0), with ζ(ρ_0) ≠ 0 and ζ(1+2iγ_0) ≠ 0. Sources: beurling3 (iv), ARB; bb's N4 gives
        ζ(ρ_0) = 0.242, ζ(1+28.27i) = 1.95, and a simple zero. (Corrected per bb referee from "conditional on RH".
        Only TW's θ and the placement of its poles on Re s = β_0 − 1/2 need RH.)
      - Its "non-vanishing" clause would likewise forbid the genuine poles of ζ_TW on Re s = β_0 − 1/2 = 0.35, whose
        coefficients x^{0.35−1/2} → 0. Their placement on Re s = 0.35 is beurling3, PROVED (conditional on RH).
    - So TW refutes the FE-free half. DH refutes the full argument, FE included.
  - Class: **invalid**.
- **Not accessed:**
  - Guinand 1959 (Acta Math.). Its content is known to me only via Arias de Reyna, KS, Meyer's rendering and Gonçalves,
    i.e. **second-hand**.
  - Lagarias 2000, "Mathematical quasicrystals and the problem of diffraction". FROM MEMORY only; not used.
  - Lev–Olevskii C. R. 2013.
  - Olevskii–Ulanovskii's companion construction paper [OU20].
  - Meyer PNAS 2016, full PDF.
  - Hamburger 1921–22 (FROM MEMORY, used in §7).

---

## 7. The Dyson programme as a logical shape (PROVED; logic only)

Dyson's plan is: classify a class C of 1-D quasicrystals without RH, then identify ζ's zeros with a member of C.
There are two cases.

- **C requires support on R.** Examples: the FQs, KS/ACV/OU/Wei, Gonçalves.
  - Showing that ζ's zero measure belongs to C already contains RH.
  - The classification can then only refine the description of an object already known to be real-rooted. That is
    case (ii).
  - Also, the FQ classes require bounded density and tempered |μ̂|, which ζ fails even under RH (F0). So the
    classified classes do not even contain ζ.
- **C allows strip support.** Examples: Vedana, the Favorov strip papers, BRS.
  - ζ belongs to C unconditionally.
  - So do DH and EP5: checked line by line in §5c′. TW is outside Vedana's R-symmetric subclass because it has no FE,
    which does not matter, since DH alone suffices for KT14.
  - C's structure therefore cannot force η = m_L(δ_{i/2} + δ_{−i/2}), i.e. no off-line atoms. That is case (i).
- **Identification by rigidity is no help.** Among Dirichlet series with ζ's exact functional equation (degree 1,
  conductor 1, Γ_R), ζ is unique up to a constant: Hamburger, FROM MEMORY.
  - So "identify ζ inside the classification" is cheap, but it carries no zero information.
  - DH has the same Γ_R but conductor 5; it is the conductor-5 analogue, and it has off-line zeros.
  - **Classification and rigidity are not positivity.** The missing input is a sign, which matches the project's
    standing obstruction (WALL-3/4/5, LY-1).

So the plan's expected outcome is met with **no category (iii)**:

| Property / theorem | ζ satisfies? | DH / EP5 / TW / FF | Class |
|---|---|---|---|
| u.d. support and spectrum (LO 2015) | no, even under RH | number-field fakes no; FF yes | inapplicable (separates FF only) |
| locally finite support and spectrum (crystalline, Meyer) | no: a.c. term; Guinand differences of two L-functions yes, under RH | same | (ii) for its RH content |
| |μ̂| tempered (FQ) | no, under RH (and a fortiori); |M| growth is unconditional (F0) | number-field fakes no; FF yes | inapplicable |
| bounded density / almost periodic set (OU Prop. 1, Favorov) | no (density log T) | number-field fakes no; FF yes | inapplicable |
| stable pair / Lee–Yang, finite n (KS, ACV) | no (infinitely many generators, Γ-factor) | FF in 1 variable | (ii) in FF shape |
| Lee–Yang / torus-wide stability, n = ∞ | fails for ζ's lifts (LY-1) | twist-invariant | (i) |
| FQ ⇒ Lee–Yang converse (OU + ACV + Wei) | input requires RH and FQ; neither available | — | (ii), circular |
| tempered "prime minus pole" measure (Arias de Reyna) | ⇔ RH | fakes fail, each by its own off-line zeros | (ii) |
| HB representation (Gonçalves) | under RH | — | (ii) |
| strip FS-pairs (Vedana), interpolation bases (BRS) | yes, unconditionally | DH, EP5 yes (checked, §5c′); TW outside Vedana's subclass (no FE) | (i) |
| gap statistics | GUE | Lee–Yang FQs realise CUE (Alon–Vinzant) | (i) |

---

## 8. Kill tests KT38–KT42 (numbers assigned by the lead, 2026-10-15; KT37 is WALL-5)

- **KT38 (FQ hypothesis gate).** Any argument applying an FQ or crystalline rigidity or classification theorem to ζ
  must name the hypothesis ζ satisfies. Check it against F0:
  - Σ_{n≤x} Λ(n)/√n ~ 2√x, so |M|([−R,R]) ~ 4e^{R/2}, unconditionally. Under RH (and a fortiori) this makes
    |μ̂_ζ| non-tempered;
  - μ_ζ([T, T+1]) ≍ log T, under RH.
  - Any use of u.d., translation-bounded |μ̂|, |μ̂| tempered, finite density, or a bounded-spectrum Dirichlet series
    fails at once.
  - **Scope (bb referee).** F0 kills u.d. / translation-bounded / tempered-|μ̂| / bounded-density hypotheses.
    - Frameworks with exponential spectral growth or subtracted densities escape F0 and go to KT39. Examples:
      Gonçalves Thm 4 (a of exponential growth, deg(μ) ≤ 2) and Arias de Reyna's density-subtracted class.
    - There they are killed as (ii). So KT38 must not be read as killing every crystalline framework.
- **KT39 (real-support circularity).** Any "converse" route (FQ ⇒ Lee–Yang / HB ⇒ real zeros) must specify an input
  object defined without RH.
  - If the object is Σ δ_γ on R, the argument is circular.
  - If it is the strip measure Σ δ_{(ρ−1/2)/i}, the argument must fail on DH, whose strip measure is of the same type.
    Run it on DH's explicit formula; if it does not visibly break there, it is wrong.
- **KT40 (twist test for stability / Lee–Yang).** Any stable-polynomial or Lee–Yang hypothesis on an Euler-product lift
  is checked for invariance under z_p ↦ e^{iθ_p} z_p, applied **jointly** to the pair: (P(e^{iθ}·), Q(e^{−iθ}·)),
  with η' = η e^{−iθ·ℓ}. Checking P's stability alone is not the Kurasov–Sarnak hypothesis (revised per bb referee).
  - If invariant, it is ζ-blind (LY-1 Gate 0 item 3).
  - Also check it numerically on ζ's own GM / Euler lifts: the GM ζ_3 off-line zero at 0.762805 + 1020.288158i is
    the standing counterexample.
- **KT41 (self-duality / spectral-mass arguments; revised per bb).** Any argument that derives β = 1/2 from
  "self-duality", "temperedness" or "spectral mass bounds" of a comb built from ζ is run verbatim on two objects, in
  this order.
  - **First, DH.** DH has an FE, real coefficients, and the off-line zero 0.808517182… + 85.699348485…i (ARB box, Arda main telperion/examples/quasicrystal/zoo_data/dh_zeros.json (rigorous segment winding, #740); float check in
    wall1/C).
    - Replace the comb by that of −DH'/DH.
    - If the argument goes through and "proves" DH's zeros are on the line, it is wrong.
    - This is the fair test for any argument that uses the FE.
  - **Second, ζ_TW.** It has log n support, eventually positive weights, the planted zero 0.85 + 14.134725i
    (unconditional) and poles on Re s = 0.35 (their placement is conditional on RH). It has no FE.
    - ζ's own verified on-line zero γ_1 is an even cheaper FE-free test (bb referee, Shaughnessy 5b).
    - First record which steps are even stateable without an FE.
    - Then run the stateable part. If it forbids ρ_0 or the poles, it is wrong.
    - TW is the fair test only for the FE-free part of an argument.
  - **Check first, before either run:** is the comb tempered at all?
    - A positive comb with exponential mass growth is not tempered; Σ_p δ_{ln p} is not.
    - Every "tempered ⇒ measure / L²_loc" step must be justified.
    - Shaughnessy fails at both checks and both runs (§6).
- **KT42 (local statistics).** Any claim that ζ's quasicrystal character is witnessed by gap or pair statistics must
  survive two counterexamples:
  - Lee–Yang FQs with CUE gap limits (Alon–Vinzant 2307.13498, CITED-ABS);
  - GUE statistics of the on-line zeros of DH / EP5 (FROM MEMORY; the project's own numerics may already have this).

---

## 9. Summary

- **Status: NO.** Every theorem in the primary FQ / crystalline literature is one of three things:
  - (1) inapplicable to ζ even under RH: u.d., bounded density, |μ̂| tempered, finite generators;
  - (2) circular: it needs support on R;
  - (3) an explicit RH restatement: Arias de Reyna's temperedness criterion, Gonçalves' HB form, Vedana's "η = m_L(δ_{i/2} + δ_{−i/2})".
- The strip-supported theories hold for ζ unconditionally, and are blind to the calibration fakes.
- The Lee–Yang converse cannot be run for Dirichlet series. LY-1's twist-invariance NO-GO already covers its only
  ζ-relevant (infinite-variable) form, and the circularity and F0 kill it more cheaply.
- No category (iii) was found.
- This is not progress on RH. conjecture1_proved = False.

**Sources READ (primary, the part stated in each section):**
- Lev–Olevskii 1312.6884, 1501.00085, 1512.08735;
- Olevskii–Ulanovskii 2009.12810;
- Kurasov–Sarnak 2004.05678;
- Alon–Cohen–Vinzant 2303.03201;
- Favorov 2311.02728;
- Arias de Reyna 2402.10604 (full);
- Gonçalves 2312.11185;
- Vedana 2608.10121 (§1);
- Bondarenko–Radchenko–Seip 2005.02996;
- Shaughnessy 2410.03673 (Appendix A);
- Dyson 2009 (the quasi-crystal passage).

**CITED-ABS only:**
- Meyer PNAS 2016 (tool rendering);
- Wei 2610.10652;
- AKKV 2407.11184;
- Alon–Vinzant 2307.13498;
- Favorov 2401.01121, 2211.16856, 2408.09563, 2504.03365, 2203.06733, 2106.07073, 2404.15448, 2308.07585, 1503.00172;
- Favorov–Değer 2605.10766;
- Boyvalenkov–Favorov 2503.19567;
- Mazáč–Richard–Strungaru 2605.23884;
- Lawton(–Tsikh) 2107.10611, 2302.07464, 2403.08659;
- Edwin–Lin 2412.05485;
- Szehr–Zarouf 2607.19026.

**NOT ACCESSED:** Guinand 1959, Lagarias 2000, Lev–Olevskii C. R. 2013, OU20 (construction), Meyer PNAS full text,
Hamburger.

---

## Review applied (bb, early) — 2026-10-15

1. **F0 phrasing (bb: confirmed in-session).**
   - §0 now defines μ_ζ = Σ_γ δ_{γ/2π} explicitly. It notes that μ_ζ is what the explicit formula transforms only
     under RH: off-line zeros give non-real exponentials.
   - Every "ζ is not an FQ" statement is now "under RH (and a fortiori)".
   - The unconditional content is isolated as a statement about the atomic measure M: |M|([−R, R]) ~ 4e^{R/2}, by
     the PNT.
   - Source found and cited: Arias de Reyna 2402.10604 p. 2 and Lemma 2 (CITED-READ), with Kurasov–Sarnak p. 1 for
     the consequence. F0 is a known fact.
   - Matching edits in §1a(b), the §7 table, and KT38.
2. **KT41 and the Shaughnessy bug hunt (bb: TW is unfair if the FE is used).**
   - Checked: the argument uses the FE twice, in the leftward contour shift and in Theorem A.9(b).
   - **Run verbatim on DH** (FE plus the off-line zero 0.808517… + 85.699348…i; ARB box, Arda main telperion/examples/quasicrystal/zoo_data/dh_zeros.json (rigorous segment winding, #740)): every step goes
     through, and the conclusion "all DH zeros on the line" is false. So DH refutes the argument.
   - **TW:** only the FE-free half ("β ≤ 1/2", and the non-vanishing clause) is stateable. That half is refuted by
     ρ_0 (unconditional) and by TW's poles on Re s = 0.35 (placement conditional on RH; beurling3). The FE half is not
     stateable.
   - KT41 was rewritten: DH first, TW second with a stateability step, and a temperedness pre-check.
   - Two further errors found while re-reading:
     - **Error 0:** Prop. A.5 is false. Σ_p δ_{ln p} has mass ~e^R/R and is not tempered, and the "proof" uses a
       divergent series. This alone voids Theorem A.6's use.
     - **Error 5:** the Perron formula is for the Λ-weighted sum, not the unit-weight prime sum, so the zeros enter
       as branch points of log ζ, not poles.

---

## Review applied (bb referee) — 2026-10-15

Source: [auditor's tree]/review_wall6_Q2/REVIEW_wall6_Q2_2026-10-15.md, read in full. Its addendum judges the 23:16 version
and overrides the earlier sections where they conflict. **Verdict NO stands; no category (iii).**

1. **FF crystal mechanism (§0, §1a).**
   - The FF zero measure's transform has weights −Σ_j e^{imθ_j}, not N_m.
   - The real separating mechanism is that the pole term is atomic on the same lattice over F_q, and cancels atom by
     atom, while for ζ it is absolutely continuous, so nothing cancels.
   - Also added: the DH/EP5 claim rests on the spectral side only.
2. **Arias de Reyna (⇐) (§5a).** Added the possible-cancellation gap and its one-line fix: choose β − 1/2 > (Θ − 1/2)/3.
3. **Shaughnessy (§6).**
   - Added error 5b, the k/contour-variable conflation in (17)–(21), with bb's N3 numerics: growth like √x/log x at
     every k, and self-refutation on γ_1.
   - Added the complex-dual-frequency point against Lemma A.7.
   - Corrected TW's ρ_0 to **unconditional**, in §6, KT41 and the early-review log. Only θ and the pole placement
     need RH.
4. **KT40.** The twist is now applied jointly to (P, Q), as (P(e^{iθ}·), Q(e^{−iθ}·)).
5. **Vedana's RH clause (§5c, §5c′ Net, §7, §9).** Now reads "η = m_L(δ_{i/2} + δ_{−i/2}) ⇔ F's only pole in C_+ is
   i/2". It is still a restatement.

Not changed (the addendum withdrew or accepted these):
- F0's per-window "≍ log T" stays, since it is scoped under RH and S(T) = O(log T/log log T).
- KT38's scope caveat: first left out (it was not in the lead's list), then applied at the lead's request. KT38 now
  sends exponential-growth and density-subtracted frameworks (Gonçalves Thm 4, Arias de Reyna) to KT39.
- The KT41 split is already as requested.
6. **Heading collision (bb, cosmetic).** The Gonçalves section "### 5b" was renamed "### 5g", so it no longer collides
   with Shaughnessy error 5b. Its one cross-reference (§5f, Mazáč–Richard–Strungaru bullet) was updated. The section
   keeps its position after §5a.


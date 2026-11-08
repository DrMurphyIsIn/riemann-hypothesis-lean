# DQ-1 R2: Dyson's programme in the right class (crystalline measures with growth)

2026-10-31. Research agent R2 (AI), for the DQ-1 lead. Not reviewed by bb. conjecture1_proved = False.
**This is not progress on RH.** Nothing here is a route to RH. The best output is one negative structural proposition
(C1), together with a small numerical check of it.

Label conventions:
- **CITED-READ:** read at source this session, with the part named.
- **WALL-6-READ:** read at source by WALL-6 Q2 (wall6/Q2/literature.md) and not re-read here. I use these only for
  context.
- **FROM MEMORY:** not load-bearing anywhere.
- **PROVED (here):** my own argument, unreviewed.

## Verdict

**The key question has a YES.** A classification that admits exponential spectral growth exists:
- Gonçalves 2312.11185, Theorems 1 and 4, on the real line;
- Vedana 2608.10121, Theorems 1 and 2, on a strip.

Both allow exactly the growth class of ζ's explicit-formula pair.

**What it implies: nothing new.**
- **Real-line class.** The pair of a pole-free L(s, χ) belongs to this class iff L(s, χ) has no zeros with
  Re s > 1/2 (C2). That is a restatement of GRH, so it is circular (F3/KT39) and collapses (F7).
- **Strip class.** Vedana's class holds ζ, DH and EP5 on equal terms, so it is blind.
- **ζ against DH.** The classification separates ζ's pair from DH's only through RH itself, which is KT43(b).
- **The paper's concepts.** They fit only as the classical dictionary (C4), where the distance to the class is Θ − 1/2
  and de Bruijn turns it into Λ ≤ 2(Θ − 1/2)².
- **The heat flow.** It leaves the class at every t > 0 (C1). Crystalline structure exists only at t = 0, so the two
  machineries live at different times and cannot be composed.

**Direction R2 is dead as an RH route.**

---

## (i) Literature map

### A. The classification that admits exponential growth (the answer to the key question)

**Gonçalves, "A classification of Fourier summation formulas and crystalline measures", 2312.11185.** CITED-READ:
Def. 1 and Remark 1 (pp. 4–5), Thm 1 (pp. 5–6), Thm 3 and Remarks 3–4 (pp. 7–8), Thm 4 with its proof (pp. 9–10),
Remark 6 (p. 11), Thm 5 (p. 12). Read from wall6/Q2/refs/2312.11185.txt.
- **Definitions.**
  - An FS-pair (μ, a) is a strongly tempered real measure μ on ℝ, *not necessarily discrete*, with
    ∫φ̂ dμ = Σ a(λ)φ(λ).
  - "a has exponential growth" means Σ|a(λ)|e^{−c|λ|} < ∞ for some c.
- **Thm 1 (deg μ ≤ 2, a of exponential growth).** f(z) = ½a(0) + Σ_{λ>0} a(λ)e^{2πiλz} is holomorphic on ℂ₊, and
  almost periodic on Im z > c₁. It satisfies (III) and (IV), with exp f of bounded type. Conversely, (II)–(IV) give a
  pair.
- **From the proof of Thm 4 (p. 10).** f = ih + (1/2πi)∫(1+tz)/(t−z) dμ(t)/(1+t²), so **Re f(x+iy) = ½(P_y∗μ)(x)**,
  with the Poisson kernel P_y. I use this identity in C1.
- **Thm 3 and Thm 4.**
  - For locally finite μ (crystalline, with exponential growth), μ is a combination of four Hermite–Biehler
    phase-point measures Σ_{φ_j(γ)≡0 (π)} δ_γ/φ_j′(γ).
  - μ ≥ 0 ⇔ a single HB function.
  - If μ is ℕ-valued, then A₁ = B₁′.
- **Remark 6 (p. 11).** The Guinand difference for even primitive χ₁, χ₂ of distinct moduli:
  - μ = 2π(Σδ_{γ₁} − Σδ_{γ₂});
  - a = log(N₁/N₂)·1₀ + Σ Λ(n)(χ₁ − χ₂)(n)n^{−1/2}(1_{±log n/2π}).
  - It is an FS-pair, "assuming the Riemann Hypothesis for both L-functions", through B_j(z) =
    (N_j/π)^{−iz/2}Γ(1/4 − iz/2)L(χ_j, 1/2 − iz) and E_j = B_j′ − iB_j being HB.
- **Thm 5.** Uniformly discrete support, masses bounded below, a spectral gap (0, b) and exponential growth ⇒ E is
  HB of finite exponential type.
  - It needs u.d. support, so it is inapplicable to ζ (F0).

**Vedana, "Classification of Fourier summation formulas on a horizontal strip", 2608.10121.** CITED-READ: abstract,
§1, Thm 1, the start of Thm 2 (pp. 1–8).
- μ = ν + η, with off-real atoms η at the poles of F.
- F is almost periodic on Im z > c, and meromorphic on ℂ₊.
- The Selberg-class explicit formulas fit unconditionally. WALL-6 Q2 §5c′ checked that DH and EP5 also satisfy its
  hypotheses (WALL-6-READ).

### B. Fourier quasicrystals (polynomial growth): all inapplicable to ζ by F0

**Wei 2610.10652 v2 (25 Oct 2026).** CITED-READ: §1 (Defs 1.1–1.2, Thms A–D), Thm 9.1 (p. 52), Thm 10.1 (p. 53).
- Integer-mass FQ measures on ℝ^d are exactly the sections of effective Lee–Yang cycles by matrices with positive
  maximal minors.
- Def. 1.1 imposes Σ|a_x| + Σ|c_ξ| ≤ CR^{N₀}, which is polynomial growth.
- Thm D: the spectrum generates a free group of finite rank n, and #(Λ′ ∩ B_R) = O((1+R)^n).
- So **every integer-mass FQ is finite-rank.** ζ's spectrum {log n} has infinite rank and exponential mass. The paper
  answers AKKV Questions (1), (2), (4).
- In dimension 1 this is the full answer to "does every positive-integer-mass FQ arise from Lee–Yang?": **yes**
  (OU 2009.12810 + ACV 2303.03201, WALL-6-READ; Wei re-proves it).

**Olevskii–Ulanovskii, "A simple crystalline measure", 2006.12037.** CITED-READ: whole paper.
- Any ψ ∈ Exp and φ ∈ Exp_s give a Poisson formula with c_λ = ψ(λ)/φ′(λ), via contour integration of fψ/φ against
  the half-plane geometric expansions of 1/φ.
- p. 7: "If the set Λ_φ does not lie on ℝ, a similar argument shows that the coefficients a_s have at most exponential
  growth."
- This is the explicit-formula mechanism with φ an exponential polynomial.

**Tselishchev 2608.09354.** CITED-READ: whole paper.
- Λ = ±{a + n₁ + n₂√2 + n₃√3 : n_i ≥ 0} has unbounded (cubic) density, and δ̂_Λ = cδ₀″ + atoms on Z ∪ Z/√2 ∪ Z/√3.
- The proof is the OU contour method with Φ = Π sin(πω_j z).
- It answers the tiling question of Kolountzakis–Lev [KL21, §6.3]. The KL21 and Lev–Reti 2021 content is known to me
  only through Tselishchev pp. 2–4.
- **Relevance:** crystalline measures with growing density exist, built from finite products of sines. Nothing in
  them is arithmetic.

**Boyvalenkov–Favorov 2503.19567.** CITED-READ: whole paper.
- Thm 2: if μ is positive (or translation bounded) and μ̂ = Σb_γδ_γ is pure point, then Σ|b_γ|²δ_γ is translation
  bounded.
- **Side remark (PROVED here, one line).** No positive measure on ℝ has a pure-point spectrum carrying ζ's prime atoms
  Λ(n)n^{−1/2} at log n. The reason: Σ_{X<n≤eX} Λ(n)²/n ≍ log X is unbounded (PNT).
  - This is a slightly sharper F0. It is not used below.

**Lev–Olevskii; Meyer; Kurasov–Sarnak; ACV; Favorov 2311.02728; BRS.** WALL-6-READ (literature.md §§1–5).
- I re-read Kurasov–Sarnak p. 1 this session (CITED-READ): Guinand's explicit-formula example "does not give a Fourier
  quasicrystal, even assuming the Riemann hypothesis".

**Kulikov–Nazarov–Sodin 2306.14013** (uniqueness pairs). Abstract only (CITED-ABS). No ζ content.

**Mazáč–Richard–Strungaru 2605.23884.** Only via Wei p. 3, which says strong almost periodicity ⇔ translation
boundedness. Not used.

### C. Dyson and Guinand

**Dyson, "Birds and Frogs", Notices AMS 56(2), 2009, pp. 214–215.** CITED-READ (wall6/Q2/refs/dyson_birds_frogs.txt).
- Definition: "a pure point distribution that has a pure point spectrum".
- Claim: under RH the zeros "form a one-dimensional quasi-crystal", with transform masses "at each of the logarithms of
  ordinary prime numbers and prime-power numbers".
- Proposal: "pretend that we do not know that the Riemann Hypothesis is true … obtain a complete enumeration and
  classification of one-dimensional quasicrystals".
- Dyson's literal claim omits the absolutely continuous Γ-density and the pole term, so ζ is not in his class.
  Gonçalves's FS-pairs are the class that does contain the corrected object.

**Guinand 1959.** Not accessed. Its content is known only through Gonçalves Remark 6 and KS p. 1 (CITED-READ).

### D. Heat flow inputs (for C1)

**Polymath15, 1904.12438.** CITED-READ: pp. 1, 4, 6, 9, 30–31, 56–60.
- eqs (6)–(11): M_t, α, B_t(x+iy) = M_t((1+y−ix)/2).
- Thm 1.3 (13)–(24), including b_n^t = exp((t/4)log² n) and Re s* ≥ (1+y)/2 + (t/4)log(x/4π) − ….
- Thm 1.5 and **Prop. 9.1(i)**: for 0 < t ≤ 1/2, x ≥ exp(C/t), |y| ≤ 10,
  H_t(x+iy) = (1+O(x^{−ct}))M_t((1+y−ix)/2) + (1+O(x^{−ct}))M_t((1−y+ix)/2).
- Lemma 9.2.

**Rodgers–Tao, 1801.05914.** CITED-READ: pp. 1–8, 19–27.
- Lemma 4; Thm 9; Cor. 10; Thm 11 (zero ODE).
- **Remark 2:** Ki–Kim–Lee [14, Thm 1.14] show that "regardless of the value of Λ, the zeroes of H_t will be spaced
  like an arithmetic progression on average for any positive t".

### E. Our own records read

- DQ-1 RESEARCH_DIVE.md, PLAN.md, REVIEW_PLAN_DQ1.md (bb's Kronecker–Hurwitz lemma);
- wall6/gates/gate0.md; wall6/Q2/literature.md (all 807 lines);
- KT_INDEX rows KT38–KT43;
- the Λ_χ paper [local path] §§1, 3: de Bruijn Thm 3.x as formalised, the even-Hadamard
  step, Gauss's sign remark, Prop. "zero strip", and Cor. "real zeros of strip".

---

## (ii) Candidates

Notation:
- H_t is the de Bruijn–Newman family (Rodgers–Tao (4)), with zeros x_j(t).
- s = (1+y−ix)/2.
- B_t(z) = M_t((1 − iz)/2), Polymath's Stirling factor.
- "Class G" means real-antipodal FS-pairs (μ, a) with deg μ ≤ 2 and a of exponential growth (Gonçalves Thm 1).
- "Class V" means Vedana's strip pairs.

### C1. Instant de-crystallisation under the de Bruijn flow (TOP CANDIDATE; a NO-result)

**Statement.**
- **Hypotheses.** Fix t > 0 with t ≥ Λ. Unconditionally this means any t ≥ 0.2, by Platt–Trudgian as cited in the
  Λ_χ paper §1. Let W be any locally integrable density with W(x) = (1/4π)log(|x|/4π) + o(1) as |x| → ∞, and put
  μ_t := Σ_j δ_{x_j(t)} − W(x)dx.
- **(a)** For every y ≥ 2, (P_y∗μ_t)(x) → 0 as |x| → ∞.
- **(b)** Consequently there is **no a** such that (μ_t, a) ∈ class G. By linearity, the same holds for μ_t − q dx
  whenever q dx is itself a class-G measure; for example, any absolutely continuous measure with an almost-periodic
  density whose spectrum is discrete and of exponential growth.
- **(c) Contrast at t = 0.** For a pole-free real primitive L(s, χ) under GRH, the corresponding pair is in class G,
  and Re f(·+iy) = (1/2π)Re(L′/L)-type is a non-zero almost-periodic function.
- **(d) Quantified damping.** At height x, the "Bragg amplitude" of P_y∗μ_t at frequency (log n)/2 is damped relative
  to t = 0 by the factor b_n^t · n^{−(t/2)Re α(s)} ≈ e^{(t/4)log²n} · n^{−(t/4)log(x/4π)}, which tends to 0 with x.

**Proof (PROVED here, modulo bb's check).**
1. **Zero sum as a log-derivative.** For t ≥ Λ, H_t is even, real and of order < 2. It has the even Hadamard product
   (Λ_χ paper §3, step 3), with real zeros. So H_t′/H_t(z) = Σ_j 1/(z − x_j), and therefore
   (1/π)Σ_j y/((x−x_j)²+y²) = −(1/π) Im H_t′/H_t(x+iy).
2. **Comparison with B_t.** Use Polymath Prop. 9.1(i) for 2 ≤ y ≤ 9, together with |M_t(s₋)/M_t(s₊)| ≤ e^{0.02y}(x/4π)^{−y/2}
   (their (20)). This gives H_t/B_t = 1 + O(x^{−c′}) on discs of radius 1. A Cauchy estimate then gives
   H_t′/H_t = (log B_t)′ + O(x^{−c′}).
3. **The Γ-density.** −(1/π) Im (log B_t)′ = (1/2π)Re[α + (t/2)αα′](s) = (1/4π)log(x/4π) + O(log x/x), from Polymath
   (9), (43) and (100).
4. **The compensator.** P_y∗W = (1/4π)log(x/4π) + o(1), because P_y∗log|·| = log|x+iy|. So P_y∗μ_t(x) = o(1) for
   2 ≤ y ≤ 9.
5. **All larger heights.** The measure μ_t has degree ≤ 2, and P_y∗μ_t is bounded and tends to 0. The semigroup
   P_{y+y′} = P_{y′}∗P_y then extends (a) to every y ≥ 2.
6. **Almost periodicity forces vanishing.** Suppose (μ_t, a) ∈ G. Then Re f(·+iy) = ½P_y∗μ_t is Bohr almost periodic
   for y > c₁ (Thm 1(II)) and tends to 0, so it is ≡ 0.
   - Take any x₀. Pick an ε-almost period τ large enough that |F(x₀+τ)| < ε. Then |F(x₀)| < 2ε.
7. **Conclusion.** So f ≡ i·const on ℂ₊, hence P_y∗μ_t ≡ 0 for all y > 0, hence μ_t = 0. That contradicts the unit
   atoms at x_j. ∎
- **Strip version (0 < t < Λ, possible only if RH fails).** Only finitely many zeros are non-real (Polymath Thm 1.5(i),
  CITED-READ p. 60). The same argument with Vedana's F (almost periodic on Im z > c, Thm 1) excludes class V too.

**Relation to the de Bruijn machinery.**
- C1 states that the strip contraction and the crystalline classification **do not compose along the flow**.
- The flow moves any finite strip toward ℝ (Thm 3.x of the paper). Over the same time it moves the zero measure out of
  every exponential-growth FS class, because the height-dependent damping n^{−(t/4)log x} is not almost periodic.
- The thing that breaks Bohr-torus translation invariance here is the archimedean chirp M_t (F1). That same chirp is
  what destroys the crystal at t > 0.

**Numerical check (COMPUTED; mpmath, 1 core per run, ~6 min).**
- Files are in R2/calc/:
  - decryst.py (md5 4ddfada207118de1be34fe8f995ae6e4);
  - analyse.py (4e5a9451118ec1ee2fb917e81f7a64ea);
  - out_t0.txt (31dd786407ee451433b19d41b38785fe);
  - out_t04.txt (2236c686bc1d2d9c63065c2bc5cc5057);
  - analysis.txt.
- **Method.** I computed R_t(x) = −(1/π)Im[H_t′/H_t − (log B_t)′](x+2i) for t ∈ {0, 0.4}, x ∈ [30, 260] (step 0.25).
  - The integrals use 1400-node Gauss–Legendre quadrature of Rodgers–Tao (4) at 70 digits.
  - **Control:** at t = 0 the quadrature agrees with the exact (1/2π)Re ζ′/ζ(s) + (Γ − Stirling) to all 12 printed
    digits at all 921 points.
- **Results.** Hann-windowed Bragg amplitudes, ratio t = 0.4 : t = 0, against the predicted factor in (d):

| window | n = 2 measured / predicted | n = 3 measured / predicted | n = 5 (leakage from n = 4) |
|---|---|---|---|
| [30, 110] | 0.9327 / 0.9313 | 0.9360 / 0.9340 | 1.035 / 0.982 |
| [100, 180] | 0.8875 / 0.8877 | 0.8677 / 0.8657 | 0.915 / 0.879 |
| [180, 260] | 0.8615 / 0.8604 | 0.8248 / 0.8238 | 0.839 / 0.817 |

- The t = 0 amplitudes match (1/2π)Λ(n)n^{−3/2}: 0.0390, 0.0336 and 0.0229 predicted, against 0.0390, 0.0335–0.0345 and
  0.020–0.025 measured.
- The RMS ratio falls 0.97 → 0.91 → 0.87.
- **Honest scale.** The decay is real but slow, like x^{−(t/4)log n}. At accessible heights it is a 15% effect, not a
  collapse. These numbers check my derivation and conventions. They do not certify the asymptotic statement, which
  rests on Polymath's proved estimate.

**FILTER.**

| Line | Score |
|---|---|
| F1 | pass: H_t keeps the archimedean factor; not a torus property |
| F2 | pass: it is posed in the class that admits e^{R/2} growth, with its hypotheses named (deg ≤ 2, exponential growth) |
| F3 | n/a: no converse is used |
| F4 | pass: genuine de Bruijn flow on Φ, not Curie–Weiss |
| F5 | pass: no truncation, no Euler-product step |
| **F6** | **FAIL as a separator.** The proof uses only the Γ-factor asymptotics. The same statement should hold for DH and EP5 (FROM MEMORY that Polymath-type asymptotics extend to them; not checked), so it is not ζ-specific. Not run on TW/G/N8/BDR/PT2. |
| F7 | pass: not RH restated |
| F8 | n/a |
| **F9** | **FAIL on novelty.** This is the rigorous, quantified form of E3's NEGATIVE (universal damping of heat-flow diffraction), and the FS-class translation of Ki–Kim–Lee Thm 1.14 / Polymath Thm 1.5. |

**Probabilities.**
- C1 is true as stated: **0.85** (the risks are the y-range/constant bookkeeping in step 2, and the deg/strongly-
  tempered definitions).
- It gives any RH leverage: **< 0.5%**.
- Its value is as a kill-test: KT-candidate "no crystalline/FS-class property can be transported along the de Bruijn
  flow; it exists at t = 0 only".

### C2. Spectral-first Dyson in class G is GRH restated

**Statement.**
- Let χ be primitive and non-principal, so L(s, χ) has no pole.
- Let a_χ be the unconditional prime-side function from −L′/L, with atoms at λ = ±log n/2π. Normalise
  s = 1/2 − iz, so that e^{2πiλz} = n^{iz} matches Gonçalves's convention.
- Then a_χ is the spectral side of some class-G pair (μ, a_χ) ⇔ L(s, χ) ≠ 0 for Re s > 1/2.
- When such a μ exists it is unique (Fourier injectivity), namely Σδ_γ − W_χ dx.
- For ζ, the pole term 2cosh(x/2)dx is not of the form Σa(λ)δ_λ, so ζ is in class G for no μ. It lives in class V, with
  η ∋ ±i/2.

**Proof sketch.**
- (⇒) Thm 1(I) makes f holomorphic on ℂ₊. Here f is −L′/L(…) plus Γ terms, which has poles at the zeros with β > 1/2.
- (⇐) Explicit formula and growth checks. Gonçalves Remark 6 does this for the difference of two characters.

**De Bruijn relation.** None directly. Via Gonçalves Thm 4 the conclusion is "E = B′ − iB is HB", which is the
de Branges–Lagarias/Laguerre–Pólya reformulation (FROM MEMORY for that literature; not load-bearing).

**FILTER.**

| Line | Score |
|---|---|
| F1 | pass |
| F2 | pass: this is the class that escapes F0 |
| **F3** | **FAIL:** the input "μ on ℝ" (equivalently, f holomorphic on ℂ₊) is GRH. On DH it "breaks", but only because of DH's off-line zeros, which is KT39's circular case. |
| F6 | **FAIL:** it rejects DH at RH itself, not at the Euler-product axiom DH lacks (closure rule) |
| **F7** | **FAIL:** restatement (the Gonçalves-form of Arias de Reyna Thm 3; Vedana's η-clause) |
| F4, F5, F8, F9 | n/a |

**Probabilities.** True: **0.95**. Leverage: **0**.

### C3. Guinand differences and the uniform χ-family as signed crystalline measures

**Statement.**
- For real primitive χ₁ ≠ χ₂, Remark 6 gives a genuinely crystalline pair (discrete on both sides) under GRH for both:
  μ₁₂ = 2π(Σδ_{γ_{χ₁}} − Σδ_{γ_{χ₂}}).
- The weighted family sums Σ w_χ μ_χ with Σw_χ = 0 within each (conductor, parity) class are crystalline under GRH for
  every member. Thm 4 then splits them into positive parts, each a single HB phase measure.
- Candidate idea: a family-level (uniform-in-χ, as in the Λ_χ paper) positivity or classification statement that does
  not need GRH member by member.

**Assessment.**
- Thm 4's positive parts are exactly the individual zero sets. So any family statement in class G is GRH for each
  member.
- The family {χ} is a set of finite-order twists. Statements uniform over it are twist-orbit statements (F1/KT40). They
  are not torus-wide, because the characters carry FEs, but nothing ζ-specific survives.
- Real primitive characters have unbounded density as a union, so Thm 5 (u.d.) is inapplicable.

**FILTER.**

| Line | Score |
|---|---|
| F1 | partial: twist orbit |
| F2 | pass |
| **F3** | **FAIL** |
| F6 | **FAIL:** DH − L(·, χ mod 5) has the same Γ and conductor; its difference is not on ℝ, again only by RH |
| **F7** | **FAIL** |

**Probability of leverage: 0.01.** Dead.

### C4. "Distance to the class" and de Bruijn: the dictionary for the Λ_χ paper (NOT NEW)

**Statement.**
- **Abscissa.** Let Θ_L = sup Re ρ. Define c*(L) as the least c ≥ 0 such that the shifted pair (μ_c, a_c), with
  a_c(λ) = a(λ)e^{−2πc|λ|} and f_c = f(· + ic), has f_c holomorphic on ℂ₊; that is, the shifted pair is in class G
  (class V with η = pole atoms only, for ζ). Then c* = Θ_L − 1/2. I expect (III) and (IV) to hold automatically for
  these f, but I have not checked this.
- **Growth rate.** Equivalently, the exponential growth rate of the pole-subtracted prime side is Θ_L − 1/2. This is
  classical: ψ(x) − x = O(x^{Θ+ε}) and Ω(x^{Θ−ε}) (FROM MEMORY, standard; not load-bearing).
- **De Bruijn.** In H-coordinates the strip half-width is D = 2c*, so the paper's Cor. "real zeros of strip" gives
  **Λ_L ≤ D²/2 = 2c*²**. The Λ_χ paper is the case c* ≤ 3/8 uniformly over real χ (OpenAI's 7/8 half-plane):
  Λ_χ ≤ 2(3/8)² = 9/32.

**How the paper's three concepts fit.**
- **Strip contraction.** It converts the distance to the Dyson/Gonçalves class into a de Bruijn–Newman bound.
- **Gauss-sign evenness.** It is invisible on the FS side. Gonçalves Remark 1 splits every FS-pair into real-antipodal
  pairs, so the sign is never needed there. This mirrors the paper's own remark that ε matters only for the even-kernel
  form of de Bruijn.
- **Uniform family over χ.** It is the statement that c* ≤ 3/8 for the whole family.

**FILTER.**

| Line | Score |
|---|---|
| F1–F5 | pass |
| **F6** | **holds verbatim for DH and EP5**, with their own sup β > 1, so it is not ζ-specific. The pole-inclusive growth rate 1/2 (−F′/F absolutely convergent on Re s > 1) does exclude DH and EP5 (zeros with β > 1), but TW holds it with an off-line zero, so KT43(d) kills it as a criterion. |
| **F7** | **FAIL at the endpoint:** c* = 0 ⇔ RH. Improving c* is the classical zero-free-region problem. |

**Probabilities.** True: 0.9. New: **0** (it is the paper's chain, reworded).

---

## (iii) Top candidate and its cheapest falsifier

**Top: C1.** It is the only candidate with new content. It is a NO-result, not a route.

**Cheapest falsifiers, in order of cost.**
1. **bb desk check of the proof (minutes).** Check three things:
   - Re f = ½P_y∗μ, from Gonçalves's representation on p. 10;
   - that Polymath Prop. 9.1(i) gives H_t′/H_t = (log B_t)′ + O(x^{−c}) on 2 ≤ y ≤ 9 via Cauchy, including the
     holomorphy of H_t/B_t there;
   - the almost-periodic-to-zero step.

   A gap in any of these falsifies (b).
2. **Larger-height Bragg check (≈ 1 core-hour).** Rerun decryst.py at t = 0.4 on x ∈ [1000, 1100], at ~250 digits
   (|H_t| ~ e^{−πx/8}).
   - Prediction for the n = 2 ratio: e^{0.048}·2^{−0.2·Re α} ≈ **0.77** (with Re α ≈ ½log(x/4π) + O(1/x) ≈ 2.21).
   - Prediction for the n = 3 ratio: e^{0.121}·3^{−0.2·Re α} ≈ **0.69**.
   - A plateau at the [180, 260] values (0.86 / 0.82), or growth, falsifies the damping law (d).

   This is not run here; it is optional.

---

## (iv) What is NOT new

- **The existence of the exponential-growth classification** (Gonçalves 2023; Vedana 2026), and its RH-restatement
  character. WALL-6 Q2 §§5a, 5g and 5c already classified these as (ii)/(i). C2 only spells out the converse direction
  of Thm 1(I).
- **F0 and its consequences** for every FQ theorem (Lev–Olevskii, OU, ACV, Wei, Favorov, Meyer). WALL-6 Gate 0 item 1.
  Wei's Thm D (finite-rank spectrum) is one more instance.
- **"Every positive-integer-mass FQ is Lee–Yang"**: yes in dimension 1 (OU + ACV); Wei extends it to ℝ^d. It has no
  bearing on ζ (infinite rank; F0).
- **Crystalline measures with unbounded density** (Tselishchev 2026; OU 2020; Kolountzakis–Lev 2021 via Tselishchev).
  They are real-rooted exponential-polynomial explicit formulas, and are not arithmetic.
- **C1's qualitative content.**
  - Zeros of H_t become arithmetic-progression-like for t > 0: Ki–Kim–Lee, via Rodgers–Tao Remark 2; Polymath
    Thm 1.5.
  - The universal damping of heat-flow diffraction: E3/F9.
  - C1's only addition is the precise FS-class statement and the damping law n^{−(t/2)Re α(s)} for the Bragg terms.
- **C4** is the Λ_χ paper's own chain (FGMPS Rem. 3.1/3.4 + de Bruijn) in crystalline vocabulary.

**Hand-off.** R1 (chirps) should note C1. On the line, the chirp M_t is what both breaks Bohr-torus invariance and
destroys crystallinity at t > 0. So "chirped quasicrystal" frameworks will have absolutely continuous, not pure-point,
spectra away from t = 0.

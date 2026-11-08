# DQ-1 dive 2, S3: cut-and-project and model sets — Dyson's classification with number fields (memo)

2026-10-31. Research agent S3 (dq1_S3), for the lead. Brief: dq1/RESEARCH_DIVE_2.md (md5 5e06c5ba).
All of this is AI work and UNREVIEWED by bb. conjecture1_proved = False. **Nothing here is progress on RH.**

Labels:
- CITED-READ: I read the stated part of the primary text this session (alphaXiv PDF pages or a saved pdftotext).
- CITED-READ (second-hand): I read the citing paper's statement of someone else's result, not the original.
- FROM MEMORY: not read this session. Nothing FROM MEMORY is load-bearing.
- PROVED: proved in this memo, elementary, unrefereed.
- COMPUTED: float-level mpmath (dps 25 or 55); not interval-certified.

## Verdict

**Status after Amendments 1–2 (2026-10-31): OPEN, on the repairs in §Repairs; R2* is the most promising.**

The original analysis below is kept as the record. As first written, it found that every model-set structure I could attach to ζ, to ζ_K
or to the primes lands on one face of the three-way reason. §Repairs attempts a way around each of those obstructions, two or three
levels deep. The original "probability" lines have been replaced by status lines that point to the repairs.

1. **Number-field model sets cannot carry ζ's spectrum (rank lemma, C3).**
   - A Euclidean cut-and-project scheme in ℝ × ℝ^{d−1} gives a Fourier module of ℤ-rank ≤ d. This covers Meyer's model sets for Pisot and Salem
     numbers and Dyson's "quasi-crystal for every PV number".
   - The explicit-formula spectrum {±log n} spans ⊕_p ℤ·log p, which has infinite rank.
   - So no finite-degree number field supplies ζ's quasicrystal, nor ζ_K's.
   - The only scheme with the right module has the Bohr torus as its internal space. Its hull translations are the prime twists, which is face
     **(a)**.
2. **Additive (adelic) model sets escape (a) and (b) but are decided by (c) (C2).**
   - The k-free integers, the y-rough integers and the B-free sets are weak model sets in ℤ × Ẑ, with explicit pure-point diffraction (BMP;
     BHS).
   - The primes are their zero-density limit, and the primes' diffraction is Lebesgue measure for interval averaging (HRS Thm 5.13; HRS Rem. 5.15 builds other autocorrelations from non-interval van Hove sequences) [REVIEW_S3 N1].
   - Diffraction is a limit object and is blind to window translates, which serve as the fakes. The ζ information is in the *rate* (counting
     error), which is the specific point of the hull. That is face **(c)**.
3. **The unit group does supply a second scale, but it is K's, not ζ's (C1, top).**
   - The Pisot inflation εΛ ⊂ Λ of a real-quadratic model set is equivalent to a Fourier series on the unit-angle circle ℝ/Rℤ, R = log ε. The
     model-set zeta decomposes exactly over the angular Hecke Grössencharacter family {L(s, λ_m)}, with spectral shifts πm/R (PROVED; COMPUTED
     to 1.6·10⁻⁶).
   - With a Gaussian window the model-set zeta F of ℚ(√5) has a functional equation s ↔ 1 − s (PROVED; COMPUTED), real coefficients and the
     full inflation structure, and **no Euler product**: it is exactly the "Hecke-type fake" the brief asks for.
   - Its zeros (COMPUTED): all 42 sign changes on Re s = ½ for t ≤ 100 match the Riemann–von Mangoldt main term. There are no zeros with
     0.52 ≤ Re s ≤ 4 for t ≤ 50, and none for 50 ≤ t ≤ 100 either (dps 55).
   - But there is an infinite vertical row of off-line zeros at Re s ≈ 4.09 (spacing 2π/log τ), mirrored by the FE at Re s ≈ −3.09. They
     are caused by the model set's frequencies log α being unbounded below (no leading term), not by the missing Euler product.
   - ζ itself enters only through the m = 0 mode ζ_K = ζ·L(s, χ₅). Any conclusion about ζ from this family is a GRH
     statement for ζ_K, which is CORE's degree-2 clause.
4. **Meyer order on the zeros is the Alternative Hypothesis (C3(iii)).**
   - A Meyer zero set, after unfolding, is AH-type: rank-1 Meyer order gives gaps in cℤ + (F − F) with F finite, and LR's ½ℤ is the
     compatible case [REVIEW_S3 N2].
   - Every known correlation statistic is consistent with it (Lagarias–Rodgers Thm 3.1).
   - An exceptional sequence of Siegel zeros produces it in ranges (Heath-Brown and Conrey–Iwaniec, via Bondarenko–Heap p. 2).
   - So a classification inside Dyson's PV/Meyer class points at the Siegel scenario, not at GUE.

## (i) Literature map

| Source | What I took from it | Label |
|---|---|---|
| Dyson, "Birds and frogs", Notices AMS 56(2) 2009, the quasi-crystal passage (p. 214 ff.; saved wall6/Q2/refs/dyson_birds_frogs.txt l.236–390) | Definition "pure point distribution that has a pure point spectrum"; under RH zeros ↔ log p^k; "a unique quasi-crystal exists corresponding to every Pisot–Vijayaraghavan number"; "search for one corresponding to the Riemann zeta-function and one corresponding to each of the other zeta-functions"; "idle dreams" | CITED-READ |
| Berthé–Yassawi, "Meyer sets, Pisot numbers, and self-similarity…", arXiv 2404.04116 v2 | Def. 1.2 (Delone, Meyer: Λ − Λ ⊂ Λ + F); Thm 2.2 = Meyer 1995 Thm 6: Λ Meyer and βΛ ⊂ Λ ⇒ β Pisot or Salem, and conversely every Pisot/Salem β preserves some model set; Thm 2.4 (Meyer ⇔ harmonious, Delone case); Thm 2.5 (powers of β harmonious ⇔ Pisot/Salem); Ex. 2.6 the Fibonacci model set {m + nφ : m + nφ′ ∈ [−1, φ−1]} is φ-invariant because φ is a quadratic unit; the Meyer construction takes L = ring of integers of ℚ(β), window \|σ_i(x)\| ≤ 1 (pp. 5–8) | CITED-READ |
| Moody, "Model sets: a survey", math/0002020; Konieczny 2103.02289 | Every Meyer set is a Delone subset of some model set (Moody l.249, Meyer's theorem); regular model sets have pure-point spectrum (l.807); the equivalences (Λ−Λ u.d.) ⇔ (Λ ⊂ M + F) for relatively dense Λ | CITED-READ (second-hand), via MQ-1 mq1/M1/target.md:195–211 |
| Baake–Moody–Pleasants, "Diffraction from visible lattice points and kth power free integers", math/9906132 | Prop. 11: dens F_k = 1/ζ(k), error O(R^{−1+1/k}) (p. 29–30); Thm 5: F_k pure-point diffraction on rationals with (k+1)-free denominator q, intensity ζ(k)⁻² ∏_{p\|q}(p^k − 1)⁻² (p. 33); adelic cut-and-project scheme ℝ ← A_ℚ → ∏(ℤ_p), window ∏(ℤ_p∖p^kℤ_p), empty interior, Haar volume 1/ζ(k) "astonishing… no explanation"; translating the window can make the set empty (pp. 34–37) | CITED-READ |
| Baake–Huck–Strungaru, "On weak model sets of extremal density", 1512.07129 | Weak model sets; maximal density ⇔ autocorrelation = dens(L)·ω_{c_W} (Prop. 5); Thm 7: pure point, γ̂ = Σ_{u∈L⁰} \|a(u)\|² δ_u, a(u) = (dens Λ/θ_H(W))·1̂_W(−u*); hull ergodic, Λ generic (Thm 16, Cor. 17); coprime lattice families, B-free sets, number-field analogues (§6, Prop. 20, Cor. 21) | CITED-READ |
| Humeniuk–Ramsey–Strungaru, "Diffraction of the primes and other sets of zero density", 2406.13687 v2 | Counting diffraction (Def. §3; Thm 3.10, 3.12); primes: density autocorrelation 0 (Thm 5.2), counting autocorrelation δ₀, diffraction = Lebesgue (Thm 5.7, 5.13), proof by Brun–Titchmarsh/sieve only (Prop. 5.4); same Lebesgue diffraction for {aⁿ}, {n!}, Fibonacci numbers (Ex. 4.5–4.7); prime powers (Prop. 5.17); finite-approximation "Bragg peaks" are artefacts (Rem. 5.8, 5.12) | CITED-READ |
| Lagarias–Rodgers, "Higher correlations and the Alternative Hypothesis", 1905.12123 | AH (Conj. 2.2); Thm 3.1: a deterministic sequence with gaps in ½ℤ matching every proved band-limited n-level correlation (Montgomery, Hejhal, Rudnick–Sarnak; Thm 2.4); K_Alt (eq. 3); "δ < 1/2 positive proportion… would imply no Landau–Siegel zeros" (p. 2) | CITED-READ |
| Bondarenko–Heap, "Siegel zeros and small gaps…", 2608.07399 | p. 2: Heath-Brown (unpublished): an exceptional sequence ⇒ long ranges where almost all normalised gaps are half-integers; Conrey–Iwaniec: a Siegel zero ⇒ #{gaps < ½ − ε} ≪ T(log T)^{4/5}; Thm 1, Cor. 2: on RH + an exceptional sequence, μ < 0.4733, so strong AH (½ℤ + o(1)) cannot hold | CITED-READ (Heath-Brown and CI second-hand) |
| Kopp, "Indefinite zeta functions", 1912.12364 | Mellin transforms of Zwegers–Vignéras indefinite theta; FE about s = g/2; "not (generally) Dirichlet series"; g = 2 specialises to differenced ray-class zetas of real quadratic fields (Thms 1.1–1.3, §5, §7). Nearest literature object to F in C1 | CITED-READ (§§1, 5, 7) |
| Lapidus, "The sound of fractal strings and the Riemann hypothesis", 1505.01548 | Lapidus–Maier: (ISP)_D true ⇔ no zeros on Re s = D (Thm 14); RH ⇔ (ISP)_D for all D ≠ ½ (Thm 15); Lapidus–van Frankenhuijsen (and earlier Putnam): ζ has no infinite vertical arithmetic progression of zeros (p. 5) | CITED-READ |
| Lapidus et al., 2305.09050 (diffraction of complex dimensions, lattice case) | Title/abstract only: Lagarias's diffraction formula generalised to lattice self-similar strings | abstract only |
| Baake et al., 2110.02520 (power-free points in quadratic fields); 2311.18454 (k-free in cyclotomic fields); 2606.30132 (visible points in cut-and-project sets) | Number-field and model-set versions of the weak-model-set sieve sets | abstract only |
| Lagarias, "Mathematical quasicrystals and the problem of diffraction" (2000) | NOT ACCESSED: not in the alphaXiv index. WALL-6 also did not access it. | — |
| Baake–Grimm, *Aperiodic Order* vol. 1 | Not accessed directly; used only through BHS (who cite it for the torus parametrisation and Thm 9.4) | — |
| Hecke (Grössencharaktere), Tate's thesis; the class-number formula hR = √D·L(1, χ_D)/2 | Background only, not load-bearing (C1's identity is proved and checked independently) | FROM MEMORY |

Own record read: CORE.md (v2026-10-19.14); dq1/SYNTHESIS.md, RESEARCH_DIVE.md, RESEARCH_DIVE_2.md; qc1/gates/gate0.md (QC-1 verdict and items 1–6);
wall6/Q2/literature.md §§0, 6–8 (KT38–KT42); mq1/PLAN.md §2 and M1/target.md:195–211; memory note project_g_programme_closed.

## (ii) Candidates

The F-lines are those of RESEARCH_DIVE.md (F1–F9) and RESEARCH_DIVE_2.md (F10–F12). "Fails" names the line that kills a candidate.

### C1 (TOP). The unit-group second scale: real-quadratic model sets, Pisot inflation, and the angular Hecke family

**Setting.** K real quadratic with class number 1 and fundamental unit ε > 1, R = log ε. The model-set Dirichlet series of a window g (even,
bounded, rapidly decreasing on ℝ) is

  Z_g(s) := Σ_{α ∈ O_K, α > 0} g(α′) α^{−s}  (Re s > 1).

Write λ_m(𝔞) = |α/α′|^{πim/R} for 𝔞 = (α), m ∈ ℤ. This is the angular Grössencharacter; it is trivial on units because |ε/ε′| = ε², and
(ε²)^{πim/R} = e^{2πim}. Write g̃(w) = ∫₀^∞ g(y) y^{w−1} dy.

**C1(i), decomposition (PROVED; COMPUTED).**

  Z_g(s) = (1/R) Σ_{m∈ℤ} g̃(s + 2πim/R) · L(s + πim/R, λ_m).

*Proof.* Group α by ideal 𝔞 = (α), N = N𝔞. The positive elements of 𝔞 have |α| = N e^{v}, |α′| = e^{−v} with v ∈ θ(𝔞) + Rℤ, where
θ(𝔞) = ½ log|α/α′| − ½ log N. Multiplying by ε shifts v by R. So Σ_{α∈𝔞, α>0} g(α′)α^{−s} = N^{−s} Σ_k φ_s(θ + kR), with
φ_s(v) = g(e^{−v})e^{−sv}. Poisson summation in k gives (1/R) Σ_m φ̂_s(m/R) e^{2πimθ/R}, and φ̂_s(m/R) = g̃(s + 2πim/R). Finally
e^{2πimθ/R} = λ_m(𝔞) N^{−πim/R}. ∎

The Pisot inflation εΛ_W ⊂ Λ_W of the model set (Berthé–Yassawi Ex. 2.6) is exactly the periodicity v ↦ v + R used here. **The regulator R is
the spacing of the spectral shifts πm/R.** That is the second scale (F11): it is named, and it is K's.

- Check (COMPUTED, K = ℚ(√5), ε = τ = (1+√5)/2, g(y) = e^{−πy²/√5}, ideals with N ≤ 2·10⁵, |m| ≤ 3):
  - at s = 2, F = 0.858986015 against 0.8589844237, a difference of 1.6·10⁻⁶. This equals the predicted ideal-sum tail, about
    0.74 · (2R/√5)/N_max ≈ 1.6·10⁻⁶;
  - at s = 2 + 3i, the agreement is to 1.1·10⁻⁷;
  - the m = ±1 terms contribute −1.3·10⁻⁴ at s = 2, so they are genuinely tested.

**C1(ii), the Hecke-type fake with an FE (PROVED; COMPUTED).** Take K = ℚ(√5) and g(y) = e^{−πy²/√5}, so that
F(s) := Σ_{α∈ℤ[τ], α>0} e^{−πα′²/√5} α^{−s}.
- Let θ(u) = Σ_{α∈ℤ[τ]} e^{−π(uα² + α′²)/√5}.
- Poisson summation on the lattice {(α, α′)} (covolume √5, trace-dual (1/√5)ℤ[τ]) gives θ(u) = u^{−1/2} θ(1/u).
- Hence Λ_F(s) := 5^{s/4} Γ_R(s) F(s) = ½ ∫₁^∞ (u^{s/2} + u^{(1−s)/2})(θ(u) − 1) du/u + 1/(s−1) − 1/s.
- This is meromorphic, with simple poles at 0 and 1 only, and **Λ_F(s) = Λ_F(1 − s)**.
- Checks:
  - θ(0.7) − θ(1/0.7)/√0.7 = −2·10⁻²⁰;
  - F(2) by the theta formula, 0.858986014995, against the direct sum over 2.1·10⁶ model-set points, 0.858986014994.
- F has real coefficients and an FE of degree 1, with Γ_R(s) and "conductor" √5.
- It is a Dirichlet series over the quasicrystal {α ∈ ℤ[τ] : α > 0}, Gaussian-weighted in the internal coordinate. **It has no Euler product.**
  By C1(i) it is the Γ-weighted superposition over the whole angular family, with g̃(w) = ½·5^{w/4}Γ_R(w):
  F = (1/R) Σ_m ½·5^{(s+2πim/R)/4} Γ_R(s + 2πim/R) L(s + πim/R, λ_m).
- Its m = 0 mode is 5^{s/4}Γ_R(s)ζ_K(s)/(2R).
- Calibration against the other fakes:
  - DH has no K-lattice, so it has no inflation structure at all; the construction does not apply to it.
  - Epstein zetas of definite binary forms are the definite analogue (a Mellin transform along homotheties of a definite theta). Their
    unit group is finite, so there is no R and no family.
  - F is the indefinite-field version, and it is the one with a second scale.

**Zeros of F (COMPUTED; float-level, not certified).**
- **On the line.** Λ_F(½ + it) is real (real coefficients plus the FE).
  - It has 16 sign changes in [0.5, 50]: 6.043357, 8.570107, 16.964392, 19.208669, 20.506036, 23.246837, 29.044570, 31.253725, 32.774887,
    34.298298, 36.404906, 41.211880, … It has 26 more in [50, 100] (dps 55).
  - The main term (θ_ζ(T) + (T/4) log 5)/π + 1 is 15.8 at T = 50 and 41.8 at T = 100. To this resolution, every zero in the strip up to
    T = 100 is on the line.
- **Off the line, inside the strip.**
  - The argument principle for F gives 0 zeros on [0.52, 4] × [1, 50] (winding 9·10⁻²⁶, i.e. 0).
  - On [0.52, 4] × [50, 100] it gives 0 (winding −7·10⁻⁵⁶, dps 55).
- **Off the line, outside the strip.** There are exactly 4 zeros in [4, 8] × [1, 50] (winding 4.0), located at
  4.08858 + 6.52059i, 4.08711 + 19.59031i, 4.09226 + 32.64102i and 4.08132 + 45.69947i. They are mirrored by the FE at Re s ≈ −3.09.
  - The spacing is 13.06 = 2π/log τ (13.057), and t·log τ ≡ π (mod 2π).
  - Mechanism: the frequencies log α are unbounded below. The units τ^{−k} lie in the model set with tiny Gaussian weight e^{−πτ^{2k}/√5}, so F
    has no leading term.
  - The α = 1 term (weight e^{−π/√5} = 0.245) and the α = τ^{−1} term (weight 0.0253, size 0.0253·τ^σ) balance at σ ≈ 4–5. The zeros sit
    where their phases oppose. Presumably there are further rows at the later balance points (τ^{−1} against τ^{−2}, …); I did not search for
    them.
- **Reading.** F breaks RH, but at the *support* axiom (the closure rule's BDR-deletion/PT2 line: a Dirichlet series over a set bounded away
  from 0, which ζ_K satisfies), not visibly at the Euler-product axiom. In the strip it looks RH-like to T = 100, much as DH does below its
  first off-line zero at 85.7. That is no evidence either way.

**Candidate statement (the thing to kill).** "The unit-inflation structure (Pisot self-similarity of the real-quadratic model set, equivalently the
angular Fourier structure with second scale R) constrains the zeros of its m = 0 mode ζ_K, hence of ζ."

**Score.**

| Line | Result |
|---|---|
| F1 | Escapes the *prime* Bohr torus: the frequencies log α (α ∈ O_K) and the additive lattice O_K ⊂ ℝ² are destroyed by prime twists. But it meets an exact analogue, (a′): the angular twist λ_k maps the family index m ↦ m + k. A model-set property of Λ_W (Meyer, pure point, inflation) is a property of the *whole* family. ζ_K is singled out only as its Fourier mode m = 0, i.e. by averaging over the angle circle. |
| F2 | Not applicable to Λ_W itself, which is a genuine Meyer set with tempered diffraction. F0 applies to ζ_K's own explicit formula, unchanged. |
| F3 | No converse is claimed. |
| F4 | No heat. |
| F5 | The Euler product enters only in each L(s, λ_m); Z_g's own structure is RH-blind. |
| F6 | **Fails (weakly)**: F has the identical inflation structure, an FE and real coefficients, and off-line zeros (Re s ≈ 4.09 and its mirror −3.09). So inflation plus FE does not confine zeros to a line. The zeros it exhibits come from the support axiom; an in-strip off-line zero was not found to T = 100. |
| F7 | **Fails**: to reach ζ, the route must prove GRH for ζ_K = ζ·L(s, χ₅) (CORE degree-2 clause). |
| F8 | Not used. |
| F9 | Not used. |
| F10 | Escapes (a) for prime twists only (it meets (a′)); escapes (b) (Hecke L's use the primes of K); does not escape (c): ζ_K's zeros are not touched by any statement about the family. |
| F11 | Names a second scale, R = log ε. It is a scale of K's angular family, absent from ζ_K's own explicit-formula support, since units have norm ±1 and log\|N ε\| = 0. Conrey–Iwaniec's mechanism uses the *conductor* D through L(1, χ_D); here R couples to D only through hR = √D·L(1, χ_D)/2 (FROM MEMORY), i.e. the Siegel question for χ_D, not ζ. **Fails** in CORE's "two scales" sense: a different object, and the repulsion direction. |
| F12 | New against QC-1 (whose internal coordinates were log p, with an irrational fan and a divisor box: here the internal space is the conjugate embedding, the fan question does not arise and the window is a Gaussian) and against WALL-6 (no internal space at all). The decomposition is classical in spirit (Hecke's Grössencharaktere; FROM MEMORY). Kopp 1912.12364 is the nearest published object (an FE without a Dirichlet series, for indefinite theta); F, with its one-place Mellin transform, was not found in the literature this session. |

**Status.** Blocked at F7/F11 as stated. Repair R3 in §Repairs, attempted. F is now a usable calibration object; its off-line zero is Arb-certified (§Repairs, T1).

### C2. Adelic weak model sets: sieve sets in ℤ × Ẑ, and the primes as their limit

**Statements.**
- **C2(i) (BMP Thm 5; BHS Thm 7, Cor. 21; CITED-READ).** F_k is a weak model set of maximal density in (ℤ, ∏_p ℤ/p^kℤ, diagonal ℤ) with
  window ∏(ℤ/p^k ∖ {0}). Its diffraction is pure point on ℚ, with intensities ζ(k)⁻² ∏_{p\|q}(p^k − 1)⁻².
- **C2(ii) (PROVED here, elementary).** Let Λ_y = {n : (n, P(y)) = 1}, P(y) = ∏_{p≤y} p. This is a crystal, a model set with finite internal
  space ∏_{p≤y} ℤ/p and window ∏(ℤ/p)^×.
  - By Ramanujan sums, for q \| P(y) and (a, q) = 1 the Fourier–Bohr coefficient is a(a/q) = (φ(P)/P)·μ(q)/φ(q).
  - So the *counting*-diffraction intensity (HRS normalisation, γ̂_count = γ̂_dens/dens) is
    I_y(a/q) = ∏_{p≤y}(1 − 1/p) · μ(q)²/φ(q)².
  - The total Bragg mass per unit is ∏(1 − 1/p)·Σ_{q\|P} μ(q)²/φ(q) = 1, and every individual peak → 0 as y → ∞ (Σ 1/p = ∞).
  - The mass spreads into ever finer rationals. This is consistent with HRS Thm 5.13: the primes' counting diffraction is Lebesgue measure for interval van Hove
    sequences, so no Bragg peaks [REVIEW_S3 N1].
- **C2(iii) (corrected per REVIEW_S3 R1).** The ζ content is in the rate, through Σ μ²(n)n^{−s} = ζ(s)/ζ(2s).
  - An error O(x^θ) makes ζ(s)/ζ(2s) analytic on Re s > θ. A pole at ρ/2 can be cancelled by a zero of the numerator ζ at ρ/2.
  - So the single-θ form "O(x^θ) ⇒ ζ(w) ≠ 0 for Re w > 2θ" is **NOT PROVED as written** for θ ∈ (¼, ½). The chain below can stop when β is
    near 1.
  - What is proved is the **∀ form: "O(x^{¼+ε}) for every ε > 0 ⇒ RH"**, via the height-shrinking chain (bb, REVIEW_S3 §3):
    - a zero ρ with β > ½ would need ζ(ρ/2) = 0, a zero of real part β/2 ∈ (¼, ½) at height γ/2;
    - its FE reflection 1 − ρ̄/2 is a zero with real part 1 − β/2 > ½ at height γ/2;
    - iterating sends the heights to 0, against the zero-free range |t| < 14.13.
  - The window's own regularity (Möbius truncation, BMP Prop. 11, error O(R^{−1+1/k})) gives θ = 1/2. That corresponds to Re w > 1 only: the
    trivial region.
  - θ = 1/4 + ε would imply RH. It is not known even on RH (the best known exponent is about 0.31, FROM MEMORY, not load-bearing).

**Candidate statement.** "A diffraction-side (autocorrelation, two-point) property of the sieve weak model sets, which escape (a) because they use
the additive structure n ↦ n + 1 and Ẑ, carries ζ's sign."

**Cheapest falsifier (paper).**
- Translate the window by h ∈ ∏ ℤ/p^k (BMP p. 36: translates change the excluded classes). Whenever the translate still has maximal density,
  BHS Thm 7 gives |a(u)| ∝ |1̂_{W+h}(−u*)| = |1̂_W(−u*)|, so the diffraction is *identical*.
- But the counting function of {n : n ≢ h_p (mod p^k) ∀p}, for h with infinitely many non-zero coordinates, has no ζ(s)/ζ(ks) structure.
- The step "maximal density for Haar-a.e. h" is expected (the upper bound dens ≤ θ_H(W) is BHS Fact 4; the a.e. equality is my unproved
  sketch).
- Independently, and CITED-READ: the primes, {2ⁿ}, {n!} and the Fibonacci numbers all have the *same* counting diffraction, Lebesgue (HRS
  Ex. 4.5–4.7, Thm 5.13).
- **Fires on paper.**

**Score.**

| Line | Result |
|---|---|
| F1 | Escapes the prime Bohr torus (additive Ẑ). Meets (a″): diffraction is a hull invariant, generic for the patch-frequency measure (BHS Thm 16), and is invariant under maximal-density window translates. |
| F2 | The primes are a zero-density set. HRS's counting diffraction is the only meaningful version, and it is Lebesgue. |
| F3–F5 | Not used. |
| F6 | **Fails**: the fake windows and the fake sparse sets pass. |
| F7 | The rate statement is RH-strength (θ = ¼ + ε ⇒ RH). |
| F8 | **Fails**: the diffraction is a two-point statistic. |
| F9 | Not used. |
| F10 | Escapes (a) and (b). **Decided by (c)**: ζ is the one specific hull point (window position h = 0), and RH is that point's *rate*, which no hull-averaged object sees. |
| F11 | None. |
| F12 | New against WALL-6 and QC-1 (neither had an additive internal space). WALL-1's DMV Beurling systems lack ℕ's additive structure, so they have no Ẑ model set at all, which confirms that this is the only place the additive structure enters. |

**Status.** "Diffraction cannot see ζ" stands as a written negative. The adelic weak-model-set setting itself is the most promising place
to repair; see R2 and R2* in §Repairs.

### C3. Dyson's PV classification: the rank lemma, and Meyer order = AH

- **C3(i), rank lemma (PROVED, elementary).**
  - Let (ℝ, H, L) be a cut-and-project scheme with H = ℝ^{d−1} × (finite) and L ⊂ ℝ × H a lattice. The Fourier module of any model set
    for it is π(L⁰), a ℤ-module of rank ≤ d.
  - The support of the spectral side of ζ's explicit formula (Dyson's "logarithms of ordinary prime numbers and prime-power numbers") spans
    ⊕_p ℤ·log p. By unique factorisation and the ℚ-independence of {log p}, this has infinite rank. The same holds for ζ_K (log N𝔭).
  - Hence ζ and ζ_K have no quasicrystal among the PV/Salem model sets (Meyer's construction: L = O_{ℚ(β)}, windows |σ_i| ≤ 1;
    Berthé–Yassawi p. 7–8). Dyson's list "associated with PV numbers" cannot contain them.
  - Note that the unit group never appears in ζ_K's spectral support (log|N ε| = 0).
- **C3(ii).** The scheme with the right module has internal space the dual of ⊕ℤ log p, i.e. the Bohr torus T^∞. Its hull is parametrised by T^∞
  (torus parametrisation: FROM MEMORY in general; BHS §1 cite it). Hull translations act on Σ a(n)n^{−s} by n^{−s} ↦ χ_θ(n)n^{−s} with χ_θ
  completely multiplicative and unimodular: the prime twists. Every hull invariant is twist-invariant. **This is face (a), the
  Kronecker–Hurwitz lemma, in model-set language.**
- **C3(iii), Meyer order on the zeros.**
  - For the unfolded ordinates γ̃, "γ̃ is (up to o(1)) a Meyer set" means γ̃ ⊂ M + F with M a model set (Moody/Meyer, via MQ-1).
  - For a rank-1 module this is AH-type order: gaps in a lattice cℤ plus finitely many offsets (F − F). ½ℤ is the particular lattice that LR
    show compatible (their Lemma 4.6 needs a ≤ ½) [REVIEW_S3 N2]. LR Thm 3.1 (CITED-READ) shows a ½ℤ-supported sequence matches all proved
    band-limited correlations, so nothing known excludes Meyer order.
  - An exceptional sequence produces it in ranges (Heath-Brown and CI, CITED-READ second-hand via BH p. 2). On RH + an exceptional sequence,
    strong AH is impossible (BH Cor. 2).
  - So **the quasicrystal order Dyson's classification would produce is the Siegel-zero signature (the second scale q acting), the opposite
    of GUE.**
  - A Meyer-type gap would also give liminf normalised gap > 0, against the conjecture μ = 0 (BH p. 1). It is not refuted unconditionally:
    on RH, the best bound is μ < 0.50895 (Inoue, via BH).
- **Candidate statement.** "A classification of 1-D Meyer/model sets, applied to ζ's zeros, forces β = ½."
- **Falsifier.** The rank lemma (spectral side), plus the AH sequence of LR Thm 3.1 (zero side). Both are already on paper: fires.

**Score.**

| Line | Result |
|---|---|
| F1 | **Fails** (C3(ii)). |
| F2 | **Fails**: KT38/F0, and the zero density log T is not Delone without unfolding. |
| F3 | Circular if applied to Σ δ_γ (KT39). |
| F4, F5 | Not used. |
| F6 | DH's spectrum is equally of infinite rank. |
| F7 | Not used. |
| F8 | **Fails**: Meyer order *is* AH. |
| F9 | Not used. |
| F10 | Escapes none. |
| F11 | The only second scale that produces Meyer order is CI's q, which is the wrong direction. |
| F12 | WALL-6 Q2 §7 has the logical shape of Dyson's programme. New here: the rank lemma; Meyer = AH = the Siegel direction, assembled; and Bondarenko–Heap 2026 (not in the record before). |

**Status.** The rank lemma is a no-go for finite-degree fields. Repair R1 (the adelic and semilocal schemes) is attempted in §Repairs. The rank lemma is worth one line in CORE's standing obstructions, together with (a).

### C4. Lattice and non-lattice self-similar strings (Lapidus–van Frankenhuijsen): crystals among zeta functions

**Statements.**
- Lapidus–Maier, Thm 14 and Thm 15 (CITED-READ via 1505.01548 pp. 23–24): RH ⇔ (ISP)_D for all D ≠ ½.
- ζ has no infinite vertical arithmetic progression of zeros (Putnam; Lapidus–van Frankenhuijsen; CITED-READ statement, p. 5). This is a
  "no crystal inside ζ's zeros" theorem.
- Lattice strings, whose scaling ratios are powers of one r, have complex dimensions on finitely many vertical lines and periodic in t (a
  crystal). Non-lattice strings are their quasiperiodic limits (FROM MEMORY; Lap–vF's book).

**Candidate statement.** "ζ is a limit of lattice-string (crystal) zeta functions in a sense that preserves the vertical-line structure."

**Falsifier.**
- Self-similar string zetas are 1/(1 − Σ r_j^s): finite log-frequency Dirichlet polynomials. Their zero real parts are a Bohr-torus property, so
  F1 applies directly (twist-invariant).
- (ISP)_D is a restatement (F7).
- The AP theorem constrains only ordinates and gives nothing on β.

**Score.** Fails F1, F5 (truncations) and F7. Escapes none. F11: none. F12: not covered before on the record. It is literature, and not new as
mathematics.

**Status.** Blocked at F1 and F7. Not pursued further: its repair is subsumed by R1.

## (iii) Top candidate and its cheapest falsifier

**Top: C1** (the unit-group second scale). It is the only candidate that uses a number field non-trivially, that names a second scale (R), and that
yields an exact, checkable identity.

**Cheapest falsifier (run).**
- Take the Gaussian-window model-set zeta F of ℚ(√5). It has the same Pisot inflation and the same angular Hecke family, an exact FE
  s ↔ 1 − s, real coefficients, and no Euler product.
- Look for zeros off Re s = ½.
- Outcome: **fires weakly.**
  - F has infinitely many off-line zeros (a row at Re s ≈ 4.09, spacing 2π/log τ, and its FE mirror). So the inflation structure with an FE
    does not force zeros onto a line.
  - Those zeros come from the model set's unbounded-below frequencies (the support axiom), not from the missing Euler product.
  - In the critical strip F is RH-like to T = 100 (42 on-line zeros, matching the main term; argument principle: none off the line to T = 50,
    none to 100 at dps 55).
- The next step, if anyone wants it, is to extend the in-strip search beyond T = 100 at dps ≥ 70, or to use Turing's method with an
  S(T)-type bound adapted to F. Whatever the outcome, C1 fails F7 and F11 for ζ (the CORE degree-2 clause), so the run settles only F as a
  calibration object.

## (iv) What is NOT new

- Meyer's Pisot/Salem theorem, harmonious sets, model sets for PV numbers, and the Fibonacci model set (Meyer 1972/1995, via Berthé–Yassawi).
- The pure-point diffraction of k-free integers and visible points (BMP 1999), weak model sets (BHS 2016), and the Lebesgue diffraction of the
  primes (HRS 2024).
- AH, its compatibility with all known correlations (LR 2019; Tao), and Siegel zeros ⇒ AH in ranges (Heath-Brown; CI 2002).
- F0/KT38 (ζ is not an FQ even under RH), and WALL-6's two-case logic of Dyson's programme (§7).
- Lapidus–Maier's RH ⇔ (ISP)_D, and the no-AP theorem.
- Hecke's angular Grössencharacters and the equidistribution of prime-ideal angles (FROM MEMORY); C1(i) is a routine Poisson computation in
  their spirit.
- The "two scales" obstruction (CORE). C1 adds only the identification of the regulator's role.

New on the record (all small, all unreviewed):
- the rank lemma C3(i);
- the hull-torus reading of (a), C3(ii);
- the sieve-set Bragg dissolution formula C2(ii);
- the decomposition C1(i);
- F with its FE as a ready-made Hecke-type fake, and its zero data;
- the assembled "Meyer order = AH = Siegel direction" remark C3(iii).

## Computation record

All runs are local mpmath on one core under nice, each under 10 minutes. Directory dq1/S3/calc/.

- s3_modelset_zeta.py: lattice, θ, Λ_F, the direct sum, the ideal enumeration and the Hecke-family decomposition. Output s3_checks.out.
- s3_zeros.py: line sign changes for t ∈ [0.5, 50], and the argument principle on [0.52, 4] × [1, 50]. Output s3_zeros.out. The final grid
  stage was stopped by me, not completed, because the winding count was 0.
- s3_zeros2.py: "far" mode, the argument principle on [4, 8] × [1, 50] plus root location; "high" mode, dps 55 with a larger lattice
  cut-off, for t ∈ [50, 100]. Outputs s3_far.out and s3_high.out.
- Precision note: Λ_F(½ + it) ~ e^{−πt/4} cancels against 1/(s(s−1)) and against the omitted lattice terms (~e^{−cutoff}, with no Γ decay).
  dps 25 with the e^{−60} cut-off is valid only to t ≈ 50, which is why "high" mode exists.
- md5s (first 8 hex digits): s3_modelset_zeta.py 84456c12; s3_zeros.py 4f5b33f0; s3_zeros2.py e77a3270; s3_checks.out 57359e5f; s3_zeros.out afab0579; s3_far.out a055dca4; s3_high.out ea11bab5.

---

## Repairs (Amendments 1 and 2, the user, 2026-10-31)

For each obstruction this section gives:
- the repair: an exact construction or strengthened hypothesis;
- the attempt actually made: a derivation, a computation or a Telperion/Arb certificate;
- the outcome, then the next level, two or three levels deep where the budget allowed.

The labels are as above. Telperion was used only from [Telperion checkout] (HEAD 49f930b), as pure-Python modules: arb_winding
and emit_algebraic_bracket. No lean or lake ran, nothing was written to an island or mission, and every Lean text produced is collected
under "Telperion statement layer" for the lead.

### T. Certificate-shaped steps that were run

- **T1 (CERTIFIED: Arb, telperion.arb_winding.rigorous_winding with exact acb_series jets).**
  - **Result.** The model-set fake F of C1 has exactly **one zero in [4, 4.2] × [6.4, 6.65]** (winding ball [0.99999996, 1.00000004]),
    and exactly one in [3.9, 5] × [1, 13]. So F, which has an FE, real coefficients and the full model-set/inflation structure but no
    Euler product, provably has an off-line zero.
  - **Trust class.** Arb, plus a hand-derived tail bound for the omitted Dirichlet terms. That bound rests on the 1-separation lemma
    (statement L2 below) and on the Gaussian window sum < 2.6.
  - **Files.** calc/s3_arb_certs.py "far"; outputs calc/s3_arb_far.out, and calc/s3_arb_far_run1.out for the first run, whose second box
    stopped on a σ-guard that was then loosened.
- **T2 (ATTEMPTED, blocked): Arb certification of "no off-line zeros of Λ_F in [0.51, 1.2] × [2, 30]".**
  - **Obstruction.** Λ_F, evaluated by the incomplete-gamma theta split, cancels O(1/t) terms down to e^{−πt/4}.
    - Over a ball of radius 0.01, Arb overestimates |Λ_F| about 40× (radius 0.03: about 300×).
    - The fixed-radius Cauchy jet therefore forces segments of about 10⁻⁴, an estimated 20 min per 4-unit box.
    - Record: calc/s3_arb_strip_attempt.out.
  - **Repair (not done).**
    - Either an exact parameter-derivative jet for X^{−a}Γ(a, X), i.e. ∫₁^∞ log u · u^{a−1}e^{−Xu}du (not in python-flint 0.6);
    - or evaluate F in the strip through its Hecke-mode decomposition C1(i), where the dominant two modes are explicit.
  - The in-strip absence therefore stays float-level (mpmath argument principle, above).
- **T3 (EXACT: AlgebraicBracket emitter, sympy).**
  - Certificate 559/250 ≤ √5 ≤ 2237/1000. Hence |τ′| = (√5 − 1)/2 ∈ [309/500, 1237/2000] ⊂ (0, 1), so τ is a Pisot unit, the inflation
    factor of C1.
  - Negative controls refused: lo = 2237/1000 and hi = 559/250.
  - File: calc/s3_algebraic_bracket.out.
- **T4 (float): balance-height hunt for in-strip off-line zeros of F** (calc/s3_balance_hunt.py, mpmath dps 80, lattice cut-off e^{−180}).
  - The heights tested are t_k = (2k+1)π/R, where two adjacent Hecke modes of F have equal Γ-weight (see R3).
  - Result: **0 zeros** in each box [0.52, 1.5] × [t_k − 1.5, t_k + 1.5] for k = 7, …, 11 (t_k = 97.93, 110.98, 124.04, 137.10, 150.16).
    Each winding is |w| < 10⁻⁸⁰.
  - With the earlier runs, F has no in-strip off-line zero for t ≤ 100, nor in those windows up to 151.7.
  - The DH-type two-mode mechanism does *not* readily push zeros off the line in the strip, where each mode is real on the line (R3(b)).
  - F therefore remains a fake only through its support axiom: certified zeros at Re s ≈ 4.09.

### R1. Rank lemma, face (a): the infinite-rank and semilocal schemes

- **R1.1 Repair: an infinite-rank internal space.** Take ℚ^×_{>0} ↪ ℝ × A_f^×/Ẑ^×, q ↦ (log q, (v_p(q))_p).
  - Attempt (derivation, PROVED, elementary): A_f^×/Ẑ^× ≅ ⊕_p ℤ is *discrete*. So the image is discrete but not co-compact, which means
    this is not a cut-and-project scheme.
  - Its Pontryagin dual is the Bohr torus T^∞, so its hull invariants are twist-invariant: face (a) again.
- **R1.2 (level 2) Repair: compactify by passing to the idele class group.** C_ℚ = A^×/ℚ^× ≅ ℝ_{>0} × Ẑ^× (FROM MEMORY, standard), with
  compact internal Ẑ^×.
  - This is Connes's adele-class space, and the explicit formula is its trace formula (FROM MEMORY).
  - Outcome, on the record (dive 1 R4, SYNTHESIS §1): the semilocal versions reach RH only through a limit step that is RH (F7).
- **R1.3 (level 3) Repair: finitely many primes S.**
  - The S-units ℤ[1/S]^×_{>0} ≅ ℤ^{|S|}, embedded as (Σ k_p log p, the projection of (k_p) orthogonal to (log p)_{p∈S}), form a genuine
    finite-rank cut-and-project scheme ℝ × ℝ^{|S|−1}.
  - Its positive-exponent model sets are the S-smooth numbers near the log line, i.e. QC-1's simplex. QC-1's gate, items 1, 2 and 5,
    records: Kurasov–Sarnak forces a divisor box; the Lee–Yang and ζ-like regimes are disjoint; the fan is irrational.
  - Outcome: the repair chain closes on QC-1's recorded negative.
- **What a fourth level would need (R1*).** A property of *window shape* that survives S → all primes.
  - Window properties are support properties. Prime twists change coefficients, not supports, so every window property is
    twist-invariant, and Kronecker–Hurwitz applies (PROVED, one line).
  - Conclusion: escaping (a) needs additive structure. That is R2.

### R2. Adelic weak model sets: face (c), the rate

- **R2.1 Repair: replace the translation-invariant diffraction by a scale-weighted second moment of the discrepancy.**
  - *Lemma (PROVED, standard Mellin–Plancherel).* Let D(x) = #{n ≤ x square-free} − 6x/π². If ∫₁^∞ D(x)² x^{−2σ−1} dx < ∞, then
    ∫ D(x)x^{−s−1}dx converges absolutely for Re s > σ (Cauchy–Schwarz against x^{−ε}). Hence ζ(s)/ζ(2s) − (pole at 1) is analytic there.
  - *Correction (REVIEW_S3 R1).*
    - Analyticity does not give "ζ(w) ≠ 0 for Re w > 2σ" at a single σ ∈ (¼, ½), because a pole at ρ/2 can be cancelled by ζ(ρ/2) = 0.
      That single-σ form is **NOT PROVED as written**.
    - The **∀σ form is proved**: if M(σ) < ∞ for every σ > ¼, then ζ(s)/ζ(2s) is analytic on Re s > ¼. A zero with β > ½ then forces
      ζ(ρ/2) = 0, whose FE reflection has real part 1 − β/2 > ½ at height γ/2. Iterating sends the heights to 0, a contradiction. So RH
      holds.
  - So RH ⇐ "the multiplicative-weight mean square is finite for every σ > 1/4". The weight x^{−2σ−1} is *not* translation-invariant,
    so this is not a hull average.
  - *Attempt (exact decomposition).* D(x) = −Σ_{d≤√x} μ(d)ψ(x/d²) − ½M(√x) − x Σ_{d>√x} μ(d)/d², with ψ(u) = {u} − ½.
  - *Outcome.* The Mertens function M(√x) appears verbatim. The mean-square route is at least the Mertens mean-square problem, which is
    RH-strength (F7). Level 2:
- **R2.2 Repair: deform the window toward regularity (the κ-ladder).** Here k ≥ 2 and κ ≥ k.
  - Define c_κ(h) = ∏_p (1 − p^{k−κ}·[h_p = 0]) on H = ∏_p ℤ/p^k. This is a *non-negative* weighted adelic model set: κ = k gives the
    k-free indicator, and κ → ∞ gives the crystal ℤ.
  - Facts (PROVED, elementary):
    - (i) c_κ(n) = Σ_{d^k|n} μ(d)d^{k−κ}, and Σ c_κ(n)n^{−s} = ζ(s)/ζ(ks + κ − k). Its Haar mean is 1/ζ(κ), which equals the density.
    - (ii) **c_κ ∈ C(H) iff κ > k + 1.** The product converges uniformly iff Σ p^{k−κ} < ∞. For κ ≤ k + 1, c_κ is discontinuous at
      Haar-a.e. h, because every neighbourhood contains points whose zero coordinates make Σ_{h_p=0} p^{k−κ} diverge (e.g. all coordinates
      beyond some y set to 0), where c_κ = 0 (wording corrected per REVIEW_S3 §3).
    - (iii) With Θ = sup Re ρ and e(κ) := inf{θ : D_κ(x) ≪ x^θ}:
      (Θ + k − κ)/k ≤ e(κ) ≤ max(0, (k + 1 − κ)/k).
      The lower bound comes from the poles at (ρ + k − κ)/k, **unless ζ vanishes at (ρ + k − κ)/k** (a cancellation proviso, REVIEW_S3 R1).
      The upper bound is the absolute Fourier/Möbius bound, from
      D_κ(x) = −Σ_d μ(d)d^{k−κ}{x/d^k} − x Σ_{d^k>x} μ(d)d^{−κ}.
    - (iv) Hence **one** regularity statement "D_κ(x) ≪ x^ε at κ = k + θ" implies ζ(s) ≠ 0 for Re s > θ, a zero-free strip (k ≥ 2).
      - Proof of the cancellation case (bb's chain, REVIEW_S3 §3).
      - A zero ρ with β > θ gives a would-be pole at (ρ − θ)/k, with real part (β − θ)/k ∈ (0, (1 − θ)/k] ⊂ (0, ½].
      - If ζ vanishes there, the FE gives a zero of real part 1 − (β − θ)/k > (1 + θ)/2 > θ at height γ/k. It is again in the region, so it
        again needs cancellation.
      - Iterating sends the heights to 0, against the zero-free range |t| < 14.13. **TRUE as stated.**
  - Window regularity of the model-set kind (Fourier decay, uniform continuity, bounded-remainder windows) reaches exactly κ > k + 1, which
    corresponds to θ = 1, the trivial line.
  - *Attempt (computation, calc/s3_kappa_ladder.py, k = 2, x ≤ 10⁸, h = 0 against three Haar-random CRT translates h).*
    - Successive decades of max|D_0| are 9.8, 16.7, 27.6, 44.4 at κ = 2 (exponent about 0.22; RH/generic predicts ¼, trivial ½).
    - At κ = 2.25 they are 3.5 → 7.2 over three decades (about 0.10; RH predicts 0.125, trivial 0.375).
    - At κ = 2.5, 2.75 and 3.25 they are bounded, at about 2, 1.2 and 0.6.
    - The translates behave the same.
  - *Outcome.* The ladder turns RH into "regularity of a non-negative weighted adelic model set **one step below continuity**", and the
    data are consistent with RH (evidence only). But no model-set regularity mechanism works below κ = k + 1: between k + ½ and k + 1 one
    needs cancellation across Fourier modes, i.e. Mertens-type sums (F7). Level 3:
- **R2.3 Repair: transfer from the generic point to the specific point.**
  - A Haar-generic translate h (the fake) has e_h(κ) = max(0, (k + ½ − κ)/k) almost surely. The variance is
    Σ_{d≤x^{1/k}} μ²(d)d^{2(k−κ)}·(1/12) ≍ x^{(2k+1−2κ)/k}. This is a sketch: the almost-sure maximal inequality is not written out.
  - That is exactly the RH-predicted exponent at h = 0. So **RH ⇐ "the identity h = 0 is no worse than a Haar-generic point on the
    κ-ladder at some κ ∈ (k + ½, k + 1)"**: a genericity statement for one point of a compact group.
  - The identity is where the window takes its Euler-product value: c_κ along the crystal truncations at h = 0 is ∏_{p≤y}(1 − p^{−(κ−k)}),
    a partial Euler product of 1/ζ at w = κ − k.
  - Literature (CITED-READ, Kimura–Koyama–Kurokawa 1210.1216 pp. 1–4):
    - for χ ≠ 1, convergence of ∏_{p≤n}(1 − χ(p)p^{−s})^{−1} for Re s > ½ is equivalent to GRH(χ), equivalently
      ψ(x, χ) = O(√x (log x)²);
    - the critical-line version is equivalent to ψ(x, χ) = o(√x log x) (Conrad, Canad. J. Math. 57 (2005), Thm 6.2: CITED-READ
      second-hand);
    - the **function-field analogue is a theorem** (KKK Thm 1, via Deligne);
    - for χ = 1 the pole at s = 1 forces Akatsuka's renormalisation (KKK p. 2; not read).
  - Calibration passes in the closure-rule sense:
    - DH has no multiplicative window, so it fails at exactly the Euler-product axiom;
    - the FF analogue holds;
    - generic translates are the fakes, with the same diffraction and the same generic rate.

### R2* (THE MOST PROMISING REPAIR; OPEN): the χ-twisted κ-ladder, evaluated at the identity through a tower of crystals

**Statement.**
- Let χ be a primitive Dirichlet character mod q, with χ ≠ 1 so that no pole renormalisation is needed. Let k ≥ 2 and κ > k.
- Define the twisted weighted window c_{κ,χ}(h) = ∏_p (1 − χ(p)p^{k−κ}[h_p = 0]) on H = ∏_p ℤ/p^k, and its y-truncation c^{(y)}_{κ,χ}.
- c^{(y)}_{κ,χ} is a weight on a **crystal**: it is periodic with period ∏_{p≤y} p^k, and defined without RH.
- The crystal's value at the identity, equivalently its zero-frequency Bragg amplitude with the twist (a Ramanujan-sum computation, as in
  C2(ii)), is E_y(w, χ) = ∏_{p≤y}(1 − χ(p)p^{−w}), with w = κ − k.
- Then:
  - (Conrad, via KKK, CITED-READ second-hand) GRH(χ) ⇔ E_y(w, χ) converges for every Re w > ½;
  - (R2.2(iv), twisted; corrected per REVIEW_S3 R2) a regularity bound D_{κ,χ}(x) ≪ x^ε at κ = k + θ implies:
    **L(s, χ) ≠ 0 for Re s > θ, OR ζ has an off-line zero at (ρ_χ − θ)/k.**
    - Here the series is ζ(s)/L(ks + κ − k, χ). A pole at (ρ_χ − θ)/k can be cancelled by a zero of ζ (not of L(χ)), whose real part lies
      in (0, ½).
    - Both alternatives point the RH way: one is GRH-type information for L(χ), the other an off-line zero of ζ, i.e. a counterexample
      certificate.
    - The chain of R2.2(iv) does not remove this alternative, because the cancelling zero belongs to ζ, not to L(χ). One could twist the
      base as well (replace ζ(s) by L(s, χ′)) to close the chain; that was not done here.

**Score.**

| Line | Result |
|---|---|
| F1 | Escapes: additive Ẑ structure. |
| F2 | Not applicable: no FQ hypothesis. |
| F3 | The input objects are crystals, so no real-support circularity. |
| F4 | No heat. |
| F5 | Euler product used. |
| F6 | DH: no window. FF: holds (Deligne). Translates: generic. |
| F7 | The limit step is GRH-strength; **this is the open gap**. |
| F8 | Not a correlation statistic: a single-point limit along a tower. |
| F9 | Not used. |
| F10 | Escapes (a) and (b). Reformulates (c) as a limit over crystals. |
| F11 | Second scale = the conductor q of χ together with the crystal period ∏_{p≤y} p^k, against the height through w. |
| F12 | New against QC-1 and WALL-6. The underlying equivalence is Conrad's (2005); what is new is its weak-model-set/crystal-tower reading and the κ-ladder. |

**Why it is the most promising.**
- It is the only formulation found that escapes (a) and (b) together and uses only objects defined without RH (crystals).
- It passes the closure-rule calibration exactly: DH fails at the Euler-product axiom, the FF analogue holds, and the generic fakes have the
  same diffraction.
- It isolates the missing input as one-point regularity on a compact group (H), with a calibrated unconditional endpoint at κ = k + 1.

**Attempt already made.** Positivity or monotonicity in y.
- For real w and real χ, E_y > 0. But log E_y = −Σ_{p≤y} χ(p)p^{−w} + O(1) has no sign: the χ(p) alternate.
- The crystals' total Bragg mass is exactly 1 at every y (C2(ii)), so it is constant and carries no information.
- Outcome: no monotone crystal-side quantity yet.

**Next concrete step** (the lemma to attempt, the computation to run, the source to read):
1. **Read at source:**
   - Conrad 2005 §§2–6 (equivalences, rates; not in the alphaXiv index, so it needs another route; ask the lead);
   - Akatsuka 2012 (the χ = 1 renormalisation);
   - Lownes (DRH for GL(n)), and 2206.02612 "Towards the Deep RH for GL_n", which is in the alphaXiv index.
2. **Lemma to attempt (crystal-side monotone quantity).** For the twisted y-crystals, find a quantity Q_y ≥ 0, built from the Bragg
   intensities of c^{(y)}_{κ,χ} (squared moduli, so it can be signed only through cross terms), with Q_y → Q_∞ monotone and
   Q_∞ = 0 ⇔ L(w, χ) = 0.
   - The natural candidate is the *two-point* quantity Σ_{a/q′} |a_y(a/q′)|²·e(·), i.e. the diffraction of the twisted crystal at a fixed
     frequency shift. It must be computed explicitly first (a Ramanujan-sum product, as in C2(ii)), then tested for monotonicity in y.
3. **Computation.** For χ = χ_{−4} and χ₅, and w ∈ {0.55, 0.6, 0.75} (+ it at a few t), compute E_y(w, χ) for y ≤ 10⁸ against
   Conrad's ψ(x, χ) criterion, and Q_y once defined. This is small (numpy, one core).
4. **Telperion.** Once Q_y is explicit, its finite-y monotonicity steps are rational-function inequalities in p^{−w} (for real w and
   integer-valued χ) and so are certificate-shaped for `prove` / `sharpen`. The finite identities (L3, L5 below) go to the lead.

### R3. C1's unit second scale: F7/F11, ζ only through the m = 0 mode

- **Exact two-scale statement (the brief's question).** Mode localisation (PROVED-sketch, Stirling):
  - In F_K = (1/R) Σ_m g̃(s + 2πim/R) L(s + πim/R, λ_m) with the Gaussian window, mode m carries Γ-weight
    |Γ_R(s + 2πim/R)| ≍ e^{−(π/4)|t + 2πm/R|}·poly.
  - So at height t the dominant modes are m ≈ −tR/(2π), and two adjacent modes have equal weight exactly at t_k = (2k+1)π/R.
  - Consequences, checked:
    - (a) the off-line row of F sits at t_k. The float zeros are at 6.52, 19.59, 32.64, 45.70, and t_k = 6.53, 19.59, 32.64, 45.70. One of
      them is Arb-certified (T1). The mechanism is a two-mode, DH-type balance of Hecke L-functions, not the window.
    - (b) Each mode Λ(s + πim/R, λ_m) is real on Re s = ½. This follows from conj(Λ_m(s̄)) = Λ_{−m}(s) and the FE Λ_m(s) = Λ_{−m}(1 − s),
      both from λ̄_m = λ_{−m}. This is PROVED-sketch modulo the root number W(λ_m) = 1; the FE of F is consistent with it, and the general fact is FROM MEMORY. So F on the line is a real superposition, which explains its RH-like strip behaviour to t = 100.
  - Two-scale statement:
    - In |t| ≤ π/R − c, F_K = (mode 0)·(1 + O(e^{−(π/4)(2π/R − 2|t|)})).
    - So, by Rouché, the zeros of F_K there track the zeros of ζ_K within that explicit margin. The regulator R is the *width of the
      t-window* in which the model set sees ζ_K.
    - Since R ≥ log τ (the minimal real-quadratic regulator, FROM MEMORY), the window never exceeds |t| < 6.53.
- **Level-2 repair: put ζ into *every* mode through Rankin–Selberg.**
  - L(s, π_m × π̃_m) = ζ_K(s)·L(s, λ_{2m}) (π_m the automorphic induction of λ_m; FROM MEMORY). These have non-negative log-coefficients,
    so positivity is available and ζ divides every member.
  - Attempt (derivation): with a common factor, positivity acts only near Re s = 1, as in de la Vallée Poussin / Goldfeld–Hoffstein–Lieman
    (FROM MEMORY). The family variation never constrains a factor common to all members. This is CORE's "two scales" line: a different
    object, near 1.
- **Level 3.** What is left is a family in which ζ appears *non*-multiplicatively, shifted by the second scale: σ_{2it}(n) in the Fourier
  coefficients of the Eisenstein series, with Dirichlet series ζ(w)ζ(w − 2it). That is S4's modular-surface territory; handed to S4.
- **Balance hunt (T4).** No in-strip off-line zeros were found at the balance heights k = 7–11.
  - The repair "make F an Euler-product-only fake" therefore stays open.
  - Next attempt: the same hunt for a field with larger R, e.g. ℚ(√13), R = log((3+√13)/2) ≈ 1.195, so that the balance windows are
    denser in t; or a two-mode truncation Λ_{−k} + Λ_{−k−1} scanned directly.

### R4. C3(iii): Meyer order = AH (F8)

- **Repair: reverse the direction and prove that the unfolded zeros are *not* Meyer (anti-Meyer).**
  - The model-set form: on a positive proportion of ranges, Λ − Λ is not within ε of a rank-1 module.
  - Existing two-scale results, CITED-READ:
    - Lagarias–Rodgers p. 2: a positive proportion of gaps < δ < ½ ⇒ no Landau–Siegel zeros;
    - Bondarenko–Heap Thm 1: RH + an exceptional sequence ⇒ μ < 0.4733.
- **Outcome.** This is the Siegel direction (CORE: every unconditional near-coincidence statement gives Λ ≥, never Λ ≤). No RH repair was
  found at level 2: the AH obstruction is precisely that correlation data cannot exclude Meyer order. Logged. R2* does not use correlations,
  so it avoids F8.

### Telperion statement layer (for the lead: leanlock + Comparator; NOT built here)

```lean
-- L1 (emitted by Telperion AlgebraicBracketEmitter, research-main 49f930b; sympy-certified, negative controls refused)
theorem sqrt5_bracket :
    (559/250 : ℝ) ≤ Real.sqrt 5 ∧ Real.sqrt 5 ≤ 2237/1000 := by
  refine ⟨Real.le_sqrt_of_sq_le (by norm_num),
          Real.sqrt_le_iff.mpr ⟨by norm_num, by norm_num⟩⟩

-- L1' (Pisot corollary used in C1: the inflation factor tau has |tau'| < 1)
theorem goldenConj_abs_lt_one : |(1 - Real.sqrt 5) / 2| < 1 := by
  sorry -- from sqrt5_bracket

-- L2 (1-separation: underpins the Arb tail bounds of T1)
theorem zphi_one_separated (a b : ℤ) (hab : (a, b) ≠ (0, 0))
    (h : |(a : ℝ) + b * ((1 - Real.sqrt 5) / 2)| ≤ 1) :
    1 ≤ |(a : ℝ) + b * ((1 + Real.sqrt 5) / 2)| := by
  sorry -- the product is a^2 + a*b - b^2, a nonzero integer (sqrt 5 is irrational)

-- L3 (Bragg amplitude of the y-rough crystal, C2(ii): a Ramanujan-sum identity)
theorem rough_crystal_bragg (P q a : ℕ) (hP : Squarefree P) (hq : q ∣ P) (ha : Nat.Coprime a q) :
    ∑ n ∈ (Finset.range P).filter (fun n => Nat.Coprime n P),
        Complex.exp (2 * Real.pi * Complex.I * ((a : ℂ) * n / q)) =
      ((ArithmeticFunction.moebius q : ℤ) : ℂ) * ((Nat.totient P : ℂ) / (Nat.totient q : ℂ)) := by
  sorry

-- L4 (rank lemma input, C3(i): the logs of the primes are Q-linearly independent)
theorem log_primes_linearIndependent :
    LinearIndependent ℚ (fun p : Nat.Primes => Real.log ((p : ℕ) : ℝ)) := by
  sorry

-- L5 (the kappa-ladder window is a genuine weight in [0, 1], R2.2(i))
theorem kappa_window_mem_Icc (k : ℕ) (hk : 1 ≤ k) (κ : ℝ) (hκ : (k : ℝ) ≤ κ) (n : ℕ) (hn : 0 < n) :
    (∑ d ∈ n.divisors.filter (fun d => d ^ k ∣ n),
        ((ArithmeticFunction.moebius d : ℤ) : ℝ) * (d : ℝ) ^ ((k : ℝ) - κ)) ∈ Set.Icc (0 : ℝ) 1 := by
  sorry -- equals the product over p with p^k | n of (1 - p^(k - κ)), each factor in [0, 1]
```

The `sorry`s are placeholders for the lead's build; only L1's proof text was emitted by Telperion. Statements that are not ready, because
the analysis is heavy and Mathlib's Mellin/Perron machinery would be needed:
- the decomposition C1(i);
- the FE C1(ii);
- the pole lower bound R2.2(iii);
- the Mellin–Plancherel lemma R2.1.

### Repairs: files

calc/s3_arb_certs.py, s3_arb_far.out, s3_arb_far_run1.out, s3_arb_strip_attempt.out, s3_algebraic_bracket.out, s3_kappa_ladder.py and
.out, s3_balance_hunt.py and .out. The pre-repair memo is calc/memo_pre_repairs.md.

md5s (first 8 hex digits):
- s3_arb_certs.py 07460bd5; s3_arb_far.out 4f10d5f8; s3_arb_far_run1.out 6aa8102a; s3_arb_strip_attempt.out 1b33779d;
- s3_algebraic_bracket.out 85c3ba84;
- s3_kappa_ladder.py 53e0ed01; s3_kappa_ladder.out 5d71636e;
- s3_balance_hunt.py 083bf6c0; s3_balance.out 398564fa;
- memo_pre_repairs.md dc341ea2.

---

## §N Repairs v2 (Amendments 1–2; the lead's items 1–4, 2026-10-31)

This section is appended; the sections above are unchanged, and the pre-append copy is calc/memo_pre_repairs_v2.md (561687d8). The labels
are as above.
- Telperion: research-main 49f930b, pure-Python modules only (arb_winding, emit_algebraic_bracket). The CLI has no verb for these two
  shapes, so I called the modules directly from that worktree.
- No lean or lake ran.

### T5. Telperion/Arb certificates, all CERTIFIED

Trust class: Arb via python-flint, Telperion's segment-enclosure argument principle, and the hand tail bounds stated in the scripts. These are
not Lean proofs.

1. **The fake's zeros up to t = 100 are all on the line, and simple.**
   - **Count.** N(Λ_F; [−2, 3] × [1, 100]) = 42.
     - It is the continuous argument change of Λ_F along the half-path ½+i → 3+i → 3+100i → ½+100i, divided by π. The FE and real
       coefficients make the left half equal the right half.
     - Certified value: ΔArg/π ∈ [41.99817, 42.00183].
     - Edges: bottom, 13 segments; right edge (Re s = 3, Dirichlet series with exact acb_series jets), 1222 segments; top (t = 100), 7072
       segments.
     - Files: calc/s3_edge_{bottom,right,top}.out and s3_arb_count_total.out.
   - **Sign changes.** Λ_F(½ + it) has **42 certified sign changes** on [1, 100]: Arb balls exclude 0 on a 1/40 grid, with 0 undetermined
     points (calc/s3_arb_line.out, which lists the 42 brackets).
   - Hence **all 42 zeros with 1 < t < 100 and −2 < Re s < 3 lie on Re s = ½, and are simple; there are 0 off-line zeros in the strip.**
   - What made it possible: two new representations, PROVED.
     - (i) A **rotated theta contour**:
       Λ_F(s) = Σ_{α>0} w[X^{−s/2}Γ(s/2, Xe^{iφ}) + X^{−(1−s)/2}Γ((1−s)/2, Xe^{−iφ})] + e^{iφs/2}(e^{−iφ/2}/(s−1) − 1/s), valid for any
       |φ| < π/2. It follows by rotating u ↦ e^{iφ}u in the Mellin integral and using θ(u) = u^{−1/2}θ(1/u) for Re u > 0.
       - With φ = π/2 − 4/t, every term is O(e^{−φt/2}), so nothing cancels below the size of Λ_F (about e^{−πt/4}).
       - Arb matches mpmath on five test points, and the φ = 0 and rotated Arb values agree. The earlier mpmath values turn out to be
         accurate only to about 10⁻¹² relative, which is fine for locating zeros.
     - (ii) **Derivative bounds without ball parameters.** Arb's Γ(a, z) with a ball parameter a returns radius ≈ 0.1 whatever the value
       (measured: value 10⁻¹⁹, radius 0.2). So the jets use the term-wise bound
       |∂_s X^{−a}Γ(a, Xe^{iφ})| ≤ ½e^{−φt/2}(φ I(A, X cos φ) + I(A+1, X cos φ)),
       where I(c, x) = ∫₁^∞ u^{c−1}e^{−xu}du is evaluated with exact real parameters.
   - This settles the earlier T2 attempt. It was blocked by the same Arb behaviour.
2. **The Re s ≈ 4.09 row.** F has exactly **8 zeros in [3.9, 8] × [1, 100]**, one in each 11-unit strip except [34, 45], matching
   t_k = (2k+1)π/R, k = 0, …, 7 (6.53, 19.59, …, 97.93) (calc/s3_arb_row.out).
3. **The repaired fake, item 4: two off-line zeros inside the strip.**
   - f(s) = ηL(s, ψ) + η̄L(s, ψ̄) has exactly one zero in [0.55, 0.65] × [51.4, 51.53] (float 0.589688 + 51.464493i), and exactly one in
     [0.65, 0.77] × [42.9, 43.02] (float 0.706974 + 42.960758i).
   - It has exactly 2 zeros in [0.51, 2] × [1, 60] (calc/s3_arb_rayclass.out).
   - In the Arb computation η = W^{−1/2} is a ball, with W = Λ(s₀, ψ)/Λ(1 − s₀, ψ̄) = 0.99197791640852… + 0.12641128651274…i, consistent at
     two points to 10⁻³⁴.
4. **AlgebraicBracket (exact).**
   - √5 ∈ [559/250, 2237/1000], so τ is Pisot (earlier T3).
   - New: **√13 ∈ [721/200, 1803/500]**, so the quartic x⁴ − x³ − x² − x + 1 is a **Salem** polynomial. With y = x + 1/x it becomes
     y² − y − 3; one root y₁ = (1 + √13)/2 ∈ [921/400, 2303/1000] exceeds 2, and the other has |y₂| ≤ 1303/1000 < 2, giving two unimodular
     roots. Its largest root λ ≈ 1.7221 is a Salem number of degree 4, and √13 is also the algebraic part of ℚ(√13)'s unit,
     log((3+√13)/2) ≈ 1.195.
   - Negative controls: hi = 721/200 is refused for the right reason (a > hi²). lo = 3606/1000 is refused only at the rationality guard,
     because sympy.nsimplify rewrote the input. That is a harness quirk, recorded and not hidden.
   - File: calc/s3_algebraic_bracket_salem.out.

### Item 1. The rank lemma: an infinite-rank model set that is not the Bohr torus. Result: PARTIAL

- **Construction (the cyclotomic tower).** K_N = ℚ(ζ_N)⁺, of degree d_N = φ(N)/2. Fix one real embedding as physical space; the other
  d_N − 1 embeddings form the internal space ℝ^{d_N−1}.
  - Take the Gaussian window in all of them: F_N(s) = Σ_{α ∈ O_{K_N}, α>0} e^{−π Σ_{j≥2} σ_j(α)²/c_N} α^{−s}.
  - Exactly as for ℚ(√5), Poisson summation on O_{K_N}, whose trace dual is the inverse different, gives an FE. This is a sketch: c_N must
    be matched to the different, as 1/√5 was.
  - The **physical frequencies log α span an infinite-rank ℤ-module** for every N (they contain log p, p ∈ ℤ ⊂ O_K). Yet the model set's
    **internal space is Euclidean and its hull translations are additive** (α ↦ α + β, β ∈ O_K, and internal shifts). These are not prime
    twists: twisting by a completely multiplicative unimodular f replaces the window weight by f(α)·w(α), which is not a window weight.
- **Against KT74.**
  - KT74 concerns finite log-frequency Laurent polynomials and properties preserved under limits of real translates s ↦ s + iτ.
  - F_N's FE, from Poisson summation on the additive lattice, is not translation-invariant. Corrected per REVIEW_S3 N5: this is an
    **additive-structure escape** (the window on the conjugate embeddings), not KT74's named escape "the archimedean factor itself".
    F_N is also infinite-rank, so it lies outside KT74's literal hypothesis.
  - What breaks prime-twist invariance is the additive structure of O_K: the window is defined on the conjugate embeddings.
  - Calibration: F (N = 5) has this FE and still has 8 certified off-line zeros (T5.2). So **the escape is real, but it carries no sign.**
- **Attempt, level 2: does the tower isolate ζ?**
  - By C1(i) generalised (sketch), mode 0 of F_N's Hecke decomposition is Γ·ζ_{K_N}(s), and ζ_{K_N} = ∏_{χ even mod N} L(s, χ).
  - So **ζ is a common factor of every member of the tower** (more generally ζ | ζ_K for every Galois K, Aramata–Brauer, FROM MEMORY). This
    is S4's factorisation tautology O2‴ in tower form.
  - The tower limit N → ∞ adds L-factors; it never removes the common ζ.
- **Level 3.** The only non-translation-transitive datum found is the *finite-adelic* window position, with h = 0 the Euler window. That is
  R2* (above): the χ-twisted κ-ladder evaluated at the identity.
- **Next step:** R2*, unchanged: read Conrad and Akatsuka; look for a crystal-side quantity monotone in y.

### Item 2. The unit-group second scale reversed: family positivity on the common factor. Result: FAILS (two levels)

- **Exact family identity (PROVED, from C1(i)).**
  - Dilate the window: Z_θ(s) = Σ_{α>0} g(e^θ α′)α^{−s}, and F_θ(s) := e^{θs}Z_θ(s).
  - Then F_θ is R-periodic in θ. The proof substitutes α = τβ, which uses the unit.
  - Its θ-Fourier coefficients are exactly the angular Hecke modes: F_θ(s) = (1/R)Σ_m e^{−2πimθ/R}·g̃(s + 2πim/R)L(s + πim/R, λ_m).
  - So **ζ_K is the θ-average of the window-dilated model sets**: (1/R)∫₀^R F_θ dθ = g̃(s)ζ_K(s)/R.
- **Does it avoid S4's tautology?** Yes in form. ζ_K is *one Fourier coefficient*, not a common factor of the members, so the family is not
  ζ·(stuff).
- **Attempt, level 1: positivity.**
  - The only non-linear family identity is Parseval: (1/R)∫|F_θ(s)|²dθ = R^{−2}Σ_m |g̃(s + 2πim/R)L(s + πim/R, λ_m)|².
  - A zero of ζ_K at ρ removes one non-negative term and constrains nothing else.
  - A "half-plane" mechanism, the curve θ ↦ F_θ(ρ) lying in an open half-plane, would force mode 0 ≠ 0. It holds trivially for real s > 1
    (all terms positive). In the strip it fails exactly at the zeros (the centroid of the curve is the mode-0 value). For an off-line ρ
    nothing forces it either way.
  - New obstruction **O-Fourier** (PROVED, linear algebra): linear and L² identities of a Fourier family cannot see the zeros of one
    coefficient.
- **Attempt, level 2: put ζ into every member (Rankin–Selberg).**
  - L(s, π_m × π̃_m) = ζ_K(s)L(s, λ_{2m}) (FROM MEMORY), with non-negative log-coefficients.
  - This *is* a common factor, so S4's O2‴ applies: positivity acts only near Re s = 1 (de la Vallée Poussin type), and the family variation
    never separates a common factor.
- **Next step:** none inside the K-family. The non-multiplicative appearance of ζ (σ_{2it}(n), ζ(w)ζ(w − 2it)) stays with S4.

### Item 3. A second-order window quantity that carries the rate. Result: PARTIAL (calibrated equivalence; F7 remains)

- **Lemma (PROVED, from BHS Prop. 5 and Thm 16: autocorrelation = dens(L)·ω_{c_W} and patch frequencies at maximal density).**
  - For a weak model set of maximal density, every n-point patch frequency is θ_H(∩_i (W − x_i*)).
  - This is invariant under W ↦ W + h, because Haar measure is translation-invariant.
  - Hence **all hull-averaged correlation quantities** are blind to the window position: the diffraction, every n-point correlation, and
    position-averaged short-interval variances (Hall-type).
  - So no translation-averaged second-order quantity can distinguish h = 0.
- **The second-order quantity that does carry the rate is dilation-weighted, not translation-averaged.**
  - M(σ) := ∫₁^∞ D(x)² x^{−2σ−1} dx, with D the counting discrepancy (R2.1).
  - By Mellin–Plancherel it equals (1/2π)∫|ζ(σ+it)/((σ+it)ζ(2σ+2it)) − pole|² dt, the second moment of the window's Dirichlet series on a
    vertical line.
  - **RH ⇔ M(σ) < ∞ for every σ > ¼.** (⇐) is PROVED (R2.1, with the height-shrinking chain of REVIEW_S3 R1; the single-σ form is not
    proved). (⇒) uses the standard RH bound 1/ζ(w) ≪ t^ε for Re w ≥ ½ + δ (FROM MEMORY),
    together with the convexity growth of ζ for ¼ < σ < ½.
- **Calibration against the right fake.**
  - The translated windows are ζ-free (generic), not RH-violating, so they cannot "fail". The calibrated fake is the **DH-window**
    c_DH(n) = Σ_{d²|n} b(d), with b the Dirichlet inverse of the DH coefficients. Its Dirichlet series is ζ(s)/DH(2s).
  - It is a weighted window on the same compact group H = ∏ℤ/p², but it does **not factor over primes**, i.e. it has no Euler product.
  - Its diffraction is pure point on the same rationals, and its rate is governed by the zeros of DH(2s): the off-line zero 0.8085 + 85.70i
    gives a pole at Re s = 0.404, and DH's zeros with Re > 1 give poles beyond ½. So it has M(σ) = ∞ for σ < 0.404 and fails, as required.
  - Computed (calc/s3_dh_window.py, x ≤ 4·10⁹):
    - max|D| per decade: true 9.8, 15.7, 28.8, 61.9, 174; DH-window 9.7, 20, 53, 86, 529;
    - average exponents about 0.22 (true) against about 0.31 (fake);
    - max|b(d)| = 267 at d ≤ 10⁵, consistent with DH zeros in Re > 1.
  - The separation is visible but modest at this range. This is float-level evidence, not proof.
- **Product-window = Euler product (PROVED, elementary).** A Ẑ-window weight is multiplicative iff it factors over primes, c = ∏_p c_p.
  Within this model-set class, that is exactly CORE's Euler-product axiom. DH itself is a crystal-window zeta (coefficients periodic mod 5)
  with a non-product window.
- **Outcome.** M(σ) is a ζ-specific, calibrated, second-order quantity, but an RH *equivalence* (F7). The repair needed is a mechanism
  bounding M(σ) from the product structure of the window. That is R2* again, in L² form.

### Item 4. Repairing the Gaussian window so the row is gone, then re-testing in the strip. Result: WORKS (calibration)

- **Why the Gaussian (PROVED sketch).**
  - The FE of Z_g comes from Poisson summation on O_K. It needs g to be Fourier-self-dual on the internal line (Hermite–Gaussian
    eigenfunctions).
  - Such g cannot be compactly supported (uncertainty principle), so the model set includes α → 0 with |α′| → ∞.
  - The frequencies log α are unbounded below, and two adjacent Γ-shifted Hecke modes balance at t_k. That is the certified row (T5.2).
  - **No FE-compatible internal archimedean window removes the row.**
- **Repair: move the window into the finite-adelic internal space.**
  - Use a ray-class window mod 7 on O_K, K = ℚ(√5), i.e. ψ = χ∘N_{K/ℚ} with χ of order 3 mod 7, so L(s, ψ) = L(s, χ₇)L(s, χ₇χ₅).
  - Keep the FE with the Davenport–Heilbronn phase: f = ηL(s, ψ) + η̄L(s, ψ̄), η = W^{−1/2}.
  - Checks (calc/s3_rayclass_fake.py): FE checked to 2·10⁻³⁰; real coefficients; Λ_f real on the line; a single Γ-factor Γ_R(s)²; leading
    coefficient 2 Re η ≠ 0, so no row; no Euler product.
- **Re-test inside the strip (T5.3, CERTIFIED).**
  - f has **two off-line zeros in the strip**: 0.589688 + 51.464493i and 0.706974 + 42.960758i. There are none other with 0.51 < Re s < 2
    and 1 < t < 60.
  - 72 sign changes on the line up to 60, against a main term of about 76 (float), consistent with two off-line pairs.
  - So the repaired fake fails at exactly the Euler-product axiom, inside the strip, as the closure rule requires.
- **Use.** f is now the record's ready-made **Hecke-type fake over a real quadratic field**, with an FE, real coefficients, bounded-below
  frequencies and certified in-strip off-line zeros. The original Gaussian F stays useful as an FE + model-set object whose strip zeros are
  certified on the line to t = 100. That is a clean demonstration that FE plus model-set structure plus 42 on-line zeros is no evidence of
  anything.

### Status line (v2)

| Item | Result | Next step |
|---|---|---|
| 1. Tower | PARTIAL: the escape from KT74 is real (additive structure, not the archimedean factor; REVIEW_S3 N5) but carries no sign, and ζ stays a common factor | R2* |
| 2. Family positivity | FAILS: O-Fourier (level 1); S4's O2‴ (level 2) | hand σ_{2it} to S4 |
| 3. Second-order quantity | PARTIAL: M(σ) is ζ-specific and calibrated (DH-window fails), but it is an RH equivalence | prove an L² bound from the product window (R2*) |
| 4. Window repair | WORKS: the ray-class fake has no row and certified in-strip off-line zeros | add it to the zoo; Arb-certify more zeros at larger t |
| T5. Certificates | DONE: 42 zeros on the line, 0 off-line, simple, t ∈ [1, 100]; the row: 8 zeros to t = 100 | — |

The most promising repair is unchanged: **R2\***.

### Telperion statement layer (additions)

```lean
-- L6 (Salem certificate input, emitted shape of AlgebraicBracketEmitter; sympy-certified)
theorem sqrt13_bracket :
    (721/200 : ℝ) ≤ Real.sqrt 13 ∧ Real.sqrt 13 ≤ 1803/500 := by
  refine ⟨Real.le_sqrt_of_sq_le (by norm_num),
          Real.sqrt_le_iff.mpr ⟨by norm_num, by norm_num⟩⟩

-- L7 (the Salem quartic's reduction: x^4 - x^3 - x^2 - x + 1 = x^2 * (y^2 - y - 3) with y = x + 1/x)
theorem salem_quartic_reduction (x : ℝ) (hx : x ≠ 0) :
    x ^ 4 - x ^ 3 - x ^ 2 - x + 1 = x ^ 2 * ((x + x⁻¹) ^ 2 - (x + x⁻¹) - 3) := by
  field_simp
  ring

-- L8 (product window = Euler product, item 3: a weight on squarefree-square divisors defined by a multiplicative b is multiplicative)
theorem sqdiv_weight_mul (b : ArithmeticFunction ℤ) (hb : b.IsMultiplicative) (m n : ℕ) (hmn : Nat.Coprime m n) :
    (∑ d ∈ (m * n).divisors.filter (fun d => d ^ 2 ∣ m * n), b d) =
      (∑ d ∈ m.divisors.filter (fun d => d ^ 2 ∣ m), b d) * (∑ d ∈ n.divisors.filter (fun d => d ^ 2 ∣ n), b d) := by
  sorry
```

L6 and L7 are ready as written; L8 is left as `sorry` for the lead.

Files (md5, first 8 hex digits):
- s3_arb_count.py 9a455145; s3_arb_line.out 4ade008a; s3_edge_bottom.out 6f5ed4dc; s3_edge_right.out 9a1bc1e7; s3_edge_top.out 0e1ee50a;
  s3_arb_count_total.out ea8c8337;
- s3_arb_fakes2.py 7519d9f0; s3_arb_row.out fb5e51b4; s3_arb_rayclass.out f1995b28;
- s3_rayclass_fake.py 27cb83ca; s3_rayclass_fake.out 349783d3; s3_rayclass_locate.out 4641101c;
- s3_dh_window.py ace16616; s3_dh_window.out 6b572761;
- s3_algebraic_bracket_salem.out 85ace7c9.

---

## §N+1 R2*: what it needs, and the search for a monotone crystal quantity (2026-10-31, the lead's follow-up)

This section is appended; the pre-append copy is calc/memo_pre_r2star.md (04949c9c).

Sources read at source this session: 1210.1216 (KKK), 1902.04203 (Kaneko), 2206.02612 (Kaneko–Koyama–Kurokawa), 0704.3448 (Gonek) and math/0202273
(Jurzak). Conrad's and Akatsuka's theorems are **CITED-SECOND** (via these papers, with page). They are not load-bearing beyond what those
statements give.

### 1. What R2* needs: Conrad's condition (= GRH), not the Deep RH. It is a restatement (F7)

Facts, with sources:
- **Conrad's criterion** (CITED-SECOND: Kaneko 1902.04203 p. 2, "Conrad [2] has shown that GRH is equivalent to (1.2)"; KKK 1210.1216 p. 2).
  - For primitive χ ≠ 1, lim_{x→∞} ∏_{p≤x}(1 − χ(p)p^{−s})^{−1} = L(s, χ) for every Re s > ½ **⇔ GRH for L(s, χ)**.
  - Equivalently, ψ(x, χ) = O(√x (log x)²).
- **The Deep RH is strictly stronger.** It requires convergence on Re s = ½ (with the (log x)^m and √2 normalisations), and is equivalent to
  θ(x, χ) = o(√x log x).
  - Sources: Kaneko p. 2, eq. (1.3)–(1.4), "better than what one can reach under GRH"; 2206.02612 p. 5 (Conj. 3.1) and the table on p. 6.
  - "Conjecture 6.1 is stronger than GRH" ([Con05, Thm 5.3], CITED-SECOND via 2206.02612 p. 11).
- **Akatsuka** (CITED-SECOND, 2206.02612 Thm 3.2, p. 6): for ζ, the renormalised partial product converges on Re s = ½ ⇔ ψ(x) = x + o(√x log x),
  and this implies RH.
- **Function fields:** DRH is a theorem (KKK Thm 1, CITED-READ; 2206.02612 Thm 5.2, CITED-READ, proof via Weil's finite factorisation and the
  trace formula, pp. 8–9).

Consequences for R2*:
- R2* evaluates the χ-twisted κ-ladder at the identity for κ − k = w with **Re w > ½ (κ > k + ½)**, not on the critical line. So it needs
  exactly **Conrad's condition, i.e. GRH(χ)**; nothing more and nothing less. It is a **restatement of GRH(χ)** (F7). It is not the DRH.
- The DRH corresponds to the boundary rung κ = k + ½, which is strictly stronger and not needed.
- **A genuinely weaker graded target exists.** It is *not* monotone.
  - **Lemma (PROVED, elementary; Kronecker's lemma).** For real χ and real w₀ ∈ (½, 1), convergence of E_y(w₀, χ) = ∏_{p≤y}(1 − χ(p)p^{−w₀})
    at one real point w₀ implies Σ_{p≤x} χ(p) = o(x^{w₀}). That gives θ(x, χ) = o(x^{w₀} log x), so −L′/L(s, χ) is analytic on Re s > w₀ and
    **L(s, χ) has no zeros with Re s > w₀**. Conversely, a zero-free region Re s > w₀ gives convergence at every real w > w₀.
  - Hence **"E_y(w, χ) converges for every real w > θ" ⇔ QGRH(θ) for L(s, χ)**.
  - These are real-variable statements about positive numbers (E_y > 0 for real χ and real w), graded by θ ∈ [½, 1). θ = ½ is GRH; any
    θ < 1 would be a new zero-free strip, so every rung is still unknown. This form is very probably classical (FROM MEMORY: not checked to be
    new).

### 2. Looking for a crystal-side quantity monotone in y. Result: FAILS (three levels)

- **Level 1: local monotone quantities. Obstruction O-mono (PROVED).**
  - Let Q_y = Σ_{p≤y} f(p, χ(p), w) with f ≥ 0 (or ≤ 0), and f eventually monotone in p for each value of χ(p). This covers any product of
    sign-definite local factors of the crystal window at the identity.
  - Then Q_∞ < ∞ iff Σ_{χ(p)=±1} f_±(p) < ∞, and by partial summation that is decided by the *main term* of the PNT in arithmetic progressions
    (π(x; ±) ~ Li(x)/2).
  - So **every monotone local quantity converges or diverges unconditionally, independently of the zeros.**
  - The GRH content is in the *conditional* convergence of the signed sum Σχ(p)p^{−w}, i.e. in cancellation between the two classes.
  - Illustration (computed, calc/s3_crystal_tower.out): the monotone halves of log E_y, U_y (χ(p) = +1) and V_y (χ(p) = −1), are 214.6 and
    215.9 at y = 5·10⁷, w = 0.55, for χ₅. Both diverge; only their difference carries the information.
- **Level 2: non-local monotone quantities.**
  - (a) Hull-averaged crystal quantities (Bragg intensities, autocorrelation, total Bragg mass, which is exactly 1 at every y by C2(ii)) are
    window-translation-invariant (§N item 3). They are blind.
  - (b) Landau positivity. Combine the tower with ζ's tower: ∏_{p≤y}(1 − χ(p)p^{−w})^{−1}(1 − p^{−w})^{−1} is ζ_K's partial product, whose
    Dirichlet coefficients are non-negative. Landau's theorem puts a real singularity at the abscissa, which is the pole at s = 1. So positivity
    acts only at Re s = 1, giving the classical zero-free regions near 1 (CORE's standing line).
- **Level 3: the one monotone handle that does reach w = ½, the √2 / Chebyshev-bias term.**
  - Source (CITED-SECOND, Aoki–Koyama via 2206.02612 pp. 11–12, eq. (6.1)–(6.3)), for real χ (e.g. χ₋₄, m = 0):
    log ∏(1 − χ(p)p^{−1/2})^{−1} = Σχ(p)/√p + Σ_p χ(p)²/(2p) + (absolutely convergent).
  - The k = 2 piece is monotone and explicit: ½ log log x + c.
  - The DRH there is equivalent to Σ_{p≤x} χ(p)/√p = −½ log log x + const + o(1).
  - So the monotone half is known exactly, and the conjecture is that the non-monotone half tracks its negative. A monotone quantity gives
    the *target shape* but no mechanism.

### 3. Calibration (computed: calc/s3_crystal_tower.py, primes ≤ 5·10⁷; float)

| Object | w | E_y at y = 10³, 10⁴, 10⁵, 10⁶, 10⁷, 5·10⁷ | Target |
|---|---|---|---|
| L(s, χ₅) | 0.75 | 2.9434, 2.9161, 2.9538, 2.9637, 2.9710, 2.9719 | 1/L = 2.9753 |
| L(s, χ₅) | 0.55 | 3.482, 3.197, 3.393, 3.448, 3.566, 3.570 | 1/L = 3.947 (slow, as Kaneko Thm 1.1 Case III predicts) |
| L(s, χ₋₄) | 0.75 | 1.33667 → 1.36383 | 1/L = 1.36592 |
| DH "pseudo-tower" ∏(1 − c_DH(p)p^{−w}) | 1.00 | 0.85557 → 0.857569 (converged) | 1/DH(1) = 1.08366 |
| DH "pseudo-tower" | 0.75 | → 0.7767 | 1/DH(0.75) = 1.1348 |

- At w = 0.55 the slow convergence is Kaneko's Case III correction (Thm 1.1, CITED-READ): the factor exp((2s − 1 + δ_{χ²=1})x^{½−s}/((2s−1) log x))
  is about e^{0.26} at x = 5·10⁷.
- Reading:
  - The towers of L(s, χ₅) and L(s, χ₋₄) behave as GRH predicts (evidence only).
  - **The DH pseudo-tower converges, but to the wrong function.** DH has no Euler product. Its "tower" is the exponential of Σ_χ a_χ Σ_p χ(p)p^{−w}
    over χ mod 5. It converges whenever GRH holds mod 5, and is blind to DH's off-line zero 0.8085 + 85.70i.
  - So the tower **fails for DH at exactly the Euler-product axiom**, as the closure rule requires: there is no crystal window whose identity
    value is 1/DH.

### 4. Status of R2*, and the next step

**R2*: PARTIAL as a calibrated reformulation; FAILS as a mechanism.**
- It needs Conrad's condition, which is GRH(χ). That is a restatement (F7); it is not the DRH.
- The real positive graded form (QGRH(θ) ⇔ convergence at real w > θ) is the weakest target found. It is still unknown at every θ < 1.
- No monotone crystal quantity exists at the local level (O-mono, PROVED). Hull averages are blind. Landau positivity acts only at 1. The
  √2 term supplies the target's shape, not a proof.

**Next step (concrete).** The function-field proof (2206.02612 pp. 8–9) shows *what* makes the tower converge there:
- the Euler product's logarithm is −Σ_λ Σ_ℓ λ^ℓ/ℓ q^{−ℓs} with **finitely many** λ, |λ| = √q (Weil);
- the crystal tower at level m sees exactly the trace formula Σ_{deg v | ℓ} deg(v)·tr(…) = −Σλ^ℓ.

So the missing input over ℚ is a spectral (Hilbert–Pólya / trace-formula) structure on the crystal tower: an operator whose traces on the
y-crystal reproduce Σ_{p^k ≤ y} χ(p)^k log p. That is S4's territory (the trace-formula direction).

The lemma to attempt is: "the y-crystal ℤ/P(y)^k, with the κ-window, carries a unitary operator U_y with tr(U_y^ℓ) matching the χ-twisted
prime-power sums up to y". That is the finite-level analogue of the FF trace formula. It probably fails, since there is no finite-dimensional
H¹ over ℚ; its failure would locate the obstruction precisely.

### 5. Telperion

No step in this section was certificate-shaped. The monotonicity obstruction is a logical lemma, and the calibration is a float limit study.
So no Telperion run was made. Lean-ready statement for the lead:

```lean
-- L9 (Kronecker's lemma, the analytic step of §1's real-axis criterion)
theorem kronecker_lemma_real (a b : ℕ → ℝ) (hb : Monotone b) (hpos : ∀ n, 0 < b n)
    (htop : Filter.Tendsto b Filter.atTop Filter.atTop)
    (hconv : ∃ L, Filter.Tendsto (fun N => ∑ n ∈ Finset.range N, a n / b n) Filter.atTop (nhds L)) :
    Filter.Tendsto (fun N => (∑ n ∈ Finset.range N, a n) / b N) Filter.atTop (nhds 0) := by
  sorry
```

L1–L8 stand as listed above.

Files: calc/s3_crystal_tower.py 731c6fec; calc/s3_crystal_tower.out d3d27b71.

---

## §FINAL Close-out for bb (2026-10-31)

This section is appended; the pre-append copy is calc/memo_pre_close.md (30c81006). Everything above is the record. This section only
consolidates it. conjecture1_proved = False. Nothing here is progress on RH. All of it is UNREVIEWED by bb.

The spectral step (§N+1 §4, "a unitary U_y on the y-crystal with traces matching the χ-twisted prime-power sums") was **not attempted**, on the
lead's instruction. It is the Hilbert–Pólya requirement, whose obstruction S4 has already located (S4 memo bed7b9c5, §12.1, desk paragraph:
"every candidate on record fails one of the two clauses", i.e. a location-free eigenvector for every zero, or a positive-definite form, but not
both; S4 §12.2 row 12).

### F.1 Memo-wide table: obstruction | workaround attempted | outcome | next

| # | Obstruction (where) | Workaround attempted | Outcome | Next |
|---|---|---|---|---|
| 1 | Rank lemma: number-field model sets have finite-rank Fourier modules, ζ needs ⊕ℤ log p, face (a) (C3(i)–(ii)) | R1.1 adelic multiplicative scheme; R1.2 idele class group; R1.3 S-units; §N item 1, the cyclotomic tower F_N | Closes on the Bohr torus / dive-1 R4's limit step / QC-1's simplex. The tower escapes KT74 through additive structure (the window on the conjugate embeddings; infinite-rank, outside KT74's literal hypothesis; REVIEW_S3 N5), but carries no sign (F has certified off-line zeros), and ζ divides every ζ_{K_N} (S4's O2‴) | → row 4 (the finite-adelic window) |
| 2 | Diffraction is a limit object; ζ lives in the rate, face (c) (C2) | R2.1 dilation-weighted mean square M(σ); §N item 3 | **Lemma**: every hull-averaged correlation (diffraction, n-point patch frequencies, position-averaged variances) is window-translation-invariant (PROVED). RH ⇔ M(σ) < ∞ ∀σ > ¼ (⇐ PROVED with bb's height-shrinking chain; the single-σ form is not proved; REVIEW_S3 R1). Calibrated: the DH-window fake ζ(s)/DH(2s) (non-product window) fails (growth exponent ≈ 0.31 vs 0.22 to 4·10⁹; float) | F7, no mechanism |
| 3 | Window regularity stops at the trivial line (R2.2) | κ-ladder c_κ = ∏(1 − p^{k−κ}[h_p = 0]) | c_κ ∈ C(H) ⇔ κ > k + 1; (Θ + k − κ)/k ≤ e(κ) (unless ζ cancels the pole) ≤ (k + 1 − κ)/k (PROVED); (iv) TRUE via the chain (REVIEW_S3 R1); data to 10⁸ fit the RH/generic exponents | F7 (Mertens-type cancellation needed) |
| 4 | Specific point h = 0 against generic translates (R2.3, R2*) | χ-twisted κ-ladder at the identity through the crystal tower | **Needs exactly Conrad's condition = GRH(χ), not the DRH** (CITED-SECOND, Kaneko 1902.04203 p. 2; KKK p. 2; 2206.02612 pp. 5–6, 11). Restatement (F7). Graded real form: convergence at real w > θ ⇔ QGRH(θ) (PROVED, Kronecker's lemma; probably classical) | — |
| 5 | Monotone crystal quantity (§N+1 §2) | Local products; hull averages; Landau positivity; the √2 term | **O-mono** (PROVED): sign-definite local quantities are decided by the PNT-in-AP main term, unconditionally. Hull averages are blind. Landau acts only at s = 1. The √2 term gives the target's shape only. FAILS | — |
| 6 | Missing spectral input (the FF proof uses Weil's finitely many λ plus a trace formula; §N+1 §4) | Not attempted (lead) | Located by S4 bed7b9c5 §12.1: location-freedom against positivity | S4 |
| 7 | Unit-group second scale is K's, not ζ's: F7/F11 (C1) | R3 mode localisation; Rankin–Selberg | R sets the t-window |t| < π/R (≤ 6.53) where the model set sees ζ_K. Rankin–Selberg gives positivity only near Re s = 1, on a common factor | σ_{2it} (ζ(w)ζ(w − 2it)) → S4 |
| 8 | Family positivity across the angular L(s, λ_m) (§N item 2) | ζ_K = θ-average (Fourier mode 0) of window-dilated model sets; Parseval | Avoids S4's common-factor tautology in form, but hits **O-Fourier** (PROVED): linear and L² family identities cannot see one coefficient's zeros. Rankin–Selberg returns O2‴. FAILS | — |
| 9 | Meyer order on the zeros = AH, F8 (C3(iii)) | R4 anti-Meyer | This is the Siegel direction (Lagarias–Rodgers p. 2; Bondarenko–Heap Thm 1, Cor 2) | logged |
| 10 | Fractal strings (C4) | — | F1 (finite log-frequency), F7 (Lapidus–Maier is a restatement) | subsumed by row 1 |
| 11 | The Gaussian fake's row at Re ≈ 4.09 (FE-compatible windows are self-dual, so unbounded, so frequencies unbounded below) (§N item 4) | Move the window to the finite adeles: the ray-class mod-7 window with the DH phase | Row gone (leading coefficient). **Certified** in-strip off-line zeros. WORKS (calibration) | add to the zoo (F.3) |
| 12 | Arb's Γ(a, z) with a ball parameter returns radius ≈ 0.1 whatever the value (T2) | Rotated theta contour (PROVED) + term-wise derivative bounds with exact parameters (T5) | Resolved: the strip count is certified to t = 100 | — |

### F.2 Consolidated Telperion statement layer, L1–L9 (for the lead's leanlock + Comparator build; nothing built here)

```lean
-- L1 (EMITTED by Telperion AlgebraicBracketEmitter, research-main 49f930b; sympy-certified; negative controls refused)
theorem sqrt5_bracket :
    (559/250 : ℝ) ≤ Real.sqrt 5 ∧ Real.sqrt 5 ≤ 2237/1000 := by
  refine ⟨Real.le_sqrt_of_sq_le (by norm_num),
          Real.sqrt_le_iff.mpr ⟨by norm_num, by norm_num⟩⟩

-- L1' (Pisot corollary: the inflation factor tau = (1+sqrt5)/2 has |tau'| < 1)
theorem goldenConj_abs_lt_one : |(1 - Real.sqrt 5) / 2| < 1 := by
  sorry -- from sqrt5_bracket

-- L2 (1-separation in Z[tau]; underpins every Arb tail bound for F)
theorem zphi_one_separated (a b : ℤ) (hab : (a, b) ≠ (0, 0))
    (h : |(a : ℝ) + b * ((1 - Real.sqrt 5) / 2)| ≤ 1) :
    1 ≤ |(a : ℝ) + b * ((1 + Real.sqrt 5) / 2)| := by
  sorry -- the product is a^2 + a*b - b^2, a nonzero integer

-- L3 (Bragg amplitude of the y-rough crystal; Ramanujan sum)
theorem rough_crystal_bragg (P q a : ℕ) (hP : Squarefree P) (hq : q ∣ P) (ha : Nat.Coprime a q) :
    ∑ n ∈ (Finset.range P).filter (fun n => Nat.Coprime n P),
        Complex.exp (2 * Real.pi * Complex.I * ((a : ℂ) * n / q)) =
      ((ArithmeticFunction.moebius q : ℤ) : ℂ) * ((Nat.totient P : ℂ) / (Nat.totient q : ℂ)) := by
  sorry

-- L4 (rank-lemma input: the logs of the primes are Q-linearly independent)
theorem log_primes_linearIndependent :
    LinearIndependent ℚ (fun p : Nat.Primes => Real.log ((p : ℕ) : ℝ)) := by
  sorry

-- L5 (the kappa-ladder window is a weight in [0, 1])
theorem kappa_window_mem_Icc (k : ℕ) (hk : 1 ≤ k) (κ : ℝ) (hκ : (k : ℝ) ≤ κ) (n : ℕ) (hn : 0 < n) :
    (∑ d ∈ n.divisors.filter (fun d => d ^ k ∣ n),
        ((ArithmeticFunction.moebius d : ℤ) : ℝ) * (d : ℝ) ^ ((k : ℝ) - κ)) ∈ Set.Icc (0 : ℝ) 1 := by
  sorry -- equals prod over p with p^k | n of (1 - p^(k - κ))

-- L6 (EMITTED shape of AlgebraicBracketEmitter; sympy-certified: the Salem quartic's algebraic input)
theorem sqrt13_bracket :
    (721/200 : ℝ) ≤ Real.sqrt 13 ∧ Real.sqrt 13 ≤ 1803/500 := by
  refine ⟨Real.le_sqrt_of_sq_le (by norm_num),
          Real.sqrt_le_iff.mpr ⟨by norm_num, by norm_num⟩⟩

-- L7 (Salem quartic reduction, y = x + 1/x)
theorem salem_quartic_reduction (x : ℝ) (hx : x ≠ 0) :
    x ^ 4 - x ^ 3 - x ^ 2 - x + 1 = x ^ 2 * ((x + x⁻¹) ^ 2 - (x + x⁻¹) - 3) := by
  field_simp
  ring

-- L8 (product window = Euler product: the square-divisor weight of a multiplicative b is multiplicative)
theorem sqdiv_weight_mul (b : ArithmeticFunction ℤ) (hb : b.IsMultiplicative) (m n : ℕ) (hmn : Nat.Coprime m n) :
    (∑ d ∈ (m * n).divisors.filter (fun d => d ^ 2 ∣ m * n), b d) =
      (∑ d ∈ m.divisors.filter (fun d => d ^ 2 ∣ m), b d) * (∑ d ∈ n.divisors.filter (fun d => d ^ 2 ∣ n), b d) := by
  sorry

-- L9 (Kronecker's lemma; the analytic step of the graded QGRH(theta) criterion)
theorem kronecker_lemma_real (a b : ℕ → ℝ) (hb : Monotone b) (hpos : ∀ n, 0 < b n)
    (htop : Filter.Tendsto b Filter.atTop Filter.atTop)
    (hconv : ∃ L, Filter.Tendsto (fun N => ∑ n ∈ Finset.range N, a n / b n) Filter.atTop (nhds L)) :
    Filter.Tendsto (fun N => (∑ n ∈ Finset.range N, a n) / b N) Filter.atTop (nhds 0) := by
  sorry
```

Notes:
- L1 and L6 are Telperion-emitted, so their proofs are expected to close as written. L7 carries a proof attempt. The rest are `sorry` for the
  lead.
- Not Lean-ready, because the analysis is heavy:
  - the Hecke decomposition C1(i);
  - the FE C1(ii);
  - the rotated-contour identity of T5;
  - the pole bound R2.2(iii);
  - the Mellin–Plancherel lemma R2.1;
  - the Kronecker ⇒ QGRH(θ) chain beyond L9.

### F.3 Certified fakes for the zoo

**Z1. The Gaussian-window model-set zeta of ℚ(√5).**
- **Definition.** F(s) = Σ_{α∈ℤ[τ], α>0} e^{−πα′²/√5} α^{−s}.
- **Completed function.** Λ_F(s) = 5^{s/4}Γ_R(s)F(s) = Λ_F(1 − s), with simple poles at 0 and 1 only. Real coefficients, the full
  model-set / Pisot-inflation structure, no Euler product, frequencies unbounded below.
- **Certified facts.**
  - (i) Exactly 42 zeros in [−2, 3] × [1, 100], and 42 sign changes of Λ_F(½ + it) on [1, 100]. So **all 42 are on Re s = ½ and simple; there
    are 0 off-line zeros in the strip for 1 < t < 100.**
  - (ii) Exactly 8 zeros in [3.9, 8] × [1, 100] (the row Re ≈ 4.09 at t_k = (2k+1)π/R). One is localised in [4, 4.2] × [6.4, 6.65] (float
    4.08858 + 6.52059i).
  - Files: calc/s3_edge_*.out, s3_arb_count_total.out, s3_arb_line.out, s3_arb_row.out, s3_arb_far.out.
- **Trust class.** Arb (python-flint 0.6) plus Telperion's segment-enclosure argument principle (arb_winding, research-main 49f930b). Not a
  Lean proof.
  - Strip count: the rotated theta contour (PROVED here, unrefereed), with term-wise derivative bounds evaluated at exact parameters.
  - Right edge and row: the Dirichlet-series form with exact acb_series jets.
  - Line: Arb point values on a 1/40 grid.
  - Combining the three edges used a decimal π enclosure of radius 10⁻³⁵.
- **Tail-bound status: HAND-DERIVED, NOT machine-checked.**
  - (a) Omitted Dirichlet terms (α > 3000, or |α′| > 8): per unit α′-window the α are 1-separated (L2), and the window-weight sum is < 2.6.
  - (b) Omitted theta terms in the rotated formula: |X^{−c}Γ(c, Xe^{±iφ})| ≤ e^{−φt/2}I(Re c, X cos φ), with I(c, x) ≤ e^{−x}/(x − (c−1)₊).
    Terms with |α′| > 10 are absorbed as 10⁻⁵⁰/cos²φ.
  - (c) The derivative bound uses log u ≤ u, and a 50× allowance for the omitted terms.
  - bb should check (a)–(c) before the zoo entry is called certified without qualification.
- **Use.** An FE + model-set object that is RH-like in the strip to t = 100 but has certified off-line zeros (via its support axiom): "FE plus
  model-set structure plus on-line zeros is no evidence".

**Z2. The ray-class mod-7 window fake over ℚ(√5).**
- **Definition.** ψ = χ₇∘N_{K/ℚ} with χ₇ = dirichlet_char(7, 2), of order 3 (χ₇(3) = e^{2πi/3}). Then L(s, ψ) = L(s, χ₇)L(s, χ₇χ₅) with
  χ₇χ₅ = dirichlet_char(35, 9), and f(s) = ηL(s, ψ) + η̄L(s, ψ̄), η = W^{−1/2}.
  - Here W = Λ(s, ψ)/Λ(1 − s, ψ̄) = 0.99197791640852… + 0.12641128651274…i, enclosed in Arb and consistent at two points to 10⁻³⁴.
- **Properties.** Λ_f(s) = Λ_f(1 − s) (FE checked to 2·10⁻³⁰). Real coefficients; one Γ-factor Γ_R(s)², conductor 245; leading coefficient
  2 Re η ≠ 0, so no row; no Euler product.
- **Certified facts.**
  - Exactly one zero in [0.55, 0.65] × [51.4, 51.53] (float **0.589688156 + 51.464492939i**).
  - Exactly one in [0.65, 0.77] × [42.9, 43.02] (float **0.706974421 + 42.960758199i**).
  - Exactly 2 zeros in [0.51, 2] × [1, 60].
  - Float only: 72 sign changes on the line to t = 60.
  - Files: calc/s3_arb_rayclass.out, s3_rayclass_fake.py, s3_rayclass_locate.out.
- **Trust class.** Arb (python-flint acb_series.dirichlet_l, exact jets) plus Telperion's segment-enclosure winding. **No hand tail bounds**:
  the Dirichlet L-values are Arb-rigorous. η is an Arb ball.
- **Use.** The record's Hecke-type fake over a real quadratic field with an FE, real coefficients, bounded-below frequencies and certified
  in-strip off-line zeros. It fails at exactly the Euler-product axiom.

### F.4 Final status

- **Direction S3, model sets with number fields:** every route found reduces to an RH/GRH equivalence (F7) or to a located obstruction.
  - Located obstructions: rank, hull-invariance, O-mono, O-Fourier, common factor, AH, and the spectral one (S4 §12.1).
- **Lasting outputs:**
  - the rank lemma;
  - the exact Hecke-mode decomposition of model-set zetas, with the regulator as the t-window;
  - the hull-invariance lemma for weak model sets;
  - the κ-ladder and its exact trivial-line threshold;
  - the graded real-variable QGRH(θ) criterion;
  - O-mono and O-Fourier;
  - the two certified fakes Z1 and Z2.
- **Open item worth bb's attention:** the hand tail bounds of Z1 (F.3 (a)–(c)).

---

## §ERRATA: REVIEW_S3 fixes (bb, REVIEW_S3.md md5 4acc87ec; applied 2026-10-31)

The pre-edit copy is calc/memo_pre_reviewS3.md (7871a69c). Unlike the earlier appends, the fixes below were made **in place**, at the passages
named, each tagged "[REVIEW_S3 …]" or "corrected per REVIEW_S3". This section records them. bb's verdicts: items 1, 2, 4 and 6 PASS; L1–L9 are
all TRUE; R2* = GRH(χ) is confirmed. Z1 is now **"certified in the Arb trust class, hand tails reviewed by bb"** (still not machine-checked).
Z2 passes as pure Arb.

**R1 (required): the cancellation case.** The step "A(s)/ζ(B(s)) analytic ⇒ ζ ≠ 0" ignored that a pole of 1/ζ(B(s)) can be cancelled by a zero
of the numerator ζ.

| Statement | Status now |
|---|---|
| R2.2(iv): D_κ ≪ x^ε at κ = k + θ ⇒ ζ ≠ 0 on Re s > θ (k ≥ 2) | **TRUE as stated.** The cancelling zero has real part ≤ (1 − θ)/k ≤ ½. Its FE reflection is a zero of real part > (1 + θ)/2 > θ at height γ/k, i.e. again in the region. Heights → 0, against \|t\| < 14.13. The chain is added in place |
| R2.1 / §N item 3: RH ⇔ M(σ) < ∞ for **every** σ > ¼ | **TRUE**, via the halving chain (ρ ⇒ ρ/2 ⇒ reflection 1 − β/2 > ½ at height γ/2 ⇒ …). Added in place |
| C2(iii): O(x^{¼+ε}) for every ε > 0 ⇒ RH | **TRUE** (same chain) |
| C2(iii): single-θ "O(x^θ) ⇒ ζ(w) ≠ 0 on Re w > 2θ", θ ∈ (¼, ½) | **NOT PROVED as written.** The chain can stop when β is near 1. Restated in the ∀ form |
| R2.1: single-σ "M(σ) < ∞ ⇒ ζ(w) ≠ 0 on Re w > 2σ", σ ∈ (¼, ½) | **NOT PROVED as written.** Restated in the ∀σ form |
| R2.2(iii) lower bound (Θ + k − κ)/k ≤ e(κ) | Holds **unless ζ vanishes at (ρ + k − κ)/k**. The proviso is added |

**R2 (small): R2*'s twisted (iv).** The conclusion now reads: D_{κ,χ} ≪ x^ε at κ = k + θ ⇒ **L(s, χ) ≠ 0 on Re s > θ, OR ζ has an off-line
zero at (ρ_χ − θ)/k**. The cancelling zero belongs to ζ, so the chain does not remove the alternative. Both alternatives point the RH way.
Twisting the base as well (ζ ↦ L(s, χ′)) was not done. R2*'s headline (it needs exactly GRH(χ), a restatement) is unaffected.

**Nits.**
- N1. HRS's "Lebesgue" is now scoped to interval van Hove sequences (Rem. 5.15). Done in the verdict and in C2(ii).
- N2. "Meyer = AH (½ℤ)" is replaced by: rank-1 Meyer order gives gaps in cℤ + (F − F); ½ℤ is LR's compatible case (Lemma 4.6, a ≤ ½). Done
  in the verdict and in C3(iii).
- N3. The TAIL_EXTRA comment in calc/s3_arb_certs.py now records bb's σ = 8 recomputation (≈ 8.6·10⁻³², ×2.2 for the derivative, < 10⁻³⁰).
  The value and every certificate are unchanged.
  - md5: s3_arb_certs.py da7c4eeb (was 07460bd5). The pre-edit copy is calc/s3_arb_certs_pre_reviewS3.py.
  - s3_arb_fakes2.py, which imports it, is unchanged.
- N4. Irreducibility of the Salem quartic is added as L10 below.
  - It is TRUE: no rational root (±1 are not roots).
  - A factorisation into quadratics would be reciprocal-type: (x² + ax + 1)(x² + bx + 1) needs a + b = −1 and ab = −3, so a and b are
    irrational. (x² + ax − 1)(x² + bx − 1) needs a + b = −1 from x³ and a + b = 1 from x at once.
  - With L6 and L7 this kernel-backs "degree-4 Salem".
- N5. F_N's escape from KT74 is now named an **additive-structure escape** (the window on the conjugate embeddings; infinite-rank, outside
  KT74's literal hypothesis), not "the archimedean factor itself". Done in §N item 1, in the §N status table and in F.1 row 1.
- R2.2(ii) wording: "infinitely many zero coordinates" is replaced by "zero coordinates making Σ_{h_p=0} p^{k−κ} diverge".
- **L6 negative control re-run** (calc/s3_algebraic_bracket_salem_negctl.out, md5 9e12d844):
  - With a Fraction input, lo = 3606/1000 is now refused at the lower-bound branch ("lo² = 3250809/250000 > a = 13"), the correct reason.
  - hi = 721/200 is refused at the upper-bound branch.
  - The positive certificate with Fraction inputs is reproduced.

### Telperion statement layer: addition

```lean
-- L10 (N4: the Salem quartic is irreducible over Q; with L6, L7 this gives "Salem of degree 4")
theorem salem_quartic_irreducible :
    Irreducible (Polynomial.X ^ 4 - Polynomial.X ^ 3 - Polynomial.X ^ 2 - Polynomial.X + 1 : Polynomial ℚ) := by
  sorry
```

The statement layer is now **L1–L10**: L1–L9 as in F.2, plus L10.

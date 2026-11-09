# Gate 12.2: the Connes-Moscovici prolate wave operator as a canonical archimedean extension

**VERDICT: NO. W_sa gives a canonical self-adjoint extension across the turning points x = ±λ for each fixed λ, but not across u = 1. The δ-coefficient that gate 11 found to be scheme-dependent shows up here as the free cutoff parameter λ. Matching ζ means fitting λ (λ² = 2 in the even sector). The sign is archimedean (Γ_R only). The UV match with ζ's zeros is exactly a Gram-point (smooth-counting) match. After a smooth trend is removed, it is as good for Davenport-Heilbronn and for L(s, χ₅) as for ζ, and it carries no positions.** conjecture1_proved = False.

**Single most important new fact (COMPUTED).** The negative spectrum of W_sa on the complement of J is a Gram-type sequence. It satisfies Θ_λ(−(T/2)²)/π = θ(T)/π + D(T), where D is smooth. Once a 4-parameter smooth trend is removed, the prolate points and the Gram points agree to rms 3e−5 (max 2e−4) in units of the mean spacing, over 204 eigenvalues up to T ≈ 400.
- The residual of the prolate points against ζ's zeros (rms 0.231) is the Gram-against-zeros residual, with correlation 0.99996.
- At conductor 5, with λ² = 2/5, the same operator matches DH zeros (rms 0.203) exactly as well as the Gram points do (0.203). It matches L(s, χ₅) (0.237) as well as the Gram points do (0.237).
- Exact dictionary: the eigenvalue count is (T/2π)(log(T/2π) − 1 + log(2/λ²)) + O(1). So log(2/λ²) is precisely an additive constant in the archimedean density: a δ-mass at u = 1, i.e. Connes's log Λ term with Λ = λ². CONJECTURED as an identification; the formula itself is COMPUTED (it converges at λ² = 2/5 against θ₅: D → 0.1250).

Labels: PROVED (in a cited paper, or elementary here), COMPUTED, CONJECTURED, SPECULATIVE. AI work, not reviewed.
Scripts and logs are in `gate12/prolate/` (BLAS pinned to 1, no orphan processes left):
- `wsa.py`: Frobenius plus Prüfer solver for W_sa on (λ, ∞);
- `validate.py`: replica check;
- `spectrum.py`: negative spectra for λ = √2, 1, √(2/5);
- `lchi5.py`: zeros of L(s, χ mod 5, χ(2) = i);
- `analysis.py`: G2, G3 and G5 tests;
- `ir_band.py`: G4 and trivial-zero test;
- `fig_prolate_vs_zeta.png`.

## 0. Citations (verified)
All checked against arXiv API listings and Crossref, and read in local full text where marked.
- Connes, Moscovici, *Prolate spheroidal operator and Zeta*, arXiv:2112.05500 (v1, 10 Dec 2021). Published as **"The UV prolate spectrum matches the zeros of zeta"**, PNAS 119(22) (2022), doi 10.1073/pnas.2123174119 (Crossref). Full text of the arXiv version read: `[auditor's tree]/weighted_genus/cm_prolate.txt`. The PNAS text was not accessible (403), so differences between the versions are unchecked.
- Connes, Consani, Moscovici, *Zeta zeros and prolate wave operators* (subtitle in the pdf: "semilocal adelic operators"), arXiv:2310.18423 v2. Published in Ann. Funct. Anal. 15(4) (2024), doi 10.1007/s43034-024-00388-z. Full text read locally (`gate10/theory/`).
- Connes, Consani, *Spectral triples and ζ-cycles*, arXiv:2106.01715. Connes, Consani, *Weil positivity and trace formula, the archimedean place*, arXiv:2006.13771 (Selecta Math. 27 (2021)). Both read locally.
- Seen by title and abstract only: Ramis, Richard-Jung, Thomann, "New eigenfunctions for the negative part of the Connes-Moscovici prolate spectrum", C. R. Math. 363 (2025), doi 10.5802/crmath.780. Not read.
- Archimedean anchor already kernel-checked (pointer from the Riemann session; read-only, `[Arda checkout]` `telperion/docs/ARCH_S6_NOTES.md`): `ArchRegistry_CCCor23` and the `ArchS6_*` chain (`ArchS6_Prolate`, `ArchS6_ProlateData`, `ArchS6_Eigen`), plus `ArchS7_*`. These formalise CC 2006.13771 §4 and Cor 2.3 via the angle operator at λ = 1, **with no prolate ODE**. So W_sa itself is not formalised; nothing here redoes those bounds.

**Correction to the task framing.** It is the NEGATIVE eigenvalues of W_sa, on the complement of J = [−λ, λ], whose UV behaviour mimics γ_n². The POSITIVE eigenvalues (inside J, plus their replica outside) mimic the trivial zeros: CM §7.2 gives χ(n) = (2n + ½)² + O(1). The negative eigenspace is the Sonin space (CM Cor 3.2).

## 1. What is proved and what is numerical (task 1)

**The operator.** CM eq. (1) is W_λ = −∂_x(λ² − x²)∂_x + (2πλx)², on L²(R) (Slepian's operator with c = 2πλ²). CCM 2310.18423 (5) gives it in Hardy-Titchmarsh form, V W_λ V* = −s² + 2πλ²(4N + 1) − ¼. Here s is the scaling (Mellin) variable and N is the grading by orthogonal polynomials of dm = |Γ(¼ + is/2)|² ds. This form is the conceptual reason the UV spectrum looks like "−(scaling)²".

**PROVED in CM (2112.05500):**
- Lemma 2.1: deficiency indices (4, 4).
- **Thm 2.6:** (i) W_sa (boundary conditions (16)-(18)) is self-adjoint and commutes with the Fourier transform F_R. (ii) It commutes with P_λ and P̂_λ. **(iii) It is the ONLY self-adjoint extension of W_min commuting with P_λ and P̂_λ.** (iv) Its spectrum is discrete and unbounded on both sides.
- Cor 3.2: eigenvectors for negative eigenvalues lie in the Sonin space. The paper explicitly does NOT claim that all of W_sa restricted to Sonin is negative ("could be only finitely many exceptions").

**Semiclassical, not a rigorous Weyl law as written:**
- Prop 4.2 is stated as "the semiclassical approximation" to the count: σ(E, λ) = (E/2π)(log(E/2π) − 1 + log 4 − 2 log λ) + λ² + o(1).
- Thm 6.1 (the √2·Dirac operator D at λ = √2 has N(E) ~ (E/2π)(log(E/2π) − 1) + O(1)) is proved by citing Prop 4.2. So the O(1) remainder rests on the semiclassical step. That is my reading of the text, not a known gap.

**Numerical observations only:** Figs 2-4 compare √2·D with γ_n for n ≤ 30, 60, 100. CCM's "IR" spectral realisation of low-lying zeros (via 2106.01715's ζ-cycles) is a separate mechanism:
- ζ-cycles Thm 1.1 is PROVED: the spectrum of scaling on (Σ_μ E(S₀))^⊥ consists of zeros on the line.
- Its sharp numerical coincidences use the prime-dependent map E, not W_sa.

**Is the extension canonical? Yes for fixed λ (PROVED, CM Thm 2.6(iii)), but at the wrong place and with a free parameter.**
- (a) The singular points the extension has to cross are the turning points x = ±λ in position space. The boundary condition there is (λ² − x²)ξ′ → 0 (the regular, non-log solution, LCNO). At ±∞ (LCO) the condition sin(2πλx)/x versus cos(2πλx)/x is fixed by Fourier invariance (CM (14)-(18)). Nothing here is an extension across u = 1 in the multiplicative scaling variable. The scaling group appears only through −S².
- (b) **The δ-coefficient becomes λ (COMPUTED, plus elementary algebra on CM (23)).** In the even sector with T = 2√(−μ), the count is N(T) = (T/2π)(log(T/2π) − 1 + log(2/λ²)) + O(1).
  - The T log T coefficient fixes the scale T = 2E. The coefficient of the linear term is log(2/λ²).
  - A δ-mass c at u = 1 adds c to Φ(t) = Re ψ(¼ + it/2) − log π, and so adds cT/2π to N(T). Hence **the prolate family realises the δ-mass as c = log(2/λ²)**. ζ's own value is c = 0, i.e. λ² = 2 (CM's choice). Using both parities with T = 4E gives λ = 1 instead (CM's "two values λ = 1, √2"; COMPUTED: both reproduce ζ's Gram sequence, §2).
  - Gate 11's Lévy-versus-character gap π/2 + 2 log 2 = 2.9571 therefore corresponds to rescaling λ² by e^{2.9571} = 19.24.
  - Since (P_λ, P̂_λ) is unitarily equivalent to (P_{aλ}, P̂_{λ/a}) under dilation, the only invariant is the time-bandwidth product λ², the cutoff Λ of Connes's trace formula. Its 2h(1) log Λ term is exactly where the δ ambiguity lives. CONJECTURED identification: log(2/λ²) is the finite part of log Λ that gate 11 found to be scheme-dependent.
  - So W_sa does not pin the δ coefficient. It replaces the choice of scheme with the choice of cutoff, and the value that matches ζ is a fit.
- **Corroboration at conductor q (COMPUTED):** λ² = 2/q reproduces the (T/2π) log q term. At q = 5, with θ₅(T) = arg Γ(¾ + iT/2) + (T/2) log(5/π), D(T) converges with fit D_∞ = 0.12497 + 0.933 log T/T − 0.381/T (max residual 3e−6). So λ is a conductor knob, and a single smooth parameter covers ζ, DH and every L-function.

## 2. Numerics (task 2)

**Method.** On (λ, ∞) solve ((x² − λ²)u′)′ + ((2πλx)² − μ)u = 0 (recursion checked against CM's U₁).
- Start from the regular Frobenius solution at x = λ.
- Integrate with unscaled Prüfer, then scaled Prüfer, out to X = 250. Add a WKB tail with a second-order averaging correction; the asymptotic phase Θ(μ) is then converged to about 1e−6 (X = 100/250/600 agree).
- Even eigenvalues are Θ = nπ (u ~ sin(2πλx)/x); odd eigenvalues are Θ = (n + ½)π.
- Roots by spline plus Newton: median phase residual 5e−7, worst 7e−3 rad (about 0.002 spacing, negligible here).

**Validation (COMPUTED, `validate.log`).** The positive eigenvalues on the complement reproduce scipy's classical prolate χ_n(c = 2πλ²), one to one, for the first 8 in each parity at λ = 1 and λ = √2. For example, λ = 1 even gives 5.494093 / 26.834164 / 42.916036 against pro_cv 5.494094 / 26.834164 / 42.916034. This is CM's "replica", and it checks both boundary conditions.
- Θ(0) ∈ (0, π/2) for λ = 1 and √2. So every non-replica eigenvalue found is negative, consistent with W_sa|Sonin ≤ 0 with no exceptions in the computed range (COMPUTED, not proved).

**Reproducing CM Figs 2-4 (COMPUTED, `fig_prolate_vs_zeta.png`).** At λ = √2 (even), the first 12 values of E_n = 2√(−μ_n) are 12.55, 19.42, 24.70, 29.26, 33.37, 37.18, 40.77, 44.18, 47.45, 50.60, 53.65, 56.62. The zeros are γ_n = 14.13, 21.02, 25.01, 30.42, 32.94, 37.59, 40.92, 43.33, 48.01, 49.77, 52.97, 56.45. Counts below T:

| T | #E_n < T | #γ_n < T |
|---|---|---|
| 50 | 9 | 10 |
| 100 | 29 | 29 |
| 150 | 52 | 52 |
| 200 | 79 | 79 |

The visual match of CM's figures is reproduced.

**Phase offset (COMPUTED).** D(T) = Θ_√2(−(T/2)²)/π − θ_RS(T)/π takes these values:

| T | 20 | 50 | 100 | 200 | 300 | 400 |
|---|---|---|---|---|---|---|
| D(T) | 1.723 | 1.384 | 1.061 | 0.807 | 0.697 | 0.635 |

It is smooth, and fits D_∞ + A log T/T + B/T with D_∞ ≈ 0.37 (fit-dependent; residual 7e−4). The CM O(1) term converges slowly at λ = √2.

**IR and G4 (COMPUTED, `ir_band.log`).**
- θ_RS decreases on the archimedean band |T| < 6.2898 (its minimum, −1.1239π, is at 6.28984, where Φ = 0). Θ is monotone in μ (Sturm), so it cannot follow the dip. D grows from 0.24 at T = 0 to 1.56 at the band edge.
- Across μ = 0 (T² = −4μ changes sign), Θ continues analytically and canonically into the positive spectrum. That continuation is λ-dependent: χ_{2n} − (2n + ½)² → c²/2 = 2π²λ⁴ (19.50 at λ = 1, 78.83 at λ = √2, n = 40). It does not land on the Γ_R poles.
- So the prolate's canonical continuation through t = 0 is a continuation of a λ-tuned smooth phase, not of the Γ_R phase. **G4 band: NOT reproduced.**

## 3. Guards (task 3)

Metric: unfold by the target's own θ. Remove the same 4-parameter smooth trend (1, T^{−1/2}, 1/T, log T/T) from every comparison. Report the detrended rms in units of the mean spacing (`analysis_part2.log`).

| comparison | detrended rms | max |
|---|---|---|
| prolate(√2, even) vs Gram(ζ) | **0.00003** | 0.0002 |
| prolate(√2, odd) vs Gram(ζ) | 0.0004 | 0.003 |
| prolate(λ=1, even+odd) vs Gram(ζ) | 0.0002 | 0.003 |
| prolate(√2) vs ζ zeros | 0.2309 | 0.510 |
| Gram(ζ) vs ζ zeros | 0.2369 | 0.644 |
| prolate(√(2/5)) vs Gram(θ₅) | 0.00000 | 0.00004 |
| prolate(√(2/5)) vs DH zeros (8 off-line ordinates included) | **0.2032** | 0.614 |
| Gram(θ₅) vs DH zeros | 0.2031 | 0.614 |
| prolate(√(2/5)) vs L(s, χ₅ odd quartic) zeros | 0.2370 | 0.616 |
| Gram(θ₅) vs L(χ₅) zeros | 0.2369 | 0.615 |
| prolate(√2, ζ-tuned) vs DH zeros (raw) | mean drift +41 spacings | |

Correlation of the detrended (prolate − zero) and (Gram − zero) residuals over 204 ζ zeros: **0.999956**.

- **G2 (positions): FAILS.** The prolate spectrum is a smooth quantisation condition Θ(μ) = nπ, with Θ analytic in μ. Its agreement with the zeros is the Gram-point agreement, and the residual is S(T).
- **G3 (DH): FAILS.** At matched conductor the operator fits DH as well as it fits L(s, χ₅), and slightly "better" than ζ, in the same units (0.203 against 0.231, i.e. the Gram-to-zero spread of each function). The 8 off-line DH ordinates are invisible. W_sa is purely archimedean plus a cutoff, and its match is Riemann-von Mangoldt smooth counting. That is the gate-10 lesson: a restatement of the archimedean density.
- **G5 (twist): FAILS.** L(s, χ₅) (Γ_R(s + 1), q = 5) and DH share θ₅ and get the identical prolate sequence. Characters of the same conductor and parity are not distinguished. Different conductors are reached only by retuning λ.
- **G1:** not applicable as a collapse test. Nothing derived pairs with primes; the Sonin restriction is a compression, and HODGE-1's ‖P_S θ(2) P_S‖ = 1 (Riemann session, cited, not rechecked) says the Sonin route does not even see p = 2.

## 4. Verdict (task 4)

(i) **Canonical extension across u = 1: NO.**
- W_sa is the unique extension commuting with P_λ and P̂_λ (PROVED, CM 2.6(iii)). That uniqueness is across x = ±λ for fixed λ.
- The u = 1 δ-coefficient re-enters as the free cutoff λ, through log(2/λ²) in the linear counting term (COMPUTED). CM's λ = √2 (or λ = 1 with both parities) is the fit that reproduces ζ's density.
- No Fourier or self-adjointness argument fixes λ, because W_λ commutes with F for every λ.

(ii) **Sign: archimedean only.**
- W_sa|Sonin ≤ 0 holds numerically (no exceptions found in range; not claimed by CM).
- CC's archimedean Weil positivity on Sonin is PROVED and kernel-checked (anchor above). Both are Γ_R statements, identical for DH (gate-10 T3).

(iii) **Sensitivity to positions: NO.** The spectrum is Gram points to 3e−5 after a smooth trend is removed, and fits DH and L(χ₅) as well as ζ.

**Sharpest remaining gap.** CM attach no rigidity to λ. A canonical extension would need a principle fixing the cutoff Λ = λ² (equivalently the δ-mass), plus a positions-sensitive term that a single-place Sturm-Liouville operator cannot have, since its spectrum is a smooth quantisation. In CCM's own programme that term must come from the semilocal prolate operator (still unconstructed: CCM promise "a second candidate" via the Weil representation of SL₂(A_S)). The test it must pass is the one above: the detrended residual against ζ's zeros must fall below the Gram-to-zero spread (0.237), and must not do so for DH at matched λ. Nothing here is progress on RH.

# Gate 1, experiment 3: interpolation-basis positivity (2026-10-12)

`conjecture1_proved = False`. Labels: **[cited]** = stated in the cited paper and read there; **[numerical]** = numerical, not proved; **[derived]** = a short derivation from cited statements, checked numerically where marked.

## Verdict: NO STRUCTURE

- **Radchenko-Viazovska (RV) basis.** In a dilated RV basis the restricted Weil form becomes *exactly diagonal*, and that is the one non-trivial structure this experiment found. The diagonal entries are not sign-definite, though, for zeta or for Davenport-Heilbronn (DH), at any dilation tested (19 values, covering 0.21 ≤ L ≤ 2.86). The negative entries follow a mechanical pattern that does not depend on the arithmetic: strict sign alternation in n below (γ₁/c)². Zeta and DH cannot be told apart. **[numerical]**
- **Bondarenko-Radchenko-Seip (BRS) basis.** In BRS coordinates the Weil form is the zero sum Σ_ρ h(γ_ρ), so it is diagonal by construction. Positivity there *is* RH: the coordinates |ĝ(γ)|² are ≥ 0 exactly when γ is real. **[derived from cited BRS §4.4]** Numerically, DH's off-line block is indefinite and larger than DH's λ_min for L ≥ 1. DH stays positive below L ≈ 1.86 because the on-line Gram part covers the block's negative directions. Nothing in these coordinates separates ζ from DH at low L. **[numerical]**
- **Not INFEASIBLE.** The RV basis was computed to 1e-15 for n ≤ 60, and the diagonal identity was checked end to end. The BRS basis functions themselves were not computed. They are not needed, because BRS give the Weil functional in their basis in closed form.

## 1. Literature (Step 1)

**(a) Radchenko-Viazovska**, *Fourier interpolation on the real line*, Publ. IHES 129 (2019), arXiv:1701.00265. **[cited]**
- **The formula.** Every even Schwartz f satisfies f(x) = Σ_{n≥0} a_n(x) f(√n) + Σ_{n≥0} â_n(x) f̂(√n), with absolute convergence. The convention is f̂(ξ) = ∫f(x)e^{−2πixξ}dx.
- **Interpolation properties.** a_n(√m) = δ_{nm} and â_n(√m) = 0 for m ≥ 1. At zero, a_0(0) = â_0(0) = 1/2 and a_{m²}(0) = −â_{m²}(0) = −1; all other values vanish. So at x = 0 the formula is Poisson summation.
- **Non-redundancy.** The sampling map is an isomorphism onto the kernel of a single functional, L = Σ x_{n²} − Σ y_{n²} (their Thm 2).
- **Construction.** Set b_n^± = ½∫_{−1}^{1} g_n^±(z) e^{iπx²z} dz over the semicircle; then a_n = (b_n^+ + b_n^−)/2 and â_n = (b_n^+ − b_n^−)/2.
- **The modular forms.** g_n^± are weakly holomorphic modular forms of **weight 3/2 for the theta group Γ_θ**: g_n^+ = θ³P_n^+(1/J) and g_n^− = θ³(1−2λ)P_n^−(1/J). Here J = λ(1−λ)/16 is the Hauptmodul and P_n^± are monic integer polynomials (Faber polynomials of 1/J).
- **Notation trap.** RV's "θ3" is θ *cubed*, not Jacobi's θ₃. Only θ³ reproduces their polynomials (J⁻¹−30, …). **[numerical]**

**(b) Bondarenko-Radchenko-Seip**, *Fourier interpolation with zeros of zeta and L-functions*, arXiv:2005.02996 (id confirmed), Constr. Approx. 57 (2023) 405-461. **[cited]**
- **Statement (Thm 1.1).** The result is *unconditional*: no RH and no simplicity of zeros is assumed. It covers even f analytic in |Im z| < 1/2 + ε with ∫|f(x+iy)|(1+|x|)dx bounded. Then f(z) = Σ_{n≥1} f̂(log n/4π) U_n(z) + lim_k Σ_{0<γ≤T_k} Σ_{j<m(ρ)} f^{(j)}((ρ−½)/i) V_{ρ,j}(z).
- **The nodes.** They are the (possibly complex) points (ρ−½)/i and the frequencies log n/(4π) over **all** n ≥ 1. These frequencies are *half* the explicit-formula frequencies log n/(2π): prime powers m appear as n = m². The formula breaks if any single node is removed.
- **Construction.** The kernel is H(w,s) = (ζ(s)/ζ(w))·D(w,s), where D(w,s) = Σ β_n(s)n^{−w/2} comes from Mellin transforms of weight-1/2 modular integrals for Γ_θ (Knopp's Eichler-cohomology setup). The kernel satisfies H(1−w,s) = −H(w,s) and H(w,1−s) = H(w,s). The same mechanism gives bases for the zeros of L-functions with a Γ_R gamma factor (§5).
- **Relation to Weil (§4.4).** BRS read the Riemann-Weil formula as one linear functional W, the arch-plus-poles side, written in their basis. They find W U_n = Λ(m)/(π√m) when n = m² and 0 otherwise, and W V_{ρ,0} = 2. They call it "interesting to know" whether these can be obtained without the explicit formula. They prove **nothing about positivity**.

**(c) Follow-ups, 2020-2026.** No paper I found links Fourier interpolation or modular magic functions to a *proof* of Weil positivity. **[cited, search-limited]**
- **Crystalline measures.** Kurasov-Sarnak arXiv:2004.05678 (stable polynomials); Olevskii-Ulanovskii, C. R. Math. 358 (2020) (unit masses); Gonçalves arXiv:2312.11185 (classification via de Branges spaces); Vedana arXiv:2608.10121 (Fourier side off the real line, the DH setting); Mazáč-Richard-Strungaru arXiv:2605.23884.
- **Weil positivity.** Connes-Consani arXiv:2006.13771 (archimedean place, prolate functions, Toeplitz theory); Connes-Consani-Moscovici arXiv:2310.18423; Suzuki arXiv:2206.03682 and 2209.04658 (Krein screw functions, RH equivalents); Zhu arXiv:2608.24827 (certified λ_min ≥ 8.9e-18 on [−0.8, 0.8]).
- **Fourier optimisation.** Carneiro-Milinovich-Soundararajan arXiv:1708.04122 run Cohn-Elkies-style optimisation *inside* the explicit formula, to get consequences of RH, not RH itself.

## 2. Method (Step 2)

**The RV diagonal identity.** **[derived; numerically verified]**
- **Setup.** Take g supported in [−L, L], h = |ĝ|², F = g∗g̃ supported in [−2L, 2L], and H(x) = h(cx).
- **Why it is diagonal.** Ĥ(√n) = (2π/c)F(2π√n/c). This vanishes for every n ≥ 1 when **c ≤ π/L**. So RV gives h(r) = Σ_n a_n(r/c) h(c√n) + a_0(r/c)Ĥ(0).
- **The Weil form.** Apply Q(h) = Σ_ρ h(γ_ρ), which equals arch + poles − primes. Then

  Q(g) = Σ_{n≥0} D_n(c) |ĝ(c√n)|² + D_0(c) Ĥ(0), where D_n(c) := Q[a_n(·/c)].

  This is **diagonal** in non-negative coordinates.
- **Gauge freedom.** Poisson summation, h(0) + 2Σ_m h(cm) = Ĥ(0), lets the square-index entries shift by one parameter.
- **What would count as a certificate.** If all D_n(c) ≥ 0 after the gauge shift, Weil positivity would follow on every window L ≤ π/c at once, with nodes c√n in closed form.
- **Validity.** a_n(·/c) is admissible for the explicit formula when c > 1, since |a_n(x+iy)| ≲ e^{−π|x|(1−2|y|)} by a saddle-point estimate.

**Computation.** **[numerical]**
- **Code.** `interp/rv_basis.py` computes P_n^± exactly and g_n with arb modular theta functions at 12n+200 bits. Quadrature nodes must also be arb: float64 nodes cap accuracy at 1e-16·e^{πn}, since |g_n(i)| ~ e^{πn}.
- **Validation.**

| Check | Result |
|---|---|
| a_n(√m) = δ_{nm} for n ≤ 60 | error < 8e-15 |
| a_n(0) and â_n(0) | match RV (1.5) exactly |
| Gaussian reconstruction | error 4e-14 |
| Node doubling (2400 to 4800) | changes values by 1.4e-23 |
| Explicit-formula normalisation, Gaussian test | zero sum matches arch + poles − primes to 2e-18 |

- **Zero sources.** Zeta zeros come from arb. DH uses the gate-0 list (146 on-line zeros below 230, 4 off-line quadruples). Points with γ/c > √60 + 8, where |a_n| < 1e-20, are dropped.
- **End-to-end check.** On g = (1−u²/L²)⁸, Q(g) computed directly from zeros equals the RV diagonal sum. This is the real test of the whole D_n pipeline. **[numerical]**

| L | c | ζ rel. diff | DH rel. diff |
|---|---|---|---|
| 0.30 | 10 | 3.5e-10 | 8.6e-11 |
| 0.50 | 5 | 3.3e-8 | 1.7e-9 |
| 0.50 | 6 | 2.2e-9 | 1.5e-10 |
| 0.75 | 4 | 1.3e-7 | 1.8e-10 |
| 1.00 | 3 | 3.7e-5 | 1.5e-10 |

The residuals come from truncating at n ≤ 60.

## 3. Results

**3.1 RV diagonal, N = 60, 19 dilations c ∈ [1.1, 15].** **[numerical]**

| c | windows certified if D ≥ 0 | (γ₁/c)² | first D_n < 0, ζ | first D_n < 0, DH | best gauge margin ζ / DH | neg/pos mass ζ / DH |
|---|---|---|---|---|---|---|
| 1.20 | L ≤ 2.62 | 139 | 1,3,5,7,… | 1,3,5,7,… | −2.2e-11 / −0.65 | 0.70 / 0.33 |
| 1.69 | L ≤ 1.86 | 70 | 0,2,4,… | 0,2,4,… | −8.9e-4 / −0.61 | 1.45 / 0.47 |
| 2.00 | L ≤ 1.57 | 50 | 0,2,4,… | 1,3,5,8,… | −0.13 / −1.28 | 0.17 / 0.63 |
| 3.00 | L ≤ 1.05 | 22 | 1,3,5,… | 1,4,6,11,… | −0.47 / −2.30 | 0.52 / 0.48 |
| 5.00 | L ≤ 0.63 | 8.0 | 0,2,4,6,9,… | 0,5,7,10,… | −1.02 / −1.74 | 0.46 / 0.34 |
| 6.28 | L ≤ 0.50 | 5.1 | 0,2,4,7,… | 5,7,11,… | −1.92 / −3.09 | 0.37 / 0.43 |
| 10.47 | L ≤ 0.30 | 1.8 | 0,3,7,11,… | 6,8,13,… | −2.37 / −4.44 | 0.24 / 0.28 |
| 15.0 | L ≤ 0.21 | 0.9 | 18,20,25,… | 17,20,24,… | −3.53 / −2.19 | 0.20 / 0.07 |

The full sweep is in `interp/logs/rv_weil_N60.log`.

- **Every c fails for both functions.** At least one non-square n has D_n < 0. Gauge shifts touch only squares, so they cannot repair this.
- **Mechanism.** For n < (γ₁/c)² the zeta entries alternate strictly in sign, (−1)^n times a smooth envelope. This holds at every c tested where (γ₁/c)² > 3. The cause is a property of the basis: a_n(x) alternates in n for x > √n (`logs`; e.g. x = 7.07, n ≤ 40). My heuristic reason, not proved, is the cusp singularity of the generating function Σ a_n(x)e^{iπnτ} at τ = 1. Any positive measure supported away from small x therefore produces sign-alternating D_n. *A diagonal RV certificate fails for every positive spectral measure, not just for ζ.*
- **Magnitudes.** Tail-regime entries are tiny (1e-14 to 1e-4 for c ≤ 2); bulk entries are O(1) with irregular signs.
- **ζ versus DH.** No statistic separates them. The negative-to-positive mass ratio ranges over 0.17-1.45 for ζ and 0.07-0.83 for DH, with no consistent ordering. The off-line DH zeros enter D_n at n ≈ (85.7/c)²: below 1e-60 for c ≤ 2 and O(5) at c ≥ 12. The DH failure at L ≈ 1.86 needs c ≤ 1.69, which puts the off-line zero at n ≈ 2570. No sign pattern at computable n reflects it.

**3.2 BRS coordinates: DH off-line block.** Gate-0 float64 engine, Legendre N = 24. The normalisation was checked: the engine gives 8.80e-2 against a zero sum of 8.67e-2 with 3000 zeros, and the gap matches the 1/γ² tail. **[numerical]**

| L | λ_min DH | λ_min(DH − B_off) | λ_min B_off | B_off on DH minimiser |
|---|---|---|---|---|
| 0.50 | 2.99e-1 | 2.99e-1 | −4.6e-4 | +6.7e-4 |
| 1.00 | 3.54e-5 | 3.54e-5 | −2.4e-3 | +6.9e-8 |
| 1.25 | 2.03e-9 | 2.02e-9 | −3.0e-3 | +1.1e-11 |
| 1.50 | 1.05e-12 | 1.03e-12 | −4.5e-4 | +1.5e-14 |

- **What the table shows.** The off-line block is indefinite, and from L ≥ 1 its negative eigenvalue exceeds DH's λ_min by orders of magnitude. So DH's low-L positivity is not a positive diagonal dominating a small indefinite part. The on-line Gram part covers the block's negative directions.
- **For ζ.** The BRS-coordinate certificate is the Gram factor W = A*A with A_kj = ĝ_j(γ_k). It exists because the γ_k are real, so it is RH restated.

## 4. Assessment: is a Viazovska-type "magic function" for Weil positivity plausible?

The analogy breaks at a nameable point. In Cohn-Elkies/Viazovska the closed-form nodes √(2n) *are* the support of the extremal object (the E₈ theta series), so signs at known nodes become a certificate. **[cited background]** For Weil positivity the extremal object is the zero measure Σδ_γ itself. With closed-form nodes (RV), the Weil distribution on the window becomes a *signed* measure on c√n, never positive for any c. With zero nodes (BRS), it is PSD only because the nodes are real, which is RH. **[numerical / derived]**

In Krein's language, positivity on [−L, L] means some *positive* measure μ_L has Fourier transform equal to the Weil distribution on (−2L, 2L). A magic function would be a closed-form μ_L, uniform in L, that fails for DH beyond L ≈ 1.86. The RV identity is such a family of extensions, on {c√n} plus a Lebesgue part, and it misses the positive cone for a reason that is blind to arithmetic (§3.1). **[numerical]**

Two cheap doors remain. Periodic extensions on the lattice (2π/P)ℤ form a genuine Cohn-Elkies-type linear programme, which I did not test; its optimum is bounded by λ_min(L) ~ e^{−70L²}, so any such certificate is super-exponentially thin. BRS's own question also stands: can Q(U_n) = 0 and Q(V_ρ) = 2 be seen without the explicit formula?

My estimate is that a Viazovska-type certificate is **implausible in the interpolation-basis form of critical-view §4**. Neither natural basis carries a ζ-specific sign structure, and the closed-form basis fails before arithmetic enters. This is a judgement, not a theorem.

## Files

Code, data and logs are in `gate1/interp/`: `rv_basis.py`, `rv_weil.py`, the `t_*.py` validators, `brs_offline.py`, `out/rv_weil_N60_q4800.json`, `logs/`, and `lit/` (both papers). Reproduce with `rv_weil.py 60 2400 <c-list>`, `t_identity.py` and `brs_offline.py` under `[local engine dir]/venv/bin/python`, about 6 minutes, BLAS pinned to 1 thread. No Lean was run and no repository was modified.

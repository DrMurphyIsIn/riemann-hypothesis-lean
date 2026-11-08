# DQ-1 / R4: non-translation-invariant positivity through the archimedean place (memo, 2026-10-31)

Agent R4, same-session AI work, not reviewed. conjecture1_proved = False. Nothing in this memo is progress on RH.

**Verdict in one paragraph.** The direction is dead, on paper, for a structural reason. Every archimedean positivity in the literature
falls into one of three groups, and each group fails a named line of the FILTER.
- **Archimedean only** (Connes–Consani's Sonin trace, Yoshida, the prolate operator, and every asymptotic Jensen or heat-flow
  theorem): DH has the same Γ-factor, so all of these hold for DH as well. They fail F6 (KT4, KT5, KT30).
- **Archimedean plus a finite set of primes** (the semilocal trace formula, CCM, CvS, Suzuki's real-rooted W(a,θ;z)): the sign
  appears only when the window covers every prime that matters, and then it is Weil's own sign. Passing to the limit is RH. They
  fail F7 (KT1 collapse; SEMI-1 Thm 2.2; SEARCH-2 M2).
- **Reformulations of "H_t real-rooted"** (Laguerre–Pólya, Jensen, Hermite–Biehler/de Branges, Schoenberg's Pólya-frequency
  criterion): these are equivalences. Every part of them that can be proved unconditionally lives in the regime governed by the
  archimedean saddle, so it is DH-shared again (F6). What remains is RH itself (F7).

The paper's machinery cannot be the sign source either: by Lemma L0, strip contraction outputs Λ ≤ 0 only when its input is
D = 0, which is RH. I ran two cheap controls, Jensen polynomials and Schoenberg's Pólya-frequency tests. Davenport–Heilbronn,
which violates RH, passes every low-order test that ζ passes. Both falsifiers fired.

Labels used: CITED-READ (read at source this session, with page or section), FROM MEMORY (not load-bearing anywhere), PROVED
(elementary, argument given here), COMPUTED (script and output named; float, non-certified), HEURISTIC.

---

## 0. The paper's machinery, and why it cannot be the sign source

**Lemma L0 (PROVED, elementary).**
- The paper's theorem is: zeros of H_0 in |Im z| ≤ D ⇒ Λ ≤ D²/2. This is de Bruijn's strip contraction for a general class of
  even kernels (real-dirichlet-dbn-lean/paper/main.tex, abstract and §1.1; de Bruijn 1950 Thm 13 via FGMPS Thm 2.6).
- Its output never contradicts Λ ≥ 0 (Rodgers–Tao for ζ; Dobner for the χ family, both cited in main.tex §1.1–1.2).
- So the conclusion "Λ ≤ 0" comes out of it if and only if the input is D = 0, which is RH (GRH for χ).
- The theorem uses only the decay and evenness of the kernel. Davenport–Heilbronn has a real even kernel of the same class (its
  completed function satisfies Λ(s) = Λ(1−s); COMPUTED, below), so DH contracts the same way.
- **Consequence.** Strip contraction is a post-processor. It transmits a zero-free region into a bound on Λ, and it adds no
  arithmetic. Any candidate that "combines with" it has to supply a strip D, or the height-resolved version of one (Polymath15
  Thm 1.2, §1.4 below). That makes the candidate a zero-free-region theorem, judged by the existing CORE lines, not by anything
  archimedean.

**The converse direction is false as a statement about zero location.** H_0 = z⁴ − 1 has y₀ = 1 but Λ = √3/6 (memory
feedback_dbn_converse_direction, PROVED there; also CORE (Reach) / KT72: "the de Bruijn–Newman constant gives no bound on β").
So "running strip contraction in reverse" can only mean the positivity form of "H_t ∈ LP for t ≥ Λ", which §2 tests.

---

## 1. Literature map

### 1.1 Connes–Consani and the prolate line
- **Connes–Consani, arXiv 2006.13771 (Selecta 2021).**
  - CITED-READ p.3, Thm 1, and p.48, Thm 6.11: W_∞(g∗g*) ≥ Tr(ϑ(g) S ϑ(g)*) − c|ĝ(0)|², for g supported in [2^{−1/2}, 2^{1/2}] with
    ĝ(−i/2) = 0, where c = 4γ/log 2 and γ ≈ 2.94355.
  - The support is below log 2, so no prime enters (p.2: "rational primes are not involved"). It is purely archimedean.
  - p.6: the key step is a finite-rank Toeplitz approximation, and the positivity comes from conditioning on a single eigenvector.
  - The abstract says "All the ingredients ... make sense in the general semi-local case", but nothing past log 2 is proved.
- **Connes, arXiv 2602.04022 (survey, Feb 2026).**
  - CITED-READ §4.1 p.21: Yoshida's archimedean positivity on (1/2, 2) "does not provide any conceptual reason ... that would have a
    chance to continue to hold when primes are involved".
  - §6.6 p.30, remaining steps: (1) simplicity and evenness of the smallest eigenvalue of QW_λ; (2) k_λ approximates θ_x.
  - §7.2 Thm 7.1 is the Sonin positivity above. §7.5 Thm 7.3 is the heat expansion of Tr exp(−tD²), stated "assuming RH".
  - §7.6: the prolate operator restricted to Sonin space has a negative spectrum with the ultraviolet behaviour of the zeros
    (CM 2022, PNAS).
- **Connes–Consani, arXiv 2606.06604 (Jun 2026).** CITED-READ abstract and pp.1–4: the absolute F₁-curve, Fargues–Fontaine points,
  and the Tate curve E_p = C_p × X̃_∞. It contains no positivity statement. Not relevant to a sign.
- **CCM 2310.18423 and 2511.22755; CvS 2511.23257.** Read at source by HODGE-1 A (hodge1/A/literature_map.md §1–2) and SEMI-1.
  - Positivity is a hypothesis in CvS Thm 6.1, not a conclusion.
  - The semilocal prolate operator is limit-circle in each block and needs a free boundary parameter (semilocal.md §5, COMPUTED).
- **On record already:** KT4 and KT8 killed "the prolate operator" (obstruction paper §sec:missing).

### 1.2 Suzuki (screw function, de Branges) — the newest relevant work
- **Suzuki, arXiv 2606.09096 v3 (Sep 2026).** CITED-READ.
  - p.4: the screw function g is a Krein–Langer screw function ⇔ RH (citing his Thm 1.2 of [13]).
  - p.5, Thm 1.4: for small a, λ_a > 0 and the lowest eigenvalue is simple with an even eigenfunction, unconditionally. This
    settles CCM's missing step (1), but only for small a.
  - p.6, Thm 1.5: for every a and every λ < λ_a, W(a,θ;z) is entire and **all its zeros are real, unconditionally**. Its proof
    "does not require detailed information on the arithmetic terms ... only that the prime contribution ... involves only finitely
    many primes".
  - p.7, Cor 1.6: the limit formula (1.12) ⇒ RH. Suzuki's own assessment: "proving (1.12) will require λ = 0 for all sufficiently
    large a ... equivalent to RH ... Corollary 1.6 does not appear to provide a simple route".
- **Suzuki, arXiv 2610.32704 (Oct 2026).** CITED-READ.
  - p.1, Thm 1.1 (assumes RH): t_{a,n} ↘ γ_n.
  - p.6: E(z) = A(z) + iA′(z) satisfies the Hermite–Biehler inequality under RH (citing [8, Prop 3.1]), and H_W ≅ H(E), a de Branges
    space.
  - p.3: CCM's simplicity hypothesis is proved for small a (his [10, Thm 1.4]).

### 1.3 Burnol, Sonine and de Branges spaces
- **Burnol, math/0112254 (Forum Math. 2003).** CITED-READ.
  - §1.2 p.3: co-Poisson intertwining "is directly equivalent to the functional equation".
  - §6, Def 6.1 and p.34: K_λ, the even L² functions vanishing with their cosine transform on (0, λ), are de Branges (Sonine) spaces.
  - Thm 6.14 p.37: K_λ = W′_λ ⊥ Z_λ, and K_λ = Z_λ for λ ≥ 1.
  - p.4: "we do not provide anything beyond mentioning" the Krein string of ζ.
  - The only arithmetic input is the functional equation. DH has an FE of the same Γ-type, so this is DH-blind by construction
    (KT30).
- **HODGE-1 gate0** (on record): "The pure Sonin route is dead", meaning K − w₂Q₂ ≥ SoninTr fails everywhere (PROVED there).

### 1.4 The de Bruijn flow, Jensen polynomials and LP positivity (the "reverse contraction" literature)
- **Polymath15, arXiv 1904.12438.** CITED-READ.
  - Thm 1.2 p.2: Λ ≤ t₀ + y₀²/2 from three conditions: (i) RH-type zero-freeness to height X/2; (ii) H_{t₀} zero-free for x ≥ X;
    (iii) a barrier.
  - Thm 1.5(i) p.10: for x ≥ exp(C/t), every zero of H_t is real.
  - Prop 9.1 proof pp.57–58: that real-rootedness comes from Σ_{n≥2} b_n^t n^{−s*} = O(x^{−ct}), with Re s* ≥ (1+y)/2 +
    (t/4)log(x/4π) (eq. (21)). Only the n = 1 term dominates. **No Euler product is used** in the asymptotic step. The Euler
    product enters only as a numerical mollifier in the barrier (§8.1 p.38), at σ_eff > 1.
- **Griffin–Ono–Rolen–Zagier, arXiv 1902.07321 (PNAS 2019).** CITED-READ.
  - Thm 1 p.2: J^{d,n} is hyperbolic for n large. Thm 2: hyperbolic for d ≤ 8 and all n.
  - Thm 3 p.2 is a general theorem about sequences.
  - The proof of Thm 7 (p.7) uses only the first theta term: "the ratio f(t)/θ₀(t) = 1 + e^{−3πt} + ⋯ is 1 + O(n^{−K})".
- **Griffin–Ono–Rolen–Thorner–Tripp–Wagner, arXiv 1910.01227 (Adv. Math. 2022).** CITED-SECOND via Holland §12: n ≥ c·e^d
  (v3: c·e^{d/2}).
- **Holland, arXiv 2608.08682 (Aug 2026).** CITED-READ.
  - Thm 1.1 p.1: n³ log²(n+2) ≥ K d⁵ ⇒ J^{d,n} is hyperbolic.
  - p.2: "The analytic input is the complex form of the saddle estimate."
  - §12 p.24: "does not provide a converse route ... see Farmer".
- **Ono, arXiv 2610.38870 (28 Oct 2026).** CITED-READ.
  - Thm 1 p.2 and Thm 3: unshifted J_d has at least d − C√(d log d) distinct negative real zeros, for every number field.
  - p.3: the Euler product is used only "in a fixed half-plane of absolute convergence", Re s ≥ 4 (Lemma 13, p.11).
  - Remark 4 p.2: the result "does not rule out zeros of ζ_K(s) off the critical line ... does not yield a new zero-free region".
  - p.3: "The endpoint losses ... capture the true difficulty of RH."
  - Remark 18 p.15: the counted zeros lie in [−C₁d/(log d)², −c₁/log d].
- **Farmer, arXiv 2008.07206 (Adv. Math. 2022).** CITED-READ.
  - §2 p.3: Ki's cosine limit also holds for the extended Selberg class (Gunns–Hughes), "many examples that do not satisfy the
    analogue of the Riemann Hypothesis".
  - §4.2 p.8: Chasse's result is that RH to height T ⇒ J^{d,0} hyperbolic for d < T².
  - Table 4.1 p.9: X₁₀ (off-line zeros at ±10 ± i) keeps J^{d,0} hyperbolic up to d = 118.
  - §4.4 p.10: the de Bruijn–Newman operation is "even more efficient than differentiation at losing information".
- **Gröchenig, arXiv 2007.12889 (2020).** CITED-READ.
  - Thm 1 p.2 is Schoenberg's theorem: Λ is a PF function ⇔ its Laplace transform is 1/Ψ with Ψ ∈ LP.
  - Thm 4 p.4: RH ⇔ (1/2π)∫e^{−ixτ}/ξ(½+τ)dτ is a Pólya frequency function.
  - p.4: "It is therefore unlikely that much is gained." p.9: "has not yet been tested on the Riemann zeta function."
- **Michałowski, arXiv 2602.20313 v2 (Jul 2026).** CITED-READ.
  - Thm 1.1 p.1: the kernel K(u) = Φ(|u|) is not PF₅ (certified).
  - p.2: Φ(u) > 0 for u ≥ 0.
  - §5.3: Gaussian "healing" is exploratory and v1's claims are withdrawn.
  - This concerns the kernel Φ, which is a different object from Gröchenig's PF function.
- **Dobner, arXiv 2005.05142.** CITED-SECOND via Farmer p.10: Λ ≥ 0 on the extended Selberg class, a method that "does not require
  any information about the zeros".

### 1.5 Other 2026 items found (abstract only, unread, not used)
2601.12133 (spectra of the D_log operators), 2605.20224, 2607.02828, 2607.24830, 2609.04908, 2609.20367, 2609.32639 (Weyl law for
the Connes–Moscovici operator), 2609.37164, 2610.18214, 2610.12803 (Λ ≤ 0.13963 conditional on 7/8), 2609.14295 (Jensen–Pólya
partial converses). None claims a sign, judging by the abstracts as listed. **Not read; not used.**

### 1.6 Weil positivity with heat (Gaussian) regularisation
- No published route was found in which Gaussian smoothing produces a sign.
- **(HEURISTIC sketch, not load-bearing.)** Restricting Weil's form to test functions h = g ∗ G_t multiplies the contribution of a
  zero γ by e^{−tγ²}.
  - For an off-line zero γ₀ = a + ib this is e^{−t(a²−b²)}e^{−2itab}, which relatively *enhances* the off-line pair (by e^{tb²}).
  - The phase is absorbed by the free polynomial factor.
  - So positivity on the smoothed class should still be ⇔ RH. That is F7, not a weakening.
- The heat trace of Connes 2402.13082 assumes RH (CITED-READ via 2602.04022 §7.5, Thm 7.3).

---

## 2. Computations (COMPUTED, float at 50–160 digits, non-certified; scripts in dq1/R4/scripts/)

**Scripts:** r4_jensen.py and r4_schoenberg.py, with outputs r4_jensen.out and r4_schoenberg.out, copied to
dq1/R4/scripts/. Both are single-threaded mpmath. No
external code was run.

**DH object.**
- a(n) is periodic mod 5: (1, κ, −κ, −1, 0), with κ = (√(10−2√5) − 2)/(√5 − 1). This is as in bb_p4_check.py and search2 common.py.
- Completed function: Λ_DH(s) = (5/π)^{(s+1)/2} Γ((s+1)/2) f(s).
- Checks: the functional equation residual is 2.6e−161, and findroot returns the off-line zero 0.808517182457 + 85.6993484854i
  with |f| = 2e−160.

**Validation for ζ.** γ(10) = 1.632338049e−17, against GORZ's table value 1.6323380490e−17.

**(C-J) Jensen control.** J^{d,n}(X) = Σ C(d,j) γ(n+j) X^j, with γ(n) taken from Cauchy integrals of Λ(½ + w) on |w| = 60.
- ζ:
  - every J^{d,n} with 2 ≤ d ≤ 8 and n ≤ 50 − d is hyperbolic;
  - every unshifted J^{d,0} with d ≤ 50 is hyperbolic.
- DH: γ_DH(n) > 0 for all n ≤ 50. **Every J^{d,n}_DH with 2 ≤ d ≤ 8 and n ≤ 50 − d is hyperbolic, and every unshifted J^{d,0}_DH
  with d ≤ 50 is hyperbolic.** This holds although DH has the off-line zero 0.8085 + 85.70i.
  - Roots were found by mpmath polyroots at 160 digits; a non-real root would show a nonzero imaginary part. Run time 316 s.
  - This is consistent with Chasse/Farmer dispersal, which predicts that the off-line zero is first seen at d of order 10³–10⁴.
    That estimate is HEURISTIC, from Farmer's table: X₁₀ to X₆₀ need d ≈ 1.2|γ|².
- **Root location (ζ, d = 50).** √|dX| for the six smallest roots: 13.56, 19.55, 23.29, 27.23, 30.18, 33.26. The zeros are γ_k =
  14.13, 21.02, 25.01, 30.42, 32.94. So J_d(z/d) tracks F(z) only roughly at this d (the multiplier (d)_j/d^j ≈ e^{−j²/2d}). The
  largest root sits at √|dX| = 122, far beyond any zero J₅₀ resolves: the "meaningless zeros on a line" of Farmer §4.2.

**(C-S) Schoenberg / Pólya-frequency control.**
- Setup:
  - S(x) = (1/π)∫₀^∞ cos(xτ)/G(τ)dτ, where G(τ) is the completed function at ½ + τ.
  - The integral is done by the full-line trapezoid rule, step 1/25, on [0, 160]. The truncation scale is 2e−82 for ζ and 2e−135
    for DH.
  - G > 0 on every node for both ζ and DH.
- Results:

| test (necessary condition for PF_r) | ζ | DH (violates RH) |
|---|---|---|
| PF₁: S ≥ 0 on [0, 6] | yes (min 1.1e−34, at x = 6) | yes (min 4.9e−13) |
| PF₂: log-concavity, max second difference of log S on the grid | −2.6e−17 ≤ 0 | −4.8e−11 ≤ 0 |
| Toeplitz D₂ … D₆ (u₀ ∈ [0,1], h ∈ {0.05, 0.1, 0.2, 0.4}), minimum of the normalised value | all > 0 (D₅, D₆ minima 7e−38, 5e−49: at the 50-digit floor, unreliable) | all > 0 (D₆ min 3.9e−35, above the floor) |

- **Reading.** DH passes every low-order PF test that ζ passes.
- **HEURISTIC explanation.** DH's off-line pair enters S_DH only through the poles of 1/G at τ = ±0.3085 ± 85.70i. That is a term
  of size e^{−85.7|x|}, invisible beside e^{−γ₁|x|}. So the PF_∞ violation can show only at high order, the same dispersal as
  Chasse and Farmer found for Jensen polynomials.

---

## 3. Candidates (each: exact statement, relation to strip contraction, FILTER score, probability)

FILTER key: P = passes; F = fails (the failing line is named); n/a = not applicable.

### K1. Archimedean-weighted Jensen hyperbolicity along the heat flow ("reverse contraction as LP positivity")
**Statement.**
- Put M_n(t) = ∫₀^∞ e^{tu²}Φ(u)u^{2n}du, γ_t(n) = n!M_n(t)/(2n)!, and J_t^{d,n}(X) = Σ_j C(d,j)γ_t(n+j)X^j.
- Then Λ = inf{t : J_t^{d,n} is hyperbolic for all d, n}. This is PROVED from Pólya's Jensen criterion (Farmer §2, CITED-READ)
  plus de Bruijn's monotonicity.
- The heat flow acts on the coefficients by γ_t(n) = n!/(2n)! · Σ_k t^k M_{n+k}/k!, a positive combination of shifts. That is
  Farmer's "differentiation-like" operation (§4.4).
- **Candidate claim:** some region R ⊂ ℕ² on which hyperbolicity is provable (Holland's wedge, Ono's unshifted bulk, GORZ's large
  n) has a t-dependent boundary that sees ζ against DH.

**Relation to strip contraction.** It is the positivity form of "H_t ∈ LP for t ≥ Λ". It is the only honest meaning of "strip
contraction in reverse" (§0).

**FILTER.**
- F1 P: not an exponential polynomial; the coefficients are moments of the archimedean kernel.
- F2 n/a. F3 n/a: no FQ converse.
- F4 P: the heat is a moment shift, not a torus coupling.
- F5 n/a.
- **F6 F (DH):**
  - GORZ's verification uses only the first theta term (p.7). Holland's only analytic input is the saddle of M_z (Prop 4.1).
    Ono's only Euler-product use is the bound at Re s ≥ 4, which DH also satisfies by absolute convergence.
  - Every unconditional regime is therefore DH-shared.
  - COMPUTED: DH's Jensen polynomials are hyperbolic in every regime tested (d ≤ 8, n ≤ 42; unshifted d ≤ 50), exactly as ζ's
    are.
  - The complementary regime (small n, large d) carries the zeros only through dispersal: Chasse's d < T², Farmer's X₁₀
    hyperbolic to d = 118.
- **F7 F** in that complementary regime: it is RH.
- F8 n/a. F9: no sign beyond LP.

**HEURISTIC side-fact (new on the record, not load-bearing).**
- By Remark 18 of Ono, the zeros he counts sit at heights γ = √|dX| ∈ [√(c₁d/log d), √C₁·d/log d].
- The uncounted ones are of the order of N(√(c₁d/log d)) ≈ (√c₁/4π)√(d log d). That is the same order as Ono's error C√(d log d).
- So the error term is, to leading order, the count of genuine low zeros. This matches Ono's own sentence that the endpoint
  losses "capture the true difficulty of RH".

**Probability** that K1 yields anything RH-relevant: < 0.5%.

### K2 (top candidate). The Schoenberg dual of the de Bruijn flow
**Statement.**
- For t ∈ ℝ put S_t(x) := (1/π)∫₀^∞ cos(xτ) / H_t(iτ) dτ.
- H_t(iτ) = ∫₀^∞ e^{tu²}Φ(u)cosh(τu)du > 0, since Φ > 0 (Michałowski p.2, CITED-READ). So S_t is defined, real and even.
- **Claim (PROVED from Schoenberg's Thm 1, via Gröchenig Thms 1 and 3, CITED-READ pp.2–4):** Λ ≤ t ⇔ S_t is a Pólya frequency
  function.
  - H_t is real entire of order 1, with H_t(0) > 0 and H_t ≠ e^{as+b}.
  - LP membership of H_t (in the variable s, with zeros real) is equivalent to S_t being PF.
- **Why it is the most orthogonal candidate.**
  - It is literally strip contraction run in reverse as a positivity.
  - Its input is only real-axis values of ξ. There the archimedean Γ, the Euler product (σ > 1) and theta positivity are all
    unconditional, and there is no Bohr-torus oscillation at all.
  - By Gröchenig p.9, it had not been tested on ζ.
- **Candidate claim:** some finite order PF_k of S_t, at fixed t, is ζ-specific (fails for DH), and its threshold in t relates
  to Λ.

**Relation to strip contraction.** It is the exact dual statement for every t: a Pólya-frequency reformulation of "t ≥ Λ".

**FILTER.**
- F1 P: real-axis data, no frequencies log n.
- F2, F3 n/a.
- F4 P: heat enters as a kernel multiplier, not a torus coupling.
- F5: the real-axis positivity of ξ comes from theta positivity, which is DH-shared (SEARCH-2 gate: "Strip PD statements that hold
  ... are theta positivity. DH and EPQ2 pass them").
- **F6 F (DH), COMPUTED at t = 0:** DH, which violates RH, passes PF₁, PF₂ (log-concavity) and the Toeplitz tests of orders 3–6
  on the grid (§2, C-S).
- **F7 F** at PF_∞: it is RH.
- F8 n/a. F9: no sign.

**Probability** that some PF_k with k = O(1) separates ζ from DH: ≈ 1%. (HEURISTIC: DH's off-line pair contributes
e^{−85.7|x|}.) Probability of RH relevance: ≈ 0.

### K3. Hermite–Biehler / de Branges positivity along the flow
**Statement.**
- Let E_t := H_t + iH_t′ in the variable z, oriented as in Suzuki 2610.32704 p.6.
- Claim (PROVED, elementary):
  - if H_t is LP of genus ≤ 1, then E_t is Hermite–Biehler (log-derivative sign);
  - conversely, if E_t is HB, then H_t = (E_t + E_t^#)/2 has only real zeros.
  - So Λ = inf{t : E_t is HB}.
- At t = 0 this is the de Branges space H(E) of Suzuki 2610.32704 (p.6, CITED-READ), and Lagarias's HB statement (FROM MEMORY,
  not used).
- Candidate: a de Branges or Sonine structure (Burnol's K_λ) that forces HB from the archimedean side.

**Relation to strip contraction.** As a reformulation it is equivalent to "t ≥ Λ". The HB property for |Re z| ≥ exp(C/t) follows
from Polymath15 Thm 1.5, which uses only n = 1 dominance.

**FILTER.**
- F1 P: the archimedean phase is inside M_t.
- F4 F: the large-height part is Polymath15's architecture, which is LY-1 item 4 (heat as Curie–Weiss, "no feature at Λ").
- **F6 F:** the large-height HB part is DH-shared (no Euler product in Prop 9.1).
- **F7 F:** HB everywhere ⇔ RH.
- Burnol's Sonine spaces use only the FE (§1.3). That is KT30: "DH and L(s,χ₅) have identical Γ-factors".

**Probability:** < 0.5%.

### K4. Archimedean Sonin positivity carried into the window by strip contraction
**Statement.** CC Thm 1 / Thm 6.11 (CITED-READ). Extend W_∞(g∗g*) ≥ Tr(ϑ(g)Sϑ(g)*) − c|ĝ(0)|² past support log 2, and use the
result as an input to Λ-bounds.

**Relation to strip contraction.** None. Window positivity does not produce a strip D (L0). The two meet only through Weil's
criterion, which needs every window, and that is RH.

**FILTER.**
- F1 P.
- **F6 F**, through KT4 and KT5: the prime terms must cancel ≈ 2Lr₀/π archimedean negative directions. "Burnol's operator alone"
  and "the archimedean end" are killed by name in the obstruction paper §sec:missing.
- HODGE-1: the Sonin route is dead past L = 0.39 (PROVED/COMPUTED there).
- **F7 F** for all windows.

**Probability:** ≈ 0. Not new.

### K5. Unconditionally real-rooted finite-place approximants, plus de Bruijn and Hurwitz
**Statement.**
- Suzuki 2606.09096 Thm 1.5 (CITED-READ p.6): for every a > 0 and λ < λ_a, W(a,θ;z) is entire of exponential type ≤ a, and all its
  zeros are real. It is built from the archimedean place and the prime powers p^m ≤ e^{2a}.
- So every W(a,θ;·) is real-rooted, and Λ(W) ≤ 0 trivially.
- Candidate: control the a → ∞ limit by the de Bruijn flow; Hurwitz then gives RH.

**FILTER.**
- F1 P.
- **F6 F (PROVED, sketch):** Suzuki's proof uses only that the arithmetic part of Q_W^a is a finite sum (p.6). DH's explicit
  formula restricted to [−a, a] is also a finite sum over n ≤ e^{2a}, with its coefficients b(n). So the construction, and its
  unconditional real-rootedness, go through for DH verbatim. The reality never fails on the fake.
- **F7 F:** the limit needs λ = 0 for all large a, which is RH. This is Suzuki's own statement (p.7) and SEARCH-2 M2 ("LP limits:
  the limit step is RH").

**Probability:** ≈ 0 as an RH route. A modest standalone question remains: does DH's W(a,π,λ_a;·) converge to anything, and where
does it break?

---

## 4. Top candidate and its cheapest falsifier

- **Top:** K2, the Schoenberg dual of the de Bruijn flow. It is "least dead" in the sense of most orthogonal and least tested. It
  is not promising.
- **Cheapest falsifier:** run the low-order Pólya-frequency tests on Davenport–Heilbronn at t = 0.
- **Status: run, and FIRED.**
  - DH passes PF₁, PF₂ and the Toeplitz D₃–D₆ tests on the same grid as ζ (§2, C-S; float, non-certified).
  - So any finite-order Schoenberg positivity accessible on paper is DH-blind (F6). PF_∞ is RH (F7).
- **Next falsifier, not recommended (it would cost far more and is expected to confirm dispersal):** find the smallest order k at
  which DH's S fails PF_k. By the Jensen analogy (Chasse; Farmer's table) this is expected to be in the thousands for an off-line
  zero at height 85.7.
- **K1's falsifier also fired.** DH's Jensen polynomials are hyperbolic for d ≤ 8 at every n ≤ 42 and for unshifted d ≤ 50
  (§2, C-J).

---

## 5. What is NOT new (do not re-open)
- Prolate operator and UV spectrum: KT4, KT8; gate 12; CM 2022.
- Connes–Consani Sonin positivity, and the pure Sonin route: HODGE-1 (dead).
- Semilocal W_S is indefinite for every finite S, and W_S ⪰ 0 ⇔ semilocal phase monotone (de Branges/HB for E_S), which is false:
  SEMI-1 Thm 2.2.
- CCM spectral triples, Gonek products, and convergence ⇔ RH: SEMI-1 §3–4; SEARCH-2 M2.
- Weil Gram-matrix knife edge; prolate resemblance = zero-free gap: closure-shape memory, 10-11.
- Heat on the Bohr torus = Curie–Weiss; Polymath15 architecture: LY-1 item 4.
- The converse of de Bruijn is false: KT72 (Reach); memory feedback_dbn_converse_direction.
- Jensen hyperbolicity for d ≤ 8 (GORZ); EP5's Jensen polynomials hyperbolic for d ≤ 8 (SEARCH-2); Farmer's dispersal.
- Lagarias/Suzuki HB and de Branges under RH; the screw function ⇔ RH; Schoenberg PF ⇔ RH (Gröchenig 2020).
- Burnol: Sonine spaces are de Branges spaces, the input is the FE only, and nothing about RH follows (his p.4).

**What this memo adds to the record (all small, none RH progress):**
- Lemma L0: strip contraction cannot be a sign source.
- The observation that Ono's 2026 error term C√(d log d) has the size of the low-zero count (HEURISTIC).
- The observation that Suzuki's unconditional real-rootedness transfers verbatim to DH (sketch).
- The first low-order Schoenberg PF numerics on ζ and DH (non-certified), showing DH-blindness.
- The DH Jensen control numbers.

conjecture1_proved = False.

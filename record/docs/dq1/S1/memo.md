# DQ-1 dive 2 / S1: Hurwitz / Laguerre–Pólya transfer (memo, 2026-10-31)

Agent S1. This is same-session AI work and has not been reviewed. conjecture1_proved = False. Nothing in this memo is progress on RH.

**Verdict.** The direction is dead as an RH route. Most of it is not new: SEARCH-2 M2 (`search2/M2/approximants.md`,
gate 2026-10-14) already ran "the Hurwitz route" over six families (de Bruijn–Newman heat flow, Gonek ζ_X, curves over F_q and F₁,
Selberg/Eisenstein, Jensen/LP, CCM) and closed it NO. **The brief's F12 list omits SEARCH-2; it is the main prior coverage for S1.**
This memo adds four families that SEARCH-2 did not treat, and a short structural reason why each one dies:
1. **Pólya transfer** (C1). Start from Pólya's archimedean approximant ξ*, which is real-rooted by a theorem, and push it to Ξ with an
   LP-preserver (a Pólya universal factor or a Pólya–Schur multiplier sequence). PROVED impossible (Lemmas P1, P2). The only bases
   that survive are thinner-tailed kernels, and for those the transfer statement is a backward-flow statement stronger than RH.
2. **Weng / Lagarias–Suzuki / Lagarias A_h** (C2). These are Hermite–Biehler families built from ξ, defined without RH, with RH
   PROVED for the members (CITED-READ). They use the Euler product only through "no zeros with Re ρ ≥ 1". The family A_h → ξ as h → 0
   has the free region h ≥ ½, and h → 0 is RH: the cosh analogue of the de Bruijn–Newman flow. The members' RH is also robust to fake
   zeros: in a toy, a base zero with β = 1.15 at heights up to 120 produces no off-line zero; β = 1.6 does (COMPUTED). So the
   construction does not reliably fail on DH.
3. **Newman–Wu weak-limit closure** (C3), the measure version of Hurwitz. The natural ζ-built approximants (archimedean kernel
   convolved with Euler-factor measures) fail the sub-Gaussian condition, and the Euler step is the σ > 1 step (F5).
4. **q → 1, F₁, curve limits** (C4). Members with known RH that converge to ζ do not exist in the literature read. The q-zeta has no
   RH theorem and blows up in σ < 1 at fixed q. The absolute zeta is defined only for polynomial-count schemes. Curve families are
   SEARCH-2 §3 (existence ⇔ RH).

The three-way reason holds in every case. The families escape (a) trivially, since none is a Bohr-torus object. They reach (b) only
through σ ≥ 1 zero-freeness, i.e. the Euler product at the edge of absolute convergence (SEARCH-2 class (ii)). They fail (c), because
the limit step is RH or stronger than RH.

**Labels.** CITED-READ (read at source this session; page or section given), FROM MEMORY (never load-bearing), PROVED (argument given
here, elementary), COMPUTED (mpmath float, non-certified; scripts in `S1/scripts/`), HEURISTIC.

---

## 1. Literature map

### 1.1 The frame: LP, Hurwitz, universal factors, de Bruijn
- **Newman–Wu, arXiv 1901.06596.** CITED-READ.
  - p.5 eq. (7): Ξ(z) = ∫ e^{izu}Φ(u)du, with Φ(u) = Σ_n (4π²n⁴e^{9u/2} − 6πn²e^{5u/2}) exp(−πn²e^{2u}) and Φ > 0. This is the
    normalisation used in §2.
  - p.5 Thm 1 (Pólya–Schur): f is a locally uniform limit of real-rooted real polynomials iff
    f = bzⁿ e^{−λz²+κz} ∏(1 − z/b_k)e^{z/b_k}, with λ ≥ 0 and Σ b_k^{−2} < ∞.
  - p.6 Thm 2 (Pólya): a real-analytic φ is a **universal factor** (real zeros of ∫F e^{izt} ⇒ real zeros of ∫φF e^{izt}, for all
    admissible F) **iff φ(iz) is entire and in LP**. Examples: e^{Bt²} (B > 0) and cosh(at).
  - p.7 (Pólya's conclusion): ∫ cosh(at) exp(−a cosh t) e^{izt}dt and ∫ exp(−t^{2q})e^{izt}dt have only real zeros. de Bruijn: so
    does ∫ exp(−a cosh t)e^{izt}dt.
  - pp.7–9: de Bruijn's Thms 5–8 and strong universal factors. Thm 8: Σ_{|n|≤N} a_n e^{nλt} with all roots on iℝ contracts the
    strip to √(max(Δ² − λ²N/2, 0)).
  - p.10 Thm 10 (Newman 1976): P_ρ = ℝ only for the φ⁴-type densities (20), so Λ_DN(Φ) > −∞.
  - p.15–16, Def 15 and **Thm 16**: the class X (even; E[e^{bX²}] < ∞ for some b > 0; E[e^{izX}] real-rooted) is **closed under weak
    convergence**.
  - Thm 17 (Goldberg–Ostrovskii): E[e^{b|X|^a}] < ∞ with a > 1, together with E[e^{b′X²}] = ∞ for all b′, forces non-real zeros.
  - Prop 18 p.17.
- **SEARCH-2 M2** (team, 2026-10-14). On record:
  - §0: existence of approximants ⇔ RH.
  - §1: heat flow; EP5's zeros collide at t ≈ 0.068.
  - §2: Gonek; convergence half-plane = zero-free half-plane (FF exact).
  - §3: curves (rescaled families exist ⇔ RH, built from γ_k) and F₁ (Connes–Consani 0903.2024 build N(q) from ζ).
  - §4: Selberg/Eisenstein; EP5 = E(i√5, s).
  - §5: Jensen; EP5 hyperbolic d ≤ 8, n ≤ 400.
  - §6: CCM.
- **R4 (dive 1)**, on record: K3 (HB along the flow); K5 (Suzuki's unconditionally real-rooted W(a,θ;z) transfers to DH verbatim);
  Lemma L0.

### 1.2 Pólya's approximant ξ* and kernel-replacement approximants
- **Pólya's ξ*** in Newman–Wu normalisation: Φ*(u) = 4π²(e^{9u/2} + e^{−9u/2}) exp(−π(e^{2u} + e^{−2u})) = 8π² cosh(9u/2)
  exp(−2π cosh 2u).
  - Its transform is real-rooted. PROVED from the two CITED-READ facts above: exp(−2π cosh 2u) has a real-rooted transform
    (de Bruijn), and cosh(9u/2) is a universal factor (Thm 2).
  - Φ/Φ* → 1 as u → ∞ (PROVED by inspection: the n = 1 term carries the lower-order factor 1 − (3/2π)e^{−2u}; the n ≥ 2 terms are
    e^{−3πe^{2u}} smaller).
  - The name "Pólya's ξ*" and its zero-count asymptotics are FROM MEMORY (Pólya 1926). Nothing here uses them beyond the definition.
- **DH analogue** (PROVED the same way): Φ*_DH(u) = 4 cosh(3u/2) exp(−(2π/5) cosh 2u) also has a real-rooted transform. **So the
  archimedean approximant is DH-shared (b).**
- **Kazin–Kadyrov, arXiv 2609.29898 (Sep 2026).** CITED-READ pp.1–4, §6.
  - Yang's "tempered xi" replaces cosh by sinh in the classical kernel integral. It has infinitely many off-line zeros, because of
    the endpoint term K(0)/y.
  - They note that this "does not transfer to the classical RH".
  - This is one more instance of a kernel-replacement approximant that is not automatically LP.

### 1.3 Unconditional LP-type necessary conditions (2026)
- **Liu–Mao, arXiv 2610.04972 (Oct 2026).** CITED-READ.
  - Thm 1.1 p.3: the centre Taylor coefficients λ_n = ξ^{(2n)}(½)/(2n)! are **strictly infinitely log-concave, unconditionally**.
  - p.2–3: Brändén proved that LP with nonnegative coefficients implies infinite log-concavity, so this is a necessary condition for
    RH, now proved. It resolves a conjecture of Zhu.
  - The proof (§3, Lemma 3.2 p.10) is a saddle estimate of the n = 1 term H₁, with the n ≥ 2 terms H₂ negligible for n ≥ 12000,
    plus interval arithmetic for n < 12000. **The analytic input is archimedean.** COMPUTED (§2.3): DH passes L¹…L¹⁰ at n ≤ 30. So
    this is (b), DH-shared.

### 1.4 Hermite–Biehler families with RH proved: Weng, Lagarias–Suzuki, Ki–Komori–Suzuki, Lagarias
- **Ki–Komori–Suzuki, arXiv 1011.4583.** CITED-READ pp.1–5, 8, 23, 31.
  - p.2: Z(s,τ) = e^{τ(s−1)} s ζ̂(2s) − e^{−τs}(s−1) ζ̂(2s−1) has all zeros on Re s = ½, simple, for every τ > 0 (Lagarias–Suzuki
    2006; Ki).
  - p.4: Weng's zeta for SL(n), P_{n−1,1} is Σ_{h=1}^{n} (Q_h/P_h)(s) ζ̂(s + h), with explicit SL(2) and SL(3) forms.
  - p.4: RH known for G = SL(n) (n ≤ 5), Sp(4), G₂.
  - Thm 1.1 p.5: all but finitely many zeros are on the line, for every Chevalley group (the volume hypothesis is needed only if
    G ≠ SL(n)).
  - **p.5 Remark: "Similar results hold if we replace ζ̂(s) by a suitable (completed) L-function, because we use only standard
    analytic properties of ζ̂(s)."**
  - p.8 (⋆): ξ_p = ε_p ± ε_p(−c_p − s). This is HB structure.
  - p.23 Lemma 9.1: |ξ(s + c)| < |ξ(s − c)| on Re s > ½, invoked via Lagarias–Suzuki Thm 4 with c = (a − b − 1)/2.
- **Suzuki, arXiv 0802.0102 (Sp(4)).** CITED-READ.
  - pp.5–6, Thm 1: RH for ξ_{Sp(4),Q}.
  - **Cor 1 p.6: s(s−1)ξ(s)U(s) = V(s) − Z(s), where V and Z both satisfy RH.** "The Riemann zeta function is a factor of the
    difference of two entire functions which satisfy RH."
  - The proof (pp.12–16) uses only: zeros of ξ in 0 < β < 1; Lagarias's zero-gap lemma (Lemma 5 p.14: two zeros with 0 < β ≤ ½
    within 10.1 of any t, which holds by symmetry, unconditionally); Stirling; and finite numerics.
- **Lagarias, arXiv math/0601653.** CITED-READ.
  - Abstract and Thm 2.1 p.8: A_h(s) = ½(ξ(s+h) + ξ(s−h)) and B_h have all zeros on the line, simple and interlacing, for |h| ≥ ½,
    unconditionally. For 0 < |h| < ½ this holds on RH.
  - Lemma 2.1 p.5: the proof is term-by-term over the Hadamard product. **It uses only 0 < β < 1** ("Suppose h ≥ ½ so that
    β − h − ½ < 0").
  - Thm 4.1 p.12: for h ≠ 0 the normalised zero spacing is **trivial (a delta at 1)**, not GUE: "these differencing operations
    destroy the GUE property".
  - p.12 Lemma 4.1(1): the Euler product enters only at absolute convergence.
  - §6 p.18: E_h(z) = ξ(½ + h − iz) is a de Branges structure function for h ≥ ½.
  - **p.19 §7(1): "we do not know of any analogue of an Euler product (or Hecke operator factorization) that is preserved under such
    deformations."**
- **Weng zetas over F_q** (Shi, arXiv 2511.06729). CITED-READ pp.1–8, 23.
  - Rank-n zetas of curves; special uniformity (Thm 10 p.8) writes them as combinations of ζ_X(ns − n + a).
  - RH is known for elliptic curves (Weng–Zagier, Thm 8 p.7) and for ranks 2 and 3 (Thm 9).
  - Asymptotic RH as n → ∞ for genus 2 (Thm 20 p.23); the coefficients converge to constants.
  - **No limit in n returns ζ_X.**

### 1.5 q → 1 and F₁
- **Murahara–Onozuka, arXiv 2502.03842.** CITED-READ pp.1–2.
  - The Kaneko–Kurokawa–Wakayama ζ_q(s) satisfies lim_{q↗1} ζ_q(s) = ζ(s) for s ≠ 1.
  - It has poles at 1 + 2πiℤ/log q and at ℤ_{≤0} + 2πiℤ_{≠0}/log q.
  - Cor 1.2: at fixed q, ζ_q = O(exp(−(σ−1)(1+π/2)|v|)) for σ < 1. That is exponential growth.
  - Nothing on zeros is in the papers read (KKW's original was not read).
- **Tomita, arXiv 2012.10486.** CITED-READ pp.1–2, 6.
  - The absolute zeta lim_{p→1}(p−1)^{N(1)}Z(X, p^{−s}) is defined for polynomial-count schemes: Prop 3.2, ∏(s − k)^{−a_k}.
  - §3.1 p.6: "absolute zeta functions for general arithmetic schemes cannot be defined similarly."
  - Spec ℤ is not covered.

### 1.6 Read at abstract only (not used)
- 2606.17864 (q-analogues of LP), 2605.31356 (Pólya–Schur and free probability), 2609.complex-laguerre-*, 2608.*-cubic-descent-*
  (alphaXiv-hosted RH-criterion papers), 2602.01248, 2608.07804 (FF zeros equidistribute as g → ∞, heuristic).
- Ki 2005 ("approximations of the Epstein zeta function", all but finitely many zeros on the line) is known only from KKS's reference
  [11]. It is title-only and not used.

---

## 2. Computations (COMPUTED; mpmath, single thread, float, non-certified)

Scripts and outputs are in `dq1/S1/scripts/`: s1_moments.py/.out, s1_weng_toy.py/.out, s1_weng_sweep.py/.out,
s1_weng_sweep2.py/.out and s1_dh_coshflow.py/.out. No external code was run.

**Sanity checks.**
- b₀ = ∫Φ = 0.497120778188314 = ξ(½).
- For DH, b₀^{DH} = ∫Φ_DH = 1.43319216877501. This equals Λ_DH(½) computed independently from Hurwitz ζ to all 15 printed
  digits, so the DH kernel Φ_DH(u) = 2θ_DH(e^{2u})e^{3u/2} is validated. Φ_DH > 0 on [0, 4].
- The DH off-line zero 0.808517182457 + 85.6993484854i was re-found.

### 2.1 Diagonal Pólya transfer: λ_k = b_k / b*_k (moments of Φ over moments of Φ*)
- **ζ:** λ_k decreases, from 4.733 (k = 0) through 1.741 (k = 10) and 1.452 (k = 20) to 1.270 (k = 40). Turán λ_k² ≥ λ_{k−1}λ_{k+1}
  fails at every k ≤ 39. The Jensen polynomial Σ C(n,k)λ_k x^k has non-real roots already at degree 2 (max |Im| 0.42), and at
  every degree tested up to 40 (n non-real roots at degree n).
- **DH:** λ_k runs 1.025 → 1.037 → 1.013 (k = 0, 2, 40). Turán first fails at k = 6. The Jensen polynomials are non-real from
  degree 3.
- **Reading.** λ is not a multiplier sequence for either function, and the test fails at the first few degrees. This is the content
  of Lemma P2 (§3, C1): it is not ζ-specific, and it does not depend on the fake.

### 2.2 Weng / Lagarias–Suzuki SL(2) on a toy base with a planted zero
- **Setup.** Z_G(s) = sG(2s) − (s−1)G(2s−1), with G = ζ̂·q_ρ and q_ρ(s) = (s−ρ)(s−ρ̄)(s−1+ρ)(s−1+ρ̄). The factor keeps
  G(1−s) = G(s) and plants an off-line zero ρ = β + iγ.
- **Zero count** of Z_G with Re s > 0.5005, by the argument principle on boxes around Im s = γ/2:

| planted ρ | box | zeros off the line | the nearby zero (findroot from ρ/2) |
|---|---|---|---|
| none (ζ̂) | [0.5005,3]×[1,20] | 0 | — |
| 0.85 + 7i | same | 0 | 0.5 + 3.4932i (on the line) |
| 1.15 + 7i | same | 0 | 0.5 + 3.5093i |
| 1.3 / 1.6 / 2.0 / 3.0 + 7i | same | 0 | on the line (3.52i … 4.03i) |
| 0.85 + 60i | [0.5005,2]×[27,33] | 0 | 0.5 + 29.9897i |
| 1.15 + 60i | same | 0 | 0.5 + 30.0225i |
| **1.6 + 60i** | same | **1** | **0.72818 + 30.0701i** |
| 0.85 + 120i | [0.5005,2]×[57,63] | 0 | 0.5 + 59.9753i |
| 1.15 + 120i | same | 0 | 0.5 + 60.0474i |
| **1.6 + 120i** | same | **1** | **0.76118 + 60.1397i** |

- **Reading.**
  - The construction is **blind to every off-line zero of the base inside the strip** (β = 0.85, the DH-type violation).
  - It is blind even to modest violations of σ ≥ 1 zero-freeness: β = 1.15 at heights up to 120.
  - It sees a planted zero only when the zero sits well to the right of σ = 1 (β = 1.6), and at low height (γ = 7) not even then.
  - HEURISTIC mechanism: off-line zeros of Z_G require the set {|g(1−s)| > |g(s)|} (g(s) = sG(2s)) around ρ/2 to be a component
    detached from the critical line. The Γ-ratio |G(2s−1)/G(2s)| ≍ |t|^{−1/2} shrinks that component only slowly.

### 2.3 Infinite log-concavity (Liu–Mao) on DH
- Centre coefficients b_n/(2n)!, n ≤ 40. Iterates L^m for m ≤ 10 are positive for ζ (on the n-ranges checked) and **for DH as well**.
- So the 2026 unconditional theorem is consistent with DH-blindness at every order tested. That is expected from its proof (an n = 1
  saddle).

### 2.4 Lagarias's averaged A_h on DH (the cosh flow)
- **Setup.** A_h(s) = ½(L(s+h) + L(s−h)), with L = Λ_DH (Hurwitz ζ) or L = ξ. Off-line zeros with Re s > σ₀ were counted in
  boxes by the argument principle. The output files are s1_dh_coshflow_partial.out (step 0.004, σ₀ = 0.505; stopped for the time
  budget) and s1_dh_coshflow2.out (step 0.01, σ₀ = 0.55).

| function | h | box | off-line zeros |
|---|---|---|---|
| DH | 0 | [0.505,1.5]×[83,88] | 1 (the zero 0.8085 + 85.70i) |
| DH | 0.1 | same | 1 |
| DH | 0.2 | [0.55,1.5]×[83,88] | 1 |
| DH | 0.3, 0.4, 0.5 | same | 0 |
| ξ | 0.1, 0.3 | same | 0 |
| **DH** | **½** | **[0.55,2]×[1,100]** | **0** |

- **Reading.**
  - DH's own A_{½} is RH-clean through height 100 (Re s > 0.55), so **the members are DH-blind at accessible height**.
  - DH's off-line zero is absorbed between h = 0.2 and h = 0.3: h_c ∈ (0.2, 0.3]. Caveat: at h = 0.3 it could sit in
    0.5 < Re s < 0.55, outside the box.
  - So h_*(DH) ≥ 0.2 against h_*(ξ) = 0 on RH. **The separation is positional (one known off-line zero), exactly like Λ_EP5 > 0.26 in
    SEARCH-2 §1, not structural.**

---

## 3. Candidates

FILTER key: P = passes; F = fails (the failing line is named); n/a = not applicable.

### C1. Pólya transfer: Ξ = U[Ξ*], from the archimedean approximant by an LP-preserver

**Exact statement.** Let K be an even kernel whose transform K̂ has only real zeros "for a known reason" (e.g. K = Φ*, Pólya). Find a
linear operator U, defined without RH, such that U preserves real zeros and U(K̂) = Ξ. Then RH follows. Two natural classes of U:
- (i) **kernel multipliers** Φ = m·K, with m a Pólya universal factor;
- (ii) **diagonal (Pólya–Schur) multipliers** on Taylor coefficients in w = z²: T[w^k] = λ_k w^k, with λ_k = b_k/b_k^K.

**Lemma P1 (PROVED, from Pólya's Thm 2, CITED-READ).**
- Claim: if Φ/K is bounded on ℝ and not constant, then Φ ≠ m·K for every universal factor m.
- Proof:
  - A universal factor m that is even and real has m(iz) = φ(z) ∈ LP even, so φ(z) = c z^{2j} e^{−αz²} ∏(1 − z²/z_k²), with α ≥ 0
    and z_k real.
  - Hence m(u) = φ(−iu) = c′ u^{2j} e^{αu²} ∏(1 + u²/z_k²), which is constant or unbounded.
  - (bb REVIEW_S1 N1: evenness is not needed. For any universal factor, |m(u)| = |c||u|^n e^{αu²}∏|1 + iu/z_k|, which is constant or
    unbounded.)
  - Pólya's base has Φ/Φ* → 1 at ±∞ and is not constant: Φ(0)/Φ*(0) ≈ 0.89/0.147 ≈ 6 (PROVED by evaluation of the n ≤ 2 terms;
    the remaining terms are < 10⁻⁸). ∎
- Corollary: a universal-factor transfer can only start from a base thinner than Φ, namely K = Φ/m with m = e^{αu²}∏(1 + u²/c_k²).
  - The statement "K̂ real-rooted" then says that the backward operator m(−i d/dz)^{−1} applied to Ξ stays in LP.
  - For α > 0 (m Gaussian) that is H_{−α} ∈ LP, i.e. Λ ≤ −α < 0, which contradicts Rodgers–Tao (Λ ≥ 0; on main, Arda #679 per
    SEARCH-2 addendum (d)).
  - For product-only m it is a statement strictly stronger than RH, of "RH with room" type. Rodgers–Tao's small-gap mechanism is
    expected to forbid it as well (HEURISTIC, not proved).

**Lemma P2 (PROVED, elementary).**
- Claim: a positive multiplier sequence λ_k with a finite nonzero limit L is constant.
- Proof:
  - Pólya–Schur: φ(w) = Σλ_k w^k/k! ∈ LP with nonnegative coefficients, so φ = c w^m e^{σw} g(w), with σ ≥ 0, g = ∏(1 + w/a_j),
    a_j > 0 and Σ1/a_j < ∞. This is Thm 1's form with nonnegative coefficients.
  - g has exponential type 0: log g(r) ≤ N(R) log(1 + r/a_min) + r Σ_{a_j>R} 1/a_j = o(r).
  - λ_k → L gives φ(w)e^{−w} → L as w → +∞ (Abelian, elementary). So σ = 1, **m = 0** (since c w^m g(w) → L forces it;
    bb REVIEW_S1 N1), and g(w) → L/c.
  - g has positive coefficients and is bounded on ℝ₊, so it is constant. ∎
- Since λ_k = b_k/b*_k → 1 (moment concentration at the tail, where Φ/Φ* → 1) and λ is not constant, the diagonal transfer from ξ*
  is impossible.
- The same holds for any base with the same tail. COMPUTED (§2.1): it fails at Jensen degree 2 for ζ and degree 3 for DH.

**Relation to strip contraction.** The universal factors e^{Bt²} and cosh(at) ARE the de Bruijn and Lagarias flows. C1 is "run
strip contraction from a base", and Lemma P1 says the base must be thinner than Φ. So it is L0 again: the content sits in the input.

**FILTER.**
- F1 P (no torus).
- F2, F3 n/a.
- F4 P.
- F5 n/a.
- **F6 F:** the base ξ* is archimedean (n = 1 term), and DH's own ξ*_DH is real-rooted by the same theorem (§1.2). The operator would
  have to carry the n ≥ 2 data; Lemmas P1 and P2 show the natural preservers cannot.
- **F7 F:** the surviving variant (thinner base) is RH with room, stronger than RH.
- F8, F9 n/a.
- **F10:** escapes (a) only; not (b), since the base is DH-shared; not (c), since the surviving form is stronger than RH.
- F11: none.
- **F12:** new relative to FF-1 (BS transcription) and SEARCH-2 (which had GORZ/Jensen, not Pólya's ξ* or universal-factor
  transfers). Lemma P1 and Lemma P2 are, to my knowledge, unrecorded, but they are elementary and probably folklore (UNVERIFIED).

**Probability** that any form yields RH information: < 0.1%.

### C2. Hermite–Biehler families from ξ with RH proved: Weng, Lagarias–Suzuki, Lagarias A_h (the cosh flow)

**Exact statement.**
- A_h(s) = ½(ξ(s+h) + ξ(s−h)), i.e. the kernel multiplied by cosh(hu) (a universal factor).
- RH holds for A_h when h ≥ ½, unconditionally, and A_h → ξ locally uniformly as h → 0 (trivially).
- Define h_* := inf{h > 0 : A_{h′} has only on-line zeros for every h′ ≥ h}. Then h_* ≤ ½ unconditionally (Lagarias Thm 2.1(1)), and
  RH ⇔ h_* = 0 (⇐ by Hurwitz; ⇒ Thm 2.1(2)).
- The Weng zetas (KKS) and Lagarias–Suzuki's Z(s,τ) are the same mechanism. They combine shifted or argument-doubled copies of ζ̂
  whose critical strips sit (mostly) off the HB line, and the dominant copy is HB.
- **Candidate claim:** some member of this family, or its threshold h_*, carries ζ-specific information that DH lacks, at a step
  that uses the Euler product.

**What the Euler product does here.**
- Lagarias's Lemma 2.1 needs "0 < β < 1 for every zero" (p.5), i.e. zero-freeness on σ ≥ 1. That is Euler at σ > 1 plus
  Hadamard–de la Vallée Poussin at σ = 1.
- DH has zeros in σ > 1 (FROM MEMORY, classical; none below T = 2000 per FF-1 C/harness.md:410, max β 0.8695 there). So the PROOF
  breaks for DH at a named Euler step.
- **But the CONCLUSION does not need to break.** §2.2: the construction tolerates planted base zeros with β = 1.15 up to height 120.
  It is completely blind to β < 1 violations, which are DH's accessible ones.
- So on DH the family is, at best, sensitive to DH's σ > 1 zeros, which sit above height 2000. Whether DH's Weng/A_h functions have
  any off-line zero is undetermined.

**Relation to strip contraction.** The cosh flow is de Bruijn's Thm 8 family (Newman–Wu p.9). It is Lemma L0's cosh twin:
h_* ≤ ½ is "D = ½ ⇒ h_* ≤ ½", and h_* = 0 needs D = 0.

**FILTER.**
- F1 P (zero-location inequalities, not torus objects).
- F2, F3 n/a.
- F4 P (no torus heat).
- **F5 F (Euler step = σ > 1).** The only arithmetic input is no zeros with β ≥ 1, i.e. SEARCH-2 class (ii). Lagarias p.19: "we do
  not know of any analogue of an Euler product ... preserved under such deformations".
- **F6 F:** members are blind to in-strip violations (§2.2; Suzuki p.14 uses only 0 < β < 1). The KKS Remark p.5 says the theorem
  transfers to any "suitable L-function". DH breaks the proof only through σ > 1 zeros, and even those can be absorbed (β = 1.15
  toy).
- **F7 F:** h → 0 is RH (Lagarias Thm 2.1(2)).
- F8: the members' zero statistics are a delta at 1, not GUE, for every h ≠ 0 (Lagarias Thm 4.1). The limit object's statistics
  jump at h = 0, which is why no member-level statistic transfers.
- F9 n/a.
- **F10:** escapes (a); escapes (b) only at σ ≥ 1; not (c).
- F11: h and Weng's rank n are deformation parameters, not a second conductor; none.
- **F12:** new relative to SEARCH-2 (heat flow only; no Weng, Lagarias–Suzuki or A_h) and to FF-1 (no non-abelian zetas). R4 K3/K5
  covered Suzuki's screw-function HB and W(a,θ;z), which is a different construction with the same verdict.

**Probability:** ≈ 0 as an RH route; < 0.5% that h_* or a Weng member gives any ζ-specific, non-positional statement.

### C3. Newman–Wu weak-limit closure with Euler-measure approximants

**Exact statement.**
- Find even sub-Gaussian probability measures μ_N, defined without RH, with real-rooted Fourier transforms, and μ_N ⇒ Φ(u)du/ξ(½).
  Then Φ ∈ X (Thm 16, CITED-READ p.16), i.e. RH.
- Natural ζ-built candidates: the archimedean kernel Φ* (in X) convolved with the symmetrised local Euler measures ν_p. Here ν̂_p(z)
  = (1 + 1/p − 2p^{−1/2} cos(z log p))^{−1} is zero-free, and ν_p sits on (log p)ℤ with weights ≍ p^{−|k|/2}.
- The transform of Φ* * ν_{p₁} * … * ν_{p_k} has exactly ξ*'s zeros, all real, and **no others**.

**Why it dies (PROVED, elementary).**
- ν_p has exponential, not sub-Gaussian, tails: E[e^{bX²}] = Σ_k p^{−|k|/2}e^{bk² log²p} = ∞. So the convolutions are not in X
  (Def 15, condition 2).
- Their transforms are not entire either: poles at Im z = ±½.
- As k → ∞ the transforms are |ζ_P(½+iz)|²·(archimedean part), which diverges on the line (Euler product, σ > 1 only).
- So the Hurwitz closure is never reached. The prime-side positivity is the σ > 1 Lévy/ID positivity of SEARCH-2 M1, which is
  FK5-blind.
- Removing the Euler measures leaves Φ*, which is DH-shared.

**FILTER.**
- F1: ν_p positivity is not twist-invariant (a twist makes ν_p complex), so P.
- **F5 F:** the Euler step lives in σ > 1.
- **F6 F:** FK5 has positive Euler measures too (SEARCH-2 M1).
- **F7 F.**
- **F10:** (b) only at σ > 1; not (c).
- **F12:** largely LY-1/QC-1/SEARCH-2 M1 material in a new (Newman–Wu) dress. The Thm 16 framing is new to the record.

**Probability:** ≈ 0.

### C4. Members with known RH converging to ζ: q → 1, F₁, curve towers

**Exact statement.** Find a family Z_q (q-zeta, absolute zeta, rescaled curve zetas) with members' RH proved and Z_q → ξ locally
uniformly near the line.

**Status, per source.**
- **q-zeta (KKW):** convergence is pointwise for s ≠ 1 (Murahara–Onozuka p.1), but no RH theorem for ζ_q was found. At fixed q,
  ζ_q is exponentially large in σ < 1 (Cor 1.2) and has poles on Re s = 1 + 2πiℤ/log q. It fails the requirement "RH KNOWN" at the
  first line.
- **F₁ absolute zeta:** it exists only for polynomial-count schemes, as ∏(s−k)^{−a_k} (Tomita Prop 3.2), and not for Spec ℤ (p.6).
- **Curve families:** SEARCH-2 §3. A rescaled family converging to Ξ exists ⇔ RH, and it is built from the γ_k (a realisation).
- **Weng rank n → ∞ over F_q** (Shi): the coefficients converge to constants, not to ζ_X.
- Where does DH break? Nowhere identifiable: there is no construction to break.

**FILTER.**
- F1 P/n/a.
- **F7 F** (curve realisation ⇔ RH).
- **F6 F** (contentless on DH, SEARCH-2 §3(iii)).
- **F10:** would escape (c) by a limit, but no member family with RH exists.
- **F12:** SEARCH-2 §3 and FF-1 B (BC/F_{1ⁿ} tower). The q-zeta and Tomita items are new to the record and negative.

**Probability:** ≈ 0.

---

## 4. Top candidate and its cheapest falsifier

**Top: C2, the Lagarias/Weng Hermite–Biehler family (the cosh flow A_h, threshold h_*).** It is the only family here whose members
have RH proved, are defined from ξ without RH, converge to ξ, and whose proof uses the Euler product at a named step (no zeros with
β ≥ 1). It is "least dead", not promising.

**Cheapest falsifier.**
- Test: does the family separate DH from ξ structurally, or only positionally?
- Run 1: A_h on DH around its off-line zero 0.8085 + 85.70i for h ∈ [0, ½], against ξ.
- Run 2: DH's A_{½} over [0.52, 2] × [1, 100].
- Fires if:
  - DH's A_{½} has no off-line zeros at accessible height (the members are DH-blind); and
  - the DH off-line zero is absorbed at some h_c ∈ (0, ½) (the separation is positional, like Λ_EP5 > 0.26 in SEARCH-2 §1).
- The toy (§2.2) already shows the members are blind to β < 1 violations, and to β = 1.15 at heights ≤ 120.
- **Status: run, and FIRED** (§2.4). DH's A_{½} has no off-line zero with Re s > 0.55 below height 100. DH's off-line zero disappears
  from the box between h = 0.2 and h = 0.3. The separation is positional only.

**Next falsifier, not recommended.** Find a DH zero with β > 1 (height > 2000) and test whether Weng_DH has an off-line zero near it.
Even a positive answer only re-proves "the Euler product gives σ > 1 zero-freeness".

---

## 5. What is NOT new (do not re-open)
- **Hurwitz ⇔ RH; approximants exist ⇔ RH.** SEARCH-2 M2 §0, gate 2026-10-14.
- de Bruijn–Newman heat flow as a Hurwitz family; EP5's collision at t ≈ 0.068: SEARCH-2 §1. Polymath15 architecture: LY-1 item 4.
- Gonek ζ_X; convergence half-plane = zero-free half-plane: SEARCH-2 §2, SEMI-1, LY-1 E.
- Rescaled curve-zeta families (Katz–Sarnak) and the F₁ counting function from ζ (Connes–Consani 0903.2024): SEARCH-2 §3; FF-1 B
  (BC/F_{1ⁿ}).
- Selberg/Eisenstein (EP5 = E(i√5, s)): SEARCH-2 §4; S4's domain.
- Jensen/GORZ/Pólya–Schur hyperbolicity, DH- and EP5-blind: SEARCH-2 §5; R4 K1.
- Schoenberg PF dual, DH-blind: R4 K2. HB along the flow; Suzuki's screw function and W(a,θ;z): R4 K3/K5.
- CCM spectral triples: SEARCH-2 §6; SEMI-1.
- Lee–Yang on the Bohr torus: LY-1. Truncations are not LY: QC-1.
- Strip contraction is a post-processor: R4 Lemma L0. The cosh flow (C2) is its twin.

**What this memo adds (all small, none RH progress):**
- Lemma P1: universal factors are constant or unbounded, so Pólya transfer from an asymptotically exact archimedean base is
  impossible.
- Lemma P2: a positive multiplier sequence with a nonzero finite limit is constant, so the diagonal transfer from ξ* is impossible.
  COMPUTED failure at Jensen degree 2 (ζ) and 3 (DH).
- The Weng / Lagarias–Suzuki / Lagarias A_h families are recorded as RH-proved HB families whose only Euler input is β < 1. Planted-
  zero toy: blind to in-strip violations and to β = 1.15; sees β = 1.6.
- Liu–Mao's 2026 unconditional infinite log-concavity is DH-shared at the orders tested.
- The q-zeta and absolute zeta do not supply RH-known members.
- Suzuki's Cor 1 (ξ divides V − Z with V and Z both RH) is on record as a curiosity: differences of LP functions are not LP, so there
  is no transfer.

conjecture1_proved = False.

---

# Addendum (2026-10-31): Repairs, attempts, and the Telperion statement layer

This addendum answers Amendments 1 and 2 to RESEARCH_DIVE_2.md (md5 5e06c5ba). The pre-addendum memo is preserved at
`S1/scripts/memo_pre_repairs_11cc9016.md`. The constructive stance replaces the "probability ≈ 0" lines above, which now read as
"status of the unrepaired form". Labels, calibration and the F1–F12 scoring are unchanged. Nothing here is progress on RH until a gate
passes.

New runs:
- Arb-certified (Telperion `arb_winding.rigorous_winding`, segment enclosure, from `[Telperion checkout]` at 49f930b):
  s1_arb_certs*.py/.out and s1_cosh_converse.py/.out.
- Telperion `prove`: the Lagarias factor inequality.
- mpmath float: s1_polya_homotopy*.py/.out.
- No lean or lake was run. No island or mission writes.

## R1. Repairs for C1 (Pólya transfer)

**Obstruction O1.1.** Universal factors are constant or unbounded (Lemma P1), and multiplier sequences with a finite limit are
constant (Lemma P2). So no universal operator maps ξ* to Ξ.

### R1.1. Drop universality: the base-specific segment homotopy
**Repair.** H_t := (1−t)Ξ* + tΞ, for t ∈ [0,1]. It only needs to preserve real zeros along this one path, not universally.

**Lemma H (PROVED, elementary).** Put ρ := Ξ/Ξ*, real-meromorphic on ℝ.
- Off the zeros of Ξ*, H_t = Ξ*·((1−t) + tρ). So the real zeros of H_t are the solutions of ρ(x) = 1 − 1/t.
- As t runs over (0,1], 1 − 1/t sweeps (−∞, 0].
- A real zero of H_t can leave ℝ only through a double real zero. That happens iff ρ′(x_c) = 0 with ρ(x_c) = 1 − 1/t_c ≤ 0, i.e.
  at a critical point of ρ with a non-positive critical value, at the collision time t_c = 1/(1 − ρ(x_c)).
- Hence: (NC) "ρ has no critical point with ρ < 0" plus a counting condition at infinity (no zeros entering from ∞) implies that H_1 = Ξ
  is real-rooted.

**Attempt (COMPUTED; s1_polya_homotopy.py/.out and s1_polya_homotopy_hi.py/.out; grid 0.02).**

| object | range | sign changes of Ξ vs Ξ* | critical points of ρ with ρ < 0 |
|---|---|---|---|
| ζ | (0, 300] | 138 vs 138 | **none** |
| ζ | (300, 1500] | N_Ξ − N_Ξ* stays in [−1, 1] | **none** |
| **DH** | (0, 100] | **52 vs 54** | **exactly one: x = 85.68, ρ = −0.1839, t_c = 0.8447** |

- Base checks: Ξ*(0) = 0.1050290 = b*₀, and Ξ*_DH(0) = 1.398194 = b*₀^DH, both matching the moments of §2.1.
- **Reading.** Calibration is clean:
  - the homotopy from Pólya's ξ* to Ξ is collision-free for ζ through height 1500 (about 1,000 zeros; float, grid 0.02, so a negative extremum narrower than the grid could be missed);
  - for DH it breaks exactly once, at the height of DH's off-line zero (85.70); the counting deficit is 2, which is that pair.
- **F6 PASS at this level** (DH fails at its axiom-violating zero; the twist control L(s,χ₅) was not run). F1 P. F7: (NC) at all
  heights implies RH but is not RH restated (it is a real-axis sign condition on one explicit ratio).

**New obstruction O1.2 (PROVED, modulo one FROM MEMORY input).**
- **Corrected per bb REVIEW_S1 R3.** The earlier claim "each Ξ*-interval holds at most one Ξ zero" was FALSE. Counter-pattern: ρ → −∞ at
  both poles, with a positive bump between two zeros; the Lehmer pair at 7005 is an instance (§G.2).
- Correct statement (bb's argument): under (NC), each component of {ρ < 0} has exactly one pole end and one zero end. A component with
  two zero ends, or two pole ends, would contain a critical point with ρ < 0. So the zeros of Ξ and Ξ* pair off adjacently, and
  **|N_Ξ(x) − N_Ξ*(x)| ≤ 1 for all x** still holds.
- On the other side:
  - N_Ξ*(x) = θ(x)/π + O(1), with θ the Riemann–Siegel phase. This is PROVED by Stirling: Ξ* = 2·4π²·Re K_{9/4+ix/2}(2π), whose
    phase is arg[π^{−s/2}Γ(s/2+2)] + o(1), and that differs from ξ's phase by arg((s+2)/(s−1)) → 0.
  - N_Ξ(x) = θ/π + 1 + S(x).
- S(x) is unbounded (Selberg; FROM MEMORY, not load-bearing anywhere else). So (NC) must fail at some height, even if RH holds.
- The homotopy then has excursions: pairs leave ℝ and come back before t = 1.

### R1.2. Level 2: a base that tracks S(x)
**Repair.** Replace ξ* by a known-real-rooted base whose zero comb follows ζ's.

**Attempt (derivation, CITED).** Every known-LP ξ-derived base is crystalline at large height:
- Pólya's ξ*;
- the heat-flowed H_t for t ≥ 0.2 (STANDARD Λ-units here, i.e. the Polymath normalisation; bb N2): real-rooted (Polymath15, CITED via R4), with n = 1 dominance for x ≥ exp(C/t) (Polymath15 Thm 1.5
  and Prop 9.1, CITED-READ by R4);
- Lagarias's A_h for h ≥ ½: its zeros are the Γ-phase comb perturbed by arg ζ(½ + h + ix), which is bounded for h > ½ (Lagarias
  Lemma 4.1(1), Thm 4.1, CITED-READ);
- the Weng zetas: dominance of one ζ̂-copy (KKS §6, CITED-READ).

So each has N = θ/π + O(1), and O1.2 recurs. **Meta-obstruction M:** a single segment homotopy from any currently known real-rooted
base to Ξ cannot be collision-free at all heights. The known bases are crystalline, and Ξ is not.

### R1.3. Level 3
**Repair.** Either chain homotopies through bases that become less crystalline, or allow excursions and keep the books.
- The limiting chain of R1.2's bases is the de Bruijn–Newman flow itself. Its collision-freeness on [0, 0.2] is Λ ≤ 0, i.e. RH, and
  Rodgers–Tao leave no room. So chaining lands on dBN (F7).
- **The constructive version is bookkeeping, not avoidance.** Write #(non-real zeros of H_1 in a box) = Σ over collision events
  (+2 leave, −2 return), with each event located at a critical point of ρ. That is Lemma H read for every t.
- **Stated target (not attempted):** a mechanism forcing every excursion that starts at a negative critical point of ρ to return
  before t = 1. For DH it must fail at x = 85.68 (it does: t_c = 0.845, and the pair never returns, since DH's zero is off-line).
  - For ζ the first excursion should sit where |S(x) + O(1)| first exceeds the window. Up to 1500 there are none, and |N_Ξ − N_Ξ*| ≤ 1 throughout, so the first collision lies beyond 1500.
- **Next steps (computable):**
  - extend the ρ scan until the first ζ collision appears;
  - certify it with the Arb winding box on H_t for t slightly above t_c;
  - track the excursion's return time and maximal |Im|;
  - compare with S(x) at that height.

## R2. Repairs for C2 (Weng / Lagarias / cosh flow)

**Obstruction O2.1.** The only Euler input is "no zeros with β ≥ 1". DH is blind to it at accessible heights. h → 0 is RH.

### R2.1. Feed a stronger, ζ-specific zero-free input (PROVED)
**Lemma S (strip version of Lagarias Lemma 2.1).** If every zero of ξ satisfies β ≤ ½ + D, then for every h > D (and for h = D when
the inequality below is strict), A_{h,θ} and B_{h,θ} have all their zeros on Re s = ½, simple and interlacing.
- Proof: Lagarias's term-by-term argument (p.5) only needs β − h − ½ < 0 for every zero.
- The factor inequality is |β−h−σ|² − |β−h−1+σ|² = (2σ−1)(1 + 2h − 2β) > 0 for σ > ½ and β < ½ + h. With p = σ − ½ and
  q = ½ + h − β this is (p+q)² − (p−q)² = 4pq ≥ 0.
- **Telperion `prove "(p+q)^2 - (p-q)^2" --symbols p,q`** emitted the Lean theorem `LagariasShiftFactor.lagariasshiftfactor :
  0 ≤ 4*p*q` (ring + positivity, with 1 self-check passed). It was emitted, not built: building goes to the lead.
- The Hadamard exponential factor has Re B* = 0 (Lagarias p.4, CITED-READ). Lemma 2.2 (de Branges) finishes.

**Consequence.**
- OpenAI's zero-free half-plane Re s > 7/8 is kernel-checked in the team environment (CITED-READ:
  [local path] l.115, l.151; the manuscript is unrefereed). With it, D = 3/8 and **h_*(ζ) ≤ 3/8**.
- The same holds for every primitive Dirichlet L, via Lagarias §5 (CITED-READ p.15–16).
- This is the cosh twin of the published Λ_χ ≤ 9/32.
- **Units (bb REVIEW_S1 N2).** In s-units (h, D and t all in the s-plane; t = Λ/4), the heat bound reads t ≤ D²/2, i.e. 9/128 at
  D = 3/8. The published 9/32 is the standard Λ ≤ 2D². Compare h_* ≤ D (linear) with t ≤ D²/2 (quadratic), in the same units.
- Zoo calibration: EP5 (β = 0.9377 > 7/8, SEARCH-2 gate) and DH (β > 1 higher up, FROM MEMORY) fail at the input step, by name.

### R2.2. Level 2: is the cosh flow faithful (does h_* bound the strip)?
**Obstruction O2.2.** As in R4's Lemma L0, a strip-contraction output is a post-processor unless a converse holds. For the heat flow,
the converse is false (KT72: Λ does not bound β).

**Attempt 1 (Arb-CERTIFIED, s1_cosh_converse.py/.out).**
- Plant an off-line pair at ρ = ½ + D + 60i into ξ (G = ξ·q_ρ, FE kept).
- Bisect on h for the h_c at which A_h loses its off-line zero in [0.501, 1.5] × [57, 63]. Every count is a certified winding number.

| planted D | certified bracket for h_c | h_c / D |
|---|---|---|
| 0.10 | (0.0984, 0.1000] | (0.984, 1.000] |
| 0.20 | (0.1969, 0.2000] | (0.984, 1.000] |
| 0.30 | (0.2953, 0.3000] | (0.984, 1.000] |
| 0.45 | (0.4430, 0.4500] | (0.984, 1.000] |

**Attempt 2 (DH, Arb-CERTIFIED, s1_arb_certs*.out).**
- A_h^{DH} has exactly 1 zero in [0.501, 1.5] × [83, 88] at h = 0.29 (and at h = 0, 0.2, 0.22, 0.24, 0.26, 0.28 in the 0.55 box), and
  0 at h = 0.3, 0.4, 0.5.
- DH's A_{½} has 0 zeros in [0.55, 2] × [1, 100] (17 s, 4443 segments).
- ξ's A_h has 0 zeros in the same box at h = 0.1 and 0.3.
- So DH's zero (D = 0.3085) is absorbed at h_c ∈ (0.29, 0.30], i.e. **h_c/D ∈ (0.940, 0.973]**.

**Reading.**
- The cosh flow is (numerically) **faithful**: an off-line zero at distance D survives averaging until h ≈ D. Contrast the heat flow,
  where the isolated-pair time is ≈ D²/2 and neighbours accelerate it (SEARCH-2 §1).
- Exact model: for a quadratic factor (u − D)(u + D) with u = w − iγ, the average is u² + h² − D², whose zeros u = ±√(D² − h²) are
  off-line exactly when h < D. PROVED.

**Lemma F (family converse).** Statement: for h > 0, all A_{h,θ} (θ ∈ [0, 2π)) have only on-line zeros ⇔ ξ has no zeros in
Re s > ½ + h.
- (⇐) is Lemma S's argument.
- (⇒) is the Hermite–Biehler theorem: real-zero interlacing of A_{h,θ}, B_{h,θ} for all θ ⇒ E_h(s) = ξ(s+h) is in the HB class ⇒
  E_h ≠ 0 on Re s > ½. The HB theorem for entire functions of this growth class (Levin, Ch. VII) is **FROM MEMORY, so (⇒) is not yet
  load-bearing.** Lagarias §6 (CITED-READ) gives only the de Branges direction.

**What this repair buys.**
- It turns every zero-free half-plane Re s > ½ + h into an LP statement about an explicit one-parameter family, with an exact
  threshold: h_* = sup(β) − ½, up to Lemma F.
- Calibration: DH's and EP5's thresholds are their own strip widths (certified for DH's height-85.7 zero), and ζ's is ≤ 3/8 (R2.1).
- The question "prove A_{h,θ} ∈ LP for some h < 3/8" is exactly a new zero-free half-plane. Partial progress is meaningful at every h,
  unlike Λ, where Λ ≤ 0.2 holds without saying anything about β.

**Obstruction O2.3 (the faithfulness trade-off).**
- A faithful flow cannot be bounded unconditionally by Polymath15's method. That method needs n = 1 dominance at large heights:
  heat shifts the effective abscissa by (t/4)log x (Polymath15 Prop 9.1, CITED via R4).
- The cosh flow evaluates ζ at σ = ½ + h < 1 with no such shift; A_h(½+ix) = Re ξ(½ + h + ix) exactly (Lagarias p.5).
- **A regularising flow does not bound β (KT72); a faithful one is as hard to bound as the strip.**

### R2.3. Level 3: a flow that is both
**Repair (proposed, the most promising item in this memo).** Interpolate between the regularising and the faithful flows. Take
kernel multipliers m_{h,t}(u) = cosh(hu)·e^{tu²}, i.e. Lagarias averaging of H_t. This is a two-parameter universal-factor family.
1. For t > 0 the Gaussian gives large-height n = 1 dominance, so the Polymath15 barrier method applies. **Unconditional bound of
   the form t ≥ T(h)** (expected T(h) ↓ as h ↑).
2. For fixed t the cosh parameter is faithful up to the flow's contraction. **Converse of the form "off-line zero at distance D for H_t
   ⇒ (cosh_h·H_t) not LP for h < D_t(D)"**, with D_t → D as t → 0.

**What it needs.** An explicit inequality relating the region {(h,t) : cosh_h·H_t ∈ LP} to the strip of H_0. The corner (h,0) is
Lemma F. The edge (0,t) is the de Bruijn–Newman region.

**Why the fakes fail it.** At h = 0 the region is the dBN region (EP5: Λ > 0.26; DH: its own Λ_DH). At t = 0 it is the strip (DH:
h_c ≈ 0.295, certified above).

**Next concrete step.** With the Arb winding counts that are already working (1–17 s per box):
- map the certified boundary of {(h,t) : A_h(H_t) has no off-line zero near DH's ρ₀ = 0.8085 + 85.70i} on a grid;
- do the same for planted pairs in ξ;
- test whether the boundary curve satisfies a law such as h² + c·t = D² (a guess, from the quadratic model: heat adds −2t to the
  constant term, giving u² + h² + 2t − D²). If so, the region boundary is exactly computable from (D, t), and step 1's unconditional
  t-bound translates into an unconditional bound on h, i.e. on β.

The quadratic model already predicts the law **h² + 2t = D²**. It needs H_t computed with Arb on series: an integral representation
or the Polymath15 effective approximation. That is a half-day build, not done in this budget.

## R3. Repairs for C3 (Newman–Wu closure)

**Obstruction O3.** The Euler measures ν_p have exponential tails (not in class X), and their transforms have poles.

**Repair attempt.** Gaussian-damp each measure: ν_p^λ = e^{−λt²}ν_p. Then the tails are sub-Gaussian and the transform is entire.
- The transform is ν̂_p^λ(z) = Σ_k p^{−|k|/2} e^{−λk²log²p} e^{izk log p}.
- Member real-rootedness was not attempted numerically within budget.
- HEURISTIC: a trigonometric series Σ a_k cos(kw) with a_k = q^k e^{−λ′k²} is a theta-type function with non-real zeros (Jacobi
  ϑ₃ has none real), so members are not LP. The damping produces exactly LY-1's Curie–Weiss obstruction (F4).
- Status: open at level 1. **Next step:** Arb-count the zeros of ν̂_p^λ for p = 2, a few λ, in a strip.

## R4. Repairs for C4 (q → 1, F₁)

**Obstruction O4.** There are no members with known RH.

**Repair.** Look for an RH theorem for a modified q-zeta, e.g. the Lagarias average of ζ̂_q.
- Not attempted. The papers read do not even conjecture one.
- **Next step:** Arb-locate the zeros of KKW ζ_q for q = 0.9, 0.99 in 0 < σ < 1, |t| < 50. Watch for poles at 1 + 2πik/log q
  (declare them to `from_series`).

## R5. The single most promising repair and its next step

**R2.3, the faithful × regularising flow cosh_h·H_t.** Reasons:
- It is the only repair whose two corners are each certified.
  - Faithful corner: h_c/D ∈ (0.984, 1] for planted pairs, and (0.94, 0.97] for DH, all Arb-certified.
  - Regularising corner: Polymath15, CITED.
- It turns partial progress into zero-free half-planes, not into a Λ number.
- The fakes fail at their own strip widths.

**Next concrete steps, in order:**
- (i) Read Levin Ch. VII (the Hermite–Biehler theorem for entire functions) at source, to make Lemma F (⇒) load-bearing.
- (ii) Build an Arb evaluator for H_t on series and map the certified (h,t) boundary at DH's zero and at planted pairs. Test
  h² + 2t = D².
- (iii) If the law holds, state the converse lemma exactly and send it to bb.

Status of C1's homotopy (R1.1): open, with a clean calibration and a named level-2 obstruction (S(x) unbounded).

## Telperion statement layer (for the lead: leanlock build + Comparator; nothing here was built)

```lean
import Mathlib

/-- Lagarias factor inequality (strip version of Lagarias 2006, Lemma 2.1, one Hadamard factor). -/
theorem lagarias_factor_strict (β h σ y : ℝ) (hb : β < 1/2 + h) (hσ : 1/2 < σ) :
    (β - h - 1 + σ)^2 + y^2 < (β - h - σ)^2 + y^2 := by
  nlinarith [mul_pos (sub_pos.mpr hσ) (sub_pos.mpr hb)]

/-- de Branges / Lagarias Lemma 2.2, zero-location half: if |E(1 - conj s)| < |E s| on Re s > 1/2, then
    every zero of A(s) = E(s) + conj(E(1 - conj s)) lies on Re s = 1/2. -/
theorem hb_zero_on_line (E : ℂ → ℂ)
    (hE : ∀ s : ℂ, 1/2 < s.re → ‖E (1 - (starRingEnd ℂ) s)‖ < ‖E s‖)
    (s : ℂ) (hs : E s + (starRingEnd ℂ) (E (1 - (starRingEnd ℂ) s)) = 0) : s.re = 1/2 := by
  sorry -- for the lead: split on s.re > 1/2 / < 1/2; the second case applies hE at 1 - conj s

/-- Lemma P1 core (finite-product form): a universal-factor profile c * exp(α u²) * ∏ (1 + u²/z_k²) that is
    bounded on ℝ has α = 0 and no factors. -/
theorem universal_profile_bounded (c α : ℝ) (zs : List ℝ) (hc : 0 < c) (hα : 0 ≤ α)
    (hz : ∀ z ∈ zs, z ≠ 0) (M : ℝ)
    (hM : ∀ u : ℝ, c * Real.exp (α * u^2) * (zs.map (fun z => 1 + u^2 / z^2)).prod ≤ M) :
    α = 0 ∧ zs = [] := by
  sorry -- for the lead

/-- Quadratic model of cosh-faithfulness: ((u+h)^2 - D^2 + (u-h)^2 - D^2)/2 = u^2 + h^2 - D^2. -/
theorem cosh_quadratic_model (u h D : ℂ) :
    (((u + h) - D) * ((u + h) + D) + ((u - h) - D) * ((u - h) + D)) / 2 = u^2 + h^2 - D^2 := by
  ring
```
- `sorry` marks the bodies left to the lead. The statements are the deliverable.
- The `nlinarith` and `ring` bodies are expected to close but were not run.

conjecture1_proved = False.

---

# §N Repairs (Amendments 1–2), wave 2: the lead's four items (2026-10-31)

Appended on the lead's request. The earlier sections are unchanged; the pre-wave-2 copy is `scripts/memo_pre_wave2_a58fe3a2.md`. The
first Repairs addendum above (R1–R5, md5 a58fe3a2) already did part of this. This section answers the lead's items 1–4 one by one
and adds the new certificates.

New runs:
- s1_arb_wave2.py/.out: Arb (python-flint) rigorous moments, Jensen discriminants, pointwise Laguerre, and the cosh detection of
  β = 0.85.
- s1_polya_homotopy_chi5.py/.out: the twist control, float.
- Telperion `prove` JensenDeg2Turan.
- No lean or lake was run.

## N.1 C2: the cosh-flow threshold h_* with stronger Euler-product inputs

**(a) h_* as a function of the zero-free region (PROVED: Lemma S, R2.1).**
- If every zero has β ≤ ½ + D, then h_* ≤ D. This is the exact analogue of de Bruijn's t ≤ D²/2, but **linear in D**, not quadratic.
  Units: s-units, t = Λ/4, so in standard units this is Λ ≤ 2D² (bb N2).
- Inputs:
  - **OpenAI's Re s > 7/8** (kernel-checked; main.tex l.115, l.151): D = 3/8, so **h_*(ζ) ≤ 3/8**. Every primitive Dirichlet L gets the
    same, via Lagarias §5.
  - **Classical region** β ≤ 1 − c/log γ: there is no uniform strip, so the global bound stays h_* ≤ ½.
- Height-localised version (HEURISTIC sketch, not proved): Lagarias's product ∏_ρ r_ρ(s) has r_ρ < 1 for β < ½ + h and r_ρ > 1 only for
  violators. A violator at height γ moves log r(s) by at most C(2σ−1)/(t−γ)² away from it. The non-violators near t contribute
  ≍ −(2σ−1)·h·log t, from Riemann–von Mangoldt plus zero-density estimates.
  - So the off-line zeros of A_h can only sit within O(1/√(h log t)) of violators.
  - With the classical region, violators exist only at heights γ > exp(c/(½ − h)).
  - **Proposed lemma (statement only):** for h < ½, A_h has no off-line zeros below height exp(c′/(½ − h)).

**(b) Planted-zero detection.**
- Weng's SL(2) construction has a fixed detection threshold, set by the argument doubling (§2.2): it misses β = 0.85 and 1.15 and
  catches 1.6. A stronger input does not change it, because the construction is input-free.
- **Switching to the faithful family A_h moves detection all the way to 0.85.** Arb-CERTIFIED (s1_arb_wave2.out (W3)): a planted
  β = 0.85 (D = 0.35) pair at height 60 is visible for h < h_c, with **h_c ∈ (0.3445, 0.3500], so h_c/D ∈ (0.984, 1]**.
- Together with D = 0.10, 0.20, 0.30, 0.45 (s1_cosh_converse.out) and DH's real zero (h_c ∈ (0.29, 0.30], D = 0.3085), detection
  is at h_c ≈ D in all six certified cases.
- The DH exit between h = 0.2 and 0.3 is **Arb-certified** (s1_arb_certs*.out: count 1 at h = 0.2, 0.22, 0.24, 0.26, 0.28, 0.29;
  count 0 at h = 0.30, 0.40, 0.50). It is no longer a float result.

**(c) Bootstrap: does an h bound feed back into a zero-free region?**
- **The loop closes, but only as an identity.** Lemma F (family form, R2.2): {all A_{h,θ} on-line} ⇔ {no zeros in Re s > ½ + h}. Its
  (⇒) direction is FROM MEMORY (the Hermite–Biehler theorem; Levin Ch. VII, to be read). The single-θ member detects at h_c ≈ D
  (certified above).
- So any h bound IS a zero-free half-plane, and conversely. The loop gains nothing by itself. It needs an **independent** bound on h_*.
- **Where it breaks (PROVED reduction).** By de Branges/Lagarias (§6, p.18; and Lagarias Lemma 2.2's phase argument, p.7), the family
  statement at h equals monotonicity of the phase of ξ(½ + h + it). Its derivative is
  φ_h′(t) = Re(ξ′/ξ)(½ + h + it) = Σ_ρ (½ + h − β)/((½ + h − β)² + (t − γ)²), with B* = 0 (Lagarias p.4).
  - So an independent h bound is a proof that Re(ξ′/ξ) > 0 on Re s > ½ + h. That is the shifted form of Lagarias's 1999
    positivity criterion (cited by Suzuki 0802.0102 ref [5]; title only, not read).
  - The only unconditional tools for that positivity are the de la Vallée Poussin / Mertens 3–4–1 type inequalities. They use
    Λ(n) ≥ 0, i.e. the Euler product (ζ-specific: DH's and EP5's −F′/F coefficients have mixed signs, SEARCH-2 M2 §2 B2, COMPUTED there
    for EP5).
  - Those tools reach only σ > 1 − c/log t. **The bootstrap breaks exactly at the classical zero-free-region ceiling.** That is a
    named, long-standing wall, not a new one.
- **Level-2 attempt around it.** Use the faithful family's extra freedom θ. The positivity of φ_h′ need only hold on average over θ
  windows, since a single θ already detects at 0.984D.
  - The average of φ_h′ over t-windows of length ≍ 1/log t is the Riemann–von Mangoldt density, which is positive unconditionally. A
    windowed positivity therefore holds for every h > 0.
  - But the windowed statement only controls the zero count, not their location. This is the Q2 "positions, not counts" filter
    (project memory; CORE). **FAILS at level 2**, and the failure is named.

**Status N.1: PARTIAL.**
- PROVED: h_* ≤ D.
- CERTIFIED: faithful detection, h_c/D ∈ (0.94, 1] over six cases.
- The bootstrap loop is an identity, and breaks at the classical region's 3–4–1 ceiling.

## N.2 C1: a non-universal, ζ-specific operator

**(a) Local Euler-factor operators.**
- Attempt: T_p f(z) := (1 + 1/p − 2p^{−1/2} cos(z log p))·f(z). Equivalently, on kernels, Φ ↦ (1+1/p)Φ − p^{−1/2}(Φ(·+log p) +
  Φ(·−log p)). This is the symmetrised Euler factor 1/|E_p|² on the line, and T_p^{−1} removes it.
- **PROVED, it FAILS in both directions.**
  - The multiplier m_p(z) = 1 + 1/p − 2p^{−1/2}cos(z log p) has no real zeros; its minimum is (1 − p^{−1/2})² > 0. All its zeros lie
    on Im z = ±½. So T_p inserts non-real zeros: it maps LP out of LP.
  - T_p^{−1} creates poles at Im z = ±½: it does not stay entire.
  - As a kernel multiplier, T_p is not of Pólya's form φ(iz) ∈ LP (Newman–Wu Thm 2, CITED-READ), since its symbol has non-real zeros.
- **KT74 check.** m_p depends on z only through cos(z log p + θ_p) with θ_p = 0. A prime twist sends θ_p to an arbitrary angle and
  leaves the zero set's imaginary parts unchanged. So T_p is twist-equivariant: what it does to real-rootedness is KT74-invariant,
  and therefore ζ-blind.

**(b) Borcea–Brändén on the Bohr lift.**
- Attempt: lift Ξ_N to F(z₂, z₃, …) = Σ n^{−1/2} ∏ z_p^{v_p(n)} and use a multivariate stability preserver.
- **PROVED, it FAILS KT74.** Polydisc or half-plane stability is invariant under z_p ↦ e^{iθ_p}z_p in the polydisc case, which is the
  Lee–Yang form LY-1 used. So the preserver's conclusion is twist-invariant (KT74) and ζ-blind.
- To break the invariance, the archimedean variable would have to enter non-separably (the chirp θ(t)). R1 (dive 1) showed that
  escapes only through the finite window.

**(c) What does break twist-invariance (level 2): the R1.1 homotopy.**
- H_t = (1−t)ξ* + tΞ acts on Ξ itself, i.e. on the analytically continued completed function at the centre and on the critical line.
  It does not act on a log-n frequency sum, so KT74 does not apply to it.
- Twist sensitivity is visible in the data:
  - DH, a combination of twisted L(s, χ), breaks at its own zero;
  - **the twist control L(s, χ₅) passes** (s1_polya_homotopy_chi5.out: on (0, 100], 54 vs 54 sign changes, **no** negative critical
    points of ρ; base check Ξ*_{χ₅}(0) = 1.20246365958 = ∫Φ*);
  - ζ passes to height 1500.
- So the ζ-specific, non-universal operator that survives is **the base-specific homotopy, not an Euler-factor operator**. Its own
  level-2 obstruction is O1.2: S(x) is unbounded against a crystalline base.

**Status N.2: PARTIAL.**
- (a) and (b) FAIL, with proofs.
- (c) WORKS through height 1500 for ζ, and calibrates correctly on DH and χ₅.
- It must fail eventually by O1.2, so the target becomes the excursion bookkeeping (R1.3).

## N.3 C4: one concrete construction with known RH and a limit

**Construction (CITED-READ, KKS 1011.4583 p.2).** Lagarias–Suzuki's truncated Eisenstein periods
Z(s, τ) = e^{τ(s−1)} s ζ̂(2s) − e^{−τs}(s−1) ζ̂(2s−1). All their zeros are on Re s = ½ for every τ > 0. The parameter τ is the log of
the truncation height of the fundamental domain.

**The limit (PROVED by inspection).** Normalise: Z̃_τ(s) := e^{−τ(s−1)} Z(s,τ) = s ζ̂(2s) − e^{−τ(2s−1)} (s−1) ζ̂(2s−1).
- On Re s > ½, |e^{−τ(2s−1)}| = e^{−τ(2σ−1)} → 0. So Z̃_τ → s ζ̂(2s) locally uniformly there. **This is ζ up to the archimedean factor,
  at argument 2s.**
- On Re s < ½, the other renormalisation converges to (s−1) ζ̂(2s−1).

**Where the limit loses RH (PROVED).**
- Locally uniform convergence fails exactly on Re s = ½, where |e^{−τ(2s−1)}| ≡ 1. That is precisely the line carrying all the members'
  zeros.
- Hurwitz therefore applies only on Re s > ½ and Re s < ½, where the limits are zero-free unconditionally:
  - zeros of ζ̂(2s) sit at Re s = β/2 < ½;
  - zeros of ζ̂(2s−1) sit at Re s = (1+β)/2 > ½.
- So the members' RH transfers to nothing. **The convergence locus is the complement of the members' zero line.** This is SEARCH-2's FF
  identity ("convergence half-plane = zero-free half-plane") in a third guise.

**Level-2 attempt.** Choose a family whose zero line is the limit's critical line Re s = ¼, i.e. pair ζ̂(2s) with a copy reflected
about ¼.
- **PROVED, it FAILS.** The members' FE must be s ↦ 1 − s (it comes from the Eisenstein FE, KKS p.2: "derives Z(s,τ) = Z(1−s,τ)
  automatically"). So the HB line is forced to Re s = ½.
- A copy reflected about ¼ is ζ̂(1 − 2s), i.e. ζ̂(2s) itself. The pair collapses: Z = (s + c(s))ζ̂(2s), whose zeros are ζ's. Its RH is
  RH (F7).

**Combination-wave pairing (for X0's matrix).**
- FF-1's asset: in function fields, Weng's rank-n zetas have a genuine RH theorem tied to geometry. Weng–Zagier for elliptic curves:
  Shi 2511.06729 Thm 8, p.7, "comes from a much stronger estimate of the linear coefficient … Atiyah bundles". Asymptotic RH in genus 2:
  Thm 20.
- Over ℚ, the same objects' RH is "free" by archimedean dominance (KKS §6).
- **Proposed pairing:** blocker (S1-C4: RH-known members over ℚ are archimedean-dominated and their limits lose RH) × asset (FF-1: in
  F_q the rank-n RH is proved from moduli of semistable bundles, i.e. geometry, not dominance).
- **Question for X0:** is there an arithmetic analogue of the semistable-bundle input over ℚ that forces Weng-type RH by geometry, not
  dominance? A candidate is Weng's semistable-lattice volumes and the "parabolic reduction conjecture" (KKS p.3, CITED-READ). If so, its
  Weng zetas would carry ζ-specific RH content.

**Status N.3: FAILS** at both levels, with the failure located: the convergence locus equals the complement of the zero line, and the
HB line is forced by the FE. One pairing is proposed for the combination wave.

## N.4 Liu–Mao side result: a strengthened property that DH fails

**(a) Coefficient-side candidates.**
- Higher Turán uniform in degree is Pólya's full Jensen criterion at shift 0, i.e. RH (F7). DH fails it only at degree of order 10³–10⁴
  (Farmer dispersal, R4).
- Fixed-degree Jensen or Turán windows are DH-shared (R4 C-J).
- Arb-CERTIFIED (W1, s1_arb_wave2.out), on the diagonal ratio λ of C1:
  - ζ: degree-2 discriminant λ₁² − λ₀λ₂ = −1.5227362 ± 3e−8 < 0, and degree-3 discriminant = −19.756488 < 0. Both are non-real.
  - **DH:** degree-2 discriminant = +0.0079918831 > 0 (real roots), and degree-3 discriminant = −0.00074712734 < 0 (non-real).
  - This settles the §2.1 float statement exactly.
  - Telperion `prove` emitted the orthant form of the degree-2 positivity, theorem `JensenDeg2Turan.jensendeg2turan`:
    0 ≤ d + b² + 2bcx + c²x² for b, c, d, x ≥ 0. The substantive part is the Arb sign. Telperion's `prove` works only on the
    nonnegative orthant, so the all-real-x version is given in the statement layer.

**(b) Point-side candidate: the pointwise Laguerre inequality** L₁(x) = Ξ′(x)² − Ξ(x)Ξ″(x) ≥ 0 on ℝ. This is necessary for LP.
- It is local: an off-line pair a ± ib adds +2/b² to −(log Ξ)″ at x = a, against −Σ 1/(x − x_k)² from the nearby real zeros.
- **Arb-CERTIFIED (W2):**
  - **DH: L₁ < 0 at all 11 grid points x ∈ [85.45, 85.95]**, step 0.05; for example L₁(85.65) = −7.7655e−57 ± 1.4e−62. That is
    exactly over its off-line zero.
  - ξ: L₁ > 0 at all 61 grid points of [85, 88].
  - So **the pointwise Laguerre inequality is a strengthened property that DH fails and Liu–Mao's coefficient property does not
    see.**
- **Its obstruction (HEURISTIC).** First-order pointwise Laguerre only detects off-line zeros with b ≲ c/d(x), where d(x) = log(x/2π)/2π
  is the zero density. Far-off-line zeros at large height can hide.
- **Repair (level 2):** the higher pointwise Laguerre inequalities L_n(x) (Csordas–Varga's family; FROM MEMORY) widen the detection
  radius. All orders together are RH.
- **Next step:** certify L₂ for DH at a planted far-off pair (b ≈ 0.45 at height 60, s1_cosh_converse-style), and measure detection
  radius against order n. Read Wang–Yang 2024 (Liu–Mao ref [28], "Laguerre inequalities … for the Riemann Xi-function", title only)
  to see what is proved unconditionally.

**Status N.4: PARTIAL.** A DH-failing strengthened property is found and certified: pointwise Laguerre near the line. A global form
is RH.

## N.5 Telperion statement layer, wave 2 (for the lead; not built)

```lean
import Mathlib

/-- Lemma P2, finite-product core: a coefficient sequence lam k = sum_j C(k,j) sigma^(k-j) * j! * g_j, from
    phi(w) = e^{sigma w} * g(w) with g a polynomial with nonneg coefficients and g_0 > 0, that tends to a finite
    nonzero limit, has sigma = 1 and g constant. -/
theorem multiplier_limit_const (σ : ℝ) (hσ : 0 ≤ σ) (g : ℕ → ℝ) (N : ℕ)
    (hg : ∀ j, 0 ≤ g j) (hg0 : 0 < g 0) (hgN : ∀ j, N < j → g j = 0)
    (L : ℝ) (hL : L ≠ 0)
    (hlim : Filter.Tendsto
      (fun k : ℕ => ∑ j ∈ Finset.range (N + 1), (Nat.choose k j : ℝ) * σ ^ (k - j) * (Nat.factorial j : ℝ) * g j)
      Filter.atTop (nhds L)) :
    σ = 1 ∧ ∀ j, 1 ≤ j → g j = 0 := by
  sorry -- for the lead

/-- Degree-2 Jensen/Turán, all real x: lam2 > 0 and lam0*lam2 > lam1^2 imply lam0 + 2 lam1 x + lam2 x^2 > 0. -/
theorem jensen_deg2_pos (l0 l1 l2 x : ℝ) (h2 : 0 < l2) (hT : l1 ^ 2 < l0 * l2) :
    0 < l0 + 2 * l1 * x + l2 * x ^ 2 := by
  nlinarith [sq_nonneg (l2 * x + l1)]

/-- Cosh-faithfulness, quadratic model with heat term (predicted boundary h^2 + 2t = D^2). -/
theorem cosh_heat_quadratic (u h D t : ℂ) :
    (((u + h) ^ 2 - D ^ 2 + 2 * t) + ((u - h) ^ 2 - D ^ 2 + 2 * t)) / 2 = u ^ 2 + (h ^ 2 + 2 * t - D ^ 2) := by
  ring
```
- The `jensen_deg2_pos` body is expected to close with the given hint, but it has not been run.
- The heat term in `cosh_heat_quadratic` encodes e^{−t∂²}(u² − D²) = u² − D² + 2t, so the off-line ⇔ h² + 2t < D² prediction is the
  sign of the constant.

## N.6 Most promising repair (unchanged from R5, now with more certificates)

**R2.3, the two-parameter flow cosh_h·H_t.**
- Its faithful edge is now certified in six cases (h_c/D ∈ (0.94, 1]).
- The bootstrap analysis in N.1(c) shows why the regularising parameter t is needed: on its own, the faithful edge ends at the 3–4–1
  ceiling.
- **Next concrete step:** an Arb evaluator for H_t on series (Polymath15's effective approximation, or direct theta-integral
  quadrature in acb), then the certified (h,t) boundary at DH's zero and at planted pairs, to test h² + 2t = D².

conjecture1_proved = False.

---

# §N+1 The h-side question, Lemma F proved, and the measured (h,t) boundary (2026-10-31)

This section answers the lead's two messages on R2.3: "continue (i), (ii)"; "is there an h-side mechanism"; and the CE-1 Erratum 1 trap.
The earlier sections are unchanged; the pre-edit copy is `scripts/memo_pre_hside_9a1903f8.md`.

New runs:
- s1_two_param.py with outputs _A/_B/_C/_D1/_D2.out: float; Gauss–Hermite with 48 nodes; Newton continuation of the planted zero.
- s1_arb_heat.py/.out and s1_arb_heat2.out: an Arb winding count (Telperion `rigorous_winding`) of the heat-flowed planted function.
  The integral over |y| ≤ 3 is enclosed by `acb.integral`. **The tail |y| > 3 is not enclosed**: it is a Gaussian weight < e^{−64} times
  polynomial growth, i.e. HEURISTIC.
- No lean or lake was run.

## 1. Lemma F, proved without Levin

**Step (i), the source.** Levin, Ch. VII is a book that is not reachable through the alphaXiv tools (searched twice). Kozhan–Tyaglov,
arXiv 2302.07018 (CITED-READ pp.1–3), states only the polynomial Hermite–Biehler theorem (Thm 2.4). So I proved the needed direction
directly. The argument is elementary, and it is stronger than the HB route: it needs no growth class.

**Lemma F (PROVED).**
- Setup: let E be entire and not identically 0. Put E^#(s) := conj(E(1 − s̄)) and A_θ := e^{iθ}E + e^{−iθ}E^#, for θ ∈ ℝ. Let
  H = {Re s > ½}.
- Assume (i): |E^#(s₀)| < |E(s₀)| for some s₀ ∈ H.
- Claim: if, for every θ, every zero of A_θ lies on Re s = ½, then |E^#| < |E| on all of H, and E has no zeros in H.

*Proof.*
- Let Z be the zeros of E in H. Z is discrete, so H∖Z is open and connected, and R := E^#/E is holomorphic on it.
- If |R(s)| = 1 at some s ∈ H∖Z, write R(s) = −e^{2iθ}. Then A_θ(s) = e^{−iθ}E(s)(e^{2iθ} + R(s)) = 0, an off-line zero, which is a
  contradiction.
- So the continuous function |R| never takes the value 1 on the connected set H∖Z. By (i), |R| < 1 everywhere on H∖Z.
- At z ∈ Z:
  - if E^#(z) = 0, then A_θ(z) = 0 for every θ, an off-line zero, a contradiction;
  - otherwise |R| → ∞ near z, which contradicts |R| < 1.
- So Z = ∅. ∎

**Application to E_h(s) = ξ(s + h), h > 0.**
- Condition (i) holds at real s₀ = σ > ½, PROVED as follows. Ξ(−ix) = ξ(½ + x) = Σ b_k x^{2k}/(2k)! with b_k > 0 (Φ > 0, Newman–Wu p.5,
  CITED-READ). So ξ(½ + x) is even and strictly increasing in |x|. By the FE, |E^#(σ)| = ξ(1 − σ + h) = ξ(σ − h) < ξ(σ + h) = E(σ),
  because |σ − h − ½| < σ + h − ½.
- With Lemma S (R2.1) for the converse:

> **{∀θ: all zeros of A_{h,θ} on Re s = ½} ⇔ {ξ(s) ≠ 0 for Re s > ½ + h}.** Hence the family threshold is
> **h_* = sup_ρ β − ½ exactly (PROVED).**

- (⇐) is Lemma S, strict for zeros with β < ½ + h. A zero with β = ½ + h exactly gives a zero of E on the line, which is a zero of every
  A_θ on the line, so it is allowed.
- The single-θ member is "almost" this: Arb-certified h_c/D ∈ (0.94, 1] (§N.1).

**Generalisation (PROVED, same proof; wording corrected per bb REVIEW_S1 R1).**
- For any entire E with property (i): the whole family {A_θ} is on-line ⇔ (E zero-free on H **and** |E^#| < |E| on H).
- With E(s) = ξ(s + g(s)) for an analytic shift g, this gives (⇒): family on-line ⇒ ξ zero-free on the image domain {s + g(s) : Re s > ½}.
- The converse needs |E^#| < |E| on H as an extra hypothesis. For non-constant g that does not follow from zero-freeness. For g ≡ h
  it does, by Lemma S.

## 2. Is there an h-side mechanism? What the h-flow has, and what it lacks

**What the h-flow has that the t-flow lacks.**
- (1) **Exactness** (Lemma F): h_* = sup β − ½, with no loss in either direction. The t-flow has only t ≤ D²/2 in s-units (Λ ≤ 2D² in standard units; bb N2), and no converse (CE-1
  Erratum 1, ce1/PLAN.md l.3–10, CITED: H₀ = z⁴ − 1 has y₀ = 1 but Λ = √3/6; Polymath15 Rem 9.4).
- (2) **Monotonicity in h**: the zero-free half-planes are nested. This is de Bruijn's monotonicity, for free.
- (3) A canonical HB/de Branges structure for every h > h_* (Lagarias §6, CITED-READ).

**What it lacks: a large-height regime.**
- Polymath15's unconditional Λ ≤ 0.22 rests on n = 1 dominance at large x. The heat shifts the effective abscissa of the Dirichlet
  series by ≍ t log x (Polymath15 eq. (21), CITED via R4; in this memo's normalisation the shift is ≈ t·log(x/2π) up to a constant).
  So at x ≥ exp(C/t) the members are in the absolute-convergence regime.
- The h-flow's shift is the constant h: A_h(½ + ix) = Re ξ(½ + h + ix) exactly (Lagarias p.5).
- There is no height at which the h-side becomes easy without a zero-free region. A barrier argument "start at h = ½ (Euler), then
  continue down" is, by Lemma F, exactly "push the zero-free half-plane leftward". At finite height that is zero verification; at large
  height it is the open problem.
- **Attempt, level 1: FAILS, at a named step** (large-height dominance is absent).

**Level 2: borrow large-height dominance from the t-flow (the two-parameter flow F_{h,t}).**
- **Unified form (PROVED).** For a symmetric law Y, f ↦ E[f(z + iY)] has kernel multiplier E[e^{uY}]. In the s-variable it is
  averaging over horizontal shifts, F(s) = E[G(s − Y)].
  - Y = ±h gives cosh(hu), i.e. Lagarias.
  - Y ~ N(0, 2t) gives e^{tu²}, i.e. de Bruijn.
  - Y = ±h + N(0, 2t) gives F_{h,t}.
  - A quadratic factor u² − D² becomes u² − D² + Var(Y) = u² − D² + h² + 2t. So the isolated-pair law is h² + 2t = D².
- **Measured boundary (planted pair, D = 0.3; t_c = absorption time).**

| height γ | h = 0 | h = 0.15 | h = 0.25 | second sample (γ + 0.6), h = 0 |
|---|---|---|---|---|
| 20 | 0.0416 | 0.0301 | 0.0082 | 0.0358 |
| 85 | 0.0309 | 0.0203 | 0.0045 | 0.0391 |
| 300 | 0.0265 | 0.0164 | 0.0027 | 0.0362 |
| 1000 | 0.0269 | 0.0169 | 0.0031 | 0.0338 |
| 1e5 | (run stopped at the 30-minute budget, no result) | — | — | — |
| 10⁶ (γ = 10⁶ + 0.3) | **0.0207** | — | — | — |
| pair law (D² − h²)/2 | 0.0450 | 0.0338 | 0.0138 | 0.0450 |

- **Arb-enclosed brackets** (h = 0; tail heuristic as stated):
  - γ = 85: count 1 at t = 0.025 and 0 at t = 0.035, so t_c ∈ (0.025, 0.035];
  - γ = 300: count 1 at t = 0.020 and 0 at t = 0.032, so t_c ∈ (0.020, 0.032];
  - γ = 1000: count 1 at t = 0.020 (the upper side was not finished inside the 30-minute budget).
- The h-side at t = 0: h_c/D ∈ (0.984, 1] at γ = 60 for D = 0.10, 0.20, 0.30, 0.35, 0.45, and (0.940, 0.973] for DH's zero at γ = 85.7.
  All Arb-CERTIFIED.

**Reading.**
- (a) **The t-side absorption time is below the pair law and depends on local configuration.** It is 0.59–0.93 of D²/2 at heights
  ≤ 1000, and the spread between two nearby plantings (γ, γ + 0.6) is comparable to the height trend. Over 20 ≤ γ ≤ 1000 the clean
  1/log x shrink the lead predicted is not resolved: the mean zero spacing there (5.4 down to 1.24) is still ≫ D = 0.3, so the
  isolated-pair regime dominates. At γ = 10⁶ (spacing ≈ 0.53) the single sample gives t_c = 0.0207 = 0.46 × D²/2, below every sample at ≤ 1000 (0.026–0.042). That is **consistent with the predicted slow (∝ 1/log-type) shrink, but it is one planting, so the law is not established.**
- (b) **The h-side stays at h_c ≈ D**, certified. So the two flows separate exactly as the lead's warning says: faithful in h, lossy in t.
- (c) **Mixed points.** At h = 0.25 the absorption time is far below (D² − h²)/2: ratio 0.19–0.60, smaller at greater height. The
  cosh-moved zero, already at distance ≈ √(D² − h²) ≈ 0.17 (pair model), is then absorbed by heat at the faster, configuration-dependent
  rate. **The boundary h² + 2t = D² holds only for the isolated pair.** For ζ it bends toward the h-axis, and more strongly with height.

**Does a t-side bound transfer to an h-side bound and back with a gain? Answer: no; the transfer is circular. PROVED-in-structure,
HEURISTIC in constants.**
- **"δ-conservation".** Write δ(h,t,x) := h + κ(x)·t, the effective horizontal shift of F_{h,t} at height x, with κ(x) ≍ log x
  asymptotically (Polymath15's shift). Then:
  - (α) F_{h,t} is unconditionally easy at height x exactly when δ > ½ (absolute convergence; KKL / Polymath15 n = 1 dominance);
  - (β) F_{h,t} detects off-line zeros at height x exactly when D > δ (faithfulness; Lemma F at t = 0, and §2's data at t > 0).
- **The easy region and the blind region are the same region.** So:
  - a t-side bound (Polymath15 Λ ≤ 0.2, or our Λ_χ ≤ 9/32) transfers to the h-side as "no zeros with D > δ(0, Λ, x)". At large x that
    is trivial, since κ(x)Λ → ∞;
  - transferring back gives nothing beyond what went in.
- The loop is **lossless in δ and therefore circular**. Every unconditional t-side bound is, at large heights, the statement δ > ½ (the
  Euler product), plus finite zero verification below it. That is exactly Polymath15's architecture: numerics to X, then asymptotics.
- **Generalisation of the trap (PROVED in the HB setting by Lemma F's (⇒), which needs only (i); bb R1).** If a height-weighted HB
  family E(s) = ξ(s + g(s)) is on-line, then ξ is zero-free on {s + g(s)}. If the family is "easy at large heights", that image domain already lies,
  at large heights, inside a known zero-free region. **A height-weighted cosh flow with h ∝ log x (the lead's question) therefore
  reproduces the trivial region exactly.** With h ∝ 1/log x it becomes RH-strength at large heights, with no ease.

**Level 3: is there an LP-preserving operator that regularises without an effective horizontal shift?** Classification by growth
(PROVED from Pólya's Thm 2, Newman–Wu p.6, CITED-READ). Universal factors are φ(u) = c u^{2m} e^{αu²} ∏(1 + u²/z_k²), with α ≥ 0 and
Σ z_k^{−2} < ∞. **Corrected per bb REVIEW_S1 R2:** the three cases below are NOT exhaustive. The α = 0 infinite products of order
ρ ∈ (1, 2], or of order 1 and infinite type (z_k ~ k^{1/2+ε} is allowed), induce an unbounded but sub-logarithmic shift ~ (log x)^{ρ−1}
(HEURISTIC, bb's estimate). The exhaustive statement is a **dichotomy by the induced shift**:
- **bounded shift** (finite exponential type, polynomial type included): faithful, never easy;
- **unbounded shift** (everything else, Gaussian the fastest): eventually easy and blind, by level (2).

The original three examples, kept for reference:
- **polynomial-type** (α = 0, finitely many factors): differential operators ∏(1 − D²/z_k²). No shift, and no large-height ease: this
  is Farmer's "differentiation loses information" (R4, CITED-READ);
- **exponential-type** (α = 0, infinite products of finite exponential type, e.g. cosh): a bounded horizontal shift. Faithful, with no
  ease;
- **Gaussian-type** (α > 0): a shift growing like α log x. Ease, but no faithfulness.

So within universal factors, no class both eases and stays faithful (by the dichotomy; the intermediate classes fall under level (2)). Vertical (real-direction) smoothing is backward heat, φ(u) = e^{−cu²}, which is
not a universal factor. **FAILS at level 3** within linear LP-preservers.

Remaining escape (proposal, not attempted): a non-universal, ζ-specific operator that is easy at large heights without a horizontal
shift. The only one on record that is ζ-specific and non-universal is the base-specific homotopy of R1.1. It is easy at no height,
but it is twist-sensitive and calibrated (DH breaks at its zero; χ₅ passes).

## 3. Status lines

- **(i) Lemma F (⇒) and the source: WORKS** (PROVED here, elementary, no Levin needed; h_* = sup β − ½ exactly). Next: bb review of
  the proof; a Lean statement is below.
- **(ii) The certified (h,t) boundary at planted pairs and DH: PARTIAL.**
  - The h-edge is certified.
  - The t-edge is float, with Arb-enclosed brackets at γ = 85 and 300 (heuristic tail).
  - The law h² + 2t = D² holds only for the isolated pair. Measured t_c is 0.59–0.93 × D²/2, configuration-dependent, and bends toward
    the h-axis at mixed points.
  - Next: average t_c over ≥ 10 plantings per height at 10³, 10⁵ and 10⁶ to resolve the asymptotic law; close the Arb tail bound.
- **The h-side mechanism question: FAILS at three levels, each failure named.**
  - (1) no large-height regime;
  - (2) δ-conservation makes the t→h transfer circular;
  - (3) the universal-factor classification has no class that both regularises and is faithful.
  - Next: the only open escape is a non-universal operator; the R1.1 homotopy is the candidate. The direct question for it is whether
    its excursions at large height can be controlled by something other than zero information. That is the bookkeeping target of R1.3.

## 4. Telperion statement layer, addendum (for the lead; not built)

```lean
import Mathlib

/-- Lemma F (⇒), elementary form: if every member of the family e^{iθ}E + e^{-iθ}E^# has its zeros on Re s = 1/2,
    and |E^#| < |E| somewhere in Re s > 1/2, then E has no zeros in Re s > 1/2. -/
theorem family_online_implies_zero_free (E : ℂ → ℂ) (hE : Differentiable ℂ E)
    (hfam : ∀ θ : ℝ, ∀ s : ℂ,
      Complex.exp (θ * Complex.I) * E s
        + Complex.exp (-(θ * Complex.I)) * (starRingEnd ℂ) (E (1 - (starRingEnd ℂ) s)) = 0 → s.re = 1/2)
    (s₀ : ℂ) (hs₀ : 1/2 < s₀.re) (hlt : ‖E (1 - (starRingEnd ℂ) s₀)‖ < ‖E s₀‖) :
    ∀ s : ℂ, 1/2 < s.re → E s ≠ 0 := by
  sorry -- for the lead: connectedness of {Re s > 1/2} minus the zero set + intermediate value for ‖R‖

/-- Variance law for symmetric horizontal averaging of a quadratic factor (isolated-pair boundary h^2 + 2t = D^2):
    E[(u + i Y)^2] = u^2 - Var Y with Y = ±h + N(0,2t), Var Y = h^2 + 2t. Written as the finite identity. -/
theorem pair_variance_law (u h D v : ℝ) :
    ((u + h) ^ 2 - D ^ 2 + (u - h) ^ 2 - D ^ 2) / 2 + v = u ^ 2 + h ^ 2 + v - D ^ 2 := by
  ring
```

conjecture1_proved = False.

---

# FINAL: consolidated ledger, statement layer, and the open escape (2026-10-31)

This closes the memo for bb. Every earlier section is unchanged; the pre-final copy is `scripts/memo_pre_final_d712727e.md`.
conjecture1_proved = False. Nothing here is progress on RH.

## F.1 Obstruction | workaround | outcome | next (the whole memo)

Labels in the Outcome column:
- **CERT** = Arb-certified, via Telperion `arb_winding` or python-flint balls.
- **CERT*** = Arb-enclosed, but with a heuristic Gaussian tail.
- **FLOAT** = mpmath, non-certified.

| # | Obstruction | Workaround attempted | Outcome | Next |
|---|---|---|---|---|
| C1 / P1 | Pólya universal factors are constant or unbounded, so Ξ ≠ U[ξ*] for any universal U | Thinner base K = Φ/m | FAILS: this is "RH with room"; the Gaussian part contradicts Rodgers–Tao | — |
| C1 / P2 | A positive multiplier sequence with a finite limit is constant | Diagonal transfer λ_k = b_k/b*_k | FAILS. CERT: Jensen deg 2 and 3 non-real for ζ; deg 3 non-real for DH | — |
| R1.1 | Universality | Base-specific segment homotopy H_t = (1−t)ξ* + tΞ; Lemma H (collisions = negative critical points of Ξ/ξ*) | WORKS (FLOAT): ζ has none to height 1500; χ₅ has none to 100; DH has exactly one, at its off-line zero (x = 85.68, t_c = 0.845) | §F.3 |
| R1.1 → O1.2 | Under no collisions, \|N_Ξ − N_ξ*\| ≤ 1 against an unbounded S(x) (Selberg; FROM MEMORY) | Base tracking S (H_{t≥0.2}, A_{h≥½}, Weng) | FAILS: every known real-rooted ξ-derived base is crystalline at large height (meta-obstruction M) | — |
| R1.3 | Collision-free paths impossible; chaining lands on dBN (Λ ≤ 0 = RH) | Excursion bookkeeping, not avoidance | OPEN | §F.3 |
| N.2(a) | — | Local Euler-factor operators T_p | FAILS (PROVED): they insert non-real zeros or poles, and are twist-equivariant (KT74) | — |
| N.2(b) | — | Borcea–Brändén on the Bohr lift | FAILS (PROVED): polydisc stability is rotation-invariant (KT74) | — |
| C2 / O2.1 | Weng / Lagarias–Suzuki use the Euler product only through "no zeros with β ≥ 1"; DH-blind at low height | Planted-zero toy | Weng is blind to β = 0.85 and 1.15 and sees 1.6 (CERT at γ = 60 for β = 1.15 and 1.6 only; β = 0.85 is FLOAT; bb N3) | — |
| R2.1 | Weak input | Lemma S: zeros with β ≤ ½ + D give h_* ≤ D (Telperion `prove` factor) | WORKS (PROVED): h_*(ζ) ≤ 3/8 under OpenAI's 7/8; also for every primitive L | bb |
| R2.2 / O2.2 | Is h_* only a post-processor (like Λ, KT72)? | Faithfulness test | WORKS. CERT: h_c/D ∈ (0.984, 1] for D = 0.10, 0.20, 0.30, 0.35, 0.45; DH (0.940, 0.973]; DH exit h ∈ (0.29, 0.30] | — |
| Lemma F | Converse needed the HB theorem (Levin, unreachable) | Direct proof: connectedness plus \|E^#/E\| ≠ 1 | WORKS (PROVED): h_* = sup β − ½ exactly; also for any ξ(s + g(s)) | bb review |
| N.1(c) | Bootstrap h ↔ zero-free | Shifted Lagarias positivity, Re ξ′/ξ > 0 | FAILS: the loop is an identity, and breaks at the 3–4–1 ceiling σ > 1 − c/log t | — |
| N.1(c) L2 | 3–4–1 ceiling | Windowed positivity over θ / t | FAILS: it controls counts, not positions (the Q2 filter) | — |
| §N+1 L1 | h-flow has no large-height regime | Barrier "start at h = ½, go down" | FAILS: equals pushing the zero-free half-plane left | — |
| §N+1 L2 | No large-height ease | Two-parameter F_{h,t} (variance law Var Y = h² + 2t) | FAILS by δ-conservation: the easy region is the blind region; t→h is lossless in δ, hence circular. Measured t_c (FLOAT, CERT* at 85 and 300) = 0.59–0.93 × D²/2 at ≤ 10³, 0.46 at 10⁶; the boundary bends toward the h-axis | average ≥ 10 plantings per height |
| §N+1 L3 | Within linear LP-preservers | Pólya growth dichotomy by induced shift (bounded = faithful, never easy; unbounded = eventually easy, blind); corrected from "trichotomy" per bb R2 | FAILS (PROVED structure; the shift rates are HEURISTIC): no universal factor both eases and is faithful | non-universal operators only (§F.3) |
| C3 / O3 | Euler measures ν_p not sub-Gaussian, transforms not entire | Gaussian damping e^{−λt²}ν_p | OPEN level 1 (HEURISTIC: theta-type non-real zeros, F4) | Arb-count ν̂_p^λ zeros, p = 2 |
| C4 / O4 | No members with RH that converge to ζ | Lagarias–Suzuki Z(s,τ) → sζ̂(2s) | FAILS (PROVED): convergence fails exactly on the members' zero line | — |
| C4 L2 | Line placement | Reflect the family about Re s = ¼ | FAILS (PROVED): the FE forces the line to ½; the reflected copy collapses to RH | X0 pairing: FF-1 Weng–Zagier geometry |
| C4 (q, F₁) | No q-zeta RH; no absolute zeta of Spec ℤ | Not attempted | OPEN | Arb-locate KKW ζ_q zeros, q = 0.9, 0.99 |
| Liu–Mao | Infinite log-concavity is DH-shared (FLOAT to L¹⁰) | Pointwise Laguerre L₁ = Ξ′² − ΞΞ″ | WORKS locally. CERT: DH has L₁ < 0 at all 11 grid points of [85.45, 85.95]; ξ has L₁ > 0 on [85, 88]. HEURISTIC limit: detection radius ≈ spacing | L₂ detection radius; read Wang–Yang 2024 |
| §G.1 | Collisions are only located, not bookkept | Lemma H′: pairs leave at negative local MAXIMA of ξ/ξ* and return at negative local MINIMA; ER: P(X) = M(X) | PROVED (ledger: #off-line pairs = P − M, under CH) | prove CH |
| §G.2 | First ζ collision | Direct scan 1500 → 10⁴ (grid 0.05), plus a Lehmer-pair fine check | FLOAT: none on (0, 10⁴] (≈ 10,100 zeros); the Lehmer pair at 7005 is a harmless positive bump (+0.0045) | Pólya–Rosser scan (§G.7) |
| §G.3–4 | Calibration of ER | Certified collision boxes, Newton excursion tracking on DH and EP5; χ₅ control | CERT (Bessel-K ξ*, no heuristic tail): DH 0→1 on t ∈ (0.80, 0.85], EP5 0→1 on (0.68, 0.72]; FLOAT tracking: every departure (DH 1, EP5 7) lands on a fake's off-line zero and never returns; ledger balances (54 − 39 = 2·7 + 1); χ₅ P = M = 0 | — |
| §G.5 | (c): is ER weaker than RH? | Variant hierarchy | ER-global ⇔ RH (PROVED under CH; F7). ER-density ⇔ "100% on the line" (weaker, open). ER-local is stronger than RH. ER-vacuous is eventually false (O1.2) | a pairing mechanism (open) |
| §G.7 | First ζ excursion beyond 10⁴ | Pólya–Rosser rule (Z at ξ*-zeros plus quartiles; count-type events only) | FLOAT: no count-type event on [10⁴, 15620.8] ∪ [19000, 23143.8] (12,163 ξ*-intervals); N_Ξ − N_ξ* ∈ [0, 1]; gap [15620.8, 19000] not scanned (one 30-min job, 2 cores) | scan the gap, then beyond 2.3·10⁴ (≈ 0.3 s per zero) |

## F.2 Telperion statement layer, consolidated (for the lead: leanlock build + Comparator; nothing here was built)

- **Emitted by Telperion `prove`** (pure-Python, from research-main 49f930b):
  - `LagariasShiftFactor.lagariasshiftfactor`, which states 0 ≤ 4*p*q;
  - `JensenDeg2Turan.jensendeg2turan`, which states 0 ≤ d + b² + 2bcx + c²x² on the orthant.
  - Both have the generated `ring` + `positivity` bodies, as printed in the earlier sections.
- **Hand-written statements (10, including §G's homotopy_double_zero_iff):**
  - `sorry` marks the bodies left to the lead.
  - bb (REVIEW_S1 §7) found the first 9 TRUE as written.
  - The bodies that are not `sorry` (`nlinarith`, `ring`) are expected to close, but were not run.

```lean
import Mathlib

/-! S1 (DQ-1 dive 2) statement layer. conjecture1_proved = False. -/

/-- (R2.1, Lemma S, one Hadamard factor) Lagarias factor inequality, strip version. -/
theorem lagarias_factor_strict (β h σ y : ℝ) (hb : β < 1/2 + h) (hσ : 1/2 < σ) :
    (β - h - 1 + σ)^2 + y^2 < (β - h - σ)^2 + y^2 := by
  nlinarith [mul_pos (sub_pos.mpr hσ) (sub_pos.mpr hb)]

/-- (R2.1) de Branges / Lagarias Lemma 2.2, zero-location half. -/
theorem hb_zero_on_line (E : ℂ → ℂ)
    (hE : ∀ s : ℂ, 1/2 < s.re → ‖E (1 - (starRingEnd ℂ) s)‖ < ‖E s‖)
    (s : ℂ) (hs : E s + (starRingEnd ℂ) (E (1 - (starRingEnd ℂ) s)) = 0) : s.re = 1/2 := by
  sorry

/-- (Lemma F, ⇒; §N+1) every family member on-line + one point with |E^#| < |E| ⇒ E zero-free on Re s > 1/2. -/
theorem family_online_implies_zero_free (E : ℂ → ℂ) (hE : Differentiable ℂ E)
    (hfam : ∀ θ : ℝ, ∀ s : ℂ,
      Complex.exp (θ * Complex.I) * E s
        + Complex.exp (-(θ * Complex.I)) * (starRingEnd ℂ) (E (1 - (starRingEnd ℂ) s)) = 0 → s.re = 1/2)
    (s₀ : ℂ) (hs₀ : 1/2 < s₀.re) (hlt : ‖E (1 - (starRingEnd ℂ) s₀)‖ < ‖E s₀‖) :
    ∀ s : ℂ, 1/2 < s.re → E s ≠ 0 := by
  sorry

/-- (Lemma P1 core) a bounded universal-factor profile is constant. -/
theorem universal_profile_bounded (c α : ℝ) (zs : List ℝ) (hc : 0 < c) (hα : 0 ≤ α)
    (hz : ∀ z ∈ zs, z ≠ 0) (M : ℝ)
    (hM : ∀ u : ℝ, c * Real.exp (α * u^2) * (zs.map (fun z => 1 + u^2 / z^2)).prod ≤ M) :
    α = 0 ∧ zs = [] := by
  sorry

/-- (Lemma P2 core) multiplier-type sequence with a finite nonzero limit forces sigma = 1 and g constant. -/
theorem multiplier_limit_const (σ : ℝ) (hσ : 0 ≤ σ) (g : ℕ → ℝ) (N : ℕ)
    (hg : ∀ j, 0 ≤ g j) (hg0 : 0 < g 0) (hgN : ∀ j, N < j → g j = 0)
    (L : ℝ) (hL : L ≠ 0)
    (hlim : Filter.Tendsto
      (fun k : ℕ => ∑ j ∈ Finset.range (N + 1), (Nat.choose k j : ℝ) * σ ^ (k - j) * (Nat.factorial j : ℝ) * g j)
      Filter.atTop (nhds L)) :
    σ = 1 ∧ ∀ j, 1 ≤ j → g j = 0 := by
  sorry

/-- (N.4) degree-2 Jensen / Turan positivity on all of ℝ. -/
theorem jensen_deg2_pos (l0 l1 l2 x : ℝ) (h2 : 0 < l2) (hT : l1 ^ 2 < l0 * l2) :
    0 < l0 + 2 * l1 * x + l2 * x ^ 2 := by
  nlinarith [sq_nonneg (l2 * x + l1)]

/-- (R2.2) cosh-faithfulness, quadratic model. -/
theorem cosh_quadratic_model (u h D : ℂ) :
    (((u + h) - D) * ((u + h) + D) + ((u - h) - D) * ((u - h) + D)) / 2 = u^2 + h^2 - D^2 := by
  ring

/-- (R2.3) quadratic model with the heat term. -/
theorem cosh_heat_quadratic (u h D t : ℂ) :
    (((u + h) ^ 2 - D ^ 2 + 2 * t) + ((u - h) ^ 2 - D ^ 2 + 2 * t)) / 2 = u ^ 2 + (h ^ 2 + 2 * t - D ^ 2) := by
  ring

/-- (§N+1) isolated-pair variance law: the boundary is h^2 + v = D^2 with v = Var of the heat part (= 2t). -/
theorem pair_variance_law (u h D v : ℝ) :
    ((u + h) ^ 2 - D ^ 2 + (u - h) ^ 2 - D ^ 2) / 2 + v = u ^ 2 + h ^ 2 + v - D ^ 2 := by
  ring

/-- (§G, Lemma H′(b)) a double real zero of H_t = (1-t) g + t f at a point with g ≠ 0 is a critical point of f/g with value
    1 - 1/t (pointwise algebra, t > 0). -/
theorem homotopy_double_zero_iff (f g : ℝ → ℝ) (x t f' g' : ℝ) (ht : 0 < t) (hg : g x ≠ 0) :
    ((1 - t) * g x + t * f x = 0 ∧ (1 - t) * g' + t * f' = 0) ↔
      (f x / g x = 1 - 1 / t ∧ f' * g x - f x * g' = 0) := by
  sorry
```

## F.3 The one open escape: R1.1 with excursion bookkeeping

**Object.**
- H_t = (1−t)ξ* + tΞ, for t ∈ [0,1]. Here ξ* is Pólya's archimedean approximant, real-rooted by Pólya's Thm 2 plus de Bruijn
  (CITED-READ, Newman–Wu pp.6–7).
- Lemma H (PROVED): real zeros of H_t are the level sets Ξ/ξ* = 1 − 1/t. A pair leaves ℝ only at a critical point x_c of ρ = Ξ/ξ* with
  ρ(x_c) < 0, at t_c = 1/(1 − ρ(x_c)).
- If RH holds, every pair that leaves must re-enter ℝ before t = 1.

**Why it is the escape.**
- It is non-universal and ζ-specific, so it lies outside the growth dichotomy.
- It is not a Bohr-torus object, so KT74 does not apply.
- It calibrates correctly. DH breaks once, at its off-line zero, and its pair never returns (DH's zero is genuinely off-line). χ₅
  passes; ζ passes to 1500.
- Its known obstruction (O1.2, S(x) unbounded) predicts excursions but says nothing about their return. That is where a mechanism with
  ζ-specific content could live.

**Target statement (to attempt).** "Every excursion of H_t that begins at a negative critical point of ρ returns to ℝ before t = 1,
with return time and maximal |Im| controlled by local data of ρ." It must fail for DH (DH's pair does not return). It is the
bookkeeping form of R1.3.

**Concrete next step and cost.**
1. **Find the first ζ collision.** Extend the ρ scan, `s1_polya_homotopy_hi.py` with grid 0.02, from 1500 upward.
   - Measured cost is ≈ 6–8 ms per grid point, i.e. ≈ 0.35 s per unit height at height ~10³. Height 10⁴ therefore costs ≈ 60–70
     CPU-minutes: three or four 30-minute jobs on 1–2 cores.
   - Predicted location (HEURISTIC): the first height where |N_Ξ − N_ξ*| exceeds 1. Up to 1500 it stays in [−1, 1].
2. **Certify it.**
   - Count zeros with an Arb winding box on H_t just above t_c. Build ξ* by `acb.integral` of Φ*·cos, with the integrand scaled as in
     `s1_arb_heat.py` to avoid the absolute-tolerance trap; Ξ via the flint series.
   - Cost ≈ 1–5 min per box (the measured heat-integral counts took 1–7 min each).
3. **Track the excursion.** Newton continuation of the departing pair over t ∈ (t_c, 1], recording the return time t_r, max |Im| and
   the local ρ data. Cost < 5 min per excursion (as in `s1_two_param.py`).
4. **Calibrate.** Run the same bookkeeping on DH at x = 85.68 (expected: no return), on EP5's off-line zero at 29.98, and on χ₅ (any
   excursion must return).

**Total:** ≈ 2–3 CPU-hours across ≤ 30-minute jobs. Python and mpmath with flint only; no Lean.

## F.4 Files

- Memo: `dq1/S1/memo.md`. Pre-edit copies are in `S1/scripts/memo_pre_*.md`.
- Scripts and outputs in `dq1/S1/scripts/`:
  - s1_moments, s1_weng_toy, s1_weng_sweep, s1_weng_sweep2, s1_dh_coshflow, s1_dh_coshflow2;
  - s1_arb_certs, s1_arb_certs2, s1_arb_certs3, s1_cosh_converse, s1_arb_wave2;
  - s1_polya_homotopy, s1_polya_homotopy_hi, s1_polya_homotopy_chi5;
  - s1_two_param (_A, _B, _C, _D2), s1_arb_heat, s1_arb_heat2.
- Telperion was used only from `[Telperion checkout]` (49f930b), with pure-Python verbs and the arb_winding library. No
  lean or lake was run, and there were no island or mission writes.

conjecture1_proved = False.

---

# §G The R1.1 Pólya-homotopy run: scan to 10⁴, certified collisions, excursion tracking, calibration, and the (c) check (2026-10-31)

This is a delta on the closed memo (5197f92b, which bb holds). The pre-edit copy is `scripts/memo_pre_G_5197f92b.md`.
conjecture1_proved = False. Nothing here is progress on RH.

How the jobs were run:
- Every job ran sequentially in the foreground with an explicit timeout, on ≤ 2 cores, with OMP/OPENBLAS/MKL threads = 1.
- One scan chunk overran the 10-minute tool timeout and finished in the background inside the 30-minute job limit.
- No lean or lake was run.

Scripts and outputs: s1_g_scan.py with g_scan_01…06.out and g_scan_lehmer7005.out; s1_g_calib.py/.out; s1_g_arb.py/.out;
s1_g_extrema_type.out.

## G.1 The rule, stated exactly

**Setup.**
- H_t := (1−t)ξ* + tΞ for t ∈ [0,1], with z the variable and s = ½ + iz.
- ξ* is Pólya's archimedean approximant. It is real-rooted with simple zeros (Pólya Thm 2 + de Bruijn, CITED-READ Newman–Wu pp.6–7).
- ρ := Ξ/ξ* on ℝ, and ℓ(t) := 1 − 1/t, which increases from −∞ to 0 as t runs over (0, 1].

**Lemma H′ (PROVED, elementary; this sharpens Lemma H).**
- (a) Real zeros of H_t off the zero set of ξ* are exactly the solutions of ρ(x) = ℓ(t).
- (b) A double real zero of H_t at x (H_t = H_t′ = 0, with ξ*(x) ≠ 0) is equivalent to ρ′(x) = 0 and ρ(x) = ℓ(t). (Algebra:
  H_t = ξ*·((1−t) + tρ), so H_t′ = ξ*′((1−t) + tρ) + tξ*ρ′.)
- (c) **At a negative local maximum** of ρ (value ρ_c < 0), the two nearby solutions of ρ = ℓ merge as ℓ rises through ρ_c. That
  is, **a conjugate pair LEAVES ℝ at t_c = 1/(1 − ρ_c)**.
- (d) **At a negative local minimum** (value ρ_m < 0), two new solutions appear as ℓ rises through ρ_m. That is, **a conjugate
  pair RETURNS to ℝ at t_m = 1/(1 − ρ_m)**.
- (e) Positive critical values are never reached, since ℓ < 0 on (0, 1). They are harmless.

**Excursion-bookkeeping rule (ER).** Let P(X) and M(X) be the numbers of negative local maxima and negative local minima of ρ in
(0, X]. The rule is: **every pair that leaves ℝ returns before t = 1, i.e. P(X) = M(X) up to window-boundary terms, for all X.**

**Ledger identity (PROVED modulo one counting hypothesis CH).**
- Statement: #{zeros of Ξ in the upper half-plane with Re z ∈ (0, X]} = P(X) − M(X) + (window-boundary terms).
- CH is the hypothesis that no zeros of H_t enter from or escape to |Im z| = ∞ for t ∈ [0,1]. HEURISTIC: ξ* and Ξ have the same
  Stirling leading term, so H_t is a bounded perturbation of either one in a horizontal strip. Not proved here.
- The boundary terms come from excursions crossing x = X during t ∈ (0,1). Tracked excursions move by < 0.04 in x (§G.3), so they
  vanish for X away from collisions.

## G.2 Step 1: ζ scan from 1500 to 10⁴, i.e. the first collision

**Result (FLOAT).** No negative critical point of ρ in [1500, 10⁴] (grid 0.05; mean zero spacing 0.85 at 10⁴). Every chunk keeps
N_Ξ − N_ξ* in [−1, 1]. Together with the earlier (0, 1500] scan at grid 0.02: **ζ's Pólya homotopy is collision-free (P = M = 0) on
(0, 10⁴], about 10,100 zeros.**

**Lehmer-pair spot check** (fine grid 0.002 on [7004.5, 7005.6], g_scan_lehmer7005.out; no hits):
- The close pair at 7005.0629 and 7005.1006 sits inside ONE ξ*-interval (ξ* < 0 throughout [7005.0, 7005.15]), where ρ < 0 near both
  ends. So between the two zeros ρ has a positive bump, max ≈ +0.0045 at 7005.08. By (e) that is harmless.
- **Correction to O1.2's derivation (the conclusion stands).** Under (NC) an interval whose ρ-limits at both ends are (−∞, −∞) must
  contain exactly 2 zeros; (+∞, +∞) must contain 0; mixed intervals contain 1. Non-mixed intervals alternate (−,−), (+,+). So
  |N_Ξ − N_ξ*| ≤ 1 still holds, and with it the S(x)-unboundedness obstruction. The Lehmer pair is a (−,−) interval with 2 zeros: a
  near-miss, but not a collision. Had it sat in a (+,+) interval, it would have been a collision.

**Step 2 for ζ: there is no ζ collision to certify on (0, 10⁴].** Certification was therefore run on the calibration fakes' collisions
(§G.4), which exercises exactly the same pipeline.

## G.3 Step 3: excursion tracking

There are no ζ excursions on (0, 10⁴], so tracking was run on the fakes (§G.4). Newton continuation of the departing zero z(t) from
t_c + 10⁻³ to t = 1 (s1_g_calib.out):
- **DH.** The refined collision is x_c = 85.6840213, ρ_c = −0.1838433 (negative local MAXIMUM, ρ″ = −4.54), t_c = 0.8447064. The pair
  leaves and climbs monotonically to Im z = 0.3085172 at t = 1. It ends **exactly at DH's off-line zero** (z = 85.6993485 + 0.3085172i,
  i.e. s = 0.8085172 + 85.6993485i). **It does not return.**
- **EP5** (on (0, 60]): seven collisions, all negative local maxima.

| x_c | ρ_c | t_c | endpoint at t = 1 (z) |
|---|---|---|---|
| 15.6531 | −0.2722 | 0.7860 | 15.6682 + 0.4330i |
| 30.1210 | −0.4246 | 0.7020 | **29.9834 + 0.4377i** (the known zero 0.93767 + 29.98340i) |
| 36.3612 | −0.1089 | 0.9018 | 36.3741 + 0.1969i |
| 43.9471 | −0.2114 | 0.8254 | 44.0001 + 0.3232i |
| 46.7318 | −0.0711 | 0.9336 | 46.7584 + 0.1349i |
| 52.7409 | −0.0250 | 0.9756 | 52.7433 + 0.0974i |
| 58.5582 | −0.4258 | 0.7014 | 58.5077 + 0.3112i |

- None returns, and no negative local minima occur.
- **Ledger check:** EP5 has 39 sign changes of Ξ_Q against 54 of ξ*_Q on (0, 60]. The deficit 15 = 2·7 + 1 (window boundary) matches
  seven off-line pairs. Each endpoint is an off-line zero of EP5 in the s-plane, at β = ½ + Im z.

## G.4 Step 4: calibration on DH, EP5 and χ₅ (with step 2 certification)

**EP5 Pólya base (derivation, PROVED).**
- Λ_Q(s) = (√20/2π)^s Γ(s) Z_Q(s) = ∫(θ_Q − 1)x^s dx/x, with θ_Q(1/x) = xθ_Q(x).
- Riemann's trick gives ξ_Q(½ + iz) := s(s−1)Λ_Q = 2∫₀^∞ Φ_Q(v) cos(zv) dv, with Φ_Q = 2(k″ − k/4) and k(v) = e^{v/2}(θ_Q(e^v) − 1).
- The leading (Q = 1, multiplicity 2) term is 4(c²w^{5/2} − 2cw^{3/2})e^{−cw}, with w = e^v and c = 2π/√20.
- Pólya symmetrisation, keeping the top power: Φ*_Q(v) = 4c²(e^{5v/2} + e^{−5v/2}) e^{−2c cosh v}. Its transform is real-rooted by the
  same theorem.
- Transform: Ξ*_Q(z) = 8c²[K_{5/2+iz}(2c) + K_{5/2−iz}(2c)].
- Checks (s1_g_calib.out): Ξ*_Q(0) = 3.479902325 = ∫Φ*_Q; |Z_Q(0.93766690670 + 29.98339523516i)| = 1.5·10⁻¹¹.
- Only the sign of ρ matters for collisions: Ξ_Q(0) = 0.859 > 0 and Ξ*_Q(0) > 0.

**Arb-CERTIFIED zero counts** (s1_g_arb.out).
- Method:
  - Telperion `rigorous_winding`, in the upper-half-plane z-box.
  - ξ* comes from python-flint's Bessel K with a ball-valued order (rigorous), with its derivative bounded on balls by the Cauchy
    estimate (radius 1/100).
  - Ξ comes from the flint series (DH, and EP5 via `arb_fakes.fake_series`).
  - Both are scaled by the same constant. **No heuristic tail.**

| object | box (Re z × Im z) | t | certified count |
|---|---|---|---|
| DH | [85.4, 86.0] × [0.005, 0.6] | 0.80 | **0** |
| DH | same | 0.85 | **1** |
| DH | same | 0.90 | **1** |
| DH | same | 1 | **1** (DH's off-line zero) |
| EP5 | [29.8, 30.3] × [0.005, 0.7] | 0.68 | **0** |
| EP5 | same | 0.72 | **1** |
| EP5 | same | 1 | **1** (EP5's 29.98 zero) |

- So the departures at t_c = 0.8447 (DH) and t_c = 0.7020 (EP5) are certified to happen between the bracketing t values, with no
  return by t = 1.

**χ₅ twist control** (s1_polya_homotopy_chi5.out, from the earlier wave): no negative critical points on (0, 100], and 54 vs 54
sign changes. P = M = 0, as GRH predicts.

**Calibration verdict (F6, for this rule).**
- DH and EP5 fail ER at exactly their off-line zeros, by departures at negative local maxima with no matching minima. Every
  off-line zero in the windows is accounted for, one-to-one.
- ζ and χ₅ satisfy ER trivially in the scanned windows (P = M = 0).
- The failing step is named: a departure (a negative local maximum) with no matching return. ER does not see the axiom DH and EP5
  break (the Euler product) directly, only its consequence, the off-line zeros. So it is a zero-location test, not a sign mechanism.
  That is consistent with §G.5.

## G.5 The (c) check: is "every excursion returns" equivalent to RH, or weaker?

**Global ER is EXACTLY RH (PROVED, given CH).**
- ⇒: if every pair that leaves returns, then the number of non-real zeros of H₁ = Ξ is n(1) = n(0) + 2(P − M) = 0, since n(0) = 0 by
  Pólya.
- ⇐: RH gives n(1) = 0, hence P = M by the ledger.
- So ER is a **real-variable reformulation of RH**, in the same family as Turing's method (count real sign changes against the
  argument-principle total). It is not weaker. It fails (c): F7, collapse.

**The hierarchy of variants (ER-global is the RH line):**

| variant | statement | strength | status |
|---|---|---|---|
| ER-density | P(X) − M(X) = o(X log X) | "100% of zeros on the line": weaker (implied by RH; converse unknown; bb REVIEW_S1_DELTA N2) | open; the best known is ≥ 2/5 on the line (Conrey; FROM MEMORY) |
| ER-global | P(X) = M(X) for all X | RH | — |
| ER-local | each negative max is matched by a negative min within distance d(x), or before time Δt(x) | stronger than RH (implies RH; converse not established) | ζ satisfies it vacuously on (0, 10⁴]; DH and EP5 fail it |
| ER-vacuous | P(X) = 0 (no excursions at all) | stronger than RH, and FALSE eventually if S(x) is unbounded (O1.2 with the corrected interval analysis; Selberg, FROM MEMORY) | holds for ζ on (0, 10⁴] |

**What is new and ζ-specific here, and what is not.**
- New (COMPUTED, float): **ζ obeys the "Pólya-point law" (no collisions; |N_Ξ − N_ξ*| ≤ 1) through height 10⁴, about 10⁴ zeros.**
  Gram's law, by contrast, fails first at t ≈ 282 (FROM MEMORY, not load-bearing). The closest approach found is the Lehmer pair at
  7005 (bump +0.0045, harmless sign).
- Not new: ER-global ⇔ RH. The ledger identity is an argument-principle count.
- **The constructive target that remains** is a pairing mechanism: a reason, specific to the Euler product, why each negative
  maximum of Ξ/ξ* must be followed by a negative minimum. Its global form is RH (F7). Its density form is "100% on the line", which is
  open and weaker than RH.
- The data say ζ needs no pairing at all below 10⁴. The first excursion, which O1.2 forces to exist eventually, is where a pairing
  mechanism would first be tested.

## G.6 Next step and cost (if continued)

**Find ζ's first excursion.**
- O1.2 forces one eventually. Under RH it must come in a leave/return pair.
- The direct mpmath scan costs ≈ 0.45 s per unit height at 10⁴, so it is infeasible to 10⁶ and beyond.
- **Cheaper method (proposal): a "Pólya–Rosser rule".** Only the signs of Ξ at the zeros of ξ* (the Pólya points) and the interval
  types (−,−) / (+,+) / mixed are needed: by §G.2's corrected analysis these force the zero count per interval. So evaluate
  Riemann–Siegel Z only at Pólya points, plus an interior check only in (−,−) intervals.
  - Cost is ≈ 1–2 Z-evaluations per zero: about 20× cheaper, i.e. roughly 10⁶ zeros in ~30 CPU-minutes with mpmath's
    Riemann–Siegel.
- Then Arb-certify the first excursion with s1_g_arb.py's pipeline (with ζ's Ξ* from Bessel K), and track whether it returns before
  t = 1. RH predicts it does.
- **Caveat (bb REVIEW_S1_DELTA N1, advisory).** flint's bessel_k with a ball-valued order may give uninformative enclosures at ζ's
  heights ≥ 10⁴ (|Im ν| ~ 5000). The Cauchy-disk derivative bound in s1_g_arb.py uses the same calls. Any future certified-excursion
  run must first test one box at 10⁴. The fallback is point evaluations of ξ* plus an explicit derivative bound (e.g. from the
  integral representation, with the integrand scaled as in s1_arb_heat.py).

**Telperion statement layer, §G addendum (for the lead; not built):**
```lean
import Mathlib

/-- Lemma H′(b): a double real zero of H_t = (1-t) g + t f at a point where g ≠ 0 is a critical point of f/g
    with value 1 - 1/t (pointwise algebra, t > 0). -/
theorem homotopy_double_zero_iff (f g : ℝ → ℝ) (x t f' g' : ℝ) (ht : 0 < t) (hg : g x ≠ 0) :
    ((1 - t) * g x + t * f x = 0 ∧ (1 - t) * g' + t * f' = 0) ↔
      (f x / g x = 1 - 1 / t ∧ f' * g x - f x * g' = 0) := by
  sorry -- for the lead (field_simp; constructor; nlinarith-level algebra)
```

conjecture1_proved = False.

---

## §G.7 Pólya–Rosser rule scan (one 30-minute job, 2 cores; 2026-10-31)

**Method** (`scripts/s1_polya_rosser.py`; outputs `g_rosser_A.out` and `g_rosser_B.out`; float, mpmath; BLAS/OMP threads = 1;
self-terminating deadline 1740 s per process; two processes run as one job).
- **Pólya points.** The zeros p_n of ξ* are found by Newton on the leading Bessel phase arg[Γ(9/4 + ix/2)π^{−9/4−ix/2}] ≡ π/2 mod π,
  then a secant refinement on ξ* itself.
- **Classifying each interval (p_n, p_{n+1}).** Take σ = sign ξ* at the midpoint and the end-signs of ρ (sign Ξ(p) = −sign Z(p),
  Riemann–Siegel Z). bb's R3 component argument then fixes the zero count the interval must have if there is no collision:
  - (−,−) → 2;
  - (+,+) → 0;
  - mixed → 1.
- **Counting.** Signs of Z are taken at the two ends and three quartile points. Any mismatch is re-counted on an 81-point grid.
- **What counts as an event.** A count that is still wrong after refinement is a count-type EVENT:
  - (−,−) with 0 zeros is a departure;
  - (+,+) with 2 is a return;
  - mixed with 3 is both.
- **Limitation (stated).** Balanced shape-only events are NOT detected: a negative maximum and minimum inside one {ρ < 0} component with
  no change in count. They contribute equally to P and M, so the ledger P − M is unaffected.
- **Validation.**
  - [7000, 7010]: 12 intervals, 1 refined (the Lehmer interval), 0 events.
  - [10000, 10050]: 60 intervals, 0 events.

**Result.**

| range | intervals (≈ zeros) | refined | count-type events | N_Ξ − N_ξ* range |
|---|---|---|---|---|
| [10000, 15620.8] | 6,810 | 18 | **0** | [0, 1] |
| [19000, 23143.8] | 5,353 | 16 | **0** | [0, 1] |

- **Gap [15620.8, 19000] was NOT scanned.** Both processes hit the deadline; the B range was started at 19000 to parallelise, and A did
  not reach it.
- So, beyond the earlier (0, 10⁴]: **no count-type excursion of ζ's Pólya homotopy on [10⁴, 15620.8] ∪ [19000, 23143.8]**, about
  12,200 further zeros.
- **ζ's first excursion is not found.** It lies beyond 23,143.8, or in the gap, or it is shape-only below these heights (that kind is
  undetectable by this rule).
- **Cost, measured:** ≈ 0.26–0.33 s per zero on one core. That is ≈ 3× cheaper than the 0.05-grid scan, not the 20× proposed in §G.6;
  Riemann–Siegel Z costs ≈ 25 ms per call at these heights.
- **Next (not run):** scan the gap; then continue above 2.3·10⁴ at ≈ 0.3 s per zero, i.e. about 10⁴ zeros per 30-minute core-job. Any
  event found is certified with `s1_g_arb.py` (ζ's ξ* via Bessel K) and tracked with `s1_g_calib.py`'s Newton continuation.

## §G.8 bb REVIEW_S1 fixes applied (pre-edit copy `scripts/memo_pre_reviewfix_36b3f573.md`)

- **R1** (Lemma F for general g): restated as "(⇔) with E zero-free AND |E^#| < |E| on H"; for families E(s) = ξ(s + g(s)) only
  (⇒) is claimed. The trap now cites (⇒) only.
- **R2:** the "trichotomy" is replaced by the dichotomy by induced shift (bounded: faithful, never easy; unbounded: eventually easy and
  blind). The intermediate α = 0 classes of order in (1, 2] are noted (shift ~ (log x)^{ρ−1}, HEURISTIC). The F.1 row and the §F.3
  wording are updated.
- **R3:** O1.2's "at most one zero per ξ*-interval" is replaced by bb's component argument. The conclusion |N_Ξ − N_ξ*| ≤ 1 stands.
- **N1:** P2 now states m = 0; P1 is noted not to need evenness.
- **N2:** units fixed. h, D and t are in s-units (t = Λ/4). The heat bound is t ≤ D²/2, i.e. 9/128 at D = 3/8. The published 9/32 is
  the standard Λ ≤ 2D². R1.2's "t ≥ 0.2" is labelled as standard units.
- **N3:** the F.1 Weng row now says "CERT for β = 1.15 and 1.6; β = 0.85 FLOAT".
- **Fold-in:** §G is in the §F.1 table (rows §G.1–§G.7), and `homotopy_double_zero_iff` is in the consolidated statement layer (F.2,
  now 10 hand-written statements).

conjecture1_proved = False.

## §G.9 bb REVIEW_S1_DELTA notes applied (pre-edit copy `scripts/memo_pre_delta_notes_5549d56a.md`)
- **N2:** in the §G.5 hierarchy, ER-density now reads "weaker (implied by RH; converse unknown)". For consistency, ER-local now
  reads "stronger than RH (implies RH; converse not established)".
- **N1:** the Bessel-K ball-order caveat is recorded in §G.6, with a test box at 10⁴ first and point evaluations plus an explicit
  derivative bound as the fallback.
- No new runs.

conjecture1_proved = False.

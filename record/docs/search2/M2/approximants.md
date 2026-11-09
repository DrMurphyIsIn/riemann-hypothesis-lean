# SEARCH-2 / M2 `approximants`: the Hurwitz route. Verdict: NO

conjecture1_proved = False. All of this is same-session AI work and nobody has reviewed it.

**Summary.**
1. The Hurwitz/Laguerre–Pólya lemma (PROVED, classical): Ξ is a locally uniform limit of entire functions with
   only real zeros **iff** Ξ ∈ LP **iff** RH. So the existence of an approximant family is RH. The only possible
   content is a *construction* whose members are real-rooted for a structural reason and whose convergence can be
   proved. That second requirement is where every family below fails.
2. Six families were assessed: dBN heat flow, Gonek ζ_X / our Z_X, curves over F_q and F₁, Selberg/Eisenstein,
   Jensen/LP, and CCM zeta spectral triples. In every one, the member-level structure is real but EP5-blind or
   FK5-blind. In every one, the convergence step is equivalent to RH or to a zero-free half-plane, or (for CCM)
   it goes through window Weil positivity.
3. COMPUTED kill tests:
   - Heat flow: EP5's off-line zero survives until t ≈ 0.068, so Λ_EP5 > 0.26 in Rodgers–Tao normalisation (ζ:
     Λ ≤ 0.2).
   - Truncated Euler products of EP5's and DH's two summands reproduce the off-line zeros to 6e-5 and 6e-4.
   - Jensen polynomials of EP5 are hyperbolic for every d ≤ 8 and n ≤ 400, and at n = 0 for d ≤ 175 (the precision limit, set by the control).
4. FF calibration is exact: the truncated Euler approximants of P converge on σ > log max|α| / log q. That is 1/2
   for curves and 0.799 for FK5. So "converges up to the line" ⇔ RH, and the member-level RH of the Gonek models
   holds for FK5 too.
5. **Required property.** A convergence theorem near the line whose proof uses multiplicativity (EP5/DH lack it)
   and not a zero-free region. Every known one either lives in σ > 1 (absolute convergence) or is equivalent to
   the zero-free half-plane it would cover, so it collapses. No family is strictly weaker than RH and still useful.
6. **Precise failure point:** the convergence step. In the language of this track, the approximants' convergence
   half-plane IS the zero-free half-plane (PROVED in FF; CITED-READ Gonek Thm 3.x/5.1 converse for ζ). **NO.**

Labels: PROVED / COMPUTED / CITED-READ / UNVERIFIED / CONJECTURED. Scripts are in this directory and outputs in
`out/`. Refs (pdf + txt) are in `refs/`: Gonek arXiv:0704.3448, Connes–Consani arXiv:0903.2024, and GORZ
arXiv:1902.07321. CCM arXiv:2511.22755 is read from `next/semi/refs/`.

---

## 0. The frame (PROVED, classical)

Write Ξ(z) = s(s−1)Λ(s) with s = ½ + iz. Ξ is even and real on ℝ, and of order 1 in z (so of genus 0 as a
function of z²).
- **Hurwitz.** A locally uniform limit of entire functions with only real zeros has only real zeros, or is ≡ 0.
- **Laguerre–Pólya.** Such limits of real-rooted *polynomials* are exactly the LP class, and Ξ ∈ LP ⇔ RH.

Hence:
- **(⇒)** If RH holds, approximant families exist trivially, e.g. Hadamard partial products ∏_{γ≤T}(1 − z²/γ²).
- **(⇐)** Any family gives RH.

The family is worth something only if:
- (S) members are real-rooted for a structural reason not equivalent to RH;
- (C) convergence to Ξ near the line is provable without knowing where the zeros are;
- (K) the same construction for EP5/DH/FK5 breaks at an identifiable step (it must, since their limits are not
  in LP).

The question for each family is which of S, C and K carries the ζ-specific content.

**Kill-test objects.**
- EP5 = Σ′(m² + 5n²)^{−s} = ζL(χ₋₂₀) + L(χ₋₄)L(χ₅). Off-line zero 0.93766690670 + 29.98339523516i (gate0).
- The control Q1 = Σ′(m² + n²)^{−s} = 4ζL(χ₋₄). This is one Euler product per factor, the same theta
  construction and the same Γ(s) factor. It is the cleanest ζ-type control for EP5.
- DH, with off-line zero 0.808517182 + 85.699348485i (recomputed in m3).
- FK5: P = 1 − 5T + 5T².

---

## 1. de Bruijn–Newman heat flow H_t → Ξ (t → 0⁺)

Script: `m1_heat_flow.py`. Output: `out/m1_heat_flow.txt`.

**Kernel (PROVED by Mellin; COMPUTED check to 1e-38 against the L-function side).** For Q = m² + cn², take
θ(y) = Σ exp(−πyQ/√c). It satisfies θ(1/y) = yθ(y). Then:
- Φ(v) = e^{v/2}·((y∂_y)² + y∂_y)θ |_{y=e^v} is even.
- Ξ_Q(z) = 2∫₀^∞ Φ(v) cos(zv) dv.
- H_t = e^{−t∂_z²}Ξ_Q, and zeros move by ż_k = 2Σ_{j≠k} 1/(z_k − z_j).
- Our t is ¼ of the Rodgers–Tao t.

**(i) Structure.** Two structural theorems hold for t > 0:
- de Bruijn (real zeros once t ≥ Δ²/2, where Δ is the strip half-width; CITED, classical);
- Ki–Kim–Lee (for t > 0 only finitely many non-real zeros; CITED, UNVERIFIED, not re-read).

Neither uses the Euler product:
- de Bruijn needs only an even real kernel with Gaussian-type decay.
- The KKL mechanism, as we understand it, is that the heat flow shifts the effective abscissa of the Dirichlet
  series to the right by about (t/4) log x, so that a(1) dominates. That needs a(1) ≠ 0, which EP5 also has.
  Transfer to EP5: CONJECTURED.

Rodgers–Tao Λ ≥ 0 (CITED; ON MAIN as our kernel-checked #679) shows that structure genuinely fails for t < 0 for
ζ itself. ζ sits exactly at the edge, and "RH for every member H_t, t > 0" is Λ ≤ 0, which is RH. Collapse by
definition.

**(ii) Convergence.** H_t → Ξ locally uniformly as t → 0 (PROVED, trivially, by dominated convergence). The
convergence is free. All the content is in the members' RH at small t.

**(iii) Kill test (b), COMPUTED.** The same flow applied to EP5 moves the off-line zero z = 29.98339 − 0.43767i
as follows:

| t (ours) | Im z | y² |
|---|---|---|
| 0 | −0.4377 | 0.1916 |
| 0.03 | −0.3020 | 0.0912 |
| 0.06 | −0.1301 | 0.0169 |
| 0.065 | −0.0801 | 0.0064 |
| 0.07 | real (two sign changes on [29, 31]) | |

- Extrapolated collision at t* ≈ 0.0681. The isolated-pair prediction y₀²/2 = 0.0958 is slower; neighbouring
  zeros speed the collision up.
- So **Λ_EP5 > 0.26** (RT normalisation), versus Λ_ζ ≤ 0.2 (Polymath 15, CITED). The control Q1 has 14 real
  zeros on [0, 32]: ζ's zeros plus L(χ₋₄)'s.
- The *number* Λ separates ζ from EP5, but only positionally. The ζ bound is a numerical verification of zeros up
  to a height plus an asymptotic Euler-mollified region, and EP5's zero at height 30 is found numerically. No
  structural step distinguishes them.
- The precise failure point: the structural real-rootedness thresholds (de Bruijn Δ²/2; KKL's "finitely many")
  are EP5-blind, and pushing the threshold to t = 0 is RH.

**(iv) FF.** Not assessed. The heat flow acts on Fourier kernels on ℝ, and its FF analogue on the finite kernel
{1, −a/√q, 1} was not set up. **Verdict: NO.** Structure is EP5-blind; the t → 0 step is RH.

---

## 2. Gonek's ζ_X and our holomorphic Z_X

Script: `m3_euler_models.py` §A, B, B2, C. Output: `out/m3_euler_models.txt`. Gonek CITED-READ in
`refs/gonek.txt`.

**(i) Structure, CITED-READ.** Gonek defines ζ_X(s) = P_X(s) + χ(s)·conj(P_X(s)), with
P_X = exp(Σ_{n≤X²} Λ_X(n)/(n^s log n)). It is non-holomorphic (§5). Thm 6.2 gives RH above C₀ in 3 lines:
- P_X ≠ 0 and |conj P_X / P_X| = 1, so a zero needs |χ(s)| = 1;
- Lemma 6.1 says that forces σ = ½.

**The Euler product enters only through P_X ≠ 0.**
- **B2, COMPUTED:** the same holds for the *formal* logarithm of any Dirichlet series with a(1) ≠ 0, including
  EP5. The coefficients c(n) of −EP5′/EP5 have mixed signs (68 negative for n ≤ 4000) and live off prime powers
  (464 values).
- Their envelope grows like n^{0.59}. This is CONJECTURED to reflect EP5 approaching 0 in σ > 1, as in
  Davenport–Heilbronn 1936 (UNVERIFIED citation).
- Still, exp(truncated formal log) ≠ 0, so the EP5 Gonek model also has RH above C₀. **The member-level RH is
  EP5-blind** once the construction is applied to log EP5. It is also FK5-blind (§C below).

**Gonek's own sum construction, CITED-READ §11.** Writing L_X = Σ b_j e^{iα_j} L_X(s, χ_j) makes L_X vanish wherever
the finite combination P_X = Σ b_j e^{iα_j} P_X(s, χ_j) vanishes.

**(iii) COMPUTED.** The truncated products of the two summands reproduce the off-line zeros. Let A_X = E_X⁽¹⁾ + E_X⁽²⁾,
with prime powers ≤ X and a pole correction for ζL(χ₋₂₀):

| | X = 10² | 10³ | 10⁴ | 10⁵ | 10⁶ | 10⁷ |
|---|---|---|---|---|---|---|
| EP5, dist to 0.93767 + 29.98340i | 4.1e-2 | 5.9e-3 | 2.0e-3 | 2.2e-4 | 1.4e-4 | 5.6e-5 |
| DH, dist to 0.80852 + 85.69935i | 6.9e-2 | 1.6e-2 | 8.0e-3 | 4.2e-3 | 8.7e-4 | 5.8e-4 |

So a *sum of two* exp's vanishes off the line, and a single exp never does. This is the "one Euler product"
distinction of gate0, visible at member level at X = 10³. The Gonek-sum family therefore **passes (b)**: its
members separate ζ from EP5 and DH.

**(ii) Convergence, the failure point.**
- **Non-holomorphic.** Hurwitz does not apply to ζ_X. Gonek proves ζ ≈ ζ_X right of the line **on RH** (Thm 5.1)
  and zeros(ζ_X) → zeros(ζ) **on RH** (§9). His converse (Thm 3.x/5.1, CITED-READ) is that the approximation in
  σ ≥ ½ + C loglog τ/log X forces finitely many zeros there. So convergence ⇔ a zero-free region, up to an o(1)
  strip. Collapse.
- **Holomorphic Z_X = E_X(s) + χ(s)E_X(1−s)** (DBNEulerModelRH on main is RH only near the line above a height
  that grows with X). §A, COMPUTED, at fixed s = 0.75 + 20i:
  - The pole-corrected E*_X(s) = E_X·exp(E₁((s−1) log X)) → ζ(s). The error goes 8e-2, 2e-2, …, 1.0e-3 at X = 10⁷,
    consistent with the Conrad/Gonek "convergence in σ > ½ ⇔ zero-free" (CITED, Conrad not re-read).
  - But log|χ E_X(1−s)| = +515 raw at X = 10⁷.
  - Pole-corrected, it oscillates −2.6 → +3.7, driven by X^{σ−½} from the zero terms (PNT computation, PROVED
    in sketch).
  - So **Z_X diverges at every fixed s off the line.** Its zero-free height threshold, log(t/2π) > Λ_X(y) ~
    X^{½+y}/log X, runs to ∞ exactly in the convergence regime.

**(iv) FF calibration, COMPUTED §C.** For P(T) = 1 − aT + 5T², the truncated exp(−Σ_{n≤X} S_n Tⁿ/n) converges to P
iff σ > log max|α| / log q:

| | convergence half-plane | at σ = 0.55, X = 80 |
|---|---|---|
| true curve a = 2 | σ > 0.5000 | error 3e-5 |
| FK5 | σ > 0.7990 | diverges (inf) |

The off-line zeros of FK5 sit exactly at σ = 0.799 and 0.201. The Gonek member P_X + χ conj(P_X), with
|χ| = q^{1−2σ}, has RH for both. **Member-level sign fails (c).** Convergence half-plane = zero-free half-plane
(PROVED in FF, trivially: radius of convergence of log P = 1/max|α|). **Verdict: NO.** Precise failure: (C) ⇔
zero-free region.

---

## 3. Curves over F_q, and F₁ / q → 1

**(i)** Weil RH for each curve (structural: Hodge index on C×C).

**(ii) Rescaled families, PROVED modulo CITED equidistribution.** Normalised ξ_C(½ + it) = ∏_j 2(cos(t log q) −
cos θ_j). Rescale t ↦ εt/log q. Then:
- ∏_{k≤K}(cos εt − cos εγ_k)/(1 − cos εγ_k) → ∏_{k≤K}(1 − t²/γ_k²) as ε → 0.
- For fixed g = K, Frobenius classes of (e.g. hyperelliptic) genus-g curves equidistribute in USp(2g) as q → ∞
  (Katz–Sarnak / Deligne; CITED, UNVERIFIED, not re-read here). Haar measure has full support, so some curve hits
  any open box of angles.

Hence **if RH holds there is a sequence C_n / F_{q_n} whose rescaled ξ_{C_n} → Ξ/Ξ(0) locally uniformly**, and
conversely by Hurwitz. Existence ⇔ RH. The family is built *from* the γ_k: a realisation, not a derivation.

**(iii)** EP5: none exists, since Ξ_EP5 ∉ LP. That is consistent but contentless. The construction takes the
zeros as input, so it cannot fail at a structural step.

**F₁ (CITED-READ, `refs/0903.2024.txt` Thm 2.2, Remark 2.3).** Connes–Consani determine the counting function of
"Spec Z over F₁" FROM ζ: N(u) = u − d/du Σ_ρ ord(ρ) u^{ρ+1}/(ρ+1) + 1. Its positivity on (1, ∞) "follows from
(15)", i.e. from Λ(n) ≥ 0. N(1) = −∞ (infinite genus).
- No q → 1 limit of geometric zetas produces ζ. The direction is ζ → N, and the positivity used is Λ(n) ≥ 0,
  which FK5 also has (positive Euler coefficients). **FK5-blind.**
- Soulé/Kurokawa absolute zetas with polynomial counting functions have zeros only at integers (CITED from
  memory, UNVERIFIED).

**(iv)** In FF the limit is trivial: P has fixed degree 2g, and Hurwitz plus the circle |T| = q^{−½} decide.
**Verdict: NO** (realisation ⇔ RH; F₁ counting positivity is FK5-blind).

---

## 4. Selberg zetas, scattering, Eisenstein series

**(i)** Self-adjointness of Δ on Γ\H gives RH for the spectral zeros s = ½ ± ir_j. ζ's zeros enter SL₂(Z) only
through the scattering determinant φ(s) = ξ(2s−1)/ξ(2s), as resonances at s = ρ/2 (gate 9).
- Self-adjointness constrains resonances only to Re s < ½. It says nothing about Re s = ¼ (Lax–Phillips /
  Faddeev–Pavlov reformulations: CITED, UNVERIFIED).
- Deformation theory (Phillips–Sarnak, CITED, UNVERIFIED) moves cusp-form eigenvalues *into* resonances, which is
  the opposite of what an approximant family needs.

**(iii) Kill test, PROVED by inspection.** ζ(2s)E(z, s) = ½ Σ′ y^s/|mz + n|^{2s}. At z = i√5 this is ½·5^{s/2}·EP5(s). At
z = i it is ½·Q1(s) = 2ζ(s)L(s, χ₋₄).
- **EP5 is a value of the same SL₂(Z) Eisenstein series**, at the other Heegner point of discriminant −20 than
  the Euler-product combinations.
- Summing over the two Heegner points gives ζL(χ₋₂₀). The genus-character difference gives L(χ₋₄)L(χ₅).
- The whole spectral package (self-adjoint Δ, Maass–Selberg, FE) is shared by EP5. Only Hecke-equivariance (the
  Galois orbit sum) separates them, and that is the Euler product again, not a sign.

**(ii)** No family of surfaces or operators is known whose eigenvalues converge to the ρ.
- Gate 12: prolate ≈ Gram.
- CCM is treated in §6.

**(iv)** The FF analogue is Drinfeld/Ihara. Not pursued.

**Verdict: NO** (structure is spectral-blind to EP5; ζ zeros are resonances, which self-adjointness does not place).

---

## 5. Laguerre–Pólya / Jensen polynomials (Pólya 1927; GORZ 2019)

Script: `m2_jensen.py`. Output: `out/m2_jensen.txt`. GORZ CITED-READ `refs/1902.07321.txt`.

**(i)** GORZ Thm 3 (CITED-READ): *any* positive sequence with log α(n+j)/α(n) = A(n)j − δ(n)²j² + o(δ^d) and
δ → 0 has J^{d,n} → Hermite H_d, so it is hyperbolic for n ≥ N(d). The hypothesis is a saddle-point property of
the moments of a double-exponentially decaying kernel. EP5's kernel has the same shape (e^{−(π/√5)e^v} vs ζ's
e^{−πe^{4u}}).

**(iii) COMPUTED:**
- [1] Φ_Q1 > 0 on [0, 3], but **Φ_EP5 < 0 on v ∈ [0, 0.3]**. Kernel positivity, Pólya's classical ingredient,
  does separate EP5 from Q1 here. But it fails (c): in FF the kernel of ξ = 2cos θ − a/√q is {1, −a/√q, 1}, which
  is negative at 0 for every true curve with a > 0. So it is not a sign source.
- [2] EP5 and Q1: **no non-hyperbolic J^{d,n} for 2 ≤ d ≤ 8, 0 ≤ n ≤ 400** (all n for d ≤ 3, every 4th n for
  d ≥ 4; arb root isolation).
- [3] n = 0: see the table below. Reliable to d ≤ 175 only.
- [4] δ(n)² → 0 for both: see the table below.

[3] n = 0 (Pólya's J^{d,0}, d = 2..40 and 50..300 step 25):

| d | Q1 (control) | EP5 |
|---|---|---|
| 2..175 | hyperbolic | hyperbolic |
| 200 | 36 non-real roots | hyperbolic |
| 225..300 | 106..216 non-real roots | 90..204 non-real roots |

The control Q1 (GRH-expected, so in LP) "fails" at d ≥ 200. These are **precision artefacts**: the γ(n) are
computed at dps 120, and the polynomials are badly conditioned. The reliable statement is **d ≤ 175: both
hyperbolic** (COMPUTED). At this d no test distinguishes EP5 from Q1.

[4] δ(n)² → 0 for both:

| n | Q1 δ² | EP5 δ² |
|---|---|---|
| 10 | 1.5e-2 | 2.2e-2 |
| 50 | 4.6e-3 | 5.4e-3 |
| 100 | 2.6e-3 | 2.9e-3 |
| 200 | 1.4e-3 | 1.6e-3 |
| 350 | 8.7e-4 | 9.3e-4 |

This is GORZ's Hermite regime, with the same shape for both.

All the theorems proved for ζ (Csordas–Norfolk–Varga d = 2, Dimitrov–Lucas d = 3, GORZ d ≤ 8 and "n ≥ N(d)")
therefore hold numerically, and (GORZ Thm 3, CONJECTURED-transfer) asymptotically, for EP5 too. **EP5-blind.**

**(ii) Convergence.** Pólya: J^{d,0}(x/d) → F(x) uniformly on compacts as d → ∞. Detecting a zero at height γ
needs the d-error to beat the cancellation in Ξ's Taylor series at |z| = γ, about e^{−πγ/4} against terms of size
e^{cγ}. So d must grow at least exponentially in γ (UNVERIFIED estimate). Chasse's d ≤ 2·10¹⁷ (CITED via GORZ
footnote 1) is a low-height verification. The failure point is the uniformity in d, which is RH.

**(iv)** In FF, Ξ_C is a trigonometric polynomial. LP for a fixed-degree object is just the root test. Trivial.
**Verdict: NO.**

---

## 6. Connes–Consani–Moscovici zeta spectral triples (arXiv:2511.22755)

This is the most serious Hurwitz-route programme. CITED-READ §§5, 7, 8 from `next/semi/refs/2511.22755.txt`.

**(i) Structure, genuine and RH-free.** For any even-simple T ≥ 0 of their Toeplitz-like form (Lemma 5.4,
Carathéodory–Fejér extension), D″ = D − |Dξ⟩⟨η| is self-adjoint in the T-inner product. So det_reg(D″ − s) has
real zeros for **any** such T, including the DH or EP5 Weil matrices. **EP5/DH-blind by construction.**

**(ii) Convergence: their own "missing steps" (§8).**
1. The smallest eigenvalue of QW_λ is simple and its eigenvector ξ_λ is even.
2. k_λ = E(h)-built Riemann kernel approximates ξ_λ well enough that the zeros of ξ̂_λ → zeros of Ξ.

"A rigorous proof of this convergence would establish RH" (abstract).

**(iii) Kill test, from SEMI-1, `next/semi/semilocal.md` item 4.** C2 tracks DH up to L = 1.75 and stops
at L ≥ 1.86, *where the restricted Weil form sees DH's off-line zero*.
- The DH failure coincides with the window Weil form going negative. So step 2 carries the content as window Weil
  positivity, ε_λ > 0 with eigenvector near k_λ. That is Weil positivity on [λ⁻¹, λ], RH-equivalent as λ → ∞.
- It fails amended **G1(a)** (no route through Weil positivity). Whether step 2 is *strictly* equivalent to window
  positivity is UNVERIFIED. It is CONJECTURED from the DH coincidence.

**(iv)** In FF the Weil form is finite. FK5 has a negative direction, so the minimal-eigenvector transform is not
P_FK5. This calibrates exactly as Weil positivity does. **Verdict: NO** for this search (content = Weil
positivity, which is excluded by G1).

---

## 7. Synthesis

| family | (S) member structure | EP5/DH (b) | FK5 (c) | (C) convergence | collapses to |
|---|---|---|---|---|---|
| dBN H_t | de Bruijn Δ²/2; KKL | blind (Λ_EP5 > 0.26 only positional) | n/a | free | Λ ≤ 0 = RH |
| Gonek ζ_X / Z_X | P_X = exp ≠ 0, \|χ\| ≠ 1 | sum form separates; formal-log form blind | blind | ⇔ zero-free (Gonek converse); holomorphic Z_X diverges off-line | zero-free half-plane |
| curves / F₁ | Weil per curve | contentless | N ≥ 0 blind | exists ⇔ RH (built from γ_k) | RH |
| Selberg / Eisenstein | self-adjoint Δ | blind (EP5 = E(i√5, s)) | — | none known | — |
| Jensen / LP | Hermite limit (GORZ Thm 3) | blind (d ≤ 8 all n; n = 0, d ≤ 175) | kernel sign rejects true curves | uniform in d ⇔ RH | RH |
| CCM triples | self-adjoint for any T ≥ 0 | blind at member level; fails DH at L ≥ 1.86 | as Weil | missing steps 1–2 | window Weil positivity (G1) |

**What property would be needed.** A family satisfying S for all of ζ, EP5, DH and FK5 (these are free and
universal: self-adjointness of a rank-one perturbation, |χ| ≠ 1, heat smoothing) together with a convergence
theorem C that:
- (α) uses multiplicativity of coefficients, which is absent for EP5/DH;
- (β) uses something beyond positivity of Euler coefficients, which is present for FK5;
- (γ) reaches every compact subset of a neighbourhood of the critical line.

**Why it collapses (PROVED in FF; CITED-READ/CONJECTURED for Q).** For Euler-product approximants, the maximal
open set of local-uniform convergence is exactly the zero-free half-plane:
- FF: radius of log P is 1/max|α|.
- Q: Gonek's converse; Conrad.

So C restricted to "σ > ½ + δ" is a zero-free region. Theorems strictly weaker than RH give only the classical
regions, which are known and do not reach the line. Non-Euler approximants (Jensen, heat flow, spectral triples)
converge freely or numerically, but their convergence is EP5/DH-blind, so the ζ content sits in the members' RH at
the limit (Λ ≤ 0, all d, window Weil positivity).

**One positive observation** (COMPUTED, not a mechanism): EP5's and DH's off-line zeros are present in *finite*
Euler data. A_X locates them to 6e-3 at X = 10³. The off-line-zero mechanism of sums is finitary, while ζ's finite
models have no off-line zeros at all. That asymmetry is gate0's "one Euler product" requirement again. Turning it
into RH needs C, which is the zero-free region.

## Verdict: NO

Precise failure point: the convergence step (C). For every structural family, either:
- the members' RH is EP5/FK5-blind and the limit step is RH (dBN: Λ ≤ 0; Jensen: uniformity in d; CCM: window
  Weil positivity), or
- the members' RH is ζ-specific (Gonek sum form), but convergence near the line ⇔ the zero-free half-plane
  (Gonek's converse, FF radius 1/max|α|).

No approximant property separates ζ from EP5, DH and FK5 while being strictly weaker than RH.

## Files
- `common.py`: helpers (BLAS pinned; EP5, Q1, DH definitions).
- `m1_heat_flow.py` → `out/m1_heat_flow.txt`: Epstein kernels, L-side check, EP5 off-line zero under the heat flow.
- `m2_jensen.py` → `out/m2_jensen.txt`: kernel signs, Jensen hyperbolicity (arb), GORZ shape.
- `m3_euler_models.py` → `out/m3_euler_models.txt`: fixed-s divergence of Z_X; A_X zeros for EP5 and DH;
  formal-log coefficients; FF calibration.
- `refs/`: gonek_0704.3448, 0903.2024 (Connes–Consani), 1902.07321 (GORZ).

---

## Addendum: cross-check against the prior results sent by the lead (from 23)

- **(d) H_t, consistent.** Newman's Λ ≥ 0 (kernel-checked, Arda #679) gives non-real zeros for t < 0, so the side
  t < 0 is the wrong side for Hurwitz.
  - §1 uses the other side, t ↓ 0⁺. Those members are proved real-rooted only for t ≥ 0.2 (Polymath 15, CITED).
  - On (0, Λ_upper) their real-rootedness is exactly the open question, Λ ≤ 0 ⇔ RH.
  - So both sides fail. From below it fails by Newman (PROVED on main). From above, real-rootedness down to t = 0⁺
    is RH. The EP5 computation (Λ_EP5 > 0.26) adds only the kill-test datum.
- **(e) Gonek / Z_X: reused, not re-derived.**
  - §2's member-level claims agree with SEMI-1 (`next/semi/semilocal.md`: C1 = Gonek's symmetrised
    product, excellent positions, no sign, DH fails structurally at P ≥ 7).
  - They also agree with LY-1 E (`ly1/E/THEOREM.md`; on main as DBNEulerModelRH: RH only for
    |σ − ½| ≤ y < ½ above 2π e^{Λ_X(y)}, with poles of E_X(1−s) on Re s = 1, i.e. pole shadows).
  - What is new in m3 is three things not in SEMI-1/LY-1:
    - (1) fixed-s divergence of the holomorphic Z_X as X → ∞, the precise reason Hurwitz cannot be applied;
    - (2) A_X for EP5 reproducing the off-line zero, where SEMI-1 did DH only;
    - (3) the formal-log and FK5 blindness of Gonek's Thm 6.2, together with the FF identity "convergence
      half-plane = zero-free half-plane".
- **(f) GORZ, VERIFIED in the primary text** (arXiv:1902.07321v2, `refs/1902.07321.txt`).
  - Thm 1: "If d ≥ 1, then J^{d,n} is hyperbolic for all sufficiently large n." Thm 2: d ≤ 8, every n ≥ 0.
  - Line 47 says RH ⇔ hyperbolicity for *all* d and n, and n = 0 suffices.
  - So Thm 1 does not give RH: it is fixed d with large shift, and RH needs n = 0 for all d. That is a logical
    consequence of the statements (PROVED).
  - CORRECTION to the memory item: the arXiv v2 text contains **no explicit sentence** saying the results do not
    imply RH (grep for "imply" / "Hypothesis"). Any such remark would be in the PNAS version or a talk
    (UNVERIFIED).
- **(g) 12.1 dichotomy** (kernel-checked RvMBridgePF.rh_iff_poleFree_weil_shift_semibounded: for every c,
  semibounded ⇔ RH).
  - This sharpens §6. Any approximant family whose limit object is a Weil-type form that is only semibounded
    collapses, because semiboundedness is already RH.
  - CCM's step 2 (minimal eigenvector of QW_λ near k_λ) needs control of the bottom of QW_λ uniformly in λ. That
    is at least as strong as semiboundedness of the pole-free shifted Weil form, so it is RH by 12.1.
  - This upgrades §6's "CONJECTURED via the DH coincidence" to a collapse *if* step 2 implies uniform
    semiboundedness. That implication is UNVERIFIED, but the direction (step 2 ⇒ bounded-below bottom
    eigenvalue) looks immediate. The verdict is unchanged: NO.

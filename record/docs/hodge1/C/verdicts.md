# HODGE-1 / C: adversarial verdicts on B/structure.md (2026-10-12)

Agent `adversary`. `conjecture1_proved = False`. No Lean, no git. Every number below comes from a script in
`C/src/`, with its output in `C/out/`. Interpreter: `[local engine dir]/venv/bin/python`, BLAS pinned to one thread.

## 0. Independent implementation and anchors

**Implementation (`C/src/pw.py`).** It is written from the explicit formula, not adapted from B/src.
- **Basis.** Discontinuous piecewise Legendre polynomials, orthonormal in L^2, so M = I. The mesh of [-L, L] is
  symmetric. Its breakpoints include the strip edges ±(log 2 - L), the ends ±L and 0. There are `nsub` elements per
  gap, and `grade` geometric layers (ratio 0.35) on both sides of every edge and end.
- **What the basis contains.** Functions concentrated in a strip, functions that jump at a strip edge, and functions
  concentrated at an endpoint. B's global Legendre basis P_k(x/L) has none of these cheaply.
- **Quadrature.** Every form is an integral over the lag x of a kernel times the cross-correlation
  F_ij(x) = ∫φ_i(y)φ_j(y - x)dy.
  - In y the integral is exact: Gauss on the overlap, where the integrand is a polynomial.
  - In x, composite Gauss is used on the pieces where F_ij is a polynomial. Pieces are split geometrically toward
    the 1/x pole of K's kernel.
  - K uses the subtracted form ∫ e^{-x/2}(2f(0) - f(x) - f(-x))/(1 - e^{-2x}) plus a constant (mpmath).
- **Sectors.** Taken from the signed reflection matrix. H in each sector is the null space of ∫g e^{x/2}.
- **Discretisation ladder** (nsub, p, grade), with total dimension n:

  | (nsub, p, grade) | n at L = 0.45 |
  |---|---|
  | (2, 8, 0) | 72 |
  | (3, 12, 2) | 312 |
  | (4, 14, 4) | 600 |
  | (6, 16, 6) | 1020 |

**Validation (`validate.py` → `out/validate.txt`).**

| check | result |
|---|---|
| K by the x-space matrix vs the Fourier side (1/2π)∫\|ĝ\|²(Re ψ(1/4+ir/2) - log π)dr, mpmath, smooth g | agree to 2e-15 |
| same, C³ g on two elements | agree to 2e-13 |
| same, the box 1_[-L,L] (a jump; analytic tail of the Fourier integral beyond R = 4000) | agree to 1.5e-10 |
| full form λ_min(K + POLE - w2 Q2) at L = 0.5 | 9.33168e-7 (even), converged to 1e-11 on the ladder |
| anchor at L = 0.5: `reconcile.py` (rerun, `out/reconcile_rerun.txt`) | 9.4120e-7 (K = 30), 9.3766e-7 (K = 40) |
| CC1 minimum at L = (log 2)/2 | 1.329301e-3, against the anchor 1.3294e-3 (reconcile) |
| explicit formula on H: the even minimiser at L = 0.45 | K - w2 Q2 = 0.0660746; 2Σ over 2000 zeros of \|ĝ(γ)\|² = 0.0658396 |

Notes on the anchors:
- **Floor at L = 0.5.** The anchor is a Ritz upper bound and is still decreasing in K. B's N = 24 value is 9.3654e-7.
  My converged value is 0.48% below the K = 40 anchor and below every polynomial value, as it must be.
- **Explicit formula.** The pole term is 9e-17. The missing zero tail is about 2.2e-4, estimated from
  |ĝ(γ_2000)|² = 3.9e-8 and the zero density. This checks the whole convention: K, the pole, Q2, w2 and H.

**Independent CC kernel (`ccker.py` → `out/ccker.txt`).**
- **Prolates.** Even prolates come from a Nyström discretisation of 2cos(2πxw) on [0, 1], with 64 Gauss nodes. This
  is not B's Legendre tridiagonal method. (λξ)(t) is evaluated for every t through the eigen-relation, with no
  division by λ.
- **ε and Qε.** ε(e^u) is computed by quadrature. Qε = -ε_uu + ε/4 comes from Chebyshev differentiation on [0, 1.3].
- **K_I.** Discretised by Galerkin in the piecewise basis, not by Nyström.
- **Checks:**
  - λ_0..5 agree with CC to all printed digits.
  - Σλ² = 2(Si(4π)/(4π) + 1) to 1e-13.
  - ε'(1+) = 22.996475683951 against the certified 22.99647568387053, a difference of 8e-11. The Chebyshev slope at
    u = 0 gives 22.996475683867.
  - K_I at |I| = log 2 has top eigenvalues 1.051563, 0.686513 and 0.028754, identical at three discretisations. These
    equal B's values. They differ from CC's printed (127) values (1.05158, 0.686494, 0.0288921) in the fifth digit, and
    in the third digit for the third eigenvalue. Two independent methods agree with each other, so CC's printed third
    value is probably low-precision.

---

## Claim 1 (2a: disjoint strips, |Q2(g)| ≤ ||g 1_strips||²): **CONFIRMED (PROVED)**

The argument, line by line.

**Definitions.** f(x) = ∫g(y) g̅(y - x) dy, and Q2(g) = f(ℓ) + f(-ℓ) with ℓ = log 2. Then
f(-ℓ) = conj f(ℓ), so Q2(g) = 2 Re ∫ g(y) g̅(y - ℓ) dy. This is a Hermitian form, so the argument needs neither
real g nor real coefficients. For real g it is 2∫g(y)g(y - ℓ)dy.

**Where the integrand lives.** With supp g ⊂ [-L, L], the integrand is nonzero only for y ∈ I+ = [ℓ - L, L] and
y - ℓ ∈ I- = [-L, L - ℓ]. Hence Q2(g) = 2 Re⟨g_+, τ g_-⟩, where τh(y) = h(y - ℓ) is an isometry of L²(I-) onto
L²(I+), g_± = g·1_{I±}, and both strips have length δ = 2L - ℓ.

**Disjointness.** I- and I+ are disjoint iff L - ℓ < ℓ - L, that is, iff L < ℓ. Every L in the window satisfies this,
since (log 3)/2 = 0.549 < log 2. The strips are nonempty iff L > ℓ/2.

**The bound.** By Cauchy-Schwarz and AM-GM,
|Q2(g)| ≤ 2||g_+|| ||g_-|| ≤ ||g_+||² + ||g_-||² = ||g 1_strips||².
The last equality uses disjointness. In either sector ||g_+|| = ||g_-||, so the AM-GM step loses nothing there.

**Spectrum.** Q2 = τ + τ* with τ a partial isometry from I- onto I+, and τ² = 0 on [-L, L], since 2ℓ > 2L. So the
spectrum is {-1, 0, +1}, with ±1 of infinite multiplicity (g = h ± τh). Correct as stated.

The proved consequence is used in claim 3: K - w2 Q2 ≥ K - w2 Π for every g, and so on every subspace.

## Claim 2 (1a: "K - w2 Q2 ≥ SoninTr on H fails for every L in the window"): **CONFIRMED (PROVED), with one numerical correction**

The argument holds.
- **The difference.** S = SoninTr = K + E (cc_thm47: SoninTr = archW + Re E_plus), so
  (K - w2Q2) - S = -E - w2Q2. Both terms are bounded on L², so the unbounded K cancels exactly.
- **-E is compact.** It is the form of a continuous kernel ε(e^{|x - y|}) on the compact square [-L, L]², hence
  Hilbert-Schmidt.
- **The eigenvalue +1.** Take g = h + τh with h ∈ L²(I-). Expanding gives Q2(g) = 2||h||² = ||g||². The three cross
  terms vanish because I- ∩ I+ = ∅ and 2ℓ > 2L.
- **The sequence.** Take h_n oscillating, so that g_n ⇀ 0 with ||g_n|| = 1. Then -E(g_n) → 0. The two H-functionals
  ∫g e^{±x/2} are L²-continuous, so they tend to 0, and an o(1) L²-correction puts g_n in H. This changes the bounded
  form by o(1). Hence inf over H of (-E - w2Q2)/||g||² ≤ -w2.
- **Reflection.** h + τh can be symmetrised into either sector: the reflection of h + τh is h' + τh' with
  h' = τ^{-1}Rh ∈ L²(I-). So the claim holds in each sector separately.
- **Range.** The argument needs only L > ℓ/2.

Numerics (`claim1a.py` → `out/claim1a.txt`), on the ladder up to n = 1224:

| L | inf (-E - w2Q2)\|H, both sectors | SoninTr\|H, even | SoninTr\|H, odd |
|---|---|---|---|
| 0.40 | -0.490129 = -w2 (6 digits) | 0.090 | 0.284 |
| 0.45 | -0.490129 | 0.047 | 0.163 |
| 0.549 | -0.490129 | 0.014 | 0.054 |

The SoninTr column checks CC Thm 4.7 (SoninTr ≥ 0). **Correction:** B's "λ_min(-E - w2Q2|H) = -0.48 at L = 0.549" is
an unconverged polynomial value. The converged infimum equals -w2 to 6 digits, at the bound that the compactness argument gives.

## Claim 3 (headline, 2b: λ_min(K - w2·1_strips | H), L1 = 0.4775): **CONFIRMED (VERIFIED-NUMERICALLY); no basis artefact**

Source: `strip.py` → `out/strip_std.txt`, and `l1.py` → `out/l1.txt`. All discretisations agree to ≤ 2e-5. The
finest, (6, 16, 6) with n = 1020, gives:

| L | strip, even H | strip, odd H | c*/w2 even | truth K - w2Q2, even H | truth, odd H | B (strip, even) |
|---|---|---|---|---|---|---|
| 0.40 | +0.223094 | +0.589593 | 1.89959 | +0.225160 | +0.779362 | 0.223 |
| 0.45 | **+0.060606** | +0.430625 | 1.25001 | +0.066074 | +0.483103 | 0.0606 |
| 0.47 | +0.016616 | +0.329293 | 1.06925 | +0.036338 | +0.345208 | 0.0166 |
| 0.4775 | +0.000112 | +0.289924 | 1.00047 | +0.028300 | +0.300927 | 0.00015 |
| 0.48 | -0.005497 | +0.276889 | 0.97724 | +0.025938 | +0.287023 | -0.0054 |

**My L1.** λ_min(K - w2Π | H_even) = 0 at **L1 = 0.477550** (bisection, identical at (3,12,2) and (4,14,4)). The
odd sector crosses only at L = 0.541733. The margin at L = 0.477 is 1.23e-3.

**Margin at 0.45.** 0.060606 in units of ||g||² (even sector, which binds). The 6-digit value is stable across
n = 72 → 1020. Doubling the x-quadrature changes it by < 1e-12. The precision is float64 with an orthonormal basis,
so the absolute error is about 1e-13.

**Artefact analysis.** The polynomial-basis false positive for -E arises because -E is compact: its negative
directions are high-frequency spikes, whose cost the form does not see. Two facts rule out the same thing here.
1. **Structure.** K's symbol grows like (1/2)log|r|, so K is coercive at high frequency, and Π is bounded. Any
   minimising sequence of K - w2Π is therefore precompact in L². The infimum is a genuine eigenvalue, attained by a
   function the basis can resolve. Concentrating g in the strips or oscillating it raises K without bound while gaining
   at most w2||g||².
2. **Tests.**
   - My basis lets g jump at the strip edges, concentrate at ±L (6 grading layers) and live entirely in a strip.
   - The Ritz values decrease monotonically and stop changing in the 6th digit.
   - They agree with B's smooth polynomial values to ≤ 4e-5. B's 0.00015 at 0.4775 is my 0.000112, an L1 shift of
     5e-5.

So B's polynomial numbers were not inflated.

**Ritz caveat (applies to B's numbers and mine).** Every λ_min above is a Ritz value, an upper bound on the true
infimum. Convergence is strong numerical evidence, but a proof of "K ≥ w2Π on H" would need a lower bound.

**Controls** (`controls.py` → `out/controls.txt`). The strip bound is **not prime-specific**. Rows are fake inputs
(lag log q, weight log q/√q); columns are the strip bound on H, even and odd.

| input | L = 0.45 even | L = 0.45 odd | L = 0.47 even | L = 0.47 odd |
|---|---|---|---|---|
| q = 1.9 | +0.070 | +0.340 | +0.017 | +0.237 |
| q = 2.1 | +0.062 | +0.464 | +0.0078 | +0.402 |
| 1.05 w2 | +0.049 | +0.420 | +0.0046 | +0.314 |

Full positivity fails for all three (λ_min(G) between -6.1e-2 and -5.9e-4). This is expected and harmless for a
statement on H, because (H) itself holds for these fakes. But it means **the strip result cannot satisfy Gate 0's "fails
on the controls" clause.** That clause can only be met by the Schur step (S).

## Claim 4 (on H, W = K - w2 Q2, so (H) ⇒ Weil positivity on H): **CONFIRMED (PROVED)**, with H stated precisely

**H as a condition on g.** For real Weil test functions g supported in [-L, L]:

    H = { g : ∫ g(x) e^{x/2} dx = 0  and  ∫ g(x) e^{-x/2} dx = 0 } = { ĝ(i/2) = ĝ(-i/2) = 0 },   ĝ(z) = ∫ g e^{izx}.

Equivalently, H = H_e ⊕ H_o with ∫ g_e cosh(x/2) = 0 and ∫ g_o sinh(x/2) = 0. This holds because
∫g e^{±x/2} = ∫g_e cosh ± ∫g_o sinh.

**Why W = K - w2Q2 on H.**
1. POLE(g) = ∫f·2cosh(x/2) = 2(∫g e^{x/2})(∫g e^{-x/2}). The substitution z = y - x factorises the double integral.
   It is 0 on H.
2. The prime side is Σ Λ(n) n^{-1/2}(f(log n) + f(-log n)) over log n < 2L < log 3. That leaves only n = 2; n = 4
   needs 2L > log 4.

So W = K - w2Q2 exactly on H, for every L < (log 3)/2. K and Q2 commute with the reflection, so the form is
block-diagonal and λ_min(W|H) = min over the two sectors. (H) therefore implies W ≥ 0 on H. The explicit-formula
check in section 0 confirms the convention numerically.

**Two remarks the lead should know.**
- **Pole-free sets.** The pole term already vanishes on the larger, non-linear set H1 ∪ H1', where
  H1 = {∫g e^{x/2} = 0}. H1' is the one-condition, Lean pole-free class.
  - On H1, W = K - w2Q2 ≥ 0 numerically, but thinly: 2.37e-3 at L = 0.45 and 6.6e-4 at 0.4775.
  - **The strip bound fails badly on H1**: λ_min(K - w2Π | H1) = -0.547 at 0.45.
  - So the strip route needs the full two-condition class H. It cannot reach the one-condition class.
- **Already a theorem.** "Weil positivity on H for (log 2)/2 < L ≤ 0.4775" is already a special case of the
  kernel-checked certificate theorem KWin2_BridgeHeavy, which gives positivity for all g with 2L ≤ 1, i.e. L ≤ 0.5. A
  Phase-1 result on H is new only as a *method* (a prime-free reduction). It is not new as a statement.

## Claim 5 (2c, k = 1 low/high split, 0.0416 at L = 0.45): **CONFIRMED in form; B's numbers slightly high (unconverged)**

Source: `split2c.py` → `out/split2c.txt`, and `split2c_cross.py`. The bound is
λ_min[[κ1 - w2⟨v1,Q2v1⟩, -w2β], [-w2β, κ2 - w2]], with β = ||P_⊥ Q2 v1|| inside H.

Even sector, converged (6 digits):

| L | κ1 | κ2 | a | β | k = 1 bound | B |
|---|---|---|---|---|---|---|
| 0.40 | 0.402821 | 1.019806 | 0.267578 | 0.366788 | +0.176159 | 0.177 |
| 0.45 | 0.284122 | 0.901778 | 0.080286 | 0.247260 | **+0.040694** | 0.0416 |
| 0.47 | 0.240234 | 0.858186 | 0.048484 | 0.266055 | +0.002028 | 0.0030 |
| 0.50 | 0.177716 | 0.796141 | 0.039686 | 0.396955 | -0.062917 | -0.062 |

- **B's convergence was not reached.** B's N = 16/24/32 sequence (0.0424, 0.0416, 0.0413) was still falling. The
  limit is 0.04069.
- **Crossing.** The k = 1 bound crosses 0 at L = 0.470991, so B's "L1 ≈ 0.47" is right.
- **Odd sector.** 0.382 at 0.45, comfortable.

**Flags for any proof built on 2c:**
1. κ1 and κ2 are Ritz values, i.e. upper bounds. The proof needs a **lower** bound on κ2 = inf K over H ⊖ v1. A Ritz
   value cannot supply it.
2. The 2×2 reduction assumes v1 is an *exact* eigenvector, so that K(v1, w) = 0. In a pen-and-paper version v1 will be
   an explicit approximation. Then the off-diagonal entry must include the residual ||P_⊥ K v||, and κ2 must be a lower
   bound for K on v^⊥.
3. **2c is dominated by 2b.** At L = 0.45 the k = 1 bound gives 0.0407 and the strip bound 0.0606. Using Q2 ≤ Π on the
   complement instead of |Q2| ≤ 1 gives 0.0549. The k = 1 version also reaches less far (0.4710 against 0.4776).

## Claim 6 (1b(i): -E ≥ 0 on CC's two-condition class up to L = 0.5057, k-side test): **CONFIRMED; one of B's side numbers is an artefact**

**The k-side identity, re-derived independently.**
- Take g = k' - k/2 with k ∈ C_c(I), and set h = k * k~. Then f = (-∂² + 1/4)h.
- e(v) = ε(e^{|v|}) is even, with e(0) = 0 and a kink e'(0±) = ±ε'(1+). So, distributionally,
  e'' = e''_cl + 2ε'(1+)δ_0.
- This gives E(f) = ∫h·Qε - 2ε'(1+)h(0), that is,

      -E(g*g~) = 2ε'(1+)(||k||² - ⟨k, K_I k⟩),   with K_I kernel χ(|y - x|) and χ = Qε(e^u)/(2ε'(1+)).

- k has compact support iff ∫g e^{-x/2} = 0. On the class, ∫g e^{x/2} = -∫k e^{x/2} and ∫g = -(1/2)∫k.
- C_c is dense in L²(I) and the k-form is L²-continuous, so -E ≥ 0 on the class ⟺ λ_max(K_I | class) ≤ 1. This is
  the correct test. A polynomial g-basis approximates the k-side eigenfunctions, which do not vanish at ±L, only slowly.

Crossings where λ_max = 1 (Galerkin, identical to 6 digits at (4,10) and (6,14); `out/ccker.txt`):

| class | k-side condition | my crossing L | B |
|---|---|---|---|
| one condition (∫g e^{-x/2} = 0) | none | 0.279130 | 0.27913 |
| **CC two-condition (∫g e^{-x/2} = ∫g = 0)** | ∫k = 0 | **0.505738** | 0.50575 |
| H = H_e ⊕ H_o | ∫k e^{x/2} = 0 | 0.503988 | 0.50400 |
| H + mean | both | **no crossing for L ≤ 0.65** | 0.57655 |

On CC2, λ_max = 0.686601 at L = 0.3466, 0.923539 at 0.45 and 0.993525 at 0.50. B's margins (0.687 and 0.923) match.

**Artefact found in B's hside.py.**
- **Cause.** The χ table is a Chebyshev interpolant on [0, UMAX = 1.12] and is extrapolated for lags 2L > 1.12. So
  every B k-side value with L > 0.56 is garbage. B's χ is 174 at u = 1.15 and 5e12 at u = 1.20. Mine, evaluated
  directly, is -0.28 and -0.73 (`hmean_scan.py`; `cmp_B_chi.py` → `out/cmp_B_chi.txt` runs B's table against mine).
- **Size.** B's CC2 λ_max at L = 0.6 is 6.8e9.
- **Correct values.** λ_max(K_I | H + mean) is 0.826673 at 0.5766 and 0.935580 at 0.65. The "0.57655" crossing is
  spurious. The true one, if any, lies above 0.65.
- **Scope.** B's qualitative statement ("covers the window") is still true. The CC2, H and one-condition crossings are
  all below 0.56 and unaffected.

Caveat: Galerkin λ_max are lower bounds for the true λ_max, so these crossings are numerically converged, not
rigorous.

## Side checks (not among the six claims, recomputed because they were cheap)

- **Sonin split 1b(ii)** (`sonin_split.py`): λ_min(S - w2Q2 | H_even) is +0.00277 at 0.39 and -0.03440 at 0.40. The
  odd value at 0.45 is +0.13704. These match B (0.0029, -0.034, 0.137), so the Sonin route's L1 = 0.390 is confirmed.
- **Even Schur margin** (`schur_check.py`): -1 - ρ_even, converged on the ladder, against B's Legendre values:

  | L | mine | B |
  |---|---|---|
  | 0.45 | 1.31245e-5 | 1.32e-5 |
  | 0.50 | 7.35708e-7 | 7.38e-7 |
  | 0.549 | **4.30635e-8** | 4.34e-8 |

  The even floor at 0.549 is 5.61669e-8 (PLAN: 5.63e-8). The knife edge is about 0.8% thinner than B reports. n_neg(X)
  is 1 throughout, consistent with B's (H)+(S) criterion.

## Strongest result supported

**VERIFIED-NUMERICALLY (not proved).**
- **Class.** H = {g real, supp g ⊂ [-L, L], ∫g e^{x/2} = ∫g e^{-x/2} = 0}, the two-condition pole-free class.
- **Range.** (log 2)/2 < L ≤ L1 = 0.47755.
- **Statement.** W(g) = K(g) - w2 Q2(g) ≥ λ(L)·||g||² on H.
- **Margins.** λ(0.45) ≥ 0.0606 through the strip bound (the truth is 0.0661). λ(0.47) ≥ 0.0166, and
  λ(0.477) ≥ 1.2e-3. The odd sector has margin ≥ 0.29 throughout.
- **Precision.** About 1e-6 in discretisation, about 1e-13 in arithmetic.

**PROVED steps.**
- (a) On H the pole term vanishes and the prime side is exactly w2 Q2, so W = K - w2 Q2 (claim 4).
- (b) |Q2(g)| ≤ ||g 1_strips||² for L < log 2 (claim 1).
- Together these give W ≥ K - w2·1_strips on H.

**The inequality that still needs a proof:** K(g) ≥ w2 ||g·1_{[-L, L-log 2] ∪ [log 2-L, L]}||² for g ∈ H, with
(log 2)/2 < L ≤ 0.4775. This is a prime-free archimedean uncertainty inequality. It is not proved here. It needs
*lower* bounds; Ritz values are upper bounds. On H_even its sharp constant is c* = 1.250·w2 at L = 0.45 and 1.0005·w2
at L = 0.4775.

**Limits of this result.**
1. It says nothing about full positivity. The pole/Schur step (S) is untouched, and all prime specificity lives there:
   the strip bound holds for q = 1.9, q = 2.1 and 1.05·w2, where W fails.
2. It fails on the one-condition class H1 (-0.547 at 0.45), even though W ≥ 0 there.
3. As a statement it is already implied by the certificate theorem KWin2_BridgeHeavy (L ≤ 0.5). Its value would be a
   conceptual, prime-free *proof*, not a new range.

Gate-0 reading: the GO criterion for full positivity is **not** met, in agreement with B. The H-only target is sound,
reproducible, and free of basis artefacts.

## Reproduction

    cd hodge1/C/src; PY=[local engine dir]/venv/bin/python
    $PY validate.py        # K Fourier check, anchors 9.33e-7 / 1.3293e-3, explicit-formula zero sum
    $PY strip.py 0.40,0.45,0.47,0.4775,0.48     # claim 3 ladder
    $PY l1.py              # L1 bisection (even 0.477550, odd 0.541733), quadrature check
    $PY controls.py        # fakes, one-condition class H1
    $PY claim1a.py 0.40,0.45,0.549              # claim 2
    $PY split2c.py 0.40,0.45,0.47,0.50; $PY split2c_cross.py   # claim 5
    $PY ccker.py; $PY hmean_scan.py              # claim 6, CC kernel checks, B's UMAX artefact
    $PY sonin_split.py; $PY schur_check.py       # side checks
    # anchor: cd B/scripts && $PY reconcile.py  (out/reconcile_rerun.txt)

## Addendum (claim 4, at the lead's request): the strip bound on BOTH pole-free classes

Source: `classes.py` → `out/classes.txt`. Results are identical at (3,12,2) and (4,14,4) to ≤ 1e-6.

The two classes:
- **One-condition (Lean's class).** H1 = {paperFT g(i/2) = 0} = {∫g e^{-x/2} = 0}. It is not reflection-invariant, so
  the even and odd parts mix. The reflected class {∫g e^{x/2} = 0} gives identical numbers.
- **Two-condition.** H = H_e ⊕ H_o.

K is archW without poles. Each cell is λ_min.

| L | one-cond: K - w2Π | one-cond: K | one-cond: K - w2Q2 | two-cond: K - w2Π | two-cond: K | two-cond: K - w2Q2 |
|---|---|---|---|---|---|---|
| (log 2)/2 | +0.072323 | +0.072323 | +0.072323 | +0.547035 | +0.547035 | +0.547035 |
| 0.36 | +0.006925 | +0.032955 | +0.048066 | +0.476387 | +0.508826 | +0.477884 |
| 0.37 | -0.056215 | +0.004503 | +0.035911 | +0.407263 | +0.481273 | +0.410477 |
| 0.40 | -0.265465 | -0.076825 | +0.014514 | +0.223094 | +0.402821 | +0.225160 |
| 0.45 | -0.547202 | -0.200929 | +0.002369 | +0.060606 | +0.284122 | +0.066074 |
| 0.47 | -0.632893 | -0.247196 | +0.000958 | +0.016616 | +0.240234 | +0.036338 |
| 0.4775 | -0.661961 | -0.264108 | +0.000658 | +0.000112 | +0.224247 | +0.028300 |

Where each inequality stops holding (bisection):
- **Strip bound, one-condition class:** L1 = 0.361177.
- **K alone, one-condition class:** K ≥ 0 only up to L = 0.371606. This reproduces [owner]-23's 0.0723, 0.547
  and ~0.37.
- **Strip bound, two-condition class:** L1 = 0.477550.

**Conclusion.**
- On the one-condition class the strip route reaches only (log 2)/2 < L ≤ 0.3612, with margin 6.9e-3 at L = 0.36.
- The obstruction is K itself, not the strip bound. K becomes indefinite on H1 at L = 0.3716. Past that point no
  inequality of the form K ≥ c·(positive) can work, although W = K - w2Q2 stays positive (2.4e-3 at 0.45). In the
  cross-sector directions the prime term *helps*. Q2 is not dominated by Π there, and the strip replacement throws
  away a sign.
- A theorem at L1 = 0.4775 must therefore be stated on the TWO-condition class ĝ(i/2) = ĝ(-i/2) = 0. The
  one-condition Lean reduction needs either the extra condition paperFT g(-i/2) = 0, or a different argument on
  0.3612 < L.

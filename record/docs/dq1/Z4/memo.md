# Z4: zero-free twist and precision — X2's twist brackets rebuilt on Y1's zero-free chain, the four-prime twist spectrahedron at L = 1.15, the certified precision law, and the B3 energy budget (wave 5, agent Z4, 2026-11-01)

AI work, same session, NOT reviewed by bb, NOT an operator read-back. conjecture1_proved = False, which is a status, not a
prediction. **Nothing here is progress on RH.** Brief: dq1/WAVE5.md (e574af4a) §3 Z4, §2 (soundness), §4 (rules); WAVE4.md
(1a847b4f) §1–§2.

**Labels.** PROVED = argued in full here. CERTIFIED = python-flint 0.6.0 ball arithmetic (Arb), every operation enclosed, every
remainder bounded (trust class ARB; same-session code, unreviewed). COMPUTED = float/mpmath, or an Arb run that is not a
certificate (approximate eigensolvers, model compressions). RECORD = a team file, quoted with file:line and md5. CITED-READ = read
at source this session on alphaXiv, with page. FROM MEMORY = none is load-bearing.

**No zero of ζ enters any certificate in this memo.** The inputs are Λ(n) for log n ≤ 2L′, the digamma function, π, X1's Arb
Schur bound λ ≥ λ_max(P_{L′}) (Y1's chain), W1's archimedean kernel for ζ (Y1's class engine), and exact dyadic twist angles.

---

## 0. One screen

1. **X2's brackets were already zero-free; the new thing is the chain that reaches L = 1.15.** X2's full-class twist brackets at
   2L = 1.07 and log 3 (X2/memo.md:1499–1502) use Liu's pointwise comparison on the prime side, which needs no operator bound
   below log 3 and consumes no zero. Above log 3 the comb's sup exceeds Ω on the whole head, so a twist bracket needs Y1's
   operator-bound chain. **Y1's chain goes through verbatim for every unimodular twist** (§1.1, PROVED: X1's λ is a Schur test on
   |kernel|, and (C4), (C5), (C8) use only |comb_θ| ≤ A), so only the head changes, and the head is an **affine family** in
   (cos kθ_p − 1, sin kθ_p) built in one pass over Y1's Bessel tables (§1.2).
2. **2L = 1.07, both ends zero-free and tighter than X2 (§3):** 3.5400000e−5 ≤ θ*(2L = 1.07) ≤ 3.6745001e−5 (ratio 1.038;
   X2: [3.4499999e−5, 3.6785e−5], ratio 1.066, 5.8 CPU-h). Cost here: 39 CPU-s for the head plus 7 s per vertex. The lower end is
   X2's tangent-triangle argument on Y1's head (three verified Choleskys); the upper end is a certified negative Rayleigh
   quotient on V_160 of the exact twisted class Gram (Y1's A5 engine plus the antisymmetric atom).
   - Y1's chain re-parametrised (T = 400, T♯ = 440, N = 560) keeps 96 % / 97 % of the class margins at this window, against
     84 % / 86 % for X2's Ω₀ = 200 Liu comparison.
   - X2's two-state law is now a certified sandwich: θ*/√(λ_eλ_o) ∈ [16.44, 17.70] ∋ 1/|d| = 17.07.
3. **The four-prime twist spectrahedron at L = 1.15, zero-free (Y0 Q3; §4).** Certified on the FULL class, for every complex
   g ∈ C_c^∞(−1.15, 1.15) and every |φ| ≤ θ_p on each axis:
   W_φ ⪰ 2.23e−45 ‖g‖² for |φ| ≤ θ_2 = 5.4124e−41, θ_3 = 3.6509e−39, θ_5 = 1.0101e−33, θ_7 = 2.9359e−26 (each 0.99 or 0.985 of
   its two-state value; deviation terms ≤ 1e−51). Upper ends from certified negative witnesses on V_256: θ*_2 ≤ 9.4018e−41, θ*_3 ≤ 6.3544e−39, θ*_5 ≤ 1.7936e−33,
   θ*_7 ≤ 5.5269e−26 (bracket ratios 1.74–1.88, set by V_256's class convergence); λ*(1.15) ≤ 2.0058e−43 zero-free (X1's upper
   end was 4.8118e−43).
   - **The region is very anisotropic.** The first-order coupling of ζ's even and odd ground states through the atom at n is
     d_n = −0.150 (2), −2.2e−3 (3), −3.7e−6 (4), −8.0e−9 (5), −2.8e−16 (7), −1.2e−21 (8), −5.7e−28 (9), i.e.
     |d_n| ≈ (2L − log n)^{22}: the minimiser's edge-vanishing order sets the tolerance at each prime, and θ*_p grows by 15
     orders from p = 2 to p = 7. Orthogonal to the coupling vector the first-order term vanishes but the second-order coupling to
     the excited odd states (3.3e−33, …) does not: the model root is at |θ| ≈ 1.1e−36, and a point at |θ| = 1.0e−36 is CERTIFIED
     window-positive on the full class (W_φ ⪰ 4.49e−45 on the whole segment), 2e4 times farther than the p = 2 tolerance (§4.4).
   - Y0's prediction θ*_2(1.15) ≈ [3.5e−41, 1.2e−40] (matrix_v2.md:576) is confirmed at 5.47e−41 (the ratio θ*/λ_e is 460 here,
     not 250: the odd/even margin ratio has grown from 200 at T1 to 4800).
   - Calibration: the real primitive characters of conductor 3, 4, 5, 7, 8 in ζ's frame are certified negative on V_128 at
     −1.6 … −2.5 (§4.5), as expected (the Liouville point is barred from 2L = 0.7268, X2).
4. **Q5, the certified precision law (§5).** On the certified brackets, Zhu's ratio R(L) = (−ln λ*)/(2π²N(T*)/ln N(T*)) is NOT a
   constant: R ∈ [0.680, 0.693] (0.8), [0.871, 0.876] (1.0), [0.902, 0.910] (17/16), [0.937, 0.949] (1.15), ≤ 1.019 (1.495),
   ≥ 0.618 (1.75). A two-parameter refinement R = 1 − 1.874·N(T*)^{−1.303} (COMPUTED) passes the 17/16 and 1.15 brackets,
   misses 0.8 and 1.0 by 0.1–0.4 orders, and predicts −log₁₀ λ*(1.75) ≈ 161 (Y1's independent design target: ≈ 160) and
   ≈ 92 at 1.495 (certified: ≤ 95.5). The interval residuals are the deliverable; the law is a fit.
5. **Y1 B3, the coupled multi-band certificate (§6).** Lemma B is about the sign of a band form; a certificate needs its
   magnitude relative to the TOTAL energy, i.e. an energy budget for the symbol's negative set E. Two sources read at source:
   Abreu–Speckbacher (2607.19192, Thm 1.1, p. 1: concentration on E ≤ concentration on one interval of measure |E|, the
   Donoho–Stark conjecture) — useless here because |E| is tens of units; and Gomez–Huber–Mayeli (2610.32082, Lemma 6.2, p. 13:
   the concentration norm is ≤ twice the LOCAL density of E at the resolution scale). The latter gives a computable criterion,
   "local negative mass at scale π/L below β/2", for where the pointwise floor could be replaced by a budget. **Pilot (§6.3): the
   criterion FAILS by a factor 5–14 in every block of the band region at L = 1.15 and 1.75** (the comb's spikes are dense: 20–48 %
   of Nyquist cells carry twice the floor). So B3 is not a missing constant: a full-class budget at the resolution scale cannot pay
   for the band; positivity there needs averaging over scales ≫ π/L, which super-oscillation defeats (Lemma B). Located, quantified.
6. **Reassortment** (WAVE5 §1): Y1 A1/A2/A5/A7 (zero-free chain, class engine, Cholesky) × X2 B (no twist bracket above log 3,
   X2/memo.md:218–219 and :1420 "assert 2L < log 3") — closed here. Y1 A9 (twist invariance) × Y1 B1/B3: the operator wall is a
   TWISTED low-frequency operator bound (§6.3, located, not closed). **New avenue:** the Donoho–Stark/Donoho–Logan concentration
   theory (both 2026 papers), not used by any earlier wave.

---

## 1. The twisted chain

### 1.1 Y1's chain for a unimodular twist (PROVED)

Setting as Y1/memo.md §2 (RECORD, Y1/memo.md:84–130, md5 at read time a38e27f0; bb PASS on 0438fab0, REVIEW_Y1 :17). Twist a set
of primes: c(p^k) = e^{ikθ_p}Λ(p^k), every other coefficient as for ζ. The twisted Weil form on complex g ∈ C_c^∞(−L, L) is

  W_θ(g) = POLE(g) + (1/2π)∫|ĝ|²(Ω − comb_θ) dt,   comb_θ(t) = Σ_{log n ≤ 2L′} 2Λ(n)n^{−1/2} cos(t log n + θ_n),

θ_n = kθ_p for n = p^k (0 otherwise); comb_θ is real but not even. This is the explicit formula read from the prime side for the
coefficients c(n) (X2 §1.1, RECORD X2/memo.md:111–121, in frequency form), and ⟨P_θ g, g⟩ = (1/2π)∫|ĝ|²comb_θ for every L′ ≥ L
for the same reason as in Y1 (the extra atoms have f(log n) = 0). The chain (C1)–(C9) runs with comb → comb_θ:

- (C1) linearity, unchanged. (C3) the pole terms recombine exactly, unchanged.
- (C2) needs ⟨P_{θ,L′}g₁, g₁⟩ ≤ λ‖g₁‖². X1's λ is a Schur test on the kernel's absolute values (x1_schur_iter.py docstring,
  "Schur test, non-negative symmetric kernel", Z4/scripts/x1copy/x1_schur_iter.py:1–6): if ∫|K(x,y)|w(y)dy ≤ μw(x) for a
  positive weight w then ‖T_K‖ ≤ μ for every kernel with |K_θ| = |K|. A unimodular twist has |K_θ| = |K| pointwise, so the
  same λ bounds ‖P_θ‖, hence λ_max(P_θ) (and more generally any |c(n)| ≤ Λ(n)).
- (C4), (C5): use only |comb_θ| ≤ A = comb_{L′}(0). (C8): uses only |ω_θ| ≤ ω_max, which holds since |comb_θ| ≤ A.
- (C9): a verified Cholesky of whatever head results.

So β, η, ω_max, ε_C, λ_D are twist-independent and **only the head changes**. The tail-block norm and the coupling ε_C were
computed by Y1 parity-blind (sums over all n ≥ N and all m < N), so they already bound the cross-parity entries the twist creates.
Since z4_head.py is y1_fz2 with the twist weights added, Y1's bb N-1 (dd *= 2) is replaced here by the ratio-test remainder.

**Invisible atoms.** An atom with log n > 2L contributes f(log n) = 0 to W_θ(g) for g supported in [−L, L]. Twisting it or not gives
two equally valid chains (two different comb′ with the same restriction to log n ≤ 2L), so at 2L = 1.07 the 4-atom is left untwisted
(cert1 mode) to keep the arc argument planar.

### 1.2 The Legendre head of a non-even symbol (PROVED)

With ĝ(t) = Σ_n c_n √(2L(2n+1))(−i)^n j_n(Lt), (1/2π)∫|ĝ|²σ = Σ_{m,n} c_m c̄_n i^{n−m} G_mn, G_mn = (1/π)√((2m+1)(2n+1))∫_{−X}^{X}
j_m j_n σ(x/L)dx. For σ even only m ≡ n (mod 2) survive and i^{n−m} = s_m s_n (s_n = (−1)^{⌊n/2⌋}): Y1's primed blocks. For σ odd only
m ≢ n survive; in sector I (c_m real for m even, c_n = i c₂n for n odd) the cross term is 2Σ s_m s_n G_mn c₁m c₂n, so in primed
coordinates the sector-I matrix is

  M(θ) = [[A_e + Σ(cos kθ_p − 1)C_{p,k}^e, Σ sin(kθ_p) S_{p,k}], [·ᵀ, A_o + Σ(cos kθ_p − 1)C_{p,k}^o]],

C_{p,k} with the weight −c_n f cos(x u_n/L) (same parity), S_{p,k} with +c_n f sin(x u_n/L) (even rows, odd columns), f = 1
below T₁ and f = φ above, c_n = 2Λ(n)n^{−1/2}, u_n = log n, both with the same (2/π)√(..) prefactor and Y1's per-panel ellipse
remainder (the twist integrands are bounded on each ellipse by the φ·cb, resp. cb, part of Y1's Mom, since |cos z|, |sin z| ≤ cosh Im z).
Sector II is unitarily equivalent (g → ig, X2 §1.1). A real symmetric PD sector matrix gives a PD Hermitian form, so complex g are covered.
The twist matrices are accumulated at 128 bits (their coefficients are ~θ ≤ 1e−40 at L = 1.15; entry radii ~1e−36, contributing
~1e−76 against margins of 1e−43).

### 1.3 From endpoints to an arc (PROVED)

λ_min of an affine family of real symmetric matrices is concave (λ_min(X + Y) ≥ λ_min(X) + λ_min(Y)).
- **Planar tangent triangle** (X2 §10.4, affine_psd_hull; one atom with k = 1): the arc {(cos φ − 1, sin φ): 0 ≤ φ ≤ θ} lies in the
  triangle v₀ = (0, 0), v₁ = (cos θ − 1, sin θ), v₂ = (0, y₂) with y₂ ≥ tan(θ/2) (a convex arc lies between its chord and its two
  tangents; the tangent at 0 is the line x = 0 and the tangent at θ meets it at y = tan(θ/2)). Hence λ_min(M(φ)) ≥ min over the three
  vertices, for all |φ| ≤ θ (conjugation gives −θ). Used at 2L = 1.07 (z4_cert.py arc3).
- **Chord plus deviation** (several atoms p^k, or several primes): for h with h(0) = 0 the linear interpolant on [0, θ] has error
  ≤ θ²/8·sup|h″|, so |cos kφ − 1 − (φ/θ)(cos kθ − 1)| and |sin kφ − (φ/θ) sin kθ| are ≤ k²θ²/8. Then M(φ) ⪰ M(chord) −
  Σ_k (k²θ_p²/8)(max(‖C^e‖, ‖C^o‖) + ‖S‖)_k·I with Frobenius norms (≥ operator norms) computed in Arb, and λ_min on the chord ≥
  min of the endpoints. Used at L = 1.15 (arc, arcv), where θ² ≈ 1e−80 against margins 1e−43.
In both cases the full-class bound on the arc is c_arc = min(λ_A,arc, λ_D) − ε_C (Y1 (C8)–(C9)).

### 1.4 The exact twisted class Gram (upper ends and validation)

Position space, V_N = polynomials of degree < N on [−L, L], Y1's y1_class engine for ζ (A5; product integration of W1's kernel,
exact for polynomials) plus, per atom, the raw cross-correlation F_jk(u) = ∫_{u−L}^{L} g_j(v)g_k(v−u)dv, E = (F + Fᵀ)/2 (Y1's) and
D = (F − Fᵀ)/2 (new). With Re f = c₁ᵀEc₁ + c₂ᵀEc₂ and Im f = 2c₂ᵀDc₁ (X2 §1.1), the sector-I Gram is
G_I(θ) = [[G_ee + Σ c_n(1 − cos θ_n)E_ee, −Σ c_n sin θ_n D_eo], [·ᵀ, G_oo + Σ c_n(1 − cos θ_n)E_oo]]. D_jk ≠ 0 only for j + k odd
(reflection), checked: parity leak ≤ 1e−55 (N = 64) and 2.6e−19 (N = 160, 256-bit). A certified negative Rayleigh quotient on V_N
is a full-class witness, so θ*_full ≤ θ.

---

## 2. Validation (before any number is quoted)

- **(V1) Regression against Y1.** z4_head at Y1's Z3s_L1.15 parameters reproduces Y1's certificate digit for digit: even
  λ_A = 1.17926494793867e−43, odd 5.70168170955187e−40 (Y1/out/Z3s_L1.15/result.json; Z4/out/H115/result.json), head blocks
  identical, radii 1.7e−65 (Y1: 6.9e−61; the panel layout is y1_fz2's, 11 824 nodes against y1_fz's 10 331).
- **(V2) The exact Gram against X2's Telperion certificate (independent engines).** X2 certified θ*(64) ∈ [3.6821562, 3.6821797]e−5
  at 2L = 1.07 with X1a's exact rational polynomials and Telperion psd (RECORD X2/memo.md:212). My Gram at N = 64 is certified PD
  at the dyadic nearest 3.6821562e−5 (floor 1.2377e−12) and certified negative at the dyadic nearest 3.6821797e−5 (Rayleigh
  −6.86e−13): out/gram/G_L0.535_N64.json. Same interval, different code (product integration, verified Cholesky, Rayleigh).
- **(V3) Head against Gram on fixed vectors** (z4_validate.py, random sector-I vectors of degree < 40, θ = ±1e−3): head ≤ exact on
  every vector (the gap 7.585e−3 is the dropped high band, constant across θ), the first-order (sin θ) parts agree to 5.3e−5
  relative and the second-order (cos θ) parts to 1.9e−5. This fixes the cross-block sign and normalisation.
- **(V4) Defects found and fixed.** The first L = 1.15 head had entry radii 1.3e−15 (midpoints identical to Y1): the restructured
  worker computed √(2n+1) before setting the precision, i.e. at the spawned process's 53 bits. The ladder refused it (fail-safe).
  VOID, kept in out/H115_VOID_sqrt53/ with VOID.txt; the pilot run that carried the same defect at margins 1e−7 is kept as
  out/P0535c_v1_sqrt53/ and superseded by the rerun.
- **(V6) The class engine's precision ceiling (a defect in Y1's A5, located).** y1_class.gram takes the atom lags u = log n from
  wcert.prime_list_arb at the WORKING precision (radius 2^−prec), and E_matrix's Legendre ball recurrence amplifies an input radius
  by (1 + √2)^N: measured entry radii 6e−38 at N = 160 and 0.14 at N = 256 at prec = 320, identical at LEGPREC 2048 and 4096 (the
  Gauss roots and the recurrence on exact inputs are exact at both), so the first two N = 256 builds at L = 1.15 are VOID
  (out/gram/G_L1.15_N256_VOID_legprec{2048,4096}.*, VOID.txt). z4_gram now computes the lags at LEGPREC (wrapper around
  prime_list_arb), after which the radii are ~2^−2048·(1 + √2)^N. Y1's N = 192 class runs used a higher working precision (768
  bits in the ladder scripts), where 2^−768·2.4^192 ≈ 1e−158 is harmless; at prec = 320 the engine is unusable beyond N ≈ 200.
  This is a NEW BLOCKER for A5 at low working precision (B5).
- **(V5) Two-state model.** On the pilot head the 24-state compression of M(θ) crosses zero at s = 1.0115 × 3.5e−5 = 3.540e−5, and
  the verified Cholesky at the dyadic 3.5400000342e−5 gives 1.74e−11 > 0, at 3.535e−5 gives 4.27e−10: consistent.

---

## 3. 2L = 1.07: the bracket rebuilt zero-free, both ends tighter

**Head (out/P0535c; z4_head.py, 1 worker, 39 CPU-s):** L = 0.535, ε = 0.84 (L′ = 0.955, λ = 1.7697243560608669, Y1's certified
string, schur_roundup_Y1.json), k = 30, T₁ = 19 (= T* = 2πe^{1.07} = 18.3, star mode), T = 400, T♯ = 440, N_cut = 560, 256 bits.
Full class, zero-free, untwisted: even ≥ 1.45604364e−7, odd ≥ 2.96124798e−5 (class values on V_160: 1.5240e−7 / 3.0420e−5
COMPUTED from the exact Gram, so the chain keeps 96 % / 97 %). Y1's own parametrisation (T = 114, T♯ = 131, N = 240, 6 CPU-s)
keeps 64 % / 77 %; moving T out is what recovers the margin.

**Lower end (CERTIFIED, zero-free; z4_cert.py cert_0 / cert1 / certxy / arc3):** at θ = 4865339/2⁴⁰ = 3.5400000343e−5,
v₀ = 1.45604364642018e−7, v₁ = 1.73735154661883e−11, v₂ (y₂ = 9730679/2³⁹ > tan(θ/2)) = 1.09118642831772e−7; λ_D = 2.287,
ε_C = 4.05e−135; **c_arc = 1.73735154662e−11: W_φ(g) ≥ 1.737e−11‖g‖² for every complex g ∈ C_c^∞(−0.535, 0.535) and every
|φ| ≤ 3.5400000343e−5.** Also at 3.53e−5 (c_arc 8.36e−10) and 3.535e−5 (4.27e−10). Files out/P0535c/arc3_*.json.

**Upper end (CERTIFIED, zero-free; exact Gram on V_160, out/gram/G_L0.535_N160.json):** at the dyadic nearest 3.6745e−5
(= 3.674500021589e−5) the bottom Rayleigh quotient is −7.4034028650e−12 ± 1.9e−25 < 0; at 3.6746e−5: −1.565e−11.
So **θ*(2L = 1.07) ≤ 3.6745001e−5** (rounded up).

  **3.5400000e−5 ≤ θ*_full(2L = 1.07) ≤ 3.6745001e−5** (ratio 1.038), against X2's 3.4499999e−5 ≤ θ* ≤ 3.6785e−5 (ratio 1.066).

Both of X2's ends are reproduced in the sense that they lie outside the new bracket on the correct sides. The float θ*(160) =
3.67441e−5 (RECORD X2/memo.md:153) sits inside.

**The two-state law, certified both ways.** With λ_e ∈ [1.45604e−7, 1.5240e−7], λ_o ∈ [2.96125e−5, 3.0420e−5] (lower ends
certified here, upper ends the V_160 class values which bound λ* from above):
θ*/√(λ_eλ_o) ∈ [16.44, 17.70], and 1/|d| = 1/0.05858 = 17.07 lies inside (d = v_eᵀS₂v_o on the head, COMPUTED). θ*/λ_e ∈ [232, 252]
(X2's 242–261 at T1 COMPUTED).

---

## 4. The four-prime twist spectrahedron at L = 1.15 (Y0 Q3), zero-free

**Head (out/H115; 1 worker, 340 CPU-s, 9.0 + 8.6 GB):** Y1's Z3s parameters (L′ = 1.45, λ = 4.007545974988206, ε = 0.6, k = 40,
T₁ = 62.7, T = 389, T♯ = 483, N_cut = 895, 320 bits), twist = {2, 3, 5, 7}: the eight atoms 2, 3, 4, 5, 7, 8, 9, 16 (log 16 = 2.77
> 2L = 2.30 is invisible to the window form; 11, 13, 17 are untwisted). The untwisted certificate is Y1's (V1).

**Spectra (COMPUTED, acb eig on midpoints):** even 1.1804e−43, 1.609e−36, 4.44e−30, 2.35e−24, …; odd 5.7074e−40, 3.305e−33,
4.00e−27, 9.06e−22, …. The gaps are 6–7 orders, so the two-state model is accurate to ≲ 1e−4 on the first three axes (30-state
model roots at s = 0.99995 (2), 0.99998 (3), 0.9995 (5), 0.9945 (7) of the two-state value).

### 4.1 First-order couplings and the slab (COMPUTED)

d_{p^k} := v_e,0ᵀ S_{p,k} v_o,0 (the sin coefficient on the ground states): 2: −0.15014; 3: −2.2258e−3; 4: −3.6519e−6; 5:
−8.0450e−9; 7: −2.7538e−16; 8: −1.1875e−21; 9: −5.7293e−28; 16: 0 (±1.5e−37). Against 2L − log n = 1.607, 1.201, 0.914, 0.691,
0.354, 0.221, 0.103 the log-log slope is 21.9: **|d_n| ≈ C·(2L − log n)^{22}**. The cross-correlation of the two ground states at
lag log n lives on the overlap [log n − L, L] of length 2L − log n, and both ground states vanish at the window edge to high order
(≈ 11 each). Two-state tolerances per axis, θ*_p ≈ √(λ_eλ_o)/|D_p| with D_p = Σ_k k·d_{p^k}: 5.467e−41 (2), 3.688e−39 (3),
1.020e−33 (5), 2.981e−26 (7). To first order the admissible region in T⁴ is the slab |Σ_p D_p θ_p| ≤ √(λ_eλ_o).

### 4.2 Certified axis arcs (CERTIFIED, zero-free; z4_cert.py cert + arc, chord + deviation)

| axis p | θ_p certified (exact dyadic, 2⁻²⁰⁰) | λ_A(θ_p) | deviation term | c_arc | statement |
|---|---|---|---|---|---|
| 2 | 5.41240175817e−41 (0.99 × two-state) | 2.33482267816718e−45 | 2.44e−80 | **2.33482267817e−45** | W_φ ⪰ c_arc‖g‖² on C_c^∞(−1.15, 1.15), all |φ| ≤ θ_2 |
| 3 | 3.65085280098e−39 | 2.34220753656956e−45 | 4.34e−77 | **2.34220753657e−45** | likewise |
| 5 | 1.01007302022e−33 | 2.23327974283e−45 | 1.71e−66 | **2.23327974283e−45** | likewise |
| 7 | 2.935923336565e−26 (0.985 × two-state) | 2.24659967005e−45 | 1.05e−51 | **2.24659967005e−45** | likewise |

λ_D = 0.2644874704, ε_C = 1.22948e−64 (Y1's constants, unchanged). Files out/H115/cert_p*.json, arc_p*.json.

The regression re-run of cert_p2 with the final z4_cert.py (552f753f) reproduces λ_A to the last digit
(out/H115/cert_p2_rerun_final.json).

### 4.3 Upper ends: the exact Gram at L = 1.15

**V_128 (LEGPREC 2048; out/gram/G_L1.15_N128.json, 83 CPU-s).** Untwisted, two-sided, zero-free: λ_min(V_128, even) ∈
[3.04611003971868e−43, 3.07691562325244e−43] (verified Cholesky / certified Rayleigh). Since V_128 ⊂ C_c^∞, **λ*(1.15) ≤
3.0770e−43** — a zero-free upper end below X1's 4.8118e−43 (X1 §17; RECORD), so the full-class bracket for λ*(1.15) is now
[1.4208e−43 (Y1 Z3, zero-free), 3.0770e−43] (ratio 2.17 instead of 3.39).

**V_256 (rebuilt with the lags at LEGPREC; §2 V6; out/gram/G_L1.15_N256.json efc9302cb6d4ad234baabe00c1eddc1b, 634 CPU-s
build; atom radii 1e−97).** Untwisted, two-sided, zero-free: λ_min(V_256, even) ∈ [1.98565560693425e−43, 2.00571273427702e−43],
so **λ*(1.15) ≤ 2.0058e−43** and the full-class bracket for λ*(1.15) is [1.4208e−43, 2.0058e−43] (ratio 1.41; X1's was 3.39).
Class brackets for θ*_p(V_256) by bisection with certified ends (floor > 0 at the lower end, negative Rayleigh at the upper end;
exact dyadics at 2⁻²⁰⁰):

| p | θ*(V_256) ∈ | full-class upper end | full-class bracket (lower end §4.2) | ratio |
|---|---|---|---|---|
| 2 | [9.3724e−41, 9.4018e−41] | ≤ 9.4018e−41 | [5.4124e−41, 9.4018e−41] | 1.74 |
| 3 | [6.3352e−39, 6.3544e−39] | ≤ 6.3544e−39 | [3.6509e−39, 6.3544e−39] | 1.74 |
| 5 | [1.7885e−33, 1.7936e−33] | ≤ 1.7936e−33 | [1.0101e−33, 1.7936e−33] | 1.78 |
| 7 | [5.5119e−26, 5.5269e−26] | ≤ 5.5269e−26 | [2.9359e−26, 5.5269e−26] | 1.88 |

The factor ≈ 1.75 between the ends is the class convergence of V_256 (its even margin 2.0e−43 is 1.7× the chain's 1.18e−43), not a
defect of either engine; closing it needs V_N with N ≳ 500 (B2) or a sharper chain margin.

### 4.4 The orthogonal direction (CERTIFIED point, COMPUTED location)

The effective first-order couplings are D_2 = Σ_k k·d_{2^k} = −0.150144, D_3 = −0.0022258 (D_5 = −8.0e−9, D_7 = −2.8e−16). Along the
unit direction u ∝ (D_3, −D_2, 0, 0) the ground-state coupling vanishes to first order. The 30-state model along u (COMPUTED,
out/H115/model_orth2.json): λ_min = 1.1804e−43 at |θ| = 1e−39, 1.1711e−43 at 1e−37, 1.0957e−43 at 3e−37, 4.50e−45 at 1e−36,
−3.72e−39 at 3e−36: the root is at |θ| ≈ 1.1e−36, set by the SECOND-order coupling of the even ground state to the excited odd
states (λ_{o,2} = 3.3e−33, …), not by any first-order term; beyond it λ_min ≈ −0.62|θ| (the coupling block dominates every
diagonal entry). The naive "slab unbounded in three directions" reading is therefore wrong: the region is an ellipsoid-like
set whose semi-axes along p = 2, 3 are 5.5e−41, 3.7e−39 and whose extent orthogonal to the coupling vector is ≈ 1.1e−36, an
anisotropy of ≈ 2e4 (p = 2) / 300 (p = 3), with the p = 5, 7 axes (1e−33, 3e−26) longer still.

**CERTIFIED (zero-free, full class):** at (θ_2, θ_3) = (−1.4813e−38, 9.9989e−37) (exact dyadics at 2⁻²⁰⁰, rounded toward 0),
λ_A = 4.49347789557071e−45 and, with the chord + deviation (3.3e−72) from θ = 0, **W_φ ⪰ 4.49e−45‖g‖² on the whole segment
s·(θ_2, θ_3), 0 ≤ s ≤ 1** (out/H115/cert_orth.json, arcv_orth.json). So a torus point at distance 1.0e−36 from ζ is window-positive
on the full class at L = 1.15, while the p = 2 axis is refused from 5.5e−41 (two-state; certified upper end: §4.3).

### 4.5 Calibration: the real primitive characters of conductor 3, 4, 5, 7, 8 in ζ's frame (CERTIFIED on V_128)

The torus/coefficient points: χ(p) = −1 ↦ θ_p = π; χ(p) = 0 (p | q) ↦ the atom removed (x = −1, y = 0 for all k; the Gram is
affine in the coefficients, so this is a legitimate point of the spectrahedron, not of the torus). Exact Gram on V_128, ζ's
archimedean data and pole, certified negative bottom Rayleigh quotients (out/gram/G_L1.15_N128.json):
χ_{−4}: −1.9075; χ_{−3}: −1.6456; χ_5: −2.0646; χ_{−7}: −2.4683; χ_8: −2.4852; χ_{−8}: −2.5244; and θ_2 = π alone: −1.5804.
All lie outside Θ_{1.15} by ≥ 36 orders of magnitude in λ; this is the expected formality (the Liouville point was barred from
2L = 0.7268, X2 §3.1), recorded because Y0 Q3(B) asked for it.

---

## 5. Q5: the certified precision law with an interval residual (desk; z4_q5_fit.py → out/q5_fit.txt)

Inputs (RECORD): Y1's zero-free lower ends (Y1/memo.md §4 table) and the certified upper ends (X1 §17/§18, gate0, Zhu's
enclosure, Y1 §6.2's V_192 Rayleigh quotient at 1.75), plus this memo's 0.535 bracket.

Zhu's law (X1/memo.md:471, CITED-READ there): −ln λ* ≈ 2π²N(T*)/ln N(T*), T* = 2πe^{2L}, N(T) = (T/2π)ln(T/2πe) + 7/8. It is
asymptotic: N(T*) ≤ e for L ≤ 0.535, so the ratio is undefined there. On the certified brackets:

| L | N(T*) | 2π²N/ln N | R(L) = (−ln λ*)/(2π²N/ln N) |
|---|---|---|---|
| 0.8 | 3.85 | 56.4 | [0.6800, 0.6934] |
| 1.0 | 8.26 | 77.2 | [0.8705, 0.8765] |
| 17/16 | 10.29 | 87.2 | [0.9016, 0.9104] |
| 1.15 | 13.84 | 104.0 | [0.9371, 0.9489] |
| 1.495 | 40.45 | 215.8 | ≤ 1.0194 (lower end only) |
| 1.75 | 83.66 | 373.1 | ≥ 0.6178 (upper end only) |

**R is not constant on the certified data**: it rises monotonically through the four two-sided brackets, which are disjoint.
A linear fit in Z = 2π²N/ln N/ln 10 on the four brackets (slope 1.247, intercept −13.2) has interval residuals that never
contain 0 (−0.66..−0.33, +0.59..+0.79, +0.15..+0.48, −0.77..−0.24 orders) and violates the 1.495 one-sided bound by ≥ 8 orders:
the plain law extrapolates badly. The two-parameter refinement **R(L) = 1 − 1.874·N(T*)^{−1.303}** (COMPUTED) gives residual intervals
[+0.09, +0.42] (0.8), [−0.33, −0.13] (1.0), [−0.33, +0.01] (17/16), [−0.08, +0.45] (1.15), and is consistent with both one-sided
bounds (predicts 92.3 at 1.495 against ≤ 95.5; 161.1 at 1.75 against ≥ 100.1). Its prediction at 1.75, −log₁₀ λ* ≈ 161, agrees
with Y1's independently derived margin target ≈ 160 (Y1/memo.md:288), and at 1.71 (DH's onset) ≈ 148, at 1.86 (KWin2's figure)
≈ 204. Status: the brackets are CERTIFIED; the law is a fit; the deliverable for CORE's (Precision) line is the table of R intervals.

The phase side (X2 A94 "θ* ≈ 250·λ_min"): at 2L = 1.07, θ*/λ_e ∈ [232, 252] certified; at L = 1.15 the two-state ratio is
θ*_2/λ_e = 463 (COMPUTED), because λ_o/λ_e has grown from ≈ 200 to 4835. The stable law is the geometric-mean one,
θ*_p = √(λ_eλ_o)/|D_p|, with the prime-dependent coupling of §4.1.

---

## 6. Y1 B3: what a coupled multi-band certificate must be, and a pilot of its criterion

### 6.1 The obstruction, restated as a budget

Lemma B (Y1 A8) says a compactly supported sign-changing symbol gives a form that takes negative values on PW_L. A certificate
needs more: F_band(g) ≥ −τ‖g‖² with τ below the margin, where ‖g‖² is the TOTAL energy. The negative values come from
super-oscillating g whose band energy is tiny relative to ‖g‖², so τ is governed by how much of ‖ĝ‖² a PW_L function can put on
the symbol's negative set E ⊂ [T_c, T♯] — a concentration constant C(E) = sup ∫_E|ĝ|²/∫|ĝ|². With it,
R̃ ≥ POLE + (β − η − ‖(W₁ − β)⁻‖_{∞,band}·C(E))‖g‖² + ∫_{|t|<T_c}|ĝ|²(W₁ − β)/2π: the head only has to reach T_c, and the band is paid
by the floor. Y1's frame-based attempt measured τ through near-null modes of an over-complete modulated-Legendre frame (Y1 §5.2(d));
the budget formulation avoids the frame.

### 6.2 Two sources read at source, and the criterion

- **Abreu–Speckbacher, "Optimal concentration in the Paley–Wiener space", arXiv 2607.19192 (July 2026), Theorem 1.1, p. 1
  (CITED-READ):** for Ω a bounded interval and E of finite measure, C_Ω(E) ≤ C_Ω(I) for any interval I with |I| = |E| (the
  Donoho–Stark interval-extremal conjecture, now proved; the proof goes through a circle theorem for analytic polynomials, §2,
  and a controlled limit, §9). In our setting Ω = [−L, L] (position), so C(E) ≤ λ₀(c) with c = L|E|/2, Slepian's top eigenvalue.
  With |E| of order tens of units in the band region this is ≈ 1: **the measure-only budget fails**, exactly because the comb's
  spikes are many.
- **Gomez–Huber–Mayeli, "Displacement structure and eigenvalue bounds for multiband prolate matrices", arXiv 2610.32082 (Oct 2026),
  Lemma 6.2, p. 13 (CITED-READ):** ‖B_{N,E}‖ ≤ 2D_N(E), D_N(E) = N·sup_x|E ∩ [x, x + 1/N]|, the largest fraction of a resolution cell
  occupied by E (discrete; via the Donoho–Logan large sieve). Also Theorem 1.2 (p. 3): the plunge count of a multiband set is
  ≤ ν⌈log(4N)/π²·log(4/(ε(1−ε)))⌉ with ν the number of boundary points, and Corollary 1.6 / 9.3 (pp. 4, 18): for a set with
  many small gaps the local density, not the total gap measure, controls the transition. Their §9 (Lemma 9.1, Thm 9.2) transfers
  to the continuous problem by discretisation.
- **Bonami–Jaming–Karoui, arXiv 1804.01257, Theorem 3.1, p. 7 (CITED-READ):** λ_n(c) ≤ exp(−(2n+1)log(2(n+1)/(ec))) for
  n ≥ max(2, ec/2) — the same Bessel mechanism as Zhu (13) / Y1 (C8) — and Theorem 4.1, p. 12: λ_n(c) ≤ ½exp(−0.069(n − 2c/π)/(log c + 5))
  in the plunge region, c ≥ 22.

**Criterion (PROPOSED).** If Lemma 6.2 transfers to PW_L with the same constant (NOT proved here; the continuous Donoho–Logan
constant must be derived), the band [T_c, T♯] can be handed to the budget wherever 2·m(t) < β, with m(t) the sup over resolution
cells (length π/L) near t of the cell-average of (W₁ − β)⁻. This is computable from the symbol alone.

### 6.3 Pilot (COMPUTED, float; z4_b3_localmass.py → out/b3_localmass_L1.15.txt, _L1.75.txt)

The symbol W₁ − β = Ω − comb_{L′} − β sampled at 64 points per resolution cell (π/L); m(t) = sup over cells of the cell average
of (W₁ − β)⁻, in blocks:

| L | band region | |E| / length | max depth | max local mass m per block | 2m/β | cells with 2m > β |
|---|---|---|---|---|---|---|
| 1.15 (β = 0.2645, π/L = 2.73) | [62.7, 483] | 54.0 / 420 (13 %) | 4.30 | 1.03, 0.75, 0.65, 1.07 | 7.8, 5.7, 4.9, 8.1 | 48 %, 36 %, 36 %, 20 % |
| 1.75 (β = 0.25, π/L = 1.80) | [208, 2600] | 210 / 2392 (8.8 %) | 6.26 | 1.03–1.82 (17 blocks) | 8.2–14.5 | 14–47 % |

**The criterion fails by a factor 5–14 everywhere in the band region, at both L.** The comb's negative spikes are shallow but
dense: averaged over one Nyquist cell their mass is 5–14 times the floor β, in 20–48 % of the cells. So a budget relative to the
TOTAL energy at the resolution scale cannot pay for the band, independently of the unproved continuous constant. Positivity of
the band form must come from averaging the symbol over scales ≫ π/L, which is exactly what super-oscillating test functions
defeat (Lemma B). **Located:** B3 is not a missing constant; it needs a class restriction ("spectra smooth at scale ≫ π/L",
true for the minimiser but not for the full class) or the full head. This is Y1's located obstruction, now quantified, and it
is why Y1's band exploration (all 54 bands positive in a finite modulated-Legendre basis) and Lemma B are consistent.

### 6.4 The operator wall as a twisted operator bound (Y1 A9 × Y1 B1, located)

Once a prolate kernel replaces sinc^k (Y1 (e)), T♯ ≈ max(T_op, T* + D) is set by T_op = Ω⁻¹(λ_max(P_{L′})) = 5138 at 1.75. (C2)
charges all of g₁ = g⋆ψ̌ the global λ_max although ĝ₁ lives at |t| ≥ T. By A9, modulation by e^{iηx} conjugates P to the twisted
P_η (angles −η log p), so "λ_max of P on functions with spectrum beyond T" is "λ_max of P_η on functions with spectrum beyond
T − η": the half-line constraint does not become a band, and λ_max(P_η) = λ_max(P). No gain is PROVED; what would gain is a
bound on P compressed to the orthogonal complement of its top eigenvectors, and whether g₁ is nearly orthogonal to them is the
open question (named, not attempted).

---

## 7. Soundness checklist (WAVE4 §2 + WAVE5 §2)

| item | how it is met |
|---|---|
| R-round | λ strings are Y1's certified round-ups (schur_roundup_Y1.json); β, λ_A, λ_D, c_arc as `.lower()`; η, ε_C, DD, deviation, norms as `.upper()`; quoted lower bounds rounded down at the digit shown, upper bounds up (3.6745001e−5 ≥ the certified dyadic). Twist angles are exact dyadics; y₂ is asserted > tan(θ/2) in Arb. |
| R-box | Y1's ellipse remainders; the twist integrands are bounded on each ellipse by the φ·cb / cb part of Y1's Mom, so the same per-panel E applies (z4_head.py comment at the twist assembly). Node radii carried. |
| R-cover | Y1's panel tiling unchanged; the arc arguments cover the WHOLE arc (tangent triangle, chord + deviation), not a grid. |
| R-vac | no Telperion prove, no Lean built; the Lean layer avoids junk values. |
| R-prec | §10 parenthesises integrals followed by operators. |
| R-asrun | as-run code md5s in §11; VOID runs marked in place (out/H115_VOID_sqrt53/VOID.txt). |
| R-label | CERTIFIED only for Arb balls with all remainders bounded; the K-state models, d_n, two-state values, the Q5 fits and the B3 pilot are COMPUTED. |
| R-ball | digamma balls only on Y1's pole-free rectangles (asserted); tan(θ/2), cos, sin of exact small dyadics; no log of a ball containing 0. |
| R-dir | lower ends: chain + Cholesky (lower bounds on λ*); upper ends: Rayleigh quotients of explicit polynomials (upper bounds). The Q5 residual intervals are [−log₁₀ hi − fit, −log₁₀ lo − fit] (hi gives the smaller −log₁₀). |
| R-tail | Y1's tail block and coupling, with the ratio-test remainder for DD (bb N-1), both asserted ratio < 1. |
| R-split | the head regions |t| < T₁ and T₁ ≤ |t| < T♯ share the panel endpoint L·T₁ (Y1); the twist weights use f = 1 / f = φ on the same two regions. |
| own-code trust | z4_head / z4_cert / z4_gram are same-session and unreviewed; cross-checks: V1 (Y1's certificate reproduced), V2 (X2's Telperion bracket reproduced by an independent engine), V3 (head ≤ exact, first-order parts agree). |

---

## 8. Obstruction | workaround | outcome | next

| obstruction | workaround | outcome | next |
|---|---|---|---|
| X2's twist brackets stop at 2L < log 3 (Liu comparison needs sup comb < Ω) | Y1's operator-bound chain; |K_θ| = |K| keeps the Schur bound | **WORKS**: full-class zero-free twist certificates at L = 1.15 | bb review of §1.1–1.3 and z4_head |
| the twisted head is a new head per θ (Y1's head costs 100–340 CPU-s) | affine family in (cos kθ − 1, sin kθ), one pass, twist matrices at 128 bits | **WORKS**: 1 + 16 matrices in 340 CPU-s; a certificate per θ costs one Cholesky (30 s) | — |
| a certificate at θ is not a certificate on [0, θ] | tangent triangle (one atom) / chord + deviation (many atoms) | **WORKS** (deviation 1e−80 at 1.15) | — |
| Y1's parametrisation keeps only 64 % of the margin at 2L = 1.07 | move T out (T = 400, T♯ = 440) | **WORKS**: 96 %, 39 CPU-s, beats X2's 5.8 CPU-h plan A′ | re-parametrise Y1's rungs ≤ 1.2 the same way (cheap) |
| upper ends need an exact value of the twisted form | exact class Gram with the antisymmetric atom; negative Rayleigh = full-class witness | **WORKS** at 0.535 (V_160) and 1.15 (V_256, after the lag fix) | — |
| worker precision defect (53-bit sqrt) | fail-safe ladder caught it; fixed; VOID kept | **fixed** | — |
| Zhu's law as one constant | ratio intervals R(L); refined R = 1 − cN^{−γ} | **located**: R rises 0.68 → 0.95; the refinement predicts 161 at 1.75 | certify an upper end at 1.495 and a lower end at 1.75 to pin R there |
| Lemma B forbids band-local certificates | energy budget on the symbol's negative set via concentration theory | **PARTIAL**: measure-only budget fails (Abreu–Speckbacher); local-density budget (Gomez–Huber–Mayeli) is the right quantity; continuous constant not proved | derive the continuous Donoho–Logan constant for PW_L; run the criterion at 1.75 |
| operator wall T_op | twisted low-frequency operator bound (A9) | **located**, no gain proved | compressed λ_max on the complement of P's top eigenvectors (pilot ≤ 1 CPU-h) |

---

## 9. NEW ASSETS and NEW BLOCKERS (one line each)

**NEW ASSETS**
- A1. The twisted zero-free chain: Y1's (C1)–(C9) for any coefficients |c(n)| ≤ Λ(n), with only the head changed. Z4/memo.md §1.1; z4_head.py:1–22.
- A2. The affine twist head: one node pass gives A₀ and (C_{p,k}, S_{p,k}); a certificate at any θ is one verified Cholesky. z4_head.py (w_part), z4_cert.py (M_theta, certify).
- A3. Arc certificates from endpoints: tangent triangle (one atom) and chord + deviation (many atoms), PROVED. Z4/memo.md §1.3; z4_cert.py arc3 / arc / arcv.
- A4. Zero-free full-class twist bracket at 2L = 1.07: 3.5400000e−5 ≤ θ* ≤ 3.6745001e−5 (ratio 1.038). out/P0535c/arc3_354e5.json, out/gram/G_L0.535_N160.json.
- A5. Zero-free full-class twist brackets at L = 1.15 on four axes: 5.4124e−41 ≤ θ*_2 ≤ 9.4018e−41, 3.6509e−39 ≤ θ*_3 ≤ 6.3544e−39, 1.0101e−33 ≤ θ*_5 ≤ 1.7936e−33, 2.9359e−26 ≤ θ*_7 ≤ 5.5269e−26, plus λ*(1.15) ≤ 2.0058e−43. out/H115/arc_p*.json, out/gram/G_L1.15_N256.json.
- A6. The exact twisted class Gram engine (A5 of Y1 + antisymmetric atoms), validated against X2's Telperion bracket. z4_gram.py.
- A7. The coupling law |d_n| ≈ (2L − log n)^{22} at L = 1.15 and the slab structure of the twist region (COMPUTED). §4.1.
- A8. Certified R(L) intervals for Zhu's law and the refinement R = 1 − 1.874N^{−1.303} (COMPUTED) predicting −log₁₀λ*(1.75) ≈ 161. §5; out/q5_fit.txt.
- A9. The B3 budget formulation and its local-density criterion, with the two 2026 sources. §6.
- A10. Y1's rung re-parametrisation (T out) recovers margin cheaply at small L. §3.

**NEW BLOCKERS**
- B1. The continuous Donoho–Logan constant (‖P_E B_L‖ ≤ 2·local density) is not derived; without it §6's criterion is a heuristic. §6.2.
- B2. The L = 1.15 twist brackets have ratio ≈ 1.75 because V_256's margins are 1.7× the chain's; closing them needs N ≳ 500
  (the E matrices cost ∝ N³) or a sharper chain. §4.3.
- B5. Y1's class engine (A5) feeds the atom lags at the working precision into a recurrence that amplifies radii by (1 + √2)^N;
  at prec = 320 it is unusable beyond N ≈ 200. Fixed in z4_gram (lags at LEGPREC); Y1's own runs at 768 bits are unaffected. §2 V6.
- B3. The arc argument needs θ² ≪ margin / (matrix norms): at windows where θ* ~ √margin it needs the planar triangle, which exists for one atom only. §1.3.
- B4. The twist bracket's lower end inherits the chain's margin loss (4 % here), so it cannot close the bracket below ≈ 1.03 without a sharper chain. §3.

---

## 10. Lean statement layer (statements only; nothing built; no lean or lake run)

```lean
import Mathlib

namespace DQ1.Z4

open Matrix

/-- §1.1: the Schur test is twist-blind.  If |K'| ≤ |K| entrywise and K has the Schur bound μ with a positive weight w,
    then K' has it too (finite-dimensional form). -/
theorem schur_bound_abs_dominated {n : Type*} [Fintype n] (K K' : Matrix n n ℝ) (w : n → ℝ) (μ : ℝ)
    (hw : ∀ i, 0 < w i) (hK : ∀ i j, |K' i j| ≤ |K i j|)
    (hS : ∀ i, ∑ j, |K i j| * w j ≤ μ * w i) :
    ∀ i, ∑ j, |K' i j| * w j ≤ μ * w i := by sorry

/-- §1.3 (chord): λ_min of an affine family is concave: for symmetric A B and s ∈ [0,1],
    the form of (1-s)A + sB is ≥ min of the two endpoint lower bounds. -/
theorem affine_form_min {n : Type*} [Fintype n] (A B : Matrix n n ℝ) (a b s : ℝ) (hs0 : 0 ≤ s) (hs1 : s ≤ 1)
    (hA : ∀ x : n → ℝ, a * (x ⬝ᵥ x) ≤ x ⬝ᵥ (A *ᵥ x)) (hB : ∀ x : n → ℝ, b * (x ⬝ᵥ x) ≤ x ⬝ᵥ (B *ᵥ x)) :
    ∀ x : n → ℝ, min a b * (x ⬝ᵥ x) ≤ x ⬝ᵥ (((1 - s) • A + s • B) *ᵥ x) := by sorry

/-- §1.3 (deviation): a C² function with h 0 = 0 deviates from its linear interpolant on [0, θ] by at most θ²/8 · sup |h''|.
    Stated for h = cos (k ·) - 1 and sin (k ·) with sup |h''| = k². -/
theorem interp_dev_cos (k θ φ : ℝ) (hθ : 0 < θ) (hφ0 : 0 ≤ φ) (hφ : φ ≤ θ) :
    |Real.cos (k * φ) - 1 - (φ / θ) * (Real.cos (k * θ) - 1)| ≤ k ^ 2 * θ ^ 2 / 8 := by sorry

theorem interp_dev_sin (k θ φ : ℝ) (hθ : 0 < θ) (hφ0 : 0 ≤ φ) (hφ : φ ≤ θ) :
    |Real.sin (k * φ) - (φ / θ) * Real.sin (k * θ)| ≤ k ^ 2 * θ ^ 2 / 8 := by sorry

/-- §1.3 (tangent triangle): the arc point (cos φ - 1, sin φ), 0 ≤ φ ≤ θ < π, is a convex combination of
    (0,0), (cos θ - 1, sin θ) and (0, y₂) whenever y₂ ≥ tan (θ/2). -/
theorem arc_in_tangent_triangle (θ φ y₂ : ℝ) (hθ0 : 0 < θ) (hθ : θ < Real.pi) (hφ0 : 0 ≤ φ) (hφ : φ ≤ θ)
    (hy : Real.tan (θ / 2) ≤ y₂) :
    ∃ a b c : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ a + b + c = 1 ∧
      (Real.cos φ - 1, Real.sin φ) = (b * (Real.cos θ - 1), b * Real.sin θ + c * y₂) := by sorry

/-- §4.2 shape: the certified axis arc at L = 1.15, p = 2.  Pure implication; its content is in hEF (the twisted prime-side
    explicit formula and Y1's chain for this θ) and hcert (the Arb runs out/H115/cert_0.json, cert_p2.json, arc_p2.json). -/
theorem twist_arc_L115_p2 (W : ℝ → (ℝ → ℂ) → ℝ) (normSq : (ℝ → ℂ) → ℝ) (θ : ℝ)
    (hθ : θ = 5412401758 / 10 ^ 9 * (10 : ℝ) ^ (-(41 : ℤ)))
    (hcert : ∀ φ g, |φ| ≤ θ → (∀ x, g x ≠ 0 → |x| < 115 / 100) →
        (233482267817 / 10 ^ 11) * (10 : ℝ) ^ (-(45 : ℤ)) * normSq g ≤ W φ g) :
    ∀ φ g, |φ| ≤ θ → (∀ x, g x ≠ 0 → |x| < 115 / 100) →
      (233482267817 / 10 ^ 11) * (10 : ℝ) ^ (-(45 : ℤ)) * normSq g ≤ W φ g := by sorry

end DQ1.Z4
```

Notes (R-vac): `twist_arc_L115_p2` is a pure implication (true for trivial W); `schur_bound_abs_dominated`, `affine_form_min`,
`interp_dev_*` and `arc_in_tangent_triangle` carry the content of §1.1 and §1.3 and are elementary. The last one is the
one worth building first (it is X2's affine_psd_hull's geometric input, which X2 stated without the triangle).

---

## 11. Files, hashes, as-run code, cost

**Code (Z4/scripts; md5 full).** z4_head.py 340e043d7be77dafbff386a3e1e27a00 (as-run for P0535c and H115; as-run copy
scripts/asrun/z4_head_340e043d.py); z4_cert.py 552f753fe43bd0c41a508e531327257d (modes were added during the session; the
cert/arc code paths are unchanged since first use, and cert_p2 re-run with the final file reproduces λ_A to the last digit:
out/H115/cert_p2_rerun_final.json; as-run copy asrun/z4_cert_552f753f.py); z4_gram.py a7ff2f634f0f772b51b312e40ddf8a85
(LEGPREC switch added for the N = 256 rebuild; asrun/z4_gram_a7ff2f63.py); z4_validate.py 505b17f6; z4_q5_fit.py e30257b3;
z4_b3_localmass.py 725aef27. Copies used read-only: y1_lib 5c9279db, y1_fz2 94276e2c, y1_class 1e4d5130, y1_bandlib c3f071e4,
y1_geom 1c818983 (Y1/scripts); x1copy/ (x1_schur_iter 5de59f8f, x1_geom a4cf94a3, wcert 88af6ca3, wobjects 39228e11);
x2copy/twist_lib 2cdd7718, m2_cert 236fde74 (reference only, not run).

**Certificates and records (md5 full).**
- out/P0535c/head.pkl cba64248769a7dfc247b93e7712bd0c1; result.json 999049f4cf97c6ddaba686a33e7a8917 (zero-free untwisted
  even 1.45604364642018e−7, odd 2.96124798741525e−5); arc3_354e5.json 230048bdb02d6b31bab94ff51e7837f0 (the 2L = 1.07 lower end);
  cert_0, cert1_*, certxy_*, arc3_353e5, arc3_3535e5.
- out/gram/G_L0.535_N64.json 4ef8d33f6f56d63c5cd631fdb7962f7e (X2 cross-check); G_L0.535_N160.json
  e36b21f2b32cdd60f29f9833af78bf88 (the 2L = 1.07 upper end); G_L1.15_N128.json e2c4968529baabaaf5d60f62c2ec99de (λ*(1.15) ≤
  3.0770e−43; calibration points); G_L1.15_N256.json efc9302cb6d4ad234baabe00c1eddc1b (z4_gram as run: aef90f2ce9b91fd63eeba516796e1791, lag fix + 2^−200 bisection dyadics).
- out/H115/head.pkl f17b4cbdf2b6663dc9cbc40f2e218c9f; result.json 087b5720bd375944c7ea580fc8f3a12a (Y1's Z3s reproduced);
  arc_p2.json c58ccbd2eb694b5416939cd987f8ec30, arc_p3.json f4a4bc1f215e52d4ed13115d2f6774ff, arc_p5.json
  439307c2c22b808e02fb0bfea320344b, arc_p7.json 3938c589992aad21ba3400ea146e187d, arcv_orth.json f037aca21cbaa483c98e0cda15b2b513;
  cert_*.json, spectra.json, model_*.json, norms.json, theta_dyadic.txt, theta_orth.txt.
- out/q5_fit.txt 508f35d8d4c73ec11ba6b286b4a159bd; out/b3_localmass_L1.15.txt 3d7c8d1321720b4e927fcc98e854aa85;
  out/b3_localmass_L1.75.txt 4c2522216b7446acd42c6319e8d2a2ff.
- VOID / superseded, marked in place: out/H115_VOID_sqrt53/ (VOID.txt), out/P0535c_v1_sqrt53/ (NOTE.txt),
  out/gram/G_L1.15_N256_VOID_legprec2048.* (G_L1.15_N256_VOID.txt). Pilot variants out/P0535, P0535a, P0535b (parameter scan, valid
  but superseded by P0535c).

**Cost (measured; every job 1 worker, BLAS pinned; at most 2 of my processes at any time; longest job 11.5 min).**

| item | CPU-s |
|---|---|
| pilot heads at 2L = 1.07 (P0535, a, b, c, c_v1) | 112 |
| H115 head (final) + VOID first run | 340 + 348 |
| spectra, norms, models (both heads) | ≈ 330 |
| certificates and arcs (both heads; 14 Choleskys) | ≈ 330 |
| exact Grams: 0.535 (N = 64, 160), 1.15 (N = 128, N = 256 VOID ×2, N = 256 final + 8 bisections) | 8 + 147 + 83 + 689 + 1549 + 634 + ≈ 250 |
| validation, diagnostics, fits, B3 pilot (unrecorded, float/short) | ≈ 300 |
| **total** | **≈ 5100 CPU-s ≈ 1.4 CPU-h** (cap 4) |

Peak memory: 9.0 GB (H115 main) + 8.6 GB (worker).

## 12. bb REVIEW_Z4 (d69ebee9) T12: Y1's tail_bounds ported (2026-11-01)

Pre-edit copy: memo_pre_T12_e890d4a7.md; pre-edit code scripts/asrun/z4_head_pre_T12_340e043d.py. z4_head.py (now 239bdace)
uses a verbatim port of Y1/scripts/y1_fz3.py tail_bounds (c738692e): the band (K1) and pole (K2) components of Zhu (13) are
tailed separately beyond N + 400 by t(N+400)/(1 − r), with t(N+400) included (REVIEW_Y1_L175 T1/T2). Re-evaluated on the as-run
parameters (out/T12_tail_recheck.txt bf0ad7a5): P0535c ε_C 4.05178e−135, DD 5.32960e−276; H115 ε_C 1.22948e−64, DD 8.42405e−136 —
identical to the as-run values at the printed digits (radii 2.35e−71 vs 2.15e−71 at H115). No certificate changes.

conjecture1_proved = False.

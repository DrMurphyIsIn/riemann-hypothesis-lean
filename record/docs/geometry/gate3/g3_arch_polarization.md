# G3: Is the archimedean positivity a polarization?

Version 1, 2026-10-12. Gate-3 memo (task "Archimedean polarization at infinity"). `conjecture1_proved = False`. This is
research, not a proof of RH. Scripts and outputs are in `gate3/archpol/`: `c1_identities.py` with
`c1_output.txt`, `c4_negindex.py` with `c4_zeta.txt` and `c4_dh.txt`, `c5_thresholds.py` with `c5_output.txt`, and
`c6_jump_measures.py` with `c6_output.txt`. Labels: PROVED (with a citation), COMPUTED, CONJECTURED, SPECULATIVE.

Convention: the archimedean part of Weil's form, as it enters positivity, is Q_∞(g) = (1/2π)∫|ĝ(t)|²Φ(t)dt, with
Φ(t) = Re ψ(¼ + it/2) − log π and g ∈ C_c[−L, L] on the log scale. The pole term is 2Re ĝ(i/2)·conj ĝ(−i/2).

## Verdict: PARTIAL

The archimedean form has a canonical home: the Weil (metaplectic) representation on L²(R). There it is the quadratic
form of Burnol's conductor operator H = log|x| + log|ξ|. It splits *exactly* as

  **Q_∞ = Φ(0)·‖g‖² + E_∞(g)**,  with Φ(0) = ψ(¼) − log π = −5.37218.

Here E_∞ is a Markovian Dirichlet form (a symmetric jump process). Its jump density is Connes's transverse weight
e^{u/2}/sinh u. So the Atiyah-Bott fixed-point term carries a definite sign: it is the positive part. All of the
negativity is a single scalar, the renormalisation constant on the diagonal u = 1, and that scalar is Beckner's sharp
logarithmic uncertainty constant.

This is a "polarization up to a shift", not a Hodge-Riemann polarization:

* There is no alternating sign pattern.
* The negative index is infinite on the full space.
* On the window [−L, L] the negative index is ≈ 2L·r₀/π, with r₀ = 6.2898 the zero of Φ.
* The maximal scaling-invariant subspace on which Q_∞ ≥ 0 contains no compactly supported test function.

No finite set of "primitive" conditions repairs this. Each linear condition, the pole conditions included, removes
exactly one negative square. Archimedean data cannot tell ζ from Davenport-Heilbronn. The prime coupling must add a
second jump measure that is positive, supported on {k log p}, and of Frobenius-trace form, and its Dirichlet form must
dominate the low band |t| < r₀.

## 1. The structure: Weil representation, Burnol's operator, Lévy decomposition

**Burnol's identity (PROVED, Burnol arXiv:math/9902080; COMPUTED here).** Let f be even on R and put
F(x) = √2 e^{x/2} f(e^x), so that ‖F‖ = ‖f‖. Then

  ∫ log|x| |f|² dx + ∫ log|ξ| |f̂(ξ)|² dξ = (1/2π) ∫ |F̂(t)|² Φ(t) dt.

The Fourier kernel is e^{−2πixξ}. Proof: on the Mellin side, log|x| acts as d/ds, and Fourier is s ↦ 1 − s with Tate's
factor χ(s) = G(s)/G(1 − s), where G(s) = π^{−s/2}Γ(s/2). The derivative terms cancel, which leaves multiplication by
G'/G(s) + G'/G(1 − s). On the critical line that multiplier is Φ(t). Check C1: four test functions, two of them not
Fourier eigenfunctions, agree to 1e−20. So Q_∞(g) = ⟨H f_g, f_g⟩ on L²(R)_ev, with f_g(y) = g(log|y|)|y|^{−1/2}/√2.

Consequences:

* **Commutation (PROVED).** H commutes with the dilations ϑ(λ). It also commutes with Fourier F, because Φ is even. F is
  the Weil-representation image of the order-4 element of K = SO(2), which is the natural "Weil operator" C here.
* **Eigenspaces of F (COMPUTED).** On each F-eigenspace, H = 2 log|x|.
* **Hermite diagonal (COMPUTED, 14 digits).** ⟨H h_m, h_m⟩ = ψ(⌈m/2⌉ + ½) − log 2π. It grows like log m, like the
  logarithm of the number operator, but H is not a function of N.
* **Odd functions (COMPUTED).** The odd sector has the multiplier Φ_odd(t) = Re ψ(¾ + it/2) − log π. This is the gamma
  factor of odd characters.

**Beckner (PROVED, Beckner, Proc. AMS 123 (1995) 1897-1905).** The sharp inequality
∫log|x||f|² + ∫log|ξ||f̂|² ≥ (ψ(¼) − log π)‖f‖² is, through Burnol's identity, the statement Q_∞ ≥ Φ(0)‖g‖².
Φ is increasing in |t|, so inf spec H = Φ(0) and spec H = [Φ(0), ∞), absolutely continuous. I verified the listing; the
ψ(n/4) constant I take from the citing literature and did not read in Beckner's text. We found no statement linking
Beckner's inequality to Weil's archimedean term; it may be folklore.

**Lévy-Khintchine decomposition (COMPUTED to 14 digits, C2; elementary from the principal-value form).**

  Φ(t) = Φ(0) + ∫₀^∞ (1 − cos tu) e^{u/2}/sinh u du,
  Φ_odd(t) = Φ_odd(0) + ∫₀^∞ (1 − cos tu) e^{−u/2}/sinh u du.

Hence Q_∞(g) = Φ(0)‖g‖² + ½∫₀^∞ ‖τ_u g − g‖² e^{u/2}/sinh u du. The second term is the Dirichlet form of a symmetric
Lévy process on the log line. Its Lévy density is the sum, over the two signs of u ∈ R^×, of Connes's weights
|u|^{1/2}/|1 − u|. The difference of those weights gives the odd density. Near the diagonal the symmetrised density is
1/(4 sinh(|u|/2)) ~ 1/(2|u|). That reproduces the coefficient ¼ of Suzuki's Dirichlet form L(w) (literature map §3),
so this decomposition is the Lévy-language form of Suzuki's screw-function and Krein-Langer frame, not a new object.

## 2. The four candidates

**(a) Hardy space, Toeplitz or Hankel (NONE beyond the trivial).** Q_∞ is a Wiener-Hopf (Toeplitz) form with symbol Φ.
A Toeplitz operator on H² is positive only if its symbol is (Hartman-Wintner: spec T_Φ = [ess inf Φ, ess sup Φ]), and
Φ < 0 on |t| < r₀. Lemma C does fit, but only into the positive part. The holomorphic Lefschetz number (1 − u)^{−1}, in
absolute value, is the jump density of E_∞. The Hardy-space trace therefore produces the Dirichlet part, and the sign
problem sits in the diagonal constant, which Lemma C does not see (COMPUTED).

**(b) de Branges (NONE).** For E(z) = G(½ − iz), Cauchy-Riemann gives the phase derivative φ'(x) = Re(G'/G)(½ − ix)
= Φ(x)/2. A de Branges phase must be increasing; this one is not on |x| < r₀ (COMPUTED). More generally,
Re(G'/G)(h + it) > 0 for all t exactly when ψ(h/2) > log π, that is h > h* = 7.2569 (C6). So the gamma factor is a
de Branges structure function only far to the right of the critical line, where it carries no information.
G(h − iz) also has poles, and 1/G(h − iz) fails the Hermite-Biehler inequality as Im z → ∞. Burnol's Sonin de Branges
spaces carry the L² norm, not Q_∞. Lagarias's de Branges spaces for L-functions exist *assuming* GRH (Lagarias 2006,
abstract only). The Conrey-Li negative control (IMRN 2000, arXiv:math/9812166; abstract and listing verified) shows that
de Branges's positivity condition already fails for ζ and L(s, χ₄). Consistent with that, Q_∞ is not de Branges positive.

**(c) Polarized twistor structures (reduces to the shift).** A pure polarized twistor structure of weight 0 (Simpson,
arXiv:alg-geom/9705006; Sabbah, Astérisque 300 (2005); Mochizuki, Mem. AMS 2007) is a positive-definite Hermitian space;
I verified only the Simpson listing. Q_∞ is not positive definite. H − Φ(0) is, and it is moreover Markovian. Connes-
Consani arXiv:2609.00299 ("The Absolute Twistor Line and the Geometry of Spec Z-bar", 31 Aug 2026) adds a twistor real
structure and Adams operations and complex conjugation on real Hodge structures. Its abstract mentions no polarization.
arXiv:2606.06604 ("On the Absolute Geometry of Spec Z", 4 Jun 2026) mentions the archimedean torsor over W_∞ = C^× and
no polarization. I read abstracts only. Whether the CC twistor line carries the Weil representation with F as its
Weil operator is SPECULATIVE and untested.

**(d) Metaplectic / Weil representation (the winner).** This is §1: a canonical, SL₂-natural space on which Q_∞ is an
explicit operator, split into a Markovian positive part and a scalar. It is the best candidate. It is still not a
polarization in the Hodge-Riemann sense, as §3 shows.

## 3. Negative index and the "primitive" conditions (task 2)

**Full space (PROVED, elementary).** Q_∞ is negative exactly on the spectral band |t| < r₀ = 6.289836 (C2). Its
negative index on L² is therefore infinite.

Q_∞ commutes with translations on the log line. Closed translation-invariant subspaces of L²(R) are spectral subspaces
L²_E, and Q_∞ ≥ 0 on L²_E iff E ⊂ {|t| ≥ r₀}. The maximal scaling-invariant positive subspace, {|t| ≥ r₀}, contains no
nonzero compactly supported g, because ĝ is entire (Paley-Wiener). The band |t| < 6.29 sits strictly inside ζ's
zero-free band |t| < 14.13: there the smooth zero density Φ/2π is negative and the primes must cancel it.

**Windows (COMPUTED; float64 Galerkin with Legendre bases N = 24 and 36, which agree to 1e−5; the engine is
weil_f64.py with the primes removed).** First threshold L₁ at which the class acquires a negative square, then L₂ and L₃:

| class on C_c[−L, L] | L₁ | L₂ | L₃ | n₋ at L = 3 |
|---|---|---|---|---|
| Q_∞ alone | 0.10717 | 0.37702 | 0.61901 | 12 |
| Q_∞ + poles (archimedean part of Weil's full form) | 0.37161 | 0.41011 | 0.86000 | 11 |
| ĝ(i/2) = 0 (Yoshida / CC one-condition class) | 0.37161 | 0.59769 | 0.86432 | 11 |
| ĝ(±i/2) = 0 | 0.59582 | 0.80259 | 1.10150 | 10 |
| ĝ(i/2) = ĝ(0) = 0 (CC Thm 1 class) | 0.59769 | 0.80384 | 1.10510 | 10 |

Readings:

1. **Weyl law (COMPUTED; asymptotic CONJECTURED, Szegő/Landau-type).** n₋(Q_∞; L) = 4, 8, 12 at L = 1, 2, 3,
   against 2L·r₀/π = 4.00, 8.01, 12.01. The archimedean form has about one negative square per 0.25 of half-width.
2. **The poles act as a hyperbolic plane.** The pole form has signature (1, 1). Adding it lowers n₋ by exactly one,
   and its threshold equals the one-condition threshold to 5e−6. This is the arithmetic shadow of the Hodge-index
   hyperbolic plane spanned by C×pt and pt×C. Each further vanishing condition removes exactly one negative square
   (L₁ of one class equals L₂ of the class with one fewer condition, to 1e−5). The conditions sit optimally inside
   the negative space and achieve nothing more.
3. The 0.3716 threshold reproduces the assessment's "archimedean part indefinite for L > 0.3716". It is consistent
   with CC/Yoshida at L = (log 2)/2 = 0.3466.
4. **Sign pattern.** At L = 2 the eight negative eigenvectors alternate even/odd under x ↦ −x (the functional-
   equation involution): a Sturm/prolate pattern, not a Hodge-Riemann one (C5).

**Answer to task 2.** No finite-codimension "primitive" condition makes Q_∞ (with or without poles) positive for all
L. The exact negative index on [−L, L] is the count of killed-process eigenvalues of E_∞ below |Φ(0)| = 5.372, about
2L·r₀/π. The only infinite-dimensional positive "primitive" spaces available are of two kinds:

* the Sonin spaces {f = 0 on |x| < a, f̂ = 0 on |ξ| < b} with ab ≥ 1. There H ≥ log(ab) ≥ 0 trivially (PROVED, Burnol).
  They are not scaling-invariant, and in the Weil-form picture they are CC's mechanism.
* the spectral band |t| ≥ r₀, which contains no test function.

## 4. The archimedean fixed-point term (task 3)

**What it is (PROVED).** For u ∈ R^× acting on half-densities on R, φ(x) ↦ |u|^{1/2}φ(ux), the Guillemin-Sternberg
distributional trace is |u|^{1/2}/|1 − u|. This is the Atiyah-Bott term at the fixed point 0 (Connes, Selecta 5 (1999),
math/9811068). Lemma C gives the holomorphic version (1 − u)^{−1}, which has the same absolute value for real u. Summing
over the signs of u gives e^{x/2}/sinh x (Q3, C5).

**Its sign (COMPUTED).** In the decomposition Q_∞ = Φ(0) + E_∞, the AB term at u ≠ 1 is the Lévy density of E_∞. It is
positive, so the off-diagonal part of the archimedean term is positive semidefinite and Markovian. All negativity comes
from the principal-value regularisation at u = 1, where the fixed point degenerates. There the constant is
−(log 4π + γ) together with the e^{−u/2} counterterm, and it totals Φ(0) = −5.372.

**SPECULATIVE.** For a surface C × C, the negative input to Weil's inequality is the diagonal's self-intersection
Δ² = 2 − 2g. Φ(0) would then play the role of "Δ² at ∞". Beckner's inequality says this constant is the bottom of spec H.

**The p-adic counterpart, as a calculation only (COMPUTED).** I did not work on the BC(O(1)) lemma. The p-term splits the
same way:

  −2w Re⟨τ_a g, g⟩ = w‖τ_a g − g‖² − 2w‖g‖²,  with a = k log p and w = log p · p^{−k/2}.

So the whole explicit formula on [−L, L] is

  Weil(g) = [Φ(0) − 2Σ_{n<e^{2L}} Λ(n)n^{−1/2}]‖g‖² + E_{ν_A}(g) + poles,

where ν_A = ν_∞ + Σ_{p,k} log p · p^{−k/2}(δ_{k log p} + δ_{−k log p}) is a positive "adelic Lévy measure". RH is
then the statement that the killed Lévy process has a large enough spectral gap on every window. This restates Weil's
criterion, consistent with Q2's divergent-diagonal finding (Σ log p/√p = ∞); it is not progress.

## 5. Davenport-Heilbronn (task 4)

**Archimedean level (PROVED; COMPUTED thresholds).** DH's gamma factor (5/π)^{s/2}Γ((s+1)/2) is exactly that of an odd
primitive character χ mod 5. In the Weil representation it is the odd sector rescaled by √5:

  log|√5 x| + log|√5 ξ| = H + log 5,  Lévy density e^{−u/2}/sinh u,  constant Φ_odd(0) + log 5 = −0.62115,  r₀^{DH} = 1.21164.

The structure therefore tells ζ from DH only by parity and conductor. That separates the gamma factors, but it cannot
separate DH from L(s, χ₅), which presumably satisfies GRH. **Archimedean data alone cannot distinguish them**, as
expected. The DH archimedean form is positive up to L = 0.8447 alone and 1.8663 on ĝ(i/2) = 0. The second figure is
numerically close to DH's full-form failure at L = 1.860, but that failure is a high-frequency test at 85.7, a
different mechanism. I treat the closeness as a coincidence.

**Prime level (COMPUTED, C6).** In the language of §4:

* ζ's jump measure is positive and supported on prime powers.
* DH's coefficients b(n)/√n are nonzero at 64 non-prime-powers n ≤ 200 (6, 12, 14, 18, …) and negative at 59 values of
  n ≤ 200 (b(3) = −0.31, b(4) = −1.44, b(9) = −2.29).

DH's "jump measure" is signed and is not a sum of Frobenius orbits.

## 6. The interface a prime coupling must satisfy

If the archimedean structure is (L²(R), Weil representation, H = Φ(0) + E_∞), a prime coupling must provide:

1. **Commutation with the scaling flow ϑ.** The coupling must be translation-invariant on the log line, a convolution.
   Then it is a jump measure on R ≅ log|C_Q|, as the explicit formula forces.
2. **Commutation with F,** the Weil operator and functional equation. Equivalently, the measure is symmetric under u ↦ −u.
3. **Markovianity.** The coupled form must be a Dirichlet form, i.e. a positive jump measure, so that the positive part
   stays a positivity-preserving semigroup. For a character χ the jumps carry a U(1) phase (a "magnetic" Lévy form):
   −2Re(w⟨τg, g⟩) = |w|‖τg − e^{iθ}g‖² − 2|w|‖g‖².
4. **Frobenius-orbit (Euler) form.** The measure decomposes over closed orbits as
   ν_p = log p Σ_k tr(Frob_p^k) p^{−k/2} δ_{±k log p}, with unimodular Frobenius eigenvalues (purity). DH violates this
   (support on composite n, non-geometric signs). This is the precise point at which an Euler product enters.
5. **Gap condition (the RH content, not implied by 1-4).** On each window, the killed process of ν_A must have its
   spectrum above 2Σ_{n<e^{2L}} Λ(n)/√n − Φ(0) after the rank-one pole correction. Equivalently, the prime jumps must
   fill the low band |t| < r₀, about 2L·r₀/π modes, that E_∞ cannot fill.

In Hecke language: the Hecke correspondences T_p must act as translations by log p commuting with ϑ and F, with
positive (or unitary-phase) weights. A Hodge-index-type theorem would have to supply item 5 from geometry rather than
from the zeros.

## 7. Citations

* Verified listings and abstracts on arXiv: Burnol math/9902080 (abstract confirms H = log|x| + log|y| and Gamma-
  derivative eigenvalues); Conrey-Li math/9812166 (IMRN 2000); Lagarias 0712.3238 (CNTP 3, 2009); Simpson
  alg-geom/9705006; Connes-Consani 2606.06604 and 2609.00299; Groskin 2607.02828.
* Groskin counts negative eigenvalues of the *truncated* Weil form for certification. Its abstract does not mention a
  Burnol or Lévy structure.
* Beckner 1995: listing verified via citing works, text not read.
* Lagarias 2006 (Frontiers in Number Theory, Physics and Geometry I): abstract-level only.
* Sabbah 2005 and Mochizuki 2007: cited from memory, not re-fetched.
* Connes 1999 and Suzuki 2606.09096: as verified in the literature map.

None of this is progress on RH. `conjecture1_proved = False`.

# G5. Is there a positive structure with Hecke channels that realises the shift-d time delay for some d < 1?

2026-10-12. Scripts, logs and outputs: `gate5/struct/` (`s1_gk_quantisation.py`, `s2_rankin_krein.py`).
Labels: PROVED (cited, or proved here), COMPUTED (computed here, reproducible), CONJECTURED, SPECULATIVE.
conjecture1_proved = False. This is research, not a proof of RH, and nothing in it is progress on RH.

Notation: σ = (1+d)/2, S_d(t) = ξ((1−d)/2+it)/ξ(σ+it), τ_d(t) = 2 Re ξ'/ξ(σ+it).

## Verdict: BARRIER

There are three findings, and they reinforce one another.

1. **Quantisation theorem (PROVED for degenerate data on every split group and for GL_n; CONJECTURED in general).**
   Take an Eisenstein series induced from ζ-type discrete data, that is, a Levi datum whose Arthur SL2 is the principal
   one. On its unitary axis, the spherical scattering coefficient factors into unimodular strings
   ξ(cs + a)/ξ(cs + 1 − a), with c ∈ Z_{>0}, a ∈ ½Z and a ≤ 0. Its time delay is therefore a positive combination of
   τ_d with **d = 1 − 2a ∈ {1, 2, 3, …}**.
   There are two sources of quantisation. The "+1" is the degree of Haar measure. The half-integrality and the sign
   come from the weights of a finite-dimensional sl2-module. Continuous d would need a non-integral sl2 weight, which
   would be a global complementary series. Ramanujan-type rigidity forbids that for ζ-data (§3).
2. **Continuous d does exist, but only in non-positive structures (PROVED, COMPUTED).**
   - Rankin-Selberg with complementary shifts a, b puts ξ at continuously shifted points. On the spectral axis these
     points arrive only as moduli |Λ(½+c+it)|², and the phase stays at d = 1.
   - A product of two Eisenstein constant terms at spectral parameters ½ ± κ + it gives a unimodular phase that observes
     ξ'/ξ on the line 1 − 2κ, so any d ∈ (−1, 1) occurs. Its invariant Hermitian form is the split (swap) form, which
     is indefinite. Its delay is positive if ξ is zero-free right of 1 − 2κ (positivity on that one line does not imply
     zero-freeness), and for κ > ¼ it is negative even for ζ.
3. **Abstract positive structures exist exactly where we already know the answer (PROVED).** For every d, the de
   Branges function E_d(z) = ξ(σ − iz) and the Lax-Phillips system with scattering function S_d exist as Hilbert-space
   structures **iff ξ has no zeros in Re s > σ**. So they exist unconditionally for d > 2θ − 1 (≈ 0.75), and under RH
   for every d > 0. Their positivity is the zero-free region itself, not a source of one.

No positive structure with Hecke channels was found for any d < 1 (and the target that matters is d < 2θ − 1 ≈ 0.75 for
all t). The geometric ones are pinned to d ∈ Z_{≥1}. The
non-integral ones are either indefinite (Krein) or abstract (equivalent to the conclusion).

## 0. Reformulation: unimodularity is free, innerness is the content

PROVED (elementary). For every d, S_d(t) = conj ξ(σ+it)/ξ(σ+it) is unimodular. A unimodular phase carries no
positivity on its own. The positivity comes from **innerness**: B_d(w) = ξ(w−d)/ξ(w) must extend to Re w > σ with
|B_d| ≤ 1 there.

If ξ has no zeros in Re w ≥ σ, then B_d is holomorphic there. It is unimodular on the line. By Stirling it decays as
Im w → ∞ and as Re w → ∞. So |B_d| < 1 by Phragmén-Lindelöf, and τ_d = −d/dt arg S_d > 0 (phase of an inner function).
Conversely, a zero at β + iγ with β > σ is a pole of B_d. In the upper half z-plane, E_d^#/E_d is exactly B_d. So:

> **E_d is Hermite-Biehler ⇔ B_d is inner ⇔ ξ ≠ 0 on Re s > σ.**

Lagarias (Acta Arith. 120 (2005) 159, arXiv:math/0601653, **abstract read**) studies A_h, B_h = ξ(s+h) ± ξ(s−h)
"in terms of de Branges's theory". These are E_{2h} ± E_{2h}^#. He proves that their zeros are real for |h| ≥ ½
unconditionally, and for all h ≠ 0 under RH. In our terms that is d ≥ 1 unconditionally and d > 0 under RH. This is the
same equivalence.

A geometric realisation therefore means something specific: a Hilbert space with incoming and outgoing subspaces whose
existence is proved without reference to zeros. At d = 1 the modular surface does this: Δ is self-adjoint, so the
scattering function is inner, so ξ ≠ 0 on Re s = 1. That is the spectral proof of PNT (Sarnak, *Nonvanishing of
L-functions on Re(s) = 1*, Shalika volume 2004, from memory). A geometric system at some d gives zero-freeness on
Re s > (1+d)/2 (innerness is a half-plane statement, i.e. the ladder in its "for all d' ≥ d" form; positivity of τ_d on
a single line does not imply it). The real target is therefore geometric positivity, for all t, at some **d < 2θ − 1 ≈
0.75**, which would be a new zero-free half-plane: at least as hard as beating θ. (Correction from g5_dladder_numerics.md:
there is no meaningful DH-separating window (0.62, 0.75). On t ≤ 500 DH's first binding zero is 0.869531 + 240.405i, so
d* = 2β_max − 1 = 0.739, and DH has zeros with Re s > 1 (Saias-Weingartner), so over all t it fails at every d ≤ 1.)

## 1. Rankin-Selberg with continuous shifts

**1.1 Exact identity (derived here; agrees with Zagier, J. Fac. Sci. Univ. Tokyo 28 (1981) 415, from memory).** With
Λ(s) = π^{−s/2}Γ(s/2)ζ(s), s₁ = ½ + a and s₂ = ½ + b, unfolding the renormalised integral gives

  R.N.∫_{SL₂(Z)\H} E(z, ½+a) E(z, ½+b) E(z, s) dμ = Λ(s+a+b) Λ(s+a−b) Λ(s−a+b) Λ(s−a−b) / (Λ(2s) Λ(1+2a) Λ(1+2b)).

The two inputs are checked separately (COMPUTED, s2).
- Ramanujan's Σ σ_α(n)σ_β(n) n^{−w} = ζ(w)ζ(w−α)ζ(w−β)ζ(w−α−β)/ζ(2w−α−β), to 6e−9 (N = 4000; the error is the tail).
- The Mellin transform ∫K_μK_ν y^{s−1} dy = 2^{s−3}∏Γ((s±μ±ν)/2)/Γ(s), to 1e−21.

**1.2 What the shifts do on the spectral axis (PROVED; COMPUTED).** For real a, b (complementary-series parameters,
|a|, |b| < ½), set c = a + b and c' = a − b. The functional equation gives Λ(½−c+it) = conj Λ(½+c+it). So the numerator
at s = ½ + it is

  |Λ(½ + c + it)|² · |Λ(½ + c' + it)|² ≥ 0.

The continuous shifts enter only through **moduli**. The phase of the period is −arg Λ(1+2it), coming from the Λ(2s)
normaliser, which is Haar again. So the time delay is 2 Re Λ'/Λ(1+2it), and d = 1 whatever a and b are.
Check (s2), at (a, b) = (0.1, 0.2), (0.3, 0.15), (0.24, 0.24), (0, 0) and t = 5, 14, 30:
- the finite-difference delay equals 2 Re Λ'/Λ(1+2it) to 1e−13 in every case (0.085558, 0.389513, 2.781357);
- the numerator is real and positive to 1e−20.

For imaginary a, b (tempered inputs), the numerator is a product of values on the critical line. It is real, and its
phase jumps by π at zeros, so it changes sign. The zeros appear, but with no sign.

The positive objects available here are of class (ii) in g3:
- the Petersson norm;
- the spectral density |Λ(½+c+it)Λ(½+c'+it)|²/|Λ(1+2it)|² of E(·, ½+a)E(·, ½+b);
- Maass-Selberg Grams, which involve only φ = Λ(2s−1)/Λ(2s), d = 1.

**1.3 The Krein family: continuous d, no positivity (PROVED; COMPUTED).** Let φ(s) = ξ(2s−1)/ξ(2s) and, for real κ,

  Φ_κ(t) = φ(½+κ+it) φ(½−κ+it) = conj D/D, with D = ξ(1+2κ+2it) ξ(1−2κ+2it).

So Φ_κ is unimodular, with delay 4[Re ξ'/ξ(1+2κ+2it) + Re ξ'/ξ(1−2κ+2it)]. In the notation of the brief this is
τ_{1+4κ} + τ_{1−4κ}: **a unimodular automorphic phase observing ξ'/ξ on the line 1 − 2κ, i.e. d = 1 − 4κ, which is
continuous.** It is the constant-term coefficient of E(z₁, ½+κ+it) E(z₂, ½−κ+it) under the simultaneous Weyl element.

The positivity fails. The local representations are Ind(|·|^{±κ+it}). For κt ≠ 0 these are not unitary: by Bargmann
(Ann. Math. 48 (1947) 568, DOI 10.2307/1969129, listing), the spherical unitary dual of SL₂(R) is iR ∪ (−½, ½). So
**complementary series meets a vertical line Re ν = κ ≠ 0 in a single point (t = 0), and a time delay needs the whole
line.** The same holds for PGL₂(C), with (−1, 1) in place of (−½, ½). PR #706 proves positivity only on that real
segment.

PROVED (elementary). π₁ ⊗ π₂ = Ind(κ+it) ⊗ Ind(−κ+it) has **no** G×G-invariant Hermitian form, because π₁^h ≅ π₂
≇ π₁. The form that makes Φ_κ unimodular, ⟨f₁⊗f₂, g₁⊗g₂⟩ = ⟨f₁, g₂⟩⟨f₂, g₁⟩, is invariant only under the diagonal G.
It is the swap form, of split signature (n(n+1)/2, n(n−1)/2) on n K-types: a Krein space, not a Hilbert space.

Delay scan, D_κ(τ) = Re X'/X(1+2κ+iτ) + Re X'/X(1−2κ+iτ), 0 < τ ≤ 200, step 0.05 (COMPUTED, s2; finite
differences match the formula to 1e−10):

| κ | lines | d = 1−4κ | ζ: min D_κ | DH: min D_κ |
|---|---|---|---|---|
| 0.1 | 1.2, 0.8 | 0.6 | +0.0462 (τ → 0), no negatives | **−110.7** at τ = 85.70 |
| 0.2 | 1.4, 0.6 | 0.2 | +0.0462 (τ → 0), no negatives | **−11.25** at τ = 114.15 (6 grid points) |
| 0.3 | 1.6, 0.4 | −0.2 | **−8.82** at τ = 25.0, 760 negative grid points | — |

For κ < ¼ the delay of ζ is positive numerically (this is Lagarias's criterion on the line 1 − 2κ, nothing more). DH
fails at its off-line zero 0.8085 + 85.70i, as expected. For κ > ¼ the line drops below ½, and the delay is negative near
the zeros of ζ, whether or not RH holds. The family carries every d but no positivity: the Krein form is the honest
structure. **Verdict 1: continuous shifts exist, but positivity transfers to τ_d only at d = 1 (Haar, Petersson,
Maass-Selberg).** Complementary-series unitarity gives positivity only at t = 0, a real number with no information
about the zeros.

## 2. de Branges and Lax-Phillips at σ < 1

**2.1 Existence (PROVED, §0).** The Lax-Phillips characteristic-function model (Lax-Phillips, *Scattering Theory*,
1967; Sz.-Nagy-Foias; from memory) realises any inner function as the scattering function of a Lax-Phillips system. de
Branges's theorem (*Hilbert Spaces of Entire Functions*, 1968, from memory) realises any Hermite-Biehler E as a canonical
system with a positive Hamiltonian. So for every d with ξ zero-free right of (1+d)/2 there is a Lax-Phillips system, a de
Branges space H(E_d) and a canonical system. This holds unconditionally for d > 2θ − 1, and under RH for all d > 0. These
are positive structures realising τ_d **whose existence is equivalent to the zero-free region.** They have no Hecke
channels, and they exist for DH exactly where DH is zero-free. Lagarias's de Branges spaces for Dirichlet L-functions
(Frontiers in Number Theory, Physics and Geometry I, 2006, DOI 10.1007/978-3-540-31347-2_10, listing) are of this kind.

**2.2 Why every geometric construction pins d = 1 (PROVED unless marked).**

| knob | effect on S | d |
|---|---|---|
| Change the operator (deformed Laplacian, any G-invariant operator) | The invariant differential operators on H form C[Δ] (Harish-Chandra). The operator reparametrises λ = s(1−s), not φ(s). Weighted operators y²Δ + αy∂_y are not SL₂(Z)-invariant. | 1 |
| Weight k, nebentypus, Hecke characters (channels) | Only Γ-factors change, or ζ → L(·, χ). The shift stays 1 (g4_axis_half §5). | 1 |
| Dimension (H^{n+1}, cusp Z^n) | Epstein constant term ξ(2s−n)/ξ(2s), shift = dim N. | n ∈ Z |
| Metaplectic covers | ζ(n_α z)/ζ(n_α z + 1): rescales, shift 1 (kernel-checked cubic: ζ(1+6s)/ζ(2+6s)). | 1 |
| Higher-rank parabolics, residual data | §3 | Z_{≥1} |
| Weighted unipotent measure \|x\|^{d−1}dx | ∫_{Q_p} max(1,\|x\|)^{−2s}\|x\|^{d−1}dx = (1−p^{−1})ζ_p(d)ζ_p(2s−d)/ζ_p(2s) (derived here, geometric series): shift d, continuous. But this measure is not N(Q)-invariant, so the constant term ∫_{N(Q)\N(A)} is undefined. | — |
| Non-arithmetic Γ, Phillips-Sarnak deformations | S moves continuously but loses ξ entirely. | — |

The pin is the modulus character δ_P = |det Ad|_N|. It is an algebraic character, so its exponents are integers. N(Q)-
periodicity forces Haar measure, which is unique.

**Verdict 2: NONE geometric.** The abstract systems exist for d > 2θ − 1 and are equivalent to the conclusion.

## 3. Higher rank: quantisation

**3.1 Statement.** Let G be split over Q, P = MN maximal, and let f be spherical in Ind_P(|·|^s ⊗ 1_M) ⊂ Ind_B(λ),
with λ = sϖ − ρ_M. Take w = w₀w₀^M, so that {α > 0 : wα < 0} = Φ_N. Then
c(s) = ∏_{α∈Φ_N} ξ(⟨λ, α^∨⟩)/ξ(⟨λ, α^∨⟩ + 1) (Langlands, *Euler Products*, 1971; Gindikin-Karpelevich; from memory).
Write ⟨λ, α^∨⟩ = c_α s + h_α, with h_α = −⟨ρ_M, α^∨⟩.

**Theorem Q (PROVED here, using standard facts).** For each class c, the reduced ratio is ∏ ξ(cs+a)/ξ(cs+1−a), with
a ∈ ½Z and a ≤ 0. So the unitary-axis delay is Σ c·τ_{1−2a}(c·), and every d = 1 − 2a is an integer ≥ 1.

*Proof.*
- Each N̂_c (the c-graded piece of the dual unipotent radical) is an M̂-module. The h_α are −½ × (the weights of the
  principal sl₂ of M̂ acting on N̂_c), since 2ρ_M is the principal neutral element.
- Finite-dimensional sl₂-weights are integers, and in each parity class their multiplicities are symmetric and unimodal.
  So the multiset S of h's lies in ½Z and is symmetric.
- The product telescopes to numerators A = S ∖ (S+1) and denominators B = (S+1) ∖ S. Symmetry of S gives B = 1 − A.
- Unimodality gives A ⊂ (−∞, 0]. In the half-integral class, the multiplicities at ±½ are equal, so ½ ∉ A. ∎

**3.2 COMPUTED (s1, exact rational arithmetic).** I checked every maximal parabolic of A₁-A₆, B₂, B₃, C₃, D₄ (P₁, P₂) and G₂ (33 cases), and
of A₁-A₆ and D₄ with Kazhdan-Patterson 3-fold covers (23 cases; λ₀ = −ρ_M/n, factors ξ(nz)/ξ(nz+1); Publ. IHÉS 59 (1984) 35,
DOI 10.1007/BF02698770). **All 56 cases give d ∈ Z_{≥1}, with each string satisfying a + b = 1.** Samples:

| G, P | reduced c(s) | d |
|---|---|---|
| GL₃, P_{2,1} | ξ(s−½)/ξ(s+3/2) | 2 |
| GL₄, P_{2,2} | ξ(s−1)ξ(s)/(ξ(s+1)ξ(s+2)) | 1, 3 |
| Sp₄ / SO₅ (B₂ P₁) | ξ(s−½)ξ(2s)/(ξ(s+3/2)ξ(2s+1)) | 2 (c = 1), 1 (c = 2) |
| G₂, P₁ | ξ(s−½)ξ(2s)ξ(3s−½)/(ξ(s+3/2)ξ(2s+1)ξ(3s+3/2)) | 2, 1, 2 |
| D₄, P₂ | ξ(s−3/2)ξ(s−½)²ξ(2s)/(ξ(s+3/2)²ξ(s+5/2)ξ(2s+1)) | 4, 2, 1 |
| GL₇, P_{3,4} | ξ(s−5/2)ξ(s−3/2)ξ(s−½)/(ξ(s+3/2)ξ(s+5/2)ξ(s+7/2)) | 2, 4, 6 |

The brief's example ξ(s)ξ(2s−1)/(ξ(s+1)ξ(2s)) is two strings of shift 1 in different classes (c = 1, 2). The earlier
claim ("the difference is always an integer multiple of 1 in ξ's own variable") **survives the test of every rank-one
sub-ratio** of Langlands' formula: each sub-ratio has shift exactly 1. In Langlands-Shahidi form, L(js, r_j)/L(1+js, r_j)
(Shahidi 1981), every rank-one factor has shift 1.

**3.3 Scope.**
- GL_n residual data: PROVED via Moeglin-Waldspurger (Ann. ENS 22 (1989) 605, DOI 10.24033/asens.1595, listing). Speh
  exponents are ½(sl₂-weights), so Theorem Q applies to Speh ⊗ Speh.
- Other groups: CONJECTURED. Arthur's conjecture places residual exponents at ½h_ψ for an SL₂ in the parameter, and the
  same proof would apply.
- Covers with non-uniform n_α: not checked.
- Escape route 1: continuous d would need an sl₂-weight outside Z, a "global complementary series". For ζ-data this is
  excluded. If L_p(s, π) = ζ_p(s+κ)ζ_p(s−κ) for almost all p, then π is the isobaric |·|^κ ⊞ |·|^{−κ}
  (Jacquet-Shalika; from memory), which lies in the discrete spectrum only at κ = ±½.
- Escape route 2: Ramanujan-violating cusp forms would give L(s ± κ, π), not ζ. They are bounded by 7/64 (Kim-Sarnak,
  from memory), and none exist at level 1.

Gelbart-Lapid (Amer. J. Math. 128 (2006) 619, DOI 10.1353/ajm.2006.0024; Crossref listing) and Gelbart-Lapid-Sarnak
(CRAS 338 (2004), DOI 10.1016/j.crma.2004.04.024; listing) are the established form of the same fact: Langlands-Shahidi
yields lower bounds and non-vanishing exactly at Re s = 1.

**Verdict 3: BARRIER (Theorem Q).** d is quantised by the Haar "+1" and by sl₂ integrality.

## 4. DH control

| mechanism | exists for DH? | why / where it fails |
|---|---|---|
| Constant terms, Theorem Q (d ∈ Z_{≥1}) | no | Needs an unramified GK computation, i.e. an Euler product. φ_DH is formal. |
| Hecke channels | no | DH is a non-eigen mixture of χ and χ̄ (g4_axis_half §5). |
| Rankin-Selberg (§1.2) | no Eisenstein series; \|DH\|² densities are positive anyway | DH-blind |
| Krein family (§1.3) | yes, formally (needs only the functional equation) | indefinite for both; DH fails at d = 0.6 (−110.7), ζ fails at d < 0 |
| de Branges / Lax-Phillips (§2.1) | yes, iff DH is zero-free right of σ | DH has zeros with β > 1 (Saias-Weingartner 2009; per g5_dladder_numerics.md), so it fails for every d ≤ 1, through its zeros, not through Hecke |

Hecke structure is what makes the geometric systems exist (unramified computation, channels). It is used only at
d ∈ Z_{≥1}, where DH is decided by zeros with β > 1. At d < 1 neither function has a geometric system. DH therefore
"fails" each mechanism for lack of the Euler product, but only at construction time, never through a sign at d < 1.

## 4b. Function-field filter (e9, `[auditor's tree]/q2_funcfield/FUNCFIELD_FILTER_2026-10-12.md`, AI work, not reviewed)

Filter: over F_q(T), where RH is Weil's theorem, a candidate's sign must depend on the *positions* of the Frobenius
eigenvalues, not only on their number. Test bed (COMPUTED, `struct/s3_funcfield_filter.py`): the genus-2 curve
y² = x⁵ + x³ + 3x + 2 over F_5, P(u) = 1 − 3u + 7u² − 15u³ + 25u⁴ (point counts 3, 31; all |α_j| = √5 to 1e−9), with
ξ_C(s) = q^{gs}P(q^{−s}). Its competitor is a FAKE with the same degree and functional equation, one quadruple moved to
|α| = q^{0.85}, q^{0.15}. Both are evaluated over a full period in t.

| test (mechanism) | true curve | fake (β = 0.85) | sees positions? |
|---|---|---|---|
| T1 Eisenstein / Theorem Q, d = 1 | +1.893 | +1.628 | no (any \|α\| < q passes) |
| T2 ladder τ_d, d = 0.5 (reference) | +1.080 | **−7.92** | yes |
| T3 Krein κ = 0.1 (line 0.8) | +3.593 | **−13.08** | yes, but the form is indefinite |
| T4 Rankin-Selberg axis numerator | +138.9 | +153.3 | no (\|ξ\|² ≥ 0 always) |
| T5 de Branges kernel at σ = 0.8, min eig | +0.0945 | **−0.121** | yes, but equivalent to the bound |
| T6 Weil Frobenius-graph Toeplitz, N = 24 | −5e−14 (PSD, rank 4) | **−8.8e5** | yes; this is where RH is proved |

**Theorem Q / Eisenstein scattering.** Analogue: Harder's Eisenstein series over function fields. Gindikin-Karpelevich
is local, so the same ζ_C(z)/ζ_C(z+1) strings and d ∈ Z_{≥1} appear (from memory). The sign is the inner-function
property on Re s ≥ 1, which holds for every configuration with |α_j| < q, the trivial bound. It FAILS the filter at the
RH level (T1: true and fake both pass). Its Hecke-channel splitting is e9's Σ_χ d_χ|a^(χ)|² situation: counts per channel.

**Rankin-Selberg with complementary shifts.** Analogue: Zagier's triple product over F_q(C), with the same
∏ξ_C(s±a±b)/ξ_C(2s). On the axis the shifted values enter as |ξ_C|², which is nonnegative for every configuration. It
FAILS the filter (T4). The values depend on positions; the sign does not.

**Krein family Φ_κ.** Analogue exists verbatim (product of two GL₂ constant terms over F_q(C)). Its delay sign does see
positions (T3: the fake fails on line 0.8), but only because it *is* the ladder on line 1 − 2κ. The structure supplies no
sign: the form is the split swap form in both worlds. PASSES the filter as a test, FAILS as a source of positivity. In
the function field its positivity is supplied by Weil's theorem, not by the Krein space.

**de Branges / Lax-Phillips E_d.** Analogue: ξ_C(σ − iz) is a trigonometric polynomial; H(E_d) is finite-dimensional
and its Gram matrix is the Schur-Cohn (Bezoutian) form of ∏(w − α_j q^{−σ}). It is positive iff all |α_j| < q^σ (T5).
This PASSES the filter: its sign is set by eigenvalue moduli, and its variable z is dual to the degree/scaling direction,
which is where e9 locates the sign. But in both worlds the form is equivalent to the bound and does not prove it. Weil
proves the bound by the Frobenius-graph Hodge index (T6), a correspondence on C × C. Its number-field analogue is the
R_{>0} scaling correspondence, which no automorphic constant term supplies. CONJECTURED, not checked: the d → 0 limit
of the Schur-Cohn forms is Weil's Toeplitz form T6, since Weil's zero measure is the d → 0 limit of τ_d (g4_axis_half
§1.2). If so, the de Branges family is the right *shape*, and the missing input is exactly e9's: a Frobenius/scaling-graph
positivity to feed it.

**Summary.** The geometric mechanisms (Theorem Q, Rankin-Selberg, Hecke channels) fail the filter: their signs depend
only on |α| < q or on counts. The mechanisms that pass (Krein, de Branges) do so only because they restate the ladder.
Their sign has to come from outside, which in the function field is the Frobenius graph.

## 5. Verdict

**BARRIER.** Precise statement:
- (i) Theorem Q: every ζ-type Eisenstein scattering phase is a positive combination of τ_d with d ∈ Z_{≥1}.
- (ii) The only continuous real parameters in automorphic spectral theory are complementary-series exponents. These are
  unitary only on a real segment and meet any vertical spectral line in one point. Globally they are discretised to ½Z
  by the Arthur SL₂ (MW for GL_n).
- (iii) Continuous-d unimodular phases exist (the Krein family, Rankin-Selberg shifts), but their natural forms are
  indefinite or quadratic in |Λ|.
- (iv) The positive structures that realise τ_d at non-integral d (de Branges, Lax-Phillips) exist iff ξ is zero-free
  right of σ. They give nothing beyond θ.
- (v) Function-field filter (§4b): the geometric mechanisms are position-blind (they see only |α| < q or channel
  counts). The position-sensitive ones (Krein, de Branges) restate the ladder; over F_q the sign comes from the Frobenius
  graph, and its number-field analogue (the R_{>0} scaling direction) is absent from every construction examined.

SPECULATIVE, what would escape: a structure whose "unipotent radical" has non-integral Haar degree, or whose Arthur-type
SL₂ has non-integral weights, while keeping a definite form and N(Q)-periodicity. Inside reductive groups, covers and
their Eisenstein series, nothing has these properties. The pairing (1.3) shows what the target would look like: the
d = 1 − 4κ line from a Krein space. A sign-definite subspace of that Krein space, stable under Hecke operators and of
finite codimension, would be the object to look for. Pontryagin-space versions of Lax-Phillips exist, but I have not
checked whether one applies here.

## Citation status

- Abstract read (arXiv API): Lagarias math/0601653.
- Crossref listings: Gelbart-Lapid 2006; Gelbart-Lapid-Sarnak 2004; Moeglin-Waldspurger 1989; Kazhdan-Patterson 1984;
  Bargmann 1947; Lagarias 2006 (Frontiers).
- From memory: Zagier 1981 (Tokyo; no DOI found); Langlands *Euler Products*; Gindikin-Karpelevich; Lax-Phillips 1967;
  Sz.-Nagy-Foias; de Branges 1968; Sarnak 2004 (Shalika volume); Jacquet-Shalika classification; Kim-Sarnak 7/64;
  Harish-Chandra C[Δ]; Arthur's conjecture.
- Taken from the brief without re-verification: the θ = 0.874957 zero-free region.
- Web search was not used. The arXiv API and Crossref were queried directly.

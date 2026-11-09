# G5. The d-ladder: what is proved, and what the numbers show

2026-10-12. Scripts and outputs: `gate5/num/` (`common.py`, `z1_zeros.py`, `z2_ladder.py`,
`z3_laguerre.py`, `dh.py`, `d1_census.py`, `d2_scan.py`; results in `out/*.json`). Labels: PROVED (cited, or proved
here), COMPUTED, CONJECTURED. conjecture1_proved = False. **This is not progress on RH.** RH is verified to height
3·10¹² (Platt-Trudgian, Bull. LMS 53 (2021), cited via Cureton-Thorner's ref. [32]), so no computation below can show
anything new about ζ. The ζ numerics only illustrate the ladder on a range where the answer is already known.

## Main statements

Notation: σ = (1+d)/2, τ_d(t) = 2 Re ξ'/ξ(σ+it), and P(d) means "τ_d(t) > 0 for all real t".

1. **Proved range (PROVED, §1).** If ζ has no zeros with Re s > θ, then Re ξ'/ξ(σ+it) > 0 for every σ > θ and every
   t. At σ = θ the same holds except at the ordinates of zeros lying on Re s = θ, if there are any. With Liu's
   θ = (1507 − 2√921)/1653 = 0.8749571, which is on Arda main, kernel-checked, **P(d) holds for every d ≥ 2θ − 1 =
   0.7499141**. At d = 2θ − 1 itself there is the same caveat about ordinates of zeros on Re s = θ.
2. **Exact converse (PROVED, §1).** Re ξ'/ξ > 0 on the whole open half-plane Re s > σ₀ if and only if ξ has no zeros
   there. Positivity on a single line does *not* imply that there are no zeros to its right. RH ⇔ P(d) for all d > 0.
3. **ζ numerics (COMPUTED).** For d ∈ [0.001, 1] and T ≤ 10⁴ the minimum is always at t = 0:
   m(d,T) = 2ξ'/ξ((1+d)/2) ≈ 0.0462 d. Off the origin, minima sit in the largest normalised gaps, not at Lehmer
   pairs (where τ_d is largest). Zero sum and direct Arb evaluation agree to 2·10⁻⁹; τ_d/d → −(log Ξ)″ at rate d².
4. **Davenport-Heilbronn (COMPUTED).** Root number +1, real on ℝ: the construction carries over. On t ≤ 500 the binding
   zero is **0.869531 + 240.405i, d* = 0.739061** (not 85.70i, which binds only for T < 240.4, d* = 0.617034). Each of
   the 10 off-line zeros opens a negative component at d_k = 2β_k − 1 that persists to d → 0.
5. **de Branges (PROVED here; Lagarias 2005 abstract checked).** E_h(z) = ξ(½ + h − iz) is Hermite-Biehler iff ξ has no
   zeros with Re s > ½ + h. So the ladder level d corresponds to h = d/2. With Liu's θ, E_h is in the class HB for
   h > 0.374957. Then A_h, B_h = (ξ(s+h) ± ξ(s−h))/2(i) have only simple zeros, all on the critical line. This extends
   Lagarias's unconditional range |h| ≥ ½ (CONJECTURED novelty: an immediate corollary, not checked against the
   literature).

## 1. Derivation and proved range

**Ratio phase (PROVED).** ξ(1−s) = ξ(s) and ξ(s̄) = conj ξ(s) give ξ((1−d)/2 + it) = ξ((1+d)/2 − it) = conj ξ(σ+it). So
φ_d(t) = ξ((1−d)/2+it)/ξ(σ+it) = conj ξ/ξ is unimodular, and arg φ_d = −2 arg ξ(σ+it). Then
d/dt arg ξ(σ+it) = Im(i ξ'/ξ) = Re ξ'/ξ(σ+it), so the time delay is −d/dt arg φ_d = 2 Re ξ'/ξ(σ+it) = τ_d(t). This is
the sign convention of g4 §1.2, where "delay > 0" means arg φ decreases. At d = 1 the phase is ξ(it)/ξ(1+it). Eisenstein
scattering on SL₂(ℤ)\H uses φ(½+iu) = ξ(2iu)/ξ(1+2iu), so with t = 2u its delay in u is 2τ₁(2u) = 4 Re ξ'/ξ(1+2iu). That
is the g3 §3.2 normalisation (COMPUTED there to 5e−11; its minimum 0.0924 = 2·m(1)).

**Theorem 1 (PROVED).** Hadamard: ξ(s) = e^{A+Bs} ∏_ρ (1 − s/ρ)e^{s/ρ}, with Re B = −Σ_ρ Re(1/ρ). The series converges
absolutely because Re(1/ρ) = β/|ρ|² (Davenport, *Multiplicative Number Theory*, ch. 12). Hence

  Re ξ'/ξ(s) = Re B + Σ_ρ Re[1/(s−ρ) + 1/ρ] = Σ_ρ (σ − β)/|s − ρ|².

The rearrangement is legitimate because 1/(s−ρ) + 1/ρ = O_s(γ⁻²) and Σ Re(1/ρ) converges absolutely. If every β ≤ θ
and σ > θ, every term is positive, so the sum is positive. At σ = θ every term is ≥ 0. Terms vanish only for zeros with β = θ, whose partners 1 − ρ̄ have
real part 1 − θ < θ and give positive terms, so the sum is > 0, except at s = ρ for a zero on Re s = θ, where ξ'/ξ
has a pole. Symmetry is used only to guarantee θ ≥ ½. With Liu (`algebraic_zeta_nonzero`, B_new < Re s), P(d) holds
for d > 2θ − 1 = 0.7499141. The same holds at equality, unless ζ has a zero on Re s = θ, which Liu's statement does not
exclude. OpenAI's 7/8 gives d > ¾.

**Theorem 2 (PROVED).** For σ₀ ≥ ½: Re ξ'/ξ > 0 on {Re s > σ₀} ⇔ no zeros in {Re s > σ₀}.
- (⇐) is Theorem 1.
- (⇒) Take a zero ρ of multiplicity m with β > σ₀. At s = ρ − ε, real 0 < ε < β − σ₀, Re ξ'/ξ = −m/ε + O(1) → −∞.

With σ₀ = ½ this is Lagarias's criterion (Acta Arith. 89 (1999) 217; statement seen only via citing papers, and
Goldštein-Grigutis arXiv:2201.08599 study the same quantity). More precisely, near a simple zero
Re ξ'/ξ ≈ (σ−β)/|s−ρ|² + c, where c = Re(ξ'/ξ − 1/(s−ρ))|_ρ. So the negative set is approximately the disc
x/(x²+y²) < −c, of diameter 1/c, tangent to Re s = β at ρ and lying to its left. A single line σ < β meets it only if
β − σ < 1/c. Since c grows like ½ log γ, a far-right zero at large height can be invisible on lines near ½. So P(d)
on one line is strictly weaker than the half-plane statement; the ladder is a theorem only in its "for all d′ ≥ d" form.

## 2. ζ numerics (COMPUTED)

Method:
- Zeros: γ₁, …, γ₁₃₆₀₀ (to 12893.9) from Arb's verified isolation (`acb.zeta_zeros`), with radii ≤ 2e−25. The first 300
  agree with gate 0's high-precision list.
- Zero sum: τ_d(t) = Σ_γ d/((d/2)² + (t−γ)²), over both signs of γ. All stored zeros lie on the line, by the RH
  verification.
- Tail above G = 12893.9: N(u) = θ(u)/π + 1 + S(u), S(G) exact, Trudgian's |S(T)| ≤ 0.112 log T + 0.278 log log T
  + 2.510 (JNT 134 (2014) 280); error ≤ 5.1e−7·d.
- Direct: Arb ball evaluation of 2 Re ξ'/ξ at 15 points per d (t = 0, minimisers, random points). Maximum relative
  disagreement with the zero sum 2.1e−9.
- Minima: 10 Chebyshev nodes per gap between consecutive zeros on [0, 10⁴], with parabolic refinement.

| d | m(d,T), T = 10², 10³, 10⁴ (all at t = 0) | m/d | minimum off the origin gap (t ≈ 17.52, gap 14.13-21.02) |
|---|---|---|---|
| 1 | 0.0461914 | 0.0461914 | 0.22654 |
| 0.75 | 0.0346497 | 0.0461996 | 0.17107 |
| 0.5 | 0.0231027 | 0.0462054 | 0.11461 |
| 0.2 | 0.00924185 | 0.0462093 | 0.045999 |
| 0.05 | 0.00231050 | 0.0462099 | 0.011507 |
| 0.001 | 4.6210e−5 | 0.0462100 | 2.3014e−4 |

- **Scaling.** m(d,T) = d Σ_γ 1/(γ² + d²/4), from 2 + γ_E − log 4π (d = 1) to Σ_γ γ⁻² = 0.04620999 (d → 0).
- **Where the minima sit.** Normalise each gap minimum by d·(log(t/2π)/2π)² and the gap by the mean spacing (δ). The
  smallest normalised minimum on [0, 10⁴] is 2.92 at t = 8647.13, in the largest normalised gap (δ = 2.48, rank 1 of
  10142). log(minimum) against log δ has correlation −0.996 for d ≤ 0.1 and slope −1.69. The Lehmer pair at 7005.06/7005.10
  (smallest δ = 0.042) has the *largest* normalised minimum, 4513. Close pairs add positive mass; τ_d is smallest where
  zeros are sparse.
- That the global minimum is at t = 0 for all T is CONJECTURED. Beating m(d) away from the origin would need a normalised
  gap of about 20 at t ≈ 10⁴. It agrees with the unconditional σ > 10 result that the g3 memo attributes to Lagarias
  (unseen here).
- **Laguerre limit** (`laguerre_check.json`). τ_d/d − (ξ'/ξ)'(½+it) = κ(t)d², κ stable to 4 digits over
  d = 10⁻¹…10⁻⁴ (κ = −4.66e−5, −0.00366, −0.220, −0.493 at t = 5, 17.52, 100, 8647.13). At the Lehmer midpoint the d²
  regime starts only once d ≪ the gap 0.037 (τ/d = 703 at d = 0.1 against the limit 5632).

## 3. Davenport-Heilbronn (COMPUTED)

**Completed function.** Λ(s) = (5/π)^{s/2} Γ((s+1)/2) f(s), with f = 5^{−s}[ζ(s,⅕) + κζ(s,⅖) − κζ(s,⅗) − ζ(s,⅘)].
- Λ(0.3+2i) = Λ(0.7−2i) to 1e−18: root number +1. Real coefficients give Λ(s̄) = conj Λ(s); §1 holds verbatim.
- For a single L(s, χ), with Λ(s,χ) = ε_χ Λ(1−s, χ̄), the ratio picks up the constant phase ε_χ. The delay is unchanged:
  2 Re Λ'/Λ(σ+it, χ), with t < 0 giving the χ̄ channel.
- DH zeros are symmetric under ρ ↦ 1−ρ̄, and Λ is entire of order 1, so Theorems 1-2 hold for DH as stated.

**Census.** Argument principle on [½ + 0.004, 2] × [5k, 5k+5]. f ≠ 0 for Re s ≥ 2, since |5^s f − 1| ≤ ζ(2) − 1 < 1.
The minimum of |f| on box edges is 3.3e−3. Newton in Arb gives residuals ≤ 4e−19. Zeros with ½ < β < 0.504 would be
missed.

| ρ = β + iγ | 0.808517 + 85.6993i | 0.650830 + 114.1633i | 0.574356 + 166.4793i | 0.724258 + 176.7025i | **0.869531 + 240.4047i** |
|---|---|---|---|---|---|
| d_k = 2β−1 | 0.617034 | 0.301660 | 0.148712 | 0.448515 | **0.739061** |
| (ρ cont.) | 0.819550 + 320.8765i | 0.768223 + 331.0503i | 0.628508 + 366.6409i | 0.815874 + 411.7967i | 0.708882 + 440.4845i |
| d_k | 0.639099 | 0.536446 | 0.257016 | 0.631747 | 0.417764 |

The first four match the literature values in `gate0/weil_ladder/dh_zeros.py`. The other six are new to the Arda files.

**Critical d.** On t ∈ [0, 500]:
- At d = d* ± 2·10⁻³, step 0.01, τ_d > 0 everywhere at d* + 0.002 (minimum 0.145, at t = 0). At d* − 0.002 there is
  exactly one negative component, [240.39, 240.42].
- Around t*, with σ = β ± ε for ε = 10⁻³, 10⁻⁴, 10⁻⁵, the minimum is +2.88 on the right of the zero. On the left the
  negative half-widths are 0.0230, 0.00725, 0.00225, against the predicted √(ε/c) = 0.0231, 0.00729, 0.00231, with
  c = Re Λ'/Λ on σ = β at t* equal to 1.8804.
- The same holds at 85.70 (c = 1.8807): τ > 0 at d = 0.617034 + 2e−4, and −2·10⁴ at −2e−4.

So d* = 2β_max − 1 exactly, and negativity is born as an interval of width 2√((β−σ)/c) at t = γ.

**Spread.** Negative measure in [0, 500] (step 0.01):

| d | 0.8 | 0.7 | 0.62 | 0.6 | 0.5 | 0.4 | 0.3 | 0.2 | 0.1 | 0.01 |
|---|---|---|---|---|---|---|---|---|---|---|
| components | 0 | 1 | 3 | 4 | 5 | 7 | 8 | 9 | 10 | 10 |
| measure | 0 | 0.20 | 0.58 | 0.86 | 1.63 | 2.44 | 3.04 | 3.69 | 4.13 | 4.25 |

- Each component appears at its own d_k, stays attached to γ_k, and survives to d → 0; no negative region appears
  elsewhere. The limit (Λ'/Λ)'(½+iγ_k) is negative at all ten ordinates (−13.2 at 240.40 to −361 at 166.48; matched to
  1e−8 at d = 10⁻⁴), so the d → 0 Laguerre test fails at every off-line zero at these heights.
- The deepest minimum is not at the binding zero: at d = 0.5 it is −105 at 331.05, and at d ≤ 0.1 it is at 166.48, the
  zero closest to the line (δ = 0.074).

**Unrestricted t.** DH has zeros in Re s > 1 (Davenport-Heilbronn 1936; Saias-Weingartner, Acta Arith. 140 (2009);
listings only). By Theorem 2 and the disc picture, τ_d is negative somewhere for every d ≤ 1. The heights are unlocated,
and g3's DH pass of the σ = 1 test is a statement about t ≤ 200. So for DH, "d*" is a function of the window: 0.617034
for T ∈ [85.70, 240.40), and 0.739061 for T ∈ [240.40, 500].

## 4. Scorecard

| construction / result | ladder position | status |
|---|---|---|
| Eisenstein scattering, SL₂(ℤ)\H | d = 1 exactly; delay 4 Re ξ'/ξ(1+2iu) = 2τ₁(2u) ≥ 0.0924 | PROVED (the identity); the positivity comes from Theorem 1 with θ = 1 plus ζ(1+it) ≠ 0 |
| Euler product alone (no zeros in Re s > 1) | d = 1 except at ordinates of zeros on Re s = 1; HB for E_h, h ≥ ½ | PROVED |
| Hadamard-dlVP 1896 (ζ ≠ 0 on Re s = 1) | P(1) everywhere | PROVED |
| dlVP region σ > 1 − c/log t | below d = 1 only t-dependently; with ζ'/ζ ≪ log t of unknown constant, no positivity statement follows directly | not derived here |
| Vinogradov-Korobov | ζ'/ζ ≪ (log t)^{2/3}(log log t)^{1/3} in its region, against ½ log t from Γ'/Γ, so τ_d(t) > 0 for d ≥ 1 − c'(log t)^{−2/3}(log log t)^{−1/3}, t ≥ t₀ | PROVED in outline (standard bounds, from memory: Titchmarsh §6.19, Ford 2002); constants not tracked |
| Cureton-Thorner 1 − 1/6000 (all ζ_K; hexagon:2610.00200, Lean replayed in the Riemann session) | d > 1 − 1/3000 = 0.99967 for ζ; dominated by 7/8. New only in uniformity over K | PROVED (formal), unrefereed |
| OpenAI 7/8 (kernel-checked, Arda #662) | d > ¾ | PROVED (formal), unrefereed |
| Liu 0.874957 (Arda #692/#697/#698) | d > 0.7499141 (≥ with the boundary caveat) | PROVED (formal), unrefereed |
| DH (no Euler product) | fails at d < 0.739061 on t ≤ 500 (0.617034 on t < 240.4); fails for all d ≤ 1 at some unlocated height | COMPUTED; PROVED for the unrestricted statement via Saias-Weingartner |
| RH | P(d) for all d > 0 ⇔ RH (Theorem 2, Lagarias); d → 0 limit = the first Laguerre inequality −(log Ξ)″ > 0 | equivalence PROVED; the d → 0 inequality alone is necessary, sufficiency not claimed |
| ζ on t ≤ 10⁴ | P(d) holds on the window for all d ∈ [0.001, 1] with margin 0.0462 d | COMPUTED; implied by the RH verification |

**de Branges reading (PROVED here).** Put a = ½ + h and E(z) = ξ(a − iz). Write s₁ = a + y − ix and s₂ = a − y − ix
(z = x + iy, y > 0).
- The exponential factors of the Hadamard product contribute exp(2y(Re B + Σ Re 1/ρ)) = 1.
- So |E(z)|/|E(z̄)| = ∏_ρ |ρ − s₁|/|ρ − s₂|. The product converges, since log of each factor is O(y|β−a|/γ²).
- Each factor is > 1 iff β < a.

So E is strictly Hermite-Biehler iff no zero has β > a; a zero with β > a is a zero of E in the upper half-plane.
Here E^#(z) = ξ(a + iz) = ξ(s − h) with s = ½ − iz. So A_h = (E + E^#)/2 and B_h = (E − E^#)/2i are Lagarias's
differenced functions. If E has no real zeros, they have simple real zeros only, i.e. zeros on Re s = ½.

Lagarias, *Zero spacing distributions for differenced L-functions*, Acta Arith. 120 (2005) 159-184, arXiv:math/0601653,
abstract checked: all zeros are on the critical line and simple for |h| ≥ ½ unconditionally, and for all h ≠ 0 under RH,
"interpreted in terms of de Branges's theory". The statement "E_h is HB ⇔ zero-free for Re s > ½ + h" is proved above;
whether Lagarias states it in exactly this form is from memory. On the ladder, h = d/2. The de Branges space H(E_{d/2})
exists exactly on the proved half-plane range, d > 0.7499141 today, and for all d > 0 iff RH.

## Citation status

Checked: Lagarias 2005, Liu, Goldštein-Grigutis (arXiv abstracts); Cureton-Thorner (local text). Via citing papers:
Lagarias 1999. From memory: Trudgian 2014, Davenport ch. 12, VK bounds, Saias-Weingartner, Platt-Trudgian. WebSearch
quota exhausted; arXiv API used directly.

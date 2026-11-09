# G4. Is there a positive structure whose unitary axis is σ = ½?

2026-10-12. Scripts, logs and outputs: `gate4/axis/a1..a5_*`. Labels: PROVED (cited, or proved here),
COMPUTED (computed here, reproducible), CONJECTURED, SPECULATIVE. conjecture1_proved = False. This is research, not a
proof of RH, and nothing in it is progress on RH.

## Verdict: BARRIER

Weil positivity needs three things in one structure:
- **(L)** a log-derivative, ξ'/ξ, rather than ξ or |ξ|²;
- **(A)** observed on σ = ½;
- **(H)** through an Euler product, so that Davenport-Heilbronn (DH) fails.

Every automorphic structure examined gives exactly two of the three.

| structure | L | A | H | where ζ sits |
|---|---|---|---|---|
| constant terms / scattering (Eisenstein, Langlands-Shahidi, Colin de Verdière cusp pseudo-Laplacian) | yes | **no** | yes | Λ'/Λ on Re = 1 |
| periods (Hecke, Heegner pseudo-Laplacian, horocycle Rankin-Selberg, θ²) | **no** | yes | yes (Heegner: **no**) | ζ(s) or \|ζ\|^{2k} at the spectral parameter |
| Tate/Burnol local scattering | yes | yes | (definition only) | local phases; their global product is Λ(1−s)/Λ(s) ≡ 1 |

What is proved:
- The first row is a theorem (§1). The shift between numerator and denominator in every unramified intertwining
  operator is exactly 1. It comes from the degree of Haar measure on the unipotent radical. A unimodular ratio phase
  with shift d observes Λ on Re = (1+d)/2, and becomes ≡ 1 at d = 0.
- In the second row, each instance is proved: ζ(s) at the spectral parameter only ever enters linearly, through a
  period. The positive objects built from periods (Plancherel densities, Stieltjes transforms) see |ζ|², never ζ'/ζ.

That no automorphic construction supplies all three is CONJECTURED. Mechanism 2 (the Heegner pseudo-Laplacian) is the one PARTIAL item: a genuine self-adjoint operator ≥ 0 whose
possible discrete spectrum lies at zeros of ζ(s)L(s, χ₋₃) on σ = ½. But the inclusion goes the wrong way, and the
construction is Hecke-blind.

## 1. The barrier: why unitary Eisenstein spectra land on the edge

**1.1 Local shift (PROVED; Langlands, *Euler Products*, 1971, and Gindikin-Karpelevich, from memory; COMPUTED, a1).**
For SL₂ with spectral parameter s, the unramified intertwining integral is

  ∫_{Q_p} max(1, |x|_p)^{−2s} dx = 1 + Σ_{k≥1}(p^k − p^{k−1})p^{−2sk} = ζ_p(2s−1)/ζ_p(2s).

Matched to 1e−26 at p = 2, 3, 5. The archimedean integral ∫(1+x²)^{−s} dx = √π Γ(s−½)/Γ(s) matched to 2e−18. The
shift of 1 between the arguments is the homogeneity degree of Haar measure on N: vol{|x| = p^k} = p^k(1 − 1/p).
In Langlands-Shahidi (Shahidi, Amer. J. Math. 103 (1981) 297, DOI 10.2307/2374219, listing only), the constant term
carries ∏_j L(js̃, π, r_j)/L(1+js̃, π, r_j). On the unitary axis s̃ ∈ iR every argument has real part 0 or 1. A formal
half-density, weight p^{k/2}(1 − p^{−½}) on each shell, gives ζ_p(2s−½)/ζ_p(2s) (COMPUTED, same script). That would put
the observing line at ¾. No group carries such a measure.

**1.2 Shift lemma (PROVED, elementary).** Let φ(t) = ξ(a+it)/ξ(b+it) with a < b real. Write d = b − a.
- φ is unimodular for all t iff a + b = 1. Necessity: by Stirling, log|ξ(x+it)| grows like ((x−½)/2) log t on
  average, which separates x from both x' ≠ x and x' ≠ 1−x. Sufficiency: ξ(1−z) = ξ(z) and ξ real on R.
- Then −d/dt arg φ = 2 Re ξ'/ξ((1+d)/2 + it). The phase observes ξ on the line Re = (1+d)/2, at distance d/2 from ½.
- At d = 0, φ ≡ 1.

COMPUTED (a1, a1b), finite-difference delay against the formula, agreeing to 1e−14:

| d | delay at t = 5 | delay at t = 14 | delay at t = 30 |
|---|---|---|---|
| 1 | 0.0528 | 3.80 | 2.56 |
| 0.5 | 0.0264 | 6.23 | 2.18 |
| 0.2 | 0.0106 | 7.12 | 1.10 |

As d → 0 the delay tends to πΣ_γ δ(t − γ), a Poisson kernel of width d/2 at each on-line zero. This is Weil's zero
measure. Away from zeros, delay_d/d tends to −(Ξ'/Ξ)'(t) = (Ξ'² − ΞΞ'')/Ξ², the Laguerre expression, with O(d²)
convergence (0.0528586 at t = 5 for d = 0.01). Off-line zeros make the delay negative once d/2 < β − ½. This is
Lagarias's criterion (Acta Arith. 89 (1999) 217, DOI 10.4064/aa-89-3-217-234, listing only). Sondow-Dumitrescu, Period.
Math. Hungar. 60 (2010) 37, DOI 10.1007/s10998-010-1037-3, listing only, give the equivalent statement that |ξ| is
increasing in σ > ½. So **Weil's form is the d → 0 degeneration of a family of unitary scattering phases, and automorphic
constant terms realize only d = 1.**

**1.3 Resonance form of the barrier (PROVED, standard; Lax-Phillips 1976; Shahidi 1981; Jacquet-Shalika, Invent. Math. 38
(1976) 1, DOI 10.1007/BF01390166, listing only).** Zeros ρ of L(·, π, r_j) are poles of M(s̃) at Re s̃ = (β−1)/j.
- Self-adjointness confines spectra to the axis Re s̃ = 0.
- Dissipativity gives only Re s̃ ≤ 0, that is β ≤ 1.
- Holomorphy of M on the axis is the same as non-vanishing at Re = 1. This is exactly what the spectral method proves
  (Jacquet-Shalika, Shahidi).
- RH says all resonances lie on Re s̃ = −1/(2j). That is a line parallel to the unitary axis and disjoint from it.
  No spectral-theoretic positivity singles out such a line; only decay rates do (the Lax-Phillips criterion in g3 §3.1).

**What could escape.** The escaping object needs an unramified computation that returns L_p(z) at the unitary
parameter itself, with no shifted denominator. That object is a *period*. The Hecke integral

  ∫₀^∞ E*(iy, s) y^{w−½} d*y = Λ(w+s−½) Λ(w−s+½)

(PROVED, Hecke; Zagier 1981, DOI 10.1007/978-3-662-00734-1_10, listing only) puts both factors on the critical line
when s and w are on their axes. Periods are linear in L; §2-§4 test the positivity built from them.

## 2. Pseudo-Laplacians and the Haas-Hejhal phenomenon

Bombieri-Garrett, *Designed pseudo-Laplacians*, arXiv:2002.07929 (BG). **Full text read** (`axis/refs/bg.txt`).
Colin de Verdière, *Pseudo-laplaciens I, II*, Ann. Inst. Fourier 32 (1982) 275 and 33 (1983) 87, DOIs 10.5802/aif.890
and 10.5802/aif.917, listing only. Correction to the brief: Hejhal's explanation is in *Recent Progress in Analytic
Number Theory* 2 (1981) 95-110, not 1990-92. Haas's list is his 1977 Heidelberg Diplomarbeit. Both are known to me only
through BG.

**2.1 Cusp cutoff (PROVED, Lax-Phillips pp. 204-6, BG §1 and §4.2; COMPUTED, a2).** The Friedrichs extension S̃_Θ of
−Δ on forms whose constant term vanishes above y = a > 1 has discrete spectrum. Its eigenfunctions are truncated
Eisenstein series. The eigenparameters solve

  a^s + φ(s) a^{1−s} = 0.

On the line this reads 2t log a − arg φ(½+it) ∈ π + 2πZ. The eigenvalue density is (2 log a + 4 Re ξ'/ξ(1+2it))/2π,
so ζ enters only through the σ = 1 time delay. The roots below t = 26 are 12, 16 and 24 for a = 1.2, 2 and 5. They move
with a, and none is a zeta zero.

**2.2 The Haas values (PROVED, BG §1; COMPUTED, a2).** Haas's collocation admitted the automorphic Green's function
G_λ(z, ω), ω = e^{2πi/6}. These are solutions of the inhomogeneous equation (−Δ − λ)u = δ_ω, not eigenfunctions.
On the line the equation's roots are the zeros of E(ω, s), where

  E(ω, s) = 3 (√3/2)^s ζ(s) L(s, χ₋₃)/ζ(2s).

The Fourier expansion agrees with this closed form to 1e−17 at four points. The roots for t < 26:

| t | 8.0397 | 11.2492 | 14.1347 | 15.7046 | 18.2620 | 20.4558 | 21.0220 | 24.0594 | 25.0109 |
|---|---|---|---|---|---|---|---|---|---|
| factor | L | L | ζ | L | L | L | ζ | L | ζ |

The equation is neither a^s + φa^{1−s} = 0 nor a Neumann condition. It is the vanishing of a Heegner period.

**2.3 The self-adjoint version (PROVED, BG Thm 10, Cor. 11, 52, 61, §8.2).** Let θ = δ_ω restricted to pseudo-Eisenstein
series; it lies in E^{−3/4−ε}. The Friedrichs extension S̃_θ is self-adjoint and ≥ 0. Its discrete spectrum above ¼,
if any, lies at zeros of E(ω, ·) on σ = ½. The converse fails: λ_w is an eigenvalue only if, in addition,

  J(τ) = −3/(π λ_w) + (1/2π) ∫₀^∞ |E(ω, ½+it)|²/(t² − τ²) dt = 0.

**COMPUTED (a2b, a2d).** Midpoint grid to T = 1200; the tail is estimated from the mean of |E|² ~ A log² t.

| τ (zero of) | 8.040 (L) | 11.249 (L) | 14.135 (ζ) | 15.705 (L) | 18.262 (L) | 20.456 (L) | 21.022 (ζ) |
|---|---|---|---|---|---|---|---|
| J to T = 1200 | −0.0038 | 0.298 | 0.0343 | 0.516 | 0.0883 | 0.109 | 0.348 |
| J + tail | +0.0097 | 0.312 | 0.0479 | 0.529 | 0.102 | 0.123 | 0.361 |

For τ ≥ 11.25 the integrand beyond T is positive and J_T is already positive, so J > 0 does not depend on the tail
model. Doubling the step changes J by 2e−8. **Those six zeros, including ζ's first two, are not eigenvalues of S̃_θ.**
For τ = 8.04 the sign rests on the tail model: J_T + tail is 0.0095, 0.0097 and 0.0097 at T = 600, 1000 and 1200, and
the fitted A is 1.54 or 1.60. So it is very probably not an eigenvalue either (CONJECTURED). This is consistent with
BG's remark that numerical tests suggest there is no discrete spectrum.

**Why this does not prove RH.**
- (i) The inclusion goes the wrong way. Self-adjointness constrains the spectrum, but nothing makes a zero belong to the
  spectrum. An off-line zero is simply not an eigenvalue. BG §6.7 points out that the tempting symmetry u_{θ,1−w} = u_{θ,w}
  is false: the functional equation of u carries an extra term.
- (ii) The eigenvalue condition is a Stieltjes transform of the positive measure |θE_s|² ds. It sees ζ only through
  |ζ(½+it)|²: class (ii) of g3.
- (iii) The cutoff dependence is a symptom of (ii). With both constraints, the eigenvalues of S̃_{a,θ} solve
  cos(τ log a + ψ) J = sin(τ log a + ψ) |θE|²/(2τ) and move with a (BG Prop. 74). A zero is an a-independent eigenvalue
  only if J vanishes there too. The interleaving result (Cor. 61) and pair correlation cap the eigenvalues at 94% of
  zeros (Cor. 69).
- (iv) The construction is Hecke-blind (§5).

**Verdict 2: PARTIAL.** It is self-adjoint and ≥ 0, with ζ's zeros on its axis as the only possible spectrum. But the
zeros are not shown to be spectrum, and at least 6 of the 7 lowest are not.

## 3. Horocycle equidistribution

PROVED: Zagier 1981 (listing above); Sarnak, CPAM 34 (1981) 719, DOI 10.1002/cpa.3160340602, listing only; Verjovsky,
Kodai Math. J. 17 (1994), DOI 10.2996/kmj/1138040054, listing only. The horocycle period of E is

  ∫₀¹ E(x+iy, s) dx = y^s + φ(s) y^{1−s},

and the Mellin transform of a horocycle average is a Rankin-Selberg integral. For f = y¹²|Δ|²:

  ∫₀^∞ a₀(y) y^{s−2} dy = Γ(s+11)(4π)^{−s−11} ζ(s) L(s, sym²Δ)/ζ(2s).

So ζ(s) does sit at the spectral parameter, in the numerator, but only as a factor of a period. The error term
comes from 1/ζ(2s) at s = ρ/2:

  a₀(y) = c + Σ_ρ A_ρ y^{1−ρ/2} + O(y²).

These are the Lax-Phillips resonances again, at distance (1−β)/2 from the axis.

**COMPUTED (a3, τ(n) exact to n = 30000).**
- D(3) from the Dirichlet series against the Euler product: agreement to 2e−10.
- On y ∈ [6.3e−4, 0.1], a fit of c + y^{3/4}Σ_{k≤4}(A_k cos + B_k sin)(γ_k/2 · log y) + y² has weighted rms 1.7e−10.
  Controls with frequencies shifted by +3, scaled by 0.8, or absent give 1.5e−7.
- The exponent scan has its minimum at ¾: rms 8.3e−9 at 0.7, 1.7e−10 at 0.75, 1.3e−8 at 0.8.
- The fitted c = 9.886980e−7 agrees with 3‖Δ‖²/π, using the Petersson norm 1.035362e−6 (from memory), to 2.6e−8.

Horocycle positivity (a₀ ≥ 0 for f ≥ 0) is a physical-space statement, implied by c > 0 as y → 0. The only quadratic
form available is Plancherel in log y, giving |R(½+it)|², a |ζ|² object.
**Verdict 3: NONE.** It is the resonance picture in another guise. Measure positivity is not spectral positivity.

## 4. Half-integral weight and theta

Unfolding gives ∫ y^k|g|² E(·, s) = Γ(s+k−1)(4π)^{1−k−s} Σ|c(n)|² n^{1−k−s}. For non-cuspidal g it is regularized
(Zagier, J. Fac. Sci. Tokyo 28 (1981), from memory). COMPUTED (a4), at s = 3:

| g | Dirichlet series | ζ lands at | match |
|---|---|---|---|
| θ (weight ½) | 4ζ(2s−1) | Re 0 / 1: edge | exact |
| θ² (weight 1) | 16 ζ(s)² L(s, χ₋₄)²/((1+2^{−s})ζ(2s)) | **axis ½** | 4e−11 |
| E(·, ½+iu) | ζ(s)² ζ(s+2iu) ζ(s−2iu)/ζ(2s) (Ramanujan) | **axis ½** | 5e−9 |

ζ(s) reaches the unitary axis exactly when the input sits at the center (θ² is the weight-1 Eisenstein series for χ₋₄). The spectral density of y|θ²|² is
∝ |ζ(½+it)|⁴ |L(½+it, χ₋₄)|⁴/|ζ(1+2it)|². It is positive and uses the Hecke factorization, but it is quartic in L.
Off-line zeros never appear in a density sampled on the line. The Shimura/Waldspurger route belongs to the same class
(c(|D|)² ∝ L(½, f⊗χ_D) ≥ 0, Kohnen-Zagier, from memory).
**Verdict 4: ζ on the axis, yes; positive, yes; Weil's form, no.** These objects carry |ζ|^{2k}, not ζ'/ζ.

## 5. DH control

**Scattering (COMPUTED, a5; channel structure from memory, CONJECTURED in its normalizations).**
- χ mod 5 is odd. In weight 0 on Γ₀(N), pairs (χ₁, χ₂) with χ₁χ̄₂ = χ force odd nebentypus, so L(·, χ) never occurs
  (PROVED, parity).
- In weight 1 on Γ₀(5) with nebentypus χ, the two cusps give channels L(·, χ) and L(·, χ̄). Hecke operators
  diagonalize the scattering matrix into these channels.
- DH = ((1−iκ)L(χ) + (1+iκ)L(χ̄))/2 is a non-eigen vector. The Wigner-Smith form c*Qc = |c₁|²τ_χ + |c₂|²τ_χ̄ is a convex
  combination of channel delays, and the formal DH delay is not of this form.

Minimum of Re X'/X(σ+it) over |t| ≤ 200 (for χ, t < 0 gives χ̄):

| σ | channel χ/χ̄ | DH |
|---|---|---|
| 1.0 | 0.0979, no negatives | 0.0976, no negatives (as in g3) |
| 0.8 | 0.0589, no negatives | −114.83 at t = 85.70 (3 grid points) |
| 0.6 | 0.0197, no negatives | −14.33 at t = 114.15 (22 grid points) |

The eigenchannels satisfy Lagarias positivity down to σ = 0.6 at these heights; the DH mixture does not. Hecke enters
as diagonalization (log-determinant positivity is additive over eigenchannels), but the automorphic positivity holds
only at σ = 1, where DH also passes. DH would fail there only through its zeros in σ > 1.
Those exist (Davenport-Heilbronn, J. LMS 11 (1936) 181 and 307, DOIs 10.1112/jlms/s1-11.3.181 and .4.307;
Saias-Weingartner, Acta Arith. 140 (2009) 335, DOI 10.4064/aa140-4-4; listings only). Their heights were not located;
SPECULATIVE: they are astronomically high.

**Heegner pseudo-Laplacian: Hecke-blind (PROVED by BG's argument, our reading).** BG Thm 10 needs only θ ∈ E^{−1}.
Take θ = δ_{i√5}. Then θE_s is the Epstein zeta of x² + 5y² (class number 2) divided by ζ(2s). It has no Euler product
and has infinitely many zeros in σ > 1 (Davenport-Heilbronn 1936, from memory as to which part). Its second moment
matches ζ_K's, so θ ∈ E^{−3/4−ε} and S̃_θ is self-adjoint and ≥ 0 all the same. A structure available equally for
non-Euler functions cannot carry RH content.

**Horocycle and theta.** DH comes from a weight-3/2 theta combination (g3); its Rankin-Selberg square has no Euler
product, but |·|² positivity is untouched. Hecke enters only through factorization, never through a sign.

## 6. Overall

**BARRIER.** Proved part (§1): Eisenstein spectra observe L at Re = 0 and 1 (shift d = 1 from Haar measure on N),
their positivities are Herglotz statements on Re = 1, and zeros are resonances at distance (1−β)/j from the axis. A
non-trivial unimodular ratio phase observes ξ on Re = (1+d)/2 > ½. Periods escape the edge but are linear, and in every
case examined the positive forms built from them are quadratic in L (§2-§4).

SPECULATIVE: an axis-½ structure would be a scattering system with an *infinitesimal* unipotent shift. As d → 0 its delay
tends to the zero measure, which is Weil's form, Burnol's Σ_v H_v plus poles (g3 §5). Its delay divided by d tends to
the Laguerre expression. It would also need Hecke operators that diagonalize it into eigenchannels, so that DH, a
non-eigen mixture, falls outside. No group, cover or period construction known to me supplies d < 1.

## Citation status

- Full text: Bombieri-Garrett arXiv:2002.07929.
- Crossref or arXiv listings only: Colin de Verdière I/II, Sarnak 1981, Verjovsky 1994, Zagier 1981 (Tata),
  Jacquet-Shalika 1976, Shahidi 1981, Lagarias 1999 (+ Correction 2005), Sondow-Dumitrescu 2010, Saias-Weingartner 2009,
  Davenport-Heilbronn 1936 I/II.
- Through BG only: Haas 1977, Hejhal 1981, Lax-Phillips pp. 204-6.
- From memory: Langlands *Euler Products*, Gindikin-Karpelevich, Zagier's renormalized Rankin-Selberg, Kohnen-Zagier,
  the weight-1 Γ₀(5) channels, the Petersson norm of Δ, which Davenport-Heilbronn part treats Epstein zeta.
- The WebSearch quota was exhausted (200/200) before this task began. Checks used the arXiv API and Crossref directly.

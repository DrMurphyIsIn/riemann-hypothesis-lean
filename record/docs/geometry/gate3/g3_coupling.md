# G3. What couples the primes to the archimedean place inside one form?

2026-10-12. Scripts and outputs: `gate3/coupling/c1..c4_*.py`, `c*_output.json`. Labels: PROVED (cited,
or complete proof here), COMPUTED (derived or computed here, reproducible), CONJECTURED, SPECULATIVE.
conjecture1_proved = False. Nothing here is progress on RH.

## Verdict: PARTIAL. A coupling exists; it has no structural positivity

1. **Coupling found (PROVED + COMPUTED).** The archimedean term that Q2's cyclotomic model got wrong is fixed by one
   operator: Burnol's *conductor operator* H_∞ = log|x| + F⁻¹ log|η| F on L²(R), with F the self-dual Fourier
   transform. Q2's diag(log u) is the position half, log|x|. Adding the Fourier-conjugate half, log|η|, gives exactly
   W_∞ (Γ'/Γ). This settles Q2's SPECULATIVE remark: the two "log" operators are not dual to each other. W_∞ is their
   sum. Together with Q2's p-local kernel (exact on S-units) and the rank-2 pole term, this gives one form with the true
   W_∞ and Weil's prime terms. It equals the restricted Weil form whenever S ⊇ {p ≤ e^{2L}}.
2. **No structural positivity (COMPUTED).** Every truncation of the coupled form is positive only while it coincides
   with Weil's form, or slightly beyond, by the true form's own margin (table §1.4). The other positivities found are
   all known kinds, and none forces RH:
   - a divergent diagonal (Connes's 2 log Λ, the same thing as Q2's log(1/(1−r²)));
   - an identity (the theta lift is an isometry, by Schur);
   - positivity on the line σ = 1 instead of σ = ½ (Eisenstein scattering).
3. **Davenport-Heilbronn control.** Mechanism A fails for DH at the prime side: there is no local decomposition, so
   b(n) is not a Λ-kernel. Mechanism B cannot separate DH from ζ. Mechanism C fails for DH only formally (DH has no
   automorphic scattering system). Numerically, DH passes C's σ = 1 positivity on t ≤ 200 and fails only below
   σ = 0.8085.

**Remaining gap, stated precisely.** We need a positive structure in which the coupled form Σ_v H_v + poles is a
quadratic form whose *unitary axis is σ = ½*. Then a zero ρ = β + iγ would enter as a Poisson kernel of width |β − ½|.
Every structure found here observes from σ = 1, where ρ enters with width 1 − β > 0, or from σ = +∞. The structure
must also use Hecke multiplicativity, so that it fails for DH. By Lagarias's criterion (§3.3), the gap is exactly
this: carry Herglotz positivity of ξ'/ξ from σ = 1, where it holds unconditionally, down to σ ↓ ½.

## 1. Mechanism A: Q2's cyclotomic model plus the Fourier conjugate at ∞

### 1.1 The conductor operator gives W_∞ exactly

**Identity (PROVED, complete proof; Burnol arXiv:math/9811040 and math/9902080, abstracts).** On L²(R)_even, take F with kernel e^{−2πixη}. The
operator H_∞ = log|x| + F⁻¹ log|η| F commutes with dilations. In the Mellin basis |x|^{−½+it} it acts as multiplication
by

  2ϑ'(t) = Re ψ(¼ + it/2) − log π,

where ϑ is the Riemann-Siegel theta function. On L²(R)_odd the multiplier is Re ψ(¾ + it/2) − log π.

Proof. F maps |x|^{−½+it} to e^{2iϑ(t)}|η|^{−½−it}. This is Tate's local functional equation at ∞, the ratio
π^{−s/2}Γ(s/2)/π^{−(1−s)/2}Γ((1−s)/2) at s = ½ + it. In Mellin coordinates, multiplication by log|x| is the generator
−i d/dt. F is the reflection t ↦ −t composed with multiplication by e^{2iϑ}. Conjugating −i d/dt by F gives
+i d/dt + 2ϑ'(t). Added to −i d/dt, the derivative terms cancel. ∎

So ⟨H_∞ξ, ξ⟩ = (1/2π)∫|ĝ(r)|²(Re ψ(¼ + ir/2) − log π) dr, with ξ(x) = |x|^{−½}g(log|x|). This is exactly the
archimedean part of `weil_arb.py` without its pole terms. The Weil distribution at ∞ is the conductor operator. Hence
H_∞ ≥ ψ(¼) − log π = −5.37: bounded below, not positive (Beckner's logarithmic uncertainty principle, Proc. AMS 123
(1995) 1897-1905).

**Check (COMPUTED, c1(A)).** Two independent routes were compared on random combinations of the `bump6` basis at
L = 0.5 and L = 1.0:
- position and momentum quadrature on L²(R), with an explicit transform ξ̂ out to η = 400;
- the u-space Γ'/Γ kernel of weil_arb, with poles 2(∫g e^{u/2})(∫g e^{−u/2}) removed.

They agree to max 8.7e−13 for even ξ. For odd ξ they agree to 3.4e−13 against weil_arb's Davenport-Heilbronn
archimedean term minus log 5·f(0). The log 5 is the global conductor, not a local term at ∞.

### 1.2 Connes's cutoff produces the same W_∞

**Closed form (COMPUTED).** Let P_Λ cut off position to |x| ≤ Λ, let P̂_Λ = F P_Λ F⁻¹, and let U(h) be the unitary
dilation action restricted to even functions, with h(e^u) = f(u). Then

  Tr(P̂_Λ P_Λ U(h)) = ½∫ f(u) e^{u/2}[G(e^u − 1) + G(e^u + 1)] du,   G(a) = 2 Si(2πΛ²|a|)/(π|a|).

**Check (COMPUTED, c1(B), mpmath, three test functions, Λ = 10, 30, 100).**

  Tr = 2 log Λ · f(0) − W_∞^{no-pole}(f) + c·f(0),   |c| ≤ 2.1e−7 for Λ ≤ 30.

At Λ = 100, |c| ≤ 1e−5, which is quadrature error. So the constant is 0 in Weil's normalization. This is Connes's
semilocal trace formula at S = {∞} (Connes, Selecta Math. 5 (1999) 29-106, arXiv:math/9811068, Thm 4 in §VII, proved for finite S ∋ ∞, full text
checked by a citation subagent; 2 log'Λ = ∫_{[Λ⁻¹,Λ]} d*λ). The divergent 2 log Λ·f(0) is the same object as Q2's log(1/(1−r²))·‖b‖². In both, a divergent multiple
of the identity is added to a finite part with no sign.

### 1.3 The coupled form on Q2's own test space

Take S = {2, 3} and the 35 S-units u ≤ 200. Smear Q2's cycles to g = Σ b_u φ_ε(x − log u), with φ_ε an
L²-normalized Gaussian of width ε. Evaluate every term of Weil's functional exactly (c2(a)):

| ε | arch diagonal − log(1/ε) | spread of arch diagonal | ‖arch off-diag‖ | ‖poles‖ | max\|S-prime + P_S\| | ‖non-S primes‖ |
|---|---|---|---|---|---|---|
| 0.05 | −2.864 | 0 | 3.46 | 21.1 | 0.18 | 9.45 |
| 0.01 | −2.828 | 0 | 0.72 | 4.21 | 5e−16 | 1.66 |
| 0.005 | −2.824 | 0 | 0.36 | 2.10 | 4e−61 | 0.79 |

So, as ε → 0 (COMPUTED),

  Weil(g) = (log(1/ε) + C)‖b‖² − bᵀP_S b + O(ε),   C ≈ −2.82,

where P_S is Q2's S-local Weil kernel. Q2 had instead

  M = −(log N₀ − S(N₀))·I − diag(log u) − P_S,

whose diagonal spans [−5.81, −0.55] on the same units. The conductor operator replaces diag(log u), which breaks
scaling, by a constant. This closes Q2 gap (a). Q2 gap (b), the factor (1 − 1/p)^{−1/2}, is already absent on S-units.

Q2 gap (c) survives in a new form. Positivity holds iff log(1/ε) > −C + ‖P_S‖. P_S is a Toeplitz operator on the
exponent lattice with inf symbol −Σ_{p∈S} log p/(√p − 1). That is −3.17 for S = {2,3}; the finite lattice gives −3.00.
The sum diverges as S grows. Q2's growth T_N ≈ 1.57 log N becomes growth in S. The full form turns positive between
ε = 0.01 (λ_min −0.0027) and ε = 0.005 (λ_min +0.65), as the formula predicts. **On discrete cycles the archimedean
place can only contribute the divergent scalar.** Its off-diagonal Γ'/Γ kernel, the part that carries information, is
O(ε). So Weil's archimedean content needs continuous test functions, not cycles.

### 1.4 Positivity of semilocal truncations on continuous test functions (COMPUTED, c2(b), c2b)

The form is arch + poles − Σ_{p∈S} W_p, built from weil_arb's per-prime blocks (Legendre basis, N = 14 and 20).
"Pole-free" means restricted to ĝ(±i/2) = 0. Bisected sign-change L of λ_min:

| form | threshold L (N = 20) | next prime enters at |
|---|---|---|
| S = {}, with poles | 0.3716 | log2/2 = 0.3466 |
| S = {}, pole-free | 0.5959 | (not a Weil form beyond 0.3466) |
| S = {2}, with poles | 0.5575 | log3/2 = 0.5493 |
| S = {2}, pole-free | 0.5662 | 0.5493 |
| S = {2,3}, pole-free | 0.8105 | log5/2 = 0.8047 |

With all primes ≤ e^{2L}, λ_min stays positive and tends to 0 at L = 1, 1.5 and 2 (1.5e−12, 4.5e−14, 4.5e−15). That
is the known near-kernel. Each truncation is positive almost exactly as long as it *is* Weil's form. The
overshoot of 0.006 to 0.025 is the true form's margin. Without poles every variant is negative at every L tested;
λ_min is −1.29 already at L = log2/2. **No natural subspace was found on which the coupled form is positive beyond
the known windows** for a structural reason. The S = {} pole-free window at 0.596 extends past KWin2's 1/2, but it is
not a Weil form (the p = 2 term is missing for 2L > log 2), so it says nothing about ζ.

**Verdict A: COUPLING FOUND, POSITIVITY NONE.** The one coupled form is Burnol's Σ_v H_v. This is the explicit-formula
form itself, so asking for its positivity is asking for RH.

## 2. Mechanism B: theta coupling

**2.1 Φ is not positive definite (PROVED by Bochner + COMPUTED, c4(a)).** Riemann's Φ, in Titchmarsh's normalization
(2.16.1) with the factor 2, has Fourier transform Ξ. The form Q_Φ(g) = ∬ g(x)g(y)Φ(x − y) therefore equals
(1/2π)∫|ĝ|²Ξ. Ξ changes sign at every odd-order real zero. For g = e^{−x²/8}cos(17.5x), both sides give
Q_Φ = −7.404088e−4 and agree to all printed digits. Ξ(17.5) = −4.15e−4. Zeros appear only as sign changes on the line; off-line
zeros are invisible.

**2.2 The theta lift is an isometry up to a constant (PROVED + COMPUTED, c4(b)).** The even Weil representation of
Mp(2,R) is irreducible (lowest weight ½). The map φ ↦ Θ_φ, Θ_φ(g) = Σ_n (ω(g)φ)(n), intertwines it into L²(Γ_θ\Mp).
By Schur, ‖Θ_φ‖² = c‖φ‖². Computed over F_θ = {|x| ≤ 1, |z| ≥ 1}, with Θ_φ(x+iy) = y^{1/4}Σφ(√y n)e^{πin²x}, for
the Hermite K-types h₀, h₂, h₄ (weights ½, 5/2, 9/2):

  ‖Θ_{h_k}‖² = 2π to 1e−13, for all three.

The only positive form here is the L² norm. Zeros enter only through torus
periods: the Mellin transform of Θ_φ along the diagonal is Z_∞(φ, s)·ζ(s) (Riemann; Tate), which is *linear* in ζ.

**2.3 Why linear coupling cannot work (PROVED, elementary).** Weil's form is ∫|ĝ|² dN, with dN = Σ_ρ δ_γ the zero
measure. dN comes from −ξ'/ξ, the logarithmic derivative, not from ξ. Under RH, dN ≥ 0 is the Herglotz property of
−ξ'/ξ. A form that is linear or bilinear in θ has multiplier Ξ or |Ξ|². Its sign carries no information about β.

**DH.** f_DH is the Mellin transform of a combination of two weight-3/2 theta series with odd characters mod 5,
Σ a(n) n e^{−πn²x/5}. It is Fricke-symmetric but not a Hecke eigenform. Every check in §2 behaves identically for DH:
Ξ_DH is real on the line with sign changes, and the lift is an isometry. The step where DH should fail is
Hecke-equivariance, and the theta mechanism never uses it. **Verdict B: NONE.**

## 3. Mechanism C: the modular surface

**3.1 Where the zeros sit (PROVED, standard; Lax-Phillips, *Scattering Theory for Automorphic Functions*, Ann. Math.
Studies 87, Princeton 1976, DOI 10.1515/9781400881567; Pavlov-Faddeev, Zap. LOMI 27 (1972); Crossref listings only, texts not
seen).** On L²(SL₂(Z)\H), Δ ≥ 0 has cusp-form eigenvalues,
continuous spectrum [¼, ∞) carried by E(z, ½ + it), and the residual constant.

ζ enters only through the scattering matrix φ(s) = Λ(2s−1)/Λ(2s), with Λ(s) = π^{−s/2}Γ(s/2)ζ(s). Its poles at
s = ρ/2 are resonances, eigenvalues of the dissipative Lax-Phillips generator B. They lie at Re s = ¼ under RH. Its
zeros (1+ρ)/2 lie in Re s > ½.

**No self-adjoint positive operator here has ζ's zeros in its spectrum or near-kernel.** Δ's spectrum contains no
zeros. The norm form ‖E_ψ‖² ≥ 0 of pseudo-Eisenstein series equals (1/4π)∫|Ψ(½+it) + φ(½+it)Ψ(½−it)|² dt + residual.
A Lax-Phillips RH criterion exists (seen only in a secondary
source, Semenov-Tian-Shansky's slides): RH iff limsup t⁻¹ log‖Z(t)f‖ ≤ −¼ on a dense set of f, a decay-rate statement,
not a positivity. The kernel of the norm form is the set of Ψ with φΨ(½−·) = −Ψ(½+·), which is infinite-dimensional and set by the *phase* of φ, not by
the zeros. The one positivity that involves the zeros is dissipativity, −Re B ≥ 0. It places the resonances at
distance ½ − Re(ρ/2) = (1 − β)/2 from the unitary axis, so it is *near*-kernel only as β → 1.

**3.2 Diagnostic (COMPUTED, c3).** On Re s = ½ we have |φ| = 1, to 1e−15 at six heights. Write ξ(2it) = conj ξ(1+2it)
and let I = φ·(s−1)/s be the inner part (the pole at s = 1 removed). Then the time delay is

  −d/dt arg I(½+it) = 4 Re ξ'/ξ(1 + 2it).

Finite differences of arg φ match 4 Re Λ'/Λ(1+2it) to 5e−11. On t ≤ 100 the minimum is 4ξ'/ξ(1) = 0.0924, at t = 0.
The scattering positivity is coercive, with no near-kernel at any zero. Each zero contributes a Poisson bump of width
1 − β = ½ centered at γ/2. **The unitary axis of Eisenstein scattering is σ = 1 for ξ, not σ = ½.** Moving it to ½
would need φ = ξ(s)/ξ(1−s), which is ≡ 1.

**3.3 Lagarias's interpolation (PROVED; Lagarias, Acta Arith. 89 (1999) 217-234, DOI 10.4064/aa-89-3-217-234, with
Correction, Acta Arith. 116 (2005) 293-294; statement confirmed via a citing paper, original not seen; the paper also
has inf_t Re ξ'/ξ(σ+it) = ξ'/ξ(σ) unconditionally for σ > 10).** RH holds iff Re ξ'/ξ(s) > 0 for
Re s > ½. Elementary direction: under RH each pair {ρ, 1−ρ̄} contributes (σ−½)/|s−ρ|² > 0. Conversely, a zero with
β > ½ drives Re ξ'/ξ to −∞ just left of it. Scan of m(σ) = min over 0 < t ≤ 200 of Re X'/X(σ + it), on a step-0.05
grid:

| σ | 1.0 | 0.9 | 0.85 | 0.82 | 0.80 | 0.75 | 0.70 | 0.60 | 0.55 |
|---|---|---|---|---|---|---|---|---|---|
| ξ | 0.0231 | 0.0185 | 0.0162 | 0.0148 | 0.0139 | 0.0116 | 0.0092 | 0.0046 | 0.0023 |
| DH | 0.0976 | 0.0782 | 0.0685 | 0.0627 | **−114.8** (t = 85.7) | −15.1 | −38.2 | −14.3 | −16.0 |

For ξ the minimum is always at t → 0, with m(σ) ≈ 0.046(σ − ½). This margin degenerates at the real axis, not at the
zeros. DH first fails between σ = 0.82 and 0.80, at its off-line zero 0.80852 + 85.6993i (dh_zeros.json).

**DH.** DH has no Eisenstein series, so φ_DH := Λ_DH(2s−1)/Λ_DH(2s) belongs to no unitary scattering system. Formally
it is unimodular on Re s = ½ by the functional equation. It stays bounded by 1 in Re s > ½ (up to the pole factor) as
long as DH has no zeros with β > 1. On t ≤ 200 it passes the σ = 1 test, with margin 0.0976. Whether and where the mod-5 DH function has
zeros with σ > 1 was NOT confirmed (Davenport-Heilbronn, J. LMS 11 (1936) 181-185, 307-312, listings only; Spira 1994
and Balanzario-Sánchez-Ortiz, Math. Comp. 76 (2007), compute only in-strip zeros). **Verdict C: NONE.** The positivity is structural, but it sits at
σ = 1, has PNT strength, and is DH-blind at accessible heights.

## 4. DH control, summary

| mechanism | does the DH analogue exist? | where DH fails | positivity that fails for DH? |
|---|---|---|---|
| A: conductor operator + cyclotomic primes | arch yes (odd H_∞, matched 3e−13); primes no | prime side: b(n) is not a Λ(p^e)p^{−e/2} kernel, so there is no local factorization | none; the form has no structural sign |
| B: theta | yes (weight-3/2 theta combination) | nowhere: Hecke is never used | none |
| C: Eisenstein scattering | only formally | no automorphic origin; quantitatively only if β_DH ≥ 1 | σ = 1 Herglotz holds for DH on t ≤ 200 |

## 5. Overall verdict and the remaining gap

**PARTIAL.** One form with the true W_∞ and Weil's prime terms exists, and it is explicit:

  Weil(g) = ⟨H_∞ξ, ξ⟩ + poles − Σ_{p,e} Λ(p^e)p^{−e/2}⟨(T_{e log p} + T_{−e log p})g, g⟩.

Here H_∞ is the conductor operator, and the prime weights are Q2's cyclotomic resultant pairings (exact on S-units).
Burnol writes the p-terms as local conductor operators too (math/9902080). It has no structural positivity. Every
positive structure met in Q2 and here falls into one of three classes:
- (i) a divergent identity term: Connes's 2 log Λ, Q2's log(1/(1−r²)), the log(1/ε) of §1.3;
- (ii) an isometry: the theta lift;
- (iii) positivity on the wrong line: Eisenstein scattering at σ = 1.

**Precise remaining gap (CONJECTURED as a target, not as a statement).** We need a Hilbert space with a positive form
whose restriction to adelic test functions is Σ_v H_v + poles. Its unitary axis must be σ = ½: zeros must enter as
Poisson kernels of width |β − ½|, i.e. as δ-masses exactly when β = ½. Its construction must use Hecke multiplicativity.
In Lagarias's terms: Herglotz positivity of ξ'/ξ is free at σ = 1, via Eisenstein scattering, PNT strength. It is RH at
σ ↓ ½. Nothing found transports it across the strip.

**SPECULATIVE.** Burnol's Sonine/de Branges spaces (math/0208121, math/0302102; titles only) are the natural place to
look for a σ = ½ axis for the archimedean part alone; coupling the primes into them is untested.

## Citation status

Full text (citation subagent): Connes math/9811068 (Thm 4, finite S; global case open; Thm 5 only in positive
characteristic, with Q_Λ), Connes-Consani 2006.13771 (Thm 1 λ = √2, ĝ(i/2) = ĝ(0) = 0; Thm 6.11, 13 < c < 17).
Abstracts only: Burnol math/9811040 (key), math/9902080, math/9809119, math/9810169, math/9901051 (IMRN 2000 no. 2,
57-70), math/0208121 (C. R. 335 (2002) 689-692), math/0302102 (C. R. 336 (2003) 919-924). Yoshida ASPM 21 (1992):
listing only. Crossref listings only: Beckner, Pavlov-Faddeev, Lax-Phillips, Davenport-Heilbronn (DH's first zero
with σ > 1 not located). Lagarias 1999: via a citing paper. Lax-Phillips decay criterion (§3.1): secondary source only.
Content beyond these is from memory. Also see `gate0/connes_consani_map.md`.

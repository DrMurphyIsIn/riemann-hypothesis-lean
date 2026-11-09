# G4. Hecke correspondences on X(1) × X(1): is there a Hecke sign for Weil's form?

2026-10-12. Scripts and outputs: `gate4/hecke/` (h1 gp, h2 Python, h3 gp, h4 Python, h5 Python, with
`*_output.*`). Labels: PROVED (cited, or complete argument here), COMPUTED (computed here, reproducible), CONJECTURED,
SPECULATIVE. conjecture1_proved = False. Nothing here is progress on RH.

## Verdict: PARTIAL. There is a Hodge-index sign on the Hecke span, but it comes from the cusp and is blind to RH. The Weil kernel is exact but sits in a part with no sign.

1. **Prime kernel: exact, as in Q2 (COMPUTED).** Take the CM points of conductor f in K = Q(√D) as the GL2 analogue of
   Q2's cyclotomic cycles. These are the Hecke orbit of one CM point. At **split** primes their local pairing is exactly
   Q2's c-twisted Weil kernel Λ(p^e)p^{−e/2}·c, with c = 1 if p | f and c = (1−1/p)^{−1/2} if p ∤ f. This holds at 76 of
   76 entries over D = −3, −4, −7, −8 (deviation 0). Split primes appear only at conductor ratios p^e.
2. **Something new that does not help: supersingular primes (COMPUTED).** Inert and ramified primes couple every pair
   (f, g), whatever their ratio. Their off-diagonal norm is 7·10³ to 3·10⁴, against 1.7 to 2.2 for the split (Weil) part.
   The supersingular term dominates the local arithmetic. It has no Λ-structure.
3. **A real Hodge-index signature, from the wrong place (COMPUTED + argued).** The affine (Hurwitz class-number) Gram
   matrix of T_1,…,T_N has signature exactly (1, N−1) for N = 30, 100, 300. It is negative definite on degree-zero
   combinations. But on the compact P¹ × P¹ the Hecke span is numerically rank 1. The whole negative part is the cusp
   term C_{mn} = Σ_{d|(m,n)} d·λ(mn/d²), λ(n) = Σ_{d|n} min(d, n/d). C is rational, dense, has no log p, and is the local
   intersection of the power-map branches q₁^a = ζq₂^d at the cusp. That is Q2's toric model again.
4. **The global arithmetic sign is vacuous (PROVED).** X(1) has genus 0, so every degree-zero divisor is principal and
   Faltings-Hriljac gives 0. This is Q2's Claim 1.2 again. Locally, archimedean energy positivity on degree-zero CM
   cycles (PD, λ_min ≈ 9–11) is paid for almost entirely by supersingular primes.
5. **Archimedean term: position-only log, not W_∞ (COMPUTED to 40 digits).** With the Petersson/Arakelov metric, the
   archimedean self-term of P_f is ½ log f, Euler-corrected at non-split p, plus −½ L'/L(χ_D, 0) − ¼ log|D| + ½ log 4π.
   That is Q2's diag(log u) plus an edge value at s = 0. There is no ψ(¼ + it/2) on the critical line.
6. **Hecke multiplicativity separates DH, but RH plays no part (COMPUTED).** Hecke Gram matrices built from a
   multiplicative eigensystem are PSD of rank 1. That includes ζ(s − 0.3), whose zeros lie on Re s = 0.8. DH's plug-ins
   are indefinite: signature (1,1) for GL1 and (24,23) for the GL2 Eisenstein form. What fails for DH is the Euler
   product, not positivity at σ = ½.
7. **ζ sits in the pole slot (PROVED).** On X(1), ζ enters only as the H⁰ ⊕ H² Hecke eigenvalue σ₁(n), that is, through
   ζ(s)ζ(s−1). This is the analogue of the denominator (1−q^{−s})(1−q^{1−s}) of a curve's zeta function, not of P(q^{−s}).
   The Hodge index (Rosati/Petersson) bites on H¹ = S_k ⊕ S̄_k (Eichler-Shimura) and gives Ramanujan-Deligne there. For
   ζ itself the Satake parameters are p^{±1/2}: non-tempered. The pairing sees ζ only at the edges σ = 0 and 1.

**Exact gap.**
- (a) The Weil kernel lives only on the split-prime local terms, which carry no sign.
- (b) The sign that exists lives on the cusp/toric part (geometric) or on supersingular plus archimedean energy
  (arithmetic). Neither contains Λ. Globally the sign is the equality case.
- (c) The archimedean term is the position log of the conductor plus an L'/L edge value, not Burnol's H_∞.
- (d) ζ is the non-tempered H⁰/H² eigensystem. No step of the construction puts its zeros on a unitary axis.
- (e) The DH separation uses the Euler product, which already separates DH from ζ in g3's mechanism A. It adds nothing
  about σ = ½.

## 1. Finite part: Gram matrices of T_n

**Geometry (PROVED).** X(1) ≅ P¹_j. T_n ⊂ X(1)² is the curve of pairs of n-isogenous curves, counted with all subgroups
of order n. It has bidegree (σ₁(n), σ₁(n)). T_m ∘ T_n = Σ_{d|(m,n)} d·T_{mn/d²}, and T_n^t = T_n. Hence

  T_m · T_n = (T_m T_n) · Δ = Σ_{d|(m,n)} d · 2σ₁(mn/d²) = 2σ₁(m)σ₁(n)   on P¹ × P¹.

The last equality is the Hecke multiplicativity of σ₁. h2 checks it for m, n ≤ 60 with 0 failures. **The compact Gram is
2σσᵀ, rank 1.** On degree-zero combinations (Σ c_n σ₁(n) = 0) it is identically 0 (h2: |eigenvalues| < 10⁻¹⁰ at N = 300).
The Hodge index on NS(P¹×P¹) = Z² has nothing to act on, as in Q2.

**Class numbers (PROVED: Hurwitz-Kronecker; COMPUTED check).** The proper intersection in Y(1)² is the CM count

  Σ_{t² ≤ 4n} H(4n − t²) = 2σ₁(n) − λ(n),   H(0) = −1/12,

verified for n ≤ 3000 in h1 (0 failures). The cusp contributes λ(n). The two H(0) terms add up to −1/6 = χ_orb(Y(1)),
which is the self-intersection of Δ inside T_{k²} in the open orbifold (COMPUTED observation).

**What plays H¹ (PROVED: Eichler-Shimura, Eichler-Selberg; COMPUTED check).** X(1) has H¹ = 0. In the Lefschetz formula
T_n·Δ = tr(H⁰) + tr(H²) − tr(T_n|H¹), the right-hand side is σ₁(n) + σ₁(n) − 0, and the CM sum is its affine part. The
H¹ role is taken by Sym^{k−2} coefficients (Kuga-Sato): H¹_par = S_k ⊕ S̄_k. The Gegenbauer-weighted class-number sum
−½Σ_t P_k(t,n)H(4n−t²) − ½Σ_{d|n} min(d,n/d)^{k−1} is tr(T_n|S_k). h1 checks this against PARI's `mftraceform` for
k = 12, 16, 24, 36 and n ≤ 300 (0 failures), and k = 2 gives 0 for n ≤ 500. So:
- H¹ is S_k (Ramanujan Δ at k = 12). It is not the Eisenstein part.
- σ₁(n) is the H⁰ ⊕ H² trace.
- The Eisenstein/cusp boundary contributes λ(n).

**The weight-k Gram (COMPUTED, h2).** G^{(k)}_{mn} = tr(T_m T_n|S_k)/(mn)^{(k−1)/2} = Σ_f λ_f(m)λ_f(n), for m, n ≤ 60. It is
PSD of rank exactly dim S_k (1, 1, 2, 3), with min eigenvalue > −3·10⁻¹⁴. The H¹⊗H¹ Künneth piece enters the intersection
with a minus sign, so it is negative semidefinite: the Hodge index sign, of the right kind. Its arithmetic content is
Ramanujan. max_p<3600 |tr T_p|/(2 dim·p^{(k−1)/2}) = 0.975, 0.985, 0.875, 0.825, consistent with Deligne's bound
(Deligne 1974; Ihara 1967 for weight 2 via Eichler-Shimura T_p = F + V; from memory).

**Prime-power structure (COMPUTED).** The geometric Gram has rational entries and no logarithms. It is nonzero at every
pair, not only at ratios p^e. So **Λ does not appear in the finite geometric part.** It appears only after taking the log
of the multiplicative data, −(d/ds) log ζ(s)ζ(s−1) = Σ Λ(n)(1+n)n^{−s}. With the unitary normalisation σ₁(n)/√n this
gives Λ(p^e)(p^{e/2} + p^{−e/2}): Weil's kernel for ζ(s+½)ζ(s−½), whose critical lines are the edges σ = 0 and 1. The
correction factor relative to Λ(p^e)p^{−e/2} is (1 + p^e), the non-tempered H² partner. It is not an Euler factor or a
Δ contribution.

**The arithmetic version, CM Hecke orbits (COMPUTED, h3/h4).** Let P_f be the roots of the ring class polynomial
H_{Df²} (PARI `polclass`). Then T_n(x₀) is supported on {P_f : f | n}. Every Res(P_f, P_g) and disc P_f was factored
completely by trial division up to D²f²g²/4, with cofactor 1 in all 1290 cases. Ranges: D = −4 and −3 with f ≤ 30, D = −7
with f ≤ 40, D = −8 with f ≤ 24. Normalised as M_p[f,g] = v_p(Res)·log p/√(h_f h_g):

| D | split pairs | max dev from Λp^{−e/2}c | split off-diag ‖·‖ | supersingular off-diag ‖·‖ | pairs with ss primes |
|---|---|---|---|---|---|
| −4 | 11 | 0 | 2.25 | 9589 | 100% |
| −3 | 7 | 0 | 2.23 | 7317 | 100% |
| −7 | 44 | 0 | 2.21 | 30844 | 100% |
| −8 | 14 | 0 | 1.68 | 10323 | 100% |

For D = −3, −4 at f = 1 the orbifold weight √(w/2) must be included. The split ratio h(Df²p^e)/h(Df²) = p^{e−1}(p−1)
equals Q2's φ-ratio, so c is the same. The supersingular part is the Gross-Zagier phenomenon (Gross-Zagier, *J. reine
angew. Math.* 355 (1985), from memory). It is generalised to non-maximal orders by Lauter-Viray (IMRN 2015,
arXiv:1206.6942, abstract checked). At inert or ramified p all CM points reduce into the finitely many supersingular
points, so p | j(x) − j(y) for every pair.

## 2. Archimedean part

**Hecke Green function (PROVED, from memory).** The Gross-Zagier Green function is G_s^{(m)}(z,w) =
Σ_{γ∈M_m/±1} −2Q_{s−1}(1 + |z−γw|²/2yy'). It is the resolvent kernel of the hyperbolic Laplacian twisted by T_m. Its
continuous spectrum carries E(z, ½+it) with Hecke eigenvalues Σ_{ad=m}(a/d)^{it} and spectral measure 1/|ξ(1+2it)|². So
the Γ-factor enters at argument 1 + 2it, as Γ_R(1+2it), i.e. ψ(½ + it). Weil's W_∞ uses ψ(¼ + it/2). The line is wrong
(σ = 1, g3's Eisenstein scattering) and the frequency is doubled. At s → 1 the regularised kernel is log|j(z) − j(w)|
plus Petersson terms.

**Numerical check (COMPUTED, h5, 40 digits).** Set h(τ) = −(1/12) log(|Δ(τ)|(Im τ)^6) and average it over P_f.
- **(i) Chowla-Selberg/Colmez.** h̄(O_K) + ½L'/L(χ_D, 0) + ¼ log|D| = ½ log 4π = 1.2655121234846… holds for 22
  fundamental D (−3 … −163, class numbers 1–5) with spread 0. (Colmez, *Ann. of Math.* 138 (1993), from memory.)
- **(ii) Conductor dependence.** h̄(O_f) − h̄(O_K) = ½ log f − ½Σ_{p|f}(1−χ(p))(1−p^{−n_p})/((p−χ(p))(1−1/p))·log p holds
  for D ∈ {−3, −4, −7, −8, −23} and f ≤ 30, with max deviation 9·10⁻⁴¹. This is Nakkajima-Taguchi's formula
  (Crelle 419 (1991), from memory; the numerics confirm the formula as written).

So the Arakelov diagonal is ½ log f, a pure position log at split primes, with Q2-type Euler corrections at non-split
primes, plus the s = 0 edge value of L'/L(χ_D, ·). **This is Q2's gap (a) again.** All finite CM cycles have algebraic
archimedean pairings (logs of algebraic numbers and of Γ at rationals, by Lerch). The operator log|η| of Burnol's
H_∞ = log|x| + F⁻¹ log|η| F does not arise. Kühn's arithmetic self-intersection of the Petersson-metrised Hodge bundle
on X(1) is likewise built from ζ'(−1)/ζ(−1), an edge value. (Crelle 2001, DOI 10.1515/crll.2001.043. Title verified on
Crossref; formula from memory.)

With the raw coordinate j (no metric) the diagonal grows like π√|D|·f (cusp proximity). That only shows the metric
matters. It does not create W_∞.

## 3. Sign

**Geometric, compact (PROVED).** The Gram is rank 1 and vanishes on degree zero. Vacuous.

**Geometric, affine (COMPUTED, h2; normalisation T_n/√n; inertia is normalisation-free by Sylvester):**

| N | signature of A = 2σσᵀ − C | A on degree-zero: [λ_min, λ_max] | C on degree-zero |
|---|---|---|---|
| 30 | (1, 29) | [−19.4, −0.0172] | PD |
| 100 | (1, 99) | [−147, −0.00436] | PD |
| 300 | (1, 299) | [−824, −0.00116] | PD |

This is exactly the Hodge-index shape (1, ρ−1), and it persists as N grows. The top of the spectrum approaches 0 like
≈ N^{−1.2}, so the form degenerates.

Argument (CONJECTURED in detail, standard in outline): after a toroidal blow-up S̃ of P¹×P¹ at (∞,∞) that separates the
cusp branches q₁^a = ζq₂^d (ad = n), the strict transforms meet only in Y(1)². S̃ is rational, so NS ⊗ R = H² and the
Hodge index gives signature (1, ρ−1). On degree zero the pairing is −C, and C is the Gram of the projections onto
exceptional curves. It is built from the min(a, b) kernel, i.e. a Brownian covariance, which is positive.

**So the sign exists, it is of Weil's type, and it lives entirely on the toric boundary.** It is the GL2 shadow of Q2's
G_m. Its entries are rational and carry no primes. Its Dirichlet series Σλ(n)n^{−s} = Σ_k(Σ_{a≥k}a^{−s})² has no Euler
product.

**Arithmetic (PROVED + COMPUTED).** Globally the pairing is 0: genus 0, and Faltings-Hriljac (Faltings, *Ann. of Math.*
1984; Hriljac, *Amer. J. Math.* 1985; from memory). Locally, h4 restricts to degree zero (Σ b_f √h_f = 0):
- The archimedean form M_∞ is positive definite, λ_min = 9.36, 8.63, 9.88, 10.69.
- The supersingular finite form alone is negative definite, with almost the same spectrum (9.62, 8.87, 10.05, 10.84 after
  negation).
- The split (Weil) form is indefinite: (pos, neg) = (5,10), (4,7), (11,20), (6,12).

The product formula therefore balances archimedean energy against supersingular intersection. The Weil kernel is a
perturbation of norm ≈ 2–3 inside a form of size ≥ 9, so the sign does not constrain it. The same holds for the
three-fold arithmetic intersection T_{m₁}·T_{m₂}·T_{m₃} over Z. Gross-Keating (*Invent. Math.* 112 (1993) 225–245,
verified on Crossref) show it is supported at supersingular primes, via ternary quadratic forms. Its generating function
is linked to a derivative of a genus-3 Siegel Eisenstein series (Kudla's programme, from memory). That is Eisenstein,
not ζ on σ = ½.

**As N grows (COMPUTED).** Every sign above is stable over the ranges tested. None says anything about Λ.

## 4. Davenport-Heilbronn control (COMPUTED, h2)

DH has no Hecke module, so the test plugs its coefficients a(n) (period 5, κ from weil_arb) into the Hecke relations:

| Gram | ζ | ζ(s−0.3) | L(s, χ₅) real | DH |
|---|---|---|---|---|
| GL1: [a(mn)], N = 60 | (1,0) | (1,0) | (1,0) | (1,1), ±24.95 |
| GL2 Eisenstein: Σ_{d\|(m,n)} d·λ_a(mn/d²)/√mn, λ_a = Σ_{d\|n} a(d)a(n/d)d | (1,0) | – | – | (24,23) |

The sign does fail for DH, and only because multiplicativity is used: a multiplicative eigensystem makes the Gram a
rank-1 square. But ζ(s − 0.3), an Euler product with every zero off σ = ½, passes. **The separation is "Euler product
or not", which is RH-blind.** It is g3's mechanism A in another form. On the prime side, 70.4% of the ℓ² mass of DH's
b(n)n^{−1/2} (n ≤ 2000) lies off prime powers; for ζ the fraction is 3.5·10⁻³². The H¹ sign (Rosati/Petersson) holds
for every coefficient vector, DH's included, because it is a Gram matrix of a positive inner product. It cannot fail for
DH either.

## 5. Relation to σ = ½

For Q2, Σ_k F(k)²k^{−s} = ζ(s)·Σ a_m a_n lcm(m,n)^{−s}. The GL2 analogue is Ramanujan's identity (PROVED, 1916; h2
coefficient check n ≤ 3000, 0 failures):

  Σ σ₁(n)² n^{−s} = ζ(s)ζ(s−1)²ζ(s−2)/ζ(2s−2),

with the general Rankin-Selberg form Σλ_π(n)²n^{−s} = ζ(s)L(Sym²π, s)/ζ(2s). For the unitarily normalised trivial
eigensystem the series is ζ(s+1)ζ(s)²ζ(s−1)/ζ(2s). It diverges up to Re s = 2 because the trivial representation is not
tempered. ζ's zeros enter only through 1/ζ(2s), at Re s = ¼, well inside the divergence region.

The Gram's two-variable series is 2ζ(s)ζ(s−1)·ζ(w)ζ(w−1). So the pairing sees ζ only at the edges of the critical strip:
- the H⁰/H² eigenvalues σ₁, which give ζ(s)ζ(s−1);
- the Eisenstein measure 1/|ζ(1+2it)|²;
- the L'/L(χ, 0) and ζ'(−1)/ζ(−1) edge values.

This is the pattern g3 found on the modular surface: positivity on σ = 1, not σ = ½.

## 6. What would change the verdict

The verdict would rise to HECKE SIGN FOUND only with a Hecke-equivariant polarised object in which ζ is the H¹
eigensystem, not H⁰/H². That needs tempered Satake parameters p^{±it} on a unitary axis, a Λ-carrying split-prime
kernel inside the definite part, and Burnol's log|η| at ∞. The obvious candidates fail in identifiable ways:
- **Unitary Eisenstein series E(z, ½+it).** They are tempered, but they are continuous spectrum, not algebraic cycles,
  and they give ζ(s+it)ζ(s−it): ζ's zeros reappear only shifted.
- **Weight-k forms.** Their H¹ sign gives Ramanujan-Deligne, which is local at each p and says nothing about the zeros of
  L(f, s).

Both are SPECULATIVE as routes.

**Citations.** Web-search quota was exhausted this session. Verified: Gross-Keating (Crossref: Invent. Math. 112,
225–245, 1993) and Kühn (Crossref: Crelle 2001, DOI 10.1515/crll.2001.043, title only); Lauter-Viray (arXiv abstract).
Everything else (Gross-Zagier 1985, Colmez 1993, Nakkajima-Taguchi 1991, Faltings 1984, Hriljac 1985, Deligne 1974, Ihara
1967, Hurwitz-Kronecker, Eichler-Selberg, Ramanujan 1916, Kudla) is cited from memory. The class-number relation,
Eichler-Selberg, Chowla-Selberg/Colmez, the conductor formula and Ramanujan's identity were all confirmed numerically
here, independently of the citations.

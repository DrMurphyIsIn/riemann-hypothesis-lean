# Q2. A polarized-dynamics Hodge index for the discrete Frobenius family

Date 2026-10-12. Scope: G_m ⊂ P¹ over Q with the power maps [n]: z ↦ zⁿ, as a toy model of the discrete part {Ψ(n)} of the
Connes-Consani Frobenius correspondences. Scripts and outputs: `gate2/q2/c1..c4_*.py`.
Labels: PROVED (citation or complete proof here), COMPUTED (derived here, derivation shown, numerics reproducible),
CONJECTURED, SPECULATIVE. conjecture1_proved = False.

## Verdict: INSTRUCTIVE MISMATCH

1. **Globally the Hodge index is vacuous here.** With canonical adelic metrics, every arithmetic intersection number built from
   the graphs Γ_n, the diagonal, and torsion points is 0. The family {[n]} sits entirely in the equality case of
   Yuan-Zhang (§1).
2. **Locally, place by place, Weil's prime kernel appears exactly.** Take the cyclotomic 0-cycles C_n (primitive n-th roots
   of unity), normalized by φ(n)^{-1/2}. Their local pairing at a prime p is supported on pairs (n, np^e) and equals
   Λ(p^e)·p^{-e/2}·c, where c = 1 if p | n and c = (1−1/p)^{-1/2} if p ∤ n. On the S-unit sublattice n ∈ N₀·⟨S⟩ the
   correction disappears, c ≡ 1, and the off-diagonal part is Weil's S-local prime kernel with no error (§2).
3. **The archimedean term is the wrong one.** The product formula forces it to be minus the sum of the finite terms. On the
   sublattice it is the position-space operator diag(log u), up to a constant. Weil's W_∞ is built from Γ'/Γ and grows like
   log|t| in the dual (Mellin) variable. Toy model: "0 = K_∞ + Σ_p K_p". Weil: "Σ_ρ = poles − W_∞ − Σ_p W_p". The toy model
   has no zeros, no poles and no Γ-factor.
4. **The sign is on a different kernel.** Yuan-Zhang/energy positivity holds for the smoothed (Gram) kernel E_r. As r → 1 that
   kernel diverges like log(1/(1−r²))·‖b‖², and this divergence swallows the finite part. The finite part, which carries
   the Λ-kernel, is indefinite in every test (§3).
5. **No continuum.** Real λ acts only on the tropical skeleton (log|z|). The canonical measures and all torsion arithmetic sit
   at the single scaling-fixed point t = 0 of that skeleton (§4).

The gap to Weil, stated exactly:
- **(a)** the archimedean term is diag(log u), not W_∞;
- **(b)** the Euler-factor correction (1−1/p)^{-1/2} off the S-sublattice;
- **(c)** the positivity statement is about E_r, not about the finite part.

## 0. Conventions

Canonical adelic metric on O(1): ‖s(z)‖_v = |s(z)|_v / max(1,|z|_v). Canonical height h(z) = Σ_v log⁺|z|_v, the Weil
height. Canonical measures: μ_∞ is Haar measure on |z| = 1, and μ_p is the Dirac mass at the Gauss point of Berkovich
P¹_{Q_p}. Canonical Green function at every place (Baker-Rumely, *Potential theory on the Berkovich projective line*, AMS
2010, PROVED):
g_v(x,y) = −log|x−y|_v + log⁺|x|_v + log⁺|y|_v.
Local pairing of disjoint 0-cycles: ⟨D,E⟩_v = Σ_{x∈D, y∈E} g_v(x,y). For torsion points log⁺ = 0, so
⟨D,E⟩_v = −Σ log|x−y|_v. The self-pairing is regularized by the canonical tangent metric ‖dz/z‖_v = 1 at |z|_v = 1, which
means the diagonal term is dropped.

## 1. What Yuan-Zhang says for (P¹, [n]) and for the monoid {[n]}

**Theorem (PROVED; Yuan-Zhang, Math. Ann. 367 (2017), arXiv:1304.3538, statement paraphrased, theorem numbers not
re-checked this session).** Let X be projective and normal of dimension d over a number field. Let M̄ be integrable and
L̄₁,…,L̄_{d−1} nef with big generic fibres. If M·L₁⋯L_{d−1} = 0, then M̄²·L̄₁⋯L̄_{d−1} ≤ 0. Equality holds iff M̄ is
numerically a pull-back from the base, under a positivity hypothesis. Dynamical corollary (ibid.): if f and g are polarized
and Prep(f) ∩ Prep(g) is Zariski dense, then the canonical metrics coincide and Prep(f) = Prep(g).

**On P¹ this is the log-energy inequality (PROVED; complete proof).** Every degree-0 integrable M̄ on P¹ is Ō(φ) with φ_v
continuous. Then Ō(φ)² = Σ_v ∫ φ_v dd^c φ_v = −Σ_v I_v(ν_v), where ν_v = dd^c φ_v has mass 0 and I_v is its logarithmic
energy. At ∞, the expansion −log|e^{iθ}−e^{iψ}| = Σ_{k≥1} cos k(θ−ψ)/k gives I_∞(ν) = Σ_{k≥1} |ν̂(k)|²/k ≥ 0 for ν on the
circle. The general Berkovich case is in Baker-Rumely, Ch. 8 (PROVED).

**Claim 1.1 (PROVED, complete proof): every canonical intersection number on P¹×P¹ vanishes.** Let L_i = O(a_i,b_i) carry
canonical metrics. The map F = [2]×[2] has degree 4 and satisfies F*L̄ = L̄^{⊗2}. The projection formula (Zhang 1995,
Yuan-Zhang) gives F*L̄₁·F*L̄₂·F*L̄₃ = deg F · L̄₁L̄₂L̄₃. The left side is 8·L̄₁L̄₂L̄₃ and the right side is 4·L̄₁L̄₂L̄₃, so
the product is 0. Arithmetic intersection numbers depend only on the metrized bundles. The graph Γ_n = div(y₁x₀ⁿ − y₀x₁ⁿ)
carries the canonical metric of O(n,1). Hence Γ̄_n·Γ̄_m·H̄ = 0 and Γ̄_n·Δ̄·H̄ = 0 for all n, m and every canonical H̄.
In particular D̄(f)²·H̄ = 0 for D(f) = Σ f(n)Γ_n.

**Claim 1.2 (PROVED, complete proof): on P¹, degree-0 torsion divisors pair to 0.** A degree-0 divisor D of torsion points
is div(h) for a rational function h over Q. The bundle D̄ − d̂iv(h) = Ō(φ) has φ_v = g_{D,v} + log|h|_v. Its curvature is
dd^c φ_v = (−δ_D + deg D·μ_v) + δ_D = 0. So φ_v is constant on compact P¹, and Ō(φ)² = 0. Every such D̄ lies in the
equality case. For n ≠ m, the global sum Σ_v ⟨C_n, C_m⟩_v = −Σ_v log|Res(Φ_n,Φ_m)|_v vanishes by the product formula.

**Claim 1.3 (PROVED, standard): the monoid adds nothing globally.** Every [n] has the same canonical metric and the same
preperiodic set μ_∞ ∪ {0, ∞}. The Yuan-Zhang rigidity corollary holds trivially. The Arakelov-Zhang pairing
⟨[n],[m]⟩ = 0 (Petsche-Szpiro-Tucker, Trans. AMS 364 (2012)).

**Geometric (generic-fibre) part (COMPUTED).** In NS(P¹×P¹) = Z², Γ_n has class (n,1) under the bidegree convention. This
gives Γ_n·Γ_m = n + m and Γ_n·Δ = n + 1 = #Fix([n]) on P¹. These are the point counts of P¹ "over F₁" with Frobenius of
degree n. There is no H¹, and the Hodge index on Z² reduces to AM-GM.

**Numbers that do appear (COMPUTED; c1, c3):**

| quantity | value | status |
|---|---|---|
| canonical self-intersection Ō(1)² on P¹, height of P¹×P¹ | 0 | PROVED (Claim 1.1) |
| h(torsion point), m(Φ_n), m(y − xⁿ) (height of Γ_n) | 0 | PROVED (Kronecker; Jensen) |
| ⟨μ_n, μ_m⟩_∞ (all n-th against all m-th roots) | −gcd(n,m)·log lcm(n,m) | COMPUTED, error 1e-14 for n,m < 25 |
| ⟨C_n, C_m⟩_∞, n < m | −log\|Res(Φ_n,Φ_m)\| = −φ(n)Λ(m/n) if m/n is a prime power, else 0 | PROVED (Apostol 1970); 1770 pairs checked |
| ⟨C_n, C_n⟩_∞ (regularized) | −log\|disc Φ_n\| = −φ(n)(log n − Σ_{p\|n} log p/(p−1)) | PROVED (standard); n < 80 checked |
| ⟨C_n, C_m⟩_p | +v_p(Res)·log p, so supported on m/n = p^e | PROVED (same) |
| m(1+x+y), height of a non-torsion line | (3√3/4π)·L(2,χ₋₃) = 0.3230659472… | PROVED (Smyth 1981); matched to 25 digits |

Derivation of the first kernel row. Fix ξ ∈ μ_m. Then Π_{ζ∈μ_n, ζ≠ξ}(ξ−ζ) equals ξⁿ − 1 if ξ ∉ μ_n. It equals the
derivative nξ^{n−1} if ξ ∈ μ_n. As ξ runs over μ_m, ξⁿ covers μ_{m/g} exactly g times, where g = gcd(n,m). So the sum is
g·log(m/g) + g·log n = g·log lcm(n,m). The g·log n piece is |[n]'| = n at the archimedean place. By the product formula it
equals −Σ_p log|n|_p.

**Relations to ζ, log π, Γ'/Γ and the explicit formula.**
- **Γ'/Γ and log π (COMPUTED/PROVED).** With canonical metrics, neither Γ'/Γ nor log π appears in any number above. Harmonic
  numbers appear only after switching to Fubini-Study metrics (Bost-Gillet-Soulé: h_FS(P¹) = 1/2).
- **ζ appears only through its pole (COMPUTED).** Write ν = Σ a_n μ_n/n and F(k) = Σ_{n|k} a_n. Then
  Σ_k F(k)²k^{−s} = ζ(s)·Σ_{n,m} a_n a_m lcm(n,m)^{−s}. At s = 1 this is the energy, and it diverges through the pole of ζ.
  Positivity holds only for real s > 1, where it is a sum of squares. This structure is the Bost-Connes partition function
  ζ(β) (Bost-Connes 1995, PROVED). Connes-Consani-Marcolli (arXiv:0806.2401) obtain the BC system from exactly this tower
  μ_∞ ⊂ G_m with [n]; that citation was not re-verified this session.
- **Explicit formula, diagonal only (PROVED).** The regularized self-pairing (1/φ(n))·log|disc Φ_n| is the log root
  discriminant of Q(ζ_n). By the conductor-discriminant formula it equals (1/φ(n))·Σ_χ log f_χ. Each log f_χ is given by
  Weil's explicit formula for L(s,χ): a Γ'/Γ term plus a sum over zeros of L(s,χ) plus prime terms (Weil 1952;
  Odlyzko-Poitou bounds). Zeros and Γ'/Γ therefore enter through a single-object diagonal quantity, and only for Dirichlet
  L-functions. This matches the survey's "separating principle".
- **L-values through Mahler measure (PROVED).** L-values appear only as heights of non-torsion subvarieties, such as Smyth's
  line. Zhang's theorem (Ann. of Math. 1995; the Bogomolov property for G_m^n) says these heights are strictly positive
  exactly off torsion cosets. The graphs Γ_n are subtori, so they have height 0.

## 2. Comparison with the arithmetic site, and the kernel of D(f)

**Structure (PROVED facts, SPECULATIVE identification).** The torsion of G_m is μ_∞ ≅ Q/Z = A_f/Ẑ, and N^× acts on it by
[n]. That is the Bost-Connes Hecke pair. The arithmetic site is the topos N̂^× with points Q*_+\A_f/Ẑ^× (Connes-Consani,
arXiv:1405.4527, PROVED). The two use the same monoid on different quotients of A_f: additive Ẑ versus multiplicative Ẑ^×.
Both lack R*_+. The toy model is a reasonable model of the **finite-adelic, discrete** piece of the site. It cannot model
the scaling part (§4).

**Graphs alone give an additive kernel, not a multiplicative one (COMPUTED).** Γ_n ∩ Γ_m ∩ G_m² = {x^{n−m} = 1} ≅ μ_{|n−m|}.
In characteristic p with Frobenius F, the analogue is Γ_{F^a} ∩ Γ_{F^b} = q^b·Fix(F^{a−b}), because F^b is purely
inseparable. In characteristic 0, [m] is étale. The "multiplicity m" is spread into |n−m| = m·(n/m − 1) distinct points.
The intersection therefore depends on n − m, not on n/m. Its arithmetic is the energy |n−m|·log|n−m| of μ_{|n−m|}, which
has no Λ. Graph-on-graph intersection is the wrong construction in characteristic 0.

**The right construction (COMPUTED): let the correspondences act on the base point and pair the results.**
Set D(f)*[1] = Σ f(n)[n]*δ₁ = Σ f(n)μ_n = Σ_d (Σ_{d|n} f(n))·C_d. In the basis b_d of ν = Σ_d b_d·C_d/√φ(d), the
archimedean regularized energy I_reg(ν) = Σ_{ζ≠ξ} −log|ζ−ξ|·ν(ζ)ν(ξ) is bᵀMb with

  M[n,n] = −(log n − S(n)),   S(n) = Σ_{p|n} log p/(p−1),
  M[n,np^e] = −Λ(p^e)·p^{−e/2}·c(n,p),   c = 1 if p | n,   c = (1−1/p)^{−1/2} if p ∤ n,

and zero otherwise. The value of c follows from φ(np^e)/φ(n) = p^e if p | n and p^{e−1}(p−1) if p ∤ n. The p-adic matrix
M_p has the opposite sign and only the p-entries, and M + Σ_p M_p = 0.

**Comparison with Weil (COMPUTED).** For a discrete test function h = Σ b_n δ_{log n} with g = h∗h̃, Weil's prime side is
P(b) = 2Σ_n Σ_{k=p^e} Λ(k)·k^{−1/2}·b_n b_{nk}. The off-diagonal of −M is P twisted by c, and the p-part M_p is the
c-twisted W_p.

**Exact on S-units (COMPUTED, c4; error 1.8e-15).** Fix a finite set S of primes and N₀ = Π_{p∈S} p. Restrict to n = N₀u
with u an S-unit. Then

  M = −(log N₀ − S(N₀))·I − diag(log u) − P_S,

where P_S is Weil's S-local prime kernel with no correction. Checked for N₀ = 6 (52 units) and N₀ = 30 (123 units).

**How far it is from Weil (COMPUTED, c2).** On generic support c ≠ 1. On 500 random log-scale bump functions with
b_n = h(log n) and n ≤ 1000:
- corr(P, P_c) = 0.9991;
- the median relative deviation |P_c − P|/|P| is 0.196;
- the operator norm of the c-correction is 0.49 at N = 30 and 0.63 at N = 1000.

The diagonal dominates the prime part. For those same bumps, the diagonal term / ‖b‖² lies in [−5.71, 0] and P/‖b‖² lies in
[−0.72, 1.28].

## 3. Sign

**What the Hodge index gives (PROVED, complete proof).** Smooth ν by the Poisson kernel at radius r < 1. Then
E_r(a) = Σ_{k≥1} r^{2k}F(k)²/k ≥ 0, a sum of squares. This is −Ō(φ_r)² from §1. In closed form,

  E_r(a) = Σ_{n,m} a_n a_m · (−log(1 − r^{2·lcm(n,m)}))/lcm(n,m).

So the matrix [−log(1−r^{2·lcm})/lcm] is positive semidefinite for every r ∈ (0,1). The closed form matches the series to 10
digits (c2(i)).

**Translation to the kernel (COMPUTED).** As r → 1, −log(1−r^{2L})/L = (log(1/(1−r²)) − log L)/L + o(1). Hence

  E_r = log(1/(1−r²))·A + M_ν + o(1),

with A = [1/lcm] = Σ_ζ ν(ζ)² ≥ 0 and M_ν = [−log lcm/lcm]. In the C-basis, A = I exactly and M_ν = M. The positivity
therefore reads

  M + T·I ⪰ 0 for T ≥ T_N := −λ_min(M_N).

That is no constraint on M itself, because A is never 0 on a nonzero ν. This is the toy version of the problem Connes faces:
D(f)·D(f) needs a regularized self-intersection of the diagonal. Here the regularization is the divergent term
log(1/(1−r²))·‖b‖².

**The finite part has no sign (COMPUTED, c2).** In the table, (+/−) counts the positive and negative eigenvalues of M_N.

| N | λ_min(M_N) | λ_max(M_N) | (+/−) | log N |
|---|---|---|---|---|
| 30 | −4.51 | 2.13 | 4/26 | 3.40 |
| 100 | −6.39 | 2.81 | 6/94 | 4.61 |
| 300 | −8.11 | 3.46 | 10/290 | 5.70 |
| 1000 | −10.01 | 4.18 | 15/985 | 6.91 |

The fit is T_N ≈ 1.57·log N − 0.83. The positive eigenvectors live on small n such as {1, 2, 3, 6}, where the diagonal is
small and the −Λ off-diagonal dominates. The matrix stays indefinite
on the degree-zero subspace Σ b_n√φ(n) = 0: at N = 300 its eigenvalues span [−6.81, 3.45]. Random tests: 2000 random
windows in [1,300] all gave I_reg < 0, and 98.2% of 500 log-bumps gave I_reg < 0. In both cases the cause is the
−diag(log n) term, not the prime kernel. No natural primitive subspace was found on which M has a sign.

**Consequence.** Yuan-Zhang's sign is real, but in this model it applies only to E_r. Its content at r → 1 is
"‖b‖²-divergence beats everything". It implies nothing about the Λ-kernel. The global form, where a Hodge index would bite,
is identically 0 (Claims 1.1 and 1.2).

## 4. The continuous family

**What fails (PROVED, elementary).** z ↦ z^λ is not algebraic or single-valued on G_m for λ ∉ Z. On Berkovich G_m^an at every
place, the retraction τ = log|z|_v onto the skeleton R is equivariant: τ∘[n] = n·τ. Scaling by λ ∈ R*_+ extends to the
skeleton. This is the tropical/R_max side where Connes-Consani's Ψ(λ) live.

But the canonical measure μ_v pushes forward to δ₀ on the skeleton, and the point t = 0 is fixed by every scaling. All
torsion points, all Λ-information (resultants) and the whole energy pairing live in the fibre over t = 0. That fibre is the
unit circle at ∞ and the Gauss point's residue curve at p. Only integers act there, through characters k ↦ nk of U(1) or of
the residue torus. The continuous scaling acts trivially on the support of every canonical object.

**Limit along the composition law (COMPUTED/argued).** The toy kernel M[n,m] is nonzero off the diagonal only when m/n is a
prime power. It has no limit as a function of log(m/n). This is not by itself a defect: Weil's prime side is also a sum of
point masses at log p^e. In Weil's functional the absolutely continuous part comes from W_∞ and the poles. The discrete
model reproduces the singular part, up to c, and nothing in the [n]-dynamics generates the continuous part.

**So the continuum needs the archimedean place in a form the toy model lacks (COMPUTED + SPECULATIVE).** At ∞ the toy model
offers U(1) with Haar measure and the 1/k Dirichlet form. Weil needs R*_+ scaling on L²(R), where W_∞ is the distributional
trace (Connes math/9811068; Meyer math/0311468, PROVED).
- **COMPUTED.** On the S-sublattice the toy's archimedean operator is diag(log u), multiplication by the position x = log u.
- **PROVED, standard.** W_∞ in Mellin form is multiplication by ½·Re ψ(1/4 + it/2) − ½·log π ~ ½·log|t| in the dual variable
  t.
- **SPECULATIVE.** The two are Fourier-dual "log" operators: position log x against frequency log|t|, the pair that appears
  in Connes-Moscovici's prolate picture. The gap would then be a duality swap, plus the O(1/t) difference between ψ and
  log, plus the missing pole terms. This is untested.

## 5. Summary of the gap, and what would change the verdict

| ingredient | toy model (G_m, [n]) | Weil / Connes square |
|---|---|---|
| global pairing | identically 0; equality case of Yuan-Zhang (PROVED) | s(f,f), expected ≥ 0 iff RH |
| p-local term | c-twisted Λ(p^e)p^{−e/2}; exact on S-units (COMPUTED) | W_p, the same kernel |
| ∞ term | −Σ_p (p-terms) by the product formula; diag(log u) on S-units (COMPUTED) | W_∞ from Γ'/Γ, ~ log\|t\| in Mellin |
| diagonal (k = 1) | log root discriminant of Q(ζ_n); carries ramified p-terms (PROVED) | no prime terms at k = 1 |
| scaling invariance | broken by diag(log n) and c (COMPUTED) | invariant under Q*_+ and R*_+ |
| sign | E_r ⪰ 0 only; finite part indefinite, T_N ~ 1.57·log N (COMPUTED) | conjectural positivity of s(f,f) |
| continuum | none; R*_+ fixes the support of μ_v (PROVED) | Ψ(λ), λ ∈ R*_+ |

**Upgrade to FOOTHOLD would need (CONJECTURED as a target, not as a statement):** an adelic Green function at ∞ on a space
where R*_+ acts nontrivially on the support of the canonical measure. Its local pairing of the normalized torsion orbits
would have to replace diag(log u) by W_∞ while keeping the p-adic terms (which are already exact on S-units) and some
Yuan-Zhang-type sign. Candidates: the adele-class-space completion of this toy model, or Wagner's stack of norms (assessment §4).

**Not done.** No function-field (Carney / Carlitz) analogue was computed. Yuan-Zhang theorem numbers and the
Connes-Consani-Marcolli citation were not re-checked against the PDFs.

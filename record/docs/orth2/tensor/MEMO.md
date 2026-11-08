# MEMO (tensor gate G-T, ORTH-2): Deligne's Weil I tensor-power mechanism has no Spec ℤ analogue inside class T

2026-11-05. Track tensor, one memo. Lead file PREREG_LEAD.md 6a261795; my PREREG.md **736283b0** (mtime 19:14:56, before every
result below; numerics.py 3f1be408 and numerics.out ada45775, both mtime 19:20:46). conjecture1_proved = False. Nothing here is progress on RH.
Scored against KT-ORTH2 (IN FORCE, orth2/PLAN.md 8922611a §3 = KT-ORTH1 v2 items 0–8 + 4′/6′/6″).
**Revision (2026-11-05, after bb REVIEW_ORTH2_TENSOR 269803e2):** G-1 (the registered (L2) cannot be passed, so it is replaced by the
corrected test in PREREG_AMEND2.md; T₀ now closes on Theorem B's bound, which is uniform in k AND γ), A-1 ((L1) on T \ T₀ moved to
OPEN), B-1 (the claim "only route is Hadamard" is deleted; Vinogradov–Korobov is named; the k-cap holds for any growth input), and
S-1 and nits. Pre-edit copies: MEMO_8125887c.md, MEMO_410c96f9.md. PREREG.md 736283b0 is unchanged.

## 0. Verdict

**Gate G-T: NO. No live family.** Sub-class T₀ closes for both tests. (L1), the Landau / first-singularity test, closes by Theorem A
(the pole at s = 1 is σ_c at every t). The k → ∞ test closes in its corrected form (PREREG_AMEND2: w_∞(γ)·log γ unbounded in γ) by
Theorem B's bound w_k(γ) ≤ κ/(C_H log(γ+2)), which is uniform in k AND γ, and by Theorem B′. With the Hadamard input, every T₀ family
yields a zero-free region of the classical (de la Vallée Poussin) shape β < 1 − κ/(C_H log(|γ|+2)), with κ ≤ 3/2 − √2 = 0.0858
(twist-free) or κ < 1 (twisted). The k-cap κ ≤ (1 − 1/√2)² does not depend on the growth input (§4): a Vinogradov–Korobov input changes
the t-shape, not the k-dependence. The k → ∞ limit does not improve the region, and for the Fejér = Sym^k E_t × Sym^k E_t family κ_k → 0 like (√2−1)²/k (CERTIFIED for k ≤ 64, §4).
The Weil I step with no analogue over Spec ℤ is named in §2: Landau's lemma bounds LOCAL Frobenius eigenvalues by the GLOBAL pole
(Deligne (3.5)–(3.6), read at source), and the Lefschetz-pencil dictionary (5.12) makes the zeros of the fibre's zeta into local
eigenvalues of a sheaf on the base. Over Spec ℤ the zeros of ζ are global, every local factor in class T is ζ's own (eigenvalue 1),
so Landau's conclusion is a tautology. The second missing ingredient is rationality with known poles (Deligne (3.7)). Over ℤ the
passage from Re s > 1 into the strip goes through a growth input (the Hadamard product, or Vinogradov–Korobov bounds near σ = 1). Each
charges a per-unit-exponent penalty E(γ) that scales with the exponent mass, so the k → ∞ limit gains nothing. (Derived sign lost):
the construction avoids neither (i) nor (ii) (§5). OPEN (§7): class T \ T₀ for (L1) (bb A-1) and for the k → ∞ test.

## 1. Objects (item 0) and labels (item 1)

Class T, T₀ as in PREREG §1 (not restated; (T1)–(T4), (T0.1)–(T0.3)). Notation for T₀: L_t(s) = ζ(s)^{c_0} Π_{j≥1}
[ζ(s+iτ_j t) ζ(s−iτ_j t)]^{c_j/2} · Π_j L(s ± iτ′_j t, χ_j)^{d_j/2} · G(s), c_j, d_j ≥ 0, so that for real σ
  −L_t′/L_t(σ) = c_0(−ζ′/ζ)(σ) + Σ_{j≥1} c_j Re(−ζ′/ζ)(σ+iτ_j t) + Σ_j d_j Re(−L′/L)(σ+iτ′_j t, χ_j) + (−G′/G)(σ).    (1.1)
Twist-free members have log L_t(s) = Σ_n Λ(n)/log n · P(t log n) n^{−s} with P(θ) = c_0 + Σ_{j≥1} c_j cos(τ_j θ).
(T4) PROVED: E_t = E(·, 1/2+it) has Satake parameters p^{±it}, so L(s, Sym^k E_t) = Π_{a=0}^{k} ζ(s + i(k−2a)t) and
L(s, Sym^k E_t × Sym^k E_t) = Π_{a,b} ζ(s + 2i(k−a−b)t) = Π_{|m|≤k} ζ(s+2imt)^{k+1−|m|}: the Fejér family at 2t (one family, two
names; its Dirichlet coefficients are non-negative because the Fejér kernel is ≥ 0).
Labels used: CITED-READ = Deligne 1974 (numdam PMIHES_1974__43__273_0, OCR text read this session; §3 pp. 283–285, (5.12) p. 294,
§7 pp. 298–301) and Milne, Lectures on Étale Cohomology (jmilne.org LEC.pdf, Thm 30.6, Lemmas 30.8–30.11, Lemma 33.3, and the
Deligne–Gowers transcript on the last page). CITED-RECORD as in PREREG §0. CERTIFIED = numerics.out (Arb balls).

## 2. The Weil I mechanism at source, and the step without analogue (lead's deliverable)

**Deligne (3.2)** (CITED-READ p. 284): F₀ a lisse ℚ_ℓ-sheaf on U₀ ⊂ ℙ¹ over F_q with (i) a non-degenerate alternating form
ψ: F₀ ⊗ F₀ → ℚ_ℓ(−β), (ii) image of π₁(U, u) open in Sp(F_u), (iii) det(1 − F_x t, F₀) ∈ ℚ[t] for every closed x. Then F₀ has
weight β (every local eigenvalue has |α| = q_x^{β/2}). Proof steps as printed:
  (3.3) for the 2k-th tensor power, (d/dt) log det(1 − F_x t, ⊗^{2k}F₀)^{−1} has positive rational coefficients, since
        Tr(F_x^n, ⊗^{2k}F₀) = Tr(F_x^n, F₀)^{2k} is a positive rational by (iii) [real coefficients ⇒ even powers ≥ 0: Rankin];
  (3.4) the local factors det(1 − F_x t^{deg x}, ⊗^{2k}F₀)^{−1} have positive rational coefficients;
  (3.5) **Landau's lemma in Deligne's form**: for f = Π f_n with f_n of constant term 1 and non-negative real coefficients, "le
        rayon de convergence absolue de f_n est au moins égal à celui de f. Si f = Σ a_n, on a en effet a_{n,·} ≤ a_·" [termwise
        domination of each local factor by the global series];
  (3.6) if f and the f_n are Taylor expansions of meromorphic functions, inf{|z| : f(z) = ∞} ≤ inf{|z| : f_n(z) = ∞}
        [= the global first pole bounds every local first pole];
  (3.7) invariant theory (H. Weyl, Classical Groups VI §1): the π₁-coinvariants of ⊗^{2k}F are the Sp-coinvariants, spanned by
        the products of ψ over pairings, so H²_c(U, ⊗^{2k}F) = ℚ_ℓ(−kβ−1)^N, and with H⁰_c = 0 (U affine) formula (1.14.3) gives
        Z(U₀, ⊗^{2k}F₀, t) = det(1 − Ft, H¹_c)/(1 − q^{kβ+1}t)^N: "le développement en série de Taylor d'une fonction rationnelle
        n'ayant de pôle qu'en t = 1/q^{kβ+1}. Nous utiliserons seulement le fait que les pôles sont de valeur absolue q^{−kβ−1}
        dans C." Then 1/α^{2k deg x} is a pole of the local factor, so by (3.4) and (3.6) |α| ≤ q_x^{β/2 + 1/2k}; "Faisant tendre
        k vers l'infini, on trouve |α| ≤ q_x^{β/2}", and ψ gives the reverse (q_x^β/α is an eigenvalue).
**The fibre-to-base dictionary** (5.12) p. 294 (CITED-READ): "Faisons varier X₀ dans un pinceau de Lefschetz d'hypersurfaces
... (3.2) fournit la conjecture de Weil pour toutes les hypersurfaces du pinceau, en particulier pour X₀": the zeros of the zeta
function of the FIBRE X₀ are the local Frobenius eigenvalues of the sheaf R^{n−1}f_*ℚ_ℓ at the point of the base over which X₀ sits
(Milne Example 30.7: det(1 − F_x t | E_x) = det(1 − Ft | H^d(Y(x), ℚ_ℓ))). Weil I then uses a SECOND k → ∞: (7.3) p. 301:
α^k is an eigenvalue on H^{kd}(X^k) (Künneth), (7.1) for X^k gives q^{kd/2 − 1/2} ≤ |α^k| ≤ q^{kd/2 + 1/2}, "Faisant tendre k vers
l'infini, on trouve (7.2)" |α| = q^{d/2}.
**Deligne's own description** (Milne LEC p. 200, transcript of the 2013 Abel call, CITED-READ): "he was using a result of Landau —
the idea was that when you had a product defining a zeta function you could get information on the local factors out of
information on the pole of the zeta function itself. The poles were given in various cases quite easily by Grothendieck's theory."

**The step with no analogue over Spec ℤ (named).** Two, in order of depth; the lead's third candidate is the mechanism of the second.
  (N1) **Landau's lemma runs local ← global, and the dictionary (5.12) makes the zeros local.** (3.5)/(3.6) bound a LOCAL first
       pole by the GLOBAL first pole. The quantity Weil I wants bounded (an eigenvalue on H^n of the fibre, i.e. a zero of the fibre's
       zeta) becomes a LOCAL eigenvalue of a sheaf on the base, and the GLOBAL pole of that sheaf's L-function is known. Over Spec ℤ
       the object to be bounded, a zero ρ of ζ, is GLOBAL, and in class T every local factor is ζ's own (1 − p^{−s−a})^{−c} or a
       Dirichlet L's: local eigenvalues p^{−a}χ(p), known in advance. Landau's conclusion in class T is "each local factor converges
       where the global series does", i.e. p^{−1} < 1 (Theorem A, §3): a tautology. There is no base, no sheaf, no stalk whose
       Frobenius eigenvalues are ζ's zeros; this step cannot even be formulated inside class T (and the record has no object outside
       class T supplying it: CORE (Sign source over Z)).
  (N2) **Rationality with known poles, (3.7).** "Nous utiliserons seulement le fait que les pôles sont de valeur absolue q^{−kβ−1}" (OCR garbled; reading from t = 1/q^{kβ+1}):
       the global half-plane of holomorphy is read off EXACTLY, so the bound |α|^{2k} ≤ q_x^{(kβ+1) deg x} carries a fixed additive
       cost 1 against an exponent that scales with k. Over ℤ, ζ(s) is not rational in any p^{−s}. The passage from the half-plane of
       convergence Re s > 1 into the strip needs a growth input, and each known one charges a penalty E(γ) per unit of exponent mass:
       - the Hadamard product, E = C_H log(|t|+2), from the archimedean Γ′/Γ ≍ log t and the ≍ log t zeros per unit height (the
         lead's "finitely many vs infinitely many eigenvalues");
       - Vinogradov–Korobov growth bounds near σ = 1, which give a better t-shape.
       In every case the exponent mass at the zero's shift and the penalty mass scale TOGETHER with k (Theorem B and its
       input-independent cap, §4), so the k → ∞ limit gains nothing.
  The Künneth step (7.3) has the literal ℤ-analogue ζ(s)^k: pole order and every zero multiplicity scale by k, nothing moves; the
  additive 1/2 that (7.3) beats is a cohomological-degree offset (H^d inside H^{kd}) that ζ^k does not have. This is (Derived sign
  lost) (i) in its purest form: multiplicativity makes the tensor power weight-blind.

## 3. Theorem A (class T; the test (L1)): Landau proper never sees a zero of ζ

**Lemma A0 (PROVED).** ζ has no real zeros in (0, 1): for 0 < σ < 1, η(σ) = Σ(−1)^{n−1}n^{−σ} > 0 (alternating, terms decreasing to
0) and ζ(σ) = η(σ)/(1 − 2^{1−σ}) with 1 − 2^{1−σ} < 0, so ζ(σ) < 0. On σ > 1, ζ(σ) > 0 (Euler product); σ = 1 is the pole; the real
zeros of ζ are exactly −2, −4, … (CITED standard; PROVED here only what is used: no real zero in (0,1]).
**Lemma A1 (Landau; CITED standard, Deligne (3.5)–(3.6) is the power-series form).** A Dirichlet series with non-negative
coefficients has a singularity at its abscissa of convergence σ_c (real).
**Theorem A (PROVED for T₀; the general-T part is a partial result, with its fitted case OPEN per bb A-1).** Let L be a non-trivial member of class T with shifts a_i = α_i + iτ_i t, t free, exponents and τ_i fixed
without the zeros (T3). The real singularities of L lie in
  S_ℝ = {1 − α_i : τ_i t = 0, c_i ∉ ℤ_{≤0}} ∪ {ρ − a_i ∈ ℝ : ρ a non-trivial zero of ζ, c_i ∉ ℤ_{≥0}} ∪ {ρ_χ − b_j ∈ ℝ} ∪ {shifted trivial
  zeros} ∪ {real singularities of G, at (1 − a)/m and at real points (ρ − a)/m},
and σ_c = max S_ℝ. A point ρ − a_i is real iff τ_i t = γ (Lemma A0: Im ρ = γ ≠ 0). For every t outside the countable set
{γ/τ_i : ζ(ρ) = 0, τ_i ≠ 0} no zero of ζ contributes a real singularity, so (L1) FAILS. On that set the family is specialised to the
zero. (T3) as registered ALLOWS that specialisation, so it is NOT excluded as KT1 (bb A-1; my earlier "fitted choice, KT1" contradicted
the registered class). For general class T the fitted case is OPEN (§7 O5). In sub-class T₀ the fitted case also fails (L1): by (T2) for all t the prime
coefficient a(p) = P(t log p) ≥ 0 for all t, so P ≥ 0 and its mean c_0 > 0 unless P ≡ 0; hence s = 1 is a real pole-type singularity
and σ_c = 1 > β for every zero: the pole wins. ∎
Remark (what Landau DOES see over ℤ). ζ_K = ζ·L(χ_D) has non-negative coefficients and Landau's lemma gives L(1, χ_D) ≠ 0 and
Landau's one-real-zero theorem for ζ(s)L(s,χ₁)L(s,χ₂)L(s,χ₁χ₂): REAL zeros of Dirichlet L-functions (the {ρ_χ − b_j} member of S_ℝ).
This is the genuine Spec ℤ shadow of (N1): the only zeros Landau sees are real ones, and ζ has none in the strip (Lemma A0).
Outside G-T (zeros of L(χ), not of ζ); recorded, not pursued.

## 4. Theorem B (sub-class T₀; the test (L2)): the k → ∞ limit yields the classical shape with an absolute cap

**Inputs (CITED-RECORD wall1/B/amplification.md:253–266 states them in the same form; standard, Davenport ch. 15–16; the
constants are not re-derived here).** For 1 < σ ≤ 2, |t| ≥ 2, any set S of zeros:
  (H1) Re(−ζ′/ζ)(σ+it) ≤ −Σ_{ρ∈S} Re 1/(σ+it−ρ) + C_H log(|t|+2);   (H0) −ζ′/ζ(σ) ≤ 1/(σ−1) + C_0;
  (Hχ) Re(−L′/L)(σ+it, χ) ≤ C_H log(q(|t|+2)) (χ non-principal, all zeros dropped, each with Re 1/(s−ρ_χ) > 0).
**Theorem B (PROVED from (1.1), (H0), (H1), (Hχ), (T0.3); it concerns the Hadamard input).** Let L_t ∈ T₀, ρ = β + iγ a zero of ζ with γ ≥ 2, and j ≥ 1 with τ_j ≠ 0
and c_j > c_0 (if no such j, the inequality (1.1) yields nothing: w = 0). Specialise t = γ/τ_j, keep in (H1) only the zero ρ at the
shift iτ_j t (Re 1/(σ+iγ−ρ) = 1/(σ−β)), drop all other zeros. (1.1) ≥ 0 gives
  c_j/(σ−β) ≤ c_0/(σ−1) + Pen,   Pen := c_0 C_0 + C_H[Σ_{i≥1} c_i log(|τ_i|t+2) + Σ_i d_i log(q_i(|τ′_i|t+2))] + C_G,
and with σ − 1 = λ(1−β), optimising λ (λ = √c_0/(√c_j − √c_0)), the derived region is
  1 − β ≥ w := (√c_j − √c_0)² / Pen.                                                                                   (4.1)
Since Pen ≥ C_H c_j log(γ+2) (the j-th factor's own penalty, |τ_j| t = γ),
  w ≤ (1 − √(c_0/c_j))² / (C_H log(γ+2)) < 1/(C_H log(γ+2)),                                                            (4.2)
for EVERY member of T₀ and every k: the shape 1 − κ/(C_H log(|t|+2)) with κ < 1 (bb's nit: the shape named; constant only improvable).
Twist-free members: (T2) for all t gives P ≥ 0, and ∫₀^{2π} P(θ)(1 − cos τ_jθ) dθ/2π ≥ 0 (for τ_j in the frequency set) gives
c_j ≤ 2c_0, so κ ≤ (1 − 1/√2)² = 3/2 − √2 = 0.0858 (4.3). The DEGREE of P and the number k of tensor factors enter only through Pen
(more penalty) and through c_j ≤ 2c_0 (fixed cap): the k → ∞ limit cannot beat (4.2)–(4.3). ∎
**Closure of T₀ for the k → ∞ test (bb G-1).** (4.2) is uniform in k AND γ: w_∞(γ) := lim sup_k w_k(γ) ≤ 1/(C_H log(γ+2)), so
w_∞(γ)·log γ ≤ 1/C_H is bounded. T₀ therefore FAILS the corrected test of PREREG_AMEND2 (w_∞(γ)·log γ unbounded as γ → ∞), which a
success (w_∞ → 1/2) would pass. The closure rests on this bound, not on the (L2) wording in PREREG §2, which nothing could pass.
**Input-independent k-cap (bb B-1; PROVED).** Replace (H1) by any upper bound of the form
Re(−ζ′/ζ)(σ+iγ) ≤ −Re 1/(σ+iγ−ρ) + E(γ, σ) that keeps the zero ρ and charges a penalty E per unit exponent. Examples are the Hadamard
bound, E = C_H log(γ+2), and the local Vinogradov–Korobov-type bounds near σ = 1, whose E is smaller in γ. The j-th factor, with exponent
c_j at height γ, contributes at least c_j·E to Pen. The same optimisation in λ then gives w ≤ (1 − √(c_0/c_j))²/E(γ). The cap
(1 − √(c_0/c_j))² ≤ (1 − 1/√2)² comes from P ≥ 0 alone (c_j ≤ 2c_0), so it holds for any growth input of this form and every k.
A better input buys a better t-shape (VK: 1 − c(log γ)^{−2/3}(log log γ)^{−1/3}, CITED-RECORD wall2/F2/ladder.md rung Z3). It never buys
a k-gain. By Theorem B′, any gain beyond width ≍ 1/log t must use an input that Beurling systems lack. VK's integer exponential sums are
such an input, and what they buy is the t-shape. Scope: inputs that are not of this per-zero, per-unit-penalty form (density or
large-value arguments) are outside Theorem B and are governed by (Phase)/(Precision).
Where the loss is, exactly: (H1) is the Hadamard product −ζ′/ζ(s) = 1/(s−1) − Σ_ρ 1/(s−ρ) + ½Γ′/Γ(s/2+1) + const (exact), so
(1.1) ≥ 0 is EQUIVALENT to Σ_ρ Σ_i c_i Re 1/(σ+iτ_it−ρ) ≤ c_0/(σ−1) + Σ_i c_i Re[1/(σ+iτ_it−1) + ½Γ′/Γ(…)] + …: a weighted
zero density bounded by pole + archimedean. The one lossy step is dropping the other zeros, whose only unconditional lower bound
is 0 (σ > 1 > β′); a positive lower bound would need their real parts, i.e. what is to be proved. The single-zero argument of
wall1/B:264–266, now with the k-uniform cap.
**Numerics (CERTIFIED, numerics.out ada45775; PREREG §5 (n1)).** κ(P) := (√c_1 − √c_0)²/Σ_{i≥1}c_i (the value of (4.1)·C_H log γ
in the limit where only the log-penalties count): dlVP (3,4,1): κ = 0.0143594; Fejér/Sym^k×Sym^k (c_0 = k+1, c_1 = 2k,
Σ = k(k+1)): κ_1 = 0 (c_1 = c_0: no region), κ_2 = 0.011966, κ_3 = 0.016837, κ_4 = 0.017544, κ_5 = 0.016936, κ_8 = 0.013889,
κ_16 = 0.0086485, κ_32 = 0.0048172, κ_64 = 0.0025413; k·κ_k → (√2−1)² = 0.17157. Ball-vs-ball: κ_k < 3/2 − √2 for 2 ≤ k ≤ 64,
maximum at k = 4, strictly increasing k = 2..4, strictly decreasing k = 4..64.
**Reported as registered.** PREREG P2 predicted "w_k(γ) log γ DECREASES in k (like 1/k)". Outcome: the 1/k decay and the cap hold;
the monotonicity is FALSE for k < 4 (κ rises from k = 2 to its maximum at k = 4, the tensor-power family's best member being Sym⁴ × Sym⁴,
then decays). The deviation does not touch the verdict (the cap (4.2)–(4.3) is uniform in k); it is recorded as a failed sub-prediction.
**Theorem B′ (shared positivity; PROVED modulo the DMV citation).** For a twist-free T₀ family with kernel P ≥ 0 and any Beurling
system 𝒫 with Λ_𝒫 ≥ 0, the Beurling analogue L_{t,𝒫} = exp(Σ Λ_𝒫(n)/log n · P(t log n) n^{−s}) has non-negative coefficients, so every
T₀ non-negativity statement (all k, all t) holds for ζ_𝒫. The DMV system has such a ζ_𝒫 with zeros on σ = 1 − a/log(|t|+2)
(CITED-RECORD wall2/F2/ladder.md:225–230, Broucke §6.2 CITED-READ there; wall2/F2:74 "DMV satisfies dlVP"). Hence no argument whose
ζ-inputs are (T₀ positivity for all k) plus properties shared with ζ_𝒫 (continuation into the region of those zeros, Λ ≥ 0) can force
Re ρ ≤ 1/2 + o(1), or anything beyond width ≍ 1/log t. This is closure rule (i) BDR-deletion applied to the whole class (bb O-2), and
it is the model-independent form of Theorem B: whatever is used beyond the positivity must be an input ζ_𝒫 lacks (the FE / full
Hadamard product, or VK's integer exponential sums). Theorem B and the k-cap say what that input buys: a constant (Hadamard) or a
t-shape (VK), never a k-gain. ∎

## 5. (Derived sign lost) discharge (item 4′)

The sign is for a ζ-indexed object (the coefficients of L_k; the inequality (1.1) on ζ′/ζ), derived from the primes (Λ ≥ 0), so the
item is in scope. The construction avoids NEITHER (i) nor (ii):
  (i) weight-blind by multiplicativity: the Künneth analogue ζ^k scales the pole and every zero together (§2). The precise statement
      for the class is Theorem B′ (closure rule (i), BDR-deletion): the positivity holds for every Euler product with Λ ≥ 0, DMV
      included (bb nit: this is the closure-rule statement; CORE's (i) concerns weight-blindness of prime-indexed forms).
  (ii) destroyed by the completion: the sign lives on Re s > 1; its only passage into the strip is through the pole term c_0/(σ−1)
      (wrong sign, the "pole factor" of W-2) and the archimedean Γ′/Γ(s/2+1) inside C_H log t (the "archimedean factor"); the result
      survives the completion only to width κ/(C_H log t), κ < 1. Both of bb's witnesses apply, at the two named places.
Not a sign for R: the construction produces no form, so KT1/KT39 collapse is not the issue; item 7 is met vacuously (no candidate).

## 6. Calibration (item 5; closure rule (i)–(v), KT82 S4; PREREG P6 reported as registered)

- DH (no Euler product): the mechanism FAILS at the Euler-product step: Λ_f(n) (coefficients of −f′/f for the Davenport–Heilbronn
  f, χ mod 5, κ_DH = 0.284079 CERTIFIED) has mixed signs: on n ≤ 60, 20 certified > 0, 21 certified < 0 (n = 3, 4, 9, 12, 13, 14, 19,
  23, 27, 29, 34, 36, …; Λ_f(3) = −0.31209, Λ_f(4) = −1.44223), 18 balls containing 0 (structural zeros). So no non-negative kernel
  P makes Σ Λ_f(n) n^{−σ} P(t log n) ≥ 0: the named step is (3.3)/(3.4)'s "coefficients positifs", which needs Λ ≥ 0 = the Euler
  product. Matches CITED-RECORD dq1/S1:730. As registered (P6).
- EP5 / EPQ2 (no Euler product; closure rule (i)): FAILS at the same step (−F′/F coefficients of mixed sign, CITED-RECORD dq1/S1:730
  via SEARCH-2 M2 §2 B2, COMPUTED there; not re-run). Correction to PREREG P6's wording: P6 conflated EP5 (the fake) with
  ζ_{ℚ(√−5)} (the true object). ζ_K = ζ·L(χ_{−20}) has Λ_K ≥ 0, so the T₀ positivity holds for it and yields the classical region for
  ζ_K, consistent with its verified zeros (rule (ii)). KT82 S4: the mechanism computes no form on ℚ(√−5) and therefore names no
  target (End(E) / principal form): S4 is NOT MET as a candidate; the gate verdict NO does not rest on S4.
- BDR-deletion / DMV / PT2 (no FE / support): positivity HOLDS (Theorem B′), the Hadamard step (H1) is unavailable or yields only
  the classical region; RH-false objects survive the mechanism: the sharpest calibration, as bb O-2 predicted.
- TW (FE + continuation): if it carries an Euler product with Λ ≥ 0 the positivity holds and the mechanism does not detect it; G
  (single pole + Ramanujan), N8/ζ_A (real weights): no Euler product with Λ ≥ 0 ⇒ fails at the Euler-product step. Rule (iii) W (RH-true,
  no Euler product): the mechanism is inapplicable, failing at the Euler-product step, which is NOT an RH-type step (it detects the
  Euler product, as rule (iii) says). (iv) W_T: inapplicable for the same reason; no DOM claim. (v) lift blindness: not applicable
  (no Weng lift). Positive control for the TEST: Deligne's own family (§2) passes the function-field analogue of (L2).
- (Precision), (Phase), (Reach), AH, KT73: the mechanism's output lies inside the explicit zero-free regions of (Reach) (region B is
  untouched); (Phase)/(Precision)/AH do not apply (no large-value or correlation input); KT73 not engaged (no sign source proposed).
  Item 4 obstructions N1, the mirror, Lemma H/H′, Lemma W: not applicable, one line each: no state or covariance (N1), no heights or
  metrics (mirror), no Hecke composition (H), no form of finite rank whose entries are read off R (W).

## 7. KT-ORTH2 scorecard, OPEN list, cost

| item | result |
|---|---|
| 0 statement | ✓ objects, class, test, verdict exact (§§0–1, PREREG §§1–2) |
| 1 labels | ✓ CITED-READ (Deligne, Milne), CITED-RECORD, PROVED, CERTIFIED as marked; C_H, C_0 standard CITED (not re-derived) |
| 2 K1 | class T is K1-fixed (T3); (T3) allows specialising t to a zero's ordinate, and that case is OPEN for T \ T₀ (O5); no sign source proposed |
| 3 ζ content | FAIL as a source: the positivity is the Euler product's, not Weil's form; this is the gate's finding, not a candidate |
| 4 orthogonality | N1 / mirror / H / W not applicable (§6, one line each); (Reach) consistent |
| 4′ Derived sign lost | avoids neither (i) nor (ii), PROVED at the named places (§5) |
| 5 calibration | §6; S4 NOT MET (no target computed; verdict independent of it) |
| 6 / 6′ / 6″ prereg | PREREG 736283b0 before all results (mtime 19:14:56); 6′(a) DEFECT as registered (bb G-1): the (L2) wording, "→ ∞ for fixed γ", cannot be passed even by a success; disclosed and corrected after registration in PREREG_AMEND2.md (PREREG_AMEND.md's "→ 1/2 passes (L2)" line is wrong); the verdict rests on P2 / Theorem B's uniform bound, which was registered beforehand; 6′(b) failing controls named; test failable by success with positive control (Deligne's family) and failing controls (dlVP, Fejér); outcomes reported as registered incl. the failed monotonicity sub-prediction and the P6 wording correction; 6″ md5-before-run NOT MET (the lead's amendment arrived after the run; mtime evidence only, PREREG_AMEND.md) |
| 7 collapse | vacuous (no candidate form) |
| 8 bb | REVIEW_ORTH2_TENSOR 269803e2: NO CONFIRMED, with early stop (a) for T₀; G-1, A-1, B-1 and S-1 applied in this revision; re-check pending |
Early stop (a): T₀ closes with the reduction (Theorems B, B′ ⇒ closure rule (i) BDR-deletion), for (L1) by Theorem A and for the
corrected k → ∞ test by Theorem B's uniform bound (bb CONFIRMED subject to G-1). Class T \ T₀ does NOT close, for either test (O1, O5).
**OPEN** (reported, not closed): (O1) class T \ T₀ for (L2): shifts with non-zero real parts, negative or complex exponents, non-symmetric
shifts, twisted members' cap below 1 — expected the same by translation, not proved. (O2) Keeping the other zeros in (4.1) needs lower
bounds on their real parts (circular); no unconditional input found. (O3) Real zeros of Dirichlet L-functions ARE seen by Landau over ℤ
(§3 Remark): outside G-T, and the Siegel-zero record (KT62/KT60) governs. (O4) An object outside class T whose LOCAL factors carry ζ's
zeros (a base for (N1)) would be a new sign source; none on record (CORE (Sign source over Z)); not proposed. (O5, bb A-1) (L1) on T \ T₀
at fitted t = γ/τ_i, which (T3) allows. Route not carried out: by (T2) for all t, the factor with the smallest real shift α_min should
have τ = 0 and a positive exponent, since an oscillating dominant term n^{−α}cos(τt log n) goes negative. Its pole 1 − α_min would then
dominate every shifted zero β − α_i ≤ β − α_min. Negative or complex exponents, the G_k terms and the twists need care. Not proved.
Calibration of this memo: the verdict rests on PROVED Theorems A, B (given the standard (H0)/(H1)/(Hχ)) and B′ (given DMV via
the record) and on the input-independent k-cap; the source reading is CITED-READ; nothing FROM MEMORY is load-bearing. Cost: < 0.01 CPU-h (numerics 0.05 s), no Lean,
no subagents, no interactive processes left running.

# G6. Transporting Weil's proof of RH for curves to Spec Z, line by line

2026-10-12. Gate-6 memo, transport strand. Agent of session 23; AI work, not reviewed. `conjecture1_proved = False`.
This is research, not a proof of RH, and nothing in it is progress on RH. Labels: PROVED (cited, or proved here),
COMPUTED (reproducible here), CONJECTURED, SPECULATIVE. Working files: `gate6/transport/`
(`cs_span_check.py` with its output, the extracted text of Connes arXiv:1509.05576, and the arXiv listing used to
check citations). No Lean, no repository edits; `[local path] auditor's tree` and `the internal tree` were only read.

Notation. V is the real span of the fibres f₁, f₂ and the smeared scaling graphs D(f) = ∫ Ψ(λ) f(λ) d*λ, with f real and
compactly supported on R*₊. Ψ(λ) is the Connes-Consani Frobenius correspondence. V₀ ⊂ V is the primitive part,
D·f₁ = D·f₂ = 0, which is f̂(±i/2) = 0, Connes's "∫f d*u = ∫f du = 0". On V the pairing is *defined* by the explicit
formula: ½ D(f)·D(f) = s(f, f), as in Connes 1509.05576 (17)-(18). Connes's criterion (17): RH ⇔ s(f, f) ≤ 0 on V₀.

## Table: the steps and their status over Q

| # | Weil's step (curve C/F_q, genus g) | number-field counterpart | status over Q | best citation |
|---|---|---|---|---|
| 0 | The curve: Z(C,u) rational (Riemann-Roch on C), functional equation | Spec Z-bar; ξ(s) = ξ(1−s) by adelic Poisson; curve-level Riemann-Roch on Spec Z-bar and on the orbits C_p | AVAILABLE (genus-0-like, PROVED) | Tate 1950; CC 2205.01391; CC 1603.03191; `followups/gamma_euler_tuning_2026-10-12.md` |
| 1 | The surface X = C̄ × C̄ with an intersection theory on all of Div(X), principal divisors, sheaves O(D) | 1a: the square of the arithmetic site (a topos, Newton-polygon semiring); Haran's non-collapsing surface. 1b: an intersection theory, principal divisors, H⁰(O(D)) | 1a AVAILABLE as an object (PROVED). 1b MISSING (Connes, verbatim). On V alone the pairing can be defined by fiat (rows 2-4) | CC 1405.4527, 1502.05580; Connes 1509.05576 §4.3.2; F₁ survey §7b |
| 2 | Fibres ξ₀ = e × C, ξ₁ = C × e: ξⱼ² = 0, ξ₀·ξ₁ = 1. Diagonal: Δ·ξⱼ = 1, Δ² = 2 − 2g | Fibres: the pole terms f̂(±i/2), the H⁰ and H² slots. Diagonal: the identity correspondence Ψ(1), with Δ² = χ(H*) = 2 − dim H¹ = −∞ | Fibres AVAILABLE (pole form of signature (1,1), COMPUTED). Δ² AVAILABLE CONDITIONALLY, only as a regularized distribution value (Weil's principal value; Connes's divergent 2 log Λ) | `gate3/g3_arch_polarization.md` §3; `gate3/g3_coupling.md` §1.2; Connes math/9811068 Thm 4 |
| 3 | Frobenius graphs Γ_n; Γ_n·Δ = N_n (transversal fixed points); Lefschetz N_n = 1 − Σαᵢⁿ + qⁿ | Ψ(λ); Γ_λ·Δ = Σ_v (transverse fixed-point weight at v) = the Weil distribution at λ; spectral side = zeros | AVAILABLE as a distributional identity (PROVED); the local terms are geometric fixed-point terms (p: PROVED mod (L); ∞: PROVED) | Connes math/9811068 Thm 4 (finite S); Meyer math/0311468; CC 2602.15941 §9; `gate3/lv_referee/report.md`; `lefschetz/STATUS.md`; Burnol math/9902080 |
| 4 | Γ_j·Γ_k = q^{min(j,k)} N_{|j−k|} (composition of correspondences) | Γ_λ·Γ_μ = (Γ_λ ∘ Γ̃_μ)·Δ = Weil distribution at λ/μ, using the composition law of Ψ | AVAILABLE CONDITIONALLY: composition law PROVED (with the tangential Id_ε when λμ ∈ Q); the intersection number is a definition, not a theorem | CC 1502.05580; Connes 1509.05576 §4.3.2 |
| 5 | NS(X) has finite rank; the graphs span Q[F] modulo numerical equivalence (Cayley-Hamilton P(F) = 0, rank ≤ 2 + 2g) | Numerical kernel of s on V contains D(Φ ∗ φ) unconditionally (Ξ in the role of P(Frob)); V/≡ is functions on the zero multiset | FAILS literally: infinite rank (PROVED, infinitely many zeros). NOT load-bearing for the inequality | `gate3/g3_near_kernel.md` §6; `gate1/exp1_function_field.md`; `gate5/g5_genus_window.md` |
| 6 | **Hodge index / Castelnuovo-Severi:** d(D) = 2(D·ξ₀)(D·ξ₁) − D² ≥ 0 for all D; proof by Riemann-Roch on X, Serre duality, and "ℓ(D) > 1 ⇒ D ~ effective, effective ⇒ D·(ξ₀ + ξ₁) > 0" | Hodge index for s on V₀, i.e. Connes's (17) | **MISSING. First load-bearing failure.** Restricted to V it is literally Weil's criterion (Lemma A); it decomposes only through divisors outside V (§3) | Grothendieck, Crelle 200 (1958) 208, DOI 10.1515/crll.1958.200.208; Connes 1509.05576 §2.3, Lemma 2.1 |
| 7 | Apply to D = aΔ + bΓ_n: (1 + qⁿ − N_n)² ≤ 4g²qⁿ | Two-class form is vacuous (d(Δ) = 2g = ∞); the smeared form is s ≤ 0 on V₀ | CONDITIONAL on 6. Two-class form OBSTRUCTED by infinite genus | §2 below; `cs_span_check.py` (COMPUTED) |
| 8 | \|N_n − qⁿ − 1\| ≤ 2g q^{n/2} for all n | \|ψ(x) − x\| ≤ (2g(x)+1)√x needs a scale-filtered genus with g = e^{o(log x)} | MISSING in this form (genus-scale obstruction); NOT needed on the smeared route | e9 `bs_template/BS_TEMPLATE_2026-10-12.md`; `gate5/g5_genus_window.md` |
| 9 | Bound for all n ⇒ \|αᵢ\| ≤ √q (radius of convergence); functional equation ⇒ equality | Positivity on V₀ ⇒ RH | AVAILABLE (PROVED) | Weil 1952 (from memory); Connes 1509.05576 (17); Bombieri, Lincei 2000 (from memory) |

## The first failing step

In literal order the first MISSING line is 1b: there is no intersection theory on any square of Spec Z. Weil's proof,
though, consumes 1b only inside step 6. Steps 2-4 use intersection numbers only on V, and over Q those numbers can be
*defined* by the explicit formula, consistently with every local term. Step 5 fails but carries no weight in the
inequality. So **the first load-bearing failure is step 6, the Hodge index**, and the reason is exact:

> The only space on which the pairing exists over Q is the graph span V. On V the Hodge index *is* Weil's criterion
> (Lemma A). The function-field proof does not prove the Hodge index on V. It proves it on all of Div(X). The sign
> enters through an *effective divisor linearly equivalent to nD*, which in general lies outside V, and whose existence
> comes from Riemann-Roch on the surface. Over Q nothing exists beyond V: no further divisors, no principal divisors,
> no H⁰(O(D)).

The failing step therefore splits into a piece that is already available and separates DH, and a piece that is
missing and is not *a priori* RH. That split is §3; the missing piece, stated as a conjecture, is §4.

## 1. The curve side (own version; g6_ff_dictionary.md did not yet exist when this was written)

On X = C̄ × C̄: ξⱼ² = 0, ξ₀·ξ₁ = 1, Δ·ξⱼ = 1, Δ² = 2 − 2g, Γ_k·ξ₀ = q^k, Γ_k·ξ₁ = 1, Γ_k² = q^k(2 − 2g), and
Γ_j·Γ_k = q^{min(j,k)}N_{|j−k|} for j ≠ k (PROVED, standard). With the half-density normalization b_k = q^{k/2}a_k, the
Castelnuovo-Severi defect d(Σa_kΓ_k) is the Toeplitz form with symbol c_m = q^{m/2} + q^{−m/2} − N_m q^{−m/2},
c₀ = 2g. Read term by term:

* the poles q^{±m/2} are 2(D·ξ₀)(D·ξ₁), the Künneth H⁰ ⊗ H² part;
* the prime side −N_m q^{−m/2} is −Γ·Γ off the diagonal;
* c₀ = 2g is 2 − Δ².

This is Weil's explicit formula on the group Z of Frobenius powers.

`cs_span_check.py` (COMPUTED) builds d from the intersection numbers alone, for the genus-2 curve
y² = x⁵ + x³ + 3x + 2 over F₅ (the gate-5 test curve) on the span of Γ₀..Γ₁₂. It agrees with the Toeplitz form to
1.3e−12. λ_min = −3e−14 (PSD) and the rank is 4 = 2g. A fake with one quadruple moved to |α| = q^{0.85} gives the same
Toeplitz identity to 6e−13 and λ_min = −1.5e3. So **the identity "CS defect on the graph span = Weil's form" holds
whether or not RH holds; only the sign depends on RH.** That is the function-field form of Lemma A.

## 2. Notes on the individual steps

**Steps 2-4 (definable on V).** Every number Weil's proof uses on V has a proved number-field value. The fibres are the
pole terms. g3_arch_polarization §3 computed that the pole form has signature (1,1) and removes exactly one negative
square, the "hyperbolic plane spanned by C × pt and pt × C". Graph against diagonal is the trace formula: every local
term is a fixed-point weight. At p it is the Lefschetz-Verdier local term 1/|1 − u|_p on BC(O(1)), including the
conductor on the unit shell (PROVED modulo the unwritten lemma (L); independent AI referee:
`gate3/lv_referee/report.md`). At ∞ it is the Atiyah-Bott weight |u|^{1/2}/|1 − u|, inside Burnol's conductor
operator log|x| + log|ξ| (`gate3/g3_coupling.md` §1.1). Graph against graph follows from the composition law of Ψ.
The one defect is the diagonal. Ψ(λ)∘Ψ(λ⁻¹) is Id only up to the tangential deformation Id_ε when λ ∈ Q, and Δ² is
infinite (dim H¹ = ∞). It is renormalized by Weil's principal value at u = 1. SPECULATIVE: the archimedean
renormalized value Φ(0) = ψ(¼) − log π = −5.372 plays the role of "Δ² at ∞" (archpol §4).

**Off-diagonal positivity transports exactly (COMPUTED/PROVED).** On a curve, distinct graphs meet in N_m ≥ 0 points,
and all negativity sits in the self-intersections. Over Q, archpol §1 and §4 found the same shape: the form is a
positive adelic Lévy (jump) measure ν_A plus a diagonal constant. The jump densities are e^{u/2}/sinh u at ∞ and
log p · p^{−k/2} at k log p. For DH the jump measure is signed and lives on composite n too (archpol §5). The window
constant Φ(0) − 2Σ_{n<e^{2L}} Λ(n)n^{−1/2} diverges. The curve's constant does too in the same normalization:
2g − 2Σ_m N_m q^{−m/2}. So **the divergence is the generic shape, not a Q-specific obstruction.**

**Step 5 (finite rank) fails, harmlessly for the inequality.** Grothendieck's proof of the Hodge index argues one
divisor at a time and never uses finiteness of NS. Finite rank is what gives curves an exact kernel beyond g log q and a
margin (exp 1). Over Q the near-kernel is the truncation of the exact numerical kernel {D(Φ ∗ φ)} (g3_near_kernel), and
the rank grows with the window. That is the gate-5 genus-scale obstruction in step-5 language.

**Steps 7-8 (two-class form) are obstructed by the genus; the smeared route avoids them.** Weil's two-class argument
needs d(Δ) = 2g < ∞. Over Q, g = ∞, so the bound is vacuous. Its scale-filtered repair is exactly the BS window of e9:
a genus g(x) = e^{o(log x)}. The gate-5 obstruction says that for ζ the degree and the genus grow at the same scale.
Step 9 does not need steps 7-8: positivity on V₀ gives RH directly (Weil's criterion).

## 3. Is step 6 Weil's criterion?

**Lemma A (PROVED, elementary).** With ½D(f)·D(f) := s(f,f) on V, these are equivalent:

1. the Hodge index on V₀ (D² ≤ 0);
2. Castelnuovo-Severi on V (d ≥ 0);
3. Connes's (17);
4. RH.

(1 ⇔ 2): project D onto the orthogonal complement of the hyperbolic plane ⟨f₁, f₂⟩.
(3 ⇔ 4): this is Weil's criterion, and the primitive restriction loses nothing. If a zero ρ is off the line, choose
the Mellin transform G of g with G(ρ) = −G(1 − ρ̄) ≠ 0, small elsewhere, and vanishing at 0 and 1; finitely many
interpolation conditions suffice.

So on the span of graphs the failing step is **literally Weil's criterion.** The same holds over F_q (§1). Weil
escapes the circle by proving the sign on a larger group.

**How Weil escapes (Connes 1509.05576 §2.3, text checked).** Three facts plus Riemann-Roch on X feed his Lemma 2.1:

* fact 1: ℓ(D) > 1 ⇒ D is equivalent to a strictly positive divisor;
* fact 2: a positive divisor D has D·ξ₀ + D·ξ₁ > 0;
* fact 3: ξⱼ² = 0 and ξ₀·ξ₁ = 1;
* RR inequality (12): ℓ(D) + ℓ(K − D) ≥ ½D·(D − K) + χ(X).

Suppose D·D > 0. Then some multiple nD has sections. Fact 1 moves nD to an effective divisor E, with E ∉ V in general.
Fact 2 gives E·(ξ₀ + ξ₁) > 0. But degrees are invariant under linear equivalence, so this contradicts D·ξⱼ = 0. Over
Q the three facts and RR behave very differently:

| ingredient | over Q | status |
|---|---|---|
| fact 3 (fibres) | pole terms, hyperbolic plane | AVAILABLE (COMPUTED) |
| fact 2 (effective ⇒ positive degree) | for the natural effective cone (f ≥ 0 combinations of Ψ(λ), plus fibres), the degrees D(f)·f₁ = ∫f λ^{1/2}d*λ > 0 and D(f)·f₂ = ∫f λ^{−1/2}d*λ > 0, and distinct graphs meet with positive local multiplicity at every place | AVAILABLE on the cone generated by graphs and fibres (PROVED at p mod (L); COMPUTED at ∞). **This is where the Euler product enters: DH's jump measure is signed, so the effective cone fails for DH** |
| fact 1 (sections ⇒ effective) | needs principal divisors and H⁰(O(D)) on the square | MISSING |
| Riemann-Roch on X (index identity + Serre duality) | Connes: "no Serre duality or good cohomological version of Hʲ for j ≠ 0" in tropical geometry; curve level only | MISSING |

**Lemma B (PROVED, elementary): an abstract Riemann-Roch inequality on V is RH again.** Let H⁰ be an arbitrary
assignment D ↦ Dim H⁰(D) on V. Then "Dim H⁰(D) + Dim H⁰(−D) ≥ ½D·D, with Dim H⁰(D) > 0 ⇒ D·(f₁+f₂) > 0 or D = 0"
is equivalent to RH.

* ⇒ by the argument above.
* ⇐: under RH put Dim H⁰(D) = ½D·D on the cone {D² ≥ 0, D·(f₁+f₂) > 0} and 0 elsewhere. D² ≤ 0 on V₀ makes the
  inequality hold.

Connes's own hope, "Dim_R H⁰(D) + Dim_R H⁰(−D) ≥ ½D·D would suffice" (§4.3.2, text checked), is therefore non-circular
**only if H⁰ is the space of sections of a sheaf on a constructed square**, so that fact 1 has content, and only if the
inequality is proved from an index identity. Then the sign has a single source: Dim H¹ ≥ 0.

**Answer to the key question.** Step 6 decomposes. Fact 3 and fact 2 are available. Fact 2 is exactly where ζ and DH
part ways, and it holds for ζ unconditionally (Λ ≥ 0, positive transverse weights). The remainder is not a positivity
statement. It is a *dimension identity*: Weil's form must be the leading coefficient of an Euler characteristic of
section spaces on a square. What we have is a Lefschetz identity, an alternating sum of *traces*. g5_genus_window found
that every trace-type dimension of the window form is sign- and position-blind ("Lefschetz-shaped, not
Riemann-Roch-shaped"). On a curve, Lefschetz gives step 3 and Riemann-Roch gives step 6; they are different theorems.
Over Q only the first exists.

## 4. The smaller statement

**Conjecture RR-□ (CONJECTURED as a sufficient target; SPECULATIVE as to existence).** There is a ringed topos X (the
"square"), constructed without reference to the zeros of ζ, with:

(a) **Divisors.** An R-vector space Div(X) ⊃ V, a subgroup Prin(X) of principal divisors, and degree maps
D ↦ D·f₁, D·f₂ that vanish on Prin(X) and restrict on V to the pole terms. For each D there is a section space
H⁰(X, O(D)), a Hilbert module of finite dimension over a fixed finite von Neumann algebra (type II dimensions, as in
CC's C_p Riemann-Roch). It satisfies H⁰(D)·H⁰(D') ⊂ H⁰(D + D'), and its dimension depends only on D mod Prin(X).

(b) **Effectivity (Connes's facts 1-2).** If Dim H⁰(D) > 0, then D ≡ E mod Prin(X) with E effective, and either
E·(f₁+f₂) > 0 or E ∈ Prin(X).

(c) **Compatibility.** Prin(X) ∩ V lies in the numerical kernel of s on V.

(d) **Riemann-Roch index.** For each window L there are finite K_L and χ_L such that, for D ∈ V supported in the
window and every n ≥ 1, Σᵢ(−1)ⁱ Dim Hⁱ(nD) = ½n² D·D − ½n D·K_L + χ_L, with Dim H²(D) = Dim H⁰(K_L − D)
(Serre duality).

Then RH holds (PROVED implication). (d) and Dim H¹ ≥ 0 give Connes's inequality up to O(n). For D ∈ V₀ with D·D > 0,
(b) makes some ±nD equivalent to an effective divisor of degree 0, hence principal. (c) then gives D·D = 0, a
contradiction. Lemma A finishes. The cleanest hypothesis-minimal form replaces (d) by Connes's inequality with an
o(n²) error, *provided* H⁰ comes from (a). Lemma B shows the proviso cannot be dropped.

Why it is smaller than RH:

* (a)-(c) are constructions plus a degree positivity. They mention neither zeros nor the sign of s.
* (d) is an *identity*, valid for every D whatever its sign, of the same logical type as the explicit formula.
* The whole sign comes from "dimensions are nonnegative".
* It is a genuine split: ζ meets the Euler-product half, (b) on the graph cone, unconditionally, and DH does not.

It is not *known* to be weaker than RH. Under RH, Lemma B's trivial model exists, but a sheaf-theoretic one is not
implied.

**The genus obstruction does not block (d) (PROVED as a statement about the argument).** Grothendieck's argument
takes n → ∞ at a fixed divisor, so the window L and hence K_L and χ_L stay fixed. The multiple n is a degree
independent of the scale, which is exactly what g5 and BS lacked ("degree and genus grow at the same scale"). Only the
leading n² coefficient must equal Weil's form. The genus enters at O(n) and O(1), where any finite window genus does.
The finite window genera on record are the archimedean negative index ≈ 2Lr₀/π, the near-kernel count ≈ 2e^{2L} and
the weighted genus ≈ 2L²/π; whichever is right, it is finite. So the surface route survives an obstruction that kills
the two-class route (steps 7-8) and the Bombieri-Stepanov route.

## 5. Evidence from the gates

**For (b) and (c), the available half:**

* Positive local multiplicities at every place. At ∞ the Lévy density e^{u/2}/sinh u > 0 and all negativity is the
  diagonal constant (archpol, COMPUTED to 14 digits). At p, loc₀ = 1/|1 − u|_p > 0, and on the unit shell
  p^{v(u−1)} = Serre's i_G (PROVED mod (L)).
* The pole hyperbolic plane (COMPUTED).
* DH fails (b) at construction time through its signed jump measure (archpol §5). Every gate found the same
  ("DH falls out at construction time").
* For (c): an unconditional numerical kernel exists. W(Φ ∗ φ) = 0 with or without RH (g3_near_kernel), the analogue of
  P(F) = 0 in End(J). So a candidate Prin(X) ∩ V is visible inside V before any construction. COMPUTED: the bottom
  eigenvectors are truncated p_j(D)Φ, as in the function-field kernel P(Frob) ∗ φ.
* Curve-level Riemann-Roch over Q of integer or type II kind vanishes in negative degree: H⁰(Spec Z-bar, O(a·∞)) =
  {n ∈ Z : |n| ≤ e^a} = {0} for a < 0, elementary. That is the behaviour (b) needs. Bost's theta invariant
  h⁰_θ = log Σ e^{−π‖v‖²} > 0 never vanishes, so theta-type dimensions cannot serve as H⁰ in (a)-(b) (PROVED,
  elementary). This is a cheap filter for candidate dimension theories.

**Against (d), or at least nothing toward it:**

* No square of Spec Z carries principal divisors or section spaces:
  - CC's square of the arithmetic site has points and Ψ(λ) only;
  - Haran's surface has no divisors;
  - Durov's square collapses;
  - Borger's product is W*(Spec Z) (F₁ survey).
  Connes: tropical Riemann-Roch is curve-only, with no Serre duality for j ≠ 0. CC's 2022-2026 work moved the trace
  formula onto a Jacobian (2602.15941), away from the square.
* Theorem Q (`gate5/g5_dladder_structures.md`): every automorphic constant term has an integer shift d ≥ 1, with
  positivity of PNT strength only. So (d) cannot be manufactured from Eisenstein series or reductive periods.
* Deninger 2204.02714 (listing checked): there is no real-coefficient Weil cohomology for Spec O_K. The Hⁱ in (d) must
  be Hermitian or infinite-dimensional, which the type II dimensions in (a) are. This constrains (d) but does not
  forbid it.
* e9's Krein-Langer closure: Hodge index "up to finite index" is the count of zeros right of the line, 0 or ∞ over
  F_q. There is no finite-codimension shortcut for (d).
* g5: every dimension we can compute from the window form is a trace (Lefschetz-shaped), position-blind and
  sign-blind. No computed quantity is yet of Riemann-Roch type.

**Positions filter.** Over F_q, (a)-(d) hold for C̄ × C̄ and fail for any fake, since a fake has no surface. In (d) the
leading coefficient is Weil's form itself, which sees positions (`cs_span_check.py`: curve PSD, fake −1.5e3). So the
conjecture passes the filter by construction. Any *candidate* X must still show that its H⁰ distinguishes a true curve
from a same-degree fake.

## 6. Verdict

* First load-bearing failure: **step 6, the Hodge index.** Steps 1b (MISSING) and 5 (FAILS) come earlier, but step 1b
  matters only inside step 6, and step 5 is not load-bearing.
* On the graph span the failing step is literally Weil's criterion (Lemma A), and so is any abstract Riemann-Roch
  inequality on that span (Lemma B).
* It decomposes non-circularly, through Connes's §2.3 facts, into an available half and a missing half. The available
  half is fibres plus effective-cone positivity; it holds for ζ and fails for DH, and it is where the Euler product
  sits. The missing half is a Riemann-Roch *index identity* on a constructed square, whose leading term is Weil's form
  and whose sign comes only from Dim H¹ ≥ 0.
* The genus-scale obstruction does not block that half.

None of this is progress on RH. `conjecture1_proved = False`.

## Citations

* **Checked on the arXiv API listing (titles and authors):**
  - CC 1405.4527, 1502.05580, 1603.03191, 2205.01391, 2006.13771, 2602.15941;
  - Connes math/9811068; Meyer math/0311468; Burnol math/9902080; Deninger 2204.02714;
  - Hansen-Kaletha-Weinstein 1709.06651; Yuan-Zhang 1304.3538.
* **Full text (pdftotext) read for §2.3, Lemma 2.1, (12), (17)-(18) and §4.3.2:** Connes 1509.05576. The quotes and
  the RR-inequality wording above are from that text.
* **Crossref:** Grothendieck, "Sur une note de Mattuck-Tate", J. reine angew. Math. 200 (1958) 208-215,
  DOI 10.1515/crll.1958.200.208.
* **From memory:** Weil 1948 and 1952; Mattuck-Tate 1958 (Abh. Math. Sem. Hamburg); Bombieri, Lincei 2000; Tate 1950;
  Hartshorne V.1. The intersection numbers on C × C in §1 are standard and were checked numerically.
* **Project memos cited by path** in the table: their own citation caveats apply.

## Addendum (FF-1, 2026-10-17)

Applied by the FF-1 lead on bb's review of track D (`[auditor's tree]/review_ff1/REVIEW_D.md` §8, rows 1–3, corrected forms;
AI review, NOT an operator read-back). Pre-edit copy: `gate6/out_pre_ff1/g6_transport_pre_2026-10-17.md`. The original lines
above are unchanged. conjecture1_proved = False.

**On §4 (d) and "Then RH holds (PROVED implication)", :164–171.** The kernel-checked `countermodel`
(`[auditor's tree]/rr_square/lean/RRSquare.lean:407–409`; Arda main `RRSquare.lean`) refutes the dimension-level `RRAxioms`
form of (a)–(d): a model on ℝ³ (a hyperbolic plane plus one positive direction) satisfies (a)–(d) at the level of degrees,
dimensions and the index identity and violates the Hodge index. The derivation at :168–170 skips the branch in which the n²
growth of h⁰(nD) + h⁰(K − nD) sits entirely in h⁰(K − nD), whose degree is fixed at deg K, so (b) yields no contradiction.
(a)'s product inclusion H⁰(D)·H⁰(D′) ⊂ H⁰(D + D′) reaches the missing clause only through the remark that zero
multiplication satisfies it (`RR_SQUARE_STATEMENT_2026-10-12.md:51–52`). The "PROVED implication" label at :168 holds once
either a degree bound h⁰(X) ≤ β(deg X) or the domain axiom (h⁰X > 0 ⇒ h⁰Y ≤ h⁰(X + Y)) is added to (a)–(d): kernel-checked
as `hodge_index` and `hodge_index_of_domain` (`RRSquare.lean:57–117`, `:193–219`; `RR_SQUARE_STATEMENT:44–55`, `:85–90`).

**On (a), :155–157 ("type II dimensions, as in CC's C_p Riemann-Roch").** In (a), "type II dimensions" is Connes–Consani's
own label for their real-valued dimension (1603.03191 abstract; §5.4 "Riemann-Roch theorem of type II"), and it stands. But
the parenthetical "as in CC's C_p Riemann-Roch" conflates two realisations. CC's H⁰(D) on C_p is a filtered ℝ_max-module of
convex piecewise-affine functions, and Dim_ℝ = lim p^{−n} dim_top H⁰(D)^{p^n} (1603.03191 eq. (28)) is a normalised covering
dimension. It is not the dimension of a Hilbert module over a finite von Neumann algebra (e9
`RR_SQUARE_STATEMENT_2026-10-12.md:106–110`). In neither realisation does (a)'s inclusion H⁰(D)·H⁰(D′) ⊂ H⁰(D + D′) alone
give what the derivation at :164–171 needs (`RR_SQUARE_STATEMENT:51–52`). It also needs the domain axiom h⁰X > 0 ⇒ h⁰Y ≤
h⁰(X + Y) or a degree bound; see the addendum on :164–171 above. On C_p the domain axiom is proved
(`RR_SQUARE_STATEMENT:97–104`; Engelking pinned, `TROPICAL_SQUARE_2026-10-12.md:13–21`). On a square it holds only
conditionally. The conditions are: sections ℝ_max-valued, product = pointwise sum, Dim a normalised dim_top of sup-metric
filtered subspaces, and a filtration subadditive under sums (Prop 5.15(ii) type) (`RR_SQUARE_STATEMENT:112–116`, PROVED at
the level of the argument; `gate8/g8_cc_square.md:27`, HOLDS CONDITIONALLY). A II₁ Hilbert-module realisation must supply
the degree bound or the domain axiom explicitly (`RR_SQUARE_STATEMENT:53–55`). Otherwise (a) stands as written, and :220–222
("Hermitian or infinite-dimensional") refers to the Hilbert-module reading.

**On §4 "The genus obstruction does not block (d)", :183–189.** The paragraph is a statement about the shape of
Grothendieck's argument, as its label says ("PROVED as a statement about the argument"). The Riemann–Roch identity (d) is a
hypothesis: no square constructed without the zeros is known to satisfy it; the models that `collapse` provides under RH
(`RRSquare.lean:304–306`; `RR_SQUARE_STATEMENT:57–61`) are circular. Gate 8's axiom-by-axiom test of Connes–Consani's
square records (d) as UNDEFINED / OPEN (`gate8/g8_cc_square.md:25`). See `ff1/D/compare.md` §1(i).

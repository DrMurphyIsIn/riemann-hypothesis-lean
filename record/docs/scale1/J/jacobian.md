# J. Route J: a polarized Jacobian of the scaling site (construction attempt)

2026-10-13. SCALE-1 Phase 1, agent `similitude-model`. AI work, not reviewed. `conjecture1_proved = False`. Nothing
here is progress on RH.
- Scripts: `scale1/J/routej.py`, `zeta_hermite.py`; outputs in `J/out/*.json`.
- Full text of Connes-Consani arXiv:2602.15941 (48 pp.): `J/refs/cc2602_plain.txt`, read in full.
- Labels: PROVED (argument given or standard with citation), COMPUTED (script), CITED (UNVERIFIED unless read), CONJECTURED, SPECULATIVE.

**Summary (6 lines).**
1. Route J is stated in RRSquare vocabulary and needs no "sections ⇒ effective" step. Its sign axiom is nef stability: every endomorphism ξ pulls Θ back to a nef class. Over Q[F] this is equivalent to RH for C. COMPUTED: J3 holds on all 22 curves and fails on FK1, FK2, FK4, DH1-3 and all 764 integer products, with an explicit witness ξ = F − c in every case.
2. FK3 passes Route J, and Route J needs no effectivity. Lemma S (e9): the cone-point excess |μ − ν| does appear. It is exactly the G_m / pole part, and its primitive Gram is −2·(Abel kernel at d = 1). All ζ_C data sits in the correction q^min(2 − s_k).
3. CC's 2602.15941, read in full, builds Jac(Spec Z̄) = Pic/R*₊, a commutative monoid that is the scaling orbit space. It carries no ample class, theta, Riemann-Roch, Rosati involution or Frobenius endomorphism. The scaling acts trivially on Jac and by translation on Pic.
4. Five candidates were pushed. They fail as follows:
   - CC Jac: multiplier 1, by definition.
   - Bost theta: χ is linear, so genus 0. Bost's filter does not block Route J itself.
   - Scaling convolution algebra: χ is built with no zeros, but the sign axiom is Weil's positivity.
   - Compact Kähler with a flow: impossible (PROVED, by homotopy invariance).
   - Char-one square with Frob_λ: the multiplier exists, but ζ is invisible (Minkowski).
5. Gate 5 test. χ(nΘ + D) is computable from Λ(n) and Γ_R without zeros: the power sums match the zero sums to 1e−39, COMPUTED. The ample/nef axiom on the scaling algebra is equivalent to RH (PROVED). Truncated Hermite tests are necessary conditions only, and each is a slice of Weil's criterion.
6. **Verdict: NO-GO**, with the obstruction made sharp (§5). Route J needs three things at once:
   - a cohomology on which a *connected* scaling family acts with multiplier e^t, which the homotopy theorem forces into char one or foliated theories;
   - a nef cone that this family preserves for a geometric reason;
   - an H¹ that is not of G_m/toric type.
   Each existing object supplies at most two of the three.

## 1. Route J axioms and where the sign sits

### 1.1 The axioms (Lean-style, NOT compiled)

The vocabulary follows `RRSquare.lean` and `RRSquareLink.lean`: `V`, `B`, `f`, `τ`, `weilForm`, `autocorr` and
`PoleFree`.

```
structure RouteJ (B : LinearMap.BilinForm ℝ V) (f : V) where
  NS      : Type*  [AddCommGroup NS] [Module ℝ NS]       -- Néron-Severi ⊗ ℝ of the "Jacobian"
  Θ       : NS                                           -- the polarization
  Nef     : ConvexCone ℝ NS                              -- numerically defined; closed
  amp     : Θ ∈ interior Nef                             -- (J2) Θ ample
  χ       : NS → ℝ                                       -- (J1) Riemann-Roch polynomial, χ L = L^g / g!, χ Θ = 1
  End     : Type* [Ring End];  pull : End →+* Module.End ℝ NS;  ros : End → End   -- Rosati involution
  F       : End                                          -- Frobenius / scaling
  simil   : ros F * F = q                                -- multiplier (q over F_q; e^t over Q)
  rr      : ∀ ξ n, χ (n • Θ + pull ξ Θ) ^ 2 = deg (n + ros ξ * ξ)     -- (J4) RR on J: χ(L)² = deg φ_L
  nef_pull: ∀ ξ, pull ξ Θ ∈ Nef                          -- (J3) SIGN AXIOM: endomorphisms preserve the nef cone
  amp_pos : ∀ N ∈ Nef, N ≠ 0 → D_Θ χ N > 0               -- (J5) ample class positive on nonzero nef classes
  lefschetz : ∀ i j, B (e i) (e j) = - tr (F^i * ros (F^j))   -- link to Weil's form (B/similitude.md R1)
```

### 1.2 Deriving Rosati positivity without "sections ⇒ effective"

**Argument (PROVED, modulo the axioms; this is Mumford's §21 route, CITED from memory, UNVERIFIED in constants).**
1. Write ψ_D := φ_Θ^{−1}φ_D. Axiom J4 gives χ(nΘ + ξ*Θ) = ∏(n + μ_k), where the μ_k are the eigenvalues of ψ = ξ′ξ,
   one for each {α, q/α} pair.
2. A class N is nef iff every root of n ↦ χ(nΘ + N) is real and ≤ 0. This is the abelian-variety ampleness criterion
   (CITED: Mumford §16 "Application", from memory).
3. J3 makes every μ_k real and ≥ 0.
4. J5 gives Tr(ξξ′) = 2·Σμ_k > 0 for ξ ≠ 0. That is Rosati positivity.

With ξ ∈ Q[F] the condition reads μ = ξ(q/α)ξ(α) ≥ 0. This holds for all ξ exactly when q/α = ᾱ for every pair, i.e.
|α| = √q (PROVED: a witness ξ = F − c exists otherwise; see `witness` in `routej.py`).

No step uses sections. What J3 and J5 consume is **effectivity of cycles**. Over F_q they hold because ξ is a morphism
of projective varieties:
- J3: (ξ*Θ)·C = Θ·ξ_*C ≥ 0, since ξ_*C is an effective curve;
- J5: Θ is ample.
So RR-□'s "sections ⇒ effective" is replaced by "morphisms push effective cycles to effective cycles".

**Which axiom carries the sign (PROVED).** The sign is in J3 together with J5, i.e. in the cone. J1, J2, J4 and the
lefschetz field hold for every fake with the functional equation, since they are algebraic identities on Q[F].
- Take Nef as the spectral cone, {ψ with μ ≥ 0}. Then J5 is automatic and J3 is RH.
- Take Nef as the squares, {ξ′ξ}. Then J3 is automatic and J5 is Weil positivity.

The sign can be moved between J3 and J5, but it cannot be removed (§3, C3).

### 1.3 The controls (COMPUTED, `routej.py`)

| object | J3 (nef stability) | witness / χ-roots | Stieltjes Hankel from point counts only |
|---|---|---|---|
| 22 curves, incl. E/F₅ and C₂/F₅ = Lean `G2F5` | holds | all χ-roots real ≤ 0 (C₂, random ξ: −5361.7, −3753.3) | PSD (to 1e−39 relative) |
| FK3 (on circle, N₁ = −1; Lean `FK3_model`) | **holds** | roots −117, −117 | PSD |
| FK1, EMPTY_q2 | fails | ξ = F ∓ 1.25: μ = −0.188 (real, negative) | [p_{i+j}] PSD, [p_{i+j+1}] −0.39 |
| FK2 (Lean `FK2_no_model`) | fails | ξ = F + 0.25: μ = 3.938 ± 0.217i | −1.8e−4 |
| FK4, DH1, DH2, DH3 | fails | non-real or negative μ at ξ = F + 0.25 or F + 1.25 | −1e−3 … −4e−6 |
| 764 off-circle integer Euler products | fails for **764/764** | witness ξ = F − c for 764/764 | — |

**Lean FK2 vector.** The vector v = (8, 6, −6, −4, 1, 6, −2) gives:
- B(v,v) = 1510 and B(v,h) = 0;
- primitive D′² = 1512;
- Tr(ξξ′) = −1512 on Q[F], for ξ = −6 − 4F + F² + 6F³ − 2F⁴.

So the Lean countermodel is literally a Rosati-negative endomorphism. Route J excludes FK2 at J3.

**Does FK3 pass Route J? Yes. Does Route J need effectivity? No.**
- FK3's failing datum, N₁ = −1, is a *curve* datum: points of C, reached through the Abel-Jacobi map C → J.
- Route J sees only J, and the J-level counts #J(F_{qⁿ}) = ∏|1 − α_jⁿ|² > 0 follow automatically from |α| = √q.
- As in B, effectivity (the Euler product) is independent of the sign axiom in both directions:
  - FK3 passes J3 and fails effectivity;
  - EMPTY_q2 and the 764 products have nonnegative integer orbit counts and fail J3.
- Hecke multiplicativity therefore enters Route J nowhere in the implication.

**The point-count Hankel test (PROVED + COMPUTED).** It uses only N_n, through Tr(Fⁿ) = qⁿ + 1 − N_n and
Tr(F^{−n}) = q^{−n}s_n.
- [Tr ψ^{i+j}] is PSD iff χ(nΘ + ξ*Θ) is real-rooted (Hermite).
- [Tr ψ^{i+j+1}] is also PSD iff, in addition, the roots are ≤ 0 (Stieltjes).

So J3 is testable per ξ from arithmetic data alone, and it detects every fake above at a single linear ξ.

### 1.4 Lemma S consistency check (e9's request; COMPUTED exact, `routej.py` J4)

On C₂/F₅, with μ = q^m:
- Γ_m·Γ_n(curve) − |μ − ν| = q^min(2 − s_k) exactly. Examples: −1, 7, 35, 175, −5 for (m, n) = (0,1), (0,2), (1,3),
  (2,4), (0,4).
- The mixed-area primitive Gram on e_n = q^{−n/2}Γ_n is **exactly −2·q^{−|m−n|/2}**: minus twice the Abel/Poisson
  kernel A_d at d = 1 (gate 6 §3). It is negative definite (max eigenvalue −0.80), Lorentzian, and blind to the curve.
- The pairing it encodes has s_k ≡ 2, i.e. N_k = q^k − 1 = #G_m(F_{q^k}): the torus, H⁰ and H² with nothing in H¹.

**Answer to e9's question.** Yes, the cone-point excess appears. It is exactly the G_m / pole part of the Rosati
pairing, and it is the d = 1 rung of the gate-5 ladder (Theorem Q / Eisenstein). Every bit of ζ_C information sits in
the correction q^min(2 − s_k), the H¹ term, which no single-orbit toric square can produce.

Consequence for Lemma S. If Dim_ℝ growth records the cone-point excess, the Hodge index on X_p holds, but only for the
torus part. This is consistent with e9's "ζ-blind" prediction, and identifies the blind form as A₁.

## 2. Connes-Consani, "On the Jacobian of Spec Z" (arXiv:2602.15941v1, read in full)

**What is PROVED there** (theorem numbers from the paper):
- Rank-1 subgroups of Q correspond bijectively to arithmetic divisors with coefficients in Z ∪ {∞} and finitely many
  negative ones (Prop 2.4).
- Pic(Spec Z) is the monoid of isomorphism classes of torsion-free rank-1 groups (Prop 2.7), and Pic(Spec Z) ≅
  Q^×\A_f/Ẑ^× as monoids (Prop 2.11).
- The Abel-Jacobi map Θ: P(primes) → Pic, S ↦ Z[S^{−1}], has image exactly the idempotents (Thm 2.16).
- Metrised version: Pic(Spec Z̄) = {(L, ‖·‖)} ≅ X_Q = Q^×\A/Ẑ^× (Thm 3.4), with a reconstruction from the value
  spectrum (Thm 3.11).
- **Jac(Spec Z̄) := Pic(Spec Z̄)/R*₊ ≅ Pic(Spec Z) × {0, ∞}** (§4.1-4.2). It is a commutative monoid with ∞ absorbing.
- Sheaves O(D) of Γ-set modules (Prop 5.1).
- Fibres of X_Q → Jac over p, ∞ and η: C_p ≅ R/(log p)Z as a group (Prop 6.1), the single point (Z, 0), and R*₊.
- Universal cover: the fibre over p is C_Q/Q_p^× (Thm 7.4), over ∞ it is Ẑ^× ≅ Gal(Q^ab/Q) (Thm 7.7), over η it is
  C_Q (Thm 7.9).
- Y_Q ≅ framed ≅ rooted arithmetic divisors as monoids (Thms 8.5, 8.6, 8.15).
- §9 is a *formal* reading of Weil's explicit formula as a Lefschetz formula for C_Q-translations on the rooted Pic
  (the δ-kernel computation 1/|u − 1| is "formal"). The rigorous content cited is Connes's 1999 semilocal trace formula,
  with its divergent 2h(1) log λ.

**What is NOT there** (checked by full read and keyword search). There is:
- no ample class, theta divisor or polarization;
- no Riemann-Roch on Jac (the only mention is the classical one);
- no intersection pairing on Jac, and no endomorphism ring or Rosati involution;
- no positivity statement of any kind.

CC say explicitly (§9 opening) that their spectral theory comes from **translations by C_Q, not from a Frobenius
endomorphism of the Jacobian**: "a decisive departure from the classical function field analogy". Remark 2.8 states
that linear equivalence on Div(Spec Z) is ergodic, so measurable real invariants of Pic(Spec Z) are a.e. constant
(CITED from the paper, proof not given there).

## 3. Construction attempts

### C1. CC's Jac(Spec Z̄), equipped with a polarization

Two steps fail.
- **Multiplier.** The scaling R*₊ is *quotiented out* to form Jac, so its action on Jac is the identity. On Pic it acts
  by translation by the ideles (1, λ), which is not an endomorphism. The only monoid endomorphisms available are
  L ↦ L^{⊗n}. Any Route-J positivity built on Jac therefore has multiplier 1 for the scaling, the Carlitz situation
  (B §2): positive and contentless.
- **Ample class.** Any NS-type datum must be a function on Jac. On the finite part Pic(Spec Z), CC's Remark 2.8
  (ergodicity) makes measurable real invariants a.e. constant. So no measurable χ separates classes there (PROVED given
  Remark 2.8).

**Status:** failure of this candidate, PROVED from the definitions. It is not a general impossibility. The natural move,
using Pic(Spec Z̄) ≅ X_Q itself with the scaling as translation, gives Connes's spectral realization: positivity is free
(L²) and the trace formula is the RH-equivalent part (B §3.5).

### C2. Bost / Arakelov theta: the theta-type Jacobian of Spec Z̄

Classical (PROVED: Poisson summation; CITED: Bost, van der Geer-Schoof, from memory): h⁰_θ(D) − h⁰_θ(−D) = deg D on
Spec Z̄.
- χ is therefore **linear** in n: a Riemann-Roch of genus 0. Pic⁰(Spec Z̄) is trivial (class number 1, unit rank 0),
  so the "Jacobian" is a point.
- Route J with g = 0 has an empty sign axiom.
- Adding the full theta function θ(x) = Σe^{−πn²x} on R*₊ brings ζ in only *linearly* (Mellin; gate 3 Mechanism B,
  gate 4 periods). The positive forms built from it are |ζ|²-type.

**Bost's filter, addressed directly (PROVED).** "h⁰_θ never vanishes" blocks RR-□'s axiom (b): sections ⇒ effective,
or principal, needs Dim H⁰ = 0 in negative degree. **Route J never uses vanishing.** J1-J5 involve only χ, the cone and
endomorphisms. So the filter blocks only RR-□'s section spaces, not Route J. What kills C2 is the genus (χ of degree 1),
which is PROVED for this candidate.

### C3. The scaling convolution algebra, with a zero-free χ

Take End := the convolution algebra of C_c(R*₊) acting through the scaling (U(g) = ∫g(t)e^{−t/2}φ^t dt), with
ros(U g) = U(g̃) and Θ := 1. Define

  χ(nΘ + D) := det_reg(n + ψ_D),  so that  log det(1 + ψ_D/n) = −Σ_k (−1)^k Tr(ψ_D^k)/(k n^k),

with Tr(U(h)^k) := Weil's explicit-formula value of h^{*k}: poles − Λ-terms + Γ_R-term. **This is built without
zeros.**

COMPUTED (`zeta_hermite.py`, Gaussian h of width w = 0.25, h^{*k} closed form, primes n < 3000, Γ_R by quadrature):
p_k from primes and Γ_R agrees with the 60-zero sum Σ_ρ ĥ(γ_ρ)^k to these relative errors:

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| relative error | 2.5e−39 | 5e−36 | 4e−33 | 2e−30 | 1.5e−27 | 2e−21 | 2.6e−13 |

For example p₁ = 0.00243662485658269785870 and p₂ = 2.9654919073208655647e−6. The Stieltjes Hankels [p_{i+j+1}] of
sizes 2-4, with zero-free entries, are PSD; their smallest eigenvalues are 1.9e−12, 2.4e−27, 2.0e−33.

So J1, J2, J4 and lefschetz are all realised with no reference to zeros. **The failing step is the cone (PROVED).**
- **Spectral cone.** "N nef ⇔ all roots of χ(nΘ + N) are real and ≤ 0." For N = ξ*Θ with ξ = U(g), the roots are
  −ĝ(γ_ρ)·conj ĝ(γ̄_ρ). These are real and ≤ 0 for every g iff every γ_ρ is real (interpolation, g6 Lemma A). So J3 is
  equivalent to RH.
- **Squares cone.** Nef := closure{ξ′ξ}. Then J3 is automatic, and J5 on ξ′ξ reads W(g̃ ∗ g) > 0. That is Weil's
  criterion.
- The per-ξ Hermite/Stieltjes tests are computable and necessary, but each one is Weil's form restricted to the
  commutative subalgebra R[U(h)]. For a fixed Gaussian h the nodes ĥ(γ) decay like e^{−w²γ²/2}, so each test resolves
  only a finite band of zeros (here effectively γ₁ and γ₂).

**Status:** this candidate reduces to Weil's criterion. It is not an impossibility proof. Note that χ is as computable
as Weil's form itself.

### C4. A compact (Kähler) space with a polarized scaling flow: Serre's analogue

If X is compact Kähler, f: X → X is holomorphic, and f*[ω] = q[ω], then the eigenvalues of f* on H^k have absolute
value q^{k/2}. (CITED: Serre, "Analogues kählériens de certaines conjectures de Weil", Ann. of Math. 71 (1960) 392-394;
from memory, UNVERIFIED.) This is Route J with the Hodge-Riemann bilinear relations as the sign. It is the cleanest
known source of a "similitude from a polarization" outside finite fields.

**Obstruction (PROVED, elementary).** Let H* be any cohomology that is homotopy invariant and finite-dimensional or
Hausdorff, and let φ_t be a *continuous flow* on X. Then φ_t ≃ φ₀ = id, so φ_t* = id on H*, so φ_t*[Θ] = [Θ]. This
equals e^t[Θ] only when [Θ] = 0, which contradicts ampleness.

So **no Route J structure with a continuous scaling flow exists on any space with homotopy-invariant cohomology**. Over
F_q, F escapes because it is a discrete endomorphism, not part of a connected family.

Escapes, each SPECULATIVE:
- (a) use only the discrete semigroup (Frobenius at each p, or N^×), losing the archimedean place;
- (b) a cohomology that is not homotopy invariant: leafwise or reduced foliated cohomology (Deninger's programme);
- (c) characteristic one, where Frob_λ: x ↦ x^λ is an automorphism of ℝ_max for every λ ∈ ℝ*₊ and "degree" scales by λ.

This is a genuine obstruction for a whole class of candidates, not just one.

### C5. The characteristic-one square with Frob_λ (escape (c), the Lemma S "yes" branch)

On CC's square, Frob_λ gives graphs Ψ(λ) with real degrees (Γ·ξ₀, Γ·ξ₁) = (1, λ). The multiplier is λ ≠ 1, so this
is the one setting with a genuine continuous similitude. If Dim_ℝ growth records the cone-point excess (Lemma S step 0):
- the pairing is the mixed area, which is Lorentzian for **every** family of jump vectors in a half-plane (Minkowski;
  e9's 2000/2000; PROVED);
- in normalised classes it is −2·A₁ (§1.4), the G_m pairing.

So J3/J5 hold, but for a reason that is independent of the arithmetic, and the form carries no ζ information. The H¹
correction that would carry ζ comes from coincident components at rational ratios (primes) and from the Δ_B excess at ∞
(gate 8). The mixed-area mechanism does not reach that correction.

**Status:** blind (PROVED: Minkowski holds for all jump data). The open part is whether a regularised excess theory
along Δ_B adds an H¹ term while keeping the Lorentzian property. That is gate 8's open question restated. It is not
answered here.

## 4. Gate 5's existence test for Route J (the decisive question)

The question has two halves, which come apart.

**The Riemann-Roch polynomial is checkable without zeros (COMPUTED, §3 C3).** χ(nΘ + D), through its power sums, is
computable to any finite order from Λ(n) and Γ_R. This is genuinely new compared with RR-□: RR-□'s h⁰ and h¹ have no
zero-free candidate, while Route J's χ does.

**Ampleness is not checkable without zeros (PROVED).** On the scaling algebra:
- "Θ ample and ξ*Θ nef for all ξ" is equivalent to "all roots of χ(nΘ + ξ*Θ) are real and ≤ 0 for all ξ";
- that is equivalent to every zero lying on the line, i.e. RH (§3 C3);
- equivalently, the RR polynomial is hyperbolic with respect to Θ on the cone generated by {ξ*Θ}, a Lorentzian/hyperbolic
  property of χ. Lorentzian volume polynomials are the modern form of the Hodge index (CITED: Brändén-Huh, Lorentzian
  polynomials, Ann. of Math. 2020; from memory, UNVERIFIED).

Each finite truncation (one ξ, or a Hankel of finite size) is a computable necessary condition and a sub-family of
Weil's criterion.

**Answer.** As an abstract structure, Route J *records* RH. It is the hyperbolicity of a zero-free-computable polynomial,
which is a zero-location statement. Like de Branges and Lax-Phillips, it passes gate 5 only if the cone comes from
geometry. Over F_q the geometry is "ξ is a morphism of a projective variety". Over Q no candidate supplies it: C1 has
multiplier 1, C2 genus 0, C3 has no geometry, C4 is impossible for flows, and C5 is ζ-blind.

## 5. Verdict

**NO-GO for Route J as a target that is not equivalent to a zero-free statement.**

The obstruction, made precise. Route J needs three things at once:
1. A cohomology on which a **connected** scaling family acts with multiplier e^t. The homotopy theorem (C4, PROVED)
   forces this outside homotopy-invariant theories, into characteristic one or foliated cohomology.
2. A **nef cone stable under that family for a geometric reason**, i.e. "endomorphisms push effective cycles to effective
   cycles". Abstractly this is equivalent to RH (C3, PROVED).
3. An **H¹ that is not of G_m/toric type**, so that the form sees ζ. Mixed-area / Minkowski positivity is blind (C5,
   PROVED; §1.4 computes it as −2A₁).

The existing objects:

| object | 1 | 2 | 3 |
|---|---|---|---|
| CC Jac | no | — | — |
| Bost theta | — | — | no (genus 0) |
| convolution algebra | yes | no | yes |
| Kähler | no (flow) | — | — |
| char-one square | yes | yes | no |

**No object meets all three.** None of the failures is a proof that no Route J structure exists. The only proved
impossibility is C4's: no continuous polarized scaling flow on any space with homotopy-invariant cohomology.

**What would count as progress (SPECULATIVE, for the owner).** Gate 8's regularised excess-intersection along Δ_B in
characteristic one, if it adds to the mixed area an H¹ correction whose Toeplitz symbol is (2 − s_k)-type (the prime
coincidences) while keeping the pairing Lorentzian. That is the one place where items 1 and 2 are already met and item 3
is open. Its Lorentzian property for the corrected form would itself have to be proved geometrically, not checked
against zeros.

`conjecture1_proved = False`.

## Reproduce

Run from `scale1/J/` with `[local engine dir]/venv/bin/python`, BLAS pinned:

```
routej.py   (~6 s)    zeta_hermite.py   (~7 s)
```

`routej.py` imports `B/ffcount.py`, `B/rosati.py` (the R5 enumeration) and gate 6's `dictlib`, read-only. No Lean, no
git; nothing written outside `scale1/J/`.

## Citations

- **Read in full:** Connes-Consani arXiv:2602.15941v1 (PDF fetched from arXiv; text in `J/refs/`).
- **Read in this session:** `RRSquare*.lean`; e9 `LEMMA_S_STEP0_2026-10-13.md`; the gate and B memos.
- **From memory, UNVERIFIED:**
  - Mumford, *Abelian Varieties* §§16, 21 (χ(L)² = deg φ_L; the nef/ample root criterion; Rosati positivity);
  - Serre, Ann. of Math. 71 (1960) 392-394;
  - Bost and van der Geer-Schoof (theta-type h⁰ and Poisson Riemann-Roch on Spec Z̄);
  - Brändén-Huh (Lorentzian polynomials);
  - Hermite's and Stieltjes' moment criteria (standard).
- Connes 1999 (math/9811068): the semilocal trace formula as quoted in CC §9.3 (eq. (20)).

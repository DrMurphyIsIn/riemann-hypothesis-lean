# Theorem N, covering corollary: closing the gap

2026-10-14. Session e4 (lead). Cross-session AI review by bb: PROVED-WITH-CORRECTED-SCOPE ([auditor's tree]/review_thmN_gap/); its fixes are applied below. conjecture1_proved = False.
Nothing here is progress on RH.

**Sources.**
- The corollary: gate11/g11_spectral_foliation.md §2.2, "Corollary for Q" (session 23).
- The referee report: referee/thmN/report.md, item 4.
- How the paper states it: obstruction/paper.tex, claim O51b.
- Symbolic check: `multiplier_check.py`, output in `multiplier_check_out.txt`.

## 0. Summary
The original corollary said: a finite, flow-equivariant, leafwise-holomorphic covering X_K → X_Q that realises some K ≠ Q
inherits the contradiction of Theorem N. The referee found two gaps:
- (a) uniqueness of the transverse measure is not inherited by the cover, so Theorem N cannot be applied to X_K as
  argued;
- (b) earlier still, a ramified closed orbit is incompatible with a smooth α-conformal metric.

The original route through Theorem N also rests on Deninger's heuristic item (29), χ_Co = −log|d_K|, and the referee shows
that item conflicts with α = 1 for every K (item 3).

**This memo replaces the corollary with Corollary N′ below.** N′ is proved by an elementary multiplier argument that
develops the referee's observation (b). It uses none of the following: Theorem N, Candel, uniqueness of the transverse
measure, H̄², the item (29), compactness of X, or fixed points. **Corrected scope (bb review, PROVED-WITH-CORRECTED-SCOPE).** N′ is a
dynamical Riemann–Hurwitz constraint, not a no-go for Deninger. For K ≠ Q, any finite equivariant branched-cover
realisation X_K → X_Q with the orbit/prime bijection must do one of two things:
- carry a leafwise metric on X_K that is SINGULAR along the orbits over ramified primes; or
- leave this class (orbifold, non-manifold, or non-functorial).

The original's "only K = Q" came from (29) and is withdrawn. N′ does not reinstate it. "K = Q" appears below only inside
the smooth hypothesis.

**How to read N′ (added after bb's first remark).**
- **Order of the logic.** Lemma 3 derives e = 1 from the multipliers. Only after that does the true identity
  Σ_j e_j f_j = d (Lemma 2) reduce to Σ_j f_j = d. Nothing presupposes e = 1.
- **Smoothness at branch points is what excludes ramification.** N′ is a no-go for the *smooth, form-level, functorial*
  version of the dictionary. It is not a no-go for Deninger's programme.
- **Same species as Fact A(b).** There, a compact preserved leaf forces α = 0. Both say that conformality on forms is too
  rigid, which matches Deninger's remark that (11) on forms "is a much stronger condition than for cohomology classes".
- **The precise reading.** Ramification must live in a singular or orbifold structure along the knots (§5), or the
  realisation must be non-functorial. N′ says the smooth class has no room for it.

## 1. Setting
- X: a lamination by Riemann surfaces, not necessarily compact.
- φ^t: a flow mapping leaves to leaves, leafwise holomorphically.
- g: a smooth leafwise Riemannian metric in the conformal class, conformal for the flow:
  g(Tφ^t v, Tφ^t w) = e^{αt} g(v, w) on TF, with α ≠ 0. "Smooth" means non-degenerate at every point.
- Closed orbits are transverse to the leaves. Each closed orbit therefore meets each plaque in a discrete set.

A **finite branched covering** π: X̃ → X of degree d is a continuous proper surjection with the following properties.
- It is a d-sheeted covering off a closed set B ⊂ X.
- B is a LOCALLY FINITE union of closed orbits and fixed points, which is the setting of the original corollary.
  Local finiteness is a hypothesis; bb required it to be stated.
- It is a leafwise holomorphic map, flow-equivariant (π ∘ φ̃^t = φ^t ∘ π) for a flow φ̃^t on X̃ of the same kind.
- X̃ carries its own smooth leafwise metric g̃, conformal with some factor e^{α̃t}.

Note that g̃ is not required to be π*g. That pull-back degenerates at branch points.

## 2. Three lemmas

**Lemma 1 (multiplier is intrinsic; PROVED).**
- Let y lie on a closed orbit of period T. The map φ^T sends the leaf F_y to itself and fixes y, because leaves go to
  leaves and φ^T(y) = y.
- Its derivative at y is multiplication by a complex number λ in a holomorphic coordinate.
- Conformality at the single point y gives g_y(λv, λv) = e^{αT} g_y(v, v), so |λ|² = e^{αT}.
- The same holds at a fixed point x for every t: |λ_t|² = e^{αt}. This is Fact A's computation.

**Lemma 2 (fibre bookkeeping; PROVED).** Let γ be a closed orbit of X with period T. Then:
- π^{-1}(γ) is a finite union of closed orbits γ̃_1, …, γ̃_k of X̃;
- the periods are f_j T for positive integers f_j;
- the leafwise local degree e_j of π is constant along γ̃_j;
- Σ_j e_j f_j = d.

The same holds for a fixed point x with every f_j = 1, i.e. π^{-1}(x) consists of fixed points x̃_j with Σ_j e_j = d.

*Proof.*
1. Fix y ∈ γ. The fibre π^{-1}(y) is finite because π is proper and has discrete fibres.
2. By equivariance, φ̃^T permutes π^{-1}(y). The cycles of this permutation are the intersections of the orbits γ̃_j
   with the fibre, and f_j is the length of the j-th cycle. So γ̃_j is a closed orbit of period f_j T.
3. The local degree is constant along γ̃_j: φ̃^s is a leafwise biholomorphism that intertwines π near ỹ with π near
   φ̃^s(ỹ).
4. Take a plaque D through y. B meets D discretely, so a generic point of D has exactly d preimages. π^{-1}(D) is a
   finite union of plaques, each mapping properly and holomorphically onto D. The sum of their degrees is therefore d,
   and so is the sum of the local degrees over π^{-1}(y). That sum is Σ_j e_j f_j.

At a fixed point the permutation is trivial, which gives Σ_j e_j = d. ∎

**Lemma 3 (branching changes the factor; PROVED, symbolic check in `multiplier_check.py`).**
- Let ỹ ∈ γ̃_j have local degree e = e_j and f = f_j. In centred leafwise coordinates π(w) = w^e. Write
  φ^{fT}(z) = λ^f z + O(z²) and φ̃^{fT}(w) = μw + O(w²).
- Equivariance gives μ^e w^e + … = λ^f w^e + …, so μ^e = λ^f.
- Lemma 1 for X̃ (period fT) gives |μ|² = e^{α̃fT}. Lemma 1 for X gives |λ^f|² = e^{αfT}.
- Hence α̃ = α/e.
- At a fixed point the same argument with f = 1 and every t gives α̃ = α/e.

## 3. Corollary N′ (topological form; PROVED)
In the setting of §1, assume one of the following:
- α̃ = α, or
- some periodic point or fixed point of X̃ is unbranched.

Then π is unbranched at every periodic point and every fixed point, so π is an honest (unbranched) finite covering.
Moreover, for every closed orbit γ of X, Σ_j f_j = d, and every fixed point of X has exactly d preimages.

*Proof.* α̃ is a single global constant. Lemma 3 gives α̃ = α/e at every branched point. Under either assumption,
α̃ = α, so e = 1 everywhere. Lemma 2 then gives Σ_j f_j = d. ∎

## 4. Arithmetic consequence (PROVED, given the dictionary items listed)
Suppose X_Q realises ζ and X_K realises ζ_K. The items below come from two sources.
- **(K1a, Deninger's; heuristic: math/0505354 §6, 2301.11643 §3)** Closed orbits of X_K correspond to finite primes P of
  K, with period log N(P).
- **(K1b, OUR ASSUMPTION, not Deninger's)** There is a finite branched leafwise cover π: X_K → X_Q of §1, with π mapping
  γ̃_P onto γ_p for P | p, and every closed orbit over γ_p is some γ̃_P.
  - Deninger's functoriality is itself heuristic (math/0505354 §8.7).
  - He states that X_dyn "cannot be a manifold".
  - His actual construction (1807.06400: primes ↔ compact packets of orbits, infinite-dimensional) lies OUTSIDE N′.
  - (bb review item 1; citations as reported by bb, not re-read by the lead.)
- **(K2)** Fixed points of X_K over x_∞ correspond to the infinite places of K.
- **(K3)** α = 1 on both X_Q and X_K. This is redundant: any unramified prime already gives α̃ = α through Lemma 3.

Under these items, Lemma 2 gives f_j = log N(P)/log p = f(P|p). Corollary N′ (with α̃ = α, which also follows from any unramified prime; K3 is not needed) then gives, for every
prime p,

  Σ_{P | p} f(P|p) = d, and r_1 + r_2 = d.

Combine this with Σ_{P|p} e(P|p) f(P|p) = n = [K:Q]:
- An unramified p gives d = n.
- A ramified p would give Σ f < n = d. That is impossible, so K has no ramified finite prime.
- By Minkowski, |d_K| = 1 forces K = Q.
- Independently, r_1 + r_2 = n = r_1 + 2r_2 forces r_2 = 0.

The script sanity-checks the bookkeeping Σf < n ⇔ p | d_K for Q(i), Q(√5), Q(∛2) and Q(ζ_5) at p < 30.

**Statement for the record.** For K ≠ Q, there is no finite, flow-equivariant, leafwise-holomorphic branched covering
X_K → X_Q satisfying (K1a), (K1b) and (K2) in which the leafwise metric on X_K is SMOOTH and conformal along the orbits
over ramified primes.

The earlier citation "2204.02714 (2.10)" for this functoriality was WRONG: (2.10) concerns eigenvalues and Artin L, not a
covering. The same mis-citation is in g11 §2.2; that is session 23's file, and the lead did not edit it.

The argument does not use compactness or fixed points (the finite primes alone suffice). It therefore applies equally to
variants where ∞ is an end, as long as the closed orbits carry smooth conformal leafwise metrics.

## 5. What this does not say, and the exits
- **Not a non-existence result for X_K on its own.** A K-system with no map to X_Q is untouched (non-functorial exit).
- **Singular metrics: GENUINELY OPEN.** π*g has cone angle 2πe along ramified knots and IS conformal with the same α
  (bb, cone_check.py). Lemma 1 fails there, so N′ says nothing about this class. The conjectured foliated Riemann–Hurwitz
  term of g11 §2.5 can only live here. CONJECTURED: the cone term changes the Lefschetz contribution of γ̃_P.
- **Orbifold structure along γ_p.** If γ_p carries isotropy Z/m_p, multipliers are computed in orbifold charts, and
  branching of order e | m_p is invisible. A single X_Q would then need m_p divisible by e(P|p) for every K. That is
  unbounded: Q(ζ_{p^k}) has e = p^{k−1}(p−1). So no single finite-orbifold X_Q serves every K. It could serve finitely
  many fields. Whether orbifold knots are compatible with ε_γ = +1 and the weight log p in the trace formula is NOT
  checked here (CONJECTURED: no). The exit is closed only for FINITE isotropy. PROFINITE isotropy, as plausibly in
  Deninger's quotient, stays OPEN (bb's guess, unchecked). At ∞ the Z/2 orbifold point of g11 §2.3 does absorb complex places, so the r_2 = 0 part
  of §4 does not survive an orbifold x_∞. The finite-prime part does.
- **Conformality only on cohomology.** This is Deninger's own exit (Kähler identities). N′ is a statement about forms.

## 6. Relation to the review and proposed labels
- Referee item 4, first gap ("uniqueness not inherited"): bypassed. N′ never uses transverse measures.
- Referee item 4, second gap ("ramified orbit multiplier p^{f/e}"): this is Lemma 3. N′ develops it into a complete
  argument by adding Lemma 2 (fibre bookkeeping) and §4 (unramified primes force d = n). The core idea is the referee's;
  the bookkeeping and the conclusion are new here, reviewed by bb (PROVED-WITH-CORRECTED-SCOPE).
- Referee item 3 (naturality forces χ_Co = 0 for every K): unaffected. N′ does not touch χ_Co.

Proposed labels:
- g11 §2.2 Corollary for Q: replace with "GAP (as argued); SUPERSEDED by Corollary N′ (thmN_gap/corollary_fix.md)".
- Corollary N′: "PROVED-WITH-CORRECTED-SCOPE (cross-session AI review, bb,
  [auditor's tree]/review_thmN_gap/)". It is a dynamical Riemann–Hurwitz constraint.
- §4: "PROVED given K1a (Deninger, heuristic), K1b (our covering assumption), K2, and smoothness of the X_K metric over
  ramified primes".
- multiplier_check.py is ILLUSTRATIVE only: it hard-codes |μ|² = (e^{αT})^{f/e}.
- Paper O51b: proposed revision. The covering corollary as argued is a gap. The corrected version (Corollary N′, a
  dynamical Riemann–Hurwitz constraint) shows that in a finite equivariant branched-cover realisation of K ≠ Q, the
  leafwise metric must be singular (cone angle 2πe) along the orbits over ramified primes, or the realisation must
  leave the manifold, functorial class. It uses neither (29) nor Theorem N. "Smooth" stays inside the conclusion.
  Paper revisions are on hold until bb's verdicts; publication is the user's call.

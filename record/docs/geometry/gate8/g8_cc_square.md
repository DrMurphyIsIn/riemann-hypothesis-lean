# Gate 8: Connes-Consani's square tested against Conjecture RR-□

Date 2026-10-13. Agent g8-ccsquare. AI work, not reviewed. conjecture1_proved = False. Nothing here is progress on RH.
Target: Arda main, `RRSquare.lean` (`RRAxioms`, `RRAxiomsDomain`, `hodge_index_of_domain`), `RRSquareLink.lean`, and
`telperion/research/rr_square/RR_SQUARE_STATEMENT_2026-10-12.md`, all read from `origin/main` and not edited.
Sources were read as arXiv PDF text in `gate8/ccsquare/`: 1405.4527, 1502.05580, 1507.05818, 1603.03191, 1509.05576,
1703.02325, 1805.10501, 1910.14368, 2205.01391, 2306.00456. For 2602.15941, 2606.06604 and 2609.00299 I read the
abstracts and introductions and grepped the full text. Toy code is in `gate8/ccsquare/toy_cp_square.py` (BLAS pinned to 1).

Labels: PROVED (theorem cited), COMPUTED, CONJECTURED, SPECULATIVE, and FROM MEMORY for anything not read here.

## Per-axiom verdict

| RR-□ item (Lean field) | what CC's square provides | verdict |
|---|---|---|
| `Div ⊇ V` (graphs as divisors) | The square is a topos N̂^{×2} with the semiring Z_min ⊗_B Z_min, reduced to Conv≥(Z×Z) (1502.05580 Def 6.10, Prop 6.19, Prop 6.21, Def 6.22). Ψ(λ) are **congruences**, i.e. quotients (Prop 6.13). There is no Cartier-divisor theory on the square. The rational Ψ(r) are corner loci of Newton polygons (§2a); irrational Ψ(λ) are only limits (Prop 6.16). | **UNDEFINED.** Rational graphs are Cartier-ready; irrational ones are not locally principal. |
| `Prin` | Over B the reduced square has only constant global sections (§2a), so Prin = 0 trivially. No semifield of rational functions is built for the scaling-site square. | **UNDEFINED** |
| `deg`, `deg_ι` (axiom 1) | A prescription: Ψ(λ) has degree λ and codegree 1, so D(f) = ∫ f(λ)Ψ(λ) d*λ has degree ∫ f du and codegree ∫ f d*u (1805.10501 §3.1). These are the two pole terms. | **PRESCRIBED on V** (fiat). Undefined off V. Vanishing on Prin cannot be posed. |
| `h0`, Dim | Proved only on the periodic orbit C_p: H⁰(D) = {f : D + (f) ≥ 0} (eq. (25)), Dim_R = lim p^{-n} dim_top H⁰(D)^{p^n} (eq. (28)), Dim_R = deg for deg ≥ 0 (Thm 5.17). On the square CC call H⁰ "straightforward" (1805.10501 Intro) but never define it. | **UNDEFINED** on the square. PROVED on C_p. |
| `eff`, first half (h0 > 0 ⇒ effective mod Prin) | Formal for any Cartier theory with H⁰ as in (25): a nonzero section f gives D + (f) ≥ 0. On C_p, Dim > 0 forces a nonzero section, because constants have Dim 0 (proof of Thm 5.17(i)). | **HOLDS by construction**, once Cartier divisors exist. PROVED on C_p. |
| `eff`, second half (effective ⇒ deg > 0 or principal) | On C_p it is elementary: a nonzero effective divisor has deg > 0, since D(H) ∈ H ⊂ ℝ (Prop 5.4). On the square it needs fibres ξ₀, ξ₁ and positivity of the intersections of effective divisors with them. Neither is defined. | **UNDEFINED.** This is where the Euler product would enter. |
| `compat` (Prin ∩ V ⇒ B v v = 0) | The pairing exists only on the graph span, and Prin does not exist. | **UNDEFINED.** Probably vacuous: gate 7 found no principal relations in the test space. |
| B on V (the window data B = −c Re weilForm) | D•D′ := ⟨D ⋆ D̃′, Δ⟩, evaluated with the counting distribution N(u) (1805.10501 §3.1 eq. (14); 1509.05576 §4.3.2). It equals Weil's form **by construction**, taken from the trace formula and not from intersections on the square. Orientation: s(f,f) ≤ 0 on the primitive part ⇔ RH (1805.10501 (12)), which is Lean's B up to a positive scale. | **BY FIAT.** It matches Weil. It is not derived from the square. |
| pole-free ⇒ degree 0 | Follows from the prescription above. | **HOLDS** (prescribed) |
| `rr` with Serre duality | None. "The problem, which is still open … an appropriate definition of the sheaf cohomology H¹ … H² can be given by turning Serre duality into a definition" (1805.10501 Intro). 1703.02325 builds Ext functors, but Čech complexes pick up spurious contributions from null elements. Connes's hoped-for form is Dim H⁰(D) + Dim H⁰(−D) ≥ ½ D.D (1509.05576 §4.3.2). No later CC paper addresses the square (§3). | **UNDEFINED / OPEN** |
| `h1_nonneg` | There is no H¹. In Lean, h1 can be taken to be the defect in the RR identity, so h1 ≥ 0 is equivalent to the RR inequality on V. | **UNDEFINED.** It reduces to RR. |
| `domain` (or `bound`) | e9's C_p argument carries over to any square whose sections are ℝ_max-valued with product = pointwise sum, filtered by an ultrametric norm (Prop 5.15(ii) type), with Dim a normalised dim_top of sup-metric subspaces (Engelking Thm 1.1.2, 1.7.7). The degree bound is not available. | **HOLDS CONDITIONALLY** (domain). The bound is UNDEFINED and not needed. |

In short, CC's square provides the **objects**: a square, a one-parameter family of graphs with a composition law, and
a degree prescription. It also provides the **target numbers**: the pairing, defined from the trace formula. It does not
provide the **geometry that would produce them**: Cartier divisors, principal divisors, H⁰ with Dim, H¹, Serre duality,
or an intersection product computed on the square. The axioms that hold, namely domain, the first half of eff, and
pole-free ⇒ degree 0, are the formal ones. The two axioms that carry the content, the RR index identity and the
positivity half of eff, are undefined.

## 1. What the square is (read from the texts)

- **The square** (PROVED, 1502.05580 §6). The unreduced square is the topos N̂^{×2} with Z_min ⊗_B Z_min ≅ Sub≥(Z×Z)
  (Prop 6.6, 6.7). This semiring is not multiplicatively cancellative (the example after Lemma 6.18). Its cancellative
  reduction is Conv≥(Z×Z), the Newton polygons with convex hull of union and Minkowski sum (Prop 6.19, 6.21; Def
  6.22). Its points over ℝ_max^+ are pairs of points of the arithmetic site (Prop 6.11, Rem 6.23).
- **Frobenius correspondences** (PROVED). For rational r = n/m, Ψ(r) is the range of μ∘Fr_{n,m}. Prop 6.12(iii)
  identifies it with m_r(Σ q^{n_i}⊗q^{m_i}) = q^{inf(r n_i + m_i)}. For real λ, F(λ,q) gives the congruence (36),
  which is a limit of rational ones (Lemma 6.15, Prop 6.16, eq. (37)).
- **Composition** (PROVED, Thm 7.7 = Thm 1.2). Ψ(λ)∘Ψ(λ′) = Ψ(λλ′) if λλ′ ∉ Q or if λ, λ′ are both rational. If λ, λ′
  are irrational with λλ′ ∈ Q, then Ψ(λ)∘Ψ(λ′) = Id_ε∘Ψ(λλ′), with Id_ε the tangential deformation of Def 7.6. The
  proof states the special case explicitly: **Ψ(λ)∘Ψ(λ⁻¹) = Id_ε for irrational λ.** The essay (1509.05576 (31)-(32))
  writes Id_ε for the same object.
- **The scaling site and C_p** (PROVED, 1603.03191 §5). These give Cartier divisors (Prop 5.2), deg with P ⊂ ker deg
  (Prop 5.4), Div/P ≅ ℝ × Z/(p−1) (Thm 5.6), theta functions (Thm 5.12), H⁰ (eq. (25)), vanishing for deg < 0 (Lemma
  5.13), the norm filtration (Def 5.14, Prop 5.15), and Dim_R H⁰(D) = deg D with Dim H⁰(D) − Dim H⁰(−D) = deg D (Thm
  5.17). This is a genus-1-shaped curve statement: K = 0 and no h¹ term.

## 2. Findings on the square (new here)

**(a) The square over B is toric local geometry. Its graphs are monomial valuations.** (PROVED, elementary
identification from Prop 6.13 and 6.19.) Read q^{n}⊗q^{m} as the monomial xⁿyᵐ. Then −log_q F(λ,q)(x) = inf(λ n_i + m_i)
is the monomial valuation with weights (λ, 1). Conv≥(Z×Z) is the semiring of Newton polyhedra, and Prop 6.19 says a
Newton polyhedron is determined by its monomial valuations. On the point chart (s₁, s₂) ∈ (0,∞)², with s = −log q,
every element C acts as the homogeneous tropical polynomial h_C(s) = min_{(a,b)∈C}(a s₁ + b s₂). Its corner locus is a
union of rays s₁ = λ_e s₂, one for each edge e of C. Each ray is a graph Ψ(λ_e), and it is weighted by the edge. So:
- Rational Ψ(r) are tropical divisors of elements of the structure semiring, which makes them Cartier candidates. An
  irrational ray is not the corner locus of any function with integer (or H_p) gradients. That is the divisor-theoretic
  form of CC's Diophantine-limit description.
- Global sections over B are Fr_{n,m}-invariant. Only ∅ and ℝ²₊ are fixed by every (a,b) ↦ (na, mb), so they are B,
  as for the site itself (Prop 3.5). There are no nonconstant global rational functions, hence Prin = 0 over B.
- FROM MEMORY, not read here: the intrinsic pairing of Newton polyhedra is the local mixed covolume (Kouchnirenko;
  Teissier's e(I|J)² ≤ e(I)e(J)). On monomial valuations it is a min-type kernel, like the negative-definite
  exceptional curves of Mumford. It depends on (λ, λ′) and not on λ/λ′, and it sees no primes. So the square's
  **intrinsic** local geometry is not Weil's pairing. The zeta content can only enter through the scaling-site
  structure and N(u).

**(b) Every intersection of graphs is an excess intersection.** (PROVED, elementary, from 1502.05580 §4.1 and the
discussion after Thm 3.8.)
- Fr_λ is the identity on the points defined over B, which are the archimedean fixed locus ("the points … which
  correspond to v = ∞ are the points … defined over B"). So every Ψ(λ) contains the diagonal Δ_B of those points. All
  graphs share one component.
- Away from Δ_B, in log coordinates on the point chart, the graphs are the parallel lines u₁ − u₂ = log λ. The N^{×2}
  action identifies (u₁, u₂) with (u₁ + log n, u₂ + log m). So two graphs meet exactly when λ/λ′ ∈ Q, and then they meet
  along whole components.
- Hence the prime terms of N(u), which are supported on u ∈ N, can only come from coincident components. The
  archimedean term κ(u) = u²/(u²−1) (1502.05580 (14)) is absolutely continuous in u, so it can only come from the
  common component Δ_B.
- So any geometric derivation of CC's pairing must be a **regularised excess-intersection theory**. A naive
  transversal count gives 0 for almost every pair. This is why the pairing is defined as a distributional trace, and it
  locates what "by fiat" currently hides.

**(c) Id_ε sits exactly where the pairing is evaluated.** (PROVED for the location. SPECULATIVE for the meaning.)
D(f)⋆D(f)~ is assembled from the compositions Ψ(λ)∘Ψ(λ′)^T = Ψ(λ)∘Ψ(1/λ′), and ⟨·, Δ⟩ picks out ratio 1. By Thm 7.7, at
ratio 1 the composition is Id_ε for almost every λ, not Δ. So the self-intersection term needs ⟨Id_ε, Δ⟩, the
intersection of the diagonal with its own tangential deformation. CC (1805.10501 §3.4) speculate that the divergent
log Λ coefficient of f(1) comes from "the lack of good definition of self-intersection of the diagonal". Thm 7.7 already
gives them the canonical first-order normal direction they would need.

**(d) Normalisation mismatch.** (COMPUTED from the texts.) 1509.05576 §4.3.2 has ½ D(f).D(f) = s(f,f), while
1805.10501 (14) has s(f,f) = D•D with topological side ½ D•D. They differ by a factor of 2. This does not affect the
sign or the Lean statement, which carries an arbitrary c > 0. Anyone fixing a convention should use one source
consistently.

**(e) No single-orbit RR-□ with CC's real degrees.** (PROVED, conditional on the stated intersection numbers;
COMPUTED in exact arithmetic.)
- Take the square C_p × C_p of one periodic orbit (CONJECTURED to be the restriction of the scaling square). Use fibres
  ξ₀, ξ₁ and graphs Γ_μ of scaling by μ, for μ ∈ Q_{>0} not in p^Z. Use CC's real degrees: Γ_μ·ξ₀ = 1 and Γ_μ·ξ₁ = μ,
  "Ψ_λ is of degree λ".
- Disjointness: scaling by μ/ν has no fixed point on C_p unless μ/ν ∈ p^Z, so Γ_μ·Γ_ν = 0. K = 0 (the genus-1 shape of
  Thm 5.17), so Γ_μ² = 0.
- The primitive parts P_μ = Γ_μ − μξ₀ − ξ₁ then have Gram matrix −(μ + ν), which has signature (1, 1). For p = 2,
  v = P₁ − (5/6)P_{3/2} gives B(v, ξ₀+ξ₁) = 0, B(v, v) = 1/12 > 0 and B(f, f) = 2.
- `hodge_index_of_domain` (contrapositive), with the domain property that is automatic in characteristic one, then
  gives: **no construction on a single orbit can satisfy the RR index identity with h¹ ≥ 0 for this pairing.** With
  topological degrees (1, 1) the Gram has one positive direction, so the Hodge index holds, but the pairing is blind to
  zeta.
- Independently (COMPUTED, `toy_cp_square.py` (2)): the local p-term of Weil's form on a window has many positive *and*
  many negative directions in either orientation. For p = 2 at L = 2, 4, 8, 16 the positive counts are 39, 64, 115, 226,
  growing linearly.
- So the per-orbit pieces fail. The Hodge index can only hold through the global coupling: other primes at rational
  ratios, and the archimedean stratum Δ_B. This agrees with gate 7 ("the content sits in the non-local coupling").

**(f) e9's p-line blocks, read in the square** (addendum, 2026-10-13; source
`[auditor's tree]/euler_lift/EULER_LIFT_2026-10-13.md`; code `ccsquare/pline_counts.py`).
- *What a p-line is.* A p-line {m p^e} is the forward orbit of the lattice point m under the sub-semigroup generated by
  Ψ(p). On integers the composition is exact: Ψ(p)^e = Ψ(p^e) (Thm 7.7, rational case). The block weights
  log p · p^{−|i−j|/2} are exactly the finite-place term of the counting distribution, Σ_m log p g(p^m) (1502.05580
  (15)). That term is the contribution of the periodic orbit C_p, the fixed locus of Ψ(p^e) (§4.1). So the line split is
  the **orbit-by-orbit factorisation** of the trace pairing, one C_p per prime. The p-free base point m labels the test
  function, not a curve on the square.
- *What the geometry does to a line.* On the orbit square C_p × C_p the whole line collapses. The graphs Γ_{p^e} all
  coincide with Δ (§2(e)), so the e-direction survives only as the excess-intersection distribution in the family
  parameter u, not as distinct divisors. No divisor or curve of the square realises a line as a k-dimensional block.
- *One positive direction per short line.* Nothing local in CC reflects it. It is Perron-Frobenius for a nonnegative
  matrix (Λ ≥ 0), and CC's C_p theory has no signature statement.
- *Lines of length ≥ 5-6.* Their extra positives are Szegő asymptotics of the same periodic local p-symbol as in §2(e).
  The zero-diagonal Toeplitz block with entries p^{−|i−j|/2} has ⌈k · arccos(p^{−½})/π⌉ positive directions
  (COMPUTED, lengths 2-12):
  - p = 2: one positive up to length 5, two from length 6;
  - p = 3: two from length 5;
  - p = 5 and 7: **two already at length 4**.
- *Correction to e9's "≤ 4".* "Every line of length ≤ 4 has one positive" holds only because at N ≤ 120 the long lines
  belong to p = 2 and 3. For p = 5 the line {1, 5, 25, 125} would have two positives.
- *The crossings.* The crossing structure (p- and q-lines meeting at multiples of pq) is the N^{×2} identification of
  §2(b), where graphs coincide at rational ratios. Its relation count is what has to give "#lines − 1", and that is
  Weil again.
- Verdict: the lines correspond to the C_p (one per prime) and to Frobenius sub-semigroups. The one-positive property
  and its breakdown on long lines are properties of the local p-symbol, not of any structure CC define.

## 3. Riemann-Roch on the square: what exists

- **CC's own statements** (read).
  - 1509.05576 §4.3.2: "what is missing is an intersection theory and a Riemann-Roch theorem on the square of the
    arithmetic site"; "so far the Riemann-Roch formula in tropical geometry is limited to curves and there is no Serre
    duality". It hopes for Dim H⁰(D) + Dim H⁰(−D) ≥ ½ D.D.
  - 1805.10501 Intro, §3, §3.4: H¹ is open. The plan moves to a complex lift: a five-step programme that would deduce
    existence in characteristic one by tropical descent from Hirzebruch-Riemann-Roch on Γ². CC call step 3 "the most
    problematic", because Aut(ℝ_max) = ℝ*₊ is lost; §7 only partly settles it, via the Witt construction.
  - 1910.14368 (2019) still names "the need to formulate a Riemann-Roch formula on its square".
  - After 2019: 2205.01391 and 2306.00456 prove Riemann-Roch for Spec Z̄ over the sphere spectrum, with integer
    dimensions and Serre duality. These are **curve** statements; 2306.00456 Thm 1.1 has the genus-0 shape. 2602.15941
    (Jacobian), 2606.06604 (Fargues-Fontaine) and 2609.00299 (absolute twistor line) contain no square, no intersection
    product and no RR. Grep checked "square", "intersection" and "Riemann-Roch", and every hit was unrelated. The F1
    survey's "strategic drift" reading is confirmed.
- **Reference points** (statements checked in e9's PDF texts).
  - Cartwright 1511.00650 Conj 3.6: h⁰(D) + h⁰(K−D) ≥ ½ D·(D−K) + χ for 2-dimensional tropical complexes. It is open
    in general.
  - Sumi 1809.10987 Cor 48: h⁰(D) + h⁰(−D) ≥ ½ D² on tropical abelian surfaces. This is exactly Connes's hoped-for
    inequality with K = 0, and with the domain property it would give the Hodge index. But Sumi's surfaces have
    translation holonomy, while CC's orbits have radiant (Hopf) holonomy λ ↦ pλ, with slopes in the dense group H_p. CC
    (1603.03191 Intro) flag the operator λ²∂²_λ versus ∂²_u as the source of the differences. Sumi does not transfer as
    it stands.
- **Lean dictionary.** With K = 0, χ = 0 and a = 0, Connes's inequality on V is exactly `rr` + `h1_nonneg`, with
  h1 := the defect. Since `hodge_index_of_domain` uses only h0(K + K) = h0(0) = Dim(constants) = 0, Connes's inequality
  plus the automatic domain property would suffice. The whole gap is therefore that one inequality, together with a
  geometric pairing that makes it non-circular (by `collapse`).

## 4. The most tractable missing piece

Everything that carries content passes through H⁰ on a 2-dimensional characteristic-one object, and that has never been
computed. The cheapest place to compute it is one orbit. There the outcome is decidable either way and does not involve
the zeros, so `collapse` does not make it circular.

**Lemma S (2-dimensional type-II Riemann-Roch on the single-orbit square).**
- *Setup.* Let X_p = (ℝ*₊)²/(p^Z)². Its structure sheaf is the sheaf of continuous convex piecewise-affine functions
  with gradients in H_p², invariant under (λ₁,λ₂) ↦ (pλ₁,λ₂) and (λ₁,pλ₂). Define the sheaf of fractions K_p and
  Cartier divisors K_p^×/O_p^× as in 1603.03191 Prop 5.2.
- *Sections and dimension.* H⁰(D) = {f ∈ K(X_p) : D + (f) ≥ 0}. ‖f‖_p = max over points of |∇f|_p/λ, componentwise as
  in Def 5.14. Dim_R H⁰(D) := lim_{n→∞} p^{−2n} dim_top H⁰(D)^{p^n}.
- *Claim.* For D in span_Z{ξ₀, ξ₁, Γ_r : r ∈ Q_{>0}}, with Γ_r = {λ₂ = rλ₁} Cartier and ξ_j the fibres:
  1. the limit exists, and Dim_R H⁰(nD) = ½ n² q(D) + O(n) for D nef, for an explicit quadratic form q;
  2. Dim_R H⁰(D) + Dim_R H⁰(−D) ≥ ½ q(D) for all such D;
  3. q is identified. It is either the topological form, Γ_r·ξ₁ = 1, or CC's real-degree form, Γ_r·ξ₁ = r.
- *What follows.* By §2(e) and `hodge_index_of_domain`, (2) can hold only if q has at most one positive direction. So
  the lemma either proves a Sumi-type inequality on a radiant affine surface with dense slopes (the 2-dimensional
  analogue of Thm 5.17) and shows that sections force topological degrees, or it shows that CC's Dim_R does not extend
  to two dimensions with the real-degree pairing.
- *Tools available.* The theta functions of Thm 5.12, which on a product give box products. The Frobenius rescaling of
  Lemma 5.18(ii), which explains the p^{−2n}. The dimension counts of Lemma 5.19 and Appendix A.
- *Expected outcome* (CONJECTURED). Part (1) holds with q the topological form, and q has rank 2 on this span. The
  single orbit then carries no zeta information. That would confirm with a theorem what §2(b) and §2(e) indicate: the
  RR content of the scaling square lives in the regularised excess intersection along Δ_B and in the coincidences at
  rational ratios. The next lemma after S would be the Δ_B-excess term computed with Id_ε (§2(c)), tested against κ(u)
  and the constant ½(log π + γ). I rate that one SPECULATIVE and much harder.

## Files

- `gate8/ccsquare/*.pdf`, `*.txt`: arXiv sources (2015-2026 CC papers, Connes's essay).
- `gate8/ccsquare/pline_counts.py`: §2(f) p-line block positive counts.
- `gate8/ccsquare/toy_cp_square.py`: §2(e) Gram computations, the exact violating vector, and the local p-term
  signature counts.

## Addendum (FF-1, 2026-10-17)

Applied by the FF-1 lead on bb's review of track D (`[auditor's tree]/review_ff1/REVIEW_D.md` §8, rows 4–5, corrected forms; AI
review, NOT an operator read-back). Pre-edit copy: `gate8/out_pre_ff1/g8_cc_square_pre_2026-10-17.md`. The original lines
above are unchanged. conjecture1_proved = False.

**On §2(e), :100–117 ("No single-orbit RR-□ with CC's real degrees").** The conditional result stands as stated: for the
disjoint pairing Γ_μ·Γ_ν = 0 with CC's real degrees, the primitive Gram has signature (1, 1) and the Hodge index fails. What
over-reaches is the heading. Lemma S step 0 (`[auditor's tree]/lemma_s/LEMMA_S_STEP0_2026-10-13.md:8–18`, COMPUTED exact)
shows that the disjointness Γ_μ·Γ_ν = 0 is an assumption: a mixed-area pairing of the jump vectors has the SAME real degrees
Γ_μ·ξ₀ = 1, Γ_μ·ξ₁ = μ, gives Γ_μ·Γ_ν = |μ − ν|, has signature (1, 6) on the same span, and satisfies the Hodge index. Step 1
(`LEMMA_S_STEP1_2026-10-13.md:6–12`, PROVED elementary) shows that on the compact X_p with CC-style structure neither pairing
is on Cartier classes, because graph coefficients vanish there. The local p-term signature counts at :113–115 are unaffected.

**On §4, Lemma S, :180–189.** The setup at :186 says "with Γ_r = {λ₂ = rλ₁} Cartier". On the compact single-orbit square X_p
with the structure sheaf of :182–183 and untwisted gluing, Γ_r is NOT Cartier: every Cartier divisor supported on fibres and
graphs has zero graph coefficient (`LEMMA_S_STEP1` Proposition, :6–12, PROVED elementary; Lean core
`telperion/examples/weil_form_enclosure/lean/LemmaSCore.lean`). Lemma S must therefore be restated on a model in which graph
classes are divisors: the Frobenius-twisted X_p or the compactified cylinder Y_p (`LEMMA_S_STEP1:29–38`). Neither model is
defined in Connes–Consani's papers (`STEP1:33–38`). Claim 3's list of candidate forms should include the mixed-area form of
step 0: Γ_r·ξ₀ = 1, Γ_r·ξ₁ = r, Γ_r·Γ_{r′} = |r − r′|.

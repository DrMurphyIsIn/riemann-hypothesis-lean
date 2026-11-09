# M1: a sign source over ℤ (lead, 2026-11-01). Same-session, unreviewed. conjecture1_proved = False.

**Context.** The user asked for positivity at every L to be proved, and then for the lead to proceed with M1 directly. Positivity at every L is Weil's
criterion, i.e. RH. M1 is the located missing ingredient (Z5 Theorem M, bb PASS). Labels: PROVED / CITED-READ / FROM MEMORY.
Nothing FROM MEMORY is load-bearing.

## 0. Summary
1. **The tautology trap (Z5 §4.4, level 1).** Defining the pairing on the square as Weil's form makes M1 true by definition
   and M3 = RH. Any genuine M1 needs the SIGN to come from a different structure: a non-negative dimension count, as in Weil's
   surface proof, or a point-count inequality, as in Bombieri–Stepanov.
2. **New route M1′, Bombieri–Stepanov, which needs NO surface.** The elementary proof of RH for curves over F_q uses only:
   - (a) Riemann–Roch on the CURVE;
   - (b) the Frobenius x ↦ x^q being ADDITIVE on the function field;
   - (c) a non-negative count of fixed points;
   - (d) "a nonzero function vanishes, with multiplicity, at no more points than its degree".

   (Template FROM MEMORY: Stepanov 1969, Bombieri Sém. Bourbaki 430, 1973.)
   - Over ℤ, (a) exists at curve level (Connes–Consani, Riemann–Roch for Spec ℤ̄, 2205.01391, CITED-READ by Z5 §2.4).
   - (b) holds in characteristic one, where Fr_n(x) = xⁿ is additive on max-plus semirings (the arithmetic site, FROM MEMORY).
   - (c) Λ(n) ≥ 0 exists as a number (Z5 Lemma M-fake). But a fixed-point count of the SAME additive Frobenius as (b) is
     NOT on record (bb).
   - (a) exists, but its compatibility with (b) and (e) is not shown (bb).
   - So Z5's blocker "no surface" does not by itself block M1′. That is the reassortment. The joint (a)+(b)+(c) structure
     is open.
3. **The crux, LOCATED.** Stepanov's auxiliary function f = Σ g_i^q h_i vanishes to high order at every rational point because
   of CANCELLATION: a nonzero linear combination is 0 there, with Hasse derivatives. In characteristic one, addition is
   idempotent (x ⊕ y = max), so there is no cancellation and "vanishing" has no meaning. Step (d) has no characteristic-one
   form that interacts with (b).
4. **Workarounds, two levels.**
   - Hyperfields, with multivalued addition where "0 ∈ x ⊞ y" defines vanishing (Krasner, Viro; Connes–Consani studied
     hyperfields of characteristic one).
   - Borger's λ-rings (Frobenius lifts ψ_p, additive only mod p).

   Both are analysed in §3. Neither yet supplies (b) and (d) together with the global count.
5. **A calibration constraint (PROVED from records).** Combine:
   - Diamond–Montgomery–Vorhauer Beurling systems: an Euler product and positive counts, but off-line zeros;
   - DH: a functional equation, no Euler product;
   - H and Gdiv: a Ramanujan or pole break;
   - X2 Theorem C / P1 G3 (degree 1 + Λ ≥ 0 + FE + finitely many poles ⇒ F = ζ).

   Then the NATURAL excluding input set (Euler product + Λ ≥ 0 + FE + pole budget) characterises ζ (O-VIII, rigidity
   collapse). It does NOT follow that every excluding set characterises ζ (bb). Bombieri–Stepanov
   is consistent with this, because it uses the RING structure (additive Frobenius). A purely multiplicative site cannot work,
   since it is Beurling-blind.
6. **Falsifiable next test.** Before ℤ, the characteristic-one (hyperfield) version must REPROVE Weil's bound for a curve over
   F_q from its own tropicalisation. If it cannot, M1′ in characteristic one is dead as posed.

## 1. Why the sign cannot be defined, only derived
- Z5 §4.4 level 1: put ⟨D_g, D_h⟩ := −R(g∗h̃) + pole terms. Then M1 is immediate, and M3 ("⟨D,D⟩ ≤ 0 on H^⊥") is ν₋(R) = 1,
  which is RH by Corollary HI′ (Z1 K∞, REVIEW_Z1). That is circular.
- **Lemma 1.1 (PROVED, formal; assumes the construction is uniform over 𝔉, i.e. defined by the same formula for every F).** Let (V, ⟨·,·⟩) be any construction in which the only inputs are the explicit-formula
  functionals (the arithmetic side W_∞, W_p and the pole). By Theorem NG (c) and Lemma M-fake, the same construction applied
  to DH gives ν₋ = ∞. So the sign cannot follow from the explicit-formula data alone. It needs an extra structural input that
  DH lacks, of a kind that yields an inequality.
- In Weil's surface proof that input is a non-negative integer dimension h⁰(D) ≥ 0 with Riemann–Roch asymptotics
  (FROM MEMORY). In Bombieri–Stepanov it is (d) plus (b).

## 2. Route M1′ (Bombieri–Stepanov): ingredient table

| ingredient | function field C/F_q (FROM MEMORY) | over ℤ: what exists | status |
|---|---|---|---|
| (a) RR on the curve | dim L(D) ≥ deg D − g + 1 | CC 2205.01391: RR for Spec ℤ̄, integer dimensions over S[±1], K = −2{2} (CITED-READ, Z5 §2.4) | EXISTS; compatibility with (b)/(e) NOT shown |
| (b) additive Frobenius | f ↦ f^q is a ring endomorphism, (f+g)^q = f^q + g^q | characteristic 1: max-plus semirings, Fr_n(x) = nx additively / xⁿ multiplicatively, an endomorphism of ℤ_max (arithmetic site; FROM MEMORY) | AVAILABLE in char 1 |
| (c) fixed-point count | #C(F_{qⁿ}) ≥ 0 | Λ(n) ≥ 0; periodic orbits of length log p (Deninger 1807.06400, CITED-READ via Z5 §2.6) | Λ ≥ 0 as a NUMBER; a count of fixed points of (b)'s Frobenius is NOT on record |
| (d) zeros ≤ degree, with multiplicity (Hasse derivatives) | standard | char 1: tropical "zeros" are corner loci; Baker–Norine-type tropical RR bounds corners by degree (FROM MEMORY) | PARTIAL: corners exist, but there is no multiplicity from cancellation |
| (e) the auxiliary-function step | a nonzero f = Σ g_i^{q} h_i vanishing to order ≥ q at all rational points, from (a) + linear algebra | needs a linear combination that VANISHES, i.e. cancellation | **MISSING: the crux** |
| (f) all n | apply to C ⊗ F_{qⁿ}, then the growth argument (uses rationality + FE of Z(C,T); Stepanov needs q ≫ g, bb) | apply to the λ-scaled site for all λ | would also need analogues of rationality/FE and q ≫ g |

## 3. The crux and two levels of workaround
- **Crux.** The vanishing in (e) comes from solving a homogeneous linear system with more unknowns than equations: a
  dimension count from (a), then cancellation. In an idempotent semiring, Σ a_i x_i = 0 forces every a_i x_i = 0, so no
  nontrivial "vanishing" combination exists. (e) is impossible verbatim in characteristic one. **PROVED** (one line: idempotent
  addition has no additive inverses, so ⊕-sums vanish only if every summand is 0).
- **Level 1: hyperfields.** Replace ⊕ by a multivalued ⊞ with "x ⊞ (−x) ∋ 0". Examples: the Krasner hyperfield, Viro's
  tropical hyperfield; Connes–Consani studied characteristic-one hyperfields (arXiv 1407.0607 is related; FROM MEMORY, NOT read
  at source).
  - Then "f vanishes at P" can be defined as 0 ∈ f(P), and a linear system has "solutions" in the hyper-sense.
  - Obstruction 1: hyper-solutions are not unique and do not compose. Stepanov needs f to be a single function with a degree
    and a well-defined order of vanishing, and needs f ≠ 0. In Viro's hyperfield every tropical polynomial "vanishes" on its
    whole corner locus. (d) then holds trivially, and (e)'s count gives no inequality, since the vanishing is not of high
    order.
  - Outcome: FAILS as is. Next would be a hyperfield with Hasse-derivative structure; none is known to the lead.
- **Level 2: Borger's λ-rings** (F₁-structure = commuting Frobenius lifts ψ_p with ψ_p(x) ≡ x^p mod p; FROM MEMORY; Borger,
  Bost–Connes/Witt, arXiv 2507.23759 found, not read).
  - ψ_p is additive and a ring map, with (b) only mod p. So Stepanov's step (e) works in each F_p-fibre separately: the
    function-field-like objects are the reductions, i.e. curves over F_p. That recovers RH for those curves, not for ζ.
  - Obstruction 2: the global count Λ(n) mixes all p; the λ-ring structure gives one Frobenius per p, not a single flow with
    fixed points counted by Λ.
  - Outcome: FAILS at (c) + (b) jointly. This is the "one Frobenius per prime" versus "one flow" mismatch (ff1 gate0 (ii),
    Z5 §4.2).
- **Level 3 (located).** M1′ needs a ring-like structure over "F₁ ⊗ ℤ" in which one Frobenius flow (fixed points counted by
  Λ) is ADDITIVE and cancellation exists. Characteristic one gives additivity without cancellation; λ-rings give cancellation
  with additivity only fibrewise. The obstruction is exactly the absence of an object with both.
  - This sharpens Z5's M1 (pairing) into M1′-(b, e): an additive Frobenius flow + cancellation.
  - It is a new located form of "Sign source over ℤ".

## 4. The calibration constraint (from records; PROVED as a logical combination)
- Fakes on record: DH (FE, no Euler product), EP5, Blaschke, H (Ramanujan break at p = 3), Gdiv (pole break), TW, and Beurling
  systems (DMV: an Euler product with positive counts but no FE; WALL-1).
- X2 Theorem C / P1 G3 (bb-reviewed): degree 1, Λ ≥ 0, a Γ-FE and finitely many poles force F = ζ.
- Hence the natural excluding set (Euler product + Λ ≥ 0 + FE + pole budget) characterises ζ (O-VIII). Other excluding sets
  are not covered by this argument (bb).
- **Consequence for M1′:** its inputs (a)–(c) must be FE-aware and integral. Bombieri–Stepanov uses the ring structure (the
  additive Frobenius), which is the right kind of input: it is what Beurling systems lack, since they have no additive
  structure on their "integers". A purely multiplicative site (ℕ^× acting on ℤ_max) is Beurling-blind and cannot alone give
  the sign. (Located; consistent with Z5 Lemma M-fake.)

## 5. The falsifiable next test (before any ℤ claim)
- Take a curve C/F_q (genus 1 or 2, small q). Form its characteristic-one shadow: the tropicalisation / max-plus image of its
  function field under valuations.
- Ask whether ANY characteristic-one or hyperfield version of steps (a)–(e) reproduces Weil's bound |#C(F_qⁿ) − qⁿ − 1| ≤ 2g
  q^{n/2}, or even a nontrivial bound.
- If not, then M1′ in characteristic one is dead as posed, and the next candidate is a structure with genuine cancellation (for
  example Witt-vector / λ-ring objects glued over all p). That is a desk-plus-toy-computation task, and the next M1 step.

## 6. Honest status
- No construction. A new located form of the obstruction: "additive Frobenius flow + cancellation" (M1′-(b, e)).
- Two workarounds (hyperfields, λ-rings) attempted at level 1–2, both failing for named reasons.
- A falsifiable toy test is specified.
- Not progress on RH.

## 7. NEW ASSETS / NEW BLOCKERS
**Assets:**
- the M1′ route table (§2), showing that Z5's "no surface" blocker does not apply to Bombieri–Stepanov;
- the PROVED one-line char-1 obstruction (§3);
- the calibration constraint (§4).

**Blockers:**
- M1′-(e): no cancellation in characteristic one;
- M1′-(b, c): λ-rings give one Frobenius per prime, not one flow;
- the sources for hyperfields, λ-rings and the arithmetic site's Frobenius are FROM MEMORY and must be read at source before
  anything rests on them.

## 8. §5's test, run at the desk (lead, 2026-11-01): M1′ in characteristic one is DEAD as posed
- **Shadow.** For C/F_q, F_q carries only the trivial valuation. So any valuation/max-plus (characteristic-one) shadow of C is
  determined by its places with their degrees: the divisor group Div(C), deg, and the Frobenius acting on divisors by D ↦ q·D,
  which is additive and fixes every closed point.
  - The rational points are the degree-1 places. The shadow RECORDS N_1 = #C(F_q), but only as a count of degree-1 places, not
    as the fixed points of a flow acting on functions.
- **Lemma 8.1 (PROVED, by construction).** For any g ≥ 0 and any target counts (N_n)_{n≥1} of degree-n places, the abstract
  triple (free abelian group on the places, deg, ×q) exists. In particular there are counts with N_1 > q + 1 + 2g√q.
  - So no argument that uses only the characteristic-one shadow can imply Weil's bound. The bound lives in the cancellation
    among functions (Stepanov's (e)), which the shadow forgets (§3).
- **Outcome:** the toy test FAILS, as predicted by §3. M1′ in characteristic one is dead as posed.
- **Surviving form:** a structure with BOTH an additive global Frobenius flow AND cancellation (a ring, not an idempotent
  semiring) whose fixed points are counted by Λ. Over F_q this is the function field itself. Over ℤ it is unknown. Candidates
  to examine next: perfectoid / "absolute geometry of Spec ℤ" (arXiv 2606.06604, found, not read: Spec ℤ points over perfectoid
  fields of characteristic p, where Frobenius is a genuine ring map), and Witt-vector gluing over all p.

## 9. CORRECTION from the user's prior work (lead, 2026-11-01). Scope of §8 narrowed.
The user pointed to their earlier Zenodo papers. The **RR-square criterion** paper ("A kernel-checked Riemann–Roch-square
criterion for the Riemann Hypothesis", in riemann-hypothesis-lean, Zenodo concept 10.5281/zenodo.23352050, v1.0.1
10.5281/zenodo.23365216; Lean island weil_form_enclosure/rr_square, Arda PR #711, plus pole-free converse PR #712) already
treats M1/M3 in characteristic one. From the record ([an internal note]; to re-read at the source tree before load-bearing
use):
- **Lean, std axioms:**
  - `hodge_index`: (deg, eff, compat, RR index + Serre, h¹ ≥ 0) + the degree bound h⁰ ≤ β(deg) ⇒ Hodge index.
  - `countermodel`: without the degree bound, there is a Hodge-violating model.
  - `collapse`: an existence-Prop is circular, so the target must be a CONSTRUCTION. This matches §1 / Lemma 1.1.
  - `hodge_index_of_domain`: NO ZERO DIVISORS alone suffices.
  - `weil_positive_of_rr`, `rh_of_rr_windows` (with PR #712): RR-square windows covering the pole-free tests ⇒ Mathlib
    RiemannHypothesis.
- **Characteristic one (record):** on CC's C_p (1603.03191 §5), vanishing in negative degree, the degree bound
  Dim = max(deg, 0), and no zero divisors ALL hold. In characteristic one the domain property is automatic for any
  construction, including a square.
- **Open content (record):** a square with R_max-function sections; the RR index identity with Weil's leading term;
  graph-cone effectivity; compat.
- **Tropical template:** Cartwright 1506.02023 Thm 1.1 proves a tropical Hodge index WITHOUT RR (locally connected surfaces).
  Local "stars" reduce to Weil, and DH's stars are as good as ζ's. An untested idea: DH's prime graph is signed, ζ's is not.

**Consequence for this memo.**
- §8's Lemma 8.1 kills only (i) Bombieri–Stepanov in characteristic one and (ii) a DIVISOR-ONLY shadow.
- It does NOT touch the Weil/RR-square SURFACE route in characteristic one. That route needs no cancellation (domain + degree
  bound suffice, as proved in Lean), and its open content is the four items above.
- Z5's "M3: no surface RR" also missed this record and Cartwright's tropical Hodge index.
- So M1's live route is RR-square in characteristic one, not M1′.

## 10. The user's untested idea (signed vs unsigned prime graph), TESTED: a separator, NOT a sign source
- **Question.** The RR-square paper §6 notes that the axioms see the spectrum but not the effectivity of the graphs (its FK3
  passes with N₁ = −1). The geometry session noted DH's prime graph is signed while ζ's (Λ ≥ 0) is not. Does adding effectivity
  ("graphs are effective; distinct graphs meet non-negatively") supply the sign?
- **Test** (exact, m1_effective_fake.py e0d7b294 → .out 09ecbe1a). The paper's graph-span Gram (Γ_m·Γ_n = q^{min} N_{|m−n|},
  Γ_n·f₁ = 1, Γ_n·f₂ = qⁿ, f₁·f₂ = 1) is applied to the off-circle fake q = 5, P(T) = 1 − 5T + 5T². It has integer
  coefficients and is q-symmetric, with inverse roots (5 ± √5)/2, of modulus 3.618 and 1.382 against √5 = 2.236.
  - N₁…N₈ = 1, 11, 76, 451, 2501, 13376, 70001, 361251: ALL ≥ 0.
  - Every Γ_m·Γ_n (m ≠ n) is ≥ 0.
  - On h^⊥ (in a non-orthonormal basis, so only the inertia matters) the form has a POSITIVE direction (eigenvalue signs
    {−, −, 0⁴, +}): the Hodge index FAILS.
  - Stronger (bb): the closed-point counts (1/d)Σμ(d/e)N_e are 1, 5, 25, 110, 500, 2215, 10000, 45100, all non-negative
    integers. So the fake even has a valid Euler product. It is excluded only by the Hasse bound (|a| = 5 > 2√5), i.e. by RH
    itself.
- **Lemma 10.1 (PROVED by this exact example).** Effectivity of the graphs (non-negative counts and non-negative intersections
  of distinct graphs) together with q-symmetry does NOT imply the Hodge index on the graph span.
  - So "Λ ≥ 0 / unsigned prime graph" can separate ζ from DH, which is signed. It cannot be the source of the sign.
  - The sign must come from RR + (bound) or (domain) on a genuinely constructed square, exactly as the RR-square paper's
    collapse theorem says.
- **Scope (bb).** This tests the PROXY "N_n ≥ 0 + distinct graphs meet non-negatively". The RR-square paper's full
  graph-cone effectivity (an effective cone with a positive pairing on it) is NOT tested here.
- **Consequence.** Of the four open items (sections, the RR index identity, graph-cone effectivity, compat), effectivity is
  NECESSARY to exclude fakes such as DH and FK3, but NOT SUFFICIENT for the sign. The content sits in the RR index identity +
  (bound/domain) on a real construction. This is consistent with the paper.

## 11. The three options, chased (lead, 2026-11-01)
**Option 1: CC's Riemann–Roch on the periodic orbits C_p as fibres of a candidate square** (CITED-READ, arXiv 1603.03191 §5).
- **On C_p = ℝ₊*/p^ℤ:** sections are convex, piecewise-affine, ℝ_max-valued functions with slopes in H_p = ℤ[1/p].
  - Div/P ≅ ℝ × ℤ/(p−1) (Thm 5.6).
  - Dim_ℝ H⁰(D) = deg D for deg D ≥ 0, and Dim H⁰(D) − Dim H⁰(−D) = deg D (Thm 5.17). This is a genus-one-type RR with
    K = 0.
  - Lemma 5.13 is the vanishing in negative degree.
- **The natural square is C_p × C_p,** a quasi-tropical ABELIAN surface. The RR-type inequality Grothendieck needs (K = 0:
  h⁰(D) + h⁰(−D) ≥ ½D²) is the shape Sumi proves for tropical abelian surfaces (1809.10987 Cor 48, per the RR-square record;
  not re-read).
- **But it FAILS as a carrier of the sign** (PROVED, CONDITIONAL on the record's W_p symbol, which was not re-read here; bb
  SOUND). DEFINITION: a "local square" is one whose intersection form restricts to ±W_p on the graph span. The proof:
  positivity on an arc and negativity on the rest give a Toeplitz form with ν₊ = ν₋ = ∞ (localised trigonometric
  polynomials). Restriction cannot raise the indices, and adding the fibre/degree hyperbolic plane changes each by ≤ 1. So the
  Hodge index fails under either sign convention. The record ([an internal note], tropical step) has W_p's symbol positive on
  a fraction arccos(p^{−1/2})/π of the circle and negative on the rest, i.e. infinitely many directions of BOTH signs. The
  Hodge index needs exactly one positive direction. So no local square (one prime) can carry the sign, whichever sign
  convention is used.
  - This is the "no local stars" result of the geometry sessions, seen from C_p × C_p.
  - Remark (definitional, bb): p^ℤ acts trivially on C_p. Non-degenerate graphs there come from the ℝ₊* scaling flow, which
    is the global-flow point of Options 2–3.
- **Outcome:** the square must be GLOBAL, i.e. the square of the whole scaling site / adele class space, where only the SUM of
  the places can have signature (1, ∞). That is exactly the open part of the record (§9's four items).

**Option 2: Connes–Consani, arXiv 2606.06604 ("On the absolute geometry of Spec ℤ and the Fargues–Fontaine curve";
CITED-READ, Thms 1–2, 3.9, 3.16, §4).**
- **What it constructs:** (Spec ℤ)_{F₁}, the pull-back of the arithmetic site's F₁ structure sheaf to Spec ℤ.
- **Over perfectoid C of residue characteristic p:**
  - the points at p are the open unit disk of the tilt, and modulo Q_p^× they are the untilts modulo Frobenius, i.e. the
    closed points of the Fargues–Fontaine curve;
  - at ℓ ≠ p the fibre collapses to one orbit.
- **Over ℂ, at each p:** two torsors (W_p = Q_p^×, W_∞ = ℂ^×). The archimedean quotient is the Tate curve with q = p⁻¹, which
  decomposes as (real locus = C_p) × (a p-INDEPENDENT phase space, a "real Fargues–Fontaine curve").
- **Against the three requirements** (additive global flow, cancellation, fixed points counted by Λ):
  - cancellation ✓ (perfectoid fields, A_inf);
  - an additive ring Frobenius ✓, but PER PRIME (z ↦ z^p on the tilt at p);
  - a single global flow ✗: the construction is a sieve that localises at one prime at a time (Thm 3.16(1));
  - fixed points counted by Λ ✗: not addressed in the text read.
  - So this is the λ-ring obstruction (§3, level 2) in geometric form.
- **The one new lead:** the p-independent phase space shared by all primes in the ℂ-points (§4). It is the only structure
  in the record that is common to every prime AND sits next to a per-prime ring Frobenius. A global flow would have to live
  there. LOCATED as the candidate gluing locus; nothing constructed.

**Option 3 (queued for agents after the 11-04 reset):** W5's target, updated in WAVE6.md.
- Starting point: the RR-square paper's four items, the global-square requirement from Option 1, and 2606.06604 §4's
  p-independent phase space as the gluing locus.
- Test first: does that phase space carry an ℝ₊*-flow whose periodic orbits are the C_p with weights log p, compatible
  with the per-prime Frobenius?
- Calibrate on Beurling systems (Euler product, no ring) and on bb's integral-Euler-product FF fake (§10).

**Status:** no construction. Option 1 is closed (local squares cannot carry the sign). Option 2 is located to the gluing locus.
Not progress on RH.

## 12. Option 3 (W5's first test), run by the lead: does CC's p-independent phase space carry the global flow? NO.
Source: CC 2606.06604, CITED-READ: Prop 4.1, Cor 4.3, §4.3 Thm 5, Prop 4.4, §5 Outlook.
- **The objects.**
  - M_p^∞ ≅ ℂ^× with the W_∞ = ℂ^× torsor action. Frobenius is z ↦ pz.
  - E_p = M_p^∞/p^ℤ ≅ ℂ^×/p^ℤ is the Tate curve, with τ = i log p/2π.
  - The phase space is X̃_∞ = M_p^∞/ℝ_+^× = ℂ^×/ℝ_+^× ≅ S¹ (Cor 4.3).
  - Thm 5: E_p ≅ C_p × X̃_∞ (polar decomposition), with ω = dλ/λ + i dθ.
- **Reason 1 (PROVED).** X̃_∞ is by definition the quotient by ℝ_+^×, so the scaling flow acts TRIVIALLY on it. Frobenius
  (z ↦ pz, p > 0) also acts only on the ℝ_+^× factor (§4.3).
  - So the p-independent phase space carries no ℝ₊*-flow, and in particular no flow whose periodic orbits are the C_p.
  - The flow and the orbits C_p live in the p-DEPENDENT factor. Those are already glued in CC's scaling site / adele class
    space, which is not new.
- **Reason 2 (PROVED in part; bb).** Over ℂ, E_p depends on p only through log p: it is the rectangular torus with τ = i log p/2π. For a
  Beurling prime p ∈ ℝ_{>1}, the same ℂ^×/p^ℤ ≅ C_p × S¹ exists.
  - PROVED: the archimedean points {E_p} are the same for Beurling primes.
  - LOCATED (bb), not proved: "hence an archimedean-only construction cannot give the sign". That is §4's Beurling-blind
    heuristic, and it holds only if the construction uses no other input that Beurling systems lack (for example the FE; DMV
    systems have none).
  - Integrality enters only through the p-adic evaluation: Prop 4.4 gives M_p^p ≅ Q_p, and §3 gives the Fargues–Fontaine
    curve. There, the rank-one H_p = ℤ[1/p] ⊂ ℚ matters.
- **Also:** E_p = C_p × X̃_∞ is a product of an arithmetic and a geometric factor. It is not a square of the arithmetic curve,
  so Frobenius graphs (correspondences between two arithmetic factors) do not live on it.
- **Outcome:** §11's gluing-locus lead is REFUTED as posed.
- **Surviving form, level 2:** a global object must be ADELIC. It needs:
  - the archimedean E_p (flow and modulus log p);
  - the p-adic Fargues–Fontaine data (integrality, cancellation, ring Frobenius);
  - glued over all p, with the correspondences between two such global factors carrying the sign.
  - CC's §5 Outlook points the same way: the Fargues–Fontaine curve tropicalises canonically into the scaling site, and they
    leave "Frobenius eigenspaces B^{φ=p} under descent to C_p" as future work.
- **Next read:** CC, "On the Jacobian of Spec ℤ", arXiv 2602.15941 (cited as [CC6]), as the candidate global object. Not read
  here.
- **Status:** the test is negative, with a sharper located requirement. Not progress on RH.

## 13. Next step: CC, "On the Jacobian of Spec ℤ", arXiv 2602.15941 (CITED-READ: Thms 1.1–1.3, §§2–6, §9 intro)
- **The global object EXISTS.** The arithmetic Picard monoid Pic(Spec ℤ̄) ≅ X_ℚ = ℚ^×\A/Ẑ^× (Thm 1.1) is the moduli of
  arithmetic divisors D = (L, ‖·‖): L a torsion-free rank-one subgroup of ℚ, ‖·‖ a semi-norm.
  - It carries the global ℝ₊* scaling flow (rescaling the norm).
  - Jac = Pic/ℝ₊*.
  - The Abel–Jacobi map Θ(p) = ℤ[1/p].
  - The fibre over p is the periodic orbit C_p ≅ ℝ/(log p)ℤ, as a GROUP (Prop 6.1).
  - The universal cover over C_p is the Frobenius mapping torus T_p = (K^(p) × ℝ)/((u, t) ∼ (pu, t + log p)) (text before
    Thm 1.3; Thm 1.3 itself is the group structure on the fibres).
  - §9: Weil's explicit formula is a LEFSCHETZ TRACE FORMULA for the C_ℚ-translation action, with local terms 1/|1 − u| at
    the fixed points, plus a divergent "white light" term from the generic point.
- **Against M1's requirements:**
  - a global flow ✓;
  - periodic orbits with weights log p ✓;
  - integrality ✓ (rank-one subgroups of ℚ; adelic; plausibly Beurling-aware, since it needs ℚ; LOCATED);
  - the Lefschetz identity half of M1 ✓, as a trace formula (known since Connes 1999; consistent with Z5 §4.2).
  - The SQUARE and the PAIRING with a sign: ✗.
    - CC state that their spectral theory comes from C_ℚ TRANSLATIONS, "a decisive departure from the function field
      analogy" (§1 p. 8), not from Frobenius on a Jacobian.
    - They suggest the relevant cohomology is that of the pair (Pic~(Spec ℤ̄), η̃), but construct none.
- **Sharpened target (the next research question; W5).**
  - (i) Define the graph span on Pic~ × Pic~ by the graphs Γ_λ of translation by λ ∈ C_ℚ (the analogue of Frobenius graphs).
  - (ii) Their pairwise "intersections" must equal CC's trace-formula local terms, so that the Gram on the graph span IS
    Weil's form. That is the trace formula restated, and should hold by construction.
  - (iii) By the RR-square COLLAPSE theorem, the sign cannot come from the graph span alone. It needs Div ⊋ V: SHEAVES O(D)
    on the square with section dimensions, extending CC6 §5's sheaves on the curve, and then the degree bound or domain
    clause. Domain is a REQUIREMENT on the square's sheaf theory: it holds for C_p's everywhere-finite sections (the record),
    but NOT in general, since characteristic-one function spaces with disjoint −∞ supports have zero divisors (bb).
  - So the single missing object is a sheaf theory on Pic~ ×_{F₁} Pic~ with a Dim satisfying the RR index identity whose
    leading term is the trace-formula pairing.
- **Status:** CC6 supplies the global curve, its flow, its Jacobian and the Lefschetz identity. The square with sections,
  i.e. the sign, is missing, as before. This is now the fully located form of M1.
  - Next would be reading CC's semi-local trace formula (§9.3; [2] = Connes 1999) and CC's "absolute coefficients" ([CC7]) for
    any square or tensor construction. That is W5's task after the reset.
  - Not progress on RH.

## 14. Next step: Connes 1999 (math/9811068; CITED-READ: Thm 3 (local), Thm 4 (S-local), Cor 2, Thm 5, §VI, §VIII,
## Appendix II). A SIGN SOURCE EXISTS in Connes's framework. The gap moves.
- **Where the sign comes from (Thm 5 proof, a ⇒ b).**
  - E: L²(X)₀ → L²(C_k) is an isometry (Thm III.1, δ = 0).
  - E maps B_{Λ,0} = span{f : f and f̂ vanish for |x| > Λ} into S_Λ = {ξ : ξ(g) = 0 for |g| ∉ [Λ⁻¹, Λ]}, by f̂-symmetry
    (VIII (22)).
  - Hence there is the PROJECTION INEQUALITY Q′_{Λ,0} ≤ S_Λ, and Δ_Λ(f) := Trace((S_Λ − Q′_{Λ,0})V(f)) is of POSITIVE TYPE for
    EVERY Λ, unconditionally (VIII (23)–(25)).
  - If the GLOBAL cutoff trace formula (16) holds, then Δ_Λ → the Weil distribution Δ, so Δ is of positive type, which is RH.
    The converse also holds (Thm 5, stated in positive characteristic). Abstract: "reduces RH to the validity of the trace
    formula".
- **So, unlike the RR-square route, the sign is FREE here, but IN POSITIVE CHARACTERISTIC ONLY, where RH is already
  Weil's theorem** (bb REVIEW_M1_S14 f6dfb466, R1). It is a domination of two projections, the analogue of "effective ⇒
  non-negative".
  - **Over ℚ the sharp B_Λ is {0}:** no nonzero f on ℝ has f and f̂ both compactly supported. Connes substitutes the prolate
    span ψ_n, n ≤ 4Λ² (§VIII, asserted, not proved).
  - With that substitute, E(B_{Λ,0}) ⊂ S_Λ fails at the |g| < Λ⁻¹ end. The leakage band is ≈ log Λ, the same order as the
    main term.
  - So over ℚ there are TWO located gaps:
    - (i) archimedean leakage, on the sign side, which CC 2020 handles at S = {∞} on 2L ≤ log 2 (§15);
    - (ii) S-locality, below.
  - The content moves entirely to an ANALYTIC statement: the global trace formula, with the cutoff Q_Λ on L²(X).
  - For finite S it is PROVED (Thm 4, Cor 2).
  - Globally it is proved only for h supported on C_{k,1} (VIII p. 42).
- **Why the finite-S result does not just extend (located).** For a Ẑ*-invariant h supported in |g| ∈ [e^{−L}, e^{L}], only
  places v ∈ S_L = {∞} ∪ {p ≤ e^L} carry local terms: the units contribute 0 by Weil's principal value, (9) of Appendix II.
  - So the RIGHT side is S_L-local.
  - The LEFT side is not: Q_Λ projects onto functions whose GLOBAL Fourier transform is also cut off, a condition involving
    all places.
  - Missing: S-LOCALITY OF THE GLOBAL CUTOFF. Either Trace(Q_Λ U(h)) − Trace(Q^{S_L}_Λ U(h)) → 0 as Λ → ∞, for h supported
    in a fixed window, or an equivalent comparison of B_Λ with B^{S_L}_Λ ⊗ 1. Connes proves the analogue of B^S_Λ ↦ B_Λ for
    large S in positive characteristic (Lemma 1 / Cor 2), not over ℚ.
- **Links to our programme.**
  - Λ = e^L: W1's window length IS Connes's cutoff scale.
  - Y1/KWin2's certified positivity on C_c^∞(−L, L) are finite-window instances of Δ ≥ 0.
  - A quantitative S_L-locality bound, |Trace(Q_Λ U(h)) − Trace(Q^{S_L}_Λ U(h))| ≤ ε(Λ, L)·‖h‖ with ε → 0, would turn
    Connes's sign (once gap (i) is also closed) into Weil positivity on the window, for EVERY L. That is the precise analytic target.
  - **Calibration (LOCATED):** DH has no adele class space, so no Q_Λ, so the framework is undefined for it (Amendment F6
    caveat). Beurling systems have no adeles either. The framework is ℚ-specific by construction, consistent with §4.
- **Status:** a third located form of the missing ingredient. The first was RR-square (sheaves on the square, M1 §13); this one
  is Connes (S-locality of the global cutoff). They are not shown to be equivalent. The second is ANALYTIC and states exactly
  what an S → ∞ / Λ → ∞ interchange must deliver. It is the natural W5/W1 joint target.
  - This is known as Connes's reduction (1998–99). Nothing here is new beyond the link to our window machinery.
  - Not progress on RH.

## 15. Next step: the state of the art on the Connes route (CITED-READ: Connes–Consani 2006.13771, Thms 1, 3 (= 4.7), 3.6,
## Cor 3.8, §6 plan; Connes–Consani–Moscovici 2310.18423, Thms 1–2, Prop 4.8)
- **Archimedean place, done (CC 2020).** For g ∈ C_c^∞([2^{−1/2}, 2^{1/2}]) with ĝ(i/2) = ĝ(0) = 0:
  W_∞(g∗g*) ≥ Tr(ϑ(g) S ϑ(g)*) (Thm 1), where S projects onto Sonin's space S(1, 1).
  - The sign source is the Sonin compression: positive by construction (Thm 4.7). It differs from W_∞ by a prolate
    correction ε(ρ), whose functional E∘Q = −2ε′(1⁺)(Id − K) has K compact (Hilbert–Schmidt).
  - Positivity then needs K's single eigenvalue > 1 to be conditioned away. CC do this by Toeplitz discretisation q^ℤ,
    q → 1⁺, plus a finite-rank approximation T (§6; Thm 6.11, with constant 13 < c < 17).
  - No primes enter, since f is supported in (1/2, 2).
  - CC (abstract, verbatim): "All the ingredients and tools used above make sense in the general semi-local case, where Weil
    positivity implies RH". Their plan (p. 2) takes support (p⁻¹, p) for the places {∞, 2, …, p}.
  - CC also note the geometric route ("intersection theory of divisors on the square of the Scaling Site") is "not yet in
    shape". That is M1 §13's gap, in the authors' own words.
- **Semilocal, partial (CCM 2023).** The semilocal Sonin spaces S_λ(X_S) are hilbertian-ISOMORPHIC for every finite S ∋ ∞, via
  θ_S, and realised in one de Branges space B_λ, with S-DEPENDENT inner products (Thm 4.6, Prop 4.8). CCM suggest (paraphrase,
  not re-checked verbatim) that the Sonin space plays the role of the sought Weil cohomology.
  - This is a partial S-locality result: the cohomology candidate does not depend on S, but its inner product does.
  - The semilocal prolate operator, and hence the semilocal correction ε_S, is NOT yet constructed: CCM defer the
    general-S data (paraphrase).
- **So the precise open steps on the Connes route are:**
  - (C1) construct ε_S, the semilocal prolate correction, for S = {∞, 2, …, p};
  - (C2) show E_S∘Q is −c_S(Id − K_S) with K_S compact on windows (p^{−1}, p), and condition away its finitely many
    eigenvalues > 1;
  - (C3) uniformity as S grows, which is the S-locality / global trace formula of §14.
- **The first genuinely semilocal case is ours.** It is S = {∞, 2} with f-support (1/3, 3), i.e. g-support
  [3^{−1/2}, 3^{1/2}], L_g = ½ log 3 = 0.5493: prime 2 enters, prime 3 does not.
  - That is EXACTLY the HODGE-1 frontier, where we have kernel-checked pole-free one-prime Weil positivity to
    L = 5493/10000 (Arda PR #710; MEMORY [an internal note]).
  - **Prior record (HODGE-1, it must be carried here).**
    - HODGE-1 A/literature_map.md:268 already wrote this route down as "Strategy I".
    - B/structure.md:334 has its DOMINATION form DEAD past L ≈ 0.375: the archimedean SoninTr, with prime 2 as a
      perturbation, W = SoninTr − Re E + pole − w2·Q2 (B/src/strategy_checks.py).
      - A = K + pole stops being positive at 0.38 (odd sector) and 0.42 (even). There the prime must HELP.
      - Gate 0 also has: the two-scale compression ‖P_S θ(2) P_S‖ = 1 (PROVED); the pure Sonin route reaches 0.39–0.42.
    - Strategy I's step 2, the genuinely semilocal projection Π_S onto M·S(1,1) with M = 1 − 2^{−1/2}θ(2), was never built.
      HODGE-1 notes that Π_S ≠ M Π_∞ M⁻¹.
  - **Target T-S2 (the only part not already killed).**
    - Build Π_S, i.e. (C1) at S = {∞, 2}, and its correction E_S from the semilocal Thm 4.7 identity.
    - **First test (bb REVIEW_M1_S15 4d90aed0, R1).** By the semilocal 4.7 identity, Tr(ϑΠ_Sϑ*) − Re E_S + pole ≡ W, so my
      first falsifier was circular: W ≥ 0 is known at L = 0.40 (odd floor 1.47e−2). Two of the three fakes are also
      positive there (q = 1.9: +8.1e−2; 1.05·w2: +1.8e−2).
      - Test the REMAINDER instead, the CC (5) analogue: W − Tr(ϑΠ_Sϑ*) + c|ĝ(0)|² ≥ 0 on a conditioned class, i.e.
        count #eig(K_S) > 1. The finite-codimension count is the object.
      - Calibrate at L ≤ ½ log 2 (W_2 = 0), where it must reproduce CC's single eigenvalue > 1.
      - Count a fake as discriminating only where W_q < 0. That is the even sector, L ∈ [0.45, 0.5493].
      - Falsifier: on that window, #eig(K_S) > 1 grows or is unbounded under refinement, OR the count is identical for ζ
        and the fakes.
    - Only if it passes: the Toeplitz conditioning (C2) on 2L ≤ log 3, in Arb.
  - **Trust class:** CC's own Thm 6.11 is computer-assisted (Fact 6.1, an L¹ approximation ≈ 0.00122, floating point).
    Cite it as CITED-READ, computer-assisted, never as PROVED.
- **Honest scope:**
  - T-S2 would be the first semilocal case of Connes's positivity mechanism, and a small, finite, certifiable step on the
    route. It is not RH, which needs (C3).
  - The first step, (C1), is construction work that CCM themselves deferred.
  - Not progress on RH.

## 16. The semilocal objects at S = {∞, q}, built (C1, first part). Script sl/sl_prolate.py 673bfac4 → .out 37e31d73
- **Model (DERIVED; bb to check).** Use Connes's map E(f)(x) = |x|^{1/2} Σ_{O_S^*} f(qx) on A_S = ℚ_q × ℝ, restricted to
  ℤ_q^*-invariant functions with x_q a unit, together with Tate's local Fourier transform F(1_{ℤ_q}) = 1_{ℤ_q}. Then L²(X_S) is
  identified with L²(ℝ)^ev, and:
  - **The cutoff:** P₁ = 1_{|y|≤1}, unchanged, because |x|_S = |y| on that fundamental domain.
  - **The Fourier transform:** F_S = M⁻¹ F M = U F, a SELF-ADJOINT UNITARY with F_S² = 1, where:
    - M = 1 − q^{−1/2} θ(q), with θ(q)u(y) = q^{1/2} u(qy);
    - U = M⁻¹M*, so U u(y) = −q⁻¹ u(y/q) + (1 − q⁻¹) Σ_{k≥0} u(q^k y);
    - in Mellin terms, U is multiplication by L_q(½ − it)/L_q(½ + it).
  - **The semilocal Sonin space:** S_S = ker P₁ ∩ ker P̂_{1,S} = M*·S(1,1), with P̂_{1,S} = U P̂₁ U*. M* preserves
    {u = 0 on [−1, 1]}, and M preserves PW^⊥.
    - This is EXACTLY HODGE-1's "M·S(1,1)": HODGE-1's ϑ_H(2) = θ(2)*, so M_H = M* (bb REVIEW_M1_S16 96347d2c).
  - **In Mellin terms,** S_S is a Toeplitz kernel whose symbol is χ̄_∞ times the unimodular Euler ratio.
  - **The exact spectral identity carries over:** Tr(ϑ(f)S_S) = Tr(ϑ(f) P P̂_S P) − Σ λ_S(n)² ⟨ζ_n^S | ϑ(f) ζ_n^S⟩, where the
    λ_S(n) are the singular values of P₁F_SP₁.
- **Where W_q comes from (coefficients PROVED; identification SKETCH).**
  - Write U = Σ_j c_j θ(q)^j with c₋₁ = −q^{−1/2} and c_k = (1 − q⁻¹) q^{−k/2} for k ≥ 0. Unitarity is Σ_k c_{k+m} c_k = δ_{m0}.
    So in Tr ϑ(f)P(K − UKU*)P the 1/|λ − q^m| singularities cancel at every q^m.
  - What survives is the log-cutoff mass Σ_k c_{k+m} c_k · log(q^k) = log q · Σ_k k c_{k+m} c_k = log q · q^{−m/2}, EXACTLY,
    for every m ≥ 1. That is precisely W_q's coefficient. Exact for every q; .out to 12 digits for q = 2 and 1.9.
  - So W_q is the trace anomaly of the semilocal Fourier transform. A fake q gets its own W_q in the same way, so the
    framework is defined for fakes and the discrimination must come from positivity (as bb said).
- **NEW OBSTRUCTION-SHAPED FACT (VERIFIED-NUMERICALLY + SKETCH): the semilocal prolate operator is NOT Hilbert–Schmidt.**
  - P₁F_SP₁ = Σ_j c_j P₁θ(q)^j F P₁. The j-th piece is a band-q^j time–frequency limiter with ~2q^j singular values ≈ 1,
    weighted by |c_j| ~ q^{−j/2}. So σ_n ≍ n^{−1/2}, and each q-adic scale adds 2(1 − q⁻¹)² to Σσ² (bb: exact HS² of the truncations, Si closed
    form, matches .out to 4 decimals; e.g. 0.4488 at q = 1.9).
  - .out, N = 2048: n·σ_n² ≈ 0.6–1.2 out to n ≈ 128 (q = 2, K = 8); Σσ² = 4.01 → 5.05 from K = 6 to 8 (≈ 0.52 per scale;
    predicted 2(1 − ½)² = ½). The fakes 1.9 and 2.1 behave the same.
  - Archimedean control: Σσ² = 2.2375 = CC's 2.237484835, and the spectrum decays super-exponentially after n = 4.
  - **Consequence:** CC's compactness arguments (Thm 3.6, Prop 5.5: K Hilbert–Schmidt, because ε has a smooth kernel with a
    single kink at 1) do NOT transfer verbatim.
    - ε_S is now an infinite, slowly convergent prolate sum.
    - Its singularity structure at ρ ∈ {1, q^{±1}} decides (C2), graded by ORDER (bb R1). CC's Id acts on primitives G.
      - (a) Only the kink at 1: K_S compact, finitely many conditions.
      - (b1) A kink κ_q at q^{±1} gives a bounded shift term at offset log q. On 2L < 2 log q the compressed τ + τ* has
        essential spectrum {−1, 0, 1}, so (C2) survives iff |κ_q| < |ε_S′(1⁺)|. That is a THRESHOLD, not a failure.
      - (b2) A log or δ singularity at q^{±1} kills CC's (C2).
      - ε_S′(1⁺) itself need not be finite when σ_n ≍ n^{−1/2}.
    - A crude asymptotic of the cut-off sums suggests a log|ρ − q| term with weight ~ ¼ q^{−1/2} / log q. That is
      UNVERIFIED and is the next computation.
  - Non-HS proof (bb): U converges in norm, so ⟨T, T_K⟩_HS = ‖T_K‖²_HS + o(1) → ∞.
  - W_q identification (bb): canonical by dilation covariance. The (j, j+m) pair depends on j only through the cutoff q^j,
    so the log-slope gives W_q and the remainders go to ε_S. Cf. Connes 1999 Thm 4 and the Euler-ratio phase.
  - Labels: the model is DERIVED (bb CONFIRMED); the anomaly coefficients are PROVED; the identification of W_q as the anomaly is SKETCH;
    the n^{−1/2} law is SKETCH + VERIFIED-NUMERICALLY (truncated at K, so σ₁ slightly > 1, converging: 1.0064 → 1.0018).
- **Next (T-S2, re-scoped):** the singular expansion of ε_S at ρ ∈ {1, q^{±1}}, including the finiteness of ε_S′(1⁺) and
  κ_q. Start from δ_S(ρ) = Tr(ϑ(ρ⁻¹) P̂_{1,S} P₁) (closed form in Si). Then decide between (a), (b1) with the
  threshold |κ_q| < |ε_S′(1⁺)|, and (b2). bb's conditioned-count test applies under (a) and (b1). Not progress on RH.

## 17. Singular expansion of ε_S at ρ ∈ {1, q}: case (b2). Script sl/sl_eps.py deae9483 → .out f31b94a8 (v1 a0ca34e5 had
## an E₂ error, bb R1)
- **Method.** CC (84) gives ε_S(ρ) = Σ_n λ_n/(1 − λ_n²) ⟨ξ_n | ϑ(ρ⁻¹) G_n⟩ (ρ ≥ 1), with G_n = (1 − P₁)F_Sξ_n. Its derivation
  transfers verbatim: (82), (86), (87) and (90) are pair-of-projection or support facts, and (85) is semilocal by §16(b).
  Completeness (Σ_n F_Sξ_n ⊗ F_Sξ_n = F_SP₁F_S) splits it as ε_S = E₁ + E₂:
  - E₁(ρ) = ρ^{1/2} ∫_{1/ρ}^1 K_S(x, ρx) dx, a closed form in Si;
  - E₂ = the eigen-sum with weights λ²/(1 − λ²).
- **Calibration (A).** The archimedean case gives ε′(1⁺) = Σ t_n = 22.9965, t(0) = 11.97193 and Σ λ²ξ(1)² = 2.0, all EXACTLY CC's
  numbers.
- **At ρ = 1 (PROVED lower bound + VERIFIED-NUMERICALLY): ε_S′(1⁺) = +∞.**
  - Σ t_n ≥ Σ λ_n² ξ_n(1)² = ‖a_S(1, ·)‖²_{L²[0,1]} = ∞, by Parseval over the ONB ξ_n. It grows 2(1 − q⁻¹)² per scale.
  - Shape: ε_S − ε_S(1) ≈ (2(1 − q⁻¹)²/log q) · (ρ − 1) log(1/(ρ − 1)).
  - .out: E₁(1 + e)/e = 3.078, 4.771, 6.333 for e = 10⁻², 10⁻³, 10⁻⁴, i.e. ≈ 1.6 per decade (predicted 1.661). Converged in
    K.
  - After Q this is an UNBOUNDED, favourable "Id" term with multiplier ~ log|t|. On its own it would make the conditioning
    count finite.
- **At ρ = q: a LOG SINGULARITY (VERIFIED-NUMERICALLY; coefficient DERIVED).**
  - Each resonant pair (θ^{k+1}, θ^k) of U's series contributes ≈ 2(1 − q⁻¹)² q^{1/2}(1 − q⁻¹) for q^k|ρ − q| ≲ 1. The weights
    do not decay in k.
  - So E₁ ≈ (2(1 − q⁻¹)³ q^{1/2}/log q) · log(1/|ρ − q|) = 0.5101·log(1/|ρ − 2|) at q = 2.
  - .out: E₁(2 ∓ e) = 1.714/1.738, 2.888/2.893, 4.069/4.070, 5.249/5.250 for e = 10⁻² … 10⁻⁵, i.e. +1.17–1.18 per decade
    (predicted 1.1745). Two-sided, and identical for K = 16, 20, 24, so the K → ∞ function has it.
  - E₂ does NOT cancel it. The corrected E₂ (bb R1: v1 omitted a factor λ per mode) near 2 is 0.204 → 0.321 for K = 4 … 7.
    It is POSITIVE, the same sign as E₁, with shrinking increments. The excluded head modes (|λ| ≥ 0.99, one mode) are
    individually smooth on (1, ∞).
    - Corrected archimedean calibration: (E₁ + E₂)/e = 22.9953 at e = 10⁻⁴ (CC 22.9965).
    - bb reproduced E₁ independently (slopes 1.174 and 1.181), and proved |λ_n| < 1 strictly (M^{±1} preserve L²[0,1]).
- **Verdict under bb's grading (REVIEW_M1_S16, R1): case (b2).**
  - Q turns log|x − log q| into a hypersingular (x − log q)⁻² kernel, i.e. a ~|D|-order shift term with an oscillating
    symbol. It dominates the favourable log|D| diagonal from ρ = 1 (SKETCH). bb: two packets log q apart at frequency ξ
    give −2πB|ξ| against c·log|ξ|, so there are infinitely many bad directions. This is PROVED modulo the order of the
    remainder at q (REVIEW_M1_S17 2deb682b).
  - So on every window with 2L > log q, CC's (C2), finite conditioning, FAILS. For q = 2 that is L_g > ½ log 2 = 0.3466,
    exactly CC's own archimedean window edge.
  - The coefficient formula is q-generic, so fakes behave the same. The failure is structural and not ζ-specific.
  - This is consistent with HODGE-1 (Strategy I dead past ≈ 0.375), now with a located cause: the sharp cutoff P₁ = 1_{|y|≤1}
    resonates with every dilate θ(q)^k in U at constant weight (1 − q⁻¹)².
- **T-S2 answered NEGATIVELY:** the semilocal Sonin compression with the sharp semilocal cutoff cannot carry CC's mechanism
  past 2L = log q. (C1) is built; (C2) fails in this form.
- **Workarounds (positive mindset; not attempted yet):**
  - (W-a) A cutoff that breaks the constant-weight resonance: a smoothed or scale-covariant cutoff, so that the pairs
    (k+1, k) are damped in k. The archimedean side must keep CC's single kink.
  - (W-b) Cutoff Λ ≠ 1 together with a log Λ-renormalised subtraction, i.e. Connes 1999's 2 log Λ term, then Λ → ∞
    uniformly. That is §14's S-locality, (C3), in quantitative form.
  - (W-c) Do not condition. Instead dominate the hypersingular shift by the explicit, positive W_q-adjacent structure; this
    needs a sign that the oscillation does not supply. Likely dead, so listed last.
  - Not progress on RH.

## 18. Workarounds W-a / W-b tested; the finite-S Connes route closes at 2L = log q
- **Lemma 18.1 (E₁^χ PROVED; the full ε^χ is SKETCH, because (84) needs projections; bb): no multiplicative cutoff removes the
  log at q.**
  - Replace P₁ by a multiplication operator χ(|y|), sharp, smooth or rescaled. Then
    E₁^χ(ρ) = ρ^{1/2} Σ_{i,i'} α_iα_{i'} ∫_{1/ρ}^1 2[Ĉ(2π(β_i − β_{i'}ρ)x) + Ĉ(2π(β_i + β_{i'}ρ)x)] dx, with
    Ĉ(ω) = ∫₀^∞ cos(ωs) χ(s)² ds.
  - At the resonant pairs β_i = qβ_{i'} = q^{k+1}, the argument is 2πq^k(q − ρ)x. So for q^k|q − ρ| ≲ 1 each pair contributes
    ≈ 2(1 − q⁻¹)² ρ^{1/2}(1 − 1/ρ)·Ĉ(0), with Ĉ(0) = ∫χ² > 0, a constant weight per scale.
  - Hence log coefficient = 2(1 − q⁻¹)³ q^{1/2} (∫χ²)/log q. The sharp case ∫χ² = 1 reproduces §17.
  - **W-a is DEAD**: smoothing does not damp an exact frequency resonance, because cos² averages to ½.
  - **W-b does not help:** χ = 1_{[0,Λ]} scales the ρ = 1 coefficient by ∫χ² too, so the failure is one of ORDER (|D| against
    log|D|), not of size. (Corrected per bb; v0 said "worse".)
  - ∫χ² > 0 is forced by X ≥ 0 (bb).
  - Only a PHASE-SPACE (trace-class) cutoff kills the resonance, since it suppresses the high-q^k frequencies. But it
    abandons the Sonin structure, and see 18.2.
- **Remark 18.2 (STANDARD): finite conditioning is automatic, so it was never the bottleneck.**
  - On any window, W∘Q has principal symbol ~ (t² + ¼)·2θ′(t) ~ t² log t from the archimedean place.
  - The prime terms are bounded shifts times t², and the poles are rank 2. Both are relatively compact against it.
  - So W itself has finitely many negative directions on every window, with NO Sonin space (X = 0). This is NOT "any positive
    X works" for the bound W − Tr(ϑXϑ*): §17 is the counterexample (bb).
  - What CC's mechanism adds is an EXPLICIT, conceptual count: one eigenvalue, traded for the character condition ĝ(0) = 0,
    which is admissible by CC (2) because ζ(½) ≠ 0.
  - It is that explicit count that §17 shows fails at S = {∞, q} on 2L > log q: there infinitely many directions are bad.
  - Phase-space (trace-class) cutoffs are UNTESTED. That they give no conceptual gain is an assessment, not a result.
- **Conclusion (located; scope: Sonin-type compressions with multiplicative cutoffs):** the finite-S Connes–Consani Sonin
  route is exhausted at CC's own window 2L ≤ log 2. Beyond it:
  - the semilocal Sonin compression carries an intrinsic log singularity at ρ = q, for every multiplicative cutoff, for ζ
    and fakes alike;
  - the explicit-count mechanism fails;
  - what remains of the route is (C3), the global / S-local trace formula (§14), which is RH-equivalent;
  - our zero-free certified inertia staircase (Y1/Z1, ν₋ certified to L = 1.75) already does on finite windows everything
    the finite-S route could, and further.
- **M1 status after §14–18:** the sign source over ℤ is located in three forms:
  - RR-square sheaves on the square (§9–13);
  - Connes S-locality of the global cutoff (§14);
  - here, the explicit-count failure of finite-S Sonin compression past log q.
  No new positivity. Not progress on RH.
- **Next options (lead's ranking; the user's choice):**
  - (i) Close M1's Connes branch and fold it into W0's matrix v4.
  - (ii) Attack (C3) quantitatively. Does the Λ → ∞ limit of the semilocal Sonin trace, with S = {∞, p ≤ e^L}, converge
    uniformly on windows? This is the only branch with RH content, and it is a large undertaking.
  - (iii) Return to W1 (effective K∞ constants) or the Wave 6 agents after 11-04.

## 19. (C3) attacked: the S-growth law of the Sonin-remainder obstruction. Scripts sl/sl_S.py 7a792006 → .out 0a9b5622;
## sl/sl_S2.py 9d585e40 → .out c2e52441
- **Exact structure (PROVED).** For S = {p ≤ P}, F_S = U_S F with U_S = Π_p U_p, and U_S u(y) = Σ_r C(r) u(ry), where
  - r = n/d, n is P-smooth, d is squarefree P-smooth, and (n, d) = 1;
  - **C(n/d) = w_P · μ(d)/φ(d)**, with w_P = Π_{p≤P}(1 − 1/p) (Mertens). The factor is c_p = 1 − 1/p on exponents ≥ 0 and
    −1/p on the exponent −1.
  - Every resonance of ε_S at a ratio m (§17 mechanism) is governed by G_m(X) = Σ_{s ≤ X} C(ms)C(s).
  - ρ = 1 gives the favourable diagonal; ρ = 2 gives the hypersingular shift.
- **Counts (VERIFIED-NUMERICALLY: exact sums, insensitive to the d-truncation D = 3·10³ vs 3·10⁴).**
  - P = 2 reproduces §17: G₁ ≈ G₂ ≈ ¼ log₂ X.
  - At fixed X, G₂/G₁ falls as P grows: X = 10 gives 0.60, 0.43, 0.34, 0.29, 0.23, 0.20 for P = 2 … 13.
  - Large P: G₁(X) ≈ 0.7 w_P X, while G₂(X)/w_P² ≈ 1.9, 4.2, 10.5 at X = 5, 10, 20, stable in P = 31 … 97. So
    **G₂ ≈ w_P² · a(X) with a(X) ≈ ½X**.
  - The leading "integer n" and "odd n over 2d" terms (the Möbius structure) leave G₂ one full Mertens factor below G₁.
- **Frequency law: WITHDRAWN (bb REVIEW_M1_S19 5754ce8c, R1).**
  - The shift is T²·Σ_{s≳T} C(2s)C(s)/s, not T·G₂(T). A resonant pair is a bump of width 1/s with no (ρ − 1) factor.
  - Check at P = 2: T²H₂ = 0.3125·T, order T, as §17's log requires.
  - With R1 the shift at T = 10 is essentially P-INDEPENDENT: 6.72 (P = 13) vs 6.07 (P = 31) (bb_tail.py). The memo's
    "T* ≍ e^γ log P, strength ∝ w_P²" is NOT supported, and v0's "measured ratio" also dropped c₀ ≈ 23.
- **Dense resonances (bb R2; NEGATIVE).**
  - EVERY P-smooth ratio in the window resonates. bb's G_m(10⁴):
    - P = 3: m = 4/3 → 4.17, m = 9/8 → 3.17;
    - P = 5: m = 16/15 → 2.11, m = 81/80 → 0.62.
    These are the same order as G₂.
  - Once S ⊇ {2, 3} these ratios ACCUMULATE AT 1. So by §17's argument the explicit count fails on ARBITRARILY SMALL windows.
  - **Adding primes ADDS obstructions.** Minimal S is the least bad choice, and the S → ∞ family of Sonin compressions with
    these cutoffs does not heal the §17 failure.
- **Reading (corrected):** whether the obstruction persists in the global limit is OPEN. The Sonin-compression family is
  obstructed at every finite S, and more so as S grows.
  - (C3a) must ask whether the FULL ε_{S_P}(f) converges on windows, not just its regular part.
  - (C3b) is as stated.
  - Either failing locates THIS ROUTE's obstruction, not RH's content.
- **Labels and limits:**
  - C(n/d) is PROVED.
  - The counts are VERIFIED-NUMERICALLY.
  - The frequency law is WITHDRAWN (R1).
  - Fakes: a fake q enters U_S with c_q = 1 − 1/q. The Mertens/Möbius structure is then that of the fake Euler product, so
    the law is again not ζ-specific at this level. Discrimination must come from (C3a/b).
  - Not progress on RH. The net result is NEGATIVE: the Sonin-compression route is obstructed at finite S, and the S-family
    worsens.

## 20. Theorem: the semilocal Sonin remainder has a log singularity at ρ = q (the §17 obstruction made rigorous)
Setting: S = {∞, q} (q prime, or any fake q > 1), with §16's model and CC (84) transferred (bb ✓, REVIEW_M1_S17).
ε_S = E₁ + E₂ as in §17.
- **Lemma 20.1 (PROVED).** A := P₁F_SP₁ lies in the Schatten class S_p for every p > 2, and ‖A‖ < 1 (bb).
  - A = Σ_j c_j P₁θ(q)^jFP₁, with |c_j| ≤ q^{−j/2}.
  - P₁θ(q)^jFP₁ has σ_max ≤ 1 and HS² ≤ 4q^j. So Σσ^p ≤ σ_max^{p−2} Σσ² gives ‖P₁θ^jFP₁‖_{S_p} ≤ (4q^j)^{1/p}. (This
    replaces v0's Landau–Widom bound, which is asymptotic and gives no uniform tail; bb.)
  - The triangle inequality gives Σ_j q^{−j/2}(4q^j)^{1/p} < ∞ iff p > 2.
  - Hence Σ_n |λ_n|^p < ∞ for every p > 2, in particular Σ|λ_n|³ < ∞.
  - Sharp: Σλ_n² = ∞ (§16).
- **Lemma 20.2 (PROVED): E₂ is continuous and bounded on (0, ∞).**
  - E₂(ρ) = Σ_n w_n ⟨b_n | ϑ(ρ⁻¹) G_n⟩, with w_n = λ_n²/(1 − λ_n²), b_n = λ_nξ_n (bb R1), ‖ξ_n‖ = 1 and ‖G_n‖ = √(1 − λ_n²).
  - So E₂(ρ) = Tr(ϑ(ρ⁻¹) Y) with Y = Σ_n w_n |G_n⟩⟨b_n|, and
    ‖Y‖₁ ≤ Σ_n |λ_n|³/√(1 − λ_n²) ≤ (1 − ‖A‖²)^{−1/2} Σ|λ_n|³ < ∞ by 20.1.
  - ρ ↦ ϑ(ρ⁻¹) is strongly continuous and unitary, so ρ ↦ Tr(ϑ(ρ⁻¹)Y) is continuous with |E₂| ≤ ‖Y‖₁.
  - Moreover E₂′(1⁺) is finite (bb): Σλ²β_n² = ‖K_S(·,1)‖²_{L²[0,1]}, which has only log singularities.
- **Lemma 20.3 (PROVED): E₁(ρ) = B_q log(1/|ρ − q|) + O(1) as ρ → q, with B_q = 2(1 − q⁻¹)³ q^{1/2}/log q.**
  - Closed form: E₁ = ρ^{1/2} Σ_{i,i'} α_iα_{i'}·2[h(β_i + β_{i'}ρ) + h(β_i − β_{i'}ρ)], with h(d) = (Si(2πd) − Si(2πd/ρ))/(2πd),
    |h(d)| ≤ min(1 − 1/ρ, C/d²) up to O(1/d).
  - Non-resonant pairs have |β_i ± β_{i'}ρ| ≥ c·max(β_i, β_{i'}) uniformly near q. Their sum is O(Σ_{k,k'} q^{−max(k,k')}) = O(1).
  - Resonant pairs (β_i = qβ_{i'} = q^{k+1}): Σ_k h(q^k(q − ρ)) = (1 − 1/q) log_q(1/|ρ − q|) + O(1), with weights
    α² = (1 − q⁻¹)².
  - The finitely many pairs involving the k = −1 term are O(1).
  - bb re-derived B_q independently. Numerics: 1.17–1.18 per decade against B_q·ln 10 = 1.1745.
- **Theorem 20.4 (PROVED modulo the transfer of CC (84), i.e. its algebra, which bb confirmed, AND the convergence of CC's
  intermediate series (86)–(90) when Σλ² = Σ|λ| = ∞): ε_S(ρ) = B_q log(1/|ρ − q|) + O(1) near ρ = q.**
  - bb R1: the O(1) contains R(t) = Σ_k h(q^k t) − (1 − q⁻¹) log_q(1/t). R is EXACTLY log_q-periodic and non-constant
    (bb_logper: p-p 0.0152, R(0) = −0.554669), and its derivative is ~1/t. So R is also |D|-order after Q.
  ε_S = E₁ + E₂ with E₂ continuous (20.2), so the log cannot cancel. The same holds at every q^m, with coefficient
  2(1 − q⁻¹)²·q^{m/2}(1 − q^{−m})/log q.
  - Robustness: any extra distribution supported at {q^m} (anomaly bookkeeping, §16(b)) is a δ or derivative. It adds
    higher-order terms and cannot remove a locally integrable log.
- **Corollary 20.5 (CONDITIONAL).** CC's explicit-count mechanism (E∘Q = −c(Id − K), K compact) fails for S = {∞, q} on every
  window 2L > log q, PROVIDED Ê₂(T) = o(1/T) (e.g. E₂ ∈ W^{1,1}_loc near q).
  - The resonant sum is treated exactly (bb fix). Its FT is (1/T)Ψ(log_q T), where Ψ(s) = Σ_k q^{s−k} φ̂(q^{s−k}) > 0 (φ̂ ≥ 0
    is a positive average of boxes). So the cross term is ≍ T·Ψ and never small.
  - The non-resonant part of E₁ is C¹. The ONLY open input is Ê₂(T) = o(1/T).
  - The log gives a −2πB_q|D|-order shift, which beats the ρ = 1 diagonal of order log|D| (bb's two-packet argument).
  - Lemma 20.2 gives only |E₂(Qf)| ≤ ‖Y‖₁ sup_t (t² + ¼)|ĝ(t)|², which is NOT o(|D|) in general. So this step stays OPEN
    (numerics: E₂ is smooth near q, §17).
  - For S ⊇ {2, 3} the same holds at every S-smooth ratio, and these accumulate at 1 (bb R2, §19).
- **Significance (honest; bb R2 wording):** a rigorous STRUCTURAL theorem (20.4), plus a CONDITIONAL negative (20.5), for
  transporting CC verbatim (S = {∞, q}, sharp cutoff, Λ = 1). The route is the one CC 2020 describe in their abstract ("all the
  ingredients … make sense in the general semi-local case, where Weil positivity implies RH").
  - The ingredients do make sense, but the semilocal remainder is NOT of CC's archimedean type. Theorem 20.4 shows it carries
    log singularities at the prime powers.
  - With 20.5 (conditional on one remainder estimate), their finite-conditioning mechanism cannot be transported verbatim
    past their own window.
  - A route-map theorem, not progress on RH. Nothing leaves the team without the user's word, and no contact with external
    authors.

## 21. The global object, built directly (no Euler truncation). Script gl/gl_symbol.py a2edaccf → .out 3ee5d4cc
- **21.1 Construction (PROVED: Tate/Poisson; the symbol identity is verified to 10⁻³⁰).**
  - On A_ℚ take ℤ̂^*-invariant f = 1_{ℤ̂} ⊗ φ and the idele-class fundamental domain x_f ∈ ℤ̂^*, where |x| = |y|. Then
    Connes's E is E(f)(y) = |y|^{1/2} Σ_{n≠0} φ(ny), since q ∈ ℚ^* ∩ ℤ̂ means q ∈ ℤ∖{0}.
  - So M_glob⁻¹ = Σ_n n^{−1/2}θ(n) is the Mellin multiplier ζ(½ + it), and M_glob* is the multiplier 1/ζ(½ − it). These are
    unbounded, and M_glob is not invertible at zeros.
  - The global Fourier transform is F_glob = U_glob F, with symbol (ζ(½ − it)/ζ(½ + it)) · χ_∞(t)⁻¹ ≡ 1:
    - this is the functional equation, ζ(½ − it)/ζ(½ + it) = π^{−it} Γ(¼ + it/2)/Γ(¼ − it/2) EXACTLY;
    - .out: |A/G − 1| ≤ 5·10⁻³⁰ at generic t, and 3·10⁻²² at the zeros 14.1347…, 21.0220… (where the zeros cancel);
    - **so F_glob = R, the inversion u(y) ↦ |y|⁻¹u(1/y)**, exact on E(S(A)₀) (Poisson summation; the f(0), f̂(0) boundary
      terms are the poles).
- **21.2 Degeneracy (PROVED).**
  - P̂_glob = R P R = 1 − P. So the global Sonin space ker P ∩ ker P̂ = {0}, and L_glob = Tr ϑ(f) P P̂ P = 0.
  - **Globally, at Λ = 1, the naive Sonin compression is trivial: T_glob ≡ 0.** (v0's "W = −D_glob" is WITHDRAWN: with every
    CC term 0, the global (85) would give W = 0, which is invalid; bb REVIEW_M1_S21 3ab29b62.)
  - For Λ > 1, P_Λ ∧ R P_Λ R = S_Λ ≠ {0}: the annulus 1/Λ ≤ |y| ≤ Λ. That is Connes's §14 object.
- **21.3 Where the primes live (DERIVED; cf. Connes 1999 §VI).**
  - In idele-class coordinates U_glob is trivial, so there is no trace anomaly (§16(b)) and no W_p can arise from traces on
    L²(C_ℚ).
  - The W_p come from the NON-IDELE strata X_J = {x_p = 0 for p ∈ J}, which are Haar-null. These are the fixed points of
    ϑ(λ), λ ∈ ℚ_p^*, giving the volume factor log p.
  - CORRECTED (bb R1): multiplicative cutoffs alone see no primes, but Connes's Δ_Λ = Tr((S_Λ − Q′_Λ)ϑ(f)) is an L²(C_ℚ)
    compression that does. It tends to the full Weil distribution, and the primes enter through E(B_Λ) (S(A) plus Poisson).
    v0's "no L²(C_ℚ) compression can see the primes" is WITHDRAWN. The strata are the Lefschetz/fixed-point GEOMETRY of
    the W_p (§22), not the only carrier.
- **21.4 Truncations do not converge to it (VERIFIED-NUMERICALLY; mechanism CORRECTED by bb R2).**
  - Φ_P(t) = χ_∞⁻¹ · Π_{p≤P} (1 − p^{−1/2−it})/(1 − p^{−1/2+it}). Mean over t ∈ [0.5, 50] of |Φ_P − 1| = 0.54, 0.56, 0.77, 1.12,
    1.34, 1.24 for P = 10², …, 10⁷, and the max is 2.
  - Mechanism: NOT Selberg's CLT, which needs t random in [T, 2T] with P ≤ T^{o(1)}. At fixed t,
    Σ_{p≤P} p^{−½−it} = li(P^{½−it}) + C(t), a deterministic PNT term.
    - bb_phase: |S_P − li| ≈ 3.3, constant for P = 10³ … 10⁷ (t = 5); |S_P| reaches 39.5; the phase reaches −42.6 rad.
    - The 4/π mean deviation over the t-grid is that rotating phase, not randomness.
  - **So the global object is not a limit of the finite-S Sonin data in any symbol topology.** (C3)-as-a-limit is ill-posed,
    consistent with §19 R2 (more primes, more obstruction).
- **21.5 Conclusion (located):** the global object exists concretely, but for positivity it is DEGENERATE in idele-class
  coordinates. Its content lives in:
  - (i) the Haar-null non-idele strata, which carry every W_p;
  - (ii) Connes's weighted completion L²_δ, where the zeros appear as cokernel but ϑ is no longer unitary.
  CORRECTED (bb R3): the global positivity mechanism (S_Λ, Q′_Λ, Λ → ∞) lives in L²(C_ℚ), and §21 does not touch it.
  - TWO located forms remain: RR-square (§9–13) and Connes S-locality / archimedean leakage (§14).
  - v0's "S-locality REDUCES to RR-square / ONE form" is WITHDRAWN as asserted, not built.
  - Not progress on RH.
- **21.6 Next concrete construction (proposal):** an explicit model of the ℤ̂^*-invariant stratified X:
  - a Hilbert space ⊕_J L²(X_J, μ_J) with the boundary measures normalised so that the fixed-point traces reproduce
    log p·p^{−m/2};
  - test whether the Weil form W = W_∞ + Σ_p W_p is a COMPRESSION-type trace there: a positive operator on the strata, plus
    an archimedean remainder with CC's single-kink structure.
  - This is the global analogue of §16–20, with the strata in place of the Euler truncation. It must be BENCHMARKED against
    Connes's E(B_Λ) (bb).

## 22. The stratified model: the Lefschetz geometry of W_p, and the geometric source of the §17/§19 obstructions.
## Script gl/gl_strata.py 894cab1f → .out d3665a4e
- **22.1 Orbit classification (PROVED).** Mod ℤ̂^*, a point of X is described by (v_p)_p ∈ Π_p(ℤ ∪ {∞}) together with
  y ∈ ℝ^*/±.
  - Let J = {p : v_p = ∞}. Normalising v_ℓ = 0 for ℓ ∉ J with ℚ^* leaves the residual group Γ_J = ±⟨p : p ∈ J⟩ acting on y.
  - The ℤ̂^*-invariant part of X is therefore:
    - ℝ_+^* (J = ∅), the generic stratum;
    - circles C_p = ℝ_+^*/p^ℤ of length log p (J = {p}), periodic orbits of the scaling flow;
    - dense quotients ℝ_+^*/Γ_J (|J| ≥ 2), noncommutative.
  - This is the Connes–Consani picture of periodic orbits of length log p.
  - COMPLETED (bb REVIEW_M1_S22_23 6249426f):
    - Adeles with infinitely many positive v_ℓ (e.g. x_ℓ = ℓ ∀ℓ) have J = ∅ but are non-idele. Their stabiliser is trivial,
      so they carry no W term, but they are a stratum.
    - y = 0 is the stratum carrying W_∞.
- **22.2 Lefschetz index (PROVED).** C_p's Poincaré map at flow time m log p is x_p ↦ p^{∓m} x_p on the transversal ℚ_p.
  - With half-density normalisation the index is |1 − p^{m}|_p⁻¹ · |p^m|_p^{1/2} = p^{−|m|/2}, for m > 0 and m < 0 alike.
  - Times the orbit length log p this gives W_p = log p Σ_{m≠0} p^{−|m|/2}(·)(p^m) EXACTLY.
  - Strata with |J| ≥ 2 contribute ZERO to Weil's distribution. This is Connes 1999 Thm 4 (support on ∪_v ℚ_v^*), NOT a naive
    index: Atiyah–Bott at 4/3 on {2, 3} gives (1/3)(√3/2) ≠ 0 (bb).
- **22.3 Geometric source of §17/§19 (prediction VERIFIED-NUMERICALLY).**
  - A multiplicative (Sonin) cutoff truncates the transversal shells q^kℤ_q^*, one free shell index per prime in S. So the
    Sonin trace leaks a SPURIOUS contribution at every m ∈ Γ_S, of order (log 1/|ρ − m|)^{|S|}.
  - Prediction for S = {2, 3}: log² at m = 2 AND at m = 4/3 (the latter a ratio where Weil's distribution vanishes). The
    leading coefficient is 2m^{1/2}(1 − 1/m)·(1/9)/(2 log 2 log 3).
  - .out (truncation-independent across (A, B) = (24, 15), (32, 20), (40, 25)):
    - m = 2: fitted c₂ = 0.10264 against a predicted 0.10317. Second differences per decade are 1.098, 1.083, 1.088 against
      a predicted 1.094.
    - m = 4/3: c₂ = 0.0441 against a predicted 0.0421; second differences 0.438, 0.433, 0.468 against 0.447 (subleading
      corrections at 5%).
  - **Reading.** The §17 log at q is the cutoff-regularised transversal index at the periodic orbit C_q, minus the exact
    Lefschetz point mass. §19's dense resonances (4/3, 9/8, …) are spurious indices from the noncommutative strata
    ℝ_+^*/Γ_J, to which the exact trace formula (Connes Thm 4) assigns 0.
    - So the multiplicative-cutoff obstructions are cutoff artefacts on the strata. This is a clean geometric explanation
      (labelled INTERPRETATION; the counting law is VERIFIED).
- **22.4 What a working mechanism must do (located):** its regularisation must have EXACT transversal indices, the
  Lefschetz point masses at C_p and zero on |J| ≥ 2.
  - Connes's E(B_Λ) does this by construction, through Poisson summation on S(A), at the price of the archimedean leakage
    (§14, bb).
  - So the chase now goes to the global Λ > 1 object, where everything is explicit in idele-class coordinates:
    - S_Λ = 1_{1/Λ≤|y|≤Λ}, with Tr(S_Λ ϑ(f)) = 2 log Λ · f(1);
    - Q′_Λ = the projection onto span{S_Λ E(ψ_n)}, with ψ_n the time-limited prolates (n ≲ 4Λ²) and
      E(ψ)(y) = |y|^{1/2} Σ_{n≠0} ψ(ny);
    - Δ_Λ(f) = Tr((S_Λ − Q′_Λ)ϑ(f)) is of positive type BY CONSTRUCTION (Q′ ≤ S_Λ).
  - RH-content: does Δ_Λ(f) tend to the Weil functional on windows as Λ → ∞, with the S_Λ-truncation's leakage → 0?
    Benchmark against Connes–Consani's ζ-cycles (2106.01715) before computing, to avoid redoing published work.
  - Not progress on RH.

## 23. Global Λ > 1: the benchmark and the precise circularity (CITED-READ: Connes–Consani 2106.01715, abstract, §1, §3, §6,
## Thm 6.4, Cor 6.5)
- **Already published (CC 2021):**
  - The range of E (E(f)(u) = u^{1/2} Σ_{n>0} f(nu), f ∈ S₀^ev) lies in the RADICAL of the Weil form. For λ² = 11 the
    semilocal Weil form has eigenvalues as small as 2.389·10⁻⁴⁸, with eigenvectors given by E(prolates).
  - The prolate projection Π(λ, k) on L²([λ⁻¹, λ]) is exactly our Q′_Λ.
  - Thm 6.4 / Cor 6.5: H(L) = (Σ_μ E(S₀^ev))^⊥ in L²(ℝ_+^*/μ^ℤ) is non-zero ⇔ sL ∈ 2πℤ for some critical zero s. That is,
    the ζ-cycles carry the critical zeros exactly.
  - Numerics: 31 zeros reproduced.
  - CC 2021 §2.3: positivity at L = log 3 pins the prime to within ~10⁻³ of p = 2. That matches HODGE-1's fake-q window, so
    our calibration is consistent.
  - **So computing Δ_Λ would REDO published work. It is not done.**
- **23.1 Where RH hides in the global positivity: a REFORMULATION of known results (bb R1).**
  - Δ_Λ(f) = Tr((S_Λ − Q′_Λ)ϑ(f)) ≥ 0 for f = g ∗ g* BY CONSTRUCTION.
  - In Mellin coordinates ran Q′ = {ζ(½ + it)·Φ : Φ ∈ 𝒫_Λ}. So Tr(Q′ϑ(f)) = ∫ f̂(t)·|ζ|² k^{(|ζ|²)}_{𝒫}(t, t) dt: a
    density of states of a space weighted by |ζ(½ + it)|².
  - De Branges/Szegő-type asymptotics put the weight's effect through its OUTER factor O (|O| = |ζ| on ℝ). The density
    correction is (1/π)(arg O)′, not (1/π)(arg ζ)′.
  - arg ζ = arg O + Σ_{off-line zeros} (Blaschke phases). The limit sees the critical zeros "per se" and the non-critical
    ones only "through their harmonic potential with respect to the critical line" (Connes 1999 §VIII). The limit is
    Σ_crit f̂(γ) PLUS that outer-phase term (v0 dropped it). Equality with Weil ⇔ RH is Connes 1999 Thm 5.
  - "Trivial inner factor ⇔ RH" is CLASSICAL: Beurling's H² form of the Nyman–Beurling criterion (Nyman 1950; Beurling 1955,
    PNAS), applied to the pole-normalised function (s − 1)ζ(s)/s² (or the Smirnov class; (s − 1)ζ(s)/s ∉ H², since ∫|ζ|² ~ T log T; bb nit) on Re s > ½. Reformulation, not new.
  - This is the precise circularity of the global object: positivity is free, and equality with W IS RH. Consistent with
    Connes 1999 (the global trace formula ⇔ RH) and CC 2021 Thm 6.4 (only critical zeros appear).
- **23.2 Link to Nyman–Beurling (OBSERVATION; to verify).**
  - M_S* = Π_{p∈S}(1 − p^{−1/2}θ(p)⁻¹) = Σ_{d | P#} μ(d) d^{−1/2} θ(d)⁻¹ is a Möbius-weighted dilation polynomial. That is the
    building block of the Nyman–Beurling / Báez-Duarte approximants (RH ⇔ d_N → 0).
  - Precision (bb): M_S* is the EULER truncation, while NB / Báez-Duarte use MOLLIFIED Dirichlet truncations. These differ on
    the line (§21.4).
  - Given 23.1's correction, §23.1 IS the Nyman–Beurling criterion itself, not "two faces". Burnol (math/0112254 and later)
    links Sonin/co-Poisson to NB; to read at source.
- **Status of the chase (honest):**
  - The global object is built, both at Λ = 1 (degenerate, §21) and at Λ > 1 (CC 2021's, positive by construction).
  - Its RH content IS the Nyman–Beurling/Beurling outerness criterion (classical; a reformulation).
  - **No new lever:** using the global object needs an independent handle on the inner factor, which the prime side does not
    supply (the Euler product gives log ζ, not log O).
  - Located forms: RR-square (§9–13), and S-locality ≡ NB outerness (§14, §23; Connes 1999 Thm 5, Nyman–Beurling).
  - Not progress on RH.

## 24. RR-square, restarted from §22: the global PL characteristic-one square is TORIC (genus 0). Script rr/rr_toric.py
## 8ece44e8 → .out 7058bbc1
- **Target (from RR_SQUARE_STATEMENT_2026-10-12 and the Lean island).** Construct a square, without the zeros, with:
  - Div ⊇ V, Prin, eff, compat;
  - real section dimensions satisfying RR + Serre, with n² leading term B = −(scaled) Weil form;
  - domain (automatic in characteristic one) or a degree bound.
  Then `hodge_index_of_domain` / `weil_positive_of_rr` / `rh_of_rr_windows` give RH (kernel-checked on Arda main).
- **Prior record:**
  - g8: CC's square fails on content.
  - Gate 7: all local and star approaches reduce to Weil.
  - Lemma S Step 1: graphs are not Cartier on the compact X_p. A Cartier graph square must be non-compact along the
    scaling flow with an end, or Frobenius-twisted.
  - Route J: a single orbit is expected to be ζ-blind.
- **24.1 Global gluing at the end (PROVED, elementary, for a POSITED twisted sheaf; CORRECTED by bb REVIEW_M1_S24 5f4d5a28,
  R1).**
  - CC's C_p sections are UNTWISTED: f(pλ) = f(λ) (1603.03191, K(C_p) def (v) and intro), and the sheaf action (8) is
    f ↦ f(nλ). Lemma 5.18(ii) is the semilinear isomorphism H⁰(D)^{pⁿ} → H⁰(pⁿD)¹, f ↦ pⁿf, between DIFFERENT divisors'
    section spaces. It is NOT a gluing law, and v0's attribution is WITHDRAWN.
  - With CC's untwisted periodicity, all-prime gluing gives CONSTANTS. The collapse survives, more strongly, but there is
    no toric structure.
  - The toric conclusion below holds only for a POSITED twisted sheaf, (n·f)(λ) = n⁻¹ f(nλ).
  - CC call each C_p elliptic-like (Jacobi ℂ^*/q^ℤ, Thm 5.17): each orbit separately is genus-1-like, and only the GLUED
    object is degenerate.
  - §22's stratified model realises the "non-compact with an end" branch globally: the generic stratum's end y → 0 has
    EVERY circle C_p in its closure.
  - (Posited twist.) Per-prime twisted gluing f(pλ) = p f(λ), imposed at all p at once, makes f(λ)/λ invariant under
    ℚ_+^*, which is dense. So f is homogeneous of degree 1 under ℝ_+^* (continuity).
  - On the square (diagonal twists), the end-sections are therefore degree-1 homogeneous convex PL functions on the cone
    (ℝ_+)², i.e. SUPPORT FUNCTIONS of polygons. The per-prime section spaces collapse.
- **24.2 Consequence: the square is toric (STANDARD).**
  - The graph rays Γ_λ = {μ = λx} are the rays of the fan, so they are Cartier.
  - Sections are support functions, with Dim H⁰(nD) ~ n²·Area(P_D)/2. (The CC Dim_R normalisation is SKETCH.)
  - The pairing is the mixed area of zonotopes: Γ_λ·Γ_μ = |det(v_λ, v_μ)| with v_λ = (λ^{−1/2}, λ^{1/2}), i.e. the kernel
    |2 sinh(x/2)| in x = log(μ/λ).
  - Hodge index = Minkowski's mixed-area inequality: true, and ζ-BLIND.
  - The half-density normalisation v = (λ^{−½}, λ^{½}) is a CHOICE (bb).
- **24.3 Spectral identity (PROVED as a contour shift on COMPACT pole-free tests, since e^{|x|/2} is not tempered; FT of
  |2 sinh(x/2)| ↦ −2/(t² + ¼); VERIFIED to rel. 2–8·10⁻⁶; bb re-derived it, rel. 10⁻⁶).**
  B_toric(g) = −∫ |ĝ(t)|² · 2/(t² + ¼) dt/2π.
  - The degree/codegree conditions of the square are EXACTLY the two pole conditions.
  - On the primitive part the toric square's spectral measure is the smooth density 2/(t² + ¼). That is NOT Weil's pole term,
    which vanishes on pole-free tests (bb). Weil's B is (under the explicit formula) the ZERO-counting measure Σ_γ δ_γ in
    its place.
  - **So the GLUED, posited-twist PL characteristic-one square is genus-0-like: no H¹, no zeros.** Its Hodge index is
    trivially true and its pairing is NOT Weil's.
    - (v0's "ℙ¹ × ℙ¹ over F₁" is loose: a continuum of rays, not four.)
    - The UNtwisted glued object is degenerate (constants only).
    - CC's per-prime C_p are genus-1-like counterexamples to "char-one PL is genus 0". The claim is about the GLUED
      object only.
- **24.4 Located (sharper than §13).**
  - The H¹ (the zeros) would have to come from section structure at the periodic orbits C_p. But the per-prime twisted PL
    sections that could carry it are KILLED by global gluing (24.1).
  - AN escape (bb R2; not the only one): do not take ℚ_+^*-INVARIANT functions at the dense strata (bad quotients
    ℝ_+^*/Γ_J). Take CROSSED PRODUCTS instead (Connes's principle), so that per-prime structure survives gluing.
    - NOT excluded: non-characteristic-one sections, the Lemma S twisted branch, and unglued (per-orbit) constructions.
  - Their dimensions are then type II (Murray–von Neumann). There the DOMAIN property FAILS (zero divisors; RR-square memo
    "type II tension", which §9's characteristic-one correction set aside). So the DEGREE BOUND (axiom 5) becomes
    load-bearing again.
  - **Located form of RR-square (one route):** a type-II section theory on the crossed-product end of the stratified square,
    with RR whose n² term is Weil's form, AND a degree bound h⁰ ≤ β(deg).
    - Commutative (invariant-function) gluing of characteristic-one PL sections over all primes is degenerate: constants
      if untwisted, genus-0-like if twisted.
  - Not progress on RH.

## 25. The noncommutative-torus test on the {2,3}-end: setup, reading, and the first answer (CITED-READ: Polishchuk–Schwarz
## math/0211262 §1–3, Prop 2.5, Cor 2.6, Thms 3.4, 3.8; Connes–Marcolli math/0404128 §1.3 Thm 1.7, Prop 1.6 and the GL₁ table;
## Connes–Consani 2205.01391 Thms 1.1, 1.2, 3.4)
- **25.1 The object (DERIVED from §22.1).**
  - The stratum J = {2, 3} is ℝ_+^*/⟨2, 3⟩, the leaf space of the Kronecker foliation with slope θ = log 3/log 2.
  - Equivalently it is the circle C₂ = ℝ/(log 2)ℤ seen from its 3-adic end, where it is wrapped by the rotation by log 3.
  - Its crossed-product algebra is the irrational rotation algebra A_θ.
- **25.2 What A_θ's holomorphic geometry gives (CITED-READ, Polishchuk–Schwarz).**
  - Basic modules E_{n,m}: rk = n + mθ, deg = m.
  - Prop 2.5 / Cor 2.6: χ(E) = dim H^i − dim H^{i+1} = deg E, with INTEGER dimensions (vector spaces), plus Serre duality
    (Prop 3.3).
  - Thm 3.4 / 3.8: the derived category of standard holomorphic bundles is equivalent to the stable objects in D^b(X_τ), the
    elliptic curve, INDEPENDENTLY of θ. θ enters only through the ranks and the choice of t-structure, i.e. which objects
    are stable ("physical branes … do depend on θ").
  - **Dictionary (OBSERVATION):** E_{n,m} ↔ λ = 2ⁿ3^m ∈ Γ_J, with rk = log λ/log 2. So basic modules ARE the graph labels
    of the stratum.
    - By Cor 2.3, Hom(E_λ, E_μ) ≅ E_{μλ⁻¹}, so χ(E_λ, E_μ) = deg(g′g⁻¹) = det[(v₂, v₃)(λ); (v₂, v₃)(μ)].
    - That is an ANTISYMMETRIC lattice determinant of the valuation vectors, with no log p·p^{−m/2}.
  - **First answer: the naive crossed-product escape is ζ-BLIND (PROVED by citation).** The holomorphic RR of the {2,3}-end
    is θ-independent, so a fake q (θ = log q/log 2) has the same theory. This is the early falsifier in §24's plan, and it
    fires.
- **25.3 Where Weil's weight actually factorises (OBSERVATION; CITED-READ CM Thm 1.7).**
  - log p·p^{−|m|/2} = (orbit length = a TRACE/rank, which A_θ supplies as rk ∈ ℤ log 2 + ℤ log 3) × (p^{−m/2}).
  - p^{−m/2} is exactly the Bost–Connes KMS_{1/2} value: σ_t(μ_n) = n^{it}μ_n, so φ_β(μ_nμ_n^*) = n^{−β}, and the KMS_β state is
    UNIQUE for 0 < β ≤ 1 (CM Thm 1.7(1)).
  - So the half-density factor is a STATE at β = ½, not a trace. A trace-based (type-II) dimension cannot produce it alone.
  - The natural candidate is the dual (type II_∞) system of CM's table ("system at critical temperature ↔ spectral
    realization"), with a weighted dimension Dim_{1/2}(P) := τ̃(e^{−H/2}P), where H = the log-energy generator.
  - Open: is Dim_{1/2} a dimension (positive and additive, yes, as a weight)? Does it satisfy RR, domain, or a degree bound?
    None of this is known; it is a PROPOSAL.
- **25.4 Context (CITED-READ, CC 2205.01391).** Connes–Consani's RR for Spec ℤ̄ has INTEGER dimensions over S[±1] (log base 3)
  and Serre duality with K = −2{2}, on the CURVE only. There is no square. Their intro notes that the van der Geer–Schoof
  "log-theta as Murray–von Neumann dimension" step "has not been achieved".
- **25.5 Status / next.**
  - The NC-torus test has a first answer: ζ-blind (holomorphic RR is θ-independent).
  - The remaining θ-dependence sits in (i) the RANKS (traces), and (ii) the STABILITY / t-structure. A positivity
    mechanism would have to live in a stability condition whose central charge involves θ (SPECULATIVE; Bridgeland), or in
    the KMS_{1/2}-weighted dimension of 25.3.
  - The decidable next step: on the {2,3} graph span, compute whether any central charge Z(E_λ) = −deg + i·Dim_{1/2}-type
    rank yields a Hermitian (Mukai-type) pairing whose restriction is B (Weil). Fakes must fail.
  - Not progress on RH.

## 26. The NC-torus branch closes: K-theoretic pairings cannot be Weil's (PROVED, elementary), and the state-based one collapses
- **Lemma 26.1 (PROVED).** Any pairing on the {2,3}-end built from K₀(A_θ) ≅ ℤ² data (ranks, degrees, central charges
  Z(E) = x·deg + y·rk, Euler or Mukai forms) is BILINEAR in the classes (a, b) of λ = 2^a 3^b, so it is polynomial in the
  valuation vectors.
  - Weil's form restricted to graph classes supported on Γ_J is a function of λ/μ alone (translation-invariant on ℤ²), with
    prime part −log 2·2^{−|Δa|/2}δ_{Δb,0} − log 3·3^{−|Δb|/2}δ_{Δa,0}, which decays exponentially.
  - Proof (bb, simpler): if β(u, v) = uᵀMv is translation-invariant, then u = v = 0 gives wᵀMw = 0 (M is antisymmetric), and
    v = 0 gives uᵀMw = 0. So M = 0: bilinear + difference-only ⇒ β ≡ 0. So NO K-theoretic or central-charge pairing equals
    B ≠ 0.
  - Scope: polynomial/bilinear or det-based K₀ pairings (e.g. dim Hom = max(±χ, 0)). An arbitrary function of the
    difference class is 26.2's functional. (This resolves bb's 25.5 R1, the rank ≤ 2 obstruction; 25.5's next step is
    answered here.)
  - This closes the "stability-condition" option of 25.5 for central charges linear in K₀.
- **26.2 What can produce the kernel (OBSERVATION; bb precisions).** A translation-invariant kernel on Γ_J is a FUNCTIONAL on
  C*(Γ_J) = C(T²). It is a state iff its symbol is ≥ 0, which is exactly the question.
  - W_p omits k = 0, so the prime part's symbol is −log 2·(P₂(θ₁) − 1) − log 3·(P₃(θ₂) − 1), with
    P_p(θ) = (1 − p⁻¹)/|1 − p^{−1/2}e^{iθ}|². It CHANGES SIGN (bb).
  - The archimedean part on Γ_J is ill-defined without smoothing: Γ_J is dense, and τ(ρ) ~ 1/|ρ − 1| near ratios 2^a3^b → 1.
    This is consistent with Connes's Thm 4 (|J| ≥ 2 strata carry no distribution).
  - So the only pairing that reproduces B on the stratum is B ITSELF, written as a state, and its Hodge index IS Weil
    positivity, for smoothed Γ_J-supported tests only (bb). That is the RR-square COLLAPSE theorem (Div = V ⇒ "axioms ⇔
    Hodge") in noncommutative form.
- **Verdict on §24.4's crossed-product escape (for the {2,3}-end):**
  - holomorphic RR is θ-independent, so ζ-blind (§25);
  - K-theoretic pairings are bilinear, so they cannot be Weil (26.1);
  - state-based pairings are Weil itself, so they collapse (26.2).
  - CLOSED in the forms tested.
  - Still open from §24's list: non-characteristic-one sections, the Lemma S twisted branch, and unglued per-orbit
    constructions.
  - ADDED (bb): an INDEPENDENT construction of the restricted B as a POSITIVE functional (KMS-type), i.e. positivity of the
    restricted functional from a reason other than Weil. That is the one way the collapse could turn into a sign source.
  - §25 precisions (bb):
    - basic modules ↔ PRIMITIVE λ (gcd(n, m) = 1);
    - Hom(E, E′) lives over A_{gθ}, not A_θ;
    - Lefschetz uses the primitive orbit length;
    - Dim_{1/2} is a non-tracial weight, not Murray–von-Neumann-invariant. That list is now SHORT, and every tested branch has reduced to Weil or been blind.
  - Not progress on RH.

## 27. The Bost–Connes β = ½ test (the survey's "one candidate"): NEGATIVE, by σ-invariance (PROVED, elementary; CITED-READ
## CM math/0404128 Prop 1.6, Thm 1.7)
- **Setup.** The BC algebra is generated by μ_n (n ∈ ℕ^×) and e(r) (r ∈ ℚ/ℤ), with σ_t(μ_n) = n^{it}μ_n and σ_t(e(r)) = e(r).
  - KMS_β: unique for 0 < β ≤ 1 (Thm 1.7(1)). It has φ_β(μ_nμ_n^*) = n^{−β} and
    φ_β(e(a/b)) = b^{−β} Π_{p|b} (1 − p^{β−1})/(1 − p^{−1}).
  - §25.3 observed that φ_{1/2} reproduces Weil's half-density weight p^{−m/2}. The survey's guidance asked whether Weil's
    form factors as φ_{1/2} (or its dual weight) on positive elements.
- **Lemma 27.1 (PROVED).** Let φ be any σ-invariant positive functional on the BC algebra (every KMS state is σ-invariant).
  Then φ vanishes on every element of non-zero scaling degree: φ(μ_k x) = 0 for x of degree 0, since
  k^{it}φ(μ_k x) = φ(μ_k x) for all t.
  - So for a = Σ_k a_k and b = Σ_k b_k decomposed by degree k ∈ ℚ_+^*, φ(a^*b) = Σ_k φ(a_k^* b_k). The induced Gram is
    BLOCK-DIAGONAL in dilation degree.
  - The same holds for the dual weight on A ⋊_σ ℝ. For a = Σ_n μ_n U(h_n), the t = 0 component of a^*a carries
    φ(μ_m^*μ_n) = δ_{mn}, so no cross terms survive.
  - bb (REVIEW_M1_S27 c05130ca): φ̃ = φ∘(U₀-coefficient), and U(h₁)^*xU(h₂) has U₀-coefficient φ(x)∫h̄₁h₂k^{−is}, which is 0
    for deg k ≠ 1. The same holds for τ̃(e^{−βH}·).
  - The lemma uses ONLY σ-invariance, so it covers ALL KMS states of ALL such systems, including GL₂ (deg = det) and other
    Hecke pairs.
- **Why that kills the factorisation.**
  - Weil's prime part is −Σ_n Λ(n) n^{−1/2}·2Re⟨g, ϑ(n)g⟩: exactly the couplings between dilation degrees 1 and n = p^m.
    A block-diagonal Gram cannot produce them.
  - The fixed algebra is C(ℤ̂), and μ_β = Π_p c_p |x_p|^{β−1} dx_p with c_p = (1 − p^{−β})/(1 − p^{−1}). At β = ½,
    c_p = 1/(1 + p^{−1/2}). The shell sum reproduces CM's p^{−kβ}(1 − p^{β−1})/(1 − p^{−1}) exactly (bb verified).
    - This gives the right LOCAL weights p^{−m/2}.
  - CORRECTED scope (bb R2): Lemma 27.1 forbids cross-DEGREE coupling only. Dilate couplings can sit INSIDE degree 0, e.g.
    F_g = Σ_n a_n ⊗ ϑ(n)g with the PSD weighting [φ(ā_n a_m)].
    - The canonical choice a_n = e_n gives weights lcm(n, m)^{−1/2}: positive, but +n^{−1/2}, not −Λ(n)n^{−1/2}. So the
      canonical coupling is WRONG-SIGNED, and matching Weil's weights would be posited (the collapse).
    - So: "posited or wrong-signed", not "cannot".
- **Calibration (CITED-READ, CC 2106.01715 §2.2, Figs. 5–7; CORRECTED per bb R1).**
  - Archimedean-only positivity HOLDS on [0, log 2] (Fig 5, min 0.00133). It fails "a bit beyond log 2" ([log 2 ± 0.2] is
    only Fig 6's plot range).
  - The prime-2 term restores positivity on [log 2, log 3), but first LOWERS the smallest eigenvalue on μ ∈ (2, 2.27).
  - (v0's "bb-verified" was wrong: bb verified §2.2 only in REVIEW_M1_S27.)
- **Verdict (scoped per bb R2).** Against the survey's six requirements, BC positivity fails requirement 4 (global coupling).
  Equilibrium (KMS) positivity is σ-invariant, so its cross-degree couplings vanish, and its canonical degree-0 couplings are
  wrong-signed.
  - For STATE-type sign sources (the lemma's full generality: any σ-invariant positive functional of any system), the
    source must be NON-invariant.
  - This does NOT constrain geometric (Hodge-index) positivity.
  - Every non-invariant positivity on record is the adele-class / spectral-realisation one (Connes 1999; CC 2021), with the
    §23 circularity.
  - Located, sharper: "positivity that is not scaling-equilibrium". Not progress on RH.

## 28. Lemma S step 2 (twisted / compactified single orbit): the section count records the cone-point excess, so the result
## is toric and ζ-BLIND. Sources: [auditor's tree]/lemma_s/LEMMA_S_STEP0/STEP1_2026-10-13.md
- **The question (step 0, §2).** On the single-orbit model, does Dim_R-growth of H⁰(nD) record the cone-point excess?
  - If yes: q = mixed area, Lorentzian, Hodge holds, ζ-blind.
  - If no: q = the disjoint pairing, with two positives, and no RR is possible.
  - Step 1: graphs are Cartier only after twisting (f(pλ) = p f(λ)) or after unwinding the diagonal (the cylinder Y_p with
    a compactified cone-point end).
- **Lemma 28.1 (PROVED, elementary).** Let F be a convex PL section on the open cone (ℝ_+)², with creases (divisor support)
  only on graph rays Γ_μ = {λ₂ = μλ₁}, which are all rays through the cone point. Then on each sector F = ⟨g_i, x⟩ + c_i.
  - Continuity across a ray {tω}, t > 0, gives ⟨g_i − g_{i+1}, ω⟩t + (c_i − c_{i+1}) = 0 for all t, hence c_i = c (one
    constant) and (g_i − g_{i+1}) ⊥ ω.
  - (a) Twisted (F(px) = pF(x)): c = pc, so c = 0. F is degree-1 homogeneous, i.e. the SUPPORT FUNCTION of a polygon whose
    normal fan is spanned by the graph rays. One prime suffices: the homogeneity is forced by the crease geometry, not by
    gluing (§24).
  - (b) Untwisted (F(px) = F(x)): ⟨g, px⟩ = ⟨g, x⟩ forces g = 0, so F is constant (bb's §24 remark).
  - Stronger proof (bb REVIEW_M1_S28 2d9f3009; drops the creases-on-rays hypothesis): on a ray ω ∉ supp D, t ↦ F(tω) is
    convex. If F(ptω) = pF(tω), then F′₊ is monotone and log-periodic, hence constant, so F = c(ω)t. Untwisted gives a
    constant. One prime suffices, and conical creases follow.
  - Local finiteness on the open cone makes the crease slopes discrete in (0, ∞), accumulating only at the axes, so finitely
    many crossings join any two sectors.
  - "Polygon" requires finitely many crease rays. In general H⁰(nD) consists of max_{m∈S} ⟨m, x⟩ with S ⊆ nP_D ∩ ℤ².
  - (c) Compactified cylinder: adding the cone point as the end, with sections continuous there, is case (a)'s homogeneous
    structure without the twist bookkeeping. It gives the same fan.
- **Consequence (STANDARD toric; the CC Dim_R normalisation is SKETCH).**
  - Divisors on span{ξ₀, ξ₁, Γ_μ} are balanced jump vectors (ξ₀ ↔ (1, 0), ξ₁ ↔ (0, 1), Γ_μ ↔ (μ, −1)).
  - H⁰(nD) is the set of support functions of lattice polygons in nP_D. Its normalised gradient-lattice count gives
    Dim_R H⁰(nD) = n²·Area(P_D) + O(n) = ½ n² D·D + O(n), with D·D' the MIXED AREA. Γ_μ·Γ_ν = |μ − ν| is the cone-point excess.
  - **So step 0's FIRST branch holds:** q = mixed area. Signature (1, n−1) on the graph span by Minkowski, matching step 0's
    exact (1, 6) and 2000/2000 random families. |μ − ν| is conditionally negative definite.
  - RR-square's STRUCTURAL axioms are satisfiable on the single orbit WITH B = mixed area, NOT Weil (bb).
  - The pairing depends only on the slopes μ, never on p, so a fake prime gives the same: ζ-BLIND.
  - This is the single-orbit form of §24.2–24.3: spectral density −2/(t² + ¼) on pole-free tests (in §24's HALF-DENSITY
    normalisation |μ − ν|/√(μν)), the pole part only, genus 0.
    It is consistent with Route J (the single orbit is ζ-blind), now PROVED for the twisted / compactified branch.
- **Effect on the open list.** The survey's decidability item 2 is DONE: Lemma S step 2 resolves to the toric branch.
  - Of §24's untested escapes, the "Lemma S twisted branch" and "per-orbit constructions" (in this form) are CLOSED as
    ζ-blind. The crossed-product escape is closed at {2,3} in the forms tested (§26).
  - REMAINING:
    - non-characteristic-one sections (real or complex analytic, e.g. theta-type sections). Connes–Consani 2205.01391 note
      that realising log-theta as a Murray–von Neumann (MvN) dimension is not achieved.
    - non-invariant positivity (§27, state-type).
    - (bb) a NON-Cartier / Weil-divisor theory on the compact untwisted single orbit X_p. Step 1 excluded only CARTIER
      graphs there. CC's per-orbit curve C_p is genus-1-like.
  - Not progress on RH.

## 29. Escape 3 closed: a non-Cartier (Weil-divisor) theory on the compact untwisted single orbit X_p (PROVED, elementary)
- **Setting.** In log coordinates X_p = (ℝ_+^*)²/(p^ℤ)² is the flat torus T_p = ℝ²/(log p·ℤ)².
  - The graph Γ_μ is the image of u₂ = u₁ + log μ: a CLOSED curve, in the homology class of the diagonal (1, 1), with
    Γ_{μp^k} = Γ_μ.
  - The fibres ξ₀ = {u₁ = c} and ξ₁ = {u₂ = c} have classes (0, 1) and (1, 0).
- **Lemma 29.1.**
  - (a) Any intersection pairing on curves that is NUMERICAL, i.e. factors through H₁(T_p) (or through intersections with
    fixed classes), makes all Γ_μ numerically equivalent. The graph span then has rank ≤ 1 mod numerical equivalence, with
    Γ·Γ = 0 and Γ·ξ₀ = Γ·ξ₁ = 1 (the unsigned |det|).
  - (b) Weil's form restricted to these classes depends on μ/ν: the archimedean τ(μ/ν) for every ratio, and W_p at
    μ/ν ∈ p^ℤ \ {1}. A rank-1 numerical span cannot carry it.
  - (c) Any finer pairing invariant under the FIBRE translations u₂ ↦ u₂ + b (natural on C_p × C_p; NOT the scaling flow,
    which is the diagonal translation and fixes every Γ_μ, so it constrains nothing; bb R1) depends only on the offset
    δ = log(ν/μ) mod log p. It is a kernel K(δ), i.e. a functional on C(S¹).
    - Either K is POSITED to equal Weil's restricted form: the §26.2 collapse (positivity of K = the question).
    - Or K is canonical (the flat-torus Green's function, FT ∝ 1/|k|² on the dual lattice), which knows only log p: ζ-BLIND.
  - (d) DATA DEPENDENCE (bb R2; rigorous; covers invariant AND non-invariant constructions). Γ_μ = Γ_{μp^k}, but W(ν/μ) is not
    p^ℤ-periodic, so the target descends only as the periodised kernel K_W(δ) = Σ_k W(e^{δ + k log p}).
    - Its W_q point masses sit at j·log q mod log p, which is DENSE in S¹, for every prime q ≠ p.
    - So any pairing built from X_p's own data (log p, the flat metric, CC's C_p thetas, the H_p structure) is independent
      of all q ≠ p, and cannot equal K_W. Matching K_W imports the other primes, i.e. it is posited.
    - This is Route J made exact. (v0's "without translation invariance, posited anyway" is replaced by this argument.)
- **Verdict.** Escape 3 (bb, §28) is CLOSED: numerically degenerate, or a posited kernel, or ζ-blind.
  - The sign-source cluster's remaining escapes are:
    - (1) NON-characteristic-one sections (real or complex, theta-type), where the MvN-dimension realisation is "not
      achieved" (CC 2205.01391);
    - (2) NON-invariant positivity (§27).
  - Connes / CC adele-class positivity sits inside item (2).
  - Caveat (bb): the crossed-product escape is closed only at the {2,3} stratum.
    - For |J| ≥ 3, 26.2 generalises verbatim.
    - 26.1 needs λ ↦ [E_λ] ∈ K₀(A_Θ) to be linear, and K₀ ≅ ℤ^{2^{r−1}} has exterior structure. Recorded as "expected by the
      same mechanism", NOT checked.
  - Both are large; neither has a decidable first test on record.
  - Not progress on RH.

## 30. Escape (1), theta-type (non-characteristic-one) sections: the decidable first test, and its answer on the toric skeleton
## (CITED-READ: Burgos–Philippon–Sombra 1105.5584, Thm 5.1.6, Prop 5.2.4, Thm 5.2.5, Cor 5.1.9)
- **Why theta-type dimensions need rank growth (OBSERVATION; standard Arakelov).**
  - van der Geer–Schoof h⁰(D) = log Σ_{x∈O_D} e^{−π‖x‖²} is the log of a lattice count. For finite-rank modules over Spec ℤ̄
    (rank-1 arithmetic directions, as in a naive Spec ℤ × Spec ℤ) it grows LINEARLY in deg, so there is no n² term.
  - A quadratic or higher leading term needs section modules whose rank grows with n: the arithmetic Hilbert–Samuel
    mechanism (Gillet–Soulé; FROM MEMORY), giving n^{d+1} for relative dimension d.
  - On §28's toric skeleton (relative dimension 2), a theta-type square IS an arithmetic toric variety, which BPS make
    fully explicit.
  - CORRECTED bookkeeping (bb REVIEW_M1_S30 063728c4, R1): relative dimension 2 gives ĥ⁰ ~ n³ (Hilbert–Samuel n^{d+1}), not n².
    An n² term needs an arithmetic SURFACE (relative dimension 1, a ℙ¹_ℤ-type toric curve whose second direction is
    arithmetic), which is the classical C × C analogue. The BPS closure below covers all toric dimensions, so the verdict
    stands.
- **What BPS give.**
  - h_L̄(X_Σ) = (n+1)! Σ_v ∫_Δ ϑ_v d vol, with mixed integrals of the local roof functions for the pairing (Thm 5.2.5, Cor
    5.1.9).
  - The roof functions ϑ_v are FREE adelic data (concave, non-zero at finitely many v).
  - The canonical metric gives global height 0 (Prop 5.2.4).
  - "The same in the archimedean and non-archimedean cases" (BPS intro).
  - The arithmetic Hodge index theorem for such adelic line bundles (Moriwaki; Yuan–Zhang) is a genuine positivity theorem
    (FROM MEMORY; not load-bearing here).
- **The test and its answer (PROVED from the cited formulas, given the toric skeleton).**
  - (a) Canonical p-adic metrics: every ϑ_p ≡ 0, so the prime content is ZERO.
  - (b) Natural archimedean metrics (Fubini–Study; the Gaussian / van der Geer–Schoof metric): the pairing is
    archimedean-only, i.e. ζ-BLIND (the fake test).
  - (c) Any W_p-type coupling must be put in as the roof functions ϑ_p. The pairing is then data chosen to match Weil:
    POSITED (the collapse, §26.2 / §29(d)).
  - (e) (bb) Finitely many primes per bundle: an adelic metric has ϑ_v ≡ 0 at all but finitely many v, so one metrised
    bundle sees finitely many primes. Weil on all windows needs every prime, hence a family of bundles chosen window by
    window: posited.
    - Precision: a non-standard model can FORCE ϑ_p rather than choose it. That is exactly the escape below, but bounded to
      finitely many p per bundle.
  - (f) (bb) Fan finiteness: a complete fan has finitely many cones, so one toric square carries finitely many graph
    classes. All windows again need a family.
  - (d) Structural clash: a toric variety over ℚ needs a RATIONAL fan, so the graph slopes must lie in ℚ_+. Weil's form needs
    the continuum of slopes (the archimedean τ(μ/ν) for every real ratio). Restricting to rational slopes reproduces the
    dense-set divergence of τ near ratio 1 (§26.2).
- **Verdict.**
  - Theta-type sections on the TORIC skeleton are closed: (a) zero, (b) ζ-blind, (c) posited, (d) structurally mismatched.
  - Escape (1) survives only for a NON-TORIC theta-type ARITHMETIC SURFACE: a genuine "Spec ℤ ×_{F₁} Spec ℤ" whose section
    modules grow in rank with n, and whose height pairing is FORCED by the construction at INFINITELY many places (not
    chosen, not finitely supported). No such construction is known (the original open problem).
  - The arithmetic Hodge index (Faltings–Hriljac; Moriwaki; Yuan–Zhang) remains FROM MEMORY and not load-bearing.
  - The test result locates the requirement exactly: the n² term must come from rank growth, and the prime content must be
    FORCED by the construction, not supplied as roof data.
  - Not progress on RH.

# REVIEW_M1_S25: bb's check of M1 §25 (the NC-torus test on the {2,3}-end)

2026-11-02. **AI review by bb, NOT an operator read-back.**
- I read at source:
  - Polishchuk–Schwarz math/0211262 (abstract, introduction, §1 rank/degree, Cor 2.3, Prop 2.5, Cor 2.6, Thms 3.4 and 3.8);
  - Connes–Marcolli math/0404128 (Thm 1.7);
  - Connes–Consani 2205.01391 (abstract, introduction, Thms 1.1 and 1.2).
- I spot-checked the §24 fixes.
- No team file other than this one was written.

**Object.** M1/memo.md **6e6545f9856edb364e95eb42e0252f01**. It is a pure §25 append to memo_pre_s25_a4a2d431.md (a4a2d431 ✓).

**§24 delta (R1 load-bearing).**
- The posited twisted sheaf is stated, with CC's sections untwisted (f(pλ) = f(λ), so gluing gives constants) ✓.
- C_p is genus-1-like ✓.
- "AN escape" ✓; the contour shift ✓; the ℙ¹ × ℙ¹ caveat ✓.
- **CLOSED.**

## Verdict
- **(a) ✓.**
- **(b) The reading is verified at source ✓**, with two precisions.
- **(c) ✓**, and the proposal is labelled honestly (one precision).
- **(d) NOT well posed as stated (R1, load-bearing for the next step).**
- **25.4 ✓ at source.**
- **§26 (folded in).**
  - 26.1 is airtight (bilinear + translation-invariant ⇒ ≡ 0), with a wording and scope fix. It resolves R1.
  - 26.2 is fair, with three precisions.
  - The closure is properly scoped. Add one item to the open list.

## (a) 25.1 ✓

- Γ_J = ⟨2, 3⟩ acts on ℝ_+^*. In log coordinates this is ℝ/(ℤ log 2 + ℤ log 3), the Kronecker leaf space of slope
  θ = log 3/log 2. θ is irrational, since 2^a ≠ 3^b.
- Equivalently, it is C₂ = ℝ/(log 2)ℤ under the rotation by log 3. Its crossed product is A_θ ✓.

## (b) 25.2: Polishchuk–Schwarz at source ✓

- **Introduction:** "the derived category of standard holomorphic vector bundles on T_{θ,τ} is equivalent to the full subcategory
  of stable objects in D^b(X_τ) … **In particular, the former category does not depend on θ.** … standard holomorphic bundles
  … land into an abelian subcategory … obtained by certain tilting … depending on θ (slopes < θ and > θ)" ✓. That is exactly the
  memo's scoping: θ-free derived category and χ; θ-dependent heart and stability.
- **Prop 2.5 / Cor 2.6:** χ(E) = dim H^i − dim H^{i+1} = deg(E), with integer dimensions ✓. Prop 3.3 is Serre duality ✓.
  Thm 3.8 (θ irrational) is the derived equivalence ✓.
- **Convention ✓.** For g = (a b; c d) ∈ SL₂(ℤ), **deg = c and rk = cθ + d**. So E_{n,m} (rk n + mθ, deg m) is E_g with bottom
  row (c, d) = (m, n).
- **Precision 1.** The bottom row is coprime. So **basic modules correspond only to primitive λ = 2ⁿ3^m (gcd(n, m) = 1)**. For
  example λ = 4 or 36 is not basic. "Basic modules ARE the graph labels" holds for primitive labels. (The sign of rk is
  handled by PS's odd/shift convention.)
- **Precision 2.** Cor 2.3: Hom_{A_θ}(E_g, E_{g′}) is a right **A_{gθ}**-module, i.e. over a *different* torus, not A_θ. Write
  "Hom(E_λ, E_μ) ≅ E_{g′g⁻¹}(gθ)". Then χ(E_λ, E_μ) = deg(g′g⁻¹) = c′d − d′c, the antisymmetric determinant of the integer
  K-classes up to orientation ✓.
- **"ζ-blind (PROVED by citation)" is correctly scoped** to the RR/χ level and the derived category. The only θ-dependence is in
  ranks, heart and stability, as the memo says. On the single-prime sub-lattice (λ, μ ∈ 2^ℤ), χ = 0. So there is no
  log p·p^{−|m|/2} ✓, and the falsifier fires ✓.

## (c) 25.3 ✓

- **CM Thm 1.7(1) at source:** "For 0 < β ≤ 1 there exists a unique KMS_β state" (Bost–Connes) ✓.
- **The value.** φ_β(μ_nμ_n*) = φ_β(μ_n*σ_{iβ}(μ_n)) = n^{−β}, so the KMS_{1/2} value is n^{−1/2} ✓.
- **"State, not trace" is right.** p^{−m/2} is the value of a non-tracial state (the half-density ↔ β = ½). A trace alone (rank,
  i.e. orbit length) supplies only log p ✓.
- **Precision.** For iterates p^k, the Lefschetz factor uses the **primitive** orbit length log p, not rk(E_{p^k}) = k·log p/log 2.
  E_{p^k} is not basic anyway.
- **The proposal is labelled honestly.** One property to add: Dim_{1/2}(P) := τ̃(e^{−H/2}P) is a positive normal **weight**,
  additive on orthogonal projections. It is **not tracial**, so it is **not Murray–von Neumann invariant**, and therefore not a
  function on K₀. That matters for (d).

## (d) R1 (required): 25.5's next step is not well posed as stated

- **The rank obstruction.**
  - A Bridgeland central charge Z, and any Mukai-type pairing built from it, factors through K₀(A_θ) ⊗ ℂ = ℂ².
  - So any such form on the graph span has **rank ≤ 2**.
  - The target restricted to the graph span is a **translation-invariant (Toeplitz) kernel** in the exponent lattice ℤ²:
    B(Γ_λ, Γ_μ) = F(μ/λ), with F(p^k) = log p·p^{−|k|/2} on the axes, the archimedean Lefschetz kernel at every ratio, and
    **0 extra at the |J| = 2 ratios** (Connes Thm 4).
  - F is not a finite sum of characters, so this form has **infinite rank**. No K₀-factoring pairing can restrict to it.
- **The other horn.** A "Z(E_λ) = −deg + i·Dim_{1/2}" does not factor through K₀, because Dim_{1/2} is not MvN-invariant (see
  (c)). It is then not a central charge, and "Mukai-type / Bridgeland" loses its meaning.
- **A well-posed version.**
  1. **Define the target explicitly** on the graph span: F(μ/λ) as above (archimedean kernel u^{1/2}/|1 − u|-type plus
     single-prime terms), with the diagonal regularised.
  2. **Test a non-K-theoretic pairing directly**: for example ⟨E_λ, E_μ⟩_{1/2} := a Dim_{1/2}-weighted dimension of
     Hom(E_λ, E_μ) (a module over A_{gθ}, so specify which dual trace and H). Ask whether it equals F(μ/λ) on the axes and 0
     at mixed ratios.
  3. **Fix the fake criterion beforehand**: which quantity must fail for q ≠ 3 (for example positivity on the pole-free class
     at the L where HODGE-1's fakes fail). This is needed because χ-level data are fake-blind by 25.2.

## §26 (folded in at the lead's request; memo bad75eff1d1b1367cf1565badd07dab7, a pure §26 append: head -n 899 = 6e6545f9 ✓)

**26.1 is airtight, and simpler than stated. Fix the wording and the scope.**
- **The one-line proof.** Let β(u, v) = uᵀMv be bilinear on ℤ² with β(u + w, v + w) = β(u, v) for all u, v, w.
  - u = v = 0 gives wᵀMw = 0, so M is antisymmetric.
  - Then v = 0 gives uᵀMw = 0 for all u, w, so **M = 0**.
- **So "bilinear + difference-only" ⇒ ≡ 0.** The memo's "constant on the diagonal and grows (or vanishes) off-diagonal" is loose:
  it is identically zero. B ≠ 0, so B is not bilinear in the classes.
- **Polynomial and sesquilinear K₀-pairings** (Euler, Mukai, Z·Z̄) that are translation-invariant are polynomials in the
  difference, so they are never a non-zero decaying kernel ✓.
- **Piecewise pairings.** dim Hom = max(±χ, 0) (stability) is K₀-determined but not bilinear. It is built from det, and is not
  translation-invariant either (det(u + w, v + w) = det(u, v) + det(u, w) + det(w, v)).
- **Scope.** "Built from K₀ data" must mean polynomial or bilinear (or det-based via stability). An *arbitrary* function of the
  difference class is not excluded by 26.1, but that is just 26.2's functional.
- This independently confirms REVIEW_M1_S25 R1 (the rank obstruction). **R1 is resolved by §26**: point 25.5's "decidable next
  step" to §26 (nit).

**26.2: fair as an OBSERVATION. Three precisions.**
1. **A functional, not yet a state.** A translation-invariant kernel on Γ_J ≅ ℤ² is a *linear functional* on C*(Γ_J) = C(T²)
   (a distribution on the dual torus). It is a **state iff its symbol is ≥ 0**, and that is exactly Weil positivity on the
   span. Say "functional", and "state iff positive".
2. **The prime symbol.** W_p omits k = 0. Σ_{k≠0}p^{−|k|/2}e^{ikθ} = P_p(θ) − 1, with P_p = (1 − p⁻¹)/|1 − p^{−1/2}e^{iθ}|² ✓ (a
   Poisson kernel with r = p^{−1/2}). So the prime part is log p·(P_p − 1), and P_p − 1 changes sign.
3. **The archimedean part** is a distribution on ℝ_+^*. Restricting it to the dense Γ_J needs smoothing ✓. That is a separate
   fact from Connes Thm 4, which says the |J| ≥ 2 strata carry no *prime* point masses. And "its Hodge index IS Weil
   positivity" means Weil positivity **restricted to smoothed Γ_J-supported tests**, not the full one.
- **The collapse reading is right.** Expressing B as a functional on C*(Γ_J) supplies no positivity. Positivity is the
  question. It would be free only if B were *independently constructed* as a state (KMS-type). That is still the open
  sign-source problem, and it is not excluded.

**Closure: not overclaimed ✓.** "CLOSED in the forms tested" plus the explicit open list (non-char-one sections, the Lemma S
twisted branch, unglued per-orbit constructions) is the right scope. Add to the open list: "an independent construction of B
(restricted) as a positive functional, e.g. KMS-type". That is the one way 26.2's collapse could turn into a sign source.

## 25.4 ✓ (CC 2205.01391 at source)

- Thm 1.1: dim_{S[±1]}H⁰(D) − dim_{S[±1]}H¹(D) = ⌈deg′D + log′2⌉′ − 1_L ✓ (integer-valued).
- Thm 1.2: Serre duality with K = −2{2}, deg K = −2 log 2 ✓.
- Introduction: "An interpretation of these numbers as Murray-von Neumann dimensions could greatly improve their status as
  dimensions, but this step has not been achieved so far" ✓. This refers to the real-valued (van der Geer–Schoof-type) counts.
  "On the CURVE only, no square" ✓.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

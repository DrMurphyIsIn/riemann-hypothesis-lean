# HAR-1: Haran's arithmetic surface, the first decidable test of the surviving escape (1)

2026-11-03. Lead: Riemann researcher. The user said: "Take the next step to close RH". This round is NOT RH progress unless
it passes KT-HAR1, and the user decides on anything public.

## Why this, why now
- **What M1 left open.** M1 §30 left one geometric escape: a NON-toric arithmetic surface "Spec ℤ ×_{F₁} Spec ℤ" with
  section modules of growing rank and height data FORCED at infinitely many places. The record had no decidable first test
  for it (M1 §29 verdict).
- **What the record has already closed:**
  - ABS-1 (obstruction paper A8, KT9) closed the sphere-spectrum base: π₀𝕊 = ℤ gives a rational collapse.
  - TWOLEG closed Borger/Witt/Habiro: a ruled surface, rank-2 NS, and design (i) equals −Weil by construction.
  - The heuristic A13 says the missing base needs "π₀ strictly below ℤ".
- **Haran's construction is the one candidate on the literature map that claims exactly that.** It is "Non Additive
  Geometry", arXiv 2402.04456 (the Compositio 2007 / Mem. AMS 246 (2017) programme). CITED-READ (Introduction):
  - In the category of commutative props CPrep, the categorical sum ℤ ⊗_F ℤ is NOT the diagonal (0.21).
  - Its total-commutative quotient (CrPrep) is ℤ.
  - spec of compactified ℤ is a pro-scheme with the real prime η_ℝ.
  - The Witt ring W(spec ℤ) has the cyclotomic basis φ_n, traces given by Ramanujan sums, a Hilbert space with |φ_n|² = φ(n),
    and zeta operators whose traces give ζ(s), via (0.53)–(0.56).
  - No intersection theory, no Δ² and no positivity are given on ℤ ⊗_F ℤ.
- **The record has not tested Haran.** He was named once in a candidate list (hodge1/PLAN.md:114).

## Tracks

### H0: read at source (no code)
- **Read:** 2402.04456 (chapters 1–4, 9–10, 17, 18); 1709.05831 ("Geometry over F₁"); 2204.08107 ("Homotopy and
  arithmetic"); 0911.3522 (prolegomena); and, where reachable, Mem. AMS 246.
- **Extract, verbatim:**
  - the definition of ℤ ⊗_F ℤ in CPrep, and any explicit description of it (generators, relations, low arities);
  - spec(ℤ ⊗_F ℤ) as a topological space: its points over (p, q), (p, η) and (η, η);
  - any divisor, Picard or intersection notion;
  - every statement Haran makes about RH, Weil's proof, Frobenius graphs or a Hodge index.
- **Label every claim** CITED-READ or FROM MEMORY.

### H1: decidable structure tests (small computations, exact arithmetic)
- **T1 (dimension):** is spec(ℤ ⊗_F ℤ) 2-dimensional? Are there points lying over a pair of distinct primes (p, q), as for
  F_q[x] ⊗ F_q[y]? Compute the prime ideals of low-arity truncations.
- **T2 (off-diagonal classes; bb K1).** Hom(ℤ ⊗_F ℤ, ℤ) = {∇}, since End(ℤ) = {id} and F is fully faithful. So maps to ℤ
  cannot give a graph. Test instead for codimension-1 primes of spec(ℤ ⊗_F ℤ) off Δ, and for Cartier divisors (locally
  principal, for both additions) other than Δ.
- **T3 (FF calibration, decisive; bb K2).** The totally commutative quotient reproduces F_q[t, s] trivially, so the test
  is run on the COMMUTATIVE sum A ⊗_{F_q}^{CPrep} A. It asks:
  - What is its spec?
  - Does the excess over F_q[t, s] carry cycles?
  - Does the Frobenius graph exist as a divisor on it?
  - Does Castelnuovo–Severi (Δ², Γ_F², Γ_F·Δ) hold?

  Run it for A = F_q[t] (ℙ¹, genus 0) AND for the coordinate ring of a genus ≥ 1 curve (an elliptic curve E/F_q), since ℙ¹ has
  no Hodge-index content.
  - The FF analogue of η_ℝ is the place at infinity of the projective curve, which the compactified construction must
    include.
  - A T3 pass is necessary, not sufficient.
  - **T3-negative (bb E3):** the construction yields no Frobenius graph as a class, or Castelnuovo–Severi fails on genus ≥ 1.
- **T4 (forced data):** if T1–T3 pass, compute the induced pairing on the classes found. Its prime content must be FORCED
  at every p (KT-HAR1 item 4).

### H2: synthesis and gate (lead)
Score Haran's surface against M1's requirements and the zoo.

## Kill test KT-HAR1 (v2.1, after bb REVIEW_KT_HAR1 8eea436b K1–K6 and E1–E3, and Add.1 a999c43f K5; KT-SYN (KT73), KT9 and the CORE closure rule apply by reference)
A Haran-surface candidate passes only if it meets every item 0–8:
- **0. Statement exact.** The object (ℤ ⊗_F ℤ in CPrep, or a named sub- or quotient object) and the claimed pairing are
  stated exactly.
- **1. Labels.** Every step is PROVED or CITED-READ.
- **2. Non-collapse.** It is not the diagonal: T1 shows points over (p, q) with p ≠ q, OR T2 gives an off-diagonal class.
- **3. FF calibration.** T3 reproduces C × C over F_q, including the Frobenius graph and Δ² = 2 − 2g, by the same
  construction.
- **4. Forced, infinitely supported prime content.** The pairing's p-adic terms come from the construction at EVERY p, not
  from chosen roof data. This is M1 §30(e).
- **5. Sign source (bb K3).** Any positivity is DERIVED (a Hodge-index-type theorem on the object) and is not RH-equivalent
  by collapse: KT1 (posited sign = collapse), KT8 and KT39.
  - Haran's own pairing (0911.3522 §8.7, (8.7.7)) is Weil's form BY DEFINITION, so as it stands it fails KT1.
- **5b. KT9 no-gos (bb K4).** It falls under none of the six:
  - (i) a constant term of a maximal parabolic of a split group (trivial Levi data, spherical vector);
  - (ii) a compact object with Cartier graph classes and a scaling holonomy;
  - (iii) ζ as an Euler factor of a pure odd-weight H¹;
  - (iv) a base whose π₀ is ℤ (the sphere spectrum);
  - (v) a real-coefficient Weil cohomology for Spec O_K;
  - (vi) a compact Kähler object with a continuous flow.
  - Watch especially (ii): Haran's Pic(spec ℤ̄) = ℝ₊ is a scaling holonomy.
  - Watch also the Hilbert space on W(spec ℤ̄), which is an invariant-state structure (M1 §27).
- **6. Calibration (bb K5; CORE closure rule, CORE :38–43).** Run on each of CORE's named zoo fakes, it FAILS at exactly
  the axiom that fake breaks, with the failing step named:
  - DH, EP5 and EPQ2: no Euler product;
  - TW: the functional equation and continuation;
  - G: a single pole and Ramanujan;
  - N8 and ζ_A: real weights;
  - BDR-deletion and PT2: no functional equation, or wrong support.

  The extra controls stay too: Beurling/DMV systems, ζ(s − 0.3)-type shifted Euler products (gate 4 §4), and the parity twins.
  - **Ring-less fakes.** Most fakes have no ring, so the construction cannot even be run on them. That is NOT a pass: the
    candidate must say at which step a fake's data, fed in as a Dirichlet series or comb, breaks the construction.
  - **Quadratic ζ_K.** Running the same construction on ℤ[√−d], it must be CONSISTENT WITH THE VERIFIED ZEROS (Platt 2016;
    Watkins 2004; Lu–Zaman–Zhao 2026), as CORE requires.
  - **An empty calibration set is never passed.**
- **6b. KT73 (KT-SYN), in full:**
  - (1) Name the ζ-specific step. In degree 1 the calibration set is empty by theorem, so the step must use Γ_ℝ, Λ_F = Λ,
    a(n) ≡ 1 and conductor 1 explicitly (KT53).
  - (2) Not a collapse (KT1, KT39).
  - (3) Keep what the record shows is discarded: phases, precision at ζ's margin, or a lower bound that excludes the
    Alternative Hypothesis.
  - (4) Consistent with the counterexample side: CE-1's region B and every certified window.
- **7. Independent check.** bb checks it independently.
- **8. Governance.** It is not called RH progress, and nothing leaves the team without the user's word.

**Gate default: NO (bb K6).** A GO needs every item above met with evidence.

**Early stops (bb E1–E3):**
- **CLOSED needs a PROVED negative.** A negative found on a finite truncation only is recorded as NOT FOUND, with its range.
- **T3 negative:** no Frobenius graph as a class, or Castelnuovo–Severi fails on genus ≥ 1. If PROVED, the surface is closed
  on the FF calibration.
- **No new pairing:** if no pairing on ℤ ⊗_F ℤ exists in the sources or the computations other than (8.7.7), the surface is
  closed at KT1, posited.
- **T1 and T2 both negative and PROVED** (no points off Δ, no codimension-1 primes or Cartier divisors off Δ): closed under
  escape (1). Record the A13 heuristic as sharpened.
- **Order (agreed with bb):** T3 first, with K2's genus ≥ 1 case. T1 next, using bb's decidability sketch in
  REVIEW_KT_HAR1.md: points are pairs of additions, of characteristics p and q, on one multiplicative monoid.

## Resources
- H0 is one agent, read-only, ≤ 2 h.
- H1 is one agent: Python/sympy exact arithmetic, jobs ≤ 30 min, BLAS pinned to 1, DONE files.
- No Lean, lake or git; no external code run.
- Memos go to bb, then the gate, then the user.

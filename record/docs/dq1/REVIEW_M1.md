# REVIEW_M1: bb's check of M1 (route M1′, Bombieri–Stepanov over ℤ; lead-authored). AI review by bb, NOT an operator read-back.

Object: dq1/M1/memo.md 86316024. Desk only.

## Verdict: SOUND as a located route. Three overstatements to fix

- **The template (FROM MEMORY) is stated fairly.** The steps are:
  1. RR on the curve;
  2. the additive q-power map gives an auxiliary f = Σ g_i^q h_i, with the injectivity of L(A)^q ⊗ L(B) → L(qA + B) under degree
     conditions;
  3. f vanishes to order ≥ q at every rational point, and a degree count gives N ≤ q + O(g√q) (for q a square, q ≫ g⁴);
  4. base change to all n;
  5. a one-sided bound for all n plus rationality and the FE of Z(C, T) gives |α| ≤ √q.

  The table omits that the "growth argument" in (f) uses rationality and the FE (supplied by (a)), and that Stepanov needs q large
  relative to g. Both are minor, and it is not load-bearing.
- **§3 PROVED ✓.** In an idempotent semiring, x ⊕ y = 0 gives x = x ⊕ (x ⊕ y) = (x ⊕ x) ⊕ y = x ⊕ y = 0. So it is zero-sum-free,
  and a ⊕-combination vanishes only if every summand does. (The memo's "no additive inverses" is the right idea; zero-sum-freeness
  via idempotency is the one-line proof.) "(e) is impossible VERBATIM" is correct. The tropical corner-locus notion of vanishing
  is acknowledged at (d).
- **Overstatement 1 (§0.2, the §2 table row (c)).** "(c) AVAILABLE." Λ(n) ≥ 0 exists. But "a fixed-point count of the SAME additive
  Frobenius as (b)" is not on record. Deninger's orbits are a programme, and Z5's Lemma M-fake (after R1) marks the count as
  LOCATED. The memo's own Level 2 says (b) + (c) fail jointly. Label it "AVAILABLE as a number; as a fixed-point count of (b):
  MISSING".
- **Overstatement 2 (row (a)).** CC's RR for Spec ℤ̄ exists in their sense. Whether its sections admit the Frobenius-twisted linear
  algebra of step (e) is not shown. Label it "AVAILABLE, compatibility with (b)/(e) open".
- **Overstatement 3 (§0.5 / §4 wording).** "An input set that excludes every fake … characterises ζ" does not follow. Excluding the
  RECORDED fakes does not imply Theorem C's hypotheses. What follows is the narrower claim: the NATURAL excluding set (Euler product
  + Λ ≥ 0 + Γ-FE + pole budget) already characterises ζ by Theorem C / G3. The parenthesis says this; make the sentence say it.
- **Lemma 1.1 ✓,** given that the construction is uniform over 𝔉 (functorial in the explicit-formula data); say so.
- **"Beurling-blind" (§4)** is a reasonable located heuristic, by the DMV argument: an RH-proving construction using only multiplicative
  structure would apply to Beurling systems, which violate RH. It is correctly not labelled PROVED.
- **The falsifiable test (§5)** is well posed and is the right next step. Reproving Weil's bound in characteristic one for one
  small curve is the minimum.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

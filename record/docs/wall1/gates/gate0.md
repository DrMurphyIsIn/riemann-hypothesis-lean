# WALL-1 Gate 0 (lead), 2026-10-14

conjecture1_proved = False. All the work is AI work.
- Tracks A and B were each independently reviewed by session bb, and their corrections are applied.
- Track C was reviewed by bb: CONFIRMED.
- This verdict itself was reviewed by bb; its six fixes are applied.
- bb's reviews: [auditor's tree]/review_wall1_A/, review_wall1_B/, and review_search2_bridge/ (for R1).

## Verdict: WALL LOCATED (the hypothesis is PARTIAL-CONFIRMED). Not a GO towards RH.

**What the wall is.** RH splits as [density] + [amplification], and the wall is the second half: the step from density
zero to empty.
- **Density: PROVED.** N(σ,T) = o(T) for every σ > 1/2 (Carlson; Selberg N ≪ T^{1−(σ−1/2)/4} log T). It separates ζ
  from EP5, EPQ2 (Lee 2012 Thm 1.3, which names both forms) and DH (Kaczorowski–Kulas 2007, CITED-ABS, second-hand).
- **The ingredient is not "an Euler product" as such.** A SUFFICIENT ingredient set is (R), coefficients of
  1/F ≪ n^ε, together with (F), separated frequencies (Broucke 2024 Thm 1.3). Necessity is not shown.
  - An Euler product is sufficient for (R) but not necessary: ζ(s)(1+c·6^{-s}) with |c| < 1 is a counterexample. The fakes lack (R): σ* = 1.1339 for EP5 and 1.1204 for DH. The FF analogues lack (F),
  so kill test 2 is VACUOUS for this mechanism.
- **Density is robust, not exact.** DMV Beurling systems satisfy it and still violate the RH-analogue.
  - DMV exists only for θ > 1/2, and the violation is at its natural abscissa (1+θ)/2, not at 1/2.
  - Do not confuse DMV with Broucke Thm 6.3's system, which FAILS density and was wrongly conflated in WALL-2's
    PLAN.md (corrected; track H).
- **Amplification ≡ RH, given density.** This is Bagchi's proof structure.
  - Strong recurrence on K restates nonvanishing on the interior of K.
  - Amplification also holds for the fakes (strong universality), so it is the part that cannot tell ζ from the fakes.
  - Self-approximation is proved for d ≠ 0. Uniform self-approximation as d → 0 would imply strong recurrence; the
    converse is unproved (a GAP).

## Track outcomes
- **A (density): PARTIAL-CONFIRMED.**
  - Bohr–Landau is O(T) and ζ-blind; their proof introduced the μ-mollifier (KLN).
  - Lee 2018's (log T)^{-1/14} region is "unconditional per Lee", not established here.
- **B (amplification): NO.** Amplification ⇔ RH.
  - The "sharpest statement" (the base point lies in the support) is WITHDRAWN as tautological. "The base point
    carries the pole" is WRONG.
  - Test J is a numerical re-check of Lee's theorem. The model values are "unresolved, not material".
- **C (counts): CONFIRMED by bb with no discrepancies** ([auditor's tree]/review_wall1_C/: independent recount of 1000<t≤3000 and of a DH range, knife edges refined at 32 digits, 24 CSV spot-checks to 1.3e-12).
  - Labels: counts above t = 200 are "float argument principle, independently spot-checked", not certified.
    bb's independent counts match for t ≤ 1000.
  - Growth: consistent with linear growth N ~ cT (Lee 2012), with c ≈ 0.12 (EP5), 0.12 (EPQ2) and 0.02 (DH) at
    σ0 = 0.7; θ ≈ 1 at σ0 = 0.7/0.8.
  - At σ0 = 0.55/0.6, report "local density still rising", NOT an exponent. Refits remain 1.05–1.15 with large
    negative intercepts, and the ± understates the dependence on fit range.
  - EPQ2: its count at σ0 = 0.8 is dominated by its a(1) = 0 zeros with σ > 1.
  - **Knife edges, stated explicitly.** EP5 has a zero at 0.79977772 + 61.14026i, 2.2e-4 below 0.8, so it is not
    counted at σ0 = 0.8 (count 16 at σ0 = 0.7995). DH has a zero at 0.6000181 + 8116i, 1.8e-5 above 0.6, so it is
    counted at σ0 = 0.6. Every count quoted uses these exact cutoffs. Moving σ0 across a knife edge changes that count by
    exactly one: EP5 at 0.8 → 0.7995 goes 15 → 16 (t ≤ 200); DH at 0.6 → 0.6001 drops that zero.

## Paper v1.1 consequences (v1.2 candidates)
- **B12 and kill test 13.** Replace them with bb's review_wall1_A §5 text: specificity reaches the line only in
  measure, and kill test 13 needs "pointwise, not only in measure".
- **B1. Proposed v1.2 text:** "35 off-line zeros with 0.5001 < σ ≤ 1.2, 0 < t ≤ 200 (float argument principle,
  independently reproduced by two sessions); the paper's earlier 18 was incomplete."
  - Label: COMPUTED, cross-session. It is not Arb-certified unless track T's arb_fakes covers that box.
  - bb's checks: left edges 0.5001, 0.501, 0.51 and 0.55 all give 35; [1.2, 3.0] × (0, 200] is empty; the pole box
    has winding −1.
  - Caveats: the sliver (0.5, 0.5001] cannot be separated from on-line zeros by a contour. Emptiness of [1.2, 1.466]
    rests on the contour count, not on the |·| bound.
  - Independently confirmed by bb: 31/22/15 at σ0 = 0.6/0.7/0.8, 0 < t ≤ 200. At σ0 = 0.8 the count is 15, or 16
    at σ0 = 0.7995 (the knife edge).
  - A lower off-line zero exists at 0.932969697485 + 15.668249531278i, confirmed at 30 digits by bb.
- **bb's R2 (Gonek ⇔) and R3 (Bohr–Jessen needs only σ > 1/2).** Also the minor fixes: Λ ≤ 0.2 is Platt–Trudgian;
  Liu is an unrefereed preprint; Bagchi 1981 and Kaczorowski–Kulas are tagged FROM MEMORY / abstract-only.
(The obstruction paper does NOT use arb_dh winding. Its DH zero 0.8085+85.70i is a findroot value, and its
l.102 "arb-bracketed" refers to FF Toeplitz floors.)

## Other released artifacts that needed correction (corrected 2026-10-14)
- **Newman v1.0.0 and v1.1.0, and QRH-Liu v1.1.0.**
  - They stated "4 off-line DH zeros to height 300"; the true count is 5 (the missing zero is ρ = 0.8695305796 +
    240.4046723514i). Corrected (by the author, 2026-10-14). As checked on 2026-12-11, the published deposits and their git tags carry no off-line DH zero count.
  - They call the DH inventory "rigorous", but it rests on arb_dh.winding_number, which is UNSOUND
    (bb's review_telperion_winding). The committed counts survive a rigorous recheck.
  - [internal operating detail omitted from this copy]

## Next
WALL-2 (wall2/PLAN.md) attacks the located wall, frontally and from the flanks.

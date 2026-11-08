# REVIEW_KT_SQ1: bb's review of the draft kill test KT-SQ1 v1 (sq1/PLAN.md §3)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.** sq1/PLAN.md **1dad7f4f** (82 lines, read to EOF); sq1/RULES.md **22f84669** (read to EOF). Context: CORE v18.1
(the ESC-1 sentence; closure rule (i)–(v)), GATE_ESC1 Theorem A2, next1104/he Theorem T (bb PASS), REVIEW_NEXT1104_BATCH.

## Verdict: SOUND IN SHAPE; FIT AFTER FIVE CHANGES (K1–K5)

The targets (§0) are quoted correctly. The central question (§1) is the right first question. Items 0–3, 7 and 8 are fine. The
changes are to item 4 (the lead's question 1), early stop (a) (the lead's question 2), item 6's interaction with item 4, item
5's growth hypotheses, and the meaning of "sharpness".

## K1 (the lead's Q1): item 4 is not yet tight against KT1

The finite part of Weil's R already IS Euler-product data: Σ_p W_p is built from Λ(pᵏ) = log p. The cyclotomic configuration
reproduces it by construction (C₁·C_n = Λ(n)). So "finite part defined from Euler-product data, relation to R a theorem" is
cheap to meet, and the KT1 risk sits elsewhere: **at the archimedean place, in the normalisations, and in the sign.** By
GATE_ESC1 A2, any lattice with one positive square hosts an isometric g ↦ D_g iff RH. So a pairing whose archimedean part is
chosen so that the total equals R is posited, however canonical its finite part.

Proposed item 4:
> 4. (γ): **both** the finite part (from Euler-product data: local factors, ideals, lengths) **and** the archimedean part (a
> metric / Green's function fixed by the construction's geometry, e.g. admissibility, curvature or volume normalisation) are
> defined with **no parameter fitted to R or to zeros**. That covers normalising constants, window-dependent choices and
> renormalisations. The construction is ONE object, or a tower with a stated limit theorem; it is not a family chosen window
> by window (M1 §30(e); GATE_ESC1 A3). The relation to R is a THEOREM. Positivity transfers only from the construction to R,
> and the construction's sign is proved from its geometry (item 5), never imported from R. A pairing that equals R only after
> a choice made to fit R is posited (GATE_ESC1 A2, KT1).

For the tower track, add:
> Normalisation of the level-N Grams is by positive scalars and restriction to sublattices only. Subtracting divergent terms
> (renormalisation) is allowed only if the subtracted part is PROVED to lie in the span of the hyperbolic plane H (the pole /
> Hodge classes), since any other subtraction can destroy the sign the levels carry.

## K2 (the lead's Q2): early stop (a) needs bb's independent check, and a pre-registered "type"

**Yes.** A route-closing negative enters CORE as a theorem, like every gate closure. It must be bb-checked before it closes
anything. Three further conditions:

- **(a1) Pre-register the type now**, in the KT and before track growth reports. "Every square of the stated type" must name
  the hypotheses:
  - what "level n" is;
  - how the level-n degree-0 sections relate to the window or height they see (the n ↔ T(n) relation);
  - which RR shape (W3) is assumed.
  
  Otherwise the type can be fitted after the fact to make the threshold bite.
- **(a2) Scope.** (a) closes **the Theorem-T route** (sign from a θ-RR plus a short vector plus the product formula) for squares
  of that type. It does not close (α)(β)(γ) in general, nor other sign mechanisms (e.g. a direct Hodge index on a tower).
  Reword: "the Theorem-T route for squares of type S CLOSES".
- **(a3) Both halves must be theorems.** The tolerated growth ("the growth version holds iff r_n ≤ …") and the forced growth
  ("a type-S square for ζ has r_n ≥ …") must each be PROVED under type S. A heuristic from N(T) = (T/2π) log(T/2πe) is not
  enough: the n ↔ T(n) relation is the crux, and it is the construction's to define, not N(T)'s.

## K3: item 6 vs item 4, Weng clauses (iii)/(iv) for Euler-product-input constructions

Item 4 makes the pairing's finite part a function of Euler-product data. W and W_T have **no Euler product of their own**, so
literally such a construction is UNDEFINED on them. Under Amendment F6 ("undefined = fails"), CORE (iii) would then fail every
construction that meets item 4.
- **The fix.** The KT must say, per zoo object and **pre-registered**, which input the construction takes and where it is
  undefined.
- **Proposed reading.** A construction undefined on W because W lacks an Euler product is recorded as "out of scope at the
  Euler step". That is NOT an RH-type failure. In that case (iii) and (iv) are vacuous for it, and its calibration rests on
  (i), (ii) and (v), which must then be non-empty (CORE: an empty calibration set is never passed).
- **A subtlety for the habiro and tower tracks.** W's explicit formula does carry a prime comb, c(p^{2k}) = 2 log p from
  ζ(2s), plus kernel and correction terms (Hodge-engine S42: Q^W = Arch − Comb + Ker + Corr). A construction fed W's comb is
  therefore DEFINED on that part, and its behaviour on the Ker/Corr terms is a genuine test. Decide in advance which reading
  applies.

## K4: item 5's growth version must carry ALL of Theorem T's uniformities, not only the rank

In Theorem T's proof (he MEMO S4–S8), bounded rank is one of several uniformities. bb's reading of the contradiction: it needs

  (c n² − C_{r_n}) / r_n − log C₇(n) − max_{j≤J_n}(|a_j| + n|b_j|) → +∞,

which is r_n = o(n) together with the following, all to be stated as hypotheses of (W2′):

| hypothesis | what it controls |
|---|---|
| (i) C_{r_n} = (r_n/2) log r_n = o(n²) | implied by r_n = o(n) |
| (ii) sup/L² constant C₇(n): log C₇(n) = o(n²/r_n) | on a curve of finite genus C₇ is n-independent (S7); with growing rank or genus it need not be |
| (iii) evaluation coverage J_n | the number of horizontal curves needed so that every nonzero section survives on one of them; it grows with the maximal vanishing |
| (iv) uniform evaluation degrees | max_{j≤J_n} \|deg P_j*M\| and max_j [K_j:Q] bounded, i.e. infinitely many evaluation points of bounded height and degree |
| (v) anomaly τ_n ≥ −o(n²) | not −O(n); with growing rank the analytic-torsion term may grow |

Lemma 4.1's filtration route needs the jet count J_n, the Cauchy constants r^{−i} and the twists, all o(n²) in total.

## K5: what "sharpness" must mean in track growth

"Test sharpness with an explicit lattice family" checks that Lemma 6.1 (Banaszczyk) is tight. That does not show the
MECHANISM's threshold is sharp. Sharpness of the route needs an **abstract counter-model**: a θ-RR datum meeting every
hypothesis of (W2′) except the growth bound, at r_n ≍ n (or wherever the claimed threshold is), with (M, M) > 0. The record's
Lean `countermodel` (project_rr_square_lean: Hodge-violating without the degree bound) is the template. Without it, early stop
(a) shows only that one proof fails, not that the route closes.

## Smaller points

- Item 2: "met by two horizontal components" → "met by horizontal components whose local intersection carries log p
  (multiplicity times log p, PROVED)". That is what makes the Δ-row equal Λ(n).
- Item 6: also require the zoo cells to be pre-registered (prediction per object) before any construction is run on them.
- Governance: the KT number is the user's word after this review. The tracks' verdicts count only once the KT is in force (as
  §0 of the plan says).

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): KT-SQ1 v2 (PLAN.md e6f91237), diffed against PLAN_pre_v2.md (= 1dad7f4f)

K2 (early stop (a)), K3 (Weng pre-registration) and K5 (counter-model) are in, close to bb's wording ✓. Two fixes remain before
the KT goes to the user:

- **D1 (item 4, K1's subtraction clause).** The draft says "may subtract only what is PROVED to lie in the span of the
  **ample class H**". It should be the **hyperbolic plane H of Z5 Theorem M** (the two pole / Hodge classes; Q_pole = 2ab):
  allowed subtractions are terms vanishing on H's orthogonal complement, the degree-0 part where the sign lives. The
  one-dimensional ample class is narrower, and the letter H is used for two different objects (Theorem T §S9's ample class vs
  Z5's plane). Name the plane explicitly.
- **D2 (item 5, K4's rank condition; WRONG as written).** v2 states the rank condition as "r_n log r_n = o(n²)" and then says
  "not r_n = o(n) alone". The contradiction in Theorem T's S6–S8 needs

    (c n² − C_{r_n}) / r_n  ≫  n·B_n + A_n + log C₇(n),   with A_n := max_{j≤J_n} |deg P_j*ω-part| and B_n := max_{j≤J_n} |deg P_j*M|,

  i.e. **r_n·(n·B_n + A_n + log C₇(n)) + (r_n/2) log r_n = o(n²)**.
  - When the evaluation curves carry M with non-zero degree (B_n ≥ b > 0, the generic case), this **forces r_n = o(n)**.
  - "r_n log r_n = o(n²)" suffices only in the special case B_n = 0, A_n = O(1), C₇ bounded.
  - Replace item 5's rank clause by the displayed condition, with J_n, A_n, B_n, C₇(n) and τ_n ≥ −o(n²) as named hypotheses.
- **bb's own correction.** K4 said the contradiction "is r_n = o(n) together with …". That is right only when B_n is bounded
  away from 0; the displayed condition is the exact form. Track growth should be sent D2's form, not either earlier one.

**Verdict: FIT for the user's approval once D1 and D2 are applied** (a wording delta; bb will check it in one pass).

## Delta (2026-11-05): KT-SQ1 v2.1 (PLAN.md e22f72fb), diffed against PLAN_pre_v2_1.md (= e6f91237) ✓

- **D1 ✓.** Item 4: "subtract only terms PROVED to vanish on the orthogonal complement of the hyperbolic plane ℍ of Z5 Theorem
  M (the two pole classes)".
- **D2 ✓.** Item 5 has the exact condition r_n·(n·B_n + A_n + log C₇(n)) + (r_n/2) log r_n = o(n²), with A_n, B_n, C₇(n), J_n
  and τ_n ≥ −o(n²) named, plus the B_n remark (r_n = o(n) forced when B_n ≥ b > 0; not when B_n = 0).
- The diff is otherwise limited to the version, title and status lines.

**Verdict: KT-SQ1 v2.1 is FIT for the user's approval.** K1–K5 and D1–D2 are all applied. The KT number is the user's word.

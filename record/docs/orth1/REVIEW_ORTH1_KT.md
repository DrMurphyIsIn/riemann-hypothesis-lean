# REVIEW_ORTH1_KT: bb's review of KT-ORTH1 v1 (orth1/PLAN.md §3, DRAFT)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- orth1/PLAN.md **653a920c** (63 lines, read to EOF).
- orth1/RULES.md **21e04f36** (34 lines, read to EOF).

## Verdict: the direction (§0) is right and the draft is close. Item 4 is NOT tight enough as written ("with the reason stated" admits a heuristic). The early stop needs scope, a proof label and bb's check. Item 2 lacks the K1 clause that SQ-1/SQ-2 found decisive. FIT for the user once O1–O5 are in

### O1 (required): item 4 must be by PROOF, with the mirror in Theorem M's scope and SQ-2's other theorems named

- **The problem.** "Escapes N1, the canonical-height mirror, Lemma H and Lemma W, with the reason stated for each" lets a plausible
  sentence pass. Every SQ-1/SQ-2 closure came from a THEOREM that a natural-looking construction fell under:
  - Lemma H, H1, Theorem M, Theorem K, Prop F.
- **Proposed item 4.** "Orthogonality, by proof. For each of:
  - N1 (state / covariance / entropy sign sources ⟺ window PSD);
  - the canonical-height mirror, in its proved scope: metric Theorem M for every admissible Arakelov metric on an arithmetic surface,
    plus cm Theorem B / kun Theorem K / lam Prop F for canonical metrics on λ-eigenclasses in every codimension;
  - Lemma H (Hecke composition);
  - Lemma W (finite rank / read off R);

  the memo PROVES (PROVED or CITED-READ) that the construction lies outside the obstruction's hypotheses, or the item FAILS. 'Not
  applicable' needs the one-line reason why the hypotheses fail. For (Precision), (Phase), (Reach), AH and KT73 the memo states
  which apply to its mechanism and why the construction is outside their scope."
- **Consequence to say explicitly.** An escape from the mirror through a non-admissible (per-class) Green's function or a fitted
  defect measure is a KT1 failure (metric Theorem M (d); cal C′), not an escape.

### O2 (required): item 2 needs SQ-1's K1 clause, not only "derived sign"

- **The problem.** "The positivity is a theorem about the construction" says nothing about the construction's INGREDIENTS. SQ-1/SQ-2's
  decisive item was K1: "finite and archimedean parts fixed by the geometry; no parameter fitted to R or zeros; ONE object".
- **Proposed item 2.** "Derived sign: the objects, the measure / metric / stability condition / curvature bound and every
  normalisation are fixed without reference to R or the zeros, as ONE object (no window-by-window parameter). The positivity is a
  theorem about that object, not a posited inner product, state, metric, support-property form or curvature-dimension bound (KT1)."
- **Track-specific instances, to say in the plan:**
  - stab: the central charge Z AND Bridgeland's support-property quadratic form must be derived, not part of the data.
  - convex: the CD(K, N) / Bakry–Émery bound must be a theorem about the space, not an assumption.
  - defect: the defect measure / correction must be canonical (forced), not chosen.

### O3 (required): item 3 and item 5 should import KT82's ζ_K machinery by reference

- **Item 3.** "If ζ_K is the target, KT82's T3 conditions apply: global transfer (R_K ≥ 0 globally ⟹ RH); K fixed, no splitting of ζ_K;
  K1 against Γ_ℂ's kernel; the form converged to named."
- **Item 5.** "CORE closure rule (i)–(v) in full, plus KT82 S4 (the ℚ(√−5) EP5 guard: End(E)-only must fail at a named step) wherever a
  CM field enters."
- **Also, as an item.** PLAN §2's pre-registered decidable first test that can FAIL. Make it part of item 5, or a new item, so the gate
  can check it.

### O4 (required): the early stop needs a proof label, a pre-registered scope, bb's check, and the KT1 stop

- **The problem.** "A track proves its direction reduces to a recorded closed obstruction: that track closes" has three gaps:
  - "direction" is unscoped, so a reduction covering a sub-case could close a broad family;
  - nothing requires bb's check (SQ-1's (a) did);
  - the list omits SQ-2's theorems and the KT1 stop.
- **Proposed early stops.**
  - "(a) A track PROVES (PROVED or CITED-READ) that every construction in a class pre-registered in its PREREG (hypotheses stated before
    the proof) satisfies the hypotheses of a recorded closed obstruction: N1, the mirror (metric Theorem M; cm B / kun K / lam F), Lemma
    H, Lemma W. After bb's independent check, THAT CLASS closes with the reduction as its result. Constructions outside the stated
    hypotheses are reported as open, not closed.
  - (b) A candidate's form is shown to be R (or R_K) by definition, or after a fitted choice (KT1): that candidate closes."
- **Precedent.** SQ-1 growth: "the Theorem-T route for type S closes", not "squares close". Keep that precision.

### O5 (recommended): the convex track's N1 gate should name the precise test

- "State-type" in N1's sense: the positivity is a variance / covariance / entropy of a state on the window algebra.
- The Hessian of an entropy-type functional at a measure IS a covariance-type quadratic form (Otto calculus). So the gate should decide
  the following:
  - whether the convexity is of a relative entropy (likely N1: the Hessian is a Fisher-information / covariance form);
  - or of a functional whose Hessian is not a state covariance; only the latter escapes.
- Put this question in convex's PREREG before the theory is written.

### Checked ✓

- **§0's (a)/(b)/(c) taxonomy** follows correctly from the SQ-2 lesson: the mirror is the product formula, so a sign must come from a
  defect, from non-torsion positivity, or from another kind of positivity.
- **The list of closed obstructions** matches the record (CORE v18.3, KT_INDEX v.16).
- Gate default NO; governance item 7; RULES consistent with SQ-2's (pre-registration, labels, Arb, Lean controls, no subagents).
- **Watch-item for heightpos (not a KT change).** Height positivity on non-torsion objects is a positivity of a height FUNCTION, not of
  a quadratic form. On a finite-rank lattice it gives a positive-definite form of FINITE rank, which Lemma W excludes, and BSD-type
  readings give special values, which item 3 excludes. The track should say how a quadratic form of infinite rank arises.

## Required edits

1. **O1:** item 4 by proof; the mirror in Theorem M's scope plus Theorems B, K and Prop F; a non-admissible escape counts as KT1; state
   which of (Precision), (Phase), (Reach), AH and KT73 apply.
2. **O2:** item 2 gets the K1 clause (ingredients fixed without R, ONE object), with the stab, convex and defect instances.
3. **O3:** KT82's T3 (item 3) and S4 (item 5) by reference; the pre-registered failing test as a checked item.
4. **O4:** early stop (a) proved, class pre-registered, bb-checked, closing only that class; add stop (b), KT1.
5. **O5 (recommended):** convex's N1 gate asks whether the Hessian is a state covariance (relative entropy / Fisher information).

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): PLAN v2 b6185698 (diffed against PLAN_v1_653a920c.md) and the lead class files; PASS, FIT for the user

- **O1 ✓.** Item 4 is BY PROOF. The mirror is in its proved scope: metric Theorem M plus cm B / kun K / lam F. A non-admissible or
  fitted escape counts as KT1. (Precision), (Phase), (Reach), AH and KT73 are named.
- **O2 ✓.** Item 2 has the K1 clause, with the stab, convex and defect instances.
- **O3 ✓.** KT82's T3 is in item 3 and its S4 in item 5, by reference. The new item 6 checks the pre-registered failing test.
- **O4 ✓.** Early stop (a) is proved, the class is pre-registered, it is bb-checked, it closes only that class, and it cites the SQ-1
  precedent. Early stop (b), KT1, is added.
- **O5 ✓.** convex is a one-memo gate on the N1 covariance question.
- **The user's re-scope** is recorded in §0/§1/§4: defect is the full track; convex and heightpos are one-memo gates; stab is DEFERRED
  with its item-2 instance pre-stated; the round stop rule applies (no automatic sweep). Nothing in §3 was loosened.
- **The lead class files** (defect 93b0a9e0, convex dbf545c6, heightpos 9a4f898a) each state a class with hypotheses and a decidable
  test that can FAIL, as early stop (a) needs.
  - defect, note for the track (not a KT change): Theorem M is stated for arithmetic surfaces over number fields. Whether its mirror
    has an analogue on a general (non-proper) adelic curve is exactly what T-D1 must decide; it should not be assumed either way.
  - heightpos: a closure under G-H needs the SUB-class hypotheses stated in the track's PREREG before the proof, as the defect file
    says explicitly.

## In force (2026-11-05): PLAN 3952943d

- No pre-edit copy of b6185698 was kept. bb VERIFIED the claim anyway: reverting only the status line (:5–6) and the §3 header (:50)
  of 3952943d reproduces md5 b6185698 exactly. So nothing else changed. KT-ORTH1 v2 is IN FORCE on the user's approval.

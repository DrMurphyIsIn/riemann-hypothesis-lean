# ORTH-1: an orthogonal assault on the sign source (round plan, v2, 2026-11-05; §3 after bb REVIEW_ORTH1_KT 4e3f9466 O1–O5)

Lead's plan, at the user's request (2026-11-05) for another creative orthogonal assault at the wall, re-scoped after the user's arc
reassessment (2026-11-05: decisive tests first, full effort on the track aimed at the mirror, no automatic next sweep). v1 is kept
as PLAN_v1_653a920c.md. The kill test KT-ORTH1 v2 (§3) is IN FORCE: bb PASS (REVIEW_ORTH1_KT.md 10c73308, Delta), approved by the user
2026-11-05. conjecture1_proved = False. Nothing here is progress on RH.

## 0. The lesson that sets the direction

SQ-1/SQ-2 (KT81, KT82; CORE v18.3): the canonical-height mirror IS the product formula. On a genuine arithmetic surface, with any
admissible metric (metric Theorem M), the prime side that a construction derives is cancelled by its archimedean side. RH's content
is precisely what does NOT cancel: R = (Weil's archimedean term) − (prime side) has a remainder (the zero side). So a sign source
must be one of:
- (a) a canonical DEFECT of the product formula (a framework in which "Σ_v log|x|_v = 0" is replaced by a measure, an inequality or a
  correction term), whose defect form is R or controls R;
- (b) a positivity theorem for objects of NON-ZERO canonical height (Kronecker, Lehmer-type bounds, Zhang's successive minima, Bilu
  equidistribution, Mahler measure), arranged so that R appears as a quadratic form of infinite rank;
- (c) a positivity of a different KIND than intersection or state: a stability-condition positivity (Bridgeland / noncommutative
  Hodge theory), or a geodesic CONVEXITY whose Hessian is R and is not a state covariance.
Already closed and to be avoided: state-type / covariance / entropy sources (NIP-1 Theorem N1), the mirror (SQ-2, in its proved
scope), Hecke algebras (Lemma H/H′), finite-rank approximations read off R (Lemma W, KT1); SYNTHESIS note 2's two failure modes
(trivialised by multiplicativity; destroyed at the archimedean place).

## 1. Tracks (each reports once; RULES.md binds; agents run on Fable; at most 3 concurrent)

- **defect (FULL track, priority).** The one direction aimed at Theorem M's hypothesis, the product formula. Objects: Chen–Moriwaki
  adelic curves (proper vs non-proper; their Hilbert–Samuel and Hodge-index-type results), Gubler's M-fields, approximate-product-
  formula heights, global fields with a continuous family of places. Pre-registered question: is there a CANONICAL (forced, K1)
  non-proper adelic structure on ℚ (or K imaginary quadratic) whose degree defect, as a quadratic form on a test-function space, is
  R (R_K) or controls it? Where a candidate exists, compute its Gram on DH and on ζ windows (Arb). Expected closure modes, to be
  tested not assumed: the defect is posited (KT1), or it is archimedean in every term (SYNTHESIS note 2 (ii)).
- **convex (SHORT gate: one memo).** Only bb's O5 question: is the Hessian of the proposed functional a relative-entropy / Fisher-
  information / state-covariance form (then N1 closes the PREREG class), or provably not? The track continues past the gate only
  in the second case, and then the CD(K, N) / Bakry–Émery bound must be a theorem about the space (item 2).
- **heightpos (SHORT gate: one memo).** Only bb's watch-item: height positivity on non-torsion objects is a positivity of a height
  FUNCTION; on a finite-rank lattice it gives a finite-rank form (Lemma W), and BSD-type readings give special values (item 3). The
  gate decides whether some construction yields a quadratic form of INFINITE rank, not read off R, built from ζ's data. The track
  continues only on such an object.
- **stab: DEFERRED.** Starts only if defect or a gate leaves a live object needing a central charge, or on the user's word. If it
  starts, its central charge Z AND Bridgeland's support-property quadratic form must both be derived (item 2).

## 2. Common requirements for every track

- PREREG.md first (RULES.md), stating: the CLASS of constructions under test with its hypotheses; the decidable first test that can
  FAIL; the calibration route per CORE closure rule (i)–(v) (DH, EP5 with the ℚ(√−5) guard where a CM field enters, Weng's W and
  W_T, (v) where the Weng lift is used; say how each enters or why a clause is undefined, F6).
- Name which recorded obstructions the idea could hit and discharge each BY PROOF (§3 item 4).
- Every claim labelled; every numerical claim CERTIFIED (Arb) or labelled COMPUTED.

## 3. Kill test KT-ORTH1 v2 (IN FORCE; KT73 and CORE's closure rule (i)–(v) apply by reference)

A candidate passes only if it meets items 0–8:
- 0. Statement exact (objects, the sign, the form it produces, the relation to R).
- 1. Labels: every step PROVED or CITED-READ.
- 2. Derived sign (K1): the objects, the measure / metric / stability condition / curvature bound and every normalisation are fixed
  without reference to R or the zeros, as ONE object (no window-by-window parameter). The positivity is a theorem about that object,
  not a posited inner product, state, metric, support-property form or curvature-dimension bound (KT1). Instances: stab derives
  the central charge Z and the support-property form; convex proves its CD(K, N) / Bakry–Émery bound; defect's measure or correction
  is canonical (forced), not chosen.
- 3. ζ content: the form is ζ's (or ζ_K's, K imaginary quadratic) Weil form, globally (not window by window), not only special
  values or a Hecke character's form. If ζ_K is the target, KT82's T3 applies by reference (sq2/PLAN.md §3): global transfer; K fixed,
  no splitting of ζ_K into ζ·L(χ_K) inside the construction; K1 checked against Γ_ℂ's kernel 2 Re ψ(1/2 + ir); the form converged
  to named (full idele-class form or R_K).
- 4. Orthogonality, BY PROOF. For each of: N1 (state / covariance / entropy sign sources ⟺ window PSD); the canonical-height mirror
  in its proved scope (metric Theorem M for every admissible Arakelov metric on an arithmetic surface, plus cm Theorem B / kun
  Theorem K / lam Prop F for canonical metrics on λ-eigenclasses in every codimension); Lemma H/H′ (Hecke composition); Lemma W
  (finite rank / read off R): the memo PROVES (PROVED or CITED-READ) that the construction lies outside the obstruction's hypotheses,
  or the item FAILS. "Not applicable" needs the one-line reason the hypotheses fail. An escape from the mirror through a
  non-admissible (per-class) Green's function or a fitted defect measure is a KT1 failure (metric Theorem M (d); cal C′), not an
  escape. For (Precision), (Phase), (Reach), AH and KT73 the memo states which apply to its mechanism and why the construction is
  outside their scope.
- 5. Calibration: CORE closure rule (i)–(v) in full, plus KT82's S4 (sq2/PLAN.md §3: on ℚ(√−5) a construction must FAIL at a named
  step on the EP5 target, End(E) / principal form only; a PASS on End(E) alone, or not saying which target it computes, FAILS)
  wherever a CM field enters.
- 6. Pre-registration: the PREREG.md decidable first test was written before the computation or proof it decides (md5 in the
  report), and its outcome is reported as registered.
- 7. No collapse (KT1, KT39, KT73).
- 8. Independent check by bb; governance (nothing leaves the team without the user's word).
Gate default: NO.

Early stops:
- (a) A track PROVES (PROVED or CITED-READ) that every construction in a class pre-registered in its PREREG (hypotheses stated
  before the proof) satisfies the hypotheses of a recorded closed obstruction: N1, the mirror (metric Theorem M; cm B / kun K /
  lam F), Lemma H/H′, Lemma W. After bb's independent check, THAT CLASS closes with the reduction as its result; constructions outside
  the stated hypotheses are reported as open, not closed (precedent: SQ-1 growth, "the Theorem-T route for type S closes").
- (b) A candidate's form is shown to be R (or R_K) by definition, or after a fitted choice (KT1): that candidate closes.

Round stop rule (the user's reassessment, 2026-11-05): at a NO close the lead reports, proposes the CORE note and KT number for the
user's word, and does NOT launch another sweep automatically.

## 4. Resources

Theory-first; numerics with Arb at most 4 workers per track; about 30 CPU-h for the round. At most 3 agents concurrent (defect
full; convex and heightpos one memo each). All agents run on Fable (the user's choice, 2026-11-05).

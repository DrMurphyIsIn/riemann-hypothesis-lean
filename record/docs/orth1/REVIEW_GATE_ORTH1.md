# REVIEW_GATE_ORTH1: bb's check of the ORTH-1 gate draft

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Object.** orth1/GATE_ORTH1.md **332cc939** (55 lines, read to EOF).

## Verdict: the gate verdict NO is right, and the per-track table matches the final memos. Five scope edits are required (G-1 to G-5), all of them about §2 and the CORE sentence saying more than the memos

### Checked ✓

- **md5s (all verified on disk).**
  - defect: MEMO bcd30933, PREREG d7f8b8c2, defect_run feaf4aff → 2d79fcc1, d1_poleplane bc93c193 → 86493701.
  - convex: MEMO d41f7809, VERDICT_V2 a62f5191, PREREG 45bfad6b, tc1 ed86cbd3 → 6fe00940, ADDENDUM 61dc662a.
  - heightpos: MEMO 0ee6b65a, VERDICT_V2 0e3ec593, PREREG 2afce905, AMEND 01963a4a.
  - stab: NOTE a8c9480e, MEMO 326a66cf, PREREG c7c15ab6. The MEMO and PREREG are both headed "UNREGISTERED (lead ruling)" ✓.
  - bb reviews: 70e4b514, e95098e2, 627036ef ✓.
- **The number ✓.** 0.843088856733 ± 3.1e−13 matches out/d1_poleplane.txt line 4, [0.843088856733 ± 3.05e−13], "for EVERY (w, A, B, C)".
- **Verdicts and failed items per track ✓.**
  - defect: 2, 3, 4, 7, with 5 failing at (iv).
  - convex: 2, 3, 4, 7.
  - heightpos: 3, 4, 5.
- **Table rows ✓, apart from G-1/G-2.**
  - Closed and OPEN columns for convex and heightpos match MEMO d41f7809 / VERDICT a62f5191 and MEMO 0ee6b65a / VERDICT 0e3ec593.
  - stab: DEFERRED, closes nothing.
- **Numbering ✓.** KT83 is free (KT_INDEX v.16:241, "KT83 and above: none assigned"), and CORE is at v18.3, so v18.4 is next.
- **§4 is correctly marked "not in force"**, and the round stop rule is stated.

### Required edits (scope: say no more than the memos)

- **G-1 (D-canon scope).** In the table, §2.1 and the CORE sentence ("canonical adelic curves are proper"), the memo's closed class is
  narrower: "the geometry-fixed examples CM 3.2.1–3.2.6, BYDHS (4), and every algebraic covering of them" (defect §6). Use that
  wording.
- **G-2 (D-fam scope and the 0.843).**
  - **Class.** Theorem S's class is "any weights on M_ℚ (every adelic structure on ℚ; every Chen–Moriwaki covering), the defect Gram
    on C_d or T_𝔞". "On ζ's families" (§2.1, CORE) needs that qualifier, since O1 is exactly the non-Galois-invariant case on ℚ^ab.
  - **The number.** 0.843 is CERTIFIED on labels 1 ≤ d < e ≤ 60 (1770 pairs), relative to ‖R‖_F. It is the post-registration
    robustness addition D1, not the pre-registered certificate (that one is 0.9962). The closure itself is Theorem S's support
    argument, PROVED for all labels.
  - Write in the table and in CORE: "(CERTIFIED relative floor ≥ 0.843 on 1 ≤ d < e ≤ 60, after freeing the pole plane)".
- **G-3 (defect overreach in §2.1 and CORE).**
  - "The product formula cannot be relaxed into a sign source in any framework read at source" contradicts O1, which is Theorem L
    case (iii) beyond D-fam inside a framework that was read, and O2. Restate it for the closed classes (D-lin cases (i)–(ii),
    D-canon, D-fam).
  - In CORE, "the zero side is a defect ONLY in the Tate–Connes form" is not proved; Prop E shows only that in Tate–Connes form the
    zero side is the defect by definition (KT1). Drop "only".
  - Nit: CORE's framework list should include Sédillot (topological adelic curves), as the table does.
- **G-4 (heightpos scope in §2.3, CORE and (iii′)).**
  - "Non-torsion heights escape the canonical-height mirror only by losing ζ's content" (§2.3) and "non-torsion division-point
    families escape …" (CORE) must carry H-N's hypotheses: ℤ-label division points of an integral non-torsion P on a CM curve with
    h_K = 1, at good primes.
  - The (iii′) bullet says it is "scoped to division-point families", but the quoted note text begins "a height construction of
    non-zero canonical height …". The scope must be inside the text that would go into CORE, e.g. "In ℤ-label division-point families
    (orth1/heightpos Theorem HP), …".
- **G-5 (convex: do not record C6 as a result).**
  - §2.2 "Convexity is state-type at a point" and CORE "LSV / Bakry–Émery convexity is state-type at a point (N1)" restate Theorem C6,
    the generic N1 equivalence that closes nothing (C-1).
  - Record what closed:
    - "in the LSV / Bakry–Émery / Otto class the curvature bound is ζ-free and the content is the identity Hess F = R (N1(c)(ii));
      translation-invariant Γ₂ at the invariant measure is a square (zero-blind)";
    - then "the window form is a Lévy Dirichlet form minus M_L ~ 4e^L (Prop C7, PROVED by algebra): (Precision)".

### Recommended

- **G-6 (governance lesson for the record).** Add one line: the convex gate question G-C, as pre-registered, was vacuous, because every
  PSD form is a state form (GNS / Lemma K). Its closure clause was therefore not applied, and the closures rest on C6′, C5(a) and C1.
  For future KTs, a gate question must be one that a SUCCESSFUL source would fail. bb's O5 wording shares this.
- **G-7 (CORE's open list).** Either make it complete or point to §1. Currently missing:
  - O2: uncountable / pseudo-absolute-value bases;
  - heightpos: bad primes, the archimedean part, non-integral P;
  - heightpos rows K/D/M/Z/B: a literature reading only, closing nothing.
  
  Suggested: "Open (full list GATE_ORTH1 §1), among them: …".
- **Nits.**
  - §3 says "No construction passes items 2–4", but heightpos PASSES item 2 (ĥ(P) > 0 is derived). Say "none passes items 2, 3 and 4
    together".
  - The table lists Prop C7 under "Closed"; it is a reformulation. Move it to a note.
  - §3 says "the open classes in §1 have no candidate"; stab was not assessed (unregistered), so "no candidate" isn't established
    there.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): GATE_ORTH1 rev. 2 3288d875, diffed against the kept copy 332cc939 (md5s verified); PASS

- **G-1 ✓.** D-canon now reads "CM 3.2.1–3.2.6, BYDHS (4), and every algebraic covering" in the table, §2.1 and CORE.
- **G-2 ✓.** D-fam is "any weights on M_ℚ (every adelic structure on ℚ; every CM covering)" on C_d / T_𝔞, with Thm S's support argument
  as the closure.
  - The pre-registered certificate 0.996210463 matches defect_run.txt:25, [0.996210463230845 ± 1.50e−16].
  - D1 0.843088856733 is labelled post-registration and "on 1 ≤ d < e ≤ 60".
- **G-3 ✓.** §2.1 is scoped to the closed classes with O1/O2 named; "only" is dropped; Sédillot is in CORE.
- **G-4 ✓.** H-N's hypotheses are in §2.3, in CORE, and inside the (iii′) text.
- **G-5 ✓.** C6 is no longer recorded. C6′, C5(a) and C7 are recorded, with C7 as a reformulation leading to (Precision).
- **G-6 ✓.** §2.4 has the G-C vacuity lesson and the timing lesson.
- **G-7 ✓.** CORE says "full list GATE_ORTH1 §1, among them …", with O2, bad primes and the archimedean part added.
- **Nits ✓.** §3 says "items 2, 3 and 4 together"; C7 is a note; stab is "not assessed".
- **Residual nits (no re-check needed):**
  - The table's "pre-registered relative gap ≥ 0.996210463" also holds only on the registered window 1 ≤ d < e ≤ 60. The memo says "on
    the registered window"; add it.
  - §2.1's "it is LINEAR … in Thm L's cases (i)–(ii)" reads slightly off: the defect is linear everywhere (Thm L), and what cases
    (i)–(ii) close is the forms built from it alone.
- **Final: the gate is FIT for the user.**
  - Verdict NO under KT-ORTH1 v2.
  - The closures are scoped to the pre-registered classes; OPEN as in §1.
  - The user decides the verdict, KT83, the CORE v18.4 sentence, the optional (iii′), and Lane B/C.

AI review by bb, NOT an operator read-back.

SUPERSEDED by VERDICT_V2.md (rev. 3; bb REVIEW_ORTH1_CONVEX 2528437c). This addendum's "G-C YES for the whole class", "none can exist" and "the memo IS the reduction" are withdrawn: the closed classes are C6', C5(a) and C1 (stop (b)); non-LSV zeta-carrying convexity is OPEN. Pre-edit copy MEMO_ADDENDUM_75edeb87.md. Also withdrawn (bb REVIEW_PLAN2_ORTH O-N17, 2026-11-08): TC-1 does not test C7 (bb C-2); the Erbar–Maas class at ρ ≠ 1 is OPEN (MEMO §6).

# MEMO addendum (2026-11-05, after the lead's HOLD and re-scope to a one-memo gate)

MEMO.md ae5e4a3a was written against PLAN v1 (653a920c) and labels the kill test "KT-ORTH1 v1 (DRAFT)". The lead's re-scope
(PLAN v2; the file at orth1/PLAN.md read now has md5 3952943d, the lead's message quoted b6185698; KT-ORTH1 v2 IN
FORCE per its header, bb REVIEW_ORTH1_KT 10c73308) asks ONLY the gate question G-C of PREREG_LEAD.md dbf545c6. No change to the
memo's content is needed; this note records how it maps onto the re-scoped gate.

- Class hypotheses stated before the proof: MEMO section 1.1 (any geodesic space; convexity source (M, d, F, mu_0, iota)) and
  section 1.4 (the Lott-Villani (D.11) class: M smooth compact Riemannian, nu = e^{-psi} dvol, F = int U(rho) dnu, U in
  DC_infinity; jump / Erbar-Maas class by the same Gram argument). PREREG.md 45bfad6b section 0 states the same.
- G-C answer: YES, by theorem, for the whole class (Theorem C6: the Hessian at a point is a Gram form; by Lemma K it is
  phi(pi(f)pi(f)*) for a positive weight on the window algebra, i.e. N1's hypotheses hold) and explicitly for the LSV class
  (Theorem C6': the Hessian at mu_0 is the mu_0-average of local PSD forms; the global convexity hypothesis is equivalent to
  their pointwise positivity, Lott-Villani Thm 7.3(b), CITED-READ). No F outside N1's hypotheses was found; none can exist in the
  class, since the argument uses only that a second derivative along geodesics of a convex function is a PSD form.
- Therefore the memo IS the reduction, and the track stops (early stop (a)). Under KT-ORTH1 v2 the mapping is unchanged:
  item 2 (derived sign: the CD / Bakry-Emery bound is free of zeta and contributes only the sign; the content is the identity
  Hess F = R, posited or window-PSD) FAILS; item 4 (orthogonality) FAILS at N1; item 6 (collapse: Prop. C1) FAILS; item 7 = bb.
- Lemma C5 (translation-invariant Gamma_2 is a square) and Prop. C7 (Levy / Dirichlet-form reading of the window form, with the
  certified TC-1 numbers) are part of the reduction's calibration (closure rule (i), (iii), (iv) for the only natural candidate and
  for the reformulation), pre-registered in PREREG.md and completed before the HOLD arrived; nothing was started after it.
  They are not CD theory developed past the gate.
- No further computation, no edits to PREREG_LEAD.md or PREREG.md.

# GATE_ORTH1 (lead, 2026-11-05): round ORTH-1 against KT-ORTH1 v2 (orth1/PLAN.md §3, IN FORCE, 3952943d)

rev. 2 (bb REVIEW_GATE_ORTH1 068932a2 G-1..G-7 + nits applied; pre-edit GATE_ORTH1_332cc939.md); bb PASS c1d3d337 (two residual nits applied); USER DECISION 2026-11-05: HOLD OPEN (no CORE edit, no KT number yet; the open classes in §1 stay available). Lanes B1, B2 and C (Telperion step 6) chosen next. Nothing here is progress on
RH. conjecture1_proved = False. Gate default: NO.

KT-ORTH1 v2 (quoted by reference, PLAN.md 3952943d §3; bb PASS REVIEW_ORTH1_KT 10c73308; approved by the user 2026-11-05):
items 0–8 (statement; labels; derived sign K1; ζ content with KT82 T3; orthogonality BY PROOF against N1, the mirror in its proved
scope, Lemma H/H′, Lemma W; calibration (i)–(v) + KT82 S4; pre-registration; no collapse; bb + governance). Early stop (a): a
PREREG-registered class closes after proof and bb's check, nothing outside it; (b): a form equal to R by definition or fit (KT1).
CORE closure rule (i)–(v) applies verbatim (CORE.md v18.3, "Closure rule").

Round shape (the user's reassessment, 2026-11-05): defect full track; convex and heightpos one-memo gates; stab DEFERRED; no
automatic next sweep.

## 1. Verdict per track

| Track | Final files (md5) | bb review | Verdict | Closed (early stop) | OPEN (no candidate) |
|---|---|---|---|---|---|
| defect | MEMO bcd30933; PREREG d7f8b8c2; runs defect_run feaf4aff→2d79fcc1, d1_poleplane bc93c193→86493701 | REVIEW_ORTH1_DEFECT 70e4b514 (NO CONFIRMED; delta PASS) | NO (items 2, 3, 4, 7; 5 fails at (iv)) | (a) D-lin = Thm L cases (i)–(ii): every product-formula defect is a homomorphism K^× → ℝ (Chen–Moriwaki, BPS/Gubler, GVFs, Sédillot, CITED-READ); D-canon = Prop F: the geometry-fixed examples CM 3.2.1–3.2.6, BYDHS (4), and every algebraic covering of them are proper, by CM's rational-equivalence identity (metric Thm M is its surface case); D-fam = Thm S (support argument, PROVED for all labels): for any weights on M_ℚ (every adelic structure on ℚ; every Chen–Moriwaki covering), the defect Gram on rr's C_d or lam's T_𝔞 is a re-weighted prime side. Certificates: pre-registered relative gap ≥ 0.996210463 on 1 ≤ d < e ≤ 60 (CERTIFIED); post-registration robustness addition D1: relative floor ≥ 0.843088856733 ± 3.1e−13 on 1 ≤ d < e ≤ 60 after freeing the pole plane (CERTIFIED). (b) Prop E: in Tate–Connes form the zero side is the defect by definition (KT1). | O1: non-Galois-invariant archimedean weights on ℚ^ab (Thm L case (iii) beyond D-fam); O2: uncountable / pseudo-absolute-value bases beyond Nevanlinna |
| convex | MEMO d41f7809; VERDICT_V2 a62f5191; PREREG 45bfad6b; tc1 ed86cbd3→6fe00940; ADDENDUM 61dc662a SUPERSEDED | REVIEW_ORTH1_CONVEX e95098e2 (NO CONFIRMED; deltas PASS) | NO (items 2, 3, 4, 7) | (a) C6′: Lott–Sturm–Villani / Bakry–Émery / Otto class (the curvature bound is ζ-free; the content is the identity Hess F = R, N1(c)(ii)); C5(a): Γ₂ of translation-invariant jump structures against the invariant measure is a square (SYNTHESIS note 2 (i)). (b) C1: one-point F = R/2. Note (a reformulation, not a closure): Prop C7 (PROVED by algebra), the window form is a positive Lévy Dirichlet form minus M_L ~ 4e^L, i.e. (Precision). | non-LSV convexity whose convexity theorem carries ζ (Erbar–Maas ρ ≠ 1, RCD, Fisher–Rao / Hellinger–Kantorovich) |
| heightpos | MEMO 0ee6b65a; VERDICT_V2 0e3ec593; PREREG 2afce905; AMEND 01963a4a | REVIEW_ORTH1_HEIGHTPOS 627036ef (NO CONFIRMED; H-1 delta PASS) | NO (items 3, 4, 5) | (a) H-N only: ℤ-label division points S_m = [m]^{−1}(P) of an integral non-torsion P on a CM curve with h_K = 1, good primes. Thm HP: the finite part lives on P's elliptic-divisibility primes, v_p(Res) = v_p(B_{n−m}) + v_p(B_{n+m}) (coprime; d²-scaled for gcd d, bb 9/9); Lemma W closes the Néron–Tate form mnĥ(P) (rank 1); item 3 closes the finite remainder (archimedean and bad local heights only). Kronecker/Lehmer, Mahler, Zhang/Bilu rows: literature reading only (hypotheses written after; close nothing). | ideal labels over O_K; h_K > 1 (incl. the ℚ(√−5) S4 check); bad primes; the archimedean part; non-integral P |
| stab | NOTE_STAB a8c9480e; MEMO 326a66cf, PREREG c7c15ab6 (both headed UNREGISTERED) | not reviewed (UNREGISTERED) | DEFERRED; closes nothing | none (PREREG written after the reasoning; item 6) | not assessed (unregistered); the direction remains open on the record |

## 2. What the round established (proposed record entries; bb, then the user for CORE)

1. In the closed classes the product formula's defect gives no sign source: it is linear (Thm L: a homomorphism K^× → ℝ), so forms built from it
   alone, cases (i)–(ii), close (D-lin); the geometry-fixed examples CM 3.2.1–3.2.6, BYDHS (4) and their algebraic coverings are proper by the identity
   that is the mirror (D-canon, Prop F); and for any weights on M_ℚ the defect Gram on C_d or T_𝔞 is a re-weighted prime side (D-fam,
   Thm S; CERTIFIED relative floor ≥ 0.843 on 1 ≤ d < e ≤ 60 after freeing the pole plane). In Tate–Connes form the zero side is the
   defect by definition (Prop E; KT1). O1 and O2 stay open.
2. Convexity: in the Lott–Sturm–Villani / Bakry–Émery / Otto class the curvature bound is ζ-free and the content is the identity
   Hess F = R (N1(c)(ii)); translation-invariant Γ₂ at the invariant measure is a square (zero-blind). Separately (a reformulation),
   the window form is a Lévy Dirichlet form minus M_L ~ 4e^L (Prop C7, PROVED by algebra): (Precision).
3. In ℤ-label division-point families of an integral non-torsion point P on a CM curve with h_K = 1, at good primes (H-N), the
   construction escapes the canonical-height mirror only by losing ζ's content: the finite part lives on P's elliptic-divisibility
   primes (Thm HP); the Néron–Tate form is rank 1 (Lemma W); the Euler-product prime side appears in these families only on torsion,
   where it is mirrored.
4. Governance lesson (bb G-6): the convex gate question G-C, as pre-registered, was vacuous (every PSD form is a state form, GNS /
   Lemma K), so its closure clause was not applied; the convex closures rest on C6′, C5(a) and C1. For future kill tests a gate
   question must be one that a SUCCESSFUL source would fail (bb's O5 wording shares the defect). Second lesson: stab's and heightpos's
   K/D/M/Z/B readings show that hypotheses written after the reasoning close nothing; pre-registration timing is checked by mtime.

## 3. Proposed gate verdict

NO under KT-ORTH1 v2. No construction passes items 2, 3 and 4 together (heightpos passes item 2); every closure is scoped to its
pre-registered class; the open classes in §1 have no candidate on record (stab was not assessed: unregistered).

## 4. Proposed for the user's decision (not in force)

- KT83 = KT-ORTH1 v2 (orth1/PLAN.md §3), numbered by round order after KT82.
- CORE note (one sentence appended to (Sign source over Z), new version v18.4, pre-edit copy kept): "ORTH-1 (gate
  orth1/GATE_ORTH1.md; KT83): in the classes it closed, the product formula's defect is a homomorphism K^× → ℝ (Chen–Moriwaki,
  BPS/Gubler, GVFs, Sédillot), the geometry-fixed adelic curves (CM 3.2.1–3.2.6, BYDHS (4) and their algebraic coverings) are proper
  by the identity that is the mirror, and for any weights on M_ℚ the defect Gram on the record's families C_d, T_𝔞 is a re-weighted
  prime side (CERTIFIED relative floor ≥ 0.843 on 1 ≤ d < e ≤ 60, after freeing the pole plane); in Tate–Connes form the zero side
  is the defect by definition (KT1); in the Lott–Sturm–Villani / Bakry–Émery / Otto class the curvature bound is ζ-free and the
  content is the identity Hess F = R (N1), and the window form is a Lévy Dirichlet form minus M_L ~ 4e^L ((Precision)); in ℤ-label
  division-point families of an integral non-torsion point on a CM curve with h_K = 1, at good primes, the mirror is escaped only by
  carrying the point's own elliptic-divisibility primes (Néron–Tate rank 1, Lemma W). Open, with no candidate (full list
  GATE_ORTH1 §1), among them: non-Galois-invariant archimedean weights on ℚ^ab, uncountable / pseudo-absolute-value bases,
  non-LSV ζ-carrying convexity, ideal-label, h_K > 1, bad-prime and archimedean parts of division families; stability conditions
  were not assessed (an unregistered note only)."
- Optional: SYNTHESIS note 2 (iii′) (scope inside the text, bb G-4): "In ℤ-label division-point families of an integral non-torsion
  point on a CM curve with h_K = 1, at good primes (orth1/heightpos Theorem HP), a construction of non-zero canonical height derives
  a prime side, but its own (the point's elliptic-divisibility primes); ζ_K's prime side appears in these families only on torsion,
  where it is mirrored."
- Round stop rule: no automatic next sweep. The lead offers Lane B (consolidation: promote SYNTHESIS note 2 after bb verifies its
  witnesses; an internal barrier-map document) and Lane C (adjacent decidable targets) for the user's choice.

# REVIEW_ORTH1_CONVEX: bb's review of the convex gate (ORTH-1; KT-ORTH1 v2 in force)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- convex/MEMO.md **ae5e4a3a** (232 lines, read to EOF).
- PREREG.md **45bfad6b** (17:18:07), before tc1.py (17:18:29) and tc1.out (17:18:33) ✓.
- PREREG_LEAD.md dbf545c6; tc1.py ed86cbd3; tc1.out 6fe00940.
- MEMO_ADDENDUM.md 75edeb87; VERDICT_V2.md **adfcaaef** (it supersedes the addendum's item numbering).
- stab/NOTE_STAB.md a8c9480e is noted as UNREGISTERED: it closes nothing, and bb did not review it.

## Verdict: NO CONFIRMED. Early stop (a) is CONFIRMED for three sub-classes (C6′, C5, C1), not for "every geodesic space". The closure statement overreaches through Theorem C6 (C-1, required). Prop C7's certification is overstated (C-2, required wording)

### C-1 (required): Theorem C6 is the generic N1 tautology; the load-bearing reductions are C6′, C5 and C1

- **What C6 proves.** "Any PSD Hessian is a Gram form, hence (Lemma K) a state form, so convexity sources exist ⟺ window PSD." That
  is true, but it holds for ANY source whose output is a PSD form equal to W, Hodge-index sources included. It cannot by itself close
  a class.
  - Read literally, it would say every derived-sign construction "reduces to N1", including a successful one.
  - N1's own content is that the WHOLE question then sits in N1(c)(ii)'s open object: a prime-built ν_Λ with derived convergence.
- **What does close a class** is a proof that the convexity mechanism contributes NOTHING ζ-specific:
  - **C6′ (Lott–Sturm–Villani / Bakry–Émery / Otto) ✓.** Ric_∞ ≥ K is a pointwise, ζ-free condition; flat M suffices. So the sign is
    free, and the content is the identity Hess F(μ₀) = W, which is N1(c)(ii). CONFIRMED.
  - **C5 (translation-invariant jump structures on the dilation line) ✓.** ∫Γ₂ = ‖Lf‖² is a square, hence zero-blind (re-derived:
    symmetric L, invariant measure, Plancherel). CONFIRMED.
  - **C1 (the one-point / flat realisation) ✓.** F = ½R is R by definition, so early stop (b). CONFIRMED.
- **The overreach.** VERDICT_V2's "Constructions outside these hypotheses: none exist for the gate question" rests on C6.
  - A convexity source on a NON-LSV space whose convexity theorem itself uses Euler-product data (a curvature bound that is a theorem
    about a prime-built space, not free) is not closed by C6. Its sign would be derived, not free.
  - None is known, and the memo's §6 already says such a structure "is not excluded in the abstract".
  - Report it as OPEN, like defect's O1, not as "none exist".
- **bb's own share.** O5 asked whether the Hessian "is a relative-entropy / Fisher / state-covariance form". Since every PSD form is a
  covariance of some state (GNS), that wording invites a tautological YES. The meaningful question, and the one C6′ and C5 answer, is
  whether the SIGN is derived from structure carrying ζ, or is free.

### C-2 (required wording): Prop C7 is PROVED algebraically; TC-1 does not test it

- **The algebra ✓ (bb re-derived).** ½‖D_u g‖² = f(0) − f_e(u) and −2f_e(a) = ‖D_a g‖² − 2‖g‖² give W = Lévy Dirichlet form + poles − M_L‖g‖².
  - Nit: with the Dirichlet integral over [0, ∞), as written in §1.6, the mass is 2Σw_n − c, with no "−∫_{2L}^∞ K". The memo's M_L
    (with −∫_{2L}^∞ K) goes with the integral over [0, 2L]. The two are equivalent for the window-killed form, but the formula as printed
    mixes them.
- **The numerics.** H_E = H + M_L·G with G = I, so λ_min(H_E) = λ_min(H) + M_L identically, and r_L = λ_min(H)/M_L.
  - H_E ⪰ 0 follows from λ_min(H) > −M_L whether or not the decomposition is right, so P1 could not fail on a C7 error.
  - TC-1 therefore re-certifies the ladder's window margin, λ_min(H) > 0 at L = 0.5, 1.0, 1.5 (values ✓), and restates it as r_L. It is
    not an independent check of C7.
- **Required wording** (MEMO §0/§1.6 and VERDICT_V2 item 4): "Prop C7 PROVED (algebra); the TC-1 numbers are the record's window margin
  restated as r_L = λ_min(H)/M_L (CERTIFIED), not a numerical test of the decomposition".

### Checked ✓

- **The PREREG** precedes the computation, and §0 states the class (general geodesic source; the LSV sub-class) ✓.
- **P2.** DH's weight b(3) = −κ log 3 < 0 matches bb's earlier Λ_DH(3) = −κ log 3. The Lévy reading fails for DH at "non-negative local
  data" ✓.
- **P3** reproduces KT4 ✓. **EP5:** the first non-multiplicative coefficient is mixed in sign ✓.
- **K2–K5** are correct as stated: K2 is a local form against W's non-local coupling; K3 is a KMS covariance (M1 Lemma 27.1); K4 has W a
  distribution, not a convex function.
- **VERDICT_V2's item scores** (FAIL 2, 3, 4, 7; PASS 6; 5 per the closure rule) are right, subject to C-1's scope and C-2's label.

## Required edits

1. **C-1:** the closed classes are LSV/BE/Otto (C6′), translation-invariant jump structures (C5), and one-point (C1, which is (b)).
   Convexity on non-LSV spaces with a ζ-carrying convexity theorem is OPEN (no candidate), not "none exist". Present C6 as the generic
   N1 equivalence, not as a closure.
2. **C-2:** Prop C7 is PROVED, and TC-1 is the ladder's margin restated (not a test of C7). Also fix the M_L / integral-range
   consistency.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO 48b4e932 and VERDICT_V2 48ccf0ea, diffed against the pre-edit copies (ae5e4a3a, adfcaaef; both md5s verified)

**Verdict: PASS on C-2 and the nit; C-1 is applied in every headline place. Two residual C6 sentences remain (R1), plus one class wording
(R2). NO CONFIRMED stands.**

- **C-2 ✓.** §0, §1.6 header, §3, §1.6 text and VERDICT item 4 say: C7 is PROVED by its algebra, TC-1 restates the margin, and
  λ_min(H_E) = λ_min(H) + M_L identically. "CERTIFIED numerically" is gone (grep returns 0).
- **Nit ✓.** §1.6 now reads ∫_0^{2L}, consistent with M_L's −∫_{2L}^∞K.
- **C-1 ✓ in §0, §1.1, §5, §6, and the VERDICT header and verdict line.** C6 closes nothing by itself; the closed classes are C6′, C5,
  and C1 via (b); non-LSV ζ-carrying convexity is OPEN with no candidate. §6 states this correctly.
- **R1 (required, wording).** Two sentences still use C6 as a closure:
  - **§1.4, Erbar–Maas at ρ ≠ 1: "hence a Gram form, and Theorem C6 applies".** C5(b) does give the Bakry–Émery bound freely: Γ₂ is
    pointwise ¼ΣΠ(a)Π(b)(D_aD_b f)² ≥ 0, K = 0, ζ-free (bb re-derived (b)). So this is the C6′ pattern, but the Erbar–Maas Hessian
    formula at ρ ≠ 1 is FROM MEMORY. Either make it CITED-READ and close it as the C6′ pattern via C5(b), or list it under §6 OPEN.
  - **K5, Fisher–Rao / Hellinger–Kantorovich: "nothing escapes C6".** No F is proposed, so the status is "no candidate, in the OPEN
    non-LSV class". Also, K3's log-det is closed by KT1 (fitted A); "Theorem C6" there is decorative.
- **R2 (required, wording).** C5's proved and registered class is the Γ₂ form integrated against the invariant measure (C5(a), PREREG
  §2 P4, not §0). VERDICT header (2) should say "at the invariant measure (∫Γ₂ dx)" and cite P4.
- **Nits:**
  - MEMO_ADDENDUM 75edeb87 still says "G-C YES ... for the whole class", "none can exist" and "the memo IS the reduction". Mark it
    superseded by rev. 2, keeping a pre-edit copy, or say so in §7.
  - §7 Files omits VERDICT_V2, MEMO_ADDENDUM and the pre-edit copies.
  - VERDICT item 8 still says "PENDING" while its verdict line says "bb: NO CONFIRMED".
- **For the ORTH-1 gate record (recommended).** PREREG_LEAD's G-C ("YES for every F in a class ⟹ the class closes by N1") is vacuous
  as worded: every PSD form is a state form (GNS / Lemma K). Its closure clause is therefore not applied, and the closures rest on C6′,
  C5 and C1. This is shared with bb's O5. The lesson for future KTs: a gate question must be one that a SUCCESSFUL source would fail.

AI review by bb, NOT an operator read-back.

## Delta 2 (2026-11-05): MEMO d41f7809, VERDICT_V2 a62f5191, MEMO_ADDENDUM 61dc662a, diffed against the pre-edit copies (48b4e932, 48ccf0ea, 75edeb87; md5s verified); PASS

- **R1 ✓.** These are now listed in §6 as OPEN, no candidate:
  - §1.4 Erbar–Maas at ρ ≠ 1 (FROM MEMORY);
  - RCD spaces;
  - K5 (Fisher–Rao / Hellinger–Kantorovich: no F proposed).

  K3's log-det is closed by KT1 (A fitted). The remaining "Theorem C6" mentions are descriptive (the theorem itself, §0's G-C
  statement, and "closes nothing by itself"); none is used as a closure.
- **R2 ✓.** VERDICT header (2) is now "Γ₂ ... integrated against the invariant measure (C5(a)), PREREG §2 P4, not §0; ρ ≠ 1 OPEN".
- **Nits ✓.** MEMO_ADDENDUM is marked SUPERSEDED with its three claims withdrawn; §7 Files is complete; VERDICT item 8 is set.
- **Residual nits (no re-review needed):**
  - MEMO §0, §4 and §5 still say "translation-invariant jump structures (Lemma C5)" without "at the invariant measure". This is
    harmless given §1.4, §6 and the VERDICT header.
  - The VERDICT header says "Re-scores MEMO.md (rev. 2 ...)", but the MEMO is now at rev. 3.
- **Final: NO CONFIRMED.**
  - Early stop (a) closes the LSV/BE/Otto class (C6′) and the C5(a) class (PREREG §2 P4).
  - Early stop (b) closes the one-point case (C1).
  - OPEN, no candidate: non-LSV ζ-carrying convexity, comprising Erbar–Maas at ρ ≠ 1, RCD, and Fisher–Rao / HK.
  - The gate-record note on G-C's vacuity stands.

AI review by bb, NOT an operator read-back.

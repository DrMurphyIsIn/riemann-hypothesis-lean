# REVIEW_B3: bb's hard check of PAR-1 track B3 draft ("the 39/17 bottleneck is a large-values problem for powers of ζ's own partial sums"), 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-PAR1 v3 is IN FORCE, with Clarifications 1 and 1a (PLAN 98048aba; the user's decisions, relayed). The gate scores; this review
checks.

**Versions reviewed.**
- par1/B/B3_reduction.md 3b24673cdec5981bc7b1bf644a6bfed0, read to EOF. bb's copy: B3_reduction_3b24673c.md.
- Source: lv1/L0/papers/2501.16779.txt (aa478f52). bb read the following, in addition to the B1b passages:
  - :840–880 (Def. 27, Lemmas 28–29);
  - :915–930 (Thm 31);
  - :1025–1045 (Lemma 33);
  - :1265–1280 (Lemma 39);
  - :1430–1520 (Lemma 40, Cors 41–42);
  - :1555–1580 (Thms 45–47).

## Verdict

The mathematics is RIGHT. Step 2 is in fact already in TTY (the proof of their Theorem 46). The reduction is known in substance (TTY
Lemmas 39 and 40), so the new content is the **parity reading**, not the reduction. The draft PASSES after four binding text fixes
(E1–E4), two of which correct overstatements in its conclusions.

## (a) Step 2: CORRECT, and CITED-READ rather than new

- **The derivation checks.**
  - Thm 31 at τ = 1 gives max(2 − 2σ, 2 − 2σ) = 2 − 2σ (:926).
  - Lemma 33 gives LV(σ, k) ≤ k(2 − 2σ) (:1031).
  - Lemma 28, for k ≤ τ ≤ k + 1, gives LV(σ, τ) ≤ LV(σ, k) + 1 (:869).
  - So LV(σ, τ)/τ ≤ (2 − 2σ) + 1/τ, and the limsup is at most 2 − 2σ.
- **TTY already do this.** The proof of their Theorem 46 (:1563–1571) says: "From Theorem 31 and Lemma 33 we have LV(σ, τ) ≤
  max((2 − 2σ)k, τ + (1 − 2σ)k) … setting k to be the integer part of τ … LV(σ, τ) ≤ (2 − 2σ)τ + O(1), and hence … bounded by
  2 − 2σ + ε".
- **It is classical.** MP Lemma 24 (B1c), Type II zeros at density-hypothesis strength, is the same phenomenon on GM's route.
- **Relabel Step 2** as CITED-READ (TTY :1563–1571), with the draft's derivation as a check.

## (b) No other polynomial class reaches the bottleneck *within TTY's framework*. CORRECT, with the scope stated

- **Lemma 39** (:1273–1275) has exactly two terms:
  - sup_{τ≥2} LV_ζ(σ, τ)/τ: ζ's partial sums, N ≤ √T. The B-process and AFE reflection, and Lemma 34(iii) as used in Cor 41, map ζ
    partial sums to ζ partial sums.
  - limsup LV/τ: at most 2 − 2σ, by (a).
- **Cor 41's proof** (:1480–1508) applies the window bound sup_{τ₀≤τ≤2τ₀} LV/τ in two places:
  - to the limsup, through Lemma 33 on arbitrary polynomials. That is at most 2 − 2σ anyway;
  - to LV_ζ for τ ≥ τ₀, through LV_ζ ≤ LV (21) and Lemma 33. There the polynomial raised to the k-th power is a ζ partial sum, so the
    window bound is applied to dyadic pieces of Z_N^k (:1032–1042: "b_n is the Dirichlet convolution of k copies of a_n … bounded by
    N^{o(1)}").
- So where A > 2, Step 3's restriction of M1's window target to the class {pieces of Z_N^k} is RIGHT, as a re-statement of Cor 41's
  proof (PROVED). Equally, one can skip the powers and state the target as LV_ζ itself at τ ≥ 2 (Lemma 39). Both are parity-blind under
  Clarification 1.
- **Scope.** This holds for TTY's route. Other published routes reach zero density through other classes: GM's original route uses the
  mollified D_N at MP-Type I zeros (γ-weighted polynomials); Huxley and Bourgain use their own. They are other *sufficient* routes. See
  (c) for why that does not break the claim.

## (c) No conflict with GM/MP's route. But "every improvement is implied by an LV_ζ improvement" overstates (E1)

- **Sufficiency (PROVED).** By Lemma 39 and (a), A(σ)(1 − σ) ≤ max(sup_{τ≥2} LV_ζ(σ, τ)/τ, 2 − 2σ). Any LV_ζ improvement down to
  2 − 2σ improves A. GM's route, which uses mollified D_N, is a different sufficient route. Its existence does not conflict with this
  one; TTY's framework recovers GM's bound through LV_ζ ≤ LV.
- **Necessity is only partial, and it comes from Lemma 40, not Lemma 39.**
  - The draft's "every improvement is implied by an improvement in LV_ζ" reads as necessity: every A-improvement arises from an LV_ζ
    one. Lemma 39 does not give that.
  - What exists is TTY Lemma 40 ([MT24, Thm 1.2]; :1432–1460, CITED-READ in TTY; MT24 unread):
    LV_ζ(σ, τ)/τ ≤ max(1/2, sup_{σ≤σ′≤1} A(σ′)(1 − σ′) + (σ′ − σ)/2).
  - So zero-density improvements on [σ, 1] imply LV_ζ improvements at σ, with the (σ′ − σ)/2 loss and the 1/2 floor.
- **Restate (E1):** "Where A > 2, an LV_ζ improvement suffices (Lemma 39 plus TTY's Thm 46 argument). Conversely, by Lemma 40 (MT24,
  partial), zero-density improvements yield LV_ζ improvements, with a loss. The two problems are tied, both stated in ζ's own data."
  The tie makes the parity reading stronger, not weaker.

## (d) Folklore? Yes, the reduction is known; the parity reading is the contribution

- **The pieces are on the page.**
  - Lemma 39 formalises the zero-detecting-polynomial principle ("well known (see, e.g., [IK04, Chapter 10])", :1270–1272).
  - The second term's density-hypothesis bound is in TTY Thm 46's proof.
  - Lemma 40 (MT24) is the partial converse.
  - "Lindelöf ⇒ density hypothesis" (TTY Thm 46, after Ingham 1940 and Halász–Turán 1969) is the classical shadow of the same
    reduction.
- **What B3 adds for PAR-1.** The phase face's bottleneck, MQ-1's open "D-dependent" case, is the large-values problem for ζ's own
  partial sums or their powers. That carries no prime data, and under Clarification 1 it is parity-blind.
- **Say so plainly in §1** (E2). Folklore is not a fault, and it is what makes the reduction trustworthy.

## Binding

- **E1.** Replace "every improvement is implied by an improvement in LV_ζ" with the sufficiency-plus-partial-converse statement in (c).
  Cite Lemma 40 (CITED-READ in TTY; MT24 owed at source).
- **E2.** Relabel Step 2 as CITED-READ (TTY :1563–1571), and add one line that the reduction is known in substance (Lemmas 39–40,
  Thm 46). Name B3's contribution as the parity reading.
- **E3. Keep the formal verdict separate from the finding, everywhere.**
  - §3's table writes "phase: NOT parity-shaped". It should read "phase: UNDECIDED under §3; finding: NOT parity-shaped (bottleneck =
    LV_ζ, ζ's own data)".
  - The sentence "SYN-1's hypothesis is refuted on two faces" overstates. Under §3 only precision is REFUTED (branch 2, at window
    scale, with A1's owed citations). Write: "refuted on one face (precision, window scale), found not parity-shaped on a second (phase,
    formally UNDECIDED), undecided on two".
- **E4. "No parity-breaking prime input … naturally enters it" is PROPOSED, and should be labelled so.**
  - The sufficient condition contains no prime data (PROVED).
  - But prime data could still help *prove* an LV_ζ bound. Lemma 40's direction derives LV_ζ bounds from zero-density estimates, and
    those can be proved with prime inputs on other routes.
  - So write: "the sufficient condition is stated in parity-blind data; whether parity-breaking input could help prove it is not
    excluded".

## On the proposed verdict and the optional KT clarification

- **UNDECIDED under §3, with the finding, is the correct formal verdict.**
  - Branch 1 needs a demonstrated passing argument, and there is none.
  - Branch 2's "persists for a parity-breaking input" cannot be demonstrated for an open problem. Exact Λ data is available and the
    problem is still open, but that is not a proof that it is insufficient. Contrast track A's CERTIFIED persistence.
  - SUPPORTED is unavailable, since twin reproduction is vacuous here.
- **The optional clarification** ("the obstruction lies wholly in parity-blind data, with a sufficient parity-blind route" scoring
  REFUTED) would let REFUTED be scored on a *reformulation* without any argument passing the obstruction. That changes branch 1's
  "demonstrably passes". It would be a KT change. bb does not think it is needed: UNDECIDED-with-finding records the result
  faithfully.

## Notes (do not block)

- **N1.** §4 calls the external component "Lewko's". LV-1's governance (gate0 :4–5) says results are "stated about the artefact at the
  pinned commit, never about its author". Use "LV-1's external claim (V0 artefact)". Its new input is coefficient-agnostic (gate
  :35–41), so the bottleneck class is unchanged, as §4 expects. bb missed the same naming in PLAN v2 and the BRIEF.
- **N2.** The σ = 9/13 arithmetic checks: A(1 − σ) = (39/17)(4/13) = 156/221 ≈ 0.706 > 2 − 2σ = 8/13 ≈ 0.615, so LV_ζ binds there.
- **N3.** B2 is now narrow, as §4 says: which LV_ζ inputs exist at σ ≈ 9/13 beyond LV_ζ ≤ LV and Lemma 34's moment and pointwise bounds.

## Record

- B3 draft 3b24673c: Steps 1–3 are VERIFIED (Step 2 is CITED-READ, TTY Thm 46's proof). The reduction is known in substance; the
  parity reading is B3's contribution. It PASSES after E1–E4.
- Proposed gate verdict for the phase face: UNDECIDED under §3, with the finding "not parity-shaped: the bottleneck is LV_ζ, ζ's own
  data". Correct.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-20): B3 rev 2 (4bb76d14) delta-checked. E1–E4 and N1 are applied. PASS, with one wording note

- B3_reduction.md 4bb76d1416468e8cb6a8ac27fa9950a8. The pre-edit copy B3_reduction_pre_rev2_3b24673c.md is byte-identical to bb's rev 1
  copy. The diff was read in full.
- **E1 RESOLVED.** An LV_ζ improvement is SUFFICIENT and not shown necessary. The Lemma 40 / MT24 partial converse is stated with its
  loss, and the scope is TTY's route (GM, Huxley and Bourgain are other sufficient routes).
- **E2 RESOLVED.** Step 2 is CITED-READ (TTY's Thm 46 proof, :1563–1571). The reduction is called folklore in substance, and the
  contribution is named as the parity reading.
- **E3 RESOLVED.** The formal verdict (UNDECIDED under §3) is kept apart from the finding (NOT parity-shaped). The tally reads "REFUTED
  on one, not parity-shaped on a second, UNDECIDED on two". No KT clarification is proposed.
- **E4 RESOLVED.** "Prime inputs could still help PROVE an LV_ζ bound" is PROPOSED and open, with the Lemma 40 direction noted.
- **N1 RESOLVED** in B3 §4 and BRIEF.md (9dd3d189), which has no "Lewko" left. The in-force PLAN.md :76 still says "Lewko's (R)".
  Leaving it with a note at the gate is right; editing the in-force PLAN needs a dated amendment.
- **Wording note (does not block).** §3's "The two settled faces" sits just after "phase, formally UNDECIDED". Write "the two faces with
  findings" so the phase face is not read as settled.
- **Verdict.** B3 rev 2 PASSES. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 2 (2026-10-20): B3 rev 3 (d01250b3) delta-checked. PASS

- B3_reduction.md d01250b30e027509479f7580bd6a6114. The pre-edit copy B3_reduction_pre_rev3_4bb76d14.md is byte-identical to bb's rev 2
  copy. The diff has two hunks: the title's rev number, and "The two settled faces" → "The two faces with findings". Nothing else
  changed.
- **Verdict.** B3 rev 3 PASSES. It is the version of record for B3. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

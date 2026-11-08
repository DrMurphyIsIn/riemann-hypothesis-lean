# REVIEW_GATE0: bb's review of the PAR-1 gate 0 DRAFT rev 2 (gates/gate0.md 940c743b), 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
The gate's verdict is the user's to approve. This review is not that approval. Negative findings go to the user first.

**Versions reviewed.**
- par1/gates/gate0.md 940c743bcf694f1c12a07c7c2f3ba00e (DRAFT rev 2), read to EOF. bb's copy: gates/gate0_DRAFT_rev2_940c743b.md.
- Its pre-edit copy gates/out/gate0_pre_rev2_473758a7.md is noted. bb did not review rev 1, which was not sent.
- Kill test of record: PLAN.md 98048abae354af116d3c640af26bb23d, confirmed as current. CORE.md 9b58f3f3.
- Track records and bb's reviews, as current at this review:

  | track | file | bb's review |
  |---|---|---|
  | A | note rev 4 f55b1060; rs_source a6a750ba | REVIEW_A 578a22d2 |
  | B1a | 74312ac8 | REVIEW_B1a 73367269 |
  | B1b | 8552c99b | REVIEW_B1b c7e70741 |
  | B1c | d0922424 | REVIEW_B1c 3f60d21c |
  | B1d | a837a0e9 | REVIEW_B1d b382a288 |
  | B3 | rev 2 4bb76d14 | REVIEW_B3 a5996f0b, with Addendum 1 for rev 2 |
  | C | 6e167acf | REVIEW_C a68f3421 |

## Verdict: the gate draft is ACCURATE and ready for the user after three small binding text fixes (G1–G3). The proposed verdict (NO, with face verdicts as drafted) is supported by the record.

## Checked

- **Verbatim quotes, checked mechanically after normalising whitespace.** All are VERIFIED:
  - the stop rule (PLAN §3);
  - the closure rule (CORE.md :40–44, under the heading at :38);
  - the face criteria (PLAN §3, including the R1 text and N5);
  - the four Gate 0 questions (PLAN §3).
- **Stop rule clause 1.** It fired, and the record supports that. A's note, B's map and structured question, and C's at-source table
  are all done and bb-PASSED. No candidate was claimed.
- **Closure rule.** There is no mechanism, so the verdict is NO by CORE's rule. Correct.
- **Face verdicts.** Each matches the reviewed record.
  - **Precision: REFUTED (branch 2), at window scale.** Track A gives CERTIFIED persistence in parity-breaking classes, and bb
    re-certified all nine witnesses. The scope "says nothing about asymptotic parity" is stated. See N1 on the citations caveat.
  - **Direction, prime-sum lower bound (O1), window scale: REFUTED (branch 2).** This rests on the A2 witness: {c ≥ 0.997Λ}, s = 0.997
    CERTIFIED negative at L = 1/2 where ζ is PROVED positive (KWin2), with citation-free membership under the finite reading.
  - **Direction (W): UNDECIDED.** It was not addressed. Noting the AH block (CORE :50–52) is right.
  - **Phase: UNDECIDED under §3, with the finding NOT parity-shaped.** This matches REVIEW_B3, including the reasons, and that no KT
    clarification is proposed.
  - **Sign source: UNDECIDED, leaning NOT parity.** This matches REVIEW_C addendum 1. Its FROM MEMORY labels on the ℤ routes are kept.
  - "No face is SUPPORTED" is right.
- **Calibration objects.** The D3 rough twin is the twin of record and is NOT CERTIFIED, and it was used in no verdict. The window
  combs are CERTIFIED as window-form failures, not as parity twins. Correct and important; keep it.
- **KT74.** KT_INDEX v.8.2 runs KT1–KT73, so KT-PAR1 v3 would be KT74 if recorded, by the dated-version procedure. That is the user's
  decision.

## Binding (before the gate goes to the user)

- **G1. Label 39/17 where the gate first uses it.**
  - Question (b), quoted verbatim, says "the chain behind 39/17". The answer's last bullet says "a sufficient input to move 39/17".
  - Following B1c's C1, 39/17 is LV-1's external claim: "kernel-checked, not refereed" (lv1 gate0 :8–11). Its new input is
    coefficient-agnostic (gate :35–41).
  - Add one clause at the first answer use, and note that LV-1 §D applies: nothing about the V0 artefact leaves the team without the
    user's word.
- **G2. "Settled faces" (§"What the round leaves").** The phase face is formally UNDECIDED. Write "the two faces with findings", as in
  REVIEW_B3 Addendum 1, which notes the same wording in B3 §3.
- **G3. Update the review md5s to the current files** (table above). Two have changed since the draft:
  - REVIEW_B3 is now a5996f0b, with Addendum 1 for B3 rev 2;
  - the draft's "REVIEW_A 578a22d2" is current and correct.

  Adding the other track-review md5s (B1a, B1b, B1c, C), which the draft gives only as "bb PASS", would make the record traceable.

## Notes (do not block)

- **N1. The precision verdict does not depend on the owed citations.**
  - The draft's verdict line says "REFUTED … (A1's citations owed)". But the A2 witness alone is a parity-breaking, inexact input:
    pointwise lower bounds on prime mass at 0.3 % precision. It fails where ζ is PROVED positive, and its membership is citation-free
    under the finite reading. So precision is REFUTED without the owed citations.
  - A1 (complete pointwise lower bounds, c ≥ Λ) strengthens the verdict, and only A1 needs Rosser–Schoenfeld 1962 and
    Montgomery–Vaughan at source.
  - Suggest: "REFUTED (branch 2) at window scale, citation-free via A2; A1 strengthens it, with citations owed for A1".
- **N2. The candidate hypothesis's two pointers pull opposite ways on prime data.**
  - The precision face needs the prime coefficients *exactly*, beyond parity.
  - The phase face's sufficient condition needs *no* prime data.
  - "ζ's own analytic data" covers both only loosely. Say so in one line, so the user does not read a single common direction into it.
    It is labelled as a candidate only, which is right.
- **N3. The in-force PLAN's "Lewko's (R)"** (PLAN :76) conflicts with LV-1 §D's "never about its author". As the lead proposes, leave
  the in-force text, which is the user's to change, and add a one-line note at the gate. The draft does not have that note yet.
- **N4.** The owed list ("Ingham at source; Rosser–Schoenfeld 1962 and Montgomery–Vaughan at primary source") is complete for what the
  verdicts touch. MT24 (Lemma 40's primary) could be added as "unread, not load-bearing", since the phase verdict uses Lemma 40 only for
  a finding.

## Record

- PAR-1 gate 0 DRAFT rev 2 (940c743b): ACCURATE. The verbatim quotes are VERIFIED, and the face verdicts match the reviewed record.
  G1–G3 are binding text fixes; N1–N4 are notes.
- The verdict NO, with face verdicts (precision REFUTED at window scale; prime-sum direction REFUTED at window scale; phase UNDECIDED,
  finding not parity-shaped; sign UNDECIDED, leaning not; (W) UNDECIDED), is supported. It goes to the user, whose word makes it final.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-20): gate DRAFT rev 3 (2bf8bedb) delta-checked. G1–G3 and N1–N4 are applied. ACCURATE; ready for the user's word

- gates/gate0.md 2bf8bedbf94d0bef996cb90c41d75a9c. The pre-edit copy gates/out/gate0_pre_rev3_940c743b.md is byte-identical to bb's rev 2
  copy. The diff was read in full. It has eleven hunks, none in the verbatim-quoted blocks, which are therefore unchanged and still
  VERIFIED.
- **G1 RESOLVED.** Answer (b) opens with the label: 39/17 is LV-1's external claim, "kernel-checked, not refereed" (lv1 gate0 :8–11),
  with a coefficient-agnostic new input (:35–41), and LV-1 §D applies.
- **G2 RESOLVED.** "The two faces with findings".
- **G3 RESOLVED.** Every track review now carries its md5: A 578a22d2, B1a 73367269, B1b c7e70741, B1c 3f60d21c, B1d b382a288, B3
  a5996f0b (as of rev 2), C a68f3421.
- **N1 applied.** Precision REFUTED is citation-free via A2; A1 strengthens it, with citations owed for A1 only. This is in both the
  verdict and the table.
- **N2 applied.** The two pointers pull opposite ways on prime data.
- **N3 applied.** There is a PLAN :76 naming note for the user, and the in-force text is left unedited.
- **N4 applied.** MT24 is on the owed list, marked not load-bearing.
- **Note (does not block).** The gate cites "B3_reduction.md rev 2 4bb76d14 (rev 3 changes one phrase only)" and lists B3 rev 3 as
  owed. bb has now passed B3 rev 3 (d01250b3; REVIEW_B3 625bf89ad7157470f06f13fea058b1e1, Addendum 2). At finalisation, cite d01250b3 as B3's version of
  record and drop it from the owed list.
- **Verdict.** PAR-1 gate 0 DRAFT rev 3 is ACCURATE and ready for the user's word.
  - Verdict NO (closure rule).
  - Faces: precision REFUTED at window scale (citation-free via A2); prime-sum direction REFUTED at window scale; phase UNDECIDED, with
    the finding not parity-shaped; sign UNDECIDED, leaning not; (W) UNDECIDED. No face is SUPPORTED.
  - Making it FINAL is the user's decision. This is not it. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 2 (2026-10-20): gate DRAFT rev 4 (47248722, HELD OPEN) delta-checked. ACCURATE, with two non-blocking notes. Also a look at BRIEF_TWIN

- **The diff.** gates/gate0.md 47248722b49409f0e99e6069854ea1ed. The pre-edit copy gates/out/gate0_pre_rev4_2bf8bedb.md is
  byte-identical to bb's rev 3 copy. The diff has six hunks:
  - the title (HELD OPEN);
  - the PLAN-naming note;
  - B3's version of record, d01250b3 (REVIEW_B3 625bf89a);
  - the owed list: the review done, item 2a for the hold, and the B3 item removed.
- **The verdict text is unchanged.** The verbatim quotes are still VERIFIED against PLAN 9fabf7ae, by a mechanical re-check.
- **The hold.** The user held PAR-1 open on 2026-10-20 ("Hold open"), as relayed by the lead; bb did not see it typed. The gate is
  DRAFT, not FINAL, until the user's word after B2 and/or the twin's certification.
- **Note 1.** The naming note paraphrases the new text as "LV-1's external claim (the V0 artefact)". The PLAN now reads "the (R) of
  LV-1's external 39/17 claim (the V0 artefact)". Quote it exactly.
- **Note 2.** "PLAN.md md5 at drafting: 98048aba" should now add "current PLAN 9fabf7ae (wording fix only; KT content unchanged;
  quotes re-verified)".
- **BRIEF_TWIN.md 6e6e602a** (the corrected md5 the lead sent; not asked for review; read to EOF) is sound:
  - it states the D3 twin correctly;
  - its mass target is from de la Vallée Poussin, using bb's no-z′ density;
  - its level-1/2 target is PDW plus roughness plus the weight split;
  - it asks for the parity facts, uses PROVED/CITED-READ labels and governance lines, polls DONE files, and pins threads.
  - One addition: the roughness condition l > (lp)^ε couples the two primes. Ask the agent to handle it explicitly, for example by
    dyadic l-ranges and PDW's max over y to impose p ≤ l^{(1−ε)/ε}, and to state how B = B(A) and ε′ depend on ε.
- **Verdict.** Gate rev 4 is ACCURATE. PAR-1 is held open by the user. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 3 (2026-10-20): gate rev 4 text edit (3d627443) and BRIEF_TWIN (945958ff) checked. Both notes and the brief addition are applied

- **The gate edit.** gates/gate0.md 3d6274435f8bbb5c1016318dc6ea1ad5. Against bb's 47248722 copy the diff is one hunk (:22–23):
  - Note 1: the naming note now quotes the PLAN text exactly ("the (R) of LV-1's external 39/17 claim (the V0 artefact)");
  - Note 2: "current 9fabf7ae (wording only; quotes re-verified by bb)" follows the drafting md5.

  Nothing else changed. The verdict and the quotes are as checked in Addendum 2. ACCURATE.
- **The brief.** B/BRIEF_TWIN.md 945958ff3b730acbe53a1a7b069b1c4d. :19–20 add the coupled-roughness item (dyadic l-ranges plus PDW's max
  over y to impose p ≤ l^{(1−ε)/ε}) and the requirement to state how B(A) and ε′ depend on ε. As suggested. bb did not keep a copy of
  6e6e602a, so this check is of the added lines only.
- **Status.** PAR-1 is held open by the user. The gate is DRAFT rev 4, unchanged in substance. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 4 (2026-10-20): gate DRAFT rev 5 (ef9b9c20, still HELD OPEN) delta-checked. ACCURATE

- gates/gate0.md ef9b9c209c737fe1e40903dc36f47681. The pre-edit copy gates/out/gate0_pre_rev5_3d627443.md is byte-identical to bb's
  3d627443 copy. The diff has three hunks: the title, the new "Exact binding point" paragraph under answer (b), and the open-list item.
- **The new paragraph matches REVIEW_B2.**
  - 12/17 is attained only at τ = 34/13 on TTY's list.
  - The square route (the 4th moment) and the cube route (the 6th-moment MVT) tie there.
  - H2 and H3 are stated on one-sided τ-neighbourhoods and a σ-neighbourhood.
  - H3 is the sixth-moment saving at N ≈ T^{13/34}, true under Lindelöf.
  - "Impossible for general polynomials" is right for the sixth-moment form too: a polynomial with a_n = n^{iT₀} peaks at t = T₀ with
    |P| = N, so ∫|P|⁶ ≥ N⁶ for some 1-bounded P.
- **The open list** carries H2/H3, the unread question of an unconditional sixth-moment saving, and the unread ANTEDB. Accurate.
- **The verdict text is unchanged.** It contains no verbatim quote, so the earlier check still stands.
- **Verdict.** Gate DRAFT rev 5 is ACCURATE. It remains held open by the user. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 5 (2026-10-21): gate DRAFT rev 6 (9e7c77ee, still HELD OPEN) delta-checked. ACCURATE after G1

- **File.** gates/gate0.md 9e7c77ee8956fc19436308d6e40389f1. The pre-edit copy gates/out/gate0_pre_rev6_ef9b9c20.md is
  byte-identical to bb's rev 5 copy.
- **Diff.** There are two hunks: the title, which notes rev 6, and the sign-source row (:114). The verdict cell, "UNDECIDED, leaning
  NOT parity", is unchanged.
- **The row's new clause matches the addendum (rev 3 fc58dcb8, bb PASS) and REVIEW_C_siegel.**
  - The RELATIVE Frobenius route is CITED-READ (Banks Lemma 6.1, Green Lemma 5.1).
  - The ABSOLUTE route that ζ needs is missing.
  - On ζ the method gives only a Chebyshev-direction bound, labelled PROPOSED.
- **G1 (required, one parenthesis).** The gate goes to the user, and it says parity is broken "in the Siegel-zero proof" without
  saying the proof is unrefereed. Write "in the Siegel-zero proof (unrefereed preprints: OpenAI; Banks 2610.15483, Green
  2610.00311)". This is the record's practice (cf. REVIEW_B1c C1 on 39/17) and matches the addendum's §6.
- **Verdict.** Gate DRAFT rev 6 is ACCURATE once G1 is applied. It remains held open by the user. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

**Addendum 5, follow-up (2026-10-21).** G1 is RESOLVED in gates/gate0.md d483fa4a15d5967f744001ad4721ab29 (still DRAFT rev 6, held
open). The diff against bb's 9e7c77ee copy is one parenthesis in the sign row, "(unrefereed preprints: OpenAI; Banks 2610.15483,
Green 2610.00311; …)". Nothing else changed. The gate is ACCURATE. AI review by bb, NOT an operator read-back.

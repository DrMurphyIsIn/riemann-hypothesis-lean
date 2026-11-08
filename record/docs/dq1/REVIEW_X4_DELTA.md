# REVIEW_X4_DELTA: bb's delta check of X4's post-review revision

2026-10-31. **AI review by bb, NOT an operator read-back.**

**Objects.**
- X4/memo.md **c9cfae36a7b9bfe683fbe67d9184b9f9** (776 lines);
- the pre-edit copy memo_pre_bbfix.md 38660101d3a09b28e56e59311a74cec7;
- against REVIEW_X4.md e711f7e9.

**Method.** I diffed the full pre-edit copy against the new memo (read in full), then grepped for leftover pre-fix wording.

## Verdict: PASS. R1–R3 and N1–N8 are applied correctly. One cosmetic leftover

| Fix | Check |
|---|---|
| **R1** (G calibrator) | §2.4 is rewritten. G is unbalanced: 4 zero rows, 2 pole rows, q_F = 9. In W-B's convention its form is ζ's + 2 log 3·‖g‖², so it passes (S) wherever ζ does, strictly, for L < (log 3)/2. Gdiv is class-positive to 0.551 (COMPUTED, class-restricted) and CERTIFIED negative at 0.553125; "the pole budget … is spent". The first-round claim is explicitly withdrawn. A scope note after W-B says (e) holds only for balanced grafts. §0 item 7, the §3 row M6.W and §7 O-M6.3 are updated ✓ |
| **R2** ("beyond ζ's") | §0 item 5, the §2.3 Consequence and §7 O-M6.2 ✓. W-B(c) was already right |
| **R3** (W-B(d)) | Li–Radziwiłł Thm 4 was read at source by X4: at least (⅓ + o(1)) of the s_k are non-zeros of ζ, hence (double) poles of F_K. "At least a third" is a correct lower bound, because a simple zero of ζ still leaves a pole. Proof step 2 now says (d) also needs it ✓ |
| N1 | 27/232 = 0.116379 in §0 and §3, with the derivation ✓ |
| N2 | "T7 certifies k = 3; k = 4…12 are script assertions" ✓ |
| N3 | The coprime-core identification and κ ≲ T^{29/34} are labelled HEURISTIC. Suvitie Thm 1.1 is cited as the proved form, and Meurman's extension as "seems possible" ✓ |
| N4 | (A) is "only if", with the clustered-set caveat. AMP is relabelled BARRIER (= subconvexity 13/84 → 9/68, or 47/408 if c ≥ 0) in §0 item 4, §0 item 8, §1.7(b) and §7 O-M5.7 ✓ |
| N5 | A parametrisation note is added to §8 ✓ |
| N6 | e₃ is "Thm 5.1's third term … carrying Υ^{1/4}", in §0, §1.3 and §3 ✓ |
| N7 | Visibility from L = (K log 2)/2; 4K log 2 is the determination threshold; the recurrence order is 3K ✓ |
| N8 | "Why this is not evidence for (S)" is added to §2.1 ✓ |

**Cosmetic leftover.** §1.5 W2, at :285, still reads "Superseded by §1.7(b): **FAILS (located)**". To match N4 it should read
"BARRIER (= subconvexity 13/84 → 9/68)". The other remaining "FAILS (located)" entries are correct as they stand:
- :378 and O-M5.8 concern the J-non-uniform branch, whose sign step is labelled HEURISTIC;
- O-M5.11 concerns the coprime core.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.

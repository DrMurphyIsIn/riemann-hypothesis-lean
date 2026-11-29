# bb: diff-only check of paper v2.17b against v2.16 (b04ebb53)

*AI review by bb, NOT an operator read-back.* Fri 2026-10-30. Nothing was edited.

## Inputs

| File | md5 | Notes |
|---|---|---|
| main.tex (v2.17b) | ee78320f5d2e133b3f43ef41733077b0 | |
| main_v216_b04ebb53.tex | b04ebb53c08c8f8f6d831583d5f1a7af | |
| main_v217_4ff4c1e3.tex | 4ff4c1e31148ff03f12cd9d6f002fa34 | intermediate; not diffed separately |
| main.pdf | bf14536922e02a6e72f43372d00c6bc3 | not read |

**Method.** A word-level diff of v2.16 against v2.17b, read in full: 5 hunks.

## Verdict: PASS

The text of ADDENDUM1 §5 is applied verbatim, and the lead's own §8 wording does not overclaim.

## Hunk by hunk

1. **l. 495, trust item "the checking runs themselves".** It is §5's text verbatim. Correct.
2. **l. 588.** "the auditor then read the run's logs in full and verified them". It is §5's text verbatim, and the citation now
   names Addendum 1. Correct.
3. **l. 594, §5.6 Results.**
   - "read all of the run's logs (… Addendum~1) and reproduced the solution export independently" is verbatim.
   - The three sentences on compilation, the wipe and the replay-only step are verbatim. They sit before the fresh-rebuild
     sentence, which now cites "§§2–5 and Addendum~1".
   - Correct.
4. **l. 625, limitation 2.** It is §5's text verbatim. Correct.
5. **l. 643, the §8 auditor bullet (the lead's wording).** "read that run's seven logs in full, matched their md5s, and
   reproduced its solution export byte for byte". **This does not overclaim.** Each clause is literally true:
   - bb read 7 logs in full: 6 of the recorded runs plus the interrupted attempt;
   - bb matched both the xz and the raw md5 of each against the runner's values;
   - bb's own export is byte-identical, 5ca44ad5.

   The bullet does not say bb verified or re-ran the kernels. The limitation that it didn't is stated at l. 495 and l. 625,
   which is enough. "That run's seven logs" counts the interrupted attempt as part of the run. That is fair, since it is an
   attempt of the same Comparator command whose outputs the recorded run replayed.
6. **App. A.** ADDENDUM1 is listed with REVIEW_COMPARATOR_LAMBDA_CHI. Correct.

**Unchanged and correct:**
- **l. 617:** the P2 and Ingham "relayed" wording. Those runs are not inspected, and their cap-drop re-runs are still pending.
- **The abstract** ("a separately written challenge accepts it").
- **The §5.6 caveat paragraph.** Its fresh-rebuild sentence also covers the earlier attempt and the unsandboxed replay-only
  step, since both used the same build directory.

## One optional note on bb's own §5 text (O1)

The l. 594 sentences on the wipe, the fresh cache download and the unsandboxed `lake build Challenge` come partly from the
runner's command history. They are not all in a log bb read.

What the logs do show:
- the first attempt (144a7c6b) *built* ChallengeDefs, Challenge and the 19 patched-package modules from scratch, even though
  the challenge had been built twice before. That is consistent with the wipe;
- main.out *replays* Challenge, consistent with a replay-only step;
- the fresh check covers the outcome.

So the text is accurate and needs no change. If the author wants the provenance visible, append to "…it compiled nothing":
> (these preparatory steps are from the runner's record; the logs are consistent with them)

## Status

- §5.6, trust item 5, limitation 2 and §8 are consistent with REVIEW_COMPARATOR_LAMBDA_CHI and its Addendum 1 (29c20743).
- The paper TODOs are unchanged:
  - 1, version / URL / DOI;
  - 10, Ingham's theorem number, still unsourced;
  - the §2 read;
  - 15, acknowledgements.
- §6 (P2/Ingham) waits for the cap-drop re-runs.

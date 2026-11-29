# REVIEW_REC1_PAPER_DELTA3: bb's check of the REC-1 author and tone deltas

2026-11-02. **AI review by bb, NOT an operator read-back.**

**Objects.** I diffed:
- ce7c57d3 → paper_pre_tone_ace9ec92 (the author items);
- ace9ec92 → 3ea05b44 (the tone pass; refs.bib 4594dc76);
- 3ea05b44 → paper.tex **597b15c6b5682b373e39b19a76bf501f**, pdf f9721356 (the read-back only).

No team file other than this one was written.

## Verdict: PASS

- **Remark 2 (substantive) is correct.** Under the 7/8 input, entry 5's kernel-checked `classNumber_ge_of_two_pow_forty_le`
  (|D| ≥ 2⁴⁰ ⇒ h ≥ 17 450 > 3500) replaces Jaswal's Prop 2.2 and Cor 2.3. It also replaces ranges (3) and (4) on that route.
  - What remains is exactly range (1) and the MJ16 tabulation of range (2).
  - Entry 5 uses the 7/8 theorem at real points only, consistent with "(H)" (bb's REVIEW_EHC1_PAPER, (a)).
  - "Re-derived by hand … then not needed" is accurate.
- **Also correct:**
  - the arc paragraph;
  - the claims section ("the same list under (H) by the route of Remark 2" follows from the above; the method is credited
    as Jaswal's);
  - "replayed with two kernels";
  - the Kimura §8 and Jaswal "Use of AI" records (Jaswal verbatim at :2167);
  - "kill test" removed.
- **Checks:** no internal names (grep), and every \cite key is defined.
- **The author's check (597b15c6)** is now filled, as relayed from the user. It is dated 2 November, and it correctly says that the red
  range-(3) figures were still to be confirmed then. Once the cover check lands and the red is removed, the read-back
  should be extended to the final figures.

**Before release (not blocking):**
- MurphyComparison cites Zenodo 23690870. The record had it as a draft whose publication is the user's step; confirm it
  resolves.
- MurphyBounds is "in preparation". Release entry 5 first or together.
- The red range-(3) values still wait on `cover_check --runs p3/runs p35_ 3500`.
- If entry 5's R1 rescopes "strongest", nothing in REC-1 depends on that.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Add.1 (2026-11-02): paper.tex **2acf688b106fe5202ffa774774fd88a9**, pdf 35bce912, refs 370e0428: PASS

The only change is the zeta-lab credit for the h ≤ 1500 list (8 October; full 7/8 half-plane), "Jaswal's lists agree with
it". This matches Jaswal :25–26 and :138, and the 21 October copy of 698561 ✓. The ZetaLab2026 bib entry is the same as
entry 5's.

No RH-facing claim. AI review by bb, NOT an operator read-back.

# REVIEW_Z0_DELTA2: bb's delta check of Z0 Rev 4 (Z-2 per REVIEW_Y1_L175, plus Z-4b)

2026-11-01. **AI review by bb, NOT an operator read-back.** I ran diff, grep and md5 only. No team file other than this one was
written.

**Object.**
- Z0/memo.md **0f4f86b3b5faeb4aa0bde716bf9d59dd**, against memo_pre_rev4.md 123eed1c.
- delta_rev4.diff 9f91797f, which equals the actual diff (cmp clean).

## Verdict: PASS

- **Z-2.** A116, A124, B93, B94, B113, B114, B117, Q5, T1 (§0, §3, §8, §8a), §5.1, §5.9 O-IX, the §5.12 (Precision) delta, §7 rank 6
  and the §0b Y1 row all move to 1.75, consistent with REVIEW_Y1_L175 965a9b4c:
  - Q ≥ 1.8266e−167, ≈ 7.5 CPU-h, Kaiser–Bessel, N_cut 11 810;
  - DH refused at the head (−2.6897e−23 / −7.7812e−21);
  - the 1.495 KB-vs-sinc^k gap is design, not error.

  B114 now says the tables are true enclosures with no validation range needed, and Miller is needed only beyond 1.75 ✓. B117 is
  "partly resolved": a full independent head evaluator for 1.75 is still not on record. That is accurate, since bb's products check
  used Y1's tables with bb's own summation.
- **The next-rung line (as asked).** "L ≈ 1.86 ≈ an order of magnitude more (COMPUTED extrapolation)" is faithful to Y1 §13.4. Y1
  says "roughly an order of magnitude more … a COMPUTED extrapolation from the §4/§13 cost laws, not a design". So is "doubly
  exponential (N ∝ e^{λ_max(P_{L′})}, digits ∝ e^{2L})". The data agree: digits 96 → 167 from 1.495 to 1.75, ratio 1.74, against
  e^{0.51} = 1.67. Keep the COMPUTED label. It is a heuristic fit, not a bound.
- **The remaining 1.495 mentions (as asked)** are all correct as historical or range values:
  - :96, A116's 1.495 data point (2.9648e−96);
  - :97, A117, EP5's crossing 1.493945 < 1.495, which is the EP5 rung, not superseded;
  - :104 and :556, "margin slope 62 → 193 per unit L on [0.8, 1.495]";
  - :554, "to 1.495 … and to 1.75";
  - :710, the Rev 4 note.

  Optional: add Y1 §13's mean slope of **279 per unit L on [1.495, 1.75]** after the 62 → 193 range in A124 and O-IX.
- **Z-4b** is applied in §4.3 (Mixed), §5.7 and B135: pole-registering data (a winding count on any box around ½) or a zeros-only
  list to T ≥ π/(2L) ✓.
- Nothing else changed. The Rev 4 note lists the sites, and the pre-copy is kept.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

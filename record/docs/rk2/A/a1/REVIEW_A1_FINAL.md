# REVIEW_A1_FINAL: bb's review of RK-2 track A1 (conductor-family certification), final memo

2026-11-06. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH or GRH. conjecture1_proved = False.

**Objects** (md5s verified):
- rk2/A/a1/MEMO.md **9f149e8e** (359 lines): §0, §1, §4 and §5 read in full, and the tables spot-read;
- pre-edit copies 5c34b07e and 4bb7bcb2;
- PREREG_A1 17fc4be5, AMEND_A1 2c65aaa1, A1b 63b622b6, A1c 4d6f3d30 and A1d eaa36e70, all read to EOF, against rk2/PREREG_LOG.md;
- out/analysis.json 639da972.

bb recounted T2 from analysis.json with its own script (read-only).

## Verdict: PASS (CONFIRMED) on T1, T1-O, K4, the controls, T3 and the window clauses. The T2 MARGIN verdicts need one registration fix (R-1) and one wording change (R-2). No post-observation steering found

### The A1b–A1d sequence (the lead's first question): no steering found

- **AMEND_A1 (p_ni):** filed after the controls and 6 T1 cells but BEFORE any T2 cell (disclosed). The T1 cells do not enter T2 ✓.
- **A1b (the shift fallback):** post-STOP and before every rerun. It applies bb's five conditions uniformly ✓.
- **A1c (β_min fallback, empty comb):** written after observing 7 OVER_CAP contrast cells that produced NO data, and before the cells
  it governs.
  - Its tie rule (d) for β-capped floors is neutral in form.
  - **It bit on nothing:** analysis.json has `c2cap = false` for every cell (bb checked), so (d) changes no count.
- **A1d (empty-comb A_common):** written after STOP #2, with the T2 window verdicts already known. It reruns 8 REGISTERED contrast
  cells that had no data.
  - Its safeguards hold: the margin verdict stays on the registered rule, and both counts are reported BEFORE and AFTER (MEMO §0.5).
  - Nothing is re-scored silently ✓.
  - The rerun cells used the A1b fallback, so 4 odd heads have factor 0.5. That is the confound the memo itself flags.

### Checked ✓

- **T1: 49/49.** −45208 and −121972 are certified at c = 0.9·est and labelled; −3163 by inclusion and directly.
- **T1-O: 28/28 ≤ ℓ − G_lo^inert.** At L = 2 the floors sit 0.14–0.19 below the value, as R_K = R_inert on V_L predicts.
- **K4:** 0 violations reported.
- **Controls:** EP5 refused at 2.0 and 1.6; F_t refused (odd); the K-23 replay is exact.
- **T3: no hit.** The smallest gap is 0.373 (−3163). bb confirmed min L_det − L_K for the P_ni records ≈ 0.50–0.67. A hit was
  cost-barred, as stated.
- **Window clauses (L_K, cost-capped, as registered).**
  - For the P_ni records, bb recomputed L_K − L_ceil ∈ [0.25, 0.625] (10/10).
  - Records out-reach their contrasts in 18/19.
  - So H_lead's window clause is FALSIFIED and H_A1's is HIT. This is about the pipeline's reach (the joint Schur bound against ℓ), as
    PREREG §0 said honestly, not about where R_K stops being positive.
- **The rigorous counts (floor_X > μ_up_Y)** reproduce from analysis.json: R > C 1, C > R 5, overlap 13 on 19 pairs ✓.

### Required

- **R-1 (pair registration).** PREREG_A1 §5: "the matched pairs (R_i, C_i), |Δℓ| < 10⁻³, decide". The pair **(−85507, −85607) has
  |Δℓ| = 1.17·10⁻³**, so it does not meet the registered tolerance. Its contrast comes from the §2 rule (least prime > |D| that is
  ≡ 7 mod 8), which here conflicts with the tolerance. The memo scores 19 pairs and does not disclose this.
  - **On the 18 in-tolerance pairs** (bb recount):
    - registered rule: R > C 12, C > R 6. H_lead's margin clause is FALSIFIED (12/18 > ½). **H_A1's margin clause is a HIT,
      at exactly 12/18 = 2/3 ≥ 2/3.** The memo has a MISS (12/19).
    - rigorous: R > C 1, C > R 4, overlap 13.
  - **On all 19:** the memo's 12:7 / MISS and 1:5:13.
  - Disclose the conflict, score the 18 as registered, and report the 19 as sensitivity. The P_ni counts are unaffected: −85507 is not
    in P_ni.
- **R-2 (the margin verdicts are fragile).** Both registered margin verdicts rest on floor-against-floor comparisons that the
  asymmetric shift fallback biases toward R > C. The 4 contrasts at factor 0.5 are exactly the large registered "R > C" gaps.
  - At certified strength (floor against μ_up) the direction is the opposite (C > R 4 or 5 to 1, with 13 overlapping).
  - Write the §0 headline as: "margins at L = 2.0: registered rule gives H_lead FALSIFIED and H_A1 HIT (18 pairs) or MISS (19); NOT
    ROBUST, because the rule is confounded by the fallback and the certified count leans to the contrast. At L = 1.0 the certified count
    favours the records 12:0."
  - Any record entry should rest on the window clauses, T1/T1-O, K4 and T3, not on the margins.

### Nits

- MEMO :3 still says "not been reviewed by bb". Update it to this review.
- T2-struct MISS: the memo attributes it to the fallback factors. Consistent with that, μ_up − ℓ is identical across a pattern (the
  identity is PROVED). Fine as reported.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-06): MEMO rev 4 fc255bf0 (pre-edit copy MEMO_9f149e8e.md verified); PASS

- **R-1 ✓.** The pair (−85507, −85607), |Δℓ| = 1.17e−3, is disclosed as outside the tolerance, marked † and kept as sensitivity only.
  - The registered result is scored on the 18 in-tolerance pairs: R > C 12, C > R 6. H_A1's margin clause is a HIT at exactly 2/3, and
    H_lead's (P_ni, 8/10) is FALSIFIED.
  - Rigorous count: 1 : 4 : 13.
  - Windows: 17/18, with a gap ≥ 0.25 in 14/18.
  - L = 1.0: 11/18.
  - The 19-pair figures are given alongside as sensitivity.
  - The L = 2.0 margins and the window counts (17/18 and 14/18) match bb's recount from analysis.json. The L = 1.0 rigorous count
    (11/18) was NOT recounted by bb: analysis.json carries μ_up at L = 2.0 only.
- **R-2 ✓.** The margins are labelled NOT ROBUST (the shift-0.5 contrasts against the rigorous count), and the gate's recordable
  findings rest on the windows, T1/T1-O, K4 and T3.
- **Nit, still open:** MEMO :3 says "has not been reviewed by bb".
- **Final: PASS (CONFIRMED).**

AI review by bb, NOT an operator read-back.

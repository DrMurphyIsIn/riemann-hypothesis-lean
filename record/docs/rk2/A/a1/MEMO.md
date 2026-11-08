# RK-2 track A1 (numerics): conductor-family certification of R_K (final; both T1 STOPs resolved)

Agent A1, 2026-11-06. This is AI work from one session. Reviewed by bb: PASS (CONFIRMED), REVIEW_A1_FINAL edb5554a (status line updated by the lead). AI review, not an operator read-back.
**conjecture1_proved = False. Nothing here is progress on RH or on GRH, and nothing here excludes any zero.**

Revision 4 applies bb's REVIEW_A1_FINAL 8854e195 (PASS, CONFIRMED). R-1 fixes the pair tolerance, and R-2 marks the margin verdicts NOT
ROBUST. No number changed. Revision 3 added the AMEND_A1d reruns, which the lead authorised after STOP #2. Pre-edit copies are kept:
- MEMO_9f149e8e.md (revision 3);
- MEMO_5c34b07e.md (STOP #2 report);
- MEMO_4bb7bcb2.md (STOP #1 report).

Binding documents:
- rk2/RULES.md
- PLAN.md §4 (KT-RK2)
- A/PREREG_LEAD_A1.md ce941ac7 (not edited)
- **PREREG_A1.md 17fc4be5** (14:56:54)
- **AMEND_A1 2c65aaa1** (15:22:50): H_lead with p_ni, plus the pair 585811843
- **AMEND_A1b 63b622b6** (15:24:22): the shift fallback (bb REVIEW_A1_STOP f9b04956)
- **AMEND_A1c 4d6f3d30** (15:45:51): the β_min fallback and empty comb
- **AMEND_A1d eaa36e70** (16:16:31): the empty-comb A_common = 2λ + 10⁻³⁰⁰

Every md5 was sent to the lead before the runs it governs.

Labels:
- CERTIFIED: python-flint 0.9.0 Arb; both sides of every inequality.
- COMPUTED: floating-point, or planning only.
- PROVED: argued here.

## 0. One screen

1. **Both T1 STOPs are resolved.**
   - **STOP #1**, "a shift-rule failure, resolved iff the fallback certifies" (bb): it was resolved. After AMEND_A1b, D = −45208 and
     D = −121972 certified at L = 0.796875. The odd sectors are 8.58247575284593 and 9.49072877939310, at c = 0.9·est. Both are labelled "certified after AMEND
     (post-observation shift fallback)".
   - **STOP #2** was a crash in my AMEND_A1c code: an equal-ball A ≥ λ guard on the empty comb of D = −3163. There was no certificate
     failure. Under AMEND_A1d (A_common = 1.00000000000000000000002E−300 > λ = 1e−323), the −3163 T1 cell at L = 0.34375 is recorded both ways:
     - (a) **by inclusion** (PROVED): V_{0.34375} ⊂ V_{1.0}, which is CERTIFIED with floor 6.16755805935696;
     - (b) **directly: CERTIFIED 7.09308831656072** (even), 8.16804424804581 (odd), at shift 0.99, label "after AMEND_A1d".
2. **T1: PASS in all 49 T1 cells** (every R, C and G field). Ratios c/(ℓ − F(L_cert)) run from 8.4 to 2497.
   - **T1-O (Theorem O, sharp): PASS, 28/28.** For the p_ni ≥ 47 records at L with e^{2L} < p_ni, every floor is ≤ ℓ − G_lo^inert(L).
   - At L = 2.0 these floors sit 0.14–0.19 below that inert value: the all-inert member's margin, seen in actual fields.
   - **K4: PASS.** The floor is ≤ μ_up in every certified cell: 0 violations in about 420 cells.
3. **Controls: all PASS** (§1).
   - EP5 is refused at C9 in both parities at L = 2.0 and at 1.6.
   - F_t (σ₀ = 0.95) is refused at 2.0 in the odd sector (−2.35067).
   - The K-23 replay reproduces rk1 exactly.
   - rk1 cross-check at L = 2.0, with new designs (both are lower bounds of the same infimum):

     | field | A1 | rk1 |
     |---|---|---|
     | K-3 | 7.030e−35 | 7.124e−35 |
     | K-4 | 2.303e−29 | 2.237e−29 |
     | K-20 | 2.412e−9 | 2.285e−9 |
     | K-23 | 1.982e−8 | 1.925e−8 |
4. **T3: NO HIT** in the STOP regime (48 fields with ℓ ≥ 7.6).
   - The smallest gap min_η L_det(D, η) − L_K is **0.373** (D = −3163: L_K = 2.625 against 2.998). The prediction (0, 1.5] is a HIT.
   - No probe at L_det_min could run: all 48 designs need N_cut ≥ 41 474, against the cap of 3000. So a hit was cost-barred, not excluded.
   - **T3-cal (S, ℓ < 7.6, calibration only, not a stop):** 15 of the 43 S fields have a certified window L_K ∈ {2.0, 2.25} that is ≥ L_det(D, η), all for
     η ≥ 0.45 (η = 0.499 for most).
     - Each is a per-field statement of Corollary-D0 strength, conditional on (Iso_K). It is not claimed.
     - The prediction "all at η ≥ η₀(D) − 0.15" is a HIT on the 5 fields where η₀ exists, and undefined on the other 10.
5. **T2 (H_lead with p_ni, per AMEND_A1, against H_A1).**
   - **Margin verdicts are NOT ROBUST (bb R-2).**
     - The 4 contrasts whose odd head used shift 0.5 are exactly the large R > C gaps.
     - The rigorous count leans the other way.
     - So this memo's record-facing conclusions rest on the windows, T1/T1-O, K4 and T3, never on the margins.
   - **Registered pair set (bb R-1, disclosed).**
     - The pair (−85507, −85607) has |Δℓ| = 1.17e−3. That is outside PREREG_A1 §5's registered tolerance |Δℓ| < 10⁻³.
     - It was scored in revision 3 without disclosure. That was my error.
     - The registered result is now scored on the **18 in-tolerance pairs**. The 19-pair figures are reported only as sensitivity.
     - All other pairs have |Δℓ| < 10⁻³ (checked). The P_ni set is unaffected, since 85507 has p_ni = 37.
   - **Windows (L_K; cost-capped, as registered):**
     - The record certifies further than its contrast in **17/18 pairs** (1 tie; 18/19 as sensitivity) and in **10/10 P_ni pairs**.
     - The gap is ≥ 0.25 in 14/18 (15/19 as sensitivity).
     - **L_K(R) > L_ceil(ℓ) in 10/10** p_ni ≥ 47 records, by 0.25–0.625: certified positivity of R_K beyond Theorem O's class ceiling.
     - H_lead's window clause is FALSIFIED (0/10). H_A1's window clauses are HIT.
     - Mechanism: the joint Schur bound λ_K(L′) is smaller for inert-heavy records (L = 3.0: 18.8 for −269497867 against 26.0 for its contrast), so
       the operator wall comes later.
   - **Margins c_K(2.0), registered rule (certified floor against floor; kept as registered). NOT ROBUST.**

     | when | P_ni pairs | 18 registered pairs | 19 pairs (sensitivity) |
     |---|---|---|---|
     | BEFORE the A1d reruns | R > C 3 of 4 run pairs (6 not run) | R > C 7, C > R 3, 8 not run | R > C 7, C > R 4, 8 not run |
     | AFTER | **R > C 8, C > R 2** (10/10 run) | **R > C 12, C > R 6** | R > C 12, C > R 7 |

     - H_lead's margin clause is **FALSIFIED by the registered rule** (8/10 > ½).
     - H_A1's margin clause is a **HIT at exactly 2/3** (12/18), as bb recounted from analysis.json. On 19 pairs it would be a MISS (12/19), as
       revision 3 wrongly scored it.
     - Both verdicts are NOT ROBUST (R-2).
   - **The registered rule is confounded, and I flag it.** The AMEND_A1b fallback (c = 0.9 or 0.5 × est) loosens floors by up to 2×, and it hits the
     contrasts more often (their odd heads used 0.5 in 4 of the 8 reruns). So floor against floor does not order the true margins.
   - **The rigorous count (floor_X > μ_up_Y, both CERTIFIED) at L = 2.0:**

     | when | 18 registered pairs | 19 pairs (sensitivity) | P_ni pairs |
     |---|---|---|---|
     | BEFORE | R > C 1, C > R 1, overlap 8, not run 8 | R > C 1, C > R 2, overlap 8, not run 8 | R > C 1 (−2404147), C > R 1 (−585811843), overlap 2, not run 6 |
     | AFTER | **R > C 1, C > R 4, overlap 13** | R > C 1, C > R 5, overlap 13 | **R > C 1, C > R 2 (−96295483, −585811843), overlap 7** |

     - At certified strength, then, L = 2.0 leans to the CONTRAST (H_lead's direction), 4 to 1 on the registered 18. That is the opposite of the
       registered rule's verdict.
     - At L = 1.0 the rigorous count is R > C in 11/18 pairs (12/19 as sensitivity) and C > R in 0. The records have the larger margin there.
     - Reading: the margin order reverses between L = 1 and L = 2. At L = 2 the near-ceiling records sit at the inert witness (T1-O), while the
       contrasts' certified brackets lie above them. "Near the ceiling" in H_lead's sense holds for margins at L = 2.0 at certified strength in 4
       of 18 pairs (5/19 as sensitivity), and it fails for windows.
   - **T2-struct (same pattern ⇒ same c − ℓ): MISS.** The spread is 0.465 / 0.461 / 0.048 at L = 1.0 / 1.5 / 2.0, against ≤ 10⁻⁴|c|. The cause is the shift
     fallback's differing factors. The identity itself is PROVED; μ_up − ℓ is identical across the pattern.
6. **Fit (COMPUTED).**
   - Large ℓ, OLS on the uncapped fixed cells:
     - L = 1.0: c = 0.923(±0.038)ℓ − 1.60(±0.58), n = 48;
     - L = 1.5: c = 0.854(±0.063)ℓ − 1.98(±0.97), n = 48;
     - L = 2.0, AFTER: **c = 0.986(±0.079)ℓ − 5.95(±1.21)**, n = 48. BEFORE: 1.060(±0.071)ℓ − 6.84(±1.05), n = 40.
   - Tight cells only (shift 0.99 in both parities), L = 1.0: **c = 0.982(±0.024)ℓ − 1.66(±0.38)**, n = 10.
   - μ_up slopes: 1.002 / 0.956 / 0.865.
   - Predictions:
     - slope ∈ [0.9, 1.1]: HIT at 1.0 and 2.0, MISS at 1.5 (biased by the fallback);
     - γ(L) ∈ [G_in − 1, F]: HIT at all three L.
   - **Small ℓ (S):** log c = −κ·2L·T*_K + b, with **κ = 0.694 ± 0.018** (n = 129; 0.78–0.81 per L). The prediction [0.3, 0.9] is a HIT.
   - **L_K:**
     - R: 2.75–3.375; C: 2.5–3.125; G: 2.375–3.0. The prediction [2.25, 4.25] is a HIT.
     - S: 21/43 at 2.0 and 22/43 at 2.25, against the predicted "2.0 in ≥ 90%": a MISS.
7. **Cost: about 3.05 CPU-h of 12.**
   - Cells: 9 123 CPU-s logged. The A1d reruns took 172 s of their 0.5 CPU-h cap.
   - Planning, not logged per cell: about 0.5 h.
   - Disk: 66 MB. No process is running.

## 1. Controls (CERTIFIED; run before every deciding cell)

| control | object, L | result |
|---|---|---|
| K1 | EP5, 2.0 | REFUSED at C9: Rayleigh −1.64251915845250 (even), −1.35396531985994 (odd); m = 865 |
| K1 | EP5, 1.6 | REFUSED at C9: −0.153249779981190 / −0.0258154174872179; m = 201 |
| K2 | F_t (σ₀ = 0.95), 2.0 | even head positive (2.234e−9); odd REFUSED −2.350670408134 (planted zero, odd witness). L = 3.3 infeasible (N_cut ≈ 8.9e8) |
| K3 | K-23, 2.0, rk1 params | 1.92503822808711e−8 ± 2.77e−23 = rk1 exactly |
| K4 | every certified K cell | floor ≤ μ_up: 0 violations |

These ran before AMEND_A1b and are never re-run (bb condition 2).


## 2. Certified table: large ℓ (R = record, C = p_s = 2 contrast, G = generic)

- c(·) is the certified floor of Theorem RK (rk1 §2.2): R_K(g) ≥ c‖g‖² for every complex g ∈ C_c^∞(−L, L).
- `*` marks a cell certified with the AMEND_A1b shift fallback, which gives a looser lower bound.
- L_K is the largest certified window, cost-capped (N_cut ≤ 2000).
- L_ceil is A0 Theorem O's class ceiling, and min L_det is Theorem D over G_η.
- Per-cell records are in out/cells/*/cell.json and out/analysis.json.

| D | grp | ℓ | p_ni | p_s | L_cert | c(L_cert) | c(1.0) | c(1.5) | c(2.0) | L_K | L_ceil | min L_det |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -3163 | G | 8.059 | 7 | 7 | 0.34375 | 7.0931 | 6.1676* | 3.4479* | 2.5714* | 2.625 | 2.0 | 2.998 |
| -10007 | G | 9.211 | 2 | 2 | 0.546875 | 6.9060* | 6.2996* | 5.6527* | 5.2796* | 2.375 | 2.0 | 3.158 |
| -31627 | G | 10.362 | 11 | 11 | 0.6875 | 9.0001 | 8.3140* | 7.9157* | 4.1307* | 2.75 | 2.25 | 3.290 |
| -45208 | R | 10.719 | 2 | 47 | 0.796875 | 8.5825* | 8.7101 | 7.3739* | 4.1225* | 2.75 | 2.25 | 3.327 |
| -45247 | C | 10.720 | 2 | 2 | 0.796875 | 8.7901* | 8.7142 | 7.8128* | 4.1328* | 2.75 | 2.25 | 3.327 |
| -77683 | R | 11.260 | 47 | 47 | 0.796875 | 9.6970 | 9.1434* | 7.6163* | 4.6491* | 2.875 | 2.25 | 3.379 |
| -77687 | C | 11.260 | 2 | 2 | 0.796875 | 8.7018* | 8.3532* | 8.0584 | 4.2158* | 2.5 | 2.25 | 3.379 |
| -85507 | R | 11.356 | 37 | 61 | 0.796875 | 9.7930 | 9.2319* | 7.7044* | 4.7142* | 2.875 | 2.25 | 3.388 |
| -85607 | C | 11.358 | 2 | 2 | 0.796875 | 8.7997* | 8.4507* | 8.2272 | 7.2608* | 2.625 | 2.25 | 3.388 |
| -100003 | G | 11.513 | 11 | 11 | 0.796875 | 9.9496 | 9.3768* | 9.0193* | 4.8230* | 2.75 | 2.25 | 3.402 |
| -121972 | R | 11.712 | 2 | 67 | 0.796875 | 9.4907* | 9.7028 | 8.3651* | 4.6690* | 2.875 | 2.25 | 3.420 |
| -122039 | C | 11.712 | 2 | 2 | 0.796875 | 9.1590* | 5.9551* | 7.5316* | 4.7761* | 2.5 | 2.25 | 3.420 |
| -261627 | R | 12.475 | 3 | 71 | 0.96875 | 11.3096 | 11.3036 | 8.4863* | 7.0478* | 3.0 | 2.5 | 3.486 |
| -261631 | C | 12.475 | 2 | 2 | 0.96875 | 10.2642* | 9.2831* | 7.7279* | 5.9226* | 2.5 | 2.5 | 3.486 |
| -316243 | G | 12.664 | 17 | 17 | 0.96875 | 10.4466* | 10.4374* | 9.0359* | 9.0607* | 2.875 | 2.5 | 3.501 |
| -424708 | R | 12.959 | 2 | 73 | 0.96875 | 11.0725 | 10.9516 | 9.6128* | 7.3162* | 3.125 | 2.5 | 3.524 |
| -424727 | C | 12.959 | 2 | 2 | 0.96875 | 10.0966* | 10.0619* | 9.3093* | 5.5299* | 2.625 | 2.5 | 3.524 |
| -656755 | R | 13.395 | 5 | 79 | 0.96875 | 11.1419* | 11.1410* | 10.5947* | 8.4581* | 3.0 | 2.5 | 3.558 |
| -656783 | C | 13.395 | 2 | 2 | 0.96875 | 10.5361* | 10.5010* | 9.8377* | 5.7423* | 2.5 | 2.5 | 3.558 |
| -1000003 | G | 13.816 | 13 | 13 | 1.03125 | 11.4877* | 11.4966* | 11.2601* | 10.4568* | 3.0 | 2.5 | 3.589 |
| -1333963 | R | 14.104 | 53 | 53 | 1.09375 | 11.7324* | 11.7615* | 10.2253* | 8.9254* | 3.125 | 2.5 | 3.610 |
| -1333967 | C | 14.104 | 2 | 2 | 1.09375 | 10.9660* | 11.1901* | 9.9748* | 6.4676* | 2.625 | 2.5 | 3.610 |
| -2404147 | R | 14.693 | 61 | 61 | 1.140625 | 12.2555* | 12.3026* | 10.7655* | 9.4884* | 3.125 | 2.5 | 3.651 |
| -2404151 | C | 14.693 | 2 | 2 | 1.140625 | 11.0244* | 11.3688* | 7.2300* | 5.9912* | 2.875 | 2.5 | 3.651 |
| -3162283 | G | 14.967 | 7 | 7 | 1.1875 | 12.5325* | 12.5541* | 12.1796* | 6.9108* | 2.75 | 2.5 | 3.669 |
| -10000019 | G | 16.118 | 3 | 3 | 1.234375 | 8.0690* | 13.1030* | 7.9608* | 7.0106* | 2.75 | 2.75 | 3.742 |
| -20950603 | R | 16.858 | 67 | 67 | 1.28125 | 13.2640* | 14.2881* | 12.7508* | 11.6687* | 3.125 | 2.75 | 3.785 |
| -20950639 | C | 16.858 | 2 | 2 | 1.28125 | 12.5732* | 13.2922* | 11.8621* | 8.2611* | 2.75 | 2.75 | 3.785 |
| -31622779 | G | 17.269 | 5 | 5 | 1.28125 | 8.1958* | 14.3306* | 8.0310* | 7.3085* | 2.75 | 2.75 | 3.808 |
| -35230603 | R | 17.377 | 41 | 83 | 1.296875 | 13.7114* | 14.7639* | 13.2272* | 12.3595* | 3.125 | 2.75 | 3.814 |
| -35230607 | C | 17.377 | 2 | 2 | 1.296875 | 13.7879* | 13.1781* | 13.4415* | 13.0841* | 2.75 | 2.75 | 3.814 |
| -36254563 | R | 17.406 | 71 | 71 | 1.3125 | 13.7094* | 14.7902* | 13.2534* | 12.2214* | 3.125 | 2.75 | 3.815 |
| -36254767 | C | 17.406 | 2 | 2 | 1.3125 | 13.8973* | 15.3914 | 13.5216* | 12.0322* | 2.75 | 2.75 | 3.815 |
| -51599563 | R | 17.759 | 73 | 73 | 1.359375 | 13.9363* | 15.1130* | 13.5768* | 12.5772* | 3.125 | 2.75 | 3.835 |
| -51599567 | C | 17.759 | 2 | 2 | 1.359375 | 13.8780* | 13.5286* | 13.6498* | 8.3839* | 2.875 | 2.75 | 3.835 |
| -80149435 | R | 18.199 | 5 | 89 | 1.40625 | 14.9082* | 15.5439* | 14.6479* | 12.8796* | 3.125 | 2.75 | 3.858 |
| -80149519 | C | 18.199 | 2 | 2 | 1.40625 | 14.2127* | 14.5339* | 8.6366* | 13.8335* | 3.0 | 2.75 | 3.858 |
| -96295483 | R | 18.383 | 83 | 83 | 1.40625 | 14.3972* | 15.6837* | 14.1482* | 13.2068* | 3.25 | 2.75 | 3.868 |
| -96295543 | C | 18.383 | 2 | 2 | 1.40625 | 14.0872* | 16.3677 | 13.7839* | 13.8761* | 3.125 | 2.75 | 3.868 |
| -100000007 | G | 18.421 | 2 | 2 | 1.40625 | 15.0223* | 14.1579* | 14.8999* | 13.3886* | 2.875 | 2.75 | 3.870 |
| -114148483 | R | 18.553 | 89 | 89 | 1.40625 | 14.5527* | 15.8393* | 14.3040* | 13.3785* | 3.25 | 2.75 | 3.876 |
| -114148511 | C | 18.553 | 2 | 2 | 1.40625 | 14.3825* | 13.9014* | 14.2377* | 8.2103* | 2.875 | 2.75 | 3.876 |
| -154962808 | R | 18.859 | 2 | 97 | 1.421875 | 15.7983* | 16.8930 | 15.7891* | 13.9192* | 3.25 | 2.75 | 3.892 |
| -154962823 | C | 18.859 | 2 | 2 | 1.421875 | 14.4732* | 16.8431 | 14.2192* | 13.8768* | 3.125 | 2.75 | 3.892 |
| -269497867 | R | 19.412 | 107 | 107 | 1.46875 | 15.1810* | 16.6244* | 15.0902* | 14.2462* | 3.25 | 3.0 | 3.920 |
| -269497903 | C | 19.412 | 2 | 2 | 1.46875 | 15.6528* | 17.3961 | 15.6330* | 9.0182* | 3.0 | 3.0 | 3.920 |
| -585811843 | R | 20.189 | 109 | 109 | 1.484375 | 15.8472* | 17.3335* | 15.8005* | 15.0318* | 3.375 | 3.0 | 3.957 |
| -585811871 | C | 20.189 | 2 | 2 | 1.484375 | 15.7500* | 15.4141* | 15.7206* | 15.2254* | 3.125 | 3.0 | 3.957 |

## 3. Certified table: S (h ≤ 3, |D| ≤ 907; Theorem C is vacuous). `*` marks the shift fallback

| D | h | ℓ | c(1.0) | c(1.5) | c(2.0) | L_K | min L_det | η₀ (D0) |
|---|---|---|---|---|---|---|---|---|
| -3 | 1 | 1.099 | 8.272e-08 | 6.596e-18 | 7.03e-35 | 2.0 | — | 0.005 |
| -4 | 1 | 1.386 | 4.576e-06 | 1.753e-14 | 2.303e-29 | 2.0 | — | 0.005 |
| -7 | 1 | 1.946 | 0.0016 | 1.379e-09 | 1.782e-20 | 2.0 | — | 0.005 |
| -8 | 1 | 2.079 | 0.0105* | 2.038e-08 | 1.534e-18 | 2.0 | — | 0.005 |
| -11 | 1 | 2.398 | 0.0875* | 4.483e-06 | 1.193e-14 | 2.0 | — | 0.005 |
| -15 | 2 | 2.708 | 0.1836 | 7.479e-05 | 6.583e-12 | 2.0 | 3.802 | 0.25 |
| -19 | 1 | 2.944 | 0.9352 | 0.0041 | 1.334e-09 | 2.0 | 2.172 | 0.375 |
| -20 | 2 | 2.996 | 0.7182 | 0.0036* | 2.412e-09 | 2.0 | 2.442 | 0.39 |
| -23 | 3 | 3.135 | 0.2632 | 0.0064* | 1.982e-08 | 2.0 | 2.059 | 0.425 |
| -24 | 2 | 3.178 | 1.0056* | 0.0255 | 1.014e-07 | 2.0 | 2.205 | 0.435 |
| -31 | 3 | 3.434 | 1.0358* | 0.0539* | 5.28e-07 | 2.0 | 1.901 | 0.47000000000000003 |
| -35 | 2 | 3.555 | 1.5908* | 0.2485* | 1.288e-05 | 2.0 | 1.590 | 0.48 |
| -40 | 2 | 3.689 | 2.0989 | 0.4349 | 0.0001637 | 2.0 | 1.944 | 0.485 |
| -43 | 1 | 3.761 | 2.0029 | 0.5829 | 0.0006789 | 2.0 | 2.059 | 0.49 |
| -51 | 2 | 3.932 | 1.1829* | 0.9162* | 0.0043 | 2.0 | 1.587 | 0.495 |
| -52 | 2 | 3.951 | 2.0255 | 0.8115 | 0.0015 | 2.0 | 1.641 | 0.495 |
| -59 | 3 | 4.078 | 1.6964* | 0.8953* | 0.0083 | 2.0 | 1.425 | None |
| -67 | 1 | 4.205 | 2.4478 | 1.4633* | 0.0381 | 2.25 | 1.751 | None |
| -83 | 3 | 4.419 | 1.6628* | 1.8358 | 0.0845 | 2.0 | 1.472 | None |
| -88 | 2 | 4.477 | 2.4899 | 1.7937 | 0.1804 | 2.25 | 1.618 | None |
| -91 | 2 | 4.511 | 2.5074* | 1.6455* | 0.2387 | 2.0 | 1.681 | None |
| -107 | 3 | 4.673 | 1.8769* | 1.2983* | 0.4171 | 2.0 | 1.896 | None |
| -115 | 2 | 4.745 | 2.9608* | 1.8404* | 0.6182 | 2.25 | 1.965 | None |
| -123 | 2 | 4.812 | 3.6716 | 1.7888* | 0.9417* | 2.25 | 2.022 | None |
| -139 | 3 | 4.934 | 1.6390* | 1.6836 | 0.5651 | 2.0 | 2.110 | None |
| -148 | 2 | 4.997 | 3.0113 | 1.7226* | 0.9591 | 2.25 | 2.150 | None |
| -163 | 1 | 5.094 | 3.3285* | 2.1887 | 0.4878* | 2.25 | 2.207 | None |
| -187 | 2 | 5.231 | 3.4846* | 2.8372* | 1.9929* | 2.25 | 2.278 | None |
| -211 | 3 | 5.352 | 1.9229* | 1.7490* | 1.7281 | 2.25 | 2.334 | None |
| -232 | 2 | 5.447 | 3.4570 | 2.1300 | 1.0035 | 2.25 | 2.374 | None |
| -235 | 2 | 5.460 | 3.6921* | 3.4144* | 1.7172* | 2.25 | 2.379 | None |
| -267 | 2 | 5.587 | 4.4431 | 2.1042* | 1.5881 | 2.25 | 2.428 | None |
| -283 | 3 | 5.645 | 3.8956* | 2.5900* | 1.9415* | 2.25 | 2.450 | None |
| -307 | 3 | 5.727 | 3.9763* | 3.0622* | 2.2828* | 2.25 | 2.478 | None |
| -331 | 3 | 5.802 | 2.1908* | 1.8658* | 1.7694 | 2.25 | 2.503 | None |
| -379 | 3 | 5.938 | 2.2700* | 1.6021* | 1.9332* | 2.25 | 2.546 | None |
| -403 | 2 | 5.999 | 4.2213* | 3.3105* | 1.9350* | 2.25 | 2.565 | None |
| -427 | 2 | 6.057 | 4.2948* | 3.9877* | 2.7024* | 2.25 | 2.582 | None |
| -499 | 3 | 6.213 | 2.4291* | 2.2208* | 2.2299* | 2.25 | 2.626 | None |
| -547 | 3 | 6.304 | 4.5249* | 3.1774* | 2.2411* | 2.25 | 2.650 | None |
| -643 | 3 | 6.466 | 4.6815* | 2.4791* | 1.5973* | 2.25 | 2.691 | None |
| -883 | 3 | 6.783 | 4.9970* | 4.2515* | 2.0706* | 2.25 | 2.763 | None |
| -907 | 3 | 6.810 | 5.0219* | 4.3764* | 2.1995* | 2.25 | 2.769 | None |

## 4. T1, T2, T3: detail

**T1** (out/analysis.txt):
- All 49 T1 cells are certified.
- −45208 and −121972 are certified after AMEND_A1b; the run-1 copies are in out/cells_run1/.
- −3163 is certified after AMEND_A1d (crashed copies are in out/cells_crash/ and out/cells_crash2/).

**T1-O:**
- 28/28 floors are ≤ ℓ − G_lo^inert(L).
- At L = 2.0 the 8 records with p_ni ≥ 61 sit 0.14–0.19 below that value.

**T2: the pairs at L = 2.0, AFTER the A1d reruns**

† |Δℓ| = 1.17e−3, outside the registered tolerance. This pair counts as sensitivity only (bb R-1). The margin columns are NOT ROBUST (bb R-2).

| R (p_ni) | C | floor R / μ_up R | floor C / μ_up C | rigorous | registered (floor vs floor) | L_K R / C |
|---|---|---|---|---|---|---|
| −45208 (2) | −45247 | 4.123 / 5.586 | 4.133 / 8.606 | overlap | C > R | 2.75 / 2.75 |
| −77683 (47) | −77687 | 4.649 / 6.511 | 4.216 / 8.164 | overlap | R > C | 2.875 / 2.5 |
| −85507 (37) † | −85607 | 4.714 / 6.606 | 7.261 / 9.061 | C > R | C > R | 2.875 / 2.625 |
| −121972 (2) | −122039 | 4.669 / 6.296 | 4.776 / 6.866 | overlap | C > R | 2.875 / 2.5 |
| −261627 (3) | −261631 | 7.048 / 7.367 | 5.923 / 7.323 | overlap | R > C | 3.0 / 2.5 |
| −424708 (2) | −424727 | 7.316 / 7.544 | 5.530 / 8.086 | overlap | R > C | 3.125 / 2.625 |
| −656755 (5) | −656783 | 8.458 / 8.748 | 5.742 / 8.595 | overlap | R > C | 3.0 / 2.5 |
| −1333963 (53) | −1333967 | 8.925 / 9.120 | 6.468 / 9.147 | overlap | R > C | 3.125 / 2.625 |
| −2404147 (61) | −2404151 | 9.488 / 9.661 | 5.991 / 9.271 | **R > C** | R > C | 3.125 / 2.875 |
| −20950603 (67) | −20950639 | 11.669 / 11.826 | 8.261 / 12.294 | overlap | R > C | 3.125 / 2.75 |
| −35230603 (41) | −35230607 | 12.359 / 12.561 | 13.084 / 13.401 | **C > R** | C > R | 3.125 / 2.75 |
| −36254563 (71) | −36254767 | 12.221 / 12.375 | 12.032 / 13.253 | overlap | R > C | 3.125 / 2.75 |
| −51599563 (73) | −51599567 | 12.577 / 12.728 | 8.384 / 12.852 | overlap | R > C | 3.125 / 2.875 |
| −80149435 (5) | −80149519 | 12.880 / 13.039 | 13.834 / 15.586 | **C > R** | C > R | 3.125 / 3.0 |
| −96295483 (83) | −96295543 | 13.207 / 13.352 | 13.876 / 16.414 | **C > R** | C > R | 3.25 / 3.125 |
| −114148483 (89) | −114148511 | 13.379 / 13.522 | 8.210 / 13.892 | overlap | R > C | 3.25 / 2.875 |
| −154962808 (2) | −154962823 | 13.919 / 15.090 | 13.877 / 14.479 | overlap | R > C | 3.25 / 3.125 |
| −269497867 (107) | −269497903 | 14.246 / 14.381 | 9.018 / 16.510 | overlap | R > C | 3.25 / 3.0 |
| −585811843 (109) | −585811871 | 15.032 / 15.157 | 15.225 / 15.790 | **C > R** | C > R | 3.375 / 3.125 |

**The 8 A1d contrast cells** (all CERTIFIED; β_min at its 1.05·μ_up level; none β-capped):

| cell | shift factors (even / odd) |
|---|---|
| −20950639 | 0.99 / 0.5 |
| −35230607 | 0.99 / 0.9 |
| −36254767 | 0.9 / 0.9 |
| −51599567 | 0.99 / 0.5 |
| −80149519 | 0.9 / 0.9 |
| −96295543 | 0.9 / 0.99 |
| −114148511 | 0.99 / 0.5 |
| −269497903 | 0.9 / 0.5 |

The odd floors at factor 0.5 (8.2–9.0) sit far below the even floors (12.1–15.2). That is the looseness that drives the registered rule.

**T3:**
- No hit. The gaps min L_det − L_K run from 0.373 (−3163) to about 0.58–0.67 for the largest |D|:
  - −585811843: 3.957 − 3.375 = 0.582;
  - −269497867: 3.920 − 3.25 = 0.670.
- Theorem G's 1.80 is the gap against the CLASS law. Field-specific certificates close about 1.1–1.4 of it, not all of it.

## 5. Scoring against KT-RK2 §4

| item | status |
|---|---|
| 0 | No exclusion statement. The per-field T3-cal overlaps (S) are calibration, Corollary-D0 strength, conditional on (Iso_K). |
| 1 | Every cell is CERTIFIED or labelled COMPUTED. Fallback cells are labelled. |
| 2 | NOT met, and not claimed. Every result is per field (calibration). L_K is cost-capped, not a law. |
| 3 | No χ-twisted input. Λ_K ≥ 0 enters the one joint Schur bound on P^K (rk_schur); the Euler-product step is named. No R_ζ/R_χ split. |
| 4 | Theorem D's law values are used as A0 proved them, under (Iso_K). Not re-derived. |
| 5 | EP5 refused above L*. F_t refused (odd sector). rk1 replay. K4 everywhere. |
| 6 | Nothing claimed beyond per-field windows, so consistent with Siegel / DH / CI. |
| 7 | bb: PASS (CONFIRMED), REVIEW_A1_FINAL edb5554a. Nothing leaves the team without the user's word. |

**Gate: NO.** The recordable findings below are CERTIFIED and per field. They rest on the windows, T1/T1-O, K4 and T3; the T2 margin verdicts are NOT
ROBUST and are not record-facing (bb R-2).
- (a) Actual fields certify beyond Theorem O's class ceiling: L_K − L_ceil ≥ 0.25 for all 10 p_ni ≥ 47 records. This is consistent with Corollary O′:
  every such window has e^{2L} > p_ni.
- (b) No certified window reached Theorem D's detection law. The smallest gap is 0.373.
- (c) At L = 2 the near-ceiling records' margins sit within 0.14–0.19 of Theorem O's inert witness.

(Derived sign lost): no sign mechanism is proposed, so neither (i) nor (ii) applies. Finding (c) shows the inert-pattern margin is pole-limited,
as A0 §8(ii) says.


## 6. OPEN (nothing below has been run)

1. **Tight floors.** The est-based shift (6 inverse-iteration steps) misjudges λ_min:
   - it overshoots, giving pivot failures;
   - or, through the fallback, it gives floors loose by up to 2×.

   Re-certifying with c from a converged estimate would settle T2's margin clause and the T2-struct MISS. Examples: c = 0.98 × the
   dense-eig midpoint, or bisection on c. Each is a new rule and needs an AMEND.
2. **T3 beyond the cap.** A probe at L_det_min needs N_cut ≥ 4·10⁴: the operator wall exp((λ_K − ℓ + 3.7)/2) of Theorem RK. Reaching it
   needs a sharper wall, for example a second Schur bound on the high band or a banded head, not more CPU.
3. **The S margin law,** κ = 0.69, is COMPUTED. Its link to T*_K = 2πe^L/√|D| (the Landau density) is heuristic.
4. **The margin reversal between L = 1 and L = 2** (records larger at 1.0 rigorously; contrasts larger at 2.0 in 5 of 6 decided pairs) is
   unexplained. A natural reading: at L = 2 the records are exactly R_inert, pinned at Theorem O's witness.

## 7. Files (rk2/A/a1/; md5, first 8 characters)

**Pre-registration and binding documents:**
- PREREG_A1.md 17fc4be5
- PREREG_AMEND_A1.md 2c65aaa1
- PREREG_AMEND_A1b.md 63b622b6
- PREREG_AMEND_A1c.md 4d6f3d30
- PREREG_AMEND_A1d.md eaa36e70
- REVIEW_A1_STOP.md f9b04956 (bb)

**Family and laws:**
- a1_family.json 14366875
- a1_family_amend.json 43b6d1e6
- out/laws.json 5ea85a02 (run-1 copy: laws_run1_e80c33ea.json)

**Scripts (scripts/):**
- Copied unchanged from rk1: rk_fz 8ee87062, rk_bchol af042ed1, rk_schur c71451bb, mkparams 57ea06fd, plan_ops 5eefedca, y1copy/.
- Copied and changed: rk_objects 5879a7dd (general D, V3 sieve, FT95).
- Written for A1:
  - a1_design de278f1f
  - a1_cell f86e9b72 (A1d; earlier versions: out/a1_cell_run1_cfb58064.py, then 40558861 for A1b/A1c)
  - a1_muup cc88975e
  - a1_laws dd112c0e
  - a1_queue bb0fe091
  - a1_analyze 1c80caf1

**Outputs (out/):**
- ctl/ (controls)
- cells/*/cell.json (about 420 cells)
- cells_run1/, cells_overcap/, cells_crash/, cells_crash2/, cells_killed/ (superseded or stopped cells, kept)
- queue_*.log
- STOP_run1.txt, STOP_run2.txt
- analysis.txt 98813d9a (AFTER); analysis_before_A1d_4944d449.txt (BEFORE); analysis.json
- table_large.md 0019b10d, table_small.md 3c264d50

**Pre-edit memos:** MEMO_5c34b07e.md, MEMO_4bb7bcb2.md

# REVIEW_REC1_P35: bb's independent confirmation of range (3) at N = 3500

2026-11-03. **AI review by bb, NOT an operator read-back.** Everything bb ran used copies in bb's scratch directory (bbrec1p35/),
writing only there. No team file other than this one was written.

## Verdict: CONFIRMED. Range (3) at N = 3500 is complete: no field with h ≤ 3500 has 2⁴⁰ ≤ |D| ≤ ⌊e^{35.0131}⌋

| check | result |
|---|---|
| run files | all 33 md5s of p3/P35_RUNS_MD5S.txt (96f41ee3) recomputed by bb: **match** |
| drivers | runs_p35_A_driver.log and _B_driver.log end in P35_A_ALL_DONE and P35_B_ALL_DONE (02:26 and 06:47 EST, 11-03) |
| arguments | run_p35_A.sh and run_p35_B.sh, normalised, equal run_a2.sh **except N = 3500**: the same 11 (A, A2, P, Y, threads). run_a2.sh was checked against Jaswal's Table 3 in REVIEW_REC1_A2 |
| build pin | all 11 logs record source **1cdb7437** and binary **69491dc0**, and the binary on disk is 69491dc0 |
| per-run status | all 11 have exit 0, N = 3500, match = 1 (n_treated = direct_count), reaching_step3 = step3_certified, leftover 0 and 0 leftover lines |
| output integrity | every p35_*.out matches the out_md5 its log records |
| step (iii) | **920 101** on [2⁴⁰, 2⁴¹), **12 528** on [2⁴¹, 2⁴²) and **5** on [2⁴², 2⁴³), all certified; 0 in the other eight intervals |
| tiling | the intervals are contiguous from 2⁴⁰ to A2 = 1 606 926 912 624 721 = ⌊e^{35.0131}⌋ + 1 (exclusive), the exact (3)/(4) boundary |
| total treated | 535 275 800 332 314 = Jaswal's total, as at N = 3000 |
| **cover_check (bb's copy, 8be665e2)** | `--runs p3/runs p35_ 3500` gives **COVER CHECK PASS**, with output **byte-identical** to p3/COVER_CHECK_p35.out (ff7fbbc0). All 14 checks pass, including C1/K3 (0 unsettled) and C2 (n_treated = Jaswal's Table 3 in every interval) |
| **determinism** | bb re-ran p35_00 from a scratch copy of the pinned binary (69491dc0), with the logged command `3500 1099511627776 2199023255552 19 524288 8`. Exit 0; out md5 **4a8cd869… = the record**; reaching_step3 = step3_certified = 920 101, leftover 0 |

## Consequence for the paper (2acf688b)

The classification h ≤ 3500 under (K) now has all four ranges:
- (1) the range-(1) list, which bb confirmed in REVIEW_REC1_R1CHECK: 50 299 869 fields, the largest 3 495 584 467 with h = 3477;
- (2) MJ16's minimum, so h > 7640;
- (3) this run;
- (4) h ≥ 3562.

The three red values may go final.

The §3 bullet "Range (3), coverage at N = 3500 … This check is run when the sieve completes" should now state the result, and it
should drop the red.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Add.1 (2026-11-03): the paper finalised, paper.tex **63ccbaed0d8982d0078f6c94fa597eed**, pdf 0554dd01: PASS

I diffed against paper_pre_final_2acf688b. The edits are exactly the ones listed below, and each matches this review.
- The three values are plain in the abstract and Theorem 1.
- The post-theorem paragraph ("under (K) the three numbers rest on all four ranges … under (H) they do not depend on range (3)")
  is correct.
- The range-(3) paragraph gives the 920 101 / 12 528 / 5 step-(iii) counts, settled, with none above 2⁴³.
- Check 4 reads "The check passes".
- The separate-review item records bb's byte-identical re-run of the first interval.
- The author's-check sentence dates the read-back to 2 November and the confirmation to 3 November, without claiming a
  second read-back.

The only \pending left is the DOI (date line and data paragraph). Release is the user's.

AI review by bb, NOT an operator read-back.

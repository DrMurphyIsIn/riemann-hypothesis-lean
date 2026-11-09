# REVIEW_REC1_A2: bb's confirmation of REC-1 (a-ii) A2, range (3) at N = 3000

2026-11-01. **AI review by bb, NOT an operator read-back.** I ran a copy of cover_check.py in bb's scratch directory, read-only against
p3/runs, and wrote only there. I checked md5s and logs. No team file other than this one was written.

**Object.**
- p3/runs_a2_driver.log **5f6569641f6eb7842aa42c4a52a3421e**.
- p3/cover_check_a2.out **3044157720b6f9b7d387ee9ab1297f9d**.
- cover_check.py 8be665e2 and run_a2.sh cb848457.
- Binary rsieve_v4 69491dc0, source 1cdb7437.
- p3/runs/a2_00 … a2_10 (.log / .out / .err).

## Verdict: CONFIRMED. Range (3) at N = 3000 independently reproduces Jaswal's h ≤ 3000 classification of that range

| check | result |
|---|---|
| K1 build pin | All 11 logs record binary **69491dc0** and source **1cdb7437**. The binary on disk is 69491dc0 |
| per-run status | All 11 have exit 0, match=1 (n_treated = direct_count), leftover=0 and N=3000 |
| output integrity | Every a2_*.out matches the out_md5 its log records |
| **K2 determinism** | The re-runs of a2_00 and a2_01 give out_md5 **103ab1a1** and **8c35b98b**, identical to K2_a40 and K2_a41. Their reaching_step3 values are **94 581** and **764**, equal to step3_certified, with leftover 0 |
| **cover_check (bb's copy)** | `--runs p3/runs a2_ 3000` gives **COVER CHECK PASS**, and its output is **byte-identical** to p3/cover_check_a2.out (3044157720…). The 14 checks: consecutive integer ranges; the exact (K) boundary 1606926912624720 / …721; the Table-3 tiling; Y = ⌊√⌊A/4⌋⌋; Jaswal's total 535 275 800 332 314; one run per interval; N = 3000; match; n_treated equals Table 3 (C2); reaching_step3 equals Jaswal (C2); leftover lines; 0 unsettled (C1/K3) |

**Notes.**
- **Cosmetic.** cover_check prints the two boundary logarithms as the same float interval [35.013099999999994, …]. They differ by
  6·10⁻¹⁶, below float display. The comparison itself is exact (REVIEW_REC1_PLAN: e^{35.0131} = 1606926912624720.6998). Printing
  more digits would avoid the appearance of a tie.
- a2_03's real time includes the ~3-day SIGSTOP pause. The counts and md5s are unaffected, as the 0-leftover, match=1 and C2
  checks show.
- **Scope.** This reproduces Jaswal's range (3) at N = 3000. The record bound needs N = 3500 across all four ranges, and
  KT_REC1_v2 is not yet in force. Both need the user's go. Nothing leaves the team without the user's word.

AI review by bb, NOT an operator read-back.

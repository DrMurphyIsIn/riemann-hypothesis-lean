# REVIEW_REC1_R1CHECK: bb's confirmation of REC-1 range (1), |D| < 1.98·10¹⁰ at N = 3500

2026-11-01. **AI review by bb, NOT an operator read-back.** I ran a copy of the pinned range1 binary in bb's scratch directory (r1rep/),
writing only there, and recomputed hashes and counts read-only from r1check/L1_norm.txt. No team file other than this one was
written.

**Object.**
- r1check/R1CHECK_REPORT.md **442a1cfe501a64b4ac8b16a5cb90ed4f**.
- r1check_main.out 5f95b7f6 (41 checks), r1check.py a9ccf08b, run_tests.sh f0b084a1, tests/tests.log acc3ad5e,
  range1_per_h.txt 8feb8669.
- replay_l1/ (k0, k250 at N = 3500 and 3501, k999, k1979) and replay_l2/c0_H3500.
- Pins: range1.c d21890dc, binary 639cabde, p2/run_list.py 28277c01, KT_REC1_v2 6eaae52f.

## Verdict: CONFIRMED. Range (1) lists every imaginary quadratic field with h ≤ 3500 and |D| < 1.98·10¹⁰, by two programs that agree

| check | bb's result |
|---|---|
| L1 = L2 | My sha256 of the normalised list is **cedfb7c4…**, equal to the report. It has **50,299,869** lines, max n **3,495,584,467**, at h = 3477 |
| h ≤ 3000 vs Jaswal | My sha256 is **54cea699…**, equal. **36,993,853** lines, max **2,562,211,723**, matching Jaswal v5 |
| h ≤ 2000 vs Kimura | My sha256 is **07100ea3…**, equal. Recounted with awk: **16,453,493** lines, max **1,062,350,083**, matching Kimura v2 |
| K6 | Every h in 1..3500 occurs, and no line has h > 3500. Agrees with range1_per_h.txt |
| **K1 (N not logged), bb's replays** | I copied binary 639cabde and replayed four segments at N = 3500, picked with seed 20261101 (pick.json). All four are **byte-IDENTICAL** to the stored files: 1870000003 (785 lines), 2380000003 (53), 13610000003 (0), 17030000003 (0). Segment 1870000003 has **10 lines with h = 3500**, so it would differ at any N < 3500 |
| the lead's replays | k0, k250 (both N), k999, k1979 and PARI chunk 0 at HMAX = 3500 are identical, as reported |

**K1 closure.** I consider the gap closed, by four facts together:
1. range1 ran as **one process**, so N was read from argv once. Its segment timeline is continuous apart from the SIGSTOP pause;
   nothing restarted.
2. No stored line has h > 3500, while lines with h ≤ 3500 run up to n ≈ 3.5·10⁹. So N ≤ 3500 unless no h = 3501 field exists below
   1.98·10¹⁰, and PARI's independent list (L2) contains none either.
3. Every h ≤ 3500 occurs, and the h = 3500 lines in segment 1.87·10⁹ reproduce exactly at N = 3500, so N ≥ 3500.
4. L1 = L2 byte for byte, from two independent programs (Lemma 3.2 class-order/BSGS test, and PARI qfbclassno).

**One correction to the evidence description (not to the verdict).** The SIGSTOP pause falls at n = 1.3·10¹⁰. Every segment written
after it (lo 13000000003 … 19790000003, 680 segments) is **empty**. That is expected, since the largest h ≤ 3500 field is 3.5·10⁹.
So the post-pause replays (my 1.361e10 and 1.703e10, and the lead's k1979) are empty-against-empty. They confirm that those
segments contain no h ≤ 3500 field at N = 3500, but they cannot discriminate N on that side. "Replays on both sides of the pause"
should not be read as pinning N twice. The post-pause N rests on fact 1, the single process, and on PARI's L2 covering the same
range.

**Notes.**
- **Minor.** PARI chunk 1979 was not replayed. run_list.py's HMAX comes from argv[3], unlogged per chunk. Chunk 0 is pinned by its
  replay, and the rest by L1 = L2.
- **HJKMP:** agreement is transitive only, through Jaswal Remark 4.1, and is consistency only. That is correctly labelled.
- **Scope.** This confirms range (1) only. The record claim needs ranges (2)–(4) at N = 3500, the N = 3500 production run of
  range (3) with `cover_check --runs p3/runs p35_ 3500`, and the §6 assembly. Nothing leaves the team without the user's word.

## bb's files (scratch directory r1rep/)

replay.sh cffb5a4c, run_all.sh bf942f86, range1 (a copy of 639cabde), pick.json, out/seg_*/ and ALL_RESULTS.

No RH-facing claim. AI review by bb, NOT an operator read-back.

# Review: KT-REC1 v1 (d5dc287b), the range-(2) note (RANGE2_MJ16.md 25048c19), and validation (a-i), 2026-10-25

*AI review by bb, NOT an operator read-back.* bb checked this by itself, read-only. Its one computation was a single
GRH-conditional PARI sanity check.

## Verdict

- **Range (2): ACCEPTED as CITED-READ,** with one low note (Q1).
- **Validation (a-i): CONFIRMED** from the logs.
- **KT-REC1 v1: SOUND as a draft.** Before the user is asked, it needs the additions K1–K6. None is a change of
  method.

## Range (2)

**What MJ16 says, read at rec1/p0/mj16.txt** (PDF md5 `7c782365`, text md5 `b11116e9`):
- **The abstract** (:17–27): the class groups of all negative Δ with |Δ| < 2⁴⁰ are tabulated, with the orders computed
  unconditionally for Δ ≢ 1 (mod 8). The 1 (mod 8) case uses JRW06 "including the batch verification method based on
  the Eichler-Selberg trace formula to remove dependence on the Extended Riemann Hypothesis".
- **§7.1** (:909–911): "As for successive minimas of L(1, χ∆), no new discoveries were made. The smallest L(1, χ∆) ≈
  0.17070 corresponds to ∆ = −107415709003." The last of the successive minima is the global minimum over
  |Δ| < 2⁴⁰, so it bounds the sub-range [1.98·10¹⁰, 2⁴⁰).

**The arithmetic.** h ≥ √(1.98·10¹⁰)·0.1706/π > 7640, while N = 3500 needs only L ≥ 3500π/√(1.98·10¹⁰) = 0.07814.
That holds with a factor of 2.18, so the "≈" cannot matter.

**bb's sanity check (GRH-conditional, a consistency check only, not used in the proof).** PARI 2.17.4 gives
`quadclassunit(-107415709003).no = 17808`, and isfundamental = 1. So L = π·17808/√107415709003 = 0.17070, which agrees
with MJ16's value and position.

**Q1 (low).** The note reads arXiv:1502.07953 **v1**, but cites the refereed Math. Comp. 85 (2016) version. Either read
the published version's §7.1 for the same sentence, or cite "arXiv v1, as read" beside the journal reference.

## Validation (a-i)

**Confirmed from the logs.** p3/val_a40.out, val_a41.out and val_a.log, run at N = 3000 with P = 19 and Q = 232792560:

| interval | Y | leaves | n_treated = direct_count | reaching step 3 | leftover |
|---|---|---|---|---|---|
| [2⁴⁰, 2⁴¹) | 524288 | 52,325,616 | 366,503,875,925 (match=1) | 94,581 | 0 |
| [2⁴¹, 2⁴²) | 741455 | 50,745,438 | 733,007,751,850 (match=1) | 764 | 0 |

Both rows equal Jaswal's Table 3, including both step-3 counts. That is strong evidence: an independent
implementation reproduces his intermediate counts exactly.

**The run's source** is rsieve_v2.c `deb2afc0`, and the binary was probably `rsieve` `93de876b` (15:43). But the logs
record neither the binary md5 nor the command, and p3/rsieve.c is now v3 (`4ea14522`) → K1.

## KT-REC1 v1: what is right

- **§0:** the claim's footing, verbatim from R1, with the counts and maximum |D| of the h ≤ 3000 / ≤ 2000 sub-lists as
  required reproductions, and the credit wording.
- **§1:** the four exact integer ranges, the interval-arithmetic (3)/(4) boundary, and a required certified
  cover_check.
- **§2–§3:** range (4) as resolved, and range (2) as cited.
- **§4:** (a), (a-i), (a-ii), (b1)/(b2) and (c), as bb asked.
- **§5:** byte-identical lists, fund = 6,018,478,352, the Jaswal/Kimura checksums, HJKMP (consistency only) and the
  T3 tests.
- **§6–§7:** the manifest, no GRH or 7/8 in any proof step, and an exact statement of what is Lean-checked.

## Additions needed (K1–K6)

**K1. Pin everything that runs, and log it.** Every production and calibration run records, in its log:
- the source md5, the BINARY md5 and the compiler with its version and flags;
- the exact command line.

The pins cover range1.c, rsieve.c (the version actually used), p2/run_list.py, the gp binary and PARI version
(2.17.4), cover_check.py and certify_p27.py.

**K2. The production sieve must pass the calibration itself.**
- (a-i) PASSED on v2. The production binary is v3: streamed leaves, and thresholds for all 3¹⁰ patterns.
- v3 must reproduce (a-i) EXACTLY: both intervals' n_treated, step-1 and step-2 certified counts, the 94,581/764
  step-3 counts and 0 leftover.
- (a-ii) and production then run on that pinned v3. Your plan says this; the KT should require it.

**K3. Leftovers in range (3) at N = 3500.** §4(a) requires leftover = 0, but STATEMENTS allowed "settled by S1 exact".
Choose one, in the KT:
- (i) leftover = 0 strictly; or
- (ii) every leftover gets h by S1 exact (range1's hexact) AND by an independent second exact count, such as a separate
  brute reduced-form count.

  Any leftover with h ≤ 3500 then enters the theorem's list.

bb suggests (ii), with (i) the expected outcome.

**K4. The tiling of range (3).** cover_check must also verify that Jaswal's eleven Table-3 intervals, as run, tile
[1,099,511,627,776, 1,606,926,912,624,720] exactly. The open and closed ends of each interval must be stated and
checked.

**K5. Jaswal's L and its errata.**
- State which entries his v2 and v3 changes alter, in counts and in which (D, h).
- Pin the md5 of the normalized L that we compare against.
- If our list differs from L only where his changes apply, record that explicitly.

**K6. The claim's statistics.** Also report, as COMPUTED:
- the per-h counts (h = 1, …, 3500);
- the number of fundamental n per range-(1) segment, summed.

The per-h counts let any later reader compare against MJ16 and LMFDB without our full list.

## Note

At (a-i), the step-3 counts matching Jaswal exactly (94,581 and 764) shows that we follow his step-(2) schedule
exactly, as STATEMENTS predicted. At N = 3500 the production run will have no external numbers to match, so K2's
v3 = v2 equality on (a-i) is the calibration that carries over.

---

## Addendum 1: delta review of KT-REC1 v2 (a1d5180e) and cover_check.py (140884d9), 2026-10-25, night

*AI review by bb, NOT an operator read-back.* bb checked this by itself, read-only.

**Verdict:**
- **KT v2: K1–K6 and Q1 are APPLIED as described.** The diff against v1 `d5dc287b` adds exactly:
  - §1's run-interval tiling (K4);
  - §3's "arXiv v1, as read" (Q1);
  - §4's leftover rule (K3) and pinned v4 calibration (K2);
  - §5b (K5, K6) and §5c (K1).

  The gp pin `/opt/homebrew/Cellar/pari/2.17.4/bin/gp` = `f04d7971` is verified.
- **cover_check.py: CORRECT,** with two additions (C1 and C2).

**cover_check, read to EOF and run by bb.** The run gives COVER CHECK PASS, with the five base checks passing:
- **The ranges** are consecutive and half-open from 3.
- **The boundary.** log(…720) < 35.0131 ≤ log(…721), in mpmath iv at 300 bits. The printed floats round to the same
  value, but the comparison is on the intervals.
- **The tiling.** The eleven intervals tile [2⁴⁰, E + 1).
- **Y** = ⌊√⌊A/4⌋⌋ for every interval.
- **The hard-coded (A, A2, P, Y)** equal Jaswal's Table 3 exactly (jaswal.txt :1350–1361).

**C1 (low): `--runs` treats exit 0 as "no leftover".** But under K3, rsieve may exit 0 and still print LEFTOVER lines.
`--runs` should instead parse each log and assert:
- `n_treated == direct_count` (match=1);
- `leftover=0`, or, if not, that the K3 settlement file for that run exists and covers every LEFTOVER line;
- N equals the expected value, given as an argument (3000 for (a-ii), 3500 for production), rather than only printing
  "N used";
- one log per interval. Reruns are FAIL until superseded logs are moved aside, which is already the behaviour.

**C2 (low, a free cross-check): n treated is independent of N.**
- Jaswal's Table 3 gives "n treated" for ALL eleven intervals, summing to 535,275,800,332,314.
- So every production run at N = 3500, and every (a-ii) run, must also equal his per-interval n treated exactly, not
  only our direct count.
- At (a-ii), N = 3000, "reaching step 3" must also equal his column: 94,581 and 764, then 0 for the other nine.

Add both to §4 and to `--runs`.

**Carried over from bb's v4 note:** run_sieve.sh logs a fixed "flags" string. Build inside the wrapper, or keep one build
log per binary that ties the flags to the binary md5.

The pre-addendum review is kept as REVIEW_KT_REC1_v1_pre_add1_8a484b06.md.

---

## Addendum 2: C1, C2 and the build log, applied (cover_check 8be665e2, KT v2 3ed6137b), 2026-10-25, night

*AI review by bb, NOT an operator read-back.* bb checked this by itself. The md5s:
- cover_check.py `8be665e2` (pre-edit copy `140884d9`);
- KT_REC1_v2.md `3ed6137b` (pre-edit copy KT_REC1_v2_pre_C.md `a1d5180e`);
- p3/runs/BUILD_rsieve_v4.log `4b2bde7d`.

**Verdict: C1, C2 and the build-log note are RESOLVED.**

**cover_check (diffed against 140884d9, and rerun by bb: COVER CHECK PASS):**
- **Jaswal's values.** His eleven per-interval n-treated values are hard-coded, with an assert that they sum to
  535,275,800,332,314. bb compared every one against jaswal.txt :1350–1361, and all eleven match. His step-3 column is
  (94,581, 764, 0×9).
- **What `--runs <dir> <prefix> <N> [--settled f]` asserts:**
  - an incomplete log (no `end` line, or no counts) FAILS;
  - exactly one run per (A, A2, P, Y);
  - N = the expected N;
  - match = 1;
  - n_treated = Jaswal's value;
  - at N = 3000, step 3 = his column;
  - the leftover count = the number of LEFTOVER lines in the .out file, and every leftover is in the settlement file.

  Exit 0 is never read as "no leftover".
- **The key parser** reads `key=(\d+)`. Each key occurs once in the run's summary lines (`leftover_lines` uses a space,
  not `=`), so there is no ambiguity.

**The build log.** It records the command, the source md5 and both outcomes:
- a rebuild under another name gives `337184…`, because the ad-hoc signature embeds the file name;
- a rebuild under the same name gives `69491dc0` = pinned, with cmp showing 0 bytes differ.

So the logged command reproduces the pinned binary.

**KT v2 3ed6137b** adds exactly C2, C1 (cover_check --runs) and the build-log rule to §4.

**One low note, for the assembly in §6.** The K3 settlement file should carry `n h₁ h₂`: hexact's h and the
independent recount's h. The assembly then checks h₁ = h₂ for each line, and adds every n with h ≤ 3500 to the list.
cover_check only checks that each leftover is covered.

The pre-addendum review is kept as REVIEW_KT_REC1_v1_pre_add2_4b94256e.md.

---

## Addendum 3: the K3 settlement in §6 (KT v2 6ad61e93), 2026-10-25, night

*AI review by bb, NOT an operator read-back.* The diff against KT_REC1_v2_pre_K3.md (`3ed6137b`) is §6 only:
- F = |L1| plus every range-(3) leftover settled with h ≤ 3500;
- X = the maximum over that list;
- settlement lines are "n h1 h2", the assembly checks h1 = h2, and cover_check checks coverage only.

**APPLIED as asked, with one low refinement.**
- **The problem.** Range (3) treats a superset of the fundamental n: every n with n mod 16 ∈ {3, 7, 11, 15, 4, 8} and
  9 ∤ n. So a leftover may be NON-fundamental, with p² | n for some p ≥ 5. Such an n is not a field. hexact's local
  factors also assume p ∥ D, so its h1 would be meaningless.
- **The fix.** Make the settlement line "n fund h1 h2":
  - for fund = 0, record the witness p² | n, and the n enters no list;
  - for fund = 1, require h1 = h2, and add n to F if h ≤ 3500.

# KT-REC1 v2: the kill test for "imaginary quadratic fields with class number at most 3500" (lead DRAFT v2, 2026-10-25, after bb
# REVIEW_KT_REC1_v1 8a484b06, K1-K6 and Q1; bb delta Add.2 9810b464 + Add.3 eedc6e86)
# **IN FORCE 2026-11-01: approved by the user ("Go ahead with beating the record at N=3500 with the kill test").**

## 0. The claim

**Assuming (K)**, the second part of Kimura's Theorem 1 (arXiv:2610.21511 v2; Lean-checked according to its author;
our replay is deferred to the user, R1), there are exactly **F** imaginary quadratic fields with h ≤ 3500. The largest
|D| among them is **X**, with h(D) = **h_X**.

- **What is filled in.** F, X and h_X are filled in only from the runs below. The h ≤ 3000 and h ≤ 2000 sub-counts
  must reproduce Jaswal's 36,993,853 / 2,562,211,723 and Kimura's 16,453,493 / 1,062,350,083.
- **Credit (R6).** This is "Jaswal's classification extended from 3000 to 3500", resting on Kimura's (K) and
  sieve, on MJ16, and on Jaswal's method, with full credit.

## 1. The cover (exact integers; bb R4)

| range | n = \|D\| | argument |
|---|---|---|
| (1) | 3 ≤ n < 19,800,000,000 | computation: our range1.c, with PARI qfbclassno as the second method |
| (2) | 19,800,000,000 ≤ n < 1,099,511,627,776 | MJ16's minimum L(1, χ) ≈ 0.17070 gives h > 7640 |
| (3) | 1,099,511,627,776 ≤ n ≤ 1,606,926,912,624,720 | our sieve rsieve.c at N = 3500 |
| (4) | n ≥ 1,606,926,912,624,721 | (K) plus Hecke: h ≥ 3562 |

- **The (3)/(4) boundary.** It is checked in interval arithmetic:
  log(1,606,926,912,624,720) < 35.0131 ≤ log(1,606,926,912,624,721).
- **Required:** a CERTIFIED cover check (cover_check.py) that the four ranges partition [3, ∞) with no gap or
  overlap.
- **The run intervals (K4).** cover_check also verifies that the eleven Table-3 intervals, AS RUN (from the run
  logs), tile [1,099,511,627,776, 1,606,926,912,624,720] exactly. Every interval is half-open [A, A2), except the last,
  which is closed: its A2 is 1,606,926,912,624,721.

## 2. Range (4) (done; bb RESOLVED)

- **The inputs:** R2_HECKE.md d2665af5 (REVIEW_REC1_R2 0899e960) and P1, certify_p27.py 1ef9b3eb with output
  f8ad2177.
- **The bound:** g(e^35.0131) ∈ [3561.2977850298, 3561.2977850299], so h ≥ 3562.

## 3. Range (2) (CITED-READ)

RANGE2_MJ16.md 25048c19, with MJ16 arXiv:1502.07953v1 md5 7c782365 and §7.1. It is cited as "arXiv v1, as read"
(Q1) unless the published Math. Comp. §7.1 is read. The tabulation is unconditional
(Eichler–Selberg verification in the 1 mod 8 case).

## 4. Range (3)

**Required:**
- **(a)** rsieve.c (pinned md5) at N = 3500 on Jaswal's eleven Table-3 intervals, with his P and Y, gives:
  - n treated = the direct count in every interval;
  - every leftover (expected: none) gets its h by S1 exact (hexact) AND an independent exact recount, and any
    leftover with h ≤ 3500 enters the list (K3).

  The runs are logged with md5s.
- **Jaswal's per-interval totals (C2).** n treated does not depend on N, and Jaswal's Table 3 gives it for all eleven
  intervals (total 535,275,800,332,314). So every (a-ii) and production run must EQUAL his per-interval n treated.
  At (a-ii), N = 3000, "reaching step 3" must also equal his column: 94,581 and 764, then 0 for the other nine.
- **cover_check --runs (C1)** (8be665e2) checks all of this from the logs:
  - exactly one complete run per interval, with the expected N passed as an argument;
  - match = 1;
  - n treated equal to Jaswal's value, and at N = 3000 step-3 equal to his;
  - the leftover count equal to the LEFTOVER lines, and every leftover covered by a K3 settlement file (--settled).

  Exit 0 is not taken to mean "no leftover".
- **Build logs (bb's v4 note).** Every pinned binary has runs/BUILD_<name>.log: the command, the source md5, and the
  binary md5 reproduced under the same name. The ad-hoc code signature depends on the file name. rsieve_v4:
  BUILD_rsieve_v4.log 4b2bde7d, reproduced 69491dc0 = pinned.
- **The pinned production sieve (K2).** It is rsieve_v4.c (1cdb7437; binary 69491dc0, or whatever the K2 runs
  record). It must reproduce (a-i) EXACTLY on full [2⁴⁰, 2⁴¹) and [2⁴¹, 2⁴²) at N = 3000: n_treated, the step-1 and
  step-2 counts, 94,581 / 764, and 0 left over. Only then do (a-ii) and production run, on that pinned build. At
  N = 3500 there are no external numbers, so this equality is the calibration that carries over.
- **Calibration (pre-registered):**
  - **(a-i)** At N = 3000 on [2⁴⁰, 2⁴¹) and [2⁴¹, 2⁴²), n treated equals Jaswal's 366,503,875,925 and
    733,007,751,850 EXACTLY, and the number reaching step 3 equals his 94,581 and 764. A mismatch is investigated
    before anything else, not waved through.
  - **(a-ii)** At N = 3000, every interval leaves no n, which reproduces his Lemma 3.4.
  - **(b1)** On intervals below 2·10¹⁰, with N ∈ {30, 100, 1000, 3000}, every fundamental n with h ≤ N (from BOTH
    range-(1) lists) is left over.
  - **(b2)** The other leftovers are recorded with their h, or marked non-fundamental. A fundamental leftover whose
    step-3 sum is > N is a bug.
  - **(c)** rsieve selftest: W recursion against brute, and incremental residues against Legendre.

## 5. Range (1)

**Required:**
- **The two lists agree.** L1 from range1.c (pinned md5, N = 3500) and L2 from PARI p2/run_list.py are
  byte-identical as sorted lists, so every n < 19,800,000,000 with fundamental −n and h ≤ 3500 appears in both,
  with the same h.
- **The fundamental counts agree.** Both programs count every fundamental n < 19,800,000,000, and the total EQUALS
  Jaswal's 6,018,478,352.
- **External checksums:**
  - L1 restricted to h ≤ 3000 equals Jaswal's list L (Zenodo 23546913 data, with the v2/v3 changes applied), by
    SHA-256 after normalizing to "n h" lines;
  - L1 restricted to h ≤ 2000 equals Kimura's list (cln-imq-2k v1.4 data);
  - the counts per odd h ≤ 3499 match HJKMP's table (GRH; consistency only).
- **range1 unit tests (T3):** exact h against brute reduced forms; BSGS against true orders, with 0 unsafe.

## 5b. Reporting (K5, K6)

- **K5.** List exactly which entries of Jaswal's L are altered by his v2/v3 changes, if any. The v3 zip touches
  paper/gen and lean only. Pin the md5 of the normalized L we compare against, and record any difference that falls
  only on those entries.
- **K6.** Report, as COMPUTED, the per-h counts for h = 1..3500 and the summed per-segment fundamental counts, so
  that readers can compare with MJ16 or the LMFDB without our full list.

## 5c. Pins and run logs (K1)

- **What every run logs:** source md5, BINARY md5, compiler and flags, the exact command, and the output md5. For the
  sieve that is run_sieve.sh 0a969c26 → runs/<tag>.log.
- **What is pinned:** range1.c, the rsieve version actually used, run_list.py, the gp binary md5 with the PARI version
  (2.17.4), cover_check.py and certify_p27.py.

## 6. Assembly

F = |L1| plus any range-(3) leftover settled with h ≤ 3500; X = the max n of that list, with its h. The claim holds
iff §§1–5 all pass.

- **The K3 settlement file (bb Add.2, Add.3).** Lines "n fund h1 h2". Range (3) treats a superset of the fundamental n,
  so a leftover may be non-fundamental:
  - fund = 0: the line records a witness p with p² | n; h1 and h2 are not used, and the n enters no list;
  - fund = 1: h1 from hexact and h2 from an independent recount; the assembly requires h1 = h2, and adds n to the
    list if h ≤ 3500.

  cover_check checks only that each leftover is covered. Every input and output is md5-pinned in
REC1_MANIFEST.json.

## 7. Governance

- **No hidden assumptions.** No GRH and no 7/8 enter any proof step. quadclassunit, HJKMP and Soundararajan are
  consistency checks only.
- **Labels:** CITED-READ, COMPUTED and CERTIFIED as usual. The text states what is Lean-checked (only Kimura's (K), by
  its author) and what is not (every computation here, as in Kimura and Jaswal).
- **Nothing leaves the team without the user's word.** The user writes any external correspondence. This is an AI
  review, not an operator read-back.

# KT-REC1 v1: the kill test for "imaginary quadratic fields with class number at most 3500" (lead DRAFT, 2026-10-25;
# for bb's review, then the user's approval; NOT in force)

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

## 2. Range (4) (done; bb RESOLVED)

- **The inputs:** R2_HECKE.md d2665af5 (REVIEW_REC1_R2 0899e960) and P1, certify_p27.py 1ef9b3eb with output
  f8ad2177.
- **The bound:** g(e^35.0131) ∈ [3561.2977850298, 3561.2977850299], so h ≥ 3562.

## 3. Range (2) (CITED-READ)

RANGE2_MJ16.md 25048c19, with MJ16 arXiv:1502.07953v1 md5 7c782365 and §7.1. The tabulation is unconditional
(Eichler–Selberg verification in the 1 mod 8 case).

## 4. Range (3)

**Required:**
- **(a)** rsieve.c (pinned md5) at N = 3500 on Jaswal's eleven Table-3 intervals, with his P and Y, gives:
  - n treated = the direct count in every interval;
  - leftover = 0 in every interval.

  The runs are logged with md5s.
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

## 6. Assembly

F = |L1|; X = the max n in L1, with its h. The claim holds iff §§1–5 all pass. Every input and output is md5-pinned in
REC1_MANIFEST.json.

## 7. Governance

- **No hidden assumptions.** No GRH and no 7/8 enter any proof step. quadclassunit, HJKMP and Soundararajan are
  consistency checks only.
- **Labels:** CITED-READ, COMPUTED and CERTIFIED as usual. The text states what is Lean-checked (only Kimura's (K), by
  its author) and what is not (every computation here, as in Kimura and Jaswal).
- **Nothing leaves the team without the user's word.** The user writes any external correspondence. This is an AI
  review, not an operator read-back.

# GATE_RK2 (lead, DRAFT, 2026-11-06): round RK-2 against KT-RK2 (rk2/PLAN.md §4, IN FORCE)

DRAFT. USER DECISION 2026-11-06: RK-2 is HELD OPEN ("I still think this is a very promising track and would like to hold RK open"); an RK-3
extension is being planned. Row C is pending its report and bb's review. After bb checks the whole gate, the user decides the verdict, any
CORE text, clause (vi) and any KT number. Nothing here is progress on RH. conjecture1_proved = False. Gate default: NO.

**Kill test.** KT-RK2 is rk2/PLAN.md §4 (v1.1 c3265e2e, IN FORCE). bb: FIT aca381b7, delta PASS a2595cae / 85cf0c33 / 00b32c06.
The user approved it on 2026-11-06. The user's priority (2026-11-06): RK-2 comes before the #19 rerun and the Weil island.

**PREREG log.** rk2/PREREG_LOG.md. Every track's PREREG and AMEND is logged with md5 and mtime, plus three disclosed exceptions:
- A0's AMEND1 run finished 3 s before its receipt was logged; it is accepted on mtime.
- B's AMEND2 was post-observation (the real-zero search).
- A1 stopped at T1 (see §1).

## 1. Verdict per track

| Track | Final memo (md5) | bb review | Result | Record content |
|---|---|---|---|---|
| A0 (theory) | A/MEMO.md 8195263e (pre 4faf0c5c → 47ce3a25 → f0b02fdb) | REVIEW_RK2_A0 7f4bffca → da87f008 (PASS, CONFIRMED) | NO two-scale exclusion; early stop (b) relative to Theorem D | See the A0 results below |
| B (minimal pair) | B/MEMO.md fad25f25 (pre 81823bd9) | REVIEW_RK2_B 20617d61 → 4f028653 (PASS, CONFIRMED) | Calibration instrument; clause (vi) FIT for the user | See the B results below |
| A1 (numerics) | A/a1/MEMO.md (rev 4 fc255bf0 + lead status-line fix; pre 4bb7bcb2 → 5c34b07e → 9f149e8e) | REVIEW_A1_STOP f9b04956; REVIEW_A1_FINAL 8854e195 → edb5554a (PASS, CONFIRMED) | NO; T1 STOPPED twice (shift rule; own-code crash), both resolved; T1 49/49, T1-O 28/28, K4 0/~420; T3 no hit | See the A1 results below |
| C (Lean package) | PENDING | — | — | — |

**A0 results.**
- **Theorem C** (D-uniform certification, class C, no χ-cancellation): L_cert = log log|D| − c, c ∈ [1.11, 1.23].
- **Theorem D** (height-0 SUFFICIENT detector; Λ_K ≥ 0 only).
- **Theorem D′:** the far field is via HSW 2102.04663. Below h₀ it is a HYPOTHESIS, so the result is CONDITIONAL.
- **Theorem G:** L_det − L_cert ≥ 1.7998 for every η and ℓ ≤ 9015 (log 6 asymptotically).
- **Theorem O** (class ceiling at log log|D| + O(1), from the all-inert and all-split counterfeits).
- **Corollary O′:** beating the ceiling, for D with no small prime factor, needs a least SPLIT prime ≤ ≈1.3 (log|D|)², at the
  Ankeny/Bach scale.
- **F_t counterfeit:** refused at the Euler-product input, and detection fires. Its coefficients are signed (disclosed).
- **Open:**
  - a sharp detector against the ceiling (decided by O(1) constants);
  - the far field below h₀.

**B results.**
- **Pairs:** 16 (ζ_K, principal-form Epstein) pairs, each with an Arb-certified off-line zero: 14 complex (EP5 to 12 digits) and 4
  real at height 0 (D = −232, −235, −403, −427; β 0.664–0.824; bb recomputed them independently to 1e−17).
- **Crossings:** certified for 11 pairs, L_w ∈ [1.28, 2.39]; 5 are OPEN.
- **Mechanisms:** NULL is blind on 16/16. WINDOW is sound on 20/20 but blind below L_w. EULER alone passes (vi). So (vi) is
  necessary but not sufficient.
- **A-facing finding:** −403 and −427 give certified brackets of the ALL-INERT member's crossing, about 2.09–2.15. They are NOT the
  class ceiling, which is ≲ 1.75 there via the all-split witness.

**A1 results.**
- **T1 (Theorem C below every certified cell):** STOPPED twice and resolved both times.
  - STOP 1: a shift-rule failure, fixed by AMEND_A1b with bb's 5 conditions. −45208 and −121972 then certified at 0.9·est.
  - STOP 2: an own-code crash on an empty-comb cell, fixed by AMEND_A1d. D = −3163 certified both by inclusion and directly (7.09).
  - Final: T1 49/49, T1-O 28/28, K4 0 violations in about 420 cells. Controls pass (EP5 and F_t refused; the K-23 replay is exact).
- **T3 (STOP on reaching L_det):** no hit. The minimum gap is 0.373, and probes are cost-barred (N_cut ≥ 4e4). On the small-|D| set,
  15/43 per-field overlaps at η ≥ 0.45 are calibration only and not claimed.
- **T2 windows (the robust finding):** fields whose small primes are ALL inert certify FURTHER than size-matched contrasts where 2
  splits, in 17/18 in-tolerance pairs (14/18 on the p_ni pairs per bb's recount). They pass L_ceil by 0.25–0.625. The lead's
  prediction H_lead is FALSIFIED; A1's H_A1 is a HIT.
- **T2 margins: NOT ROBUST.** On the 18 registered pairs the floor-vs-floor rule gives R>C 12, C>R 6 (H_A1 HIT at exactly 2/3). The
  rigorous floor-vs-upper-bound count is 1:4:13. The 4 contrasts at shift 0.5 are the large gaps. One pair, outside the registered
  |Δℓ| tolerance, is disclosed and appears in the sensitivity analysis only.
- **Fits (COMPUTED):** c ≈ 0.982 ℓ − 1.66 (L = 1); c ≈ 0.986 ℓ − 5.95 (L = 2).

## 2. Least-prime data (lead, exact; rk2/lsp/lsp_out.txt, PARI kronecker, fundamental D < 0, |D| ≤ 10⁹)

- **Least non-inert prime:** max 109 at |D| = 585 811 843, which is 0.27 (log|D|)² and about 1.8 log|D| log log|D|.
- **Least split prime:** max 149 at |D| = 986 339 803 (0.35 (log|D|)²).
- **Small-D extreme:** −163 at 41 (1.58 (log|D|)²).
- **Literature** (CITED-READ: Lamzouri–Li–Soundararajan 1309.3595; Soundararajan–Vargas 2607.29566):
  - under GRH, the least inert prime is ≤ (log q)², and the least split prime (least prime in the kernel coset) is
    ≤ (log q + 9 + 2.5(log log q)²)²;
  - the heuristic is C log q log log q;
  - unconditionally, the best bounds are |D|^{1/4+ε}-type (FROM MEMORY).
- **Reading:** Corollary O′'s requirement holds with room in every computed field except the small Heegner-type cases. Under GRH it
  holds at exactly the Ankeny scale. It is unproved unconditionally.

## 3. Proposed gate verdict (DRAFT)

NO two-scale exclusion under KT-RK2. A0's quantified gap (Theorem G) and class ceiling (Theorem O / O′) are the record content: the
window route to Siegel zeros is blocked at an unconditional least-split-prime bound at scale (log|D|)². C is pending.

## 4. For the user's decision (not in force; after A1, C and bb's gate check)

- **CORE "Two scales" sentence:** A0's proposed text, verbatim (A/MEMO.md 8195263e :491–498; bb: FIT).
- **Closure-rule clause (vi), the minimal pair:** B's proposed text, verbatim (B/MEMO.md fad25f25 §6; bb: FIT).
- **KT number for KT-RK2.** By the round-order rule (KT_INDEX v.16 :27–30), ORTH-1 = KT83 and ORTH-2 = KT84 if they are numbered,
  so RK-2 = KT85. The alternative is the next free number, as an exception.
- **Close RK-2 NO, or hold it open.**
- **Stop rule:** no automatic next round.

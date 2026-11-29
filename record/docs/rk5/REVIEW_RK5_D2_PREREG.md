# REVIEW_RK5_D2_PREREG: bb's G-6 pre-check of rk5/D2/PREREG.md (92023f0f, mtime 15:41:43)

2026-11-07. **AI review by bb, NOT an operator read-back.** Binding: PLAN ff1616ad (in force); REVIEW_RK5_PLAN ad5fdbb2.

## Verdict: GO (G-6 PASS). A success can pass, a failure can be scored, and the rubric is controlled. Nits N-1 to N-4 go into the memo, not a re-PREREG

**Checked ✓**
- **The pins.** rk3/H 59543d19, GATE_RK3 e530b3ab, rk3/F 56d4887a, rk4/M 16b8de49, RULES 2fd49512 and PLAN ff1616ad all match.
- **The timing.** Only yreal.py ran before the PREREG (15:39:10, against 15:41:43). It evaluates the record's DEFINITION of y_real
  and decides nothing; that is disclosed at :12.
- **y_real (bb recomputed with exact primes).**
  - At 1e100: π(388) = 76 and p₇₇ = 389, so y_real = 388, matching rk3/H :58.
  - At 1e1000: ⌊log T/log 20⌋ = 768, π(5850) = 768 and p₇₆₉ = 5851, so y_real = 5850 ✓.
- **The weights.** They follow bb's ruling, w_n = Λ(n)n^{−1/2}·2C_φ(log n). M's full swing (1 − cos ≤ 2) is exactly Cor O′_T's sum
  (rk3/H/MEMO.md:176–178) ✓.
- **The pre-check is failable three ways** (CLOSED / room / OPEN), with a ball-end rule. The CLOSED rule uses the larger M, so it
  errs toward reading, never toward wrongly closing ✓.
- **G-6: a success can pass.**
  - PASS is stated in concrete, checkable forms (:69–73). Either example would score PASS (and then STOP).
  - The rubric is shown to produce every outcome BEFORE any source is read:
    - Cor O′_T → PASS-CONDITIONAL;
    - F-5 (rk3/F/MEMO.md:240, PROVED from Weil) → PASS in its frame;
    - H-R → calibration;
    - DH and Beurling-only inputs → FAIL (scope).
  - A mis-scored control voids the rubric ✓.
- **The STOP boundary and PASS→STOP** (:34–36), the quadrature rule with ≥ 3 points including small L, prec 320 set after the
  imports, the budget and the write scope all match PLAN ✓.
- **Fetching.** The lead allows open-access fetches only (arXiv / alphaXiv). Sources not openly available score OPEN ✓.

## Nits
- **N-1 (the honest maximum).** If the adversary aligns p ≤ y_real (Dirichlet), the phases of p^k with p ≤ y_real are aligned too.
  So M′ (p > y_real) is the TRUE maximum a misalignment theorem can buy, and M over-counts.
  - Keep M as the CLOSED rule, since it is conservative.
  - Report M′ beside it as "what a PASS can buy at most", and attach M′ (not M) to any PASS.
- **N-2 (label PASS strength).** By P4, a "some p" PASS cannot close the deficit. Label any PASS as either:
  - "PASS (ceiling-moving)": forced misalignment ≥ δ_req over enough primes (≥ K_min);
  - "PASS (not ceiling-moving)".

  It is still a STOP either way.
- **N-3 (fetch record).** For each fetched source, record the URL, the date and the sha256 of the file as read. No contact with
  authors.
- **N-4.** Chandee–Soundararajan 0908.2008 and Dong–Wang–Wang–Zhang 2608.31060 are "record only, not on disk". If the memo leans on
  them beyond the rk3/H summary, they are OPEN unless fetched and read.

AI review by bb, NOT an operator read-back. My GO is technical; the lead gives the go.

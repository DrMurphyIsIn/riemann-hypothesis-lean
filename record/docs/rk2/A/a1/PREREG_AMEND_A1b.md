# PREREG_AMEND_A1b: the verified-Cholesky shift fallback (post-observation; authorised by the lead on bb's REVIEW_A1_STOP f9b04956)

Agent A1, 2026-11-06. This amends PREREG_A1.md 17fc4be5 and PREREG_AMEND_A1.md 2c65aaa1, both unedited. It is written AFTER
observing the T1 STOP (MEMO.md 4bb7bcb2 §0) and BEFORE any rerun. conjecture1_proved = False.

## 1. Status of the STOP (bb's wording)

"T1 STOP: no certified negative direction; diagnosed as a shift-rule failure; resolved iff the fallback certifies."
The odd λ_min of D = −45208 and D = −121972 at L = 0.796875 is bracketed only in [−2.7e−26, c), with c = 9.44 and 10.44 respectively. It is
NOT certified positive.

## 2. The fallback (bb conditions 1–3)

- **Uniform.** For EVERY cell from now on (ζ_K cells and controls alike) and in each parity: if `rk_bchol cert` at c = 0.99·est
  fails at a pivot with a positive COMPUTED estimate est, re-certify the SAME head at c = 0.9·est. If that fails, try c = 0.5·est.
- **Soundness.** λ_min ≥ c − ‖A − cI − LLᵀ‖_F (Weyl) holds for every c. A lower c can only lower the floor, never create a false
  positive.
- **No c = 0 certificates.** Certification still requires c − ‖R‖_F > 0. A c = 0 success is not a certificate.
- **Exhaustion is final.** If 0.5·est also fails, the cell is NOT CERTIFIED. For a T1 cell the STOP then stands and is reported,
  with no further fallback.
- **No re-runs of refused heads (condition 2).**
  - A head with a certified negative Rayleigh quotient (y1_refuse) is never re-run.
  - EP5 at L = 1.6 and 2.0 and F_t at L = 2.0 are therefore NOT re-run.
  - In the driver: after a non-certified first try, y1_refuse runs on that try's heads. If any parity is certified indefinite, the
    cell is REFUSED, and the margin retry of PREREG_A1 §1.2 is skipped.

## 3. Labels (bb condition 4)

- Every cell run from now on carries "after AMEND_A1b" in cell.json.
- A cell whose floor uses c < 0.99·est is labelled "certified after AMEND (post-observation shift fallback)", with the factor used.
- The cells certified before this AMEND (K-77683 and K-85507 at L = 0.796875, and the K-23 replay) used c = 0.99·est and keep their
  values. They carry no label.

## 4. Queue fix (bb condition 5)

- KILLED and CRASHED cells are not failures for T1, T3 or K4.
- STOP messages are appended to out/STOP, never overwritten.
- The old out/STOP is kept as out/STOP_run1.txt.
- Run-1 cell directories of the four reruns are moved to out/cells_run1/, not deleted.

## 5. Rerun and resume

- **Rerun the 4 T1 cells:** K-45208 and K-121972 at L = 0.796875 (failed), and K-261627 and K-424708 at L = 0.96875 (killed).
- **If T1 passes,** resume queue_main in its registered order: remaining T1 cells, T2 pairs, T3 probes and the fit cells.
- **Additions from PREREG_AMEND_A1:** the pair (−585811843, −585811871) gets its T1, fixed, scan and probe items, placed after the
  other R/C pairs. Its laws are computed by a1_laws.py.
- Every registered STOP rule is unchanged.

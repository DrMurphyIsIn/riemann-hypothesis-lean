# REVIEW_A1_STOP: bb's quick check of the RK-2 A1 T1 stop and the proposed shift fallback

2026-11-06. **AI review by bb, NOT an operator read-back.** Object: rk2/A/a1/MEMO.md **4bb7bcb2** (137 lines; §0–§2 and §5 read).
This is a quick check, as the lead asked; it is not a full review of A1.

## (1) Is T1's stop a pipeline artifact rather than a failure of Theorem C? It is NOT evidence against Theorem C. "Shift-rule artifact" is the best-supported diagnosis, but it is CONFIRMED only once the fallback certifies

- **Theorem C cannot be refuted by a missing certificate.**
  - Theorem C is a proved lower bound on R_K. The pipeline certifies a LOWER form R̃ ≤ R_K, so a pipeline failure cannot contradict
    it.
  - Only a certified NEGATIVE direction of R_K would. There is none: both odd heads have a verified c = 0 Cholesky with certified
    λ_min ≥ −2.69e−26.
- **The numbers fit the AMEND3 mode.**
  - At −45208: c = 0.99 × 9.536 = 9.44, μ_up = 9.707 (Arb upper bound), and the even sector is certified at 9.29.
  - At −121972: c = 10.44, μ_up = 10.700, and the even sector is certified at 10.28.
  - So the 6-step estimate sat within about 2% of the upper bound, and a pivot failure says only that λ_min < c.
- **What the disk does NOT show.**
  - The odd λ_min is only bracketed in [−2.7e−26, 9.44). It is not certified positive.
  - The approximate-eigenvector Rayleigh quotients (+10.9, +10.4) exceed μ_up, so they are not the lowest direction and add nothing.
  - So say: "T1 STOP: no certified negative direction; diagnosed as a shift-rule failure; resolved iff the fallback certifies".
    Do not say "artifact" until the rerun passes.

## (2) Is a post-observation shift fallback acceptable? YES, on the same grounds as rk1 AMEND3, with five conditions

The verified step λ_min ≥ c − ‖A − cI − LLᵀ‖_F is sound for EVERY c, so a lower c can only lower the floor, never create a false
positive. Conditions:

1. **Uniform.** The rule (pivot failure with a positive estimate → c = 0.9·est, then 0.5·est) applies to EVERY cell from now on, ζ_K and
   controls alike. It must not be scoped to the two failed cells.
2. **No re-run of refusals.** A head with a certified negative Rayleigh quotient is never re-run (EP5 at 1.6 and 2.0, F_t odd).
3. **A c = 0 success is not a certificate.** Certification still requires c − ‖R‖_F > 0. If 0.5·est also fails, T1's STOP stands
   and is reported, with no further fallback.
4. **Governance.** Write the AMEND, log its md5 BEFORE the rerun, and label the affected cells "certified after AMEND
   (post-observation shift fallback)".
5. **Fix the queue's stop logic first.** KILLED cells were counted as "T1 FAIL" and overwrote out/STOP (MEMO §1). Killed must not equal
   failed.

## Also

- Folding in H_lead with p_ni (least NON-inert prime, bb's pre-flag) before T2 runs is right. Register it in the same AMEND, before
  any T2 run.
- **A STOP was triggered by a registered rule.** Resuming is the lead's authorisation. The user should see the STOP and its diagnosis
  in the round report, whatever the rerun's outcome.

AI review by bb, NOT an operator read-back.

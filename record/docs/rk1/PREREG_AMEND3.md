# RK-1 PREREG_AMEND3 (track agent, 2026-11-06 10:14 by mtime; written after observing the two pivot failures, before the re-run)

conjecture1_proved = False. PREREG_LEAD, PREREG, AMEND1 (03376363) and AMEND2 (8708230c) stay binding.

## What happened (observed, nothing re-run yet)

Two odd-parity heads ended with `lambda_A_lower = null, pivot_failure = true` in rk_bchol `cert`:
- the ζ_{ℚ(√−5)} twin at L = 1.493945 (E1);
- EP5 at L = 1.45 (E2).

Neither of them is a refusal. y1_refuse on the same heads gives a POSITIVE Rayleigh quotient, n_negative_approx = 0, and a dense
midpoint eigenvalue of 0.26975 (K-20, E1) and 0.11408 (EP5, E2).

The cause is the shift. `est` runs 6 steps of inverse iteration, which had not converged on these heads: the K-20 E1 iterates
were 1.094, 0.511, 0.405, 0.341, 0.305, 0.288. The odd heads have a cluster of eigenvalues near β − η, so the convergence is slow.
`cert` then used c = 0.99 × 0.288 = 0.285, which is above λ_min = 0.2697, and the approximate factorisation of A − cI met a
negative pivot. So c is a COMPUTED, untrusted choice. The verified Cholesky step is sound for every c (λ_min ≥ c − ‖R‖_F); a
c above λ_min only makes it fail.

## Rule (applies to every run of the round, ζ_K and EP5 alike)

- If `cert` fails at a pivot and y1_refuse on the same head reports certified_indefinite = false and n_negative_approx = 0,
  then `cert` is re-run ONCE on the same head. It uses lam_est := y1_refuse's approx_lambda_min (a dense eigensolve of the
  midpoint) and f = 0.99.
- Nothing else changes: the same head file, the same code, and `final` is re-run.
- A head with a certified negative Rayleigh quotient is never re-run. EP5 even at 1.493945 is such a head (Rayleigh
  −3.0988e−4, n_negative = 1); it stays REFUSED.
- Runs affected now: R_K-20_L1.493945 odd and R_EP5_L1.45 odd. Every other run is unaffected: their `cert` succeeded.

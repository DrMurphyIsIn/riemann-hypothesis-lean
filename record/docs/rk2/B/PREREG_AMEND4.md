# RK-2 track B PREREG_AMEND4: window-run implementation and cost rule (written BEFORE any WINDOW run)

PREREG 62a6aadd, AMEND1 447770f8, AMEND2 ca6f2e95, AMEND3 2ed254b5 stay binding. conjecture1_proved = False.
No WINDOW (D3) run has been made. Crossings (D2) are certified for 11 pairs; 5 have none <= 2.5.

Why: RK-1's costs (rk1/out: L = 2.25, N_cut ~ 3200, ~300 CPU-s per member; L = 2.4, N_cut ~ 7000, ~900-2000 CPU-s) and the
operator wall T_op ~ exp(lambda - log|D| + 2 log 2pi)^(1/2) mean that windows L > ~2.3 at small |D| need N_cut >> 10^4 (D = -52 at
L_hi = 2.64: T_op ~ 10^4). y1_refuse's dense Arb eigensolve is O(m^3) at working precision and is infeasible for m > ~600.

Changes to D3 (WINDOW):
1. Refusal: lite_refuse.py (float64 eigh of the midpoint head -> exact dyadic v; Arb Rayleigh quotient v^T A v / v^T v over the
   Arb head blocks). Certified indefinite iff the upper end < 0. Same rigour as y1_refuse's quotient (only the choice of v differs).
2. Shift: rk_bchol est (RK-1's inverse iteration), then cert with c = f * lam_est for f = 0.99, 0.5, 0.1, first success (any c is
   sound; RK-1 AMEND3 precedent). A head with a certified negative quotient is never sent to cert.
3. Cost rule: the common design gives N_cut before any head is built; estimated cost per member 300 s * (N_cut/3200)^2.3 (RK-1's
   stretch exponent). A (pair, window) runs only if N_cut <= 4500; jobs run in the order w, hi, x, lo (the controls first), pairs by
   increasing N_cut; the WINDOW mechanism stops starting jobs when the estimated cumulative cost would pass 2.2 CPU-h. Every skipped
   job is reported as NOT-RUN (cost), never as PASS or FAIL. P4/P5/P6 are scored only on run jobs; a pair with neither w nor hi run
   counts as a P4/P5 miss of coverage, not of soundness.
Everything else unchanged.

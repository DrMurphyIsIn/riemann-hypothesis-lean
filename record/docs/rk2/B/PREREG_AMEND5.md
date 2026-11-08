# RK-2 track B PREREG_AMEND5: common design fallback when beta <= 0 (written after observing one crash, before the remaining jobs)

PREREG 62a6aadd and AMEND1-4 stay binding. conjecture1_proved = False.

Observed (WINDOW run, ~15:00): 27 (pair, window) jobs done as logged in out/mech_window_run2 (w: 10 run + D-52 NOT-RUN (cost);
hi: 9 run + D-40, D-52 NOT-RUN (cost); x: EP5 at 2.0; lo: D-15, -20, -23, -24, -35). The job (D-40, lo, L = 2.185156) crashed in
rk_fz prep: assert beta > 0 failed (beta = -0.0209) because the common lambda (max of the two Schur bounds) exceeds the planning
lambda of the member whose design was chosen. Nothing was certified or refused in that job.

Change (planning only; Theorem RK holds for every design satisfying (H1)-(H3), so soundness is unaffected): the WINDOW mechanism tries
the member designs in decreasing N_cut and keeps the first for which rk_fz prep accepts beta > 0 with the common lambda and A; if none
does, both members are reported FAIL at "C4 beta <= 0" (label INCOMPLETE-ON-K), never PASS. Completed jobs are re-used from their
directories (identical design choice, lambda and A). Also recorded (planning only): from the third job on, the design grid was reduced
from eps {0.15, 0.2, 0.3, 0.4} x bk {10, 15, 20, 30} to {0.2, 0.4} x {10, 20} for wall time (each full-grid design took ~2 min).

# RK-2 A0 PREREG_AMEND1 (2026-11-06; written BEFORE the FC3/FC4/FC5 runs; PREREG.md 85353850 unchanged)

Status at writing: a0_law.py (T-C, T-G, T-O, FC2) and a0_det.py (closed forms, law values, far field) have run. FC3, FC4, FC5 have
NOT been run. This amendment fixes feasibility only; no prediction is changed.

1. FC4 cells. The prime side needs every prime power n <= e^{2L}; the sieve is fixed at e^{16} (L <= 8). Every eta = 0.1 cell has
   planted-object L_det >= 11 (a0_det.out: 11.2 at ell = 3, 17.7 at ell = 7.6), i.e. >= 5e9 prime-power terms: NOT RUN (cost).
   eta = 0.2 is ADDED in its place. A cell (D, eta) runs iff its planted-object L_det <= 7.9; skipped cells are listed in the memo.
   D list made concrete (fundamental, checked): -3, -4, -20, -23, -163, -1003, -100003, -100000007, -1000000000039.
   Planted object: R_F(g) = R_K(g) + (the added pair's term), so on g_eta, R_F(g_eta) = R_K(g_eta) - 2 C(0)^2; its L_det uses
   Xi_rest = Xi_bar_K(a) (no subtraction: the added pair's Xi-weights are exactly the planted ones). a optimised on [0.51, 3.00].
   (i) checked at L in {0.5, 0.75, 1.001} x L_det; (ii) at 1.001 x L_det; (iii) bisection (12 steps, Arb mid values = COMPUTED).
2. FC5: the law-consistency half is run at D = -100000007 and -1000000000039 (the only listed fields with L_cert > 0), at
   L = L_cert(ell) with g in {sinh, cosh}(eta v), eta in {0.2, 0.5}. The ceiling-witness half is identically true by construction
   of G = -Phi/C(0) in a0_law.py (R = (ell - G) C(0)); it is reported as such, not as a test.
3. FC3: Xi_F(a, gamma0) = Re xi_F'/xi_F(1/2 + a + i gamma0) from next1104/cal/scripts/calzoo.py (read-only import), xi_F' by
   the Cauchy integral on |w - s| = 0.05 with N = 64 nodes plus the rigorous aliasing bound (M_R / R) q^N / (1 - q^N), q = 1/2,
   M_R an Arb enclosure of |xi_F| on |w - s| = 0.1. a >= 1.5 (DH: no zeros in Re s >= 2) and a >= 2.5 (EP5: no zeros in Re s >= 3),
   so every Xi-weight is positive. Mirror term 4 eta^2 e^{4x} / gamma0^2 as W1C (*).

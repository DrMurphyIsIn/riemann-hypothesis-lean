# T_REQUEST from track P (WALL-3), 2026-10-14

conjecture1_proved = False. Low priority; the verdict (NO) does not depend on it.

## Statement to certify (ARB, powersum_certify mode="max")

For each object below, let s1 = 3/2 + i*gamma0. Take the zeros rho_j in the disc |s - s1| <= 2, with nodes
z_j = 1/(s1 - rho_j) normalised by the largest |z| (z_j / |z_1|) and coefficients b_j = 1. Certify that
max_{nu in [m+1, m+N]} |sum_j (z_j/|z_1|)^nu| >= L for the windows and values of L below.

| object | rho_j in disc (float; please use your Arb zero boxes, not these floats) | N | windows m | L to certify | float max |
|---|---|---|---|---|---|
| EP5 | rho0 = 0.932969697485 + 15.668249531278i and 1 - conj(rho0) = 0.067030302515 + 15.668249531278i | 2 | m = 0, 2, 8, 40 | 1e-3 (the van der Poorten guarantee is 2.9e-3 ... 1.4e-4) | 1.40, 1.06, 1.0002, 1.0000 |
| DH | rho0 = 0.808517182457 + 85.699348485378i and 1 - conj(rho0) | 2 | m = 0, 2, 8, 40 | 1e-3 | 1.53, 1.15, 1.003, 1.0000 |

Also certify, as `mode="min"` over nu in [2, 41], the self-normalisation ratio's numerator: |(s1 - rho0)^{-nu}| >= 10 *
|sum over all other zeros (s1 - rho)^{-nu}|. This needs all zeros. If that is too heavy, certify only the disc part plus an
Arb tail bound. Float values: ratio 11.1 (nu=2) to 1.1e24 (nu=41) for EP5, and 22.1 to 2.3e11 for DH.

Generator: wall3/P/turan_powersums.py, functions full_zeros and study (sections B and C);
float output in out/turan_powersums.txt.


CORRECTION (2026-10-14): the float values of the ratio at nu=41 for EP5 (1.1e24) were a cancellation artefact. T certified 3.22003e16, and the script now prints 3.22e16.

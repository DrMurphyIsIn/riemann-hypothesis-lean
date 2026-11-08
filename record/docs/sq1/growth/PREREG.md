# PREREG: track growth (SQ-1), 2026-11-05

Written before any computation and before the memo. Predictions and falsifiers; this file will not be changed (PREREG_AMEND.md if
needed). Inputs: next1104/he/MEMO.md (7351bbb1) Theorem T, Lemma 6.1, S4-S8, Lemma 4.1; REVIEW_NEXT1104_BATCH.md 2;
Bost 1512.08946 (to be read at source: Prop 2.3.1, (2.3.12), Cor 3.1.2); dq1/Z5/memo.md 1, 3, 4. conjecture1_proved = False.

P1 (growth theorem, Banaszczyk route). Theorem T survives with rk E_n, rk E'_n <= r_n provided
   liminf_n [ r_n delta_n^+ + (r_n/2) log r_n + r_n log^+ C_n + t_n ] / n^2 = 0,
where delta_n = max_j deg Lambda_{j,n} (evaluation degree), C_n = sup-norm constant, t_n = max(0, -tau_n) (anomaly). The proof
needs no change except that the constant C_r of Lemma 6.1 becomes C_{r_n}, and the pigeonhole "some j recurs infinitely often" is
replaced by delta_n = max over j (so J_n may grow freely). With delta_n affine in n, bounded C_n and t_n = O(n): r_n = o(n) along a
subsequence suffices, and the PLAN's second condition r_n log r_n = o(n^2) is then automatic (implied by r_n = o(n)).
Prediction for the quantitative constant: the contradiction needs Phi_n < (M,M) n^2 / 4 - O(n), Phi_n the bracket.
Falsifier: a step of S6-S8 that uses r fixed in a way other than through C_r (e.g. the direction of the theta-inversion inequality);
or (T4) forcing bounded rank through "finitely many K_j" in a way that cannot be lifted by letting J_n grow.

P2 (necessity of (T4) growth). With J fixed and the K_j fixed, (T4) itself forces rk F <= sum_j [K_j:Q]; so a growth version MUST
let J_n (or the field degrees) grow at least like r_n / max_j [K_j:Q]. Prediction: this is harmless for the proof (only delta_n and
C_n enter), so no extra condition on J_n beyond delta_n.

P3 (sharpness). An explicit abstract model exists for EVERY prescribed sequence r_n -> inf: E_n = eps_n Z^{r_n} (scaled standard
lattice), E'_n = 0, h^1_n = 0, tau_n = 0, (M,M) = 2 kappa > 0, with delta_n = log(1/eps_n) = kappa n^2 / r_n + o(1), J_n = r_n,
K_j = Q, ev_j = j-th coordinate, C = 1. It meets (T1), (T2), (T4) exactly and has (M,M) > 0, so the condition
liminf r_n delta_n^+ / n^2 = 0 is NECESSARY as well as (with the log and t_n terms) sufficient: the threshold is exact and the
proof's constant (M,M)/4 is attained by the symmetric two-lattice version. Geometric instance: M arithmetically ample on a genuine
surface ((C1) of the he memo): r_n ~ n d deg M_K, delta_n affine, (M,M) > 0; its anomaly term is FROM MEMORY (Bismut-Vasserot,
O(n log n)) and will be flagged, not load-bearing. Falsifier: the model violates (T4)'s norm bound ||ev(s)|| <= C ||s|| or (T2)
fails to hold exactly (it is arranged to hold with h^1_n = 0, tau_n = 0 by solving r_n log theta(eps_n^2) = kappa n^2).

P4 (jets route, Lemma 4.1 with growth). With e_n + 1 graded pieces (e_n = deg N_K at level n), the bound is
   h^0_theta <= (e_n+1)(1 + delta_n^+ + [K':Q] log^+ C_n) + (e_n(e_n+1)/2) ( |(P,P)| + [K':Q] log(1/rho) ),
so the condition is liminf [ e_n delta_n^+ + e_n^2 kappa_P + t_n ] / n^2 = 0, kappa_P = (|(P,P)| + [K':Q] log(1/rho))/2. With
delta_n affine and kappa_P fixed: e_n = o(n), same threshold as the rank in P1 (consistent: e_n + 1 >= rk / [K':Q]). If (P,P)
itself grows with the genus of the level-n fibre (diagonal of a product: (Delta,Delta) = 2 - 2g_n) the jets cost is e_n^3-ish and
the threshold drops to g_n = o(n^{2/3}); the Banaszczyk route with 2g_n - 1 evaluation curves does not pay this but pays through
delta_n = max_j (a_j + n|b_j|) over the 2g_n - 1 curves.

P5 (zeta: forced growth). Precise meaning adopted: the level-n lattices are the sections of M^n and omega (x) M^{-n} on a fibre
F_n whose Frobenius/scaling eigenvalues on H^1 are the zeros of zeta with |gamma| <= T(n) (so its genus is g_n = N(T(n))), and
whose pairing restricted to the window-L classes D_g is the truncated form -R_{T(n)}. Then by RR on the fibre
rk E'_n in {g_n - 1, g_n} and the number of jets / evaluation curves is 2 g_n - 2 / 2 g_n - 1: FORCED growth r_n = N(T(n)) + O(1).
Deciding inequality (delta_n affine, slope b = max_j |(M, P_j)| > 0): the route survives iff N(T(n)) = o(n) along a subsequence,
i.e. T(n) log(T(n)/2 pi e) <= 2 pi eps n, i.e. T(n) = o(n / log n) (T(n) <= 2 pi eps n / log n asymptotically).
PREDICTED VERDICT: the mechanism of Theorem T (level n = tensor power of a FIXED class M = D_g) does NOT tie T(n) to n: a
tower of finite-genus level objects may take T(n) -> inf arbitrarily slowly, and the truncation error enters tau_n as
(n^2/2) * tail_{T(n)}(g) with tail -> 0 for fixed g, i.e. tau_n >= -o(n^2), the weak form already allowed. Hence
"tolerated growth exceeds forced growth": W2 is NOT the obstruction for towers, and KT-SQ1 early stop (a) is NOT triggered.
The single full-fibre object (genus infinity at every level) has r_n = infinity and is closed by the growth theorem trivially,
which is W2 as already stated, nothing new. The coupling that WOULD close the route is "level n = window n" (support 2n), giving
T(n) ~ 2 pi e e^{2n} and N(T(n)) ~ n e^{2n} >> n; but that coupling is not Theorem T's level. Under reading P5 the burden moves
to (gamma)/(W3): the level-T pairing must be prime-defined and converge to R, which the growth theorem cannot supply.
Falsifier of the verdict: a structural argument (from (T2)/(T4), not a modelling choice) forcing T(n) >= n^{1+eps}, or forcing
tau_n <= -c n^2 for the truncated identity.

Numerics planned (light, Arb, CERTIFIED): (i) the sharpness model at (n, r_n) = (10, 10), (50, 50), (100, 100): certify
r log(1/eps) <= h^0_theta(eps Z^r) <= r log(1/eps) + r log(1 + 2 sum_{m>=1} e^{-pi m^2/eps^2}) and the resulting delta_n;
(ii) a table of the threshold T(n) solving N_main(T) = eps n for eps = 1, 0.1 and n = 10^2..10^8 (main term only; this is a
calibration of the deciding inequality, not a decision). Falsifier for (i): an Arb ball straddling an inequality.

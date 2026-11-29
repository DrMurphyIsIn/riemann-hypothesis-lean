# PREREG_AMEND -- track cal (SQ-2), after bb REVIEW_SQ2_CAL b3d9d98f (F1, F2)

2026-11-05. PREREG.md f79addfb is unchanged. This amendment records two corrections to its ILLUSTRATIONS, before the one further
illustrative run (scripts/cal_illustrative_v2.py). Neither changes the pre-registered predictions P1, P2, P5-P7 nor the verdict.

A1 (bb F1; corrects P3's scope). The finite part of G(alpha, beta) is supported on Bad(E) together with the primes dividing
alpha - beta = beta (gamma - 1), gamma = alpha/beta, i.e. on Bad U Supp(beta) U Supp(gamma - 1). It is NOT dilation-invariant.
"Never at the ratio's prime" holds for the rational pairs (1, p^n) (p does not divide p^n - 1) and for 𝔭 = (pi) at (1, pi^n)
(pi^n - 1 = -1 mod pi); it FAILS at (pi^m, pi^n), m >= 1 (𝔭 | pi^m), and 𝔭bar can divide pi^n - 1 (for pi = 2 + i: every even n).
Consequence for PREREG s4 (T2): in the block {1, pi, pi^2} a log 5 term IS expected in the finite part at (pi, pi^2) (from 𝔭) and at
(1, pi^2) (from 𝔭bar); "no log 5" is predicted at (1, pi) only. Under Theorem C all these finite terms are cancelled in the total by
the archimedean part; a log 5 at (pi, pi^2) or (1, pi^2) does NOT refute Theorem C. The falsifier of (T1) is unchanged: a nonzero
TOTAL entry.

A2 (bb F2; corrects P4's illustration). For E: y^2 = x^3 - x, #E(F_5) = 8 (bb brute force; re-checked here), so the Frobenius lift at
𝔭 = (2 + i) is the Grossencharacter value psi_E(𝔭) = -1 + 2i = i (2 + i) (primary generator), with N(psi^n - 1) = 8, 32, 104, 640 =
#E(F_{5^n}). The numbers N((2 + i)^n - 1) = 2, 20, 122, 640 in out/cal_illustrative.txt count fixed points of [-i] o Frob, a quartic
twist, not #E(F_{5^n}). Theorem L is to be read with pi = psi_E(𝔭); its conclusion (Hecke-character data, not zeta_K) is unchanged.
The support claim at (1, pi) holds for either generator (psi - 1 = -2 + 2i, N = 8, support (1 + i) only).

Prediction for the v2 run (illustrative, COMPUTED): N(psi^n - 1) = #E(F_{5^n}) for n <= 6 by brute-force point count; 5 | N(psi^n - 1)
iff psi^n = 1 mod 𝔭bar, i.e. iff 4 | n (psi = 3 mod (2 - i), order 4 in F_5^x); 𝔭 | pi^m (gamma - 1) for every m >= 1.
Falsifier: a mismatch between N(psi^n - 1) and the point count.

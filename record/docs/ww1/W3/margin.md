# WW-1 / W3: the margin's scaling law (2026-10-17)

Agent `ww1-W3` (Fable 5.1), round WW-1, brief ww1/PLAN.md (md5 680e31ab). `conjecture1_proved = False`.
Nothing here is progress on RH. Labels: PROVED (argument written here), CERTIFIED (python-flint ball arithmetic, no Lean),
COMPUTED (float64 / mpmath, converged in the basis, not enclosed), CITED-READ (I read the source this session),
CITED-SECOND (cited through a memo that read it), CITED-ABS / FROM MEMORY, CONJECTURED. Every number comes from a script in
`W3/out/` (list in section 8). Read this session: PLAN.md, CORE.md, hodge1/{PLAN,gates/gate0,A,B,C,D}, memory
project_prime_free_window, gate0/weil_ladder.md, gate3/g3_near_kernel.md, the engines
weil_f64.py / weil_arb.py (headers), hodge1/B/src/{common,weil_form}.py.

## 0. Summary (one screen)

Notation: g real, supp g in [-L, L], f = g*g~, Q_L(g) = K(g) + POLE(g) - PR(g) with K the archimedean part without
poles (symbol Psi(r) = Re psi(1/4 + ir/2) - log pi), POLE(g) = int f(u) 2cosh(u/2) du, PR(g) = sum_{n<e^{2L}} Lambda(n) n^{-1/2}
(f(log n) + f(-log n)). A_L := K + POLE is the archimedean side. All eigenvalues are in units of ||g||^2.

- **a(L), the archimedean side.** K alone is indefinite from L = 0.107 (even) / 0.377 (odd) (COMPUTED). With the poles,
  a_A(L) = lambda_min(K + POLE) is positive exactly up to **L_A = 0.3716** (odd sector; even sector to 0.4101) (COMPUTED,
  N = 64/80 Legendre, converged 1e-6); **a_A(0.377) < 0 is CERTIFIED** by the odd cubic g = x/L - (163/200)(x/L)^3,
  A(g)/||g||^2 = -0.0146 +/- 7e-5 (ball arithmetic, `cert_odd.py`). a_A is non-increasing in L (PROVED, class grows), so
  a_A(L) < 0 for every L >= 0.377. For L in (log2/2, L_A) the even sector binds and p = 2 HURTS it: a_A(L) = 1.23e-3,
  1.08e-3, 1.06e-3 against lambda_min(L) = 1.19e-3, 8.5e-4, 5.9e-4 at L = 0.35, 0.36, 0.37 (a_A = lambda_min = 1.33e-3 at
  log2/2, where no prime is present).
  Asymptotically a_K(L) -> Psi(0) = -5.372 (PROVED lower bound Psi(0)); a_A(L) decreases without bound (COMPUTED:
  -0.32, -1.32, -2.65 at L = 0.5, 1.0, 1.5).
- **p(L), the prime side.** On the one-prime window, **||w2 Q2||_op = w2 = log2/sqrt2 = 0.49013 exactly** for every
  L in (log2/2, log2) (PROVED: the compressed shift tau + tau* has spectrum {-1, 0, 1}, the +-1 of infinite multiplicity);
  the scan reproduces 0.490129 at every grid point. Beyond: p(L) = ||PR_L|| = 0.61 (L = 0.55), 0.90 (0.6), 1.92 (1.0),
  4.29 (1.5) (COMPUTED), with p(L) >= PR(1)/||1||^2 = sum_n Lambda(n) n^{-1/2} (2L - log n)/L (PROVED, exact finite sum)
  = (4 + o(1)) e^L / L (PNT, CITED-standard). So p(L) grows like e^L: it is NOT a perturbation of a(L).
- **The exact cancellation, identified.** 2cosh(u/2) = e^{|u|/2} + e^{-|u|/2} splits the pole term as POLE = MEAN + MFORM,
  where MEAN(g) = int f(u) e^{|u|/2} du is precisely the PNT main term of PR (sum_n Lambda(n) n^{-1/2} f(log n) ~
  int_1^infty x^{-1/2} f(log x) dx), and MFORM(g) = int f(u) e^{-|u|/2} du >= 0 is bounded (symbol 1/(1/4 + r^2) <= 4).
  Hence (PROVED, exact, unconditional)
      Q_L(g) = [K(g) + MFORM(g)] - FLUCT_L(g),   FLUCT_L(g) = PR(g) - MEAN(g) = 2 int_1^{e^{2L}} x^{-1/2} f_e(log x) d(psi(x) - x).
  The e^L growth of the prime side is cancelled identically by the e^L growth of the pole: this is the Hecke structure
  "residue 1 of -zeta'/zeta at s = 1 = the functional-equation pole", i.e. Lambda has mean 1. It is the ONLY perturbative
  cancellation available; what remains, FLUCT_L, is the Mellin transform of psi(x) - x on [1, e^{2L}], and under RH it equals
  the zero sum minus (K + MFORM). K + MFORM is itself indefinite from L = 0.136 (even) (COMPUTED; its symbol is -1.372 at r = 0).
- **The perturbative margin closes, as a theorem (section 4).** (i) The operator-norm margin a_A(L) - ||w2 Q2|| =
  a_A(L) - 0.490 is negative on the WHOLE one-prime window (CERTIFIED for L >= 0.347 via an even test function +
  monotonicity; the sliver (log2/2, 0.347) by the COMPUTED value 1.33e-3).
  (ii) The domination ratio gamma(L) = sup |PR(g)|/A_L(g) crosses 1 at L = 0.362 (COMPUTED; B's round-2 table had
  0.36-0.37). (iii) For L >= L_A = 0.3716 (CERTIFIED <= 0.377) A_L has a negative eigenvalue, so NO inequality of the form
  A_L(g) >= Phi(prime side; g) with Phi >= 0 (operator norm, strip bound, Sonin compression, any majorisation) can give
  POS(L): positivity past L_A uses the SIGN of the prime term in A_L's negative direction. **The perturbative method
  fails beyond L* = 0.3716 (<= 0.377 certified).** No re-pairing of the growing pieces helps: after the PNT cancellation the
  archimedean side K + MFORM is indefinite from 0.136.
- **lambda_min(L) and its law (section 5).** Converged values (gate-0 ladder, arb-enclosed Legendre class, CITED-READ;
  gate-3 N = 192; my float64 scan agrees to 3e-6): 1.33e-3 (log2/2), 9.34e-7 (0.5), 5.31e-8 (0.55), 1.61e-9 (0.6),
  3.6e-15 (0.75), 4.3e-20 (0.85), 5.8e-30 (1.0); certified UPPER bounds 5.3e-55 (1.25), 2.3e-81 (1.5), 4.3e-115 (2.0).
  **The three laws in the record, and their status.** (i) exp(-57 L^2): HODGE-1 gate0.md :23, for the pole-Schur margin
  -1 - rho_even on [0.3466, 0.549] (CITED-READ; the brief quotes it faithfully). (ii) exp(-57.4 L) on [0.50, 0.549] and
  exp(-69.6 L) on [0.549, 0.60]: ONE_PRIME_WINDOW_2026-10-11.md :134-137, for the lambda_min floor on that sub-range
  (CITED-READ; reproduced here as local rates 57.3 and 70.0, section 5.2). (iii) exp(-(60-80) L^2) on L <= 1: the gate-0
  ladder, weil_ladder.md :9 (CITED-READ). All three are LOCAL tangents of one curve whose rate -d ln lambda/dL is not
  constant: 20 (L = 0.2), 39 (0.32), 48 (0.42), 57 (0.5), 70 (0.58), 87 (0.68), 108 (0.78), 152 (0.93); neither exp(-cL)
  nor exp(-cL^2) is a law. Every quadratic fit of ln lambda_min is REFUTED by the certified upper bounds beyond
  L = 1.2 (the fit on [0.36, 1.0], -103 L^2 + 48 L - 11.5, predicts ln lambda = -113 at L = 1.25 against the bound -125,
  and -172 at 1.5 against -186), and every constant-rate exponential is refuted sooner (section 5.6). The data fit
      **ln lambda_min(L) = -kappa L e^{2L} + c, kappa = 9.1** (max residual 1.5 on [0.36, 1.0]; a 3-parameter version
  -7.4 L e^{2L} - 17.6 L + 5.0 has residual 0.22), consistent with all certified upper bounds. Mechanism (sampling theory):
  the zeros below T* = 2 pi e^{2L} are sub-Nyquist for PW_L; the number of free dimensions is 2 T* L/pi - 2 N(T*) =
  T*/pi - 7/4 = **2 e^{2L} - 7/4, which is exactly gate-3's fitted near-kernel count** (their open question 1); the
  minimiser nulls every zero below T* and the floor is its prolate leakage above an effective band T_eff = 0.72 T*
  (1 - lambda_0(c), c = L T_eff; Slepian). **Unconditional upper bound (Theorem W3.2):** with Phi the theta kernel
  (Phi-hat = Xi, so Phi is in the radical of the Weil form), lambda_min(L) <= W(Phi 1_{|u|>L})/||Phi 1_{[-L,L]}||^2
  = 7.0e-4, 1.2e-7, 1.2e-14, 6.9e-27, 1.3e-47 at L = 0.5, 0.75, 1.0, 1.25, 1.5 (COMPUTED, reproducing gate-3's arb
  values), bounded by 16 pi^4 e^{9L} exp(-2 pi e^{2L}) at every grid point: the decay is at least doubly exponential.
- **What this means for W2.** Any margin m(L) in an inductive step satisfies m(L) <= lambda_min(L), hence decays at least
  like exp(-2 pi e^{2L} + 9L) (unconditional) and in fact like exp(-9.1 L e^{2L}) (COMPUTED law). A step L -> L + delta
  must lose a factor exp(-9.1 e^{2L}(1 + 2L) delta). The prime power n enters at L_n = (log n)/2 with operator weight
  2 Lambda(n)/sqrt n = 0.98 (n = 2), 1.27 (3), 1.44 (5), 1.47 (7), 1.42 (13), 1.09 (53); the step must certify that it is
  cancelled, in the minimiser's direction, to relative precision lambda_min(L_n)/(2 Lambda(n)/sqrt n) = 1e-3.5 (n = 2),
  1e-7.5 (3), 1e-17 (5), 1e-28 (7), 1e-69 (13), 1e-427 (53). The only perturbative cancellation the Euler product offers
  (the PNT main term) is already spent in the identity above; the remaining FLUCT is controlled a priori, in units of
  ||g||^2, only to O(1) (RH: Schoenfeld), x^{sigma0 - 1/2} log^2 x (QRH), or sqrt(x) exp(-c (log x)^{3/5}) (unconditional),
  all astronomically above lambda_min(L). A candidate S that passes KT-WW1 items 1-3 must therefore manufacture, from
  Hecke multiplicativity / prime-power support / integrality alone and without any zero-free-region input, a cancellation
  of relative size exp(-9.1 L e^{2L}) inside FLUCT_L. This is the quantitative form of the barrier the stop rule asks for.

## 1. Setup, the exact decomposition, validation

**Convention** (horizon.md / RHDefs.lean WeilExplicit, as in weil_ladder.md section 1, CITED-READ): g_j(x) = phi_j(x/L)/sqrt L,
phi_j normalised Legendre on [-1, 1], so the mass matrix is the identity; E(u) = the symmetrised matrix of g -> f_e(u) =
(f(u) + f(-u))/2, E(0) = I. Then (u-space form of the explicit formula, derivation in weil_arb.py's header, CITED-READ)

    K     = (psi(1/4) - log pi + int_{2L}^inf Kf) I + int_0^{2L} Kf(u) (I - E(u)) du,   Kf(u) = 2 e^{-u/2}/(1 - e^{-2u}),
    POLE  = int_0^{2L} 4 cosh(u/2) E(u) du,     PR = sum_{n < e^{2L}} 2 Lambda(n) n^{-1/2} E(log n),     Q = K + POLE - PR.

**Identity (PROVED, one line).** Define MEAN = int_0^{2L} 2 e^{u/2} E(u) du (i.e. MEAN(g) = int_R f(u) e^{|u|/2} du) and
MFORM = int_0^{2L} 2 e^{-u/2} E(u) du (i.e. MFORM(g) = int_R f(u) e^{-|u|/2} du = int int g(v) g(w) e^{-|v-w|/2} dv dw, a
positive form, Fourier symbol 1/(1/4 + r^2)). Since 4 cosh(u/2) = 2e^{u/2} + 2e^{-u/2}, POLE = MEAN + MFORM, hence

    Q_L = (K + MFORM) - FLUCT_L,     FLUCT_L := PR - MEAN.

**MEAN is the PNT main term of PR (PROVED, Stieltjes).** With f even, PR(g) = 2 sum_{n<e^{2L}} Lambda(n) n^{-1/2} f(log n) =
2 int_1^{e^{2L}} x^{-1/2} f(log x) dpsi(x) and MEAN(g) = 2 int_0^{2L} e^{u/2} f(u) du = 2 int_1^{e^{2L}} x^{-1/2} f(log x) dx, so

    FLUCT_L(g) = 2 int_1^{e^{2L}} x^{-1/2} f(log x) d(psi(x) - x)
               = 2 ||g||^2 - 2 int_1^{e^{2L}} (psi(x) - x) d/dx[x^{-1/2} f(log x)] dx      (for f of bounded variation),

the boundary term being (psi(1) - 1) f(0) = -||g||^2 at x = 1 and 0 at x = e^{2L} (f(2L) = 0). This is the whole content of the
Euler product that is "perturbative": the residue 1 of -zeta'/zeta at s = 1 (Lambda has mean 1) equals the functional-equation
pole. Under RH, FLUCT_L(g) = (K + MFORM)(g) - sum_rho |g-hat(gamma_rho)|^2 by Weil's explicit formula; this generalises
"the margin is the zero sum" (memory project_prime_free_window) to every L.

**Engine validation** (`forms.py`, `scan.py`; float64, BLAS pinned). lambda_min(Q) against the ladder's arb values (N = 96):
L = 0.30: 7.57152e-3 vs 7.5715e-3; 0.36: 8.49583e-4 vs 8.4958e-4; 0.50: 9.34228e-7 vs 9.3423e-7; 0.55: 5.31157e-8 vs
5.3116e-8 (relative 3e-6 to 5e-6). Closed forms on the constant function (exact): PR(1)/||1||^2 = sum Lambda(n) n^{-1/2}
(2L - log n)/L, MEAN(1)/||1||^2 = (4e^L - 4L - 4)/L, POLE(1)/||1||^2 = 16 sinh^2(L/2)/L, all matched to 1e-6 at L = 0.5, 1.0, 1.5.
The two-condition pole-free class H = {g-hat(+-i/2) = 0} is the null space of the two functionals int g e^{+-x/2}; on it
lambda_min(Q) = 9.55e-4 at L = 0.549, D/design.md's 0.00096 (CITED-READ).

## 2. a(L): the archimedean side on the window

All values COMPUTED (N = 80, converged to 1e-6 against N = 64; `scan.py`, `scan_N80.json`). Units ||g||^2.

| L | a_K = lam_min K (full) | a_A even | a_A odd | a_A = lam_min(K+POLE) | b = lam_min(K+MFORM) | a_K on H (pole-free) | lambda_min(Q) |
|---|---|---|---|---|---|---|---|
| 0.05 | +0.790 | +0.983 | +2.024 | +0.983 | +0.885 | +2.486 | +0.983 |
| 0.10 | +0.073 | +0.457 | +1.331 | +0.457 | +0.260 | +1.792 | +0.457 |
| 0.20 | -0.668 | +0.0949 | +0.635 | +0.0949 | -0.305 | +1.098 | +0.0949 |
| 0.30 | -1.120 | +7.57e-3 | +0.223 | +7.57e-3 | -0.592 | +0.692 | +7.57e-3 |
| log2/2 | -1.286 | +1.329e-3 | +0.0731 | +1.329e-3 | -0.684 | +0.547 | +1.329e-3 |
| 0.36 | -1.330 | +1.083e-3 | +0.0333 | +1.083e-3 | -0.707 | +0.509 | +8.50e-4 |
| 0.37 | -1.362 | +1.058e-3 | +4.55e-3 | +1.058e-3 | -0.723 | +0.481 | +5.93e-4 |
| 0.375 | -1.378 | +1.057e-3 | -9.60e-3 | -9.60e-3 | -0.732 | +0.468 | +4.92e-4 |
| 0.38 | -1.393 | +1.046e-3 | -2.36e-2 | -2.36e-2 | -0.739 | +0.454 | +4.07e-4 |
| 0.41 | -1.483 | +8.5e-6 | -0.104 | -0.104 | -0.783 | +0.378 | +1.17e-4 |
| 0.45 | -1.594 | -7.43e-3 | -0.205 | -0.205 | -0.835 | +0.284 | +1.62e-5 |
| 0.50 | -1.721 | -0.0324 | -0.322 | -0.322 | -0.890 | +0.178 | +9.35e-7 |
| 0.549 | -1.836 | -0.0737 | -0.430 | -0.430 | -0.936 | +0.0831 | +5.63e-8 |
| 0.60 | -1.946 | -0.128 | -0.536 | -0.536 | -0.977 | -7.1e-3 | +1.61e-9 |
| 0.80 | -2.315 | -0.367 | -0.926 | -0.926 | -1.093 | -0.302 | (5.8e-14, noise) |
| 1.00 | -2.613 | -0.585 | -1.324 | -1.324 | -1.164 | -0.535 | (noise) |
| 1.50 | -3.174 | -1.029 | -2.650 | -2.650 | -1.257 | -0.988 | (noise) |

Crossings (bisection, float64): K even 0.10717, K odd 0.37702; **K + POLE odd L_A = 0.37160**, even 0.41011 (B's 0.411,
gate-0's "0.372", CITED-READ); K + MFORM even 0.13597, odd 0.39658; K on the pole-free class 0.596.

**Structural facts (PROVED).**
- K >= Psi(0) ||g||^2 with Psi(0) = Re psi(1/4) - log pi = -5.372183 (the symbol is bounded below; Psi(r) is increasing in |r|,
  Psi = 0 at r = 6.2898). So a_K(L) is bounded below for all L and a_K(L) -> Psi(0) as L -> infinity (the constant function).
- The pole term is rank one per sector: +2(int g cosh(u/2))^2 on even g, -2(int g sinh(u/2))^2 on odd g. The odd pole
  operator has the single non-zero eigenvalue -2 ||sinh(u/2) 1_{[-L,L]}||^2 = -2(sinh L - L), unbounded in L. The even pole
  is what keeps a_A even positive to 0.41 while K alone is negative from 0.107.
- a_A(L), a_K(L), lambda_min(L) are non-increasing in L: the class L^2[-L, L] grows and the forms do not depend on L.
- **CERTIFIED (ball arithmetic, `cert_odd.py`, output `cert_odd.log`).** C1: for the odd cubic g(x) = x/L - (163/200)(x/L)^3 at
  L = 377/1000, K(g) = [5e-5 +/- 7.1e-6], POLE(g) = -0.00117901..., ||g||^2 = 0.0770758..., so A(g)/||g||^2 = [-0.0146 +/- 6.8e-5] < 0.
  (Float64 cross-check: -0.014556.) Also at L = 19/50: [-0.0230 +/- 7e-5]. Control: the same cubic at L = 9/25 = 0.36 gives
  [+0.0339 +/- 1e-4] and is correctly NOT certified (a_A(0.36) = +1.08e-3 > 0). Method: f = g*g~ is an exact rational
  polynomial on [0, 2L]; int_0^{2L} u^m e^{-au} du in closed form; Kf = 2 sum_k e^{-(2k+1/2)u} summed to k = 4000 with a
  rigorous tail ball; the part u > 2L is f(0) int_{2L}^inf Kf with a geometric tail ball; psi(1/4), log pi in arb. Hence
  **a_A(L) < 0 for every L >= 0.377** (monotonicity).
- **Rigorous lower bounds for a_K(L)** exist only in two forms: (a) the two-level prolate bound, a_K(L) >= sup_T [beta0(T) -
  (beta0(T) - Psi(0)) lambda_0(LT)], where beta0(T) = log(T/2pi) - 1/T <= min_{|r|>=T} Psi (ZhuEnvelope.envelopeBound on main,
  CITED-SECOND via D/design.md) and lambda_0(c) is the top prolate eigenvalue (PROVED: split |g-hat|^2 at |r| = T and use
  Psi >= Psi(0) inside, Psi >= beta0 outside); it is weak (at L = 0.35 the best T gives about -5.0 against the truth -1.30
  (K) resp. +1.2e-3 (A)); (b) the kernel-checked certificates KWin (2L <= log 2), KWin2 (2L <= 1), Hodge1 window45 /
  window5493 (pole-free class), which are lower bounds for Q, not for A (CITED-READ, PLAN.md and gate0.md). No closed-form
  a(L) is PROVED beyond these; the table above consists of Ritz upper bounds, converged.

## 3. p(L): the prime side on the window

**3.1 One prime, (log 2)/2 < L < log 2 (PROVED; C/verdicts.md claim 1 re-derived).** Q2(g) = f(log 2) + f(-log 2) =
2 Re <g_+, tau g_->, with g_+- = g 1_{I+-}, I- = [-L, L - log 2], I+ = [log 2 - L, L], tau the translation by log 2, an isometry
of L^2(I-) onto L^2(I+). The strips are disjoint iff L < log 2 and non-empty iff L > (log 2)/2. On L^2[-L, L], Q2 = tau + tau*
with tau^2 = 0 (2 log 2 > 2L), so Q2 has spectrum {-1, 0, +1}, the eigenvalue +-1 being attained on g = h +- tau h for every
h in L^2(I-): infinite multiplicity. Therefore **||w2 Q2||_op = w2 = (log 2)/sqrt 2 = 0.4901291 for EVERY L in the window**,
discontinuously in L at (log 2)/2 (where the norm jumps from 0 to w2). The scan reproduces 0.490129 at all nine grid points
in (log2/2, log3/2) (and the restriction to the pole-free class H also has norm 0.4901 to 4 digits). Structure: Q2 is the
shift by log 2 compressed to the window; its "effective rank" (singular values above 1/2 in a degree-< N basis) grows
linearly with N with no gap (B/structure.md 2a: 3, 5, 8, 10 at N = 16, 32, 48, 64 for L = 0.40; CITED-READ). On the
Fourier side it is the multiplier 2 cos(r log 2). The infinite-dimensional top eigenspace is why every "two-space" or
"finite-rank" treatment of the prime term is dead (B 2a, C claim 1).

**3.2 All primes.** p(L) := ||PR_L||_op on L^2[-L, L] (COMPUTED, N = 80; N-convergence 1e-3 at L = 1, `norms_N.log`):

| L | 0.35-0.549 | 0.55 | 0.60 | 0.70 | 0.75 | 0.80 | 0.85 | 1.00 | 1.25 | 1.50 |
|---|---|---|---|---|---|---|---|---|---|---|
| p(L) | 0.4901 | 0.610 | 0.901 | 1.020 | 1.172 | 1.219 | 1.477 | 1.921 | 2.948 | 4.285 |
| PR(1)/\|\|1\|\|^2 (exact lower bound) | | | | | | | | 1.746 | | 4.085 |
| (4e^L - 4L - 4)/L = MEAN(1)/\|\|1\|\|^2 | 1.19 (L=.5) | | | | | | | 2.873 | | 5.285 |

PROVED: p(L) >= PR(1)/||1||^2 = sum_{n<e^{2L}} Lambda(n) n^{-1/2} (2L - log n)/L (Rayleigh quotient of the constant),
an exact finite sum; p(L) <= 2 sum_{n<e^{2L}} Lambda(n)/sqrt n (||E(u)|| <= 1). By the prime number theorem
sum_{n<=x} Lambda(n)/sqrt n = 2 sqrt x + o(sqrt x) (CITED-standard), so p(L) = Theta(e^L / L) to Theta(e^L):
**the prime side grows exponentially in L; it is never a perturbation of the archimedean side**, whose bottom is bounded
below by Psi(0) (K) and decreases only because of the rank-one odd pole.

**3.3 The fluctuation operator.** ||FLUCT_L||_op (COMPUTED, N = 80): 0.78 (L = 0.35), 0.80 (0.38), 0.87 (0.45), 0.93 (0.5),
1.00 (0.55), 1.01 (0.6), 1.17 (0.75), 1.21 (0.8), 1.65 (1.0), 2.12 (1.25), 2.46 (1.5). It grows slowly with the basis size
(L = 1: 1.57, 1.65, 1.78, 1.84 at N = 40, 80, 120, 160), because its Fourier symbol, 2 Re[sum_{n<X} Lambda(n) n^{-1/2-ir} -
int_1^X x^{-1/2-ir} dx], X = e^{2L}, is O(log^2 r) at generic r (truncated explicit formula) but returns to its full size at
Kronecker-resonant frequencies: by Kronecker's theorem (the log p, p < X, are Q-linearly independent) there are r with
p^{-ir} arbitrarily close to 1 for all p < X simultaneously, where the symbol is 2 sum Lambda(n)/sqrt n - o(1) while the
MEAN symbol is O(e^L/r). Hence (PROVED-sketch) sup over all frequencies of FLUCT's symbol, i.e. ||FLUCT_L||_op on
L^2[-L, L], is >= PR(1)/||1||^2 - epsilon for every epsilon: **||FLUCT_L|| has the same e^L/L size as ||PR_L||**, attained at
astronomically high frequency where K's symbol (1/2) log r is also astronomically large. So only a form-relative comparison
(FLUCT against K + MFORM) is meaningful, and that is section 4(d).

**3.4 Decomposition at the minimiser g* of Q_L (COMPUTED, N = 80; units ||g||^2).**

| L | lambda_min | K(g*) | POLE(g*) | MEAN(g*) | MFORM(g*) | PR(g*) | FLUCT(g*) | (K+MFORM)(g*) |
|---|---|---|---|---|---|---|---|---|
| 0.30 | 7.57e-3 | -1.0235 | +1.0311 | +0.5563 | +0.4748 | 0 | -0.5563 | -0.5487 |
| 0.36 | 8.50e-4 | -1.1242 | +1.1254 | +0.6112 | +0.5142 | +3.25e-4 | -0.6109 | -0.6101 |
| 0.45 | 1.62e-5 | -1.2226 | +1.2303 | +0.6734 | +0.5569 | +7.76e-3 | -0.6657 | -0.6656 |
| 0.50 | 9.35e-7 | -1.2558 | +1.2683 | +0.6962 | +0.5722 | +1.251e-2 | -0.6837 | -0.6837 |
| 0.549 | 5.63e-8 | -1.2864 | +1.3042 | +0.7178 | +0.5865 | +1.783e-2 | -0.7000 | -0.7000 |
| 0.60 | 1.61e-9 | -1.3111 | +1.3338 | +0.7357 | +0.5982 | +2.275e-2 (p=2) + 1.6e-6 (p=3) | -0.7129 | -0.7129 |
| 0.70 | 4.8e-13 | -1.3496 | +1.3812 | +0.7644 | +0.6168 | +3.155e-2 + 2.5e-5 + 4.5e-13 (n=4) | -0.7329 | -0.7329 |

The ladder's reading (weil_ladder.md section 3, CITED-READ) "arch + poles against p = 2" is, in these variables, the
cancellation K(g*) + POLE(g*) = PR(g*) + lambda_min, i.e. K + MEAN + MFORM = PR + lambda: a pole of size +1.3 against K of
size -1.3, with the primes at the 1e-2 level and lambda at 1e-7. In the PNT-split variables, the O(1) cancellation is
(K + MFORM)(g*) = FLUCT(g*) + lambda_min, both about -0.7: **at the minimiser the fluctuation of the primes about their mean
is an O(1) negative quantity that reproduces the archimedean deficit to the precision lambda_min.** Each prime power enters
at exactly zero weight on the minimiser and grows like a power of (2L - log n) (ladder section 3, confirmed: n = 3 contributes
1.6e-6 at L = 0.60, 2.5e-5 at 0.70).

## 4. The perturbative margin closes: statement and proof

Let P_L denote the prime side as a form (PR_L above) and A_L = K + POLE the archimedean side including the poles, as the
explicit formula delivers them.

**Theorem W3.1.**
(a) (PROVED + CERTIFIED) For every L in [0.347, (log 3)/2): a_A(L) < ||P_L||_op = w2. Proof: ||P_L|| = w2 by 3.1;
    a_A(L) <= a_A(347/1000) <= A(g0)/||g0||^2 for the even g0 = 1 - (x/L)^2 at L = 347/1000, which is [0.005593 +/- 4e-7] < w2
    (CERTIFIED, `cert_odd.py` C2; the full-class value is a_A(0.347) = 1.3e-3). On the sliver (log2/2, 0.347) the same holds
    with the COMPUTED a_A <= 1.33e-3. So the operator-norm perturbative margin a(L) - p(L) is negative on the whole one-prime
    window, from its very first point. (At L = 0.35 the scan's ||P_L|| reads 0.4891 rather than 0.4901 because the strips have
    length 2L - log 2 = 0.0034 and N = 80 cannot resolve the sigma = 1 eigenvectors there; the exact value is w2 by 3.1.)
(b) (PROVED + CERTIFIED) For every L >= 377/1000, A_L has a negative eigenvalue (C1 + monotonicity); COMPUTED: the first
    negative eigenvalue appears at L_A = 0.37160 in the odd sector. Consequently no inequality
        A_L(g) >= Phi_L(g) for all g, with Phi_L >= 0,
    can hold for L >= L_A, whatever non-negative functional Phi_L of the prime side is chosen (operator norm, |P_L(g)|, the strip
    energy w2 ||g 1_strips||^2 of hodge1 2b, a Sonin compression, a Temple residual). Any proof of POS(L) for L > L_A must use
    P_L with its sign in the direction of A_L's negative eigenvector(s): **the perturbative (domination / majorisation) method
    fails beyond L* = L_A = 0.3716, and certainly beyond 0.377.** This sharpens hodge1 B round 2 R1 ("Strategy I dead past
    L ~ 0.375") from COMPUTED to CERTIFIED and makes it a statement about every majorisation, not only Sonin's.
(c) (COMPUTED) Where A_L > 0 the sharp domination constant gamma(L) = sup_g |P_L(g)|/A_L(g) is 0.195 (L = 0.35), 0.812 (0.36),
    9.5 (0.37); it crosses 1 at L = 0.362. The one-sided constant sup P_L/A_L is 0.424 (0.36), 0.653 (0.37) and stays below 1
    until A_L itself fails, which is positivity restated. So even the best form-relative perturbative margin closes at
    L = 0.362, 0.016 before A_L becomes indefinite and 0.015 after the first prime enters.
(d) (PROVED identity + COMPUTED) After the only available perturbative cancellation (POLE = MEAN + MFORM, section 1),
    Q_L = (K + MFORM) - FLUCT_L with K + MFORM indefinite for L >= 0.136 (even sector; its symbol Psi(r) + 1/(1/4 + r^2) has
    minimum -1.372 at r = 0, so b(L) -> -1.372). Hence the "post-PNT" perturbative margin b(L) - ||FLUCT_L|| is negative for
    all L >= 0.136, and the domination constant of FLUCT against K + MFORM exists only for L < 0.136 (0.767 at L = 0.10).
    On the pole-free class H the same happens later: K|_H is indefinite from L = 0.5958 and (K + MFORM)|_H from 0.6180
    (COMPUTED, `crossings_pf.log`), while ||P_L|_H|| = w2 throughout the one-prime window. On H the norm margin
    a_K|_H(L) - w2 is positive at the window's start (a_K|_H(0.3466) = 0.547) and closes at **L = 0.3668** (COMPUTED
    bisection), 0.02 after the first prime enters; hodge1's (ARCH) inequality, which uses the strip energy instead of the
    norm, reaches 0.4775 (CITED-READ), the gain coming from the minimiser's small strip mass, not from any smallness of the
    operator.

**Why no Hecke re-summation rescues a perturbative margin.** The pieces that grow like e^L are MEAN (inside the primes) and
the e^{|u|/2} half of the pole; they cancel identically (section 1), and that identity IS the Euler product's pole
(residue 1) matching the functional equation's pole. After it, the remaining prime object FLUCT_L is, by the explicit formula,
the zero sum minus the bounded archimedean form K + MFORM: no further algebraic identity among K, POLE, PR exists that is not
the explicit formula itself. The Hecke multiplicativity of Lambda (prime-power support, Lambda(p^k) = log p) enters only
through the values of the finite sum PR; the identity e^{|u|/2}-half-of-pole = PNT-mean uses only that Lambda has mean 1.
The structure that "cancels the prime terms" is therefore identified and exhausted: it is the s = 1 pole. The sign of
FLUCT_L(g) on A_L's negative directions, which is what positivity past 0.3716 needs, is a statement about psi(x) - x on
[1, e^{2L}] weighted by f, i.e. about the zeros.

**Controls.** This theorem is about zeta's archimedean side and makes no positivity claim, so KT-WW1 and the calibration set
do not apply to it; it is an obstruction, not a mechanism. For orientation: DH has no pole (weil_ladder.md section 4,
CITED-READ), so its archimedean side is K_DH alone, with the kernel K3(u) = 2e^{-3u/2}/(1 - e^{-2u}) and constant
psi(3/4) + log(5/pi) = 0.46 > Psi(0); its one-prime-free positivity is far more robust (ladder: lambda_min = 0.299 at L = 0.5
against zeta's 9.3e-7). Track W1 owns the fake-by-fake numbers.

## 5. lambda_min(L): data, law, mechanism, rigorous envelope

**5.1 Data.** Converged values of lambda_min(L)/||g||^2 (unconditional Rayleigh-quotient minima over the Legendre class; arb
enclosures of the finite matrices, quadrature truncation not enclosed, per the ladder's own caveat; CITED-READ; my float64
engine agrees to 3e-6 where it can resolve):

| L | 0.10 | 0.30 | log2/2 | 0.36 | 0.40 | 0.50 | 0.55 | 0.60 | 0.75 | 0.80 | 0.85 | 1.00 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lambda_min | 4.571e-1 | 7.572e-3 | 1.329e-3 | 8.496e-4 | 1.813e-4 | 9.34e-7 | 5.31e-8 | 1.61e-9 | 3.64e-15 | 1.66e-17 | 4.29e-20 | 5.8e-30 |
| ln | -0.78 | -4.88 | -6.62 | -7.07 | -8.62 | -13.88 | -16.75 | -20.25 | -33.25 | -38.64 | -44.60 | -67.3 |

Certified UPPER bounds (Ritz values at N = 192, still falling in N; gate-3 section 2, CITED-READ): 5.29e-55 (L = 1.25),
2.31e-81 (1.5), 4.26e-115 (2.0); ln = -125.0, -185.7, -263.3. The pole-Schur scalar -1 - rho_even (hodge1 B candidate 3,
CITED-READ) is 1.2e-3 (0.3466) -> 4.3e-8 (0.549) and tracks lambda_min within a factor 1.3.

**5.2 Laws (COMPUTED fits, `law.py`, `law.log`).** On the converged prime-inclusive range L in [0.36, 1.0] (9 points):
- (i) quadratic: ln lambda = -103.4 L^2 + 48.2 L - 11.5, max residual 0.66; it predicts ln lambda = -112.8 at L = 1.25 and
  -171.9 at 1.5, ABOVE the certified upper bounds -125.0 and -185.7: **every quadratic law (including exp(-57 L^2), exp(-(60-80) L^2)
  and the ladder's -83 L^2 + 25 L - 5) is refuted beyond L = 1.2** (the ladder already noted "faster than quadratic");
- (ii) ln lambda = -9.107 L e^{2L} - 1.51, max residual 1.48;
- (iii) ln lambda = -7.41 L e^{2L} - 17.6 L + 5.0, max residual 0.22;
  both (ii) and (iii) are consistent with all certified upper bounds (they predict -140/-130 at 1.25, -276/-245 at 1.5,
  -996/-840 at 2.0). The local decay rate -d ln lambda/dL from the data is 20.5, 38.7, 52.7, 70.0, 86.7, 107.8, 151.5 at
  L = 0.20, 0.32, 0.45, 0.575, 0.675, 0.775, 0.925; law (ii) gives 19.0, 28.3, 42.6, 61.8, 82.6, 109.4, 165.1. The exp(-57 L^2)
  law is a local tangent on [0.35, 0.55] (its slope 2*57*L = 51 at 0.45 against the data's 53).

**5.3 Mechanism: sampling theory (the "under RH" view).** Under RH, lambda_min(L) = min over g of type L (g-hat in PW_L,
||g-hat||^2 = 2 pi ||g||^2) of sum_rho |g-hat(gamma_rho)|^2 / ||g||^2: the lower frame constant of the exponential system
{e^{i gamma u}}_gamma in L^2(-L, L), equivalently a sampling inequality for PW_L on the zero set (pole terms are inside Q and
vanish identically in the zero-sum representation; no restriction to a pole-free class is needed). The Beurling-Landau
picture (Landau 1967 necessary density condition; Beurling's sufficient condition D^-(Lambda) > L/pi for separated Lambda;
Kadets 1/4 for Riesz bases; Ortega-Cerda-Seip 2002 for the general characterisation: all FROM MEMORY, not re-read this session):
- the zero density (1/2pi) log(t/2pi) is below the Nyquist density L/pi exactly for t < T* := 2 pi e^{2L}. The finitely many
  zeros below T* form an interpolating set for PW_L (any finite set does): they impose 2N(T*) linear conditions and contribute
  nothing to a lower bound. The free dimension of PW_L functions concentrated in |r| < T* and vanishing at those zeros is
  (PROVED as a count of Landau degrees of freedom minus constraints; CONJECTURED as a count of near-kernel modes)
      2 T* L/pi - 2 N(T*) = (T*/pi)(2L - log(T*/2 pi e)) - 7/4 = T*/pi - 7/4 = **2 e^{2L} - 7/4**,
  using N(T) = (T/2pi) log(T/2pi e) + 7/8 + S(T). This is exactly gate-3's empirical near-kernel count "2 e^{2L} - 7/4"
  (their table: 3, 7, 12, 22, 38 observed vs 3.69, 7.21, 13.03, 22.61, 38.42; their open question 1 asked for a derivation).
  The -7/4 is the two 7/8's of the Riemann-von Mangoldt formula.
- the zeros above T* are over-dense: they contain a uniformly separated subset of density > L/pi (choose every k-th zero
  suitably; the density -> infinity), which by Beurling is a sampling set for PW_L. So under RH the whole lower bound comes
  from heights above T*, and a function of type L concentrated in |r| < T_eff pays only its leakage there: lambda_min(L) is
  at most (and, by the data, about) the prolate concentration defect 1 - lambda_0(c), c = L T_eff (Slepian: 1 - lambda_0(c)
  ~ 4 sqrt(pi c) e^{-2c}, FROM MEMORY; checked by Nystrom to ratio 0.96 at c = 11.5, `law.log`). With T_eff = T*:
  ln(1 - lambda_0) = -6.68, -14.10, -21.8, -38.8, -54.8, -89.0 at L = 0.36, 0.5, 0.6, 0.75, 0.85, 1.0 against the data -7.07,
  -13.88, -20.25, -33.25, -44.60, -67.3; with T_eff = 0.72 T*: -4.3, -9.5, -15.0, -27.1, -38.6, -63.1. The data sit between,
  moving toward 0.72 T* as L grows; law (ii)'s kappa = 9.1 is 2 T_eff/e^{2L} = 2 * 0.724 * 2 pi, i.e. T_eff = 0.72 T*.
  (Gate-3's minimiser, g-hat = Xi(r) e^{a r^2} with a ~ 0.021 e^{-2L} = 0.13/T*, nulls every zero up to a horizon that
  gate-3 measured as N(2 pi e^{2L + 1/2}) = N(sqrt e T*) matched zeros, i.e. the whole sub-Nyquist range and a little above;
  its single parameter scales with 1/T*, consistent with T_eff proportional to T*.) This explains why the exponent is
  L e^{2L} (= L T*/(2 pi)) and not L^2: the zero density forces the band to grow exponentially in L.
- This gives the CONJECTURED law lambda_min(L) = exp(-(2 - o(1)) L T_eff(L)) with T_eff = (0.72 +- 0.1) T*, i.e.
  **ln lambda_min(L) = -(9 +- 1) L e^{2L}** for L >= 0.5, and the rigorous envelope below.

**5.4 Theorem W3.2 (unconditional upper bound; PROVED up to the explicit constant, COMPUTED at the grid points).** Let
Phi(u) = 2 sum_{n>=1} (2 pi^2 n^4 e^{9u/2} - 3 pi n^2 e^{5u/2}) e^{-pi n^2 e^{2u}} (Titchmarsh 2.16.1, gate-3's normalisation,
CITED-READ), so that int Phi(u) e^{iru} du = Xi(r) = xi(1/2 + ir) (checked to 12 digits at r = 0, 10, gamma_1: `phi_fast.log`).
Since Xi vanishes at every zero rho of zeta, on or off the line, Phi lies in the radical of the unrestricted Weil form:
W(Phi, h) = 0 for every admissible h (explicit formula; admissibility of Phi and of h below is routine and not re-verified
here, as gate-3 also notes; numerically W(Phi) = -3.8e-9 on a grid of step 1/8192, i.e. zero to grid accuracy). Put
Phi_L = Phi 1_{[-L,L]} and h_L = Phi 1_{|u|>L}. Then W(Phi_L) = W(Phi - h_L) = W(h_L), and therefore, unconditionally,

    lambda_min(L) <= W(h_L) / ||Phi_L||^2.

COMPUTED (grid, float64; every term of W(h_L) is of size Phi(L)^2, no cancellation; `phi_fast.py`):

| L | W(h_L) | arch(h_L) | pole(h_L) | prime(h_L) | \|\|Phi_L\|\|^2 | **W(h_L)/\|\|Phi_L\|\|^2** | gate-3 arb (N=192) | Phi(L)^2 | 16 pi^4 e^{9L} e^{-2 pi e^{2L}} | lambda_min |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.50 | 2.25e-4 | 1.98e-4 | 1.50e-4 | 1.23e-4 | 0.31948 | **7.03e-4** | 7.0e-4 | 3.65e-3 | 5.36e-3 | 9.3e-7 |
| 0.75 | 3.74e-8 | 3.45e-8 | 8.9e-9 | 6.0e-9 | 0.31975 | **1.17e-7** | 1.2e-7 | 6.27e-7 | 7.85e-7 | 3.6e-15 |
| 1.00 | 3.71e-15 | 3.39e-15 | 4.0e-16 | 8.8e-17 | 0.31975 | **1.16e-14** | 1.2e-14 | 7.59e-14 | 8.68e-14 | 5.8e-30 |
| 1.25 | 2.21e-27 | 2.12e-27 | 1.3e-28 | 4.4e-29 | 0.31975 | **6.91e-27** | 6.9e-27 | 6.32e-26 | 6.85e-26 | <= 5.3e-55 |
| 1.50 | 4.22e-48 | 4.07e-48 | 1.5e-49 | 4.2e-55 | 0.31975 | **1.32e-47** | 1.3e-47 | 1.68e-46 | 1.77e-46 | <= 2.3e-81 |

The direct Rayleigh quotient W(Phi_L)/||Phi_L||^2 agrees with W(h_L)/||Phi_L||^2 where float64 can resolve it (7.0296e-4 vs
7.0298e-4 at L = 0.5; 1.05e-7 vs 1.17e-7 at 0.75), confirming the radical argument numerically. Envelope: the leading term
of Phi is 4 pi^2 e^{9u/2} e^{-pi e^{2u}}, so Phi(L)^2 = 16 pi^4 e^{9L} e^{-2 pi e^{2L}} (1 + o(1)); the computed ratio is
0.08-0.25 times Phi(L)^2 at every grid point, so

    lambda_min(L) <= 16 pi^4 e^{9L} exp(-2 pi e^{2L})     (COMPUTED at the grid points; PROVED-sketch for all L >= 1/2:
    W(h_L) <= C_1 e^{L} ||h_L||^2 + 2(int |h_L| e^{|u|/2})^2 by Psi <= (1/2) log(2 + |r|) on the band carrying h_L-hat and the
    trivial prime bound 2 sum Lambda(n)/sqrt n <= 4 e^{U} over the effective support |u| <= U of h_L, with ||h_L||^2 <= C_2 Phi(L)^2 e^{-2L}
    because Phi decays like exp(-pi e^{2u}); the constant chase is not done here and is not needed for the conclusion).

Consequences: lambda_min(L) decays at least doubly exponentially; unconditionally lambda_min(1) <= 1.2e-14 and
lambda_min(1.5) <= 1.4e-47 (COMPUTED). The true value is smaller still (5.8e-30 at L = 1), because the minimiser improves on
truncated Phi by the window-adapted Gaussian factor (gate-3 section 3b).

**5.5 What is and is not known about the decay (status list).**
- Unconditional: lambda_min(L) is a non-increasing function, finite and attained (the form is coercive at high frequency,
  Bombieri 2000 Rend. Lincei, CITED-ABS via hodge1/A; Suzuki 2606.09096 Thm 1.3 for continuity in L, CITED-SECOND via
  hodge1/A), with the upper bounds of 5.1 and 5.4. lambda_min(L) > 0 is PROVED for 2L <= 1 (KWin2) and for the pole-free class
  to L = 0.5493 (#710) (CITED-READ, PLAN.md).
- Under RH: lambda_min(L) > 0 for every L (Weil); no lower bound in closed form is known; the frame-theoretic lower bound
  from the over-dense zeros above T* exists but is defined through the zeros (circular for KT-WW1 item 2) and is of the size
  of the leakage, i.e. of the law in 5.3.
- Unconditionally, lambda_min(L) > 0 for all L is equivalent to RH (Weil); any proved lower bound m(L) > 0 for all L is RH.
- Zero statistics: the zeros verified to height 3e12 (Platt 2016, CITED in CORE.md) make POS(L) consistent for L up to about
  the detection horizon (1/2) log(3e12/2pi) = 13.4, minus the ~0.4 by which a near-kernel vector with a faint tail can feel an
  off-line zero before the horizon (gate-3's DH at 1.713 against the horizon 2.11; CITED-READ). Pair correlation and n-level
  statistics cannot supply the sign (CORE.md's Alternative Hypothesis obstruction): m(L) > 0 for all L is consistent with
  every known statistic and is implied by none.

**5.6 Is the rate set by the first zero gamma_1? (lead's hypothesis, 2026-10-17; `gamma1_test.py`, `gamma1_zerosum.py`,
logs `gamma1_test.log`, `gamma1_zerosum.log`.)** Hypothesis: the mean slope 57.0 on [0.45, 0.50] is 4.03 gamma_1, so the decay
might be a Slepian/Paley-Wiener leakage rate set by gamma_1 = 14.1347. Test with basis-converged floors (ladder N = 96 arb;
ONE_PRIME_WINDOW N = 24-40 at 60 digits; mine N = 80-96) at ten L in [0.30, 0.60]:

| interval | [0.30,0.34] | [0.34,0.36] | [0.36,0.40] | [0.40,0.45] | [0.45,0.50] | [0.50,0.52] | [0.52,0.549] | [0.549,0.55] | [0.55,0.60] |
|---|---|---|---|---|---|---|---|---|---|
| rate -d ln lambda/dL | 38.7 | 31.9 | 38.6 | 48.3 | 57.0 | 49.2 | 62.9 | 58.0 | 70.0 |
| in units of gamma_1 | 2.74 | 2.26 | 2.73 | 3.42 | 4.03 | 3.48 | 4.45 | 4.11 | 4.95 |

A band fixed at gamma_1 would give the constant Slepian rate 2 gamma_1 = 28.3 (leakage e^{-2 L gamma_1}). The observed rate
starts near that value (2.3-2.7 gamma_1 on the prime-free range) and then climbs steadily to 5 gamma_1 by L = 0.6; the
"4 gamma_1" on [0.45, 0.50] is one point on a rising curve. Fits on [0.30, 0.60] (10 points): exponential -50.4 L + 11.0,
max residual 0.98; quadratic -67.9 L^2 + 10.4 L - 2.0, residual 0.14; -10.6 L e^{2L} + 0.77, residual 0.23;
-9.33 L e^{2L} - 6.17 L + 2.04, residual 0.15. The exponential is the worst by a factor 4-7 even on this short range.
Zero-sum anatomy of the N = 96 minimiser (2 sum_k |ghat(gamma_k)|^2 over the first 100000 zeros + density tail reproduces
lambda_min to 2e-5; the shares are COMPUTED):

| L | 0.30 | 0.36 | 0.45 | 0.50 | 0.549 | 0.60 |
|---|---|---|---|---|---|---|
| share of gamma_1 | 0.157 | 0.033 | 1.2e-3 | 1.0e-4 | 8.0e-6 | 3.0e-7 |
| share of gamma_1..gamma_5 | 0.62 | 0.71 | 0.40 | 0.53 | 0.25 | 0.046 |
| share of gamma_1..gamma_20 | 0.85 | 0.86 | 0.77 | 0.78 | 0.71 | 0.69 |

(hodge1 B round 2 R4 found 2.8 %, 0.8 %, 0.1 %, 0.01 % for gamma_1 at 0.36, 0.40, 0.45, 0.50 on the Schur minimiser,
CITED-READ; consistent.) **Verdict: the rate is NOT gamma_1-driven.** gamma_1 carries 16 % of the margin at L = 0.30 and is
nulled by the minimiser from L = 0.45 on (ghat(gamma_1)^2 falls as e^{-(60..70) L}, faster than lambda_min itself); the margin
is carried by gamma_2..gamma_20 and, increasingly, by the tail (31 % beyond gamma_20 at L = 0.6). The growing rate is the
growing band T_eff ~ 0.72 T* = 4.5 e^{2L} (= 8.2, 11.1, 15.0 at L = 0.3, 0.45, 0.6: crossing gamma_1 near L = 0.57, which
is where gamma_1's share drops below 1e-5), i.e. the zero DENSITY (the counting function N(T)), not the first ordinate.
Consequence for a non-circular m(L) (KT-WW1 item 2): m(L) cannot be of the form C e^{-c L} for any constants, because any
constant-rate exponential eventually exceeds lambda_min (the true rate grows like e^{2L}); the scale that m(L) must track
is set by N(T) up to T* = 2 pi e^{2L}, a global datum of the zero set, and a margin written without the zeros must
reproduce that datum from the primes. The gamma_1-scale (rate 2-3 gamma_1) is real only on the prime-free window
L <= 0.36, where the first few zeros carry 70-85 % of the sum.

## 6. What it means for W2 (the inductive step)

(1) **m(L) <= lambda_min(L).** Any margin a step S propagates is a lower bound on lambda_min, so m(L) <= 16 pi^4 e^{9L}
exp(-2 pi e^{2L}) (unconditional envelope) and, if S is to be sharp enough to survive, m(L) ~ exp(-9.1 L e^{2L}). The
step L -> L + delta must lose the factor m(L + delta)/m(L) = exp(-9.1 e^{2L}(1 + 2L) delta (1 + O(delta))): e.g. a factor
e^{-2.7} per 0.05 at L = 0.5, e^{-11} per 0.05 at L = 1, e^{-130} per 0.05 at L = 2.

(2) **What the step must cancel.** The prime power n enters at L_n = (log n)/2 as the operator 2 Lambda(n) n^{-1/2} E(log n),
whose norm is 2 Lambda(n)/sqrt n as soon as L > L_n (section 3.1). Against the margin at entry (law (ii); the ladder's
values just after entry are 8.5e-4 for n = 2, 5.3e-8 for n = 3, 4.3e-20 for n = 5):

| n | L_n | 2 Lambda(n)/sqrt n | ln lambda_min(L_n) [law ii] | needed relative cancellation lambda_min(L_n + 0.01)/(2 Lambda(n)/sqrt n) |
|---|---|---|---|---|
| 2 | 0.3466 | 0.980 | -7.8 | 10^-3.5 |
| 3 | 0.5493 | 1.269 | -16.5 | 10^-7.5 |
| 5 | 0.8047 | 1.440 | -38.2 | 10^-17 |
| 7 | 0.9730 | 1.471 | -63.5 | 10^-29 |
| 13 | 1.2825 | 1.423 | -153 | 10^-69 |
| 53 | 1.9851 | 1.091 | -960 | 10^-427 |

(asymptotically weight 4 L e^{-L} against margin exp(-9.1 L e^{2L})). On the minimiser the new term enters at zero and grows
like a power of (2L - log n) (section 3.4), so the cancellation is "automatic" for the true minimiser; the step must PROVE
it without the zeros.

(3) **What the Euler product gives perturbatively, and that it is spent.** The only identity cancelling exponentially large
pieces is POLE = MEAN + MFORM against PR = MEAN + FLUCT (section 1): Lambda has mean 1. After it the prime side is FLUCT_L,
whose a priori size on the minimiser is controlled, in units of ||g||^2, by the error term of the prime number theorem on
[1, e^{2L}] through FLUCT_L(g) - 2||g||^2 = -2 int_1^{e^{2L}} (psi(x) - x) d[x^{-1/2} f(log x)]:
  - unconditionally |psi(x) - x| <= x exp(-c (log x)^{3/5} (log log x)^{-1/5}) (Korobov-Vinogradov; constants FROM MEMORY),
    giving a bound of size e^{L} exp(-c (2L)^{3/5}) ||g||^2 (growing);
  - under QRH(sigma0) (CORE.md's standing hypothesis for zeta only), x^{sigma0 - 1/2} log^2 x, i.e. e^{(2 sigma0 - 1) L} L^2
    (growing; e^{0.2 L} L^2 at sigma0 = 0.6);
  - under RH itself, |psi(x) - x| < sqrt x log^2 x/(8 pi) for x >= 73.2 (Schoenfeld 1976, FROM MEMORY), giving O(L^3) ||g||^2
    (bounded, O(1)).
  None is within 10^{-3} of the needed precision even at n = 2, and the gap widens as exp(-9.1 L e^{2L}). So a step S that is
  explicit and non-circular (KT-WW1 items 1-2) and uses the Euler product at a named step (item 3) cannot close through any
  error-term control of the primes: it must produce the cancellation of FLUCT_L against K + MFORM in A_L's negative directions
  as an exact or inequality statement about Lambda on [1, e^{2L}] with no zero input. **That is the quantitative barrier**: the
  cancellation required is of relative size exp(-9.1 L e^{2L}) in an O(1) quantity (section 3.4), while integrality and
  multiplicativity of Lambda are the only inputs allowed.

(4) **Semibounded target (W2 (c), #732).** The perturbative route gives only Q_L >= a_A(L) - p(L), which tends to -infinity
like -e^L; a uniform lower bound -C ||g||^2 is RH (CITED-READ, PLAN.md), and nothing here moves toward it: the e^L pieces cancel
identically, the remaining form (K + MFORM) - FLUCT has bounded archimedean part and an unbounded (in frequency) prime part.

(5) **Scale at the first informative window (lead's item 3).** The first window where zeta and DH separate is L ~ 1.86
(ladder, modulated class) resp. 1.713 (gate-3, inside the near-kernel). There zeta's margin is, unconditionally,
lambda_min(1.86) <= lambda_min(1.5) <= 2.3e-81 (monotonicity + the certified N = 192 upper bound), and by the laws about
1e-259 (law iii) to 1e-304 (law ii); the source's post-3 exponential exp(-69.6 L) continued from 0.549 would give 1e-47
and is therefore an overestimate by at least 34 orders of magnitude (it is refuted by the certified bound at L = 1.5:
1e-38 against 2.3e-81). DH's form at the same window is O(0.1-1): the K = 48 modulated scan gives +0.041 at L = 1.85 and
-0.21 at L = 1.90 (gate-0 `dh_scan_K48`, arb 256 bits, CITED-READ; the ladder quotes "about -0.1 at L* + 0.02"), and the
unmodulated N >= 160 float64 values at L = 2.0 are -0.33 to -0.76 (marked UNDETERMINED by the ladder; the lead's figure is
-0.64). So at the first window that carries any Euler-product information the two forms differ by a factor >= 1e80 in
absolute size, on matrices whose entries are O(1). **Only a relative-error step could work:** an inductive step with any
additive error budget epsilon ||g||^2 fails unless epsilon < 1e-81 at L = 1.86 (and < 1e-259 if the law holds), while every
quantity it manipulates is O(1); what it must control is the RELATIVE cancellation inside FLUCT_L on the minimiser's
direction (item (2)), and the margin it propagates must be allowed to shrink like exp(-9 L e^{2L}), never like e^{-cL}.

(6) **A test for W2's candidates.** For any candidate S, compute on the Legendre class the predicted FLUCT_{L+delta}(g*) -
FLUCT_L(g*) against the truth (decomposition in `scan_N80.json`, `dec`); the candidate's constants must beat the table in (2).
For DH the same decomposition has no pole and therefore no MEAN term to cancel (f_DH has no pole at s = 1, so
sum_{n<=x} b(n) = o(x) and the prime side of DH is pure fluctuation), which is where a Euler-product step should visibly break.

## 7. Relation to the exp(-57 L^2) law and to track W1

- The brief's "exp(-57 L^2)" quotes HODGE-1 gate0.md :23 faithfully ("roughly like exp(-57 L^2)" for the pole-Schur margin
  -1 - rho_even, 1.2e-3 at 0.3466 to 4.3e-8 at 0.549; B/structure.md candidate 3, CITED-READ). It is a different quantity
  from the lambda_min floor, for which ONE_PRIME_WINDOW_2026-10-11.md :134-137 gives exp(-57.4 L) on [0.50, 0.549] and
  exp(-69.6 L) after the prime 3 enters, and the gate-0 ladder (weil_ladder.md :9) gives exp(-(60-80) L^2) on L <= 1 (both
  CITED-READ). The Schur margin tracks lambda_min within a factor 1.3 (section 5.1), so all three are tangents of the one
  L e^{2L} law: its rate kappa e^{2L}(1 + 2L) is 38 at L = 0.35, 53 at 0.5, 61 at 0.55 (data 32-70), and every
  constant-rate or quadratic continuation is refuted by the certified upper bounds at L = 1.25 and 1.5 (sections 5.2, 5.6).
  (Revision 1 of this memo called the brief's exp(-57 L^2) a transcription error; that was wrong and is withdrawn here,
  per bb's REVIEW_KTWW1 T11 as relayed by the lead.)
- Track W1 (ww1-W1-crossings) had, at the time of writing (13:20), only `W1/out/check_ef.*` (explicit-formula validation at
  L = 0.5 for zeta, DH, EP5, EPQ2, H, Gdiv, agreeing to 1e-13); no lambda_min grid and no memo yet. The comparison in section 5
  therefore uses the gate-0 ladder and gate-3 as the computed lambda_min(L); W1's grid, when it appears, should be checked
  against the table in 5.1 and the law (ii)/(iii) envelopes.

## 8. Reproduction and labels

    cd ww1/W3/out; PY=[local engine dir]/venv/bin/python
    $PY scan.py 80 1.5          # a_K, a_A (sectors), b, p(L), ||FLUCT||, lambda_min, pole-free class, minimiser decomposition -> scan_N80.json, scan_N80.log
    $PY cert_odd.py             # CERTIFIED C1 (a_A(0.377) < 0), C2 (a_A(0.347) < w2), control at 0.36 -> cert_odd.log
    crossings_pf.log            # bisections on the pole-free class (a_K|_H = w2 at 0.3668, = 0 at 0.5958; (K+MFORM)|_H = 0 at 0.6180)
    $PY gamma1_test.py          # revision 1: rates in gamma_1 units, fits on [0.3, 0.6], extrapolation to 1.713/1.86 -> gamma1_test.log
    $PY gamma1_zerosum.py       # revision 1: zero-sum anatomy of the minimiser (gamma1_zerosum.log is the inline run; its "zero sum"
                                #   column carries a stray factor 4, ratio 3.9999 = 4 x 0.99998; shares unaffected; saved script fixed)

Revision history. Revision 1 (2026-10-17, after the lead's correction): pre-edit copies out/margin_pre_rev1.md =
out/margin_pre_rev2.md (both md5 a46dfcb1, the version bb is reviewing). Changes: section 0 and 7 correct the brief's
exp(-57 L^2) to the source's local exp(-57.4 L) / exp(-69.6 L) and state that no constant-rate or quadratic law holds;
new section 5.6 (gamma_1 hypothesis tested and rejected); new section 6(5) (scale at L = 1.86: <= 2.3e-81 certified,
~1e-260 by the law, against DH's O(0.1-1); only a relative-error step can work). No other section changed.
Revision 2 (2026-10-17, after bb's REVIEW_KTWW1 T11 via the lead): pre-edit copy out/margin_pre_rev3.md (md5 68db8b13,
revision 1). The brief's exp(-57 L^2) was a faithful quote of gate0.md :23 (pole-Schur margin), not a transcription error;
sections 0 and 7 now cite gate0.md :23, ONE_PRIME_WINDOW :134-137 and weil_ladder.md :9 for the three local laws and
withdraw the "transcription error" wording. Nothing else changed.
    $PY law.py                  # fits, decay rates, prolate defect, Landau count, symbols -> law.log, law_fits.json
    $PY phi_fast.py             # Theorem W3.2 numbers -> phi_fast.log   (phi_trunc.py is the abandoned slow mpmath version)
    norms_N.log, decomp.log, step_cost.log, step_cost_primes.log: the N-convergence of the norms, the minimiser decomposition
    and the step-cost tables printed in sections 3, 4 and 6.

Label summary. PROVED: section 1 identities; 3.1 (||w2 Q2|| = w2); 3.2 lower/upper bounds for p(L); Theorem W3.1 (a), (b)
(with the CERTIFIED inputs C1, C2); the Landau count algebra in 5.3; the radical argument of Theorem W3.2 (modulo routine
admissibility). CERTIFIED: C1, C2 (python-flint arb, not Lean). COMPUTED: every table; the crossings; the fits; the Phi
numbers. CITED-READ: PLAN.md, CORE.md, hodge1 memos, weil_ladder.md, g3_near_kernel.md. FROM MEMORY: Landau/Beurling/Kadets/
Ortega-Cerda-Seip statements, Slepian's asymptotic (numerically checked), Korobov-Vinogradov and Schoenfeld error terms,
Kronecker's theorem. CONJECTURED: the law ln lambda_min = -(9 +- 1) L e^{2L} and T_eff = 0.72 T*; the near-kernel count as a
count of modes (its algebra is proved, its identification with gate-3's count is an observed match). conjecture1_proved = False.

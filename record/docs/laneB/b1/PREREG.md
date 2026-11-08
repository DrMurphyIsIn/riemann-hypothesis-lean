# PREREG — Lane B1: Arb-certify the sign of Suzuki's archimedean kernel g_theta at theta = 2

Written 2026-11-05 BEFORE any certification computation. Scope: EXOTIC.md #1 witness (ii) of CORE SYNTHESIS note 2.
Nothing here is progress on RH; conjecture1_proved = False.

## Definitions taken from source (CITED-READ, arXiv 1907.07302v2, Suzuki)
- xi(s) = 2^{-1} s(s-1) pi^{-s/2} Gamma(s/2) zeta(s)  (p.1);  gamma(s) = 2^{-1} s(s-1) pi^{-s/2} Gamma(s/2)  (p.3).
- (1.10) exp(-2 theta xi'/xi(s)) = int K_theta(x) e^{izx} dx, s = 1/2 - iz.   (1.11) exp(-2 theta zeta'/zeta) = sum lambda_theta(n) n^{-s}, Re s > 1.
- (1.12) exp(-2 theta gamma'/gamma(s)) = int g_theta(x) e^{izx} dx, s = 1/2 - iz.   (1.13) K_theta(x) = sum_n lambda_theta(n) n^{-1/2} g_theta(x - log n).
- Thm 1.2 (K-iii): K_theta = 0 for x < 0; p.3 and proof of (K-ii),(K-iii) (p.7, eq. (3.13)): g_theta = 0 on (-inf,0), g_theta real-valued continuous (theta > 1).
- Consequence (one line, PROVED): with s = 1/2 - iz, e^{izx} = e^{(1/2 - s)x}, so
  F(s) := exp(-2 theta gamma'/gamma(s)) = int_0^inf [g_theta(x) e^{x/2}] e^{-sx} dx  (Laplace transform of h(x) := g_theta(x) e^{x/2}),
  and gamma'/gamma(s) = 1/s + 1/(s-1) - (1/2) log pi + (1/2) psi(s/2), hence
  F(s) = pi^theta * exp(-theta psi(s/2)) * exp(-2 theta / s) * exp(-2 theta /(s-1)).
  F is holomorphic on Re s > 1 (essential singularity at s = 1, pole-free elsewhere on the right); the Laplace integral converges
  absolutely for Re s > 1 (from (3.13): h(x) << e^{x} * poly(x)).

## Statement to certify (theta = 2)
S1: g_2(x0) < 0 for each rational x0 in {3/5, 13/20, 1}.          (the EXOTIC #1 claim; EXOTIC's float values: g_2(1.0) = -5.93)
S2 (positivity side, same method): g_2(1/2) > 0.                   (EXOTIC: g_2 > 0 on (0, 0.50])
Hence K_2(x0) = g_2(x0) < 0 for x0 = 3/5, 13/20 < log 2 (K_2 = g_2 alone there, by (1.13) and g = 0 on x < 0), BEFORE any prime enters.
Control C1: the enclosure of g_2(-1/2) contains 0 (exact value 0 by (K-iii)/Prop 3.2).
Control C2 (soft, COMPUTED only): g_2(1/20) is close to 4 pi^2 (1/20) = 1.974 (leading term of (3.13)+(3.9): g_theta(x) ~ 2 pi^theta * (2x)^{theta-1}/Gamma(theta) as x -> 0+).

## Method (rigorous enclosure, every inequality on Arb balls)
Bromwich inversion on the line Re s = c = 3/2 (Im z = 1):
  h(x) = (1/2pi) int_{-inf}^{inf} F(c+it) e^{(c+it)x} dt,  g_2(x) = e^{-x/2} h(x).
(Validity: F in L^1 on the line since |F| << |t|^{-theta} = |t|^{-2}; h continuous and C^1 on (0,inf) by Prop 3.2 / (K-iv), so the
inversion holds pointwise; at x < 0 the integral is exactly 0.)
1. Finite part [-U, U]: python-flint acb.integral (acb_calc_integrate: rigorous Gauss-Legendre with ball error bounds), integrand
   F(c+it) e^{(c+it)x} evaluated with acb digamma (rigorous). Split into chunks. Working precision >= 64 bits; prec raised if needed.
2. Tail |t| > U: explicit bound. For w = a + ib, a,b > 0, Binet's second formula (DLMF 5.9.13 / Whittaker-Watson 12.32 differentiated):
   psi(w) = log w - 1/(2w) - 2 int_0^inf t dt / ((t^2 + w^2)(e^{2 pi t} - 1)),   Re w > 0.
   Since |t^2 + w^2| >= Im(t^2 + w^2) = 2ab and int_0^inf t/(e^{2 pi t}-1) dt = 1/24:  |psi(w) - log w + 1/(2w)| <= 1/(24 a b).
   With w = s/2, a = c/2 = 3/4, b = |t|/2: Re psi(w) >= log|w| - a/(2|w|^2) - 1/(9|t|) >= log(|t|/2) - 2a/t^2 - 1/(9|t|).
   Also Re(1/s) = c/|s|^2 > 0 and Re(1/(s-1)) = (c-1)/|s-1|^2 > 0, so |exp(-2 theta/s)|, |exp(-2 theta/(s-1))| <= 1.
   Hence for |t| >= U:  |F(c+it)| <= pi^theta (2/|t|)^theta E_U,  E_U := exp(theta (2a/U^2 + 1/(9U))).
   Tail of h(x):  |tail| <= (1/2pi) e^{cx} * 2 * pi^theta 2^theta E_U / ((theta-1) U^{theta-1}) = (theta=2)  4 pi E_U e^{cx} / U.
   The tail bound is computed in Arb (as a ball with upper bound) and ADDED to the radius of the finite-part enclosure.
3. Verdict: S1 holds iff the resulting ball for g_2(x0) has upper bound < 0; S2 iff lower bound > 0; C1 iff the ball contains 0.
Target U: 2*10^4 (tail ~ 4 pi * e^{1.5} / 2e4 ~ 3e-3 at x = 1), increased if the balls are too wide.
Fallback if acb.integral is unavailable or too slow: interval Riemann sums on [-U,U] with subinterval balls (still rigorous, wider).

## What would falsify / what I will report
- If any ball for g_2(x0), x0 in {3/5, 13/20, 1}, has upper bound >= 0: S1 NOT certified at that x0 (report as is).
- If the ball for g_2(-1/2) excludes 0: the pipeline is wrong (sign convention or formula); nothing is certified.
- If balls are too wide to decide at the budget (4 CPU-h): report COMPUTED only, with the widths.
- Labels in MEMO.md: PROVED / CITED-READ / CERTIFIED / COMPUTED / FROM MEMORY. The Binet formula is CITED (standard); if I cannot
  confirm the DLMF number by reading it, it is marked FROM MEMORY and additionally spot-checked numerically with Arb.
No Lean, no git, no posts. Environment: [local Python] (python-flint 0.9.0), OPENBLAS/OMP threads = 1.

# MEMO — Lane B1: Arb certification of the sign of Suzuki's archimedean kernel g_theta, theta = 2

Date 2026-11-05. Purpose: upgrade EXOTIC.md #1 (witness (ii) of CORE SYNTHESIS note 2, CORE.md:108-121) from COMPUTED
to CERTIFIED. Nothing here is progress on RH; conjecture1_proved = False. No Lean, no git, no posts, no subagents.
PREREG.md (md5 89e1fbed, written 18:10 EST, before any run) fixed the statement, method and falsifiers; nothing was changed after.

## 1. Definitions (CITED-READ, arXiv 1907.07302v2, Suzuki, read in full via alphaXiv)
- p.1: xi(s) = 2^{-1} s(s-1) pi^{-s/2} Gamma(s/2) zeta(s).  p.3: gamma(s) = 2^{-1} s(s-1) pi^{-s/2} Gamma(s/2).
- (1.10) exp(-2 theta xi'/xi(s)) = int K_theta(x) e^{izx} dx, s = 1/2 - iz.
- (1.11) exp(-2 theta zeta'/zeta(s)) = sum_n lambda_theta(n) n^{-s} (Re s > 1, multiplicative coefficients).
- (1.12) exp(-2 theta gamma'/gamma(s)) = int g_theta(x) e^{izx} dx, s = 1/2 - iz ("shown later": proof of (K-ii),(K-iii), p.7, eq. (3.13)).
- (1.13) K_theta(x) = sum_n lambda_theta(n) n^{-1/2} g_theta(x - log n).
- Thm 1.2 (theta > 1): (K-ii) K_theta real continuous, (1.10) valid for Im z > 1/2; (K-iii) K_theta(x) = 0 for x < 0;
  (K-iv) C^1 off {log n}.  p.3 and p.7: g_theta real-valued, continuous, vanishing on (-inf, 0) (Prop 3.2 + theta > 1).
- Prop 3.2 (p.6): exp(-theta psi(s)) = int_0^inf Psi_theta(x) e^{izx} dx, Im z > -1/2, Psi_theta(x) = Gamma(theta)^{-1} x^{theta-1} + O(x^theta).
  (3.13): g_theta(x) = 2 pi^theta e^{-3x/2} Psi_theta(2x) - 4 theta pi^theta e^{-3x/2} int_0^x Psi_theta(2(x-y)) e^{2y} J_1(2 sqrt(2 theta y))/sqrt(2 theta y) dy.

## 2. Reduction to a Laplace inversion (PROVED, elementary)
With s = 1/2 - iz, e^{izx} = e^{(1/2-s)x}; so (1.12) reads F(s) = int_0^inf h(x) e^{-sx} dx with h(x) := g_theta(x) e^{x/2} and
  F(s) := exp(-2 theta gamma'/gamma(s)) = pi^theta exp(-theta psi(s/2)) exp(-2theta/s) exp(-2theta/(s-1)),
using gamma'/gamma(s) = 1/s + 1/(s-1) - (1/2) log pi + (1/2) psi(s/2) (log-derivative of the displayed gamma(s)).
F is holomorphic on Re s > 1. From (3.13), h(x) << e^{x} poly(x), so the Laplace integral converges absolutely on Re s = c for any c > 1;
on such a line |F(c+it)| << |t|^{-theta} (Stirling), so F in L^1(line) for theta = 2 and, h being continuous and C^1 on (0,inf) (Prop 3.2,
(K-iv)), the Bromwich inversion holds pointwise:
  h(x) = (1/2pi) int_R F(c+it) e^{(c+it)x} dt,   g_theta(x) = e^{-x/2} h(x);  and the integral is exactly 0 for x < 0 (CITED-READ: g = 0 on x < 0).
Schwarz reflection (F real on the real axis) gives F(c-it) = conj F(c+it), so int_{-U}^{U} = 2 Re int_0^U.

## 3. Tail bound (PROVED from CITED-READ DLMF 5.9.15)
DLMF 5.9.15 (Re w > 0; read on dlmf.nist.gov 2026-11-05): psi(w) = ln w - 1/(2w) - 2 int_0^inf t dt / ((t^2+w^2)(e^{2 pi t}-1)).
For w = a+ib, a,b > 0: |t^2 + w^2| >= Im(t^2+w^2) = 2ab for every real t, and int_0^inf t/(e^{2 pi t}-1) dt = Gamma(2)zeta(2)/(2pi)^2 = 1/24.
Hence |psi(w) - ln w + 1/(2w)| <= 1/(24ab).  With w = s/2, s = c+it, a = c/2 = 3/4, b = |t|/2:
  Re psi(w) >= ln|w| - a/(2|w|^2) - 1/(9|t|) >= ln(|t|/2) - 2a/t^2 - 1/(9|t|).
Also Re(1/s) = c/|s|^2 > 0 and Re(1/(s-1)) = (c-1)/|s-1|^2 > 0, so the two exp(-2theta/.) factors have modulus <= 1. Therefore for |t| >= U:
  |F(c+it)| <= pi^theta (2/|t|)^theta E_U,  E_U := exp(theta(2a/U^2 + 1/(9U))),
and (theta = 2)  |h(x) - (1/2pi) int_{-U}^{U} ...| <= (1/2pi) e^{cx} 2 pi^2 4 E_U / U = 4 pi E_U e^{cx} / U.
(Arb spot-check of 5.9.15 at w = 0.75 + 50i: 30 matching digits against mpmath digamma; a sanity check, not part of the proof.)

## 4. Computation (CERTIFIED: every number below is an Arb ball; python-flint 0.9.0, acb_calc_integrate, prec 80 bits)
Script certify_g2.py (md5 5dc4e3a8). Integrand F(c+it) e^{(c+it)x} on chunks of length 20 over [0, U] via acb.integral; the integrand
returns NaN (forcing bisection) on any evaluation ball whose Re s is not provably > 1, so the holomorphy precondition of acb_calc_integrate
is enforced on every ball. The tail bound of §3 is computed in Arb (upper bound .upper()) and added as a symmetric error to the finite part.
c = 3/2, theta = 2, x in {-1/2, 1/20, 1/2, 3/5, 13/20, 1}. Outputs: certify_g2_U20000.json (md5 see below), certify_g2_U100000.json.

Enclosures (U = 100000; the U = 20000 and U = 400 enclosures are nested-consistent with these):
| x      | g_2(x) enclosure                    | lower        | upper        | tail bound  | verdict |
| -1/2   | [+/- 7.63e-5]                       | -7.622e-5    | +7.622e-5    | 5.94e-5     | C1 PASS: contains 0 (exact value 0) |
| 1/20   | [1.648 +/- 1.59e-4]                 | 1.64784      | 1.64811      | 1.35e-4     | C2 soft (see below) |
| 1/2    | [0.251 +/- 6.56e-4]                 | 0.251242     | 0.251656     | 2.66e-4     | S2 CERTIFIED: g_2(1/2) > 0 |
| 3/5    | [-1.417 +/- 5.31e-4]                | -1.416928    | -1.416470    | 3.09e-4     | S1 CERTIFIED: g_2(3/5) < 0 |
| 13/20  | [-2.220 +/- 7.21e-4]                | -2.219761    | -2.219280    | 3.33e-4     | S1 CERTIFIED: g_2(13/20) < 0 |
| 1      | [-5.931 +/- 8.24e-4]                | -5.930859    | -5.930176    | 5.63e-4     | S1 CERTIFIED: g_2(1) < 0 |
U = 20000 (same signs): g_2(3/5) in [-1.41784, -1.41555], g_2(13/20) in [-2.22072, -2.21832], g_2(1) in [-5.93223, -5.92881],
g_2(1/2) in [0.25041, 0.25248], g_2(-1/2) in [-3.81e-4, 3.81e-4].

Control C2 (COMPUTED, soft): the leading term of (3.13)+(3.9) gives g_2(x) ~ 4 pi^2 x = 1.974 at x = 1/20; the certified value 1.648
differs by the O(x^theta) and J_1-integral corrections (relative size ~ x), i.e. consistent in sign and order; not a certificate.
EXOTIC's float values (trapezoid, h = 0.01): g_2(1.0) = -5.93 (certified ball [-5.93086, -5.93018]: agrees), g_2(-0.5) = -9e-8 (ok).

## 5. Certified statement
(S1, CERTIFIED) For theta = 2, g_2(3/5) < 0, g_2(13/20) < 0, g_2(1) < 0, with the enclosures above.
(S2, CERTIFIED) g_2(1/2) > 0. So g_2 changes sign on (1/2, 3/5).
(Corollary, PROVED from (1.13) + g = 0 on x < 0, CITED-READ) For 0 <= x < log 2 = 0.693..., K_2(x) = lambda_2(1) g_2(x) = g_2(x)
(lambda_theta(1) = 1 from (1.11) at n = 1). Hence K_2(3/5) < 0 and K_2(13/20) < 0: Suzuki's kernel K_2 is negative BEFORE the first
prime shift enters, although all lambda_2(n) >= 0 (EXOTIC #1, one-line PROVED). The archimedean factor destroys the Euler-product sign.
Not certified here (not claimed): the full sign pattern on [0.6, 1.7] and the re-positivity near 1.8 (EXOTIC's grid statements), and any
statement for theta != 2.

## 6. Labels summary
CITED-READ: 1907.07302 (1.10)-(1.13), Thm 1.2, Prop 3.2, (3.13); DLMF 5.9.15.   PROVED: §2 reduction, §3 tail bound, §5 corollary.
CERTIFIED: §4 table (Arb balls; both sides of every inequality are ball bounds).   COMPUTED: control C2 comparison.   FROM MEMORY: none.
Cost: U=400 probe 0.7 s, U=20000 16 s wall (47 CPU-s), U=100000 71 s wall (212 CPU-s), 4 workers; total < 0.1 CPU-h of the 4 CPU-h budget.
Files: laneB/b1/{PREREG.md, MEMO.md, certify_g2.py, certify_g2_U400_probe.json, certify_g2_U20000.json, certify_g2_U100000.json,
run_U20000.log, run_U100000.log, DONE}.

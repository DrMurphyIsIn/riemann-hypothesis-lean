# CX-1 / X1a: the one-prime function c*_L(Gamma, q, r) and the two-prime region

2026-10-17. Round CX-1 (lead: [session id]), track X1a as briefed by the lead. One agent, one session,
**unreviewed** until bb (the Riemann Auditor) records this memo. **conjecture1_proved = False. Nothing here is progress on RH**:
this memo computes the window data that KT-CX1 v2 (PLAN.md Addendum 1, in force) says decides targets T1 and T1b, and
certifies what can be certified about it. It scores no candidate (X2 does that) and proves no positivity theorem.

Read first, fully: `cx1/PLAN.md` (md5 at reading `1a7beffb`, Addenda 1 and 2 included), W1's `crossings.md` section 0 and
section 10 (file md5 `dbdd71d9`, the version PLAN cites; W4's `window.md` d0027e61 skimmed for the banked windows only), W1's `wobjects.py`, `wf64.py`, `wcert2.py` and (for the arb helpers it calls)
`wcert.py`. Inherited files were read only; everything written is under `cx1/X1a/`.

Labels: **PROVED** (argued here, elementary, from the explicit formula as W1 states it), **CERTIFIED** (python-flint arb ball
arithmetic, every operation enclosed; the certificate is for one explicit test function, and says only what the sentence says),
**COMPUTED** (float64 on W1's Legendre class; noise ~1e-12 at N <= 192, below ~1e-10 at the smallest eigenvalues used),
**CITED-READ** (file read this session), **FROM MEMORY**.

Scripts (python3 3.9.6, numpy 1.23.5, scipy 1.13.1, python-flint 0.6.0; all under `X1a/out/`, BLAS pinned to one thread in every
process; at most 12 processes):

| file | does | writes |
|---|---|---|
| `cstar_lib.py` | the engine: W1's `wf64.Window` (same nodes, same E(u) matrices, same Legendre class) with the three Gamma shapes at conductor 1, `B(shape, q, r) = arch + pole`, the atoms `A_2`, `A_3`, the admissible interval `[c_lo, c_hi]` (section 2), the two-prime boundary; self-test against W1 | self-test |
| `cstar_grid.py` | `[c_lo, c_hi]` for 30 data sets x 35 L x N in {32, 64, 96, 128, 192} (5250 rows, 9 s on 12 cores) | `cstar_grid.json/csv`, `witness/w_L*_N*.npz` |
| `xcert.py` | CERTIFIED pieces B(g), A_2(g), A_3(g) of an exact dyadic witness (W1's `wcert2` route: exact polynomial autocorrelation, enclosed kernel moments, Bessel in arb); one-sided bounds, negativity, emptiness | library |
| `cert_runs.py` | the 62 certificates of section 5 (2048 bits, N = 128 witnesses) | `cert_runs.json/txt` |
| `cert_extra.py` | zeta's two-prime slacks certified; arch + pole negative on odd g certified | `cert_extra.json/txt` |
| `xcert_matrix.py` | CERTIFIED **class-restricted** positive definiteness: the whole form matrix on the degree-< N class as balls, Cholesky in ball arithmetic (section 5.4) | `cert_matrix.json/txt` |
| `tw_cross.py` | TW's crossing reproduced from c_hi; the shape of c_hi at the entry of 2; EPQ2's effective frame | `tw_cross.json/txt` |
| `qthresh.py` | conductor thresholds: the least q at which a given range of c(2) is admissible (section 4.3) | `qthresh.json/txt` |
| `twoprime.py`, `needle.py` | the two-prime region R_L for ten frames at L = 0.55, 0.60, 0.65, 0.69; the geometry of zeta's needle | `twoprime.json/txt`, `needle.json/txt`, `witness/tp_*.npz` |

---

## 0. One screen

**Definitions (section 2).** For a frame (Gamma, q, r) and a window half-width L, B_L(g) := arch_{Gamma,q}(g) + pole_r(g) and
A_n(g) := 2 n^{-1/2} f(log n) (W1's atom at log n with unit coefficient; f = g * g~). The prime side for 2L < log 3 is exactly
-c(2) A_2(g) with c(2) = Lambda_F(2). The **admissible interval** I_L(Gamma, q, r) := {c in R : B_L - c A_2 >= 0 on all g supported in
[-L, L]} is a closed interval [c_lo, c_hi] (possibly empty). The lead's c*_L is c_hi; the lead's c_*^- is c_lo. **The interval is not
always of the form [negative, positive]: in zeta's frame c_lo > 0 from L = 0.38 on (section 3.1), because arch + pole is
indefinite on odd test functions (PROVED sign, CERTIFIED instance), so the prime at 2 is needed for positivity there.**

**Headline (zeta's frame (Gamma_R(s), q = 1, r = 1)).** The admissible interval collapses onto log 2 across T1 (COMPUTED, N = 192,
converged to the digits shown; outer bounds CERTIFIED at the marked rows, section 5.1):

| 2L | I_L = [c_lo, c_hi] | c_hi - log 2 | log 2 - c_lo |
|---|---|---|---|
| 0.7160 (TW's L = 0.358008) | [-1.12659, 1.85090] (CERTIFIED c_hi <= 1.8517855 at N = 128; Lambda_TW(2) = 1.8567864 lies above it) | 1.16 | 1.82 |
| 0.80 | [0.54167, 0.73214] | 3.9e-2 | 1.5e-1 |
| 0.90 | [0.67936, 0.69456] | 1.4e-3 | 1.4e-2 |
| 1.00 | [0.69231, 0.69320] (CERTIFIED c_lo >= 0.69231014, c_hi <= 0.69319867) | 5.1e-5 | 8.4e-4 |
| **1.07** (T1's lower end) | **[0.6930290, 0.6931537]** (CERTIFIED c_lo >= 0.69302892, c_hi <= 0.69315368) | **6.5e-6** | **1.2e-4** |
| 1.0986 (T1's upper end, L = 0.5493) | **[0.6930916, 0.6931493]** (CERTIFIED c_lo >= 0.69309160, c_hi <= 0.69314933) | **2.1e-6** | **5.6e-5** |

log 2 = 0.6931471806. So **every window-data point with zeta's Gamma, conductor and pole that is positive throughout T1 has
c(2) in [log 2 - 5.6e-5, log 2 + 2.2e-6]** (the CERTIFIED outer bounds at L = 0.5493 < (log 3)/2 bound the T1-wide intersection by
nesting). In the two-prime window the needle shrinks further: with c(3) = log 3 fixed, c(2) in [log 2 - 5.6e-8, log 2 + 1.0e-9] at
L = 0.65 and in [log 2 - 1.9e-9, log 2 + 2.4e-11] at L = 0.69 (CERTIFIED outer bounds); with c(2) = log 2 fixed, c(3) in
[log 3 - 3.4e-5, log 3 + 4.5e-6] at 0.65 and [log 3 - 6.1e-7, log 3 + 5.4e-8] at 0.69 (CERTIFIED). **With any integrality of a(2)
(c(2) = a(2) log 2, a(2) in Z) the window image of a positive class in zeta's frame is zeta's point**: section 6.

**The other frames are wide** (COMPUTED intervals at 2L = log 3, N = 192; outer bounds CERTIFIED at L = 0.549 for every row, section 5.2):

| frame (Gamma, q, r) | I_L at 2L = 1.098 | object in the frame, its c(2) | inside? room above / below |
|---|---|---|---|
| (R, 1, 1) | [0.693090, 0.693149] | zeta, log 2 | yes; 2.2e-6 / 5.7e-5 |
| (R, 1, 0), (R, 2, 0), (R, 3, 0), (R1, 1, 0), (C, 5, 0) | **EMPTY** (CERTIFIED at L = 0.36 and 0.549) | no object (no primitive even chi mod q <= 3; no odd chi mod 1) | no c(2) at all |
| (R, 4, 0) | [-1.4699, -1.3968] | none | a window-data curiosity: only c(2) near -1.43 |
| (R, 5, 0) | [-1.7911, -0.5658] | L(s, chi_5): chi(2) = -1, c(2) = -log 2 | yes; 0.127 / 1.098. **c(2) = 0 and +log 2 are EXCLUDED** (CERTIFIED) |
| (R, 8, 0) | [-2.4651, 0.5164] | L(s, chi_8): c(2) = 0 | yes; 0.52 / 2.47. **c(2) = +log 2 EXCLUDED** (CERTIFIED) |
| (R, 9, 0) | [-2.6336, 0.7465] | Gdiv (no pole term, c(2) = log 2) | yes; 0.053 / 3.33 (Gdiv crosses at 0.553 on c(3) = 3 log 3, W1) |
| (R, 12, 0), (R, 13, 0) | [-3.04, 1.28], [-3.16, 1.42] | chi_12 (c(2) = 0), chi_13 (c(2) = -log 2) | yes, wide |
| (R, 81, 1) | [-5.69, 6.92] | H, log 2 | yes, wide (H crosses at 1.1295 on c(9) = 15 log 3, W1) |
| (R, 2, 1), (R, 3, 1), (R, 5, 1) | [-0.39, 1.68], [-0.98, 2.26], [-1.72, 2.98] | none in degree 1 (a pole forces q = 1) | (R, 2, 1, -log 2) EXCLUDED (CERTIFIED) |
| (R1, 3, 0) | [-1.0704, -0.6532] | L(s, chi_-3): c(2) = -log 2 | yes; **0.040** / 0.377. **c(2) = 0 EXCLUDED** (CERTIFIED) |
| (R1, 4, 0) | [-1.4862, 0.1654] | L(s, chi_-4): c(2) = 0 | yes; 0.165 / 1.49 |
| (R1, 5, 0) | [-1.8073, 0.6342] | DH: c(2) = kappa log 2 = 0.1969 | yes; 0.437 / 2.00. **c(2) = +log 2 EXCLUDED** (CERTIFIED) |
| (R1, 7, 0), (R1, 8, 0) | [-2.29, 1.25], [-2.48, 1.48] | chi_-7 (c(2) = +log 2), chi_-8 (0) | yes, wide |
| (C, 5, 1) | [-1.20, 1.39] | EPQ2's effective frame (atom c(0) = log 2 = conductor 20 -> 5, section 2.5); its real atoms sit at log(3/2), log(9/4), ... | n/a (not a one-prime object) |
| (C, 20, 1) | [-3.21, 3.71] | EP5: c(2) = 0 | yes, wide |
| (C, 20, 0) | [-3.28, -0.37] | none | c(2) = 0 EXCLUDED (CERTIFIED) |

**Structure (section 2, PROVED):** (a) I_L is non-increasing in L (nesting); (b) B_{Gamma,q,r} = B_{Gamma,1,r} + (log q) ||g||^2 for all
three shapes, so I_L(q) is nested increasing in q with c_hi(q) - c_hi(q') >= log(q/q')/sqrt 2 and c_lo(q') - c_lo(q) >= log(q/q')/sqrt 2;
(c) the pole term is 2 Phi_g(0) Phi_g(1) = +2 Phi_g(1)^2 on even g and -2 Phi_g(1)^2 on odd g, so r = 1 widens the interval on the even
block and narrows it on the odd block, and no inclusion holds for the full interval; (d) A_2 is indefinite as soon as 2L > log 2, so
negative c(2) is constrained by c_lo; (e) an atom c(0) = log m (a(1) = 0, first coefficient at m) is exactly the conductor shift
q -> q/m^2.

**Reproductions (COMPUTED):** TW's crossing is the solution of c_hi(L; R, 1, 1) = Lambda_TW(2) = 2.6788 log 2: L = 0.357961 at N = 192
(W1's bracket (0.3578, 0.3580], certified 0.358008), and the CERTIFIED re-run of W1's witness gives -8.2966e-6 as W1 did. bb's
"crossings sit just past (log n_0)/2" is the shape of c_hi: it falls from +infinity at 2L = log 2 to 2.68 log 2 within 2L - log 2 = 0.023,
to 1.1 log 2 by 2L = 0.80 and to 1.00001 log 2 by 2L = 1.07 (table in section 3.2).

**For KT-CX1 v2 (section 6).** At T1 the class-theorem question decomposes frame by frame and is decided by the intervals above. The
worst case is zeta's own frame, where the interval is 5.6e-5 wide against widths >= 0.07 elsewhere, and zeta sits 2.2e-6 below its
top; a class containing zeta and integral a(2) has window image = zeta's point in that frame (item 0(i): banking in class clothing),
and the rest of such a class theorem is a positivity statement for other frames, which by (b) reduces to one positivity theorem per
(Gamma, r) at a threshold conductor (section 4.3) -- a window-GRH-type statement over a fake-free class (outcome D(3)). What this memo
can NOT certify: any lower bound on c_hi or upper bound on c_lo for the full class (a positivity theorem); section 5.4 gives the
class-restricted certified version and says why it does not extend.

---

## 1. The form, the normalisation, the atom (PROVED / standard; W1's code lines quoted)

W1's convention (`wobjects.py` lines 5-13, `wf64.py` lines 10-13, CITED-READ): g real, supported in [-L, L], f = g * g~,
f(u) = int g(v) g(v - u) dv, f(0) = ||g||^2, and for Lambda_F(s) = Q^s prod_j Gamma(lam_j s + mu_j) F(s) = Lambda_F(1 - s),
-F'/F(s) = sum_lambda c(lambda) e^{-lambda s},

  Q_L^F(g) = ||g||^2 [2 log Q + sum_j 2 lam_j psi(a_j)] + int_0^oo (f(0) - f(u)) K_F(u) du            (arch)
           + r [Phi_f(0) + Phi_f(1)]                                                                      (pole)
           - sum_lambda c(lambda) e^{-lambda/2} 2 f(lambda),                                               (prime)

a_j = lam_j/2 + mu_j, K_F(u) = sum_j 2 e^{-a_j u/lam_j}/(1 - e^{-u/lam_j}), Phi_f(s) = int f(u) e^{(s - 1/2)u} du. W1 verified that
Q_L^F(g) equals the zero sum sum_rho Phi_f(rho) over the complete zero lists to 3e-13 for six objects (`check_ef`, crossings.md
section 2), so Q_L^F IS the Weil zero sum on the window.

**The atom.** `wf64.py:93` builds the prime matrix of one support point as `M = -2 * c * math.exp(-lam / 2) * self.Elam[lam]`, i.e.
the prime side is -sum_lambda c(lambda) [2 e^{-lambda/2} f(lambda)]. Define A_n(g) := 2 n^{-1/2} f(log n). Then for 2L < log 3 the
whole prime side is **-c(2) A_2(g)** with **c(2) = Lambda_F(2)**, the coefficient of 2^{-s} in -F'/F, and the n^{-1/2} sits inside the
atom. For an ordinary Dirichlet series with a(1) = 1, c(2) = a(2) log 2 (`wobjects.neg_logderiv`, line 126: c[d] = a[d] log d - ...,
and nothing is subtracted at d = 2). Zeta: c(2) = log 2 (`mangoldt`). The other objects' c(2), from W1's code (CITED-READ):
TW: Lambda(2)(1 - 2 * 2^{-0.15} cos(gamma_0 log 2)) = 1.8567864 (`wobjects.py:147`); Gdiv, H: log 2 (p = 2 is not 3; `:286`);
DH: kappa log 2 = 0.1969086 with kappa = (sqrt(10 - 2 sqrt 5) - 2)/(sqrt 5 - 1) (`wcert.py:221`, a(2) = kappa); EP5: 0 (r_Q(2) = 0,
`harness` coefficients: [0, 2, 0, 0, 2, 2, 4, 0, 0, 6, 0] for n <= 10; m^2 + 5 n^2 = 2 is insoluble); EPQ2: a(1) = 0, section 2.5.
For 2L in [log 3, log 4) the prime side is -c(2) A_2 - c(3) A_3 (n = 4 enters at log 4 = 1.3863).

**Conductors.** With the Gamma shapes in use, Q = sqrt(q/pi) for Gamma_R(s) and Gamma_R(s+1), Q = sqrt(q)/(2 pi) for
Gamma_C(s) = 2 (2 pi)^{-s} Gamma(s); so 2 log Q = log q + const(shape). Checked against W1's five Gamma records (`cstar_lib.py`
self-test: R at q = 1, R1 at q = 5, C at q = 20, G at q = 9, H at q = 81 all agree to 1e-16).

**The class.** W1's: g = sum_{j < N} c_j phi_j(u/L)/sqrt L, phi_j orthonormal Legendre, ||g||^2 = |c|^2; the form is block-diagonal
in the parity of j because f_cross(u) for g = g_even + g_odd is odd in u and the form only sees even functions of u (W1 section 2).
`cstar_lib.OnePrime(L, N)` wraps one `wf64.Window(L, N, objects=())` and reads off `kern[shape]`, `pole`, `E(log 2)`, `E(log 3)`;
B(shape, q, r) = (const_1(shape) + log q + tail) I + kern[shape] + r pole. Cross-check: Q(zeta data) at L = 0.5, N = 64 gives
lambda_min = 9.3521105e-7 against W1's `Window.lam_min("zeta")` = 9.3521106e-7 (same matrices to 1e-14).

## 2. The admissible interval and its structure (PROVED unless marked)

**Definition.** For the frame (Gamma, q, r) and the window L,

  I_L(Gamma, q, r) := {c in R : B_L(g) - c A_2(g) >= 0 for every g in L^2 supported in [-L, L] with B_L(g) finite}.

Each g contributes the half-line {c : c A_2(g) <= B_L(g)}; the intersection of half-lines is a closed interval (or empty), so
I_L = [c_lo, c_hi] with

  c_hi = inf {B(g)/A_2(g) : A_2(g) > 0},   c_lo = sup {B(g)/A_2(g) : A_2(g) < 0},

non-empty iff c_lo <= c_hi and B(g) >= 0 whenever A_2(g) = 0. The lead's c*_L := sup{c >= 0 : PSD} is c_hi when c_hi >= 0 (and
undefined when I_L is empty or lies in c < 0, which happens: section 3.3); the lead's c_*^- is c_lo. **Remark.** When B is positive
definite, c_lo < 0 < c_hi and the "generalised eigenvalue" description holds: c_hi = 1/mu_max, c_lo = 1/mu_min for the pencil
A_2 v = mu B v. When B is indefinite the pencil form fails, and c_lo may be positive. The engine (`OnePrime.interval`) handles both:
lambda_min(B - cA_2) is concave in c; its maximiser c_0 is found by golden section; if the maximum is <= 0 the interval is empty on the
class (and then on every larger class); otherwise B' = B - c_0 A_2 > 0 and I = c_0 + [1/mu_min, 1/mu_max] for the pencil of (A_2, B').
The extremal pencil vectors are exact witnesses: B(v) = c_hi A_2(v) with A_2(v) > 0, B(w) = c_lo A_2(w) with A_2(w) < 0.

**(a) Monotone in L.** For L <= L' every g admitted at L is admitted at L', and Q_L^F(g) does not depend on L (the prime sum runs
over lambda < 2L, but f(lambda) = 0 for lambda >= 2L anyway). So I_{L'} is an intersection over a larger set: I_{L'} subset I_L.
Hence c_hi is non-increasing and c_lo non-decreasing in L, and "positive throughout T1" for a one-prime data point means
c(2) in I_L at the right end of T1. PROVED. For 2L <= log 2, A_2 = 0 and I_L = R iff B_L >= 0; in zeta's frame B_L = Q_L^zeta there, which
KWin proves PSD (CITED, on main), so I_L = R for 2L <= log 2 in zeta's frame.

**(b) Dependence on q.** 2 log Q = log q + const(shape) (section 1), so B_{Gamma,q,r} = B_{Gamma,1,r} + (log q) ||g||^2 exactly, for
every g. For q >= q': B_q - c A_2 = (B_{q'} - c A_2) + log(q/q') ||g||^2 >= B_{q'} - c A_2, so I_L(q') subset I_L(q): the admissible set
is nested increasing in q, c_hi non-decreasing, c_lo non-increasing. Quantitatively, |f(log 2)| <= f(0) (Cauchy-Schwarz), so
|A_2(g)| <= sqrt 2 ||g||^2 and

  c_hi(q) >= c_hi(q') + log(q/q')/sqrt 2,   c_lo(q) <= c_lo(q') - log(q/q')/sqrt 2.

PROVED. (Data: (R,1,1) -> (R,2,1) at L = 0.549 moves c_hi by +0.989 and c_lo by -1.084, both >= log 2/sqrt 2 = 0.490.) Consequence: a
frame's interval at conductor q_0 gives every q >= q_0 for free, with room growing like log q/sqrt 2; the worst conductor of any class
is its smallest. In zeta's frame q = 1 is the minimum possible.

**(c) r = 1 versus r = 0.** Phi_f(1) = int int g(v) g(v - u) e^{u/2} dv du = Phi_g(1) Phi_g(0) with Phi_g(s) = int g(u) e^{(s-1/2)u} du,
and Phi_f(0) is the same product, so pole(g) = 2 Phi_g(0) Phi_g(1) (this is `wcert2.py:172`, `pole = 2 * P0 * P1`). For even g,
Phi_g(0) = Phi_g(1) and pole = +2 Phi_g(1)^2 >= 0; for odd g, Phi_g(0) = -Phi_g(1) and pole = -2 Phi_g(1)^2 <= 0. Since the form
decomposes over parity (section 1), I_L = I_L^even cap I_L^odd, and the pole term enlarges I^even and shrinks I^odd:

  I^even(r = 0) subset I^even(r = 1),   I^odd(r = 1) subset I^odd(r = 0),

with no inclusion for the full interval in general. PROVED. In the data (section 3) c_hi is attained on the even block and c_lo on
the odd block in every frame and at every L >= 0.37, so in practice the pole raises c_hi (a lot) and raises c_lo (a little): compare
(R, 5, 1) = [-1.72, 2.98] with (R, 5, 0) = [-1.79, -0.57] at L = 0.549. **The sign fact has a consequence for zeta:** on odd g the pole
term is negative, and arch alone is not positive on the odd block past L ~ 0.38, so B = arch + pole is indefinite there (CERTIFIED
instances: B(g)/||g||^2 <= -7.80e-2 at L = 0.40 and <= -4.30e-1 at L = 0.549 for explicit odd g, `cert_extra.txt`). Zeta's form is
still positive on those g only because A_2(g) < 0 there (f(log 2) < 0 for odd g on a short window: v and v - log 2 straddle 0), so
the prime term -log 2 A_2(g) is positive. This is why c_lo > 0 in zeta's frame: **positivity in zeta's frame on odd test functions
past 2L = 0.76 is carried by the prime 2 against the pole**, and any argument for it must use a LOWER bound on Lambda_F(2).

**(d) Negative c(2).** A_2 is indefinite on the class as soon as 2L > log 2: odd g as above give A_2(g) < 0, even edge-concentrated g
give A_2(g) > 0 (both signs appear among the pencil eigenvalues at every L in the grid). So c_lo is a genuine constraint, and when B
is PD it is the "most negative c(2) allowed". For the degree-1 objects c(2) = chi(2) log 2 in {-log 2, 0, log 2}, so c_lo decides the
chi(2) = -1 characters (chi_5, chi_-3, chi_13 in the grid): sections 3.3 and 4.

**(e) The atom c(0) (a(1) = 0).** If a(1) = 0 and the first non-zero coefficient is a(m), F = a(m) m^{-s} H(s) with h(1) = 1 and
-F'/F = log m - H'/H: an atom c(0) = log m at lambda = 0 (W1, EPQ2: m = 2). Its prime-side term is -2 c(0) f(0) = -2 log m ||g||^2,
which is exactly the change of 2 log Q ||g||^2 under q -> q/m^2 (section 1: 2 log Q = log q + const for all three shapes). PROVED.
So the a(1) = 0 case needs no new function: EPQ2's frame (Gamma_C, q = 20, r = 1, c(0) = log 2) IS the frame (Gamma_C, 5, 1), which W1
already read off ("effective conductor 5", crossings.md section 4.2). The analogous bound "largest c(0) keeping the form PSD with no
other atom inside" is lambda_min(B_{Gamma,q,r})/2 on the class (an upper bound for the full class): at L = 0.549, (C, 20, 1) has
lambda_min(B) = 1.909, so c(0) <= 0.954 (COMPUTED); EPQ2's log 2 = 0.693 is inside, and its crossing at 0.4139 comes from its
generalised primes 3/2 and 9/4 (section 3.4), not from the atom. For a(1) = m != 0, 1 one normalises (W1 did for EP5: a(1) = 2 -> 1,
Addendum 1 fix 1) and there is no atom.

## 3. The computation (COMPUTED; `cstar_grid.py`, N = 32 ... 192)

Grid: 35 values of L from 0.3466 (2L = 0.6932, just above log 2 = 0.693147) to 0.5493 (2L = 1.0986, just below log 3 = 1.098612), with
0.358008 (TW), 0.413867 (EPQ2), 0.5 (KWin2), 0.535 (2L = 1.07, W4's bank) among them; 30 frames: (R, q, r) for q in {1, 2, 3, 4, 5, 8, 9,
12, 13, 81} and r in {0, 1}, (R1, q, 0) for q in {1, 3, 4, 5, 7, 8}, (C, q, r) for q in {5, 20}, r in {0, 1}; N in {32, 64, 96, 128, 192}.

**Convergence in N.** The classes nest, so c_hi(N) decreases and c_lo(N) increases with N (every row obeys this). In zeta's frame
the N = 128 -> 192 change is 1.4 at L = 0.3466 (the entry of 2: the extremal g is edge-concentrated and not resolved), 8e-3 at
L = 0.35, 6e-4 at 0.36, 8e-6 at 0.40, 2e-8 at 0.50 and 1e-9 at 0.549 for c_hi; 3e-8 at 0.549 for c_lo (full table in section 3.1). So
the digits quoted at 2L >= 0.80 are converged to the class limit at the level shown; at 2L < 0.72 the quoted values are upper bounds
on c_hi (lower on c_lo) still moving in N, and their true values are larger (smaller). The noise floor: lambda_min values used are
>= 1e-6 (zeta's frame near log 3) against float noise ~1e-12.

### 3.1 Zeta's frame (Gamma_R(s), q = 1, r = 1), N = 192

| L | 2L | c_lo | c_hi | c_hi - log 2 | log 2 - c_lo | c_hi(128) - c_hi(192) | c_lo(192) - c_lo(128) | B on the class |
|---|---|---|---|---|---|---|---|---|
| 0.3466 | 0.6932 | -14.85 | +14.87 | 1.4e+1 | 1.6e+1 | 1.4e+0 | 1.3e+0 | PD (1.33e-3) |
| 0.347 | 0.6940 | -7.497 | +7.588 | 6.9e+0 | 8.2e+0 | 1.4e-1 | 1.3e-1 | PD |
| 0.348 | 0.6960 | -5.294 | +5.522 | 4.8e+0 | 6.0e+0 | 2.5e-2 | 2.5e-2 | PD |
| 0.35 | 0.7000 | -3.531 | +3.927 | 3.2e+0 | 4.2e+0 | 7.9e-3 | 6.8e-3 | PD |
| 0.355 | 0.7100 | -1.6925 | +2.3215 | 1.6e+0 | 2.4e+0 | 1.8e-3 | 1.1e-3 | PD |
| 0.358008 | 0.7160 | -1.12659 | +1.85090 | 1.16e+0 | 1.82e+0 | 8.8e-4 | 3.9e-4 | PD (1.10e-3) |
| 0.36 | 0.7200 | -0.85275 | +1.63160 | 9.4e-1 | 1.5e+0 | 5.7e-4 | 1.9e-4 | PD |
| 0.37 | 0.7400 | -0.07299 | +1.06190 | 3.7e-1 | 7.7e-1 | 1.2e-4 | 4.2e-6 | PD (1.06e-3) |
| 0.38 | 0.7600 | +0.26871 | +0.85715 | 1.6e-1 | 4.2e-1 | 3.9e-5 | 8.9e-6 | indefinite (odd, -0.02) |
| 0.40 | 0.8000 | +0.54167 | +0.73214 | 3.9e-2 | 1.5e-1 | 8.1e-6 | 1.3e-5 | indefinite (odd, -0.08) |
| 0.42 | 0.8400 | +0.63472 | +0.70343 | 1.0e-2 | 5.8e-2 | 2.4e-6 | 7.9e-6 | indefinite (odd, -0.13) |
| 0.45 | 0.9000 | +0.67936 | +0.69456 | 1.4e-3 | 1.4e-2 | 4.4e-7 | 2.9e-6 | indefinite (odd, -0.21) |
| 0.48 | 0.9600 | +0.69037 | +0.69333 | 1.9e-4 | 2.8e-3 | 6.6e-8 | 8.6e-7 | indefinite (odd, -0.28) |
| 0.50 | 1.0000 | +0.692310 | +0.693199 | 5.1e-5 | 8.4e-4 | 1.9e-8 | 3.0e-7 | indefinite (odd, -0.32) |
| 0.52 | 1.0400 | +0.692896 | +0.693164 | 1.7e-5 | 2.5e-4 | 6.1e-9 | 9.2e-8 | indefinite (odd, -0.37) |
| 0.535 | 1.0700 | +0.6930290 | +0.6931537 | 6.5e-6 | 1.2e-4 | 3.6e-9 | 3.6e-8 | indefinite (odd, -0.40) |
| 0.54 | 1.0800 | +0.6930528 | +0.6931515 | 4.4e-6 | 9.4e-5 | 2.6e-9 | 3.1e-8 | indefinite (odd, -0.41) |
| 0.545 | 1.0900 | +0.6930734 | +0.6931501 | 2.9e-6 | 7.4e-5 | 1.9e-9 | 2.7e-8 | indefinite (odd, -0.42) |
| 0.549 | 1.0980 | +0.6930903 | +0.6931494 | 2.2e-6 | 5.7e-5 | 1.0e-9 | 3.2e-8 | indefinite (odd, -0.43) |
| 0.5493 | 1.0986 | +0.6930916 | +0.6931493 | 2.1e-6 | 5.6e-5 | 9.6e-10 | 3.3e-8 | indefinite (odd, -0.43) |

c_hi is attained on the even block and c_lo on the odd block at every L. Anatomy of the extremal test functions at L = 0.549 (N = 192,
Rayleigh pieces, unnormalised): even (c_hi): const -2.146e6, kernel +1.227e6, pole +0.931e6, B = +1.279e4, A_2 = +1.845e4; odd (c_lo):
const -2.290e6, kernel +2.165e6, pole -1.703e4, B = -1.418e5, A_2 = -2.047e5. The extremal g are nearly in the kernel of B - log 2 A_2
(they are, up to the room, zeta's near-minimisers: B/A_2 = log 2 + 2.2e-6 and log 2 - 5.7e-5), and the pieces show the mechanism of (c):
on the odd block B itself is negative (-1.4e5) and the prime term +log 2 * 2.05e5 restores positivity.

**The room shrinks with zeta's margin.** c_hi - log 2 = inf_{A_2 > 0} Q^zeta(g)/A_2(g), so it is bounded by lambda_min^zeta(L) times
||g||^2/A_2(g) at a near-minimiser; the ratio (c_hi - log 2)/lambda_min^zeta is 88 at L = 0.45, 55 at 0.50, 39 at 0.549 (lambda_min from
W1 section 10: 1.615e-5, 9.334e-7, 5.6e-8), i.e. the room above zeta is of the order of zeta's certified margin, and the room below
is ~25 times larger (the odd block is softer). Both go to zero as the margin does (W1 section 5, W3's law), which is why the needle in
section 4 is 1e-9 wide at 2L = 1.3 and would be ~1e-28 wide at 2L = 2 if the ratio stays ~40 (lambda_min = 6.3e-30 there, W1 section 10).

### 3.2 bb's pattern and TW's crossing (COMPUTED; `tw_cross.py`)

c_hi(L; R, 1, 1) as a multiple of log 2 against 2L - log 2 (N = 192; the first three rows are still moving in N, upward):

| 2L - log 2 | 0.00005 | 0.0009 | 0.003 | 0.007 | 0.017 | 0.023 | 0.027 | 0.047 | 0.067 | 0.107 | 0.207 | 0.307 | 0.377 | 0.405 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c_hi / log 2 | 21.4 | 10.9 | 7.97 | 5.67 | 3.35 | 2.670 | 2.354 | 1.532 | 1.237 | 1.056 | 1.0020 | 1.00007 | 1.0000094 | 1.0000031 |

c_hi rises without bound as 2L decreases to log 2 (COMPUTED; the growth looks logarithmic in 1/(2L - log 2) but the first rows are not
converged in N and no law is proposed). An object in zeta's frame whose Lambda_F(2) = C log 2 crosses where c_hi = C log 2: for
TW, C = 2.6788, the bisection of c_hi(L) = Lambda_TW(2) gives **L = 0.3579954 (N = 64), 0.3579683 (128), 0.3579612 (192)**, inside W1's
float bracket (0.3578, 0.3580] and below W1's certified 0.358008 (where c_hi <= 1.8517855 < 1.8567864 is CERTIFIED here, section 5.1,
and W1's witness is re-certified at -8.2966e-6, matching W1's figure). The pattern is now a function, not a pattern: C = 2 crosses at
2L - log 2 ~ 0.033, C = 1.5 at ~0.049, C = 1.1 at ~0.09, C = 1.01 at ~0.17 (2L ~ 0.86), C = 1.001 at ~0.25, C = 1.0001 at ~0.30
(2L ~ 1.0), C = 1.00001 at 2L ~ 1.07. **At T1's lower end an over-weight of 1e-5 in Lambda_F(2) already fails** (and 1.7e-4 under-weight).

### 3.3 The other frames at T1's end (N = 192; the CERTIFIED outer bounds at L = 0.549 in section 5.2 agree to 9 digits)

See the table in section 0. Facts worth stating separately:

- **Five frames are EMPTY** at every grid L >= 0.3466: (R, 1, 0), (R, 2, 0), (R, 3, 0), (R1, 1, 0), (C, 5, 0). CERTIFIED at L = 0.36 and
  0.549 by witness pairs (section 5.3). Pole-free Gamma_R(s) data with q <= 3 is not positive at 2L = 0.72 for ANY c(2): arch alone
  is indefinite on the even block there (lambda_min(B) = -1.33 at (R, 1, 0), L = 0.36; already -1.29 at L = 0.3466, where the prime side is
  empty). (R, 1, 0) is zeta without its pole (HODGE-1's "archimedean part alone" observation, now with the class minimum rather than
  the flat test). None of these frames carries an object of degree 1 (no primitive even character mod 1, 2, 3; no odd one mod 1), so no
  barrier is lost; but any class whose P allows "entire, Gamma_R(s), q <= 3" has empty window image there.
- **(R, 4, 0)**: I = [-1.4699, -1.3968] at L = 0.549, entirely negative and narrowing (width 0.32 at 0.50, 0.13 at 0.535, 0.07 at 0.549;
  -2 log 2 = -1.3863 is already outside: CERTIFIED). No object; a window-data point with no function behind it.
- **Degree-1 characters at small conductor are nearly pinned too.** (R1, 3, 0): I = [-1.0704, -0.6532]; L(s, chi_-3) has c(2) = -log 2 =
  -0.6931, 0.040 below the top; c(2) = 0 is EXCLUDED (CERTIFIED Q/||g||^2 <= -0.2177). (R, 5, 0): I = [-1.7911, -0.5658]; chi_5(2) = -1 puts
  L(s, chi_5) 0.127 below the top; c(2) = 0 and +log 2 EXCLUDED (CERTIFIED). (R1, 5, 0): DH's c(2) = 0.197 is inside, +log 2 is EXCLUDED
  (CERTIFIED). (R, 8, 0): +log 2 EXCLUDED (CERTIFIED). So **"degree 1 + Ramanujan (|c(2)| <= log 2)" is NOT a positive class at T1's
  end for q in {3, 5, 8} (Gamma_R) or q in {3, 4, 5} (Gamma_R(s+1))**: the window-data points with the wrong sign of chi(2) are negative.
  The actual characters survive because chi(2) = -1 exactly where it must be; that is object-specific data, not a property shared by the
  Ramanujan class. From q = 9 (even) and q = 7 (odd) the whole Ramanujan range is admissible (section 4.3 gives the real thresholds).
- **The fakes' frames** at T1's end: Gdiv (R, 9, 0): room 0.053 above log 2 (then c(3) = 3 log 3 kills it at 0.553, W1); H (R, 81, 1): room 6.2;
  DH (R1, 5, 0): room 0.44; EP5 (C, 20, 1): c(2) = 0 with room 3.7 either side. So **no fake crosses in T1 for a one-prime reason** (TW's
  and EPQ2's crossings are at 2L = 0.716 and 0.828, below 1.07; the W1 table's "what enters there" column is confirmed: TW's crossing is
  c(2)-driven in zeta's frame; EPQ2's is c(3/2)-driven in the (C, 5, 1) frame, next item).

### 3.4 EPQ2 in its effective frame (COMPUTED; `tw_cross.py`)

By 2(e), EPQ2's window form is the (Gamma_C, q = 5, r = 1) frame with atoms at EPQ2's generalised primes. In T1 the inside points are
log(3/2) = 0.405 (c = 2 log(3/2) = 0.8109), log(9/4) = 0.811, log(5/2) = 0.916 (W1's semigroup). The one-atom interval for the atom at
log(3/2) (weight 2 (3/2)^{-1/2} f(log 3/2)): at W1's certified crossing L = 0.413867, I = [-1.8296, 0.8018] (N = 128), so EPQ2's 0.8109 is
0.0091 above the top; at L = 0.41 the top is 0.8166 (inside). W1's decomposition at the crossing has the 9/4 point contributing +0.006 to
Q at its minimiser, which accounts for the one-atom function crossing slightly earlier (between 0.41 and 0.4139) than the full form.
So EPQ2's crossing is the entry of the point 3/2 into the (C, 5, 1) frame, to within the 9/4 correction. (CORE's label "no Euler product
(a(1) = 0)" and the window reading "conductor 20 paying for conductor-5 data" are the same fact.)

## 4. The two-prime window, 2L in [log 3, log 4) (COMPUTED; `twoprime.py`, `needle.py`, N = 96)

R_L(Gamma, q, r) := {(c2, c3) : B - c2 A_2 - c3 A_3 >= 0 on the class} is convex (an intersection of half-planes, one per g). For each
of ten frames `twoprime.py` finds the maximiser of lambda_min(B - c2 A_2 - c3 A_3) (concave), tests the frame's object's point, and when
the point is interior computes the two axis slacks exactly (the one-prime interval of c2 with c3 fixed at the object's value, and of c3
with c2 fixed). The radial "bounding box" it also prints is a sampling artefact for zeta's frame (the region is a needle; `needle.py`
redoes zeta with 720 rays from zeta's point) and is reliable for the wide frames.

### 4.1 Zeta's frame: a needle through (log 2, log 3)

| L | 2L | lambda_min^zeta (N = 96) | c2 slack at c3 = log 3: [c_lo, c_hi] - log 2 | c3 slack at c2 = log 2: [c_lo, c_hi] - log 3 | needle: shortest / longest extent from zeta's point |
|---|---|---|---|---|---|
| 0.55 | 1.100 | 5.31e-8 | [-5.31e-5, +2.05e-6] | [-8.40, +6.86] (A_3 just entered: overlap 0.0014) | 2.05e-6 (along +c2) / 8.4 (along -c3) |
| 0.60 | 1.200 | 1.61e-9 | [-1.96e-6, +4.90e-8] (CERTIFIED: c_lo >= 0.69314522, c_hi <= 0.69314723) | [-4.02e-3, +1.04e-3] (CERTIFIED: c_lo >= 1.0945893, c_hi <= 1.0996527) | 4.9e-8 / 4.0e-3 |
| 0.65 | 1.300 | 3.97e-11 | [-5.57e-8, +1.00e-9] (CERTIFIED: >= 0.693147124, <= 0.693147182) | [-3.39e-5, +4.50e-6] (CERTIFIED: >= 1.0985784, <= 1.0986168) | 1.0e-9 / 3.4e-5 |
| 0.69 | 1.380 | 1.05e-12 | [-1.82e-9, +2.36e-11] (CERTIFIED: >= 0.6931471787, <= 0.6931471806) | [-6.06e-7, +5.37e-8] (CERTIFIED: >= 1.0986116826, <= 1.0986123406) | 2.4e-11 / 6.1e-7 |

The longest extent is always along -c3 (270 deg) and the shortest along +c2 (0 deg). At L = 0.69 the float lambda_min (1e-12) is at the
noise floor; the slack intervals there are pencil quantities computed from Q^zeta > 0 at N = 96 and are CERTIFIED as outer bounds by
explicit witnesses (section 5.5), so the needle's size at 2L = 1.38 rests on the certificates, not on the float eigenvalue.

### 4.2 The other frames (L = 0.55 / 0.60 / 0.65 / 0.69; the object's point and its axis slacks)

| frame, object | point (c2, c3) | inside? (lambda_min at the point, N = 96) | c2 slack above / below at L = 0.69 | c3 slack above / below at L = 0.69 |
|---|---|---|---|---|
| (R, 9, 0) Gdiv | (log 2, 3 log 3) | 0.55: yes (+2.26e-2; c3 room above 0.043); **0.60, 0.65, 0.69: OUTSIDE** (-0.51, -0.98, -1.28) | -- | -- (W1: certified crossing 0.553125) |
| (R, 81, 1) H | (log 2, -log 3) | yes everywhere (+3.4 at 0.69) | 5.3 / 5.7 | 9.9 / 6.0 |
| (R1, 5, 0) DH | (0.197, -0.312) | yes (+4.4e-2 at 0.69) | 0.068 / 1.58 | 0.33 / 2.07 |
| (C, 20, 1) EP5 | (0, 0) | yes (+1.7 at 0.69) | 3.2 / 2.5 | 5.8 / 4.0 |
| (R1, 3, 0) L(chi_-3) | (-log 2, 0) | yes (+2.7e-4 at 0.69) | **7.7e-4** / 0.053 | 0.015 / 0.16 |
| (R, 5, 0) L(chi_5) | (-log 2, -log 3) | yes (+5.4e-3) | 0.012 / 0.34 | 0.13 / 0.56 |
| (R1, 4, 0) L(chi_-4) | (0, -log 3) | yes (+8.0e-3) | 0.015 / 0.71 | 0.12 / 0.79 |
| (R, 8, 0) L(chi_8) | (0, -log 3) | yes (+9.4e-2) | 0.15 / 1.74 | 0.80 / 2.06 |
| (R1, 7, 0) L(chi_-7) | (log 2, -log 3) | yes (+0.15) | 0.24 / 2.27 | 1.13 / 1.88 |

Reading: L(s, chi_-3) at 2L = 1.38 has 7.7e-4 of room above its c(2) and 0.015 above its c(3): the small-conductor characters are
pinned at T1b almost as tightly as zeta is at T1 (their margins are 1e-4 against zeta's 1e-12, but their intervals are set by the same
mechanism). DH, the only fake positive to 1.75, keeps room 0.07 in c2 and 0.33 in c3 at 2L = 1.38 — its crossing is beyond this window
and is not a two-prime event (W1: n = 4, 9, 14, 6, 21 carry it). Gdiv's exit between 0.55 and 0.60 is W1's certified 0.553125.

### 4.3 Conductor thresholds (COMPUTED, N = 128; `qthresh.py`)

Because I_L(q) is nested in q (2(b)), each statement "the set S of c(2) values is admissible at L" has a least conductor q_S(L). Real
thresholds (the frames' actual conductors are integers above them):

| L (2L) | shape, r | I non-empty | 0 in I | +log 2 in I | -log 2 in I | [-log 2, log 2] in I | [-2 log 2, 2 log 2] in I |
|---|---|---|---|---|---|---|---|
| 0.50 (1.00) | R, 0 (even chi) | 3.87 | 5.59 | 7.30 | 4.57 | 7.30 | 10.09 |
| 0.535 (1.07) | R, 0 | 3.94 | 6.07 | 8.33 | 4.73 | 8.33 | 11.99 |
| 0.549 (1.098) | R, 0 | 3.96 | 6.27 | 8.75 | 4.79 | **8.75** | 12.78 |
| 0.549 | R1, 0 (odd chi) | 2.81 | 3.73 | 5.15 | 2.97 | **5.15** | 7.56 |
| 0.549 | R, 1 | 1 | 1.54 | 1 | 2.46 | 2.46 | 3.96 |
| 0.549 | C, 1 | 2.79 | 2.97 | 3.66 | 3.55 | 3.66 | **5.69** |
| 0.549 | C, 0 | 11.15 | 23.3 | 31.9 | 17.7 | 31.9 | 45.1 |

So at T1's end: the degree-1 Ramanujan class is admissible for even characters from q > 8.75 (q = 9 is the first integer; q = 5, 8
are not covered: chi_5 needs chi(2) = -1, chi_8 needs chi(2) = 0) and for odd characters from q > 5.15 (q = 7 first; q = 3, 4, 5 not
covered); the degree-2 Ramanujan range with Gamma_C and a pole from q > 5.69 (EP5's q = 20 is far inside); pole-free Gamma_C data
needs q > 11.15 to admit any c(2) at all and q > 45 for the full degree-2 range.

## 5. What is CERTIFIED (arb, 2048 bits, exact dyadic witnesses; `cert_runs.txt`, `cert_extra.txt`, `cert_matrix.txt`)

Every certificate is of the form "for THIS explicit g (exact Legendre coefficients in the JSON), the enclosed pieces satisfy ...", and
hence a statement about the FULL class (any g): an upper bound on c_hi, a lower bound on c_lo, negativity of a data point, or emptiness
of an interval. The witnesses are the N = 128 pencil eigenvectors of section 3 (N = 96 for section 4), rounded to 64-bit dyadics
(`wcert2.exact_witness`); L is the exact double nearest the printed value. The engine is W1's (`wcert2.autocorr_poly`, `arch_moments`,
`wcert.sph_i_all`, `gamma_const_arb`, `gamma_tail_arb`), called with the frame's Gamma data at conductor q (`xcert.gdata`); the
self-check reproduces W1's TW quotient at 0.358008 (-8.2966e-6) and zeta's N = 128 quotient at L = 0.5 (9.3385e-7, between W1's N = 96
and N = 256 values 9.3423e-7 and 9.3342e-7 as it must). Harmless looseness: in `cert_runs.py` the fixed coefficients log 2, log 3,
kappa were built as arb balls at the worker's default precision (radius ~4e-16) before the 2048-bit context was set; every ball
contains the true value, so every certificate is rigorous, and the 4e-16 is far below the quantities bounded. The maximal relative
radius of any kernel moment used is <= 1e-240 (JSON field `moment_max_rel_radius`).

### 5.1 Zeta's frame: outer bounds (`cert_runs.txt`, group A)

| L | 2L | CERTIFIED c_lo >= | CERTIFIED c_hi <= | so I_L subset | float N = 128 |
|---|---|---|---|---|---|
| 0.358008 | 0.7160 | -1.1269810938 | **1.8517855291** (< Lambda_TW(2) = 1.8567864466) | [-1.127, 1.852] | [-1.126981094, 1.851785532] |
| 0.5 | 1.0 | 0.6923101426 | 0.6931986653 | log 2 + [-8.4e-4, +5.2e-5] | [0.692310143, 0.693198665] |
| 0.535 | 1.07 | **0.6930289164** | **0.6931536796** | **log 2 + [-1.19e-4, +6.5e-6]** | [0.693028916, 0.693153680] |
| 0.549 | 1.098 | 0.6930902437 | 0.6931493603 | log 2 + [-5.7e-5, +2.2e-6] | [0.693090244, 0.693149360] |
| 0.5493 | 1.0986 | **0.6930916046** | **0.6931493253** | **log 2 + [-5.6e-5, +2.15e-6]** | [0.693091605, 0.693149325] |

TW's data point itself: Q/||g||^2 <= -8.296632e-6 at L = 0.358008 for W1's object (`negative`, with Lambda_TW(2) as an arb ball from the
defining float gamma_0), reproducing W1.

### 5.2 Every other frame at L = 0.535 and 0.549: outer bounds (group B; 36 rows, all A_2 signs certified)

At L = 0.549 (section 0's table, 9 digits in `cert_runs.txt`): (R,2,1) [-0.391136, 1.682257]; (R,3,1) [-0.983448, 2.257427];
(R,4,0) [-1.469921, -1.396817]; (R,5,0) [-1.791139, -0.565781]; (R,5,1) [-1.721243, 2.981257]; (R,8,0) [-2.465086, 0.516418];
(R,9,0) [-2.633563, 0.746492]; (R,12,0) [-3.044546, 1.275188]; (R,13,0) [-3.158782, 1.416064]; (R,81,1) [-5.693685, 6.922889];
(R1,3,0) [-1.070351, -0.653203]; (R1,4,0) [-1.486156, 0.165387]; (R1,5,0) [-1.807313, 0.634233]; (R1,7,0) [-2.290000, 1.252495];
(R1,8,0) [-2.481154, 1.481725]; (C,5,1) [-1.197728, 1.390858]; (C,20,1) [-3.207652, 3.707084]; (C,20,0) [-3.277519, -0.374564].
These are OUTER enclosures: the true I_L is contained in each. They say nothing about which c(2) ARE admissible.

### 5.3 Emptiness and excluded points (groups C, D)

EMPTY, CERTIFIED by witness pairs (c_hi <= u < l <= c_lo): at L = 0.36: (R,1,0) u = -427.9, l = -2.50; (R,2,0) -200.3 < -3.59; (R,3,0)
-67.1 < -4.23; (R1,1,0) -389.8 < -2.41; (C,5,0) -237.6 < -7.51. At L = 0.549: (R,1,0) -10.94 < 0.529; (R,2,0) -6.17 < -0.470; (R,3,0)
-3.37 < -1.055; (R1,1,0) -8.19 < 0.525; (C,5,0) -7.99 < -1.275. (By nesting, empty at every L >= 0.36.)

Excluded window-data points at L = 0.549 (Q/||g||^2 upper end): (R1,3,0,c2=0) -0.2177; (R,5,0,0) -0.2262; (R,2,1,-log 2) -0.2060;
(R,8,0,+log 2) -0.0900; (R1,5,0,+log 2) -0.0303; (R,4,0,-2 log 2) -0.00174; (C,20,0,0) -0.1541. Each is indefinite at every L >= 0.549.

### 5.4 Class-restricted positivity, CERTIFIED but NOT a theorem (`xcert_matrix.py`, `cert_matrix.txt`)

The lead's warning is right: a Rayleigh quotient only gives upper bounds on lambda_min. What CAN be certified for positivity is the
finite-dimensional statement. `xcert_matrix.py` builds the whole form matrix on the degree-< N class as arb balls — exact rational
polynomials E_jk(s) = sym int_{s-1}^1 P_j(t) P_k(t - s) dt, W1's enclosed kernel moments for int (f(0) - f(u)) K du, the pole as the rank-2
Bessel matrix, the atoms as E(log n / L) — and runs a Cholesky factorisation in ball arithmetic on each parity block. If every pivot ball
is positive, every real matrix inside the ball matrix is positive definite, in particular the true one: **the form is PD on the
degree-< N class**. Results (N = 64, two blocks of 32, 2048 bits, 4 s each; `cert_matrix.txt`; every entry's relative radius <= 1e-250):

| data | L | PD on the degree-< 64 class? | min pivot (lower end), even / odd |
|---|---|---|---|
| zeta (R, 1, 1, log 2) | 0.5 (KWin2's window) | **CERTIFIED PD** | 6.1e-4 / 3.1e-3 |
| zeta | 0.549 | **CERTIFIED PD** | 1.5e-3 / 5.6e-3 |
| zeta's frame, c(2) = log 2 - 2e-5 (inside the computed interval) | 0.549 | **CERTIFIED PD** | 1.5e-3 / 5.2e-3 |
| zeta's frame, c(2) = log 2 + 1e-5 (outside: c_hi - log 2 <= 2.2e-6) | 0.549 | fails, even block (pivot -0.166): NOT PD, as it must be | -- |
| zeta's frame, c(2) = log 2 - 1e-4 (outside: log 2 - c_lo <= 5.7e-5) | 0.549 | fails, odd block (pivot -5.8e-3): NOT PD, as it must be | -- |
| L(s, chi_-3) (R1, 3, 0, -log 2) | 0.549 | CERTIFIED PD | 3.8e-2 / 7.3e-2 |
| L(s, chi_5) (R, 5, 0, -log 2) | 0.549 | CERTIFIED PD | 8.1e-2 / 8.2e-2 |
| DH (R1, 5, 0, kappa log 2) | 0.549 | CERTIFIED PD | 8.2e-2 / 8.1e-2 |
| Gdiv (R, 9, 0, log 2) | 0.549 | CERTIFIED PD | 9.2e-2 / 8.9e-2 |
| zeta, two atoms (log 2, log 3) | 0.60 | CERTIFIED PD | 2.9e-4 / 1.0e-3 |
| zeta, two atoms | 0.65 | CERTIFIED PD | 3.4e-4 / 1.4e-3 |
| Gdiv, two atoms (log 2, 3 log 3) (W1: indefinite from 0.553125) | 0.60 | fails, even block (pivot -0.83): NOT PD, as it must be | -- |

The three negative controls fail in the block where the corresponding interval end is attained (even for c_hi, odd for c_lo), and a
pivot ball that is entirely negative does certify that no matrix in the ball is PD (Sylvester), so the failures are themselves
rigorous. (Pivots are not eigenvalues; the class lambda_min of zeta at 0.549 is 5.6e-8.)

What this does and does not give. It is a rigorous version of W1's "class-positive" column, for one N. It is NOT a lower bound on
c_hi(L) for the full class, because the full class is the limit over all N: polynomials of all degrees are dense in the space where the
form is finite (||g||^2 + int |g^|^2 log(2 + |t|) dt < infinity, and for the window class one may first shrink the support slightly and use
nesting), so full-class positivity is equivalent to positivity for every N, which is an infinite family of certificates. Closing it
needs a theorem (a tail estimate in N, or an argument like KWin/KWin2's minorant that handles all g at once). This memo does not have
one and does not claim one; KWin2's 2L <= 1 and W4's banked 1.05 / 1.07 remain the only positivity statements over all g in zeta's
frame, and none exists for any other frame.

### 5.5 Zeta's two-prime slacks (`cert_extra.txt`; witnesses from `twoprime.py`, N = 96)

With c(2) = log 2 fixed: c(3) in [1.0945893, 1.0996526] at L = 0.60, [1.0985784, 1.0986168] at 0.65, [1.0986116826, 1.0986123406] at 0.69
(outer bounds; log 3 = 1.0986122887). With c(3) = log 3 fixed: c(2) in [0.69314522, 0.69314723] at 0.60, [0.693147125, 0.693147182] at
0.65, [0.6931471787, 0.6931471806] at 0.69 (log 2 = 0.6931471806). And B = arch + pole is negative on explicit odd g: <= -7.805e-2 at
L = 0.40, <= -4.297e-1 at L = 0.549 (section 2(c)).

## 6. Reading for KT-CX1 v2, targets T1 and T1b (the implication, not a score; X2 scores)

**Which window data are positive throughout T1.** By 2(a), a one-prime data point (Gamma, q, r, c(2)) is positive for all 2L < log 3 iff
c(2) lies in the intersection of the I_L, which the CERTIFIED outer bounds at L = 0.5493 enclose and the COMPUTED N = 192 intervals
(section 3.3, table in section 0) describe to 1e-9. In words: zeta's frame admits only c(2) in [log 2 - 5.6e-5, log 2 + 2.2e-6]; the
pole-free frames with q <= 3 (Gamma_R) admit nothing; the degree-1 character frames admit their characters with room 0.04 (q = 3) to
1.4 (q = 13) but NOT the full Ramanujan range below q = 9 (even) / q = 7 (odd); the fakes Gdiv, H, DH, EP5 are all positive throughout T1
(none of them is a T1 barrier), TW and EPQ2 fail before T1 (2L = 0.716, 0.828) for one-atom reasons in their frames.

**Is the worst case zeta's own data.** Yes, by four orders of magnitude: the next narrowest intervals are (R, 4, 0) (width 0.073, no
object) and (R1, 3, 0) (width 0.42, L(s, chi_-3) 0.040 below the top). And zeta sits where the interval is thinnest: 2.2e-6 below c_hi.

**What a class theorem at T1 reduces to.** Let C_P contain zeta. Its members split by frame. (i) Members in zeta's frame (Gamma_R(s),
q = 1, r = 1): CT_P(L_1) with 2L_1 in T1 forces c_F(2) in [log 2 - 1.2e-4, log 2 + 6.5e-6] at 2L_1 = 1.07 (CERTIFIED), and if P contains any
integrality of a(2) (a(2) in Z, or Lambda_F(2) in (log 2) Z, or Ramanujan + a(2) in Z), c_F(2) = log 2: the window image of C_P in
zeta's frame is zeta's point, so this part of the class theorem is POS_zeta(L_1) itself (item 0(i): banking in class clothing; also
Hamburger's collapse at the object level, FROM MEMORY per PLAN, is here visible at the window level without any Dirichlet-series
hypothesis: the window form pins c(2)). Without integrality the image is a 1e-4-interval and the "class theorem" is POS_zeta plus a
Lipschitz bound in c(2), which is the same thing. (ii) Members in other frames: the statement is c_F(2) in I_{L_1}(Gamma_F, q_F, r_F), a
positivity statement for B - c A_2 over ALL g, i.e. a KWin-type theorem per frame. By 2(b) one such theorem at (Gamma, q_0, r) with a
range S covers every q >= q_0 with S widened by log(q/q_0)/sqrt 2: ONE argument covers infinitely many conductors (item 0(ii) is
satisfiable this way), and the thresholds of 4.3 say where to put q_0 (q_0 = 9 for even Dirichlet data with the Ramanujan range at
T1's end, 7 for odd). Such a theorem would be a window-GRH statement for the Dirichlet class (outcome D(3), Siegel-routed by item 8:
the real characters chi_5, chi_-3, chi_13 ... are in it), and it says NOTHING about zeta, whose frame has q = 1 < q_0 and no room. (iii) So
at T1: a class theorem containing zeta = POS_zeta(L_1) (banking) + a GRH-type window statement over the other frames. This is the
obstruction's shape in B's "window data" language, for T1, with the constants above; whether X4 records it is for the gate.

**T1b (2L in [log 3, log 4)).** The same with the needle of 4.1: in zeta's frame (c(2), c(3)) is pinned to (log 2, log 3) within
(1.8e-9, 6.1e-7) at 2L = 1.38 (CERTIFIED outer bounds); integrality of a(2), a(3) makes the image zeta's point. Multiplicativity still has
nothing to act on (B: n = 4 enters at log 4). The small-conductor characters are nearly pinned there too (L(chi_-3): 7.7e-4 in c(2)),
so "degree 1 + Ramanujan" is not a positive class at T1b for q <= 5 either; the thresholds of 4.3 move up with L (not computed past
log 3 here; the two-prime analogue is `twoprime.py` with a conductor loop, not run).

**What is not established.** (1) No lower bound on c_hi or upper bound on c_lo for the full class, anywhere: the intervals in sections
3-4 are COMPUTED (class values, converged in N to the digits shown) and only their OUTER bounds are CERTIFIED. A statement "c(2) in S is
positive at L" is a positivity theorem and this memo proves none. (2) The near-log-2/2 rows (2L - log 2 < 0.03) are not converged in N.
(3) The frames enumerated are the lead's list plus the degree-1 conductors to 13; conductor q <= 100 and the full lattice of P are X1b's.
(4) Hamburger is cited FROM MEMORY (as in PLAN); nothing here depends on it. (5) The two-prime region for frames other than the ten
listed, and conductor thresholds in T1b, were not computed. (6) All of this is on W1's discretisation (Gauss-Legendre panels for the
kernel integral, unenclosed in the float engine); the CERTIFIED rows do not use it.

## 7. Reproduce

```sh
cd cx1/X1a/out
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
python3 cstar_lib.py                  # self-test against W1 (Gamma records, coefficients, zeta's lambda_min)
NPROC=12 python3 cstar_grid.py        # 5250 rows, 9 s
python3 tw_cross.py; python3 qthresh.py; python3 twoprime.py; python3 needle.py
NPROC=12 python3 cert_runs.py         # 62 certificates, 14 s
python3 cert_extra.py; python3 xcert_matrix.py
```
No Lean, no git, nothing written outside `cx1/X1a/`. Inherited trees were only read. Disk at start 109 GB free.
Wall time of everything above: under ten minutes on 12 cores.

## 8. Addendum 1 (2026-10-18, on the lead's three questions after X3's input; pre-edit copy `out/cstar_pre_v2.md`, md5 49389ca8)

X3's memo (`cx1/X3/ledger.md`, md5 35088d8b, same-session, unreviewed; CITED-READ at lines 160-172 only) PROVED that
Ramanujan in degree d gives |Lambda_F(2)| <= d log 2, so in degree 1 zeta's Lambda(2) = log 2 is the largest admissible value, and
asked whether the T1 class question is therefore purely archimedean: "is c_hi(L; Gamma, q, r) >= log 2 for every admissible frame?"
The three questions, answered from sections 3-5 (nothing new computed except the L = 0.54 certificate below):

**Q1. The minimum of c_hi over the computed frames at T1's L, and who attains it.** It is NOT zeta's frame. At L = 0.54, 0.545,
0.549, 0.5493 (N = 192; `cstar_grid.json`), ordered by c_hi: five frames are EMPTY (c_hi undefined: (R,1,0), (R,2,0), (R,3,0),
(R1,1,0), (C,5,0)); then (R,4,0) -1.397; (R1,3,0) -0.653; (R,5,0) -0.566; (C,20,0) -0.375; (R1,4,0) +0.165; (R,8,0) +0.516; (R1,5,0)
+0.634; **then zeta's (R,1,1) +0.6931494**; then (R,9,0) +0.746, (R1,7,0) +1.25, (R,12,0) +1.28, (C,5,1) +1.39, ... (values at
L = 0.549; the ordering is the same at the four L). So c_hi >= log 2 FAILS in seven non-empty frames, all pole-free and of small
conductor, and five of them carry genuine degree-1 objects: L(s, chi_-3), L(s, chi_5), L(s, chi_-4), L(s, chi_8), and DH's frame
(R1, 5, 0). Those objects are positive there only because their own c(2) is NOT log 2 (chi(2) = -1, -1, 0, 0; DH: 0.197): X3's
"zeta's value is the worst admissible value" holds in zeta's frame (where the binding constraint is c_hi with A_2 > 0 in the
minimiser direction), but in the small-conductor frames the Ramanujan bound |c(2)| <= log 2 is NOT what positivity needs: the data
(R1, 3, 0, +log 2) and (R, 5, 0, +log 2) are negative at T1's end (CERTIFIED, section 5.3), so a "degree 1 + Ramanujan + Gamma-FE"
class is not positive at T1 unless q >= 9 (even chi) / q >= 7 (odd chi), section 4.3. **Among frames in which c(2) = +log 2 must be
admissible (frames carrying an object with chi(2) = 1, or zeta), the minimum of c_hi IS zeta's**: 0.6931494 at 0.549 against
1.25 for (R1, 7, 0), the next such frame; and zeta's is the only frame where c_hi - log 2 is below 5e-2 (it is 2.2e-6).

**Cross-check with X3's tolerances.** X3 (CERTIFIED, N = 96 gate-0 vector): tolerance on Lambda(2) <= 4.39e-6 absolute, 6.33e-6
relative at L = 0.54; <= 2.19e-6 (3.16e-6 relative) at L = 0.549. This memo's c_hi - log 2 is the same quantity (inf of
Q^zeta(g)/A_2(g) over A_2(g) > 0) at a larger class: COMPUTED 4.365e-6 (6.30e-6 relative) at 0.54 and 2.179e-6 (3.14e-6 relative) at
0.549 (N = 192); **CERTIFIED c_hi <= 0.693151548007 at L = 0.54 (`out/cert_L054.txt`, N = 128), i.e. c_hi - log 2 <= 4.3674e-6,
6.301e-6 relative, and <= 2.1797e-6 at 0.549 (section 5.1)**. Consistent, and slightly below X3's as a larger class must be.

**Q2. Do monotonicity in q and the r comparison reduce the infinite class to finitely many worst cases?** In q: yes, PROVED
(section 2(b)): I_L(q) is nested increasing in q for fixed (Gamma, r), so for any target range S of c(2), "S admissible for all q >= q_0" is
ONE statement at q_0, and the worst conductor of any class is its smallest. In r: no inclusion holds for the full interval (2(c)): the
pole widens the even block and narrows the odd block. But in every computed frame and at every L >= 0.37, c_hi is attained on the even
block and c_lo on the odd block (COMPUTED pattern, 1050 rows); IF that pattern is a theorem, then r = 0 is the worst case for c_hi and
r = 1 the worst case for c_lo, and the worst cases are finitely many: for the degree-1 lattice, zeta's frame (R, 1, 1) and the smallest
conductor of each pole-free family, (R, q_0, 0) and (R1, q_0', 0). Degree 1 is anyway rigid here: r = 1 forces q = 1 (zeta), and r = 0
is every character. So the class question at T1 is finitely many frame statements -- **but each is an infinite-class statement over
all g** (positivity of B - cA_2 on L^2[-L, L]); the enumeration reduces the frames, not the analytic content. For degree 2 (X3: worst
case a zeta_K split at 2) the same reduction applies with (Gamma_R(s)^2 or Gamma_R(s)Gamma_R(s+1) or Gamma_C, q_0, r) frames not
computed here.

**Q3. Does the T1 class theorem reduce to zeta's own certificate?** In zeta's frame, exactly: B_{R,1,1} - log 2 A_2 = Q_L^zeta
identically, so "log 2 in I_L(R, 1, 1)" IS "Q_L^zeta >= 0", and with X3's zero-slack lemma (Ramanujan + d = 1 => c(2) <= log 2, with
integrality => c(2) in {0, log 2}; and c(2) = 0 is EXCLUDED in zeta's frame, c_lo = 0.69309 > 0) the frame's whole class image is
zeta's point. A Type (A) candidate whose class contains zeta therefore proves, in that frame, POS_zeta(L_1) and nothing else: **this is
banking under KT-CX1 v2 item 0(ii) and the user's ruling (finite image certified point by point), and X2 should treat the zeta-frame
part of any T1 class theorem as such.** The remaining content of such a theorem lies in the other frames and does NOT reduce to zeta's
certificate: it is a window-positivity statement for (Gamma, q_0, 0) data over all g -- for degree 1 a window-GRH statement for the
Dirichlet characters with q >= q_0 (outcome D(3), Siegel-routed), FALSE for the Ramanujan range when q_0 < 9 (even) / 7 (odd) and
open otherwise; for degree 2 X3's zeta_K case, likewise D(3). Nothing in it constrains zeta. So at T1 there is no Type (A) class
theorem containing zeta that is not banking plus a statement about other L-functions; this memo's data give the exact constants.

Labels: Q1 COMPUTED (orderings; the two sign-exclusions and the EMPTY frames CERTIFIED); the cross-check CERTIFIED on both sides;
Q2 PROVED (q), COMPUTED pattern (r); Q3 PROVED (the identity B - log 2 A_2 = Q^zeta and the frame-image statement given X3's lemma,
which is X3's and unreviewed).

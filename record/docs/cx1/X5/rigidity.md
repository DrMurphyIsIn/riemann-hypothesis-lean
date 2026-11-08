# CX-1 / X5: the admissible comb body S_L near zeta's comb, and rigidity (2026-10-18)

Agent `cx1-X5` (Fable 5.1), round CX-1, brief: the lead's launch message of 2026-10-18 ("Launch X5 too", the user's word).
Read fully this session: `cx1/notes/rigidity.md` (the lead's design note; R1-R3 below are its questions),
`cx1/PLAN.md` (md5 5fa1e2ae at the end of this session: Addendum 1 = KT-CX1 v2 in force, Addendum 2 errata,
Addendum 3 erratum Ec1), `cx1/X3/ledger.md` (X3's certified tolerances and Lemma P; its scripts `ledger_atoms.py`,
`x3_arbvec.py` were read and the method reused), `ww1/W1/crossings.md` sections 0 and 10 (dbdd71d9), W1's engines
`wobjects.py`, `wf64.py`, `wcert.py`, `wcert2.py`, `zeta_arbvec.py`, gate-0's `weil_arb.py`, `ww1/W3/margin.md`
(Theorem W3.2 and section 5), `cx1/X1a/cstar.md` sections 0, 2, 4 (the one-prime interval and the two-prime needle:
these are slices of S_L and are not recomputed here except where my windows overlap theirs, as a check). X1b had no memo on
disk; its `cx1lib.py` header was read. Nothing was written outside `cx1/X5/`.

**conjecture1_proved = False. Nothing here is progress on RH.** Unreviewed until bb (the Riemann Auditor) records it. No Lean,
no git. Nothing here is scored against KT-CX1 v2 (section 6 says what X2 could use).

Labels. **PROVED** (argument written here, elementary); **PROVED-sketch** (argument written here modulo a named routine step,
the label W3 used for Theorem W3.2); **CERTIFIED** (python-flint ball arithmetic, every operation enclosed, one explicit test
function; says only what the sentence says; not a kernel check); **COMPUTED** (arb at 640-768 bits with gate-0's unenclosed
quadrature, then mpmath at 70-80 digits; or float64 where said; class-restricted to Legendre degree < N; N given);
**CITED-READ** (source read this session, location given); **FROM MEMORY**; **CONJECTURED**. Every number comes from a script
in `X5/out/` (section 8).

## 0. One screen

Coordinates (W1's normalisation, as the brief asks): w_n = Lambda(n) n^{-1/2}, atom_n(g) = 2 f_g(log n) (f_g = g * g~),
Q_L^w = arch + pole - sum_n w_n atom_n on test functions supported in [-L, L], S_L = {w : Q_L^w >= 0}. The Lambda-coordinate
c_n = Lambda(n) = w_n sqrt n is X1a's and X3's; a chord length in w converts to c by the factor sqrt n (stated in every table).

1. **The elementary facts (section 1, PROVED).** S_L is a closed convex cylinder over the coordinates A(L) = {n : log n < 2L};
   the cylinders nest, S_{L'} subset S_L for L < L', and "S_L for different L" are compared as cylinders in R^{N>=2} (or
   through the coordinate projections). RH <=> w^zeta in every S_L (Weil's criterion, CITED). X1a's interval I_L and two-prime
   region R_L are the coordinate slices of S_L through w^zeta. Two further elementary facts carry everything below: (a)
   lambda_min(Q^w) is concave in w, so for EVERY test function g the half-space H_g = {w : sum_n w_n atom_n(g) <= B(g)}
   contains S_L (S_L is exactly the intersection of these half-spaces); (b) the chord of S_L through w^zeta in a direction d is
   [-t_-, t_+] with t_+ = 1/mu_max and t_- = 1/|mu_min| for the pencil D v = mu Q^zeta v, D = sum d_n atom_n, and the extremal
   pencil vectors are explicit witnesses whose half-spaces H_g realise the chord's ends.
2. **R3, the local shape (section 2; Tables A-D).** At L = 0.45, 0.54, 0.6, 0.7, 0.75, 0.85, 0.9, 1.0, N = 96/128/160 (COMPUTED,
   converged to 0.1-0.5 % for L <= 0.75, 1-3 % at 0.85-0.9, 6-10 % at 1.0 between N = 96 and 128) and with every outer bound
   CERTIFIED (226 certificates, arb 2048 bits: for each window, coordinate direction +-e_n and the identity direction
   Lambda(4) = Lambda(2), an explicit witness with a certified negative quotient just beyond the chord's end):
   - the chord in +e_n is lambda_min(L)/nu_n(L) to 0.01-0.5 % (nu_n = atom_n at the minimiser), i.e. X3's tolerance is the
     exact "+" half-chord, not just an upper bound on it, on the class;
   - the chord in -e_n is set by the ODD ground state: t_- = lambda_odd,0(L)/|a_n^odd(L)| to 0.01-0.5 %, where every atom
     value at the odd ground state is NEGATIVE (Table D). So S_L near w^zeta is, to the accuracy of the next rung of the
     spectrum, the intersection of TWO half-spaces, one per parity: {<nu, delta> <= lambda_even,0} and
     {<|a^odd|, delta> >= -lambda_odd,0}, both normals dominated by n = 2 (nu_3/nu_2 = 4e-3, nu_4/nu_2 = 4e-6 at L = 1). It is
     a thin slab in the Lambda(2) direction and a needle in the (c_2, c_3) plane (X1a's picture, now with its mechanism);
   - the asymmetry t_-/t_+ is the parity gap lambda_odd,0/lambda_even,0 times |a_2^odd|/nu_2: 9.7, 21.6, 40, 79, 128, 174, 276, 452
     at the eight windows (the gap grows: 149, 231, 371, 613, 924, 1140, 1742, 2672);
   - the identity direction (c_2 and c_4 moving together) has chord [-9.1e-12, +7.1e-14] at L = 0.75 and [-3.5e-26, +8.1e-29]
     at L = 1.0 (CERTIFIED outer bounds), essentially the e_2 chord: the n = 4 coordinate is invisible until the window is 0.05
     past its entry and never changes the picture ("dimension, not precision", X3, confirmed);
   - the worst direction is the normal nu itself, distance lambda_min/||nu|| = 6.5e-12 (0.7), 5.0e-14 (0.75), 4.9e-19 (0.85),
     6.1e-29 (1.0) in w; the second-order correction to the supporting hyperplane at that distance is 2e-4 (0.7) down to
     7e-6 (1.0) of the linear term (the boundary is flat at the scale of the "+" chord);
   - entry rule (COMPUTED, sharpening X3 (ii)): a newly entered atom has chords O(0.1-1) in both directions and nearly
     symmetric (t_-/t_+ = 1.3-2.5), set by high eigenvectors, and is pinned to 1e-6 relative within 0.05 of L after entry
     (n = 3: 9.4e-4 relative at 0.6; n = 4: 0.49 at 0.70, 3.5e-6 at 0.75; n = 5: 8.7e-7 at 0.85; n = 6: 0.19 absolute at 0.9,
     1.2e-14 at 1.0; n = 7: 2.0e-7 relative at 1.0).
3. **R1, the minimiser condition (section 3).** nu_2(L) at the minimiser rises monotonically from 2.4e-7 at the entry of 2
   (L = 0.3466) through 0.0158 (0.45), 0.0343 (0.54), 0.0464 (0.6), 0.0644 (0.7), 0.0729 (0.75), 0.0866 (0.85), 0.0928 (0.9) to
   0.1034 (1.0) (w-coordinates; COMPUTED on gate-0's N = 96 arb minimisers at the 33 grid points of W1 §10 and X3 with L >= 0.34, N-stable to 5 digits); every
   nu_n(L), n = 2..7, is POSITIVE at every window (X3's "every prime hurts"), so **both signs do NOT occur along the
   minimiser**; the second sign lives in the odd ground state (Table D), whose atom values are all negative. The minimiser's
   Fourier mass sits BELOW the first zero (99.98-100 % of ||g||^2 in |r| < gamma_1 = 14.13 at every L >= 0.45, peak at r = 0): it
   does not concentrate near the first zeros, it nulls them and lives in the zero-free band. The natural limit of the even
   ground state is W3.2's radical kernel Phi (g-hat = Xi): its normal nu^Phi_n = 2 f_Phi(log n)/||Phi||^2 = 0.1511, 1.78e-3,
   1.16e-5, 5.6e-8, 2.3e-10, 8.0e-13 for n = 2..7 (COMPUTED; positive for every n because Phi > 0 (Polya, FROM MEMORY; checked
   on a grid) and decaying like n^{9/2} e^{-2 pi n}); the computed nu_2(L) moves toward 0.151 but is still 0.103 at L = 1 and
   gate-3's one-parameter model g-hat = Xi e^{a r^2} reproduces it only after refitting a (section 3.3). **liminf_L nu_n(L) > 0
   is COMPUTED as a monotone trend and CONJECTURED with the limit nu^Phi_n; it is not proved.**
   **The lemma, two versions.** Lemma A (first-order exclusion, PROVED, no RH): if limsup_L W(g_L) <= 0 along test functions
   g_L (for the minimisers this is unconditional: lambda_min(L) <= W3.2's envelope -> 0; W(g_L) -> 0 itself holds under RH, and
   without RH lambda_min may turn negative, which only helps the exclusion; bb's X5-B1) and liminf <delta, atom(g_L)> > 0, then
   w^zeta + delta leaves S_L. Its unproved input is the liminf for the minimisers. Lemma B (PROVED-sketch modulo the
   admissibility W3.2 also assumes; its density step is PROVED, by an argument of bb's) removes that input and the
   sign restriction: using the radical functions g_p = p(-i d/du) Phi, g_p-hat = Xi p, whose truncations have W -> 0 doubly
   exponentially by W3.2's argument and whose atom values (1/pi) int Xi^2 p^2 cos(r log n) dr take BOTH signs for every n (table
   in section 3.4: p = 1 positive for all n; p = r, r^2, r^3, ... negative at n = 2, 3, 4 and 5, 6, 7, 8, 9 respectively), every
   finite perturbation delta != 0 of w^zeta leaves S_L for all large L. **Theorem (PROVED-sketch, UNCONDITIONAL):
   (cap_L S_L) cap (w^zeta + c_00) is contained in {w^zeta}, and equals it iff RH.** The radical property of Xi p uses
   xi(rho) = 0 at every zero wherever it lies, so no RH is assumed; the lead's R1 is answered YES, and unconditionally, for
   finite perturbations.
4. **R2 (section 4).** Rigidity does not prove RH; it says the comb body's intersection meets every finite-dimensional affine
   slice through w^zeta in at most the one point w^zeta, and RH is the statement that it meets it at all. The theorem turns RH
   into an existence statement in the lead's sense and makes the uniqueness half unconditional; it says nothing about
   infinitely supported perturbations (the fakes, or a comb carrying a measure cos(r_0 u) du), and nothing about existence.
   It is not special to zeta: for any object F with a functional equation the same proof runs with the radical functions
   Xi_F p, so rigidity among finite perturbations is a property of finite Dirichlet structure (D_delta has mean zero), not of
   zeta, and it is not progress on RH. Quantitatively the body is astonishingly thin (6e-29 by 2.7e-26 in Lambda(2)/sqrt 2 at 2L = 2) and gets thinner like
   exp(-9 L e^{2L}) on the + side; nothing in the data suggests a mechanism that produces a point of it without the zeros.
5. **For the lead and X2 (section 6).** Any Type (B) argument must reproduce, at each window, the first-order cancellation in
   BOTH parity sectors: it must bound the prime side from above on the even ground state to lambda_even,0 and from below on
   the odd ground state to lambda_odd,0 (W3.1(b)'s two-sidedness, now with the exact directions and the exact budgets), and
   the two normals it must match are Tables C and D (dominated by n = 2, with the n >= 3 components fixed to their values
   by the same precision). The certified chords are the budgets in Lambda-coordinates: at 2L = 1.5, Lambda(2) to
   (-9.1e-12, +7.1e-14), Lambda(3) to (-1.7e-9, +7.7e-11), Lambda(4) to (-3.5e-5, +7.1e-6).

---

## 1. The objects (PROVED unless marked)

**Setting.** For real g in L^2 with support in [-L, L] and finite archimedean energy (int |g-hat(r)|^2 log(2 + |r|) dr < oo), write
f = f_g = g * g~ (even, f(0) = ||g||^2) and, with W1's convention (wobjects.py docstring, CITED-READ),

    Q_L^w(g) = B(g) - sum_{n >= 2} w_n atom_n(g),   B = arch_{Gamma_R, q = 1} + pole_{r = 1},   atom_n(g) = 2 f_g(log n),

so that w^zeta_n = Lambda(n) n^{-1/2} gives zeta's window form Q_L (W1 §1, W3 §1, X3 §1). For supp g in [-L, L] the atom values
with log n >= 2L vanish identically (supp f in [-2L, 2L], f(2L) = 0), so Q_L^w depends on w only through the coordinates in
A(L) := {n >= 2 : log n < 2L}; in particular the formula Q_L^w(g) = B(g) - sum_n w_n atom_n(g) is valid for every w in
R^{N>=2} with the sum finite automatically. Define

    S_L := {w in R^{N>=2} : Q_L^w(g) >= 0 for every admissible g with supp g in [-L, L]}.

**Fact 1 (closed, convex).** For fixed g, w -> Q_L^w(g) is affine; S_L is an intersection of closed half-spaces
H_g := {w : sum_n w_n atom_n(g) <= B(g)}; hence closed and convex. PROVED. (Each H_g is a genuine half-space unless atom(g) = 0,
when it is R^N or empty according to the sign of B(g).)

**Fact 2 (nesting; the sense in which S_L for different L are compared).** S_L is a cylinder: S_L = pi_{A(L)}^{-1}(pi_{A(L)}(S_L)),
since only the A(L)-coordinates enter. For L < L' every g admissible at L is admissible at L' and Q_L^w(g) = Q_{L'}^w(g) (the
extra atoms vanish on g), so the defining family of half-spaces at L' contains the one at L: **S_{L'} subset S_L as subsets of
R^{N>=2}**, and projecting, pi_{A(L)}(S_{L'}) subset pi_{A(L)}(S_L). PROVED. This is the only sense in which "S_L for
different L" are compared below: as nested cylinders, or through the coordinates with log n < 2L. The chord statements of
section 2 are therefore monotone: a chord through w^zeta at L' is contained in the chord at L in the same direction. (Equality
log n = 2L is excluded from A(L) because f(2L) = 0; X1a's "2L <= log 2 means A_2 = 0" is the same remark.)

**Fact 3 (RH <=> w^zeta in cap_L S_L).** For supp g in [-L, L], Q_L^{w^zeta}(g) = W(g * g~) is Weil's form; Weil's criterion
(CITED, standard; the record's statement of it is the window criterion of PLAN.md §1, with KWin/KWin2 proving the class
statement for 2L <= 1) says RH <=> W(g * g~) >= 0 for all admissible g. Under RH, W(g * g~) = sum_rho |g-hat(gamma_rho)|^2 >= 0 for
every g in the domain, so w^zeta in every S_L; conversely w^zeta in every S_L gives W >= 0 on all compactly supported admissible
g, which contains the smooth compactly supported class Weil's criterion uses. CITED (both directions rest on the explicit
formula on the domain; I do not re-prove it). The one point to keep in view: the DOMAIN is compactly supported g with finite
archimedean energy; polynomial g (W1's class) are in it; the computations below are class-restricted and the class S_L^{(N)}
contains S_L (fewer constraints), so **every class chord is an upper bound on the true chord and every certified half-space
H_g (one explicit g) is a true outer bound on S_L.** PROVED.

**Fact 4 (X1a's objects are slices).** For 2L < log 3, A(L) = {2} and pi_{A(L)}(S_L) = {w_2 : B - w_2 atom_2 >= 0} =
I_L(Gamma_R, 1, 1)/sqrt 2 in X1a's notation (c_2 = w_2 sqrt 2); for log 3 <= 2L < log 4 the projection is X1a's two-prime region
R_L scaled coordinatewise by (1/sqrt 2, 1/sqrt 3). PROVED (definitions). X1a's CERTIFIED outer bounds on I_L and on the needle
are therefore certified facts about S_L; its c_lo > 0 (Addendum 3, Ec1) is the statement that the slice {w_3 = ... = 0} of S_L
does not contain the origin w_2 = 0 for L >= 0.38: the body does not contain the prime-free comb.

**Fact 5 (the supporting-hyperplane bound; the first-order normal).** lambda_min(Q_L^w) := inf_g Q_L^w(g)/||g||^2 is a concave
function of w (an infimum of affine functions), S_L = {lambda_min(Q_L^w) >= 0}, and for every admissible g and every w in S_L,

    sum_n (w_n - w^zeta_n) atom_n(g) <= Q_L^{w^zeta}(g)      (the half-space H_g, written at w^zeta).

Taking g = g_L, a minimiser (exists: the class is finite-dimensional; for the full domain the form is coercive at high frequency,
W3 5.5, CITED-READ), with nu_n(L) := atom_n(g_L)/||g_L||^2 = 2 f_{g_L}(log n)/||g_L||^2, every w in S_L satisfies
<nu(L), w - w^zeta> <= lambda_min(L). PROVED. This is the lead's R1 quantity (the lead wrote f(log n)/||g||^2; mine carries the
factor 2 of atom_n; the c-coordinate version nu_n/sqrt n is X3's S_n, Table 2 of ledger.md). When the minimiser is unique up to
sign, lambda_min is differentiable at w^zeta with gradient -nu(L) (Hellmann-Feynman; the eigenvalue is simple at every window
computed: Table B), so nu(L) is the first-order normal of the boundary of S_L at the point of S_L closest to w^zeta in the
direction nu. X3's tol_n(L) = U_L/S_n is exactly this half-space in the coordinate direction e_n (c-coordinates).

**Fact 6 (chords as a pencil).** Fix a direction d (a finitely supported vector of w-coefficients) and D := sum_n d_n atom_n (a
symmetric form on the class). If Q^zeta := Q_L^{w^zeta} is positive definite on the class, then
w^zeta + t d in S_L^{(N)} <=> Q^zeta - t D >= 0 <=> t mu <= 1 for every eigenvalue mu of the pencil D v = mu Q^zeta v, i.e.
t in [-1/|mu_min|, 1/mu_max] (with 1/mu_max = +oo if mu_max <= 0, 1/|mu_min| = +oo if mu_min >= 0). The extremal pencil
vectors v_+, v_- satisfy Q^zeta(v_+) = t_+ D(v_+) with D(v_+) > 0 and Q^zeta(v_-) = t_- (-D(v_-)) with D(v_-) < 0: they are the
test functions whose half-spaces H_v cut the line at the chord's ends. PROVED (X1a §2 Remark states the same for its interval).
Consequence used throughout: a CERTIFIED enclosure of Q^zeta(v)/(s D(v)) at one explicit v with s D(v) > 0 certified is an
outer bound T_s on the chord half-length t_s in the direction s d, for the FULL class (Fact 3's last sentence), and
nothing more: a lower bound on t_s would be a positivity theorem for a perturbed comb and is not attempted here.

**Fact 7 (parity).** The forms are block-diagonal in the parity of g (W1 wf64 docstring, CITED-READ; the atoms are even in u),
so the pencil decomposes into an even and an odd problem and the chord is the smaller of the two per side. In every
computation below t_+ is attained on the even block and t_- on the odd block (Table A), the reason being Table D.

## 2. R3: the local shape of S_L near w^zeta (COMPUTED, with CERTIFIED outer bounds)

**Method (section 8 for the scripts).** gate-0's arb Legendre engine (`weil_arb.WeilForm`, imported read-only, N = 96 at 768
bits, N = 128 at 768, N = 160 at 640; quadrature unenclosed, as gate-0 says) assembles B and every atom matrix separately
(`x5_arbmats.py`); the consistency check B - sum_n w^zeta_n atom_n = gate-0's H holds to 1e-104..1e-151 and lambda_min
reproduces gate-0's / W1 §10's digits at every window (1.6162655369e-5 at 0.45, ..., 6.2827755635e-30 at 1.0). On the
parity blocks, mpmath (70-80 digits) computes the spectrum of Q^zeta, the normal nu(L), the atom values on the ten lowest
eigenvectors of each block, the pencil chords in every coordinate direction, in the identity direction d_24 =
(1/sqrt 2) e_2 + (1/2) e_4 (c_2 and c_4 move together by t, as Lambda(4) = Lambda(2) requires), and in the normal direction nu
(`x5_chords.py`). The pencil witnesses (unit vectors in the Legendre basis, 45 digits) are then made exact dyadic polynomials
and certified with W1's `wcert2` at 2048 bits exactly as X3 did (`x5_cert.py`): Q^zeta(v)/||v||^2 as a ball, s D(v)/||v||^2 as a
ball with lower end > 0, their quotient's upper end T_s (directed), and the explicit comb w^zeta + s T_s (1 + 2^-8) d shown to
have a negative quotient at v. 226 witnesses (76 at N = 96, 76 at N = 128, 74 at N = 160), 226 certified negative quotients; the smallest
T_s per (L, d, s) over the three N is the bound quoted. All values below are in w-coordinates unless marked; the factor to Lambda-coordinates is
in the last column of Table A.

<!-- TABLES -->
### Table A. Chords of S_L through w^zeta (w-coordinates; COMPUTED class values at N = 96 / 128 / 160, CERTIFIED outer bounds T)

| L | dir | t_+ (N=96) | t_+ (128) | t_+ (160) | **T_+ CERT** | t_- (96) | t_- (128) | t_- (160) | **T_- CERT** | t_-/t_+ | c-coord factor |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.45 | e2 | 1.0022e-03 | 1.0018e-03 | 1.0016e-03 | **1.0016e-03** | 9.7547e-03 | 9.7521e-03 | 9.7508e-03 | **9.7508e-03** | 9.7 | x sqrt 2 = 1.4142 |
| 0.54 | e2 | 3.0906e-06 | 3.0883e-06 | 3.0871e-06 | **3.0871e-06** | 6.6751e-05 | 6.6726e-05 | 6.6713e-05 | **6.6713e-05** | 21.6 | x sqrt 2 = 1.4142 |
| 0.6 | e2 | 3.4615e-08 | 3.4565e-08 | 3.4537e-08 | **3.4537e-08** | 1.3861e-06 | 1.3843e-06 | 1.3832e-06 | **1.3832e-06** | 40.0 | x sqrt 2 = 1.4142 |
| 0.6 | e3 | 6.0063e-04 | 5.9936e-04 | 5.9861e-04 | **5.9861e-04** | 2.3227e-03 | 2.3181e-03 | 2.3156e-03 | **2.3156e-03** | 3.9 | x sqrt 3 = 1.7321 |
| 0.7 | e2 | 6.4989e-12 | 6.4831e-12 | 6.4783e-12 | **6.4783e-12** | 5.1348e-10 | 5.1092e-10 | 5.0964e-10 | **5.0964e-10** | 79.0 | x sqrt 2 = 1.4142 |
| 0.7 | e3 | 1.0566e-08 | 1.0539e-08 | 1.0530e-08 | **1.0530e-08** | 1.2527e-07 | 1.2457e-07 | 1.2424e-07 | **1.2424e-07** | 11.9 | x sqrt 3 = 1.7321 |
| 0.7 | e4 | 1.6965e-01 | 1.6888e-01 | 1.6807e-01 | **1.6807e-01** | 2.4644e-01 | 2.4404e-01 | 2.4296e-01 | **2.4296e-01** | 1.5 | x sqrt 4 = 2.0000 |
| 0.7 | id24 | 9.1908e-12 | 9.1685e-12 | 9.1617e-12 | **9.1617e-12** | 7.2617e-10 | 7.2255e-10 | 7.2075e-10 | **7.2075e-10** | 79.0 | x 1 (c_2 = c_4 shift) |
| 0.75 | e2 | 5.0420e-14 | 5.0117e-14 | 4.9973e-14 | **4.9973e-14** | 6.4539e-12 | 6.4200e-12 | 6.4041e-12 | **6.4041e-12** | 128.0 | x sqrt 2 = 1.4142 |
| 0.75 | e3 | 4.4987e-11 | 4.4702e-11 | 4.4565e-11 | **4.4565e-11** | 9.8775e-10 | 9.8217e-10 | 9.7953e-10 | **9.7953e-10** | 22.0 | x sqrt 3 = 1.7321 |
| 0.75 | e4 | 3.5763e-06 | 3.5488e-06 | 3.5350e-06 | **3.5350e-06** | 1.7645e-05 | 1.7514e-05 | 1.7449e-05 | **1.7449e-05** | 4.9 | x sqrt 4 = 2.0000 |
| 0.75 | id24 | 7.1305e-14 | 7.0877e-14 | 7.0673e-14 | **7.0673e-14** | 9.1272e-12 | 9.0793e-12 | 9.0568e-12 | **9.0568e-12** | 128.0 | x 1 (c_2 = c_4 shift) |
| 0.85 | e2 | 4.9459e-19 | 4.9222e-19 | 4.8818e-19 | **4.8818e-19** | 8.6112e-17 | 8.4809e-17 | 8.4498e-17 | **8.4498e-17** | 174.1 | x sqrt 2 = 1.4142 |
| 0.85 | e3 | 2.1780e-16 | 2.1676e-16 | 2.1493e-16 | **2.1493e-16** | 7.3303e-15 | 7.2168e-15 | 7.1891e-15 | **7.1891e-15** | 33.7 | x sqrt 3 = 1.7321 |
| 0.85 | e4 | 1.0740e-12 | 1.0690e-12 | 1.0593e-12 | **1.0593e-12** | 1.1198e-11 | 1.1014e-11 | 1.0965e-11 | **1.0965e-11** | 10.4 | x sqrt 4 = 2.0000 |
| 0.85 | e5 | 6.2517e-07 | 6.2264e-07 | 6.1598e-07 | **6.1598e-07** | 1.9766e-06 | 1.9392e-06 | 1.9248e-06 | **1.9248e-06** | 3.2 | x sqrt 5 = 2.2361 |
| 0.85 | id24 | 6.9946e-19 | 6.9610e-19 | 6.9039e-19 | **6.9039e-19** | 1.2178e-16 | 1.1994e-16 | 1.1950e-16 | **1.1950e-16** | 174.1 | x 1 (c_2 = c_4 shift) |
| 0.9 | e2 | 4.5624e-22 | 4.4585e-22 | 4.4415e-22 | **4.4415e-22** | 1.2614e-19 | 1.2353e-19 | 1.2212e-19 | **1.2212e-19** | 276.5 | x sqrt 2 = 1.4142 |
| 0.9 | e3 | 1.5740e-19 | 1.5379e-19 | 1.5319e-19 | **1.5319e-19** | 8.7379e-18 | 8.5546e-18 | 8.4559e-18 | **8.4559e-18** | 55.5 | x sqrt 3 = 1.7321 |
| 0.9 | e4 | 3.9352e-16 | 3.8433e-16 | 3.8279e-16 | **3.8279e-16** | 7.2184e-15 | 7.0609e-15 | 6.9778e-15 | **6.9778e-15** | 18.3 | x sqrt 4 = 2.0000 |
| 0.9 | e5 | 1.8809e-11 | 1.8363e-11 | 1.8280e-11 | **1.8280e-11** | 1.2115e-10 | 1.1825e-10 | 1.1680e-10 | **1.1680e-10** | 6.4 | x sqrt 5 = 2.2361 |
| 0.9 | e6 | 7.7117e-02 | 7.6280e-02 | 7.5637e-02 | **7.5637e-02** | 1.0316e-01 | 1.0182e-01 | 1.0123e-01 | **1.0123e-01** | 1.3 | x sqrt 6 = 2.4495 |
| 0.9 | id24 | 6.4522e-22 | 6.3052e-22 | 6.2812e-22 | **6.2812e-22** | 1.7838e-19 | 1.7470e-19 | 1.7270e-19 | **1.7270e-19** | 276.5 | x 1 (c_2 = c_4 shift) |
| 1.0 | e2 | 6.0777e-29 | 5.7075e-29 | 5.6429e-29 | **5.6429e-29** | 2.7469e-26 | 2.4518e-26 | 2.4252e-26 | **2.4252e-26** | 452.0 | x sqrt 2 = 1.4142 |
| 1.0 | e3 | 1.4651e-26 | 1.3770e-26 | 1.3612e-26 | **1.3612e-26** | 1.4195e-24 | 1.2676e-24 | 1.2539e-24 | **1.2539e-24** | 96.9 | x sqrt 3 = 1.7321 |
| 1.0 | e4 | 1.5459e-23 | 1.4557e-23 | 1.4384e-23 | **1.4384e-23** | 5.5348e-22 | 4.9483e-22 | 4.8948e-22 | **4.8948e-22** | 35.8 | x sqrt 4 = 2.0000 |
| 1.0 | e5 | 8.2385e-20 | 7.7878e-20 | 7.6895e-20 | **7.6895e-20** | 1.2841e-18 | 1.1513e-18 | 1.1389e-18 | **1.1389e-18** | 15.6 | x sqrt 5 = 2.2361 |
| 1.0 | e6 | 5.2572e-15 | 5.0110e-15 | 4.9395e-15 | **4.9395e-15** | 3.6357e-14 | 3.2867e-14 | 3.2519e-14 | **3.2519e-14** | 6.9 | x sqrt 6 = 2.4495 |
| 1.0 | e7 | 1.5271e-07 | 1.4847e-07 | 1.4589e-07 | **1.4589e-07** | 3.8798e-07 | 3.6317e-07 | 3.5969e-07 | **3.5969e-07** | 2.5 | x sqrt 7 = 2.6458 |
| 1.0 | id24 | 8.5951e-29 | 8.0716e-29 | 7.9802e-29 | **7.9802e-29** | 3.8845e-26 | 3.4673e-26 | 3.4297e-26 | **3.4297e-26** | 451.9 | x 1 (c_2 = c_4 shift) |

### Table B. The spectrum ladder of Q^zeta on the class (N = 96; eigenvalues in units of ||g||^2)

| L | even: lambda_0 .. lambda_4 | odd: lambda_0 .. lambda_4 | lambda_odd0/lambda_even0 (96 / 128 / 160) | lambda_1/lambda_0 (even) | quad/linear at boundary |
|---|---|---|---|---|---|
| 0.45 | 1.62e-05, 9.57e-02, 8.94e-01, 1.28e+00, 1.51e+00 | 2.41e-03, 7.61e-01, 8.99e-01, 1.35e+00, 1.59e+00 | 149 / 149 / 149 | 5.920e+03 | 1.8e-02 |
| 0.54 | 1.06e-07, 2.19e-03, 7.14e-01, 1.10e+00, 1.26e+00 | 2.46e-05, 1.27e-01, 8.52e-01, 1.12e+00, 1.45e+00 | 231 / 231 / 231 | 2.061e+04 | 3.5e-03 |
| 0.6 | 1.61e-09, 1.03e-04, 2.17e-01, 8.86e-01, 1.10e+00 | 5.97e-07, 8.53e-03, 7.55e-01, 9.81e-01, 1.35e+00 | 371 / 371 / 371 | 6.410e+04 | 8.7e-04 |
| 0.7 | 4.18e-13, 8.66e-08, 1.75e-03, 4.92e-01, 8.74e-01 | 2.56e-10, 1.77e-05, 5.89e-02, 8.22e-01, 1.03e+00 | 613 / 611 / 610 | 2.069e+05 | 2.0e-04 |
| 0.75 | 3.67e-15, 1.17e-09, 4.34e-05, 8.88e-02, 8.21e-01 | 3.39e-12, 2.50e-07, 3.68e-03, 5.82e-01, 8.62e-01 | 924 / 924 / 925 | 3.175e+05 | 1.1e-04 |
| 0.85 | 4.29e-20, 3.11e-14, 4.39e-09, 6.10e-05, 1.10e-01 | 4.89e-17, 1.46e-11, 7.20e-07, 3.54e-03, 5.56e-01 | 1140 / 1128 / 1133 | 7.268e+05 | 4.2e-05 |
| 0.9 | 4.23e-23, 7.33e-17, 1.50e-11, 4.10e-07, 2.78e-03 | 7.37e-20, 4.25e-14, 3.27e-09, 3.75e-05, 6.98e-02 | 1742 / 1746 / 1732 | 1.732e+06 | 1.7e-05 |
| 1.0 | 6.28e-30, 2.41e-23, 1.45e-17, 1.47e-12, 4.04e-08 | 1.68e-26, 2.30e-20, 6.02e-15, 2.45e-10, 4.40e-06 | 2672 / 2540 / 2541 | 3.830e+06 | 6.7e-06 |

### Table C. The normal at the minimiser, nu_n(L) = 2 f(log n)/||g||^2 (w-coordinates; N = 96 / 128 / 160) and its Phi limit

| L | lambda_min (96) | nu_2 | nu_3 | nu_4 | nu_5 | nu_6 | nu_7 | lambda_0/\|nu\| |
|---|---|---|---|---|---|---|---|---|
| 0.45 | 1.6163e-05 | 1.5839e-02 / 1.5840e-02 / 1.5840e-02 | — | — | — | — | — | 1.020e-03 |
| 0.54 | 1.0646e-07 | 3.4325e-02 / 3.4327e-02 / 3.4328e-02 | — | — | — | — | — | 3.102e-06 |
| 0.6 | 1.6078e-09 | 4.6408e-02 / 4.6411e-02 / 4.6413e-02 | 2.4848e-06 / 2.4868e-06 / 2.4881e-06 | — | — | — | — | 3.464e-08 |
| 0.7 | 4.1844e-13 | 6.4373e-02 / 6.4376e-02 / 6.4377e-02 | 3.9319e-05 / 3.9327e-05 / 3.9332e-05 | 1.3088e-12 / 1.3077e-12 / 1.3107e-12 | — | — | — | 6.500e-12 |
| 0.75 | 3.6736e-15 | 7.2852e-02 / 7.2858e-02 / 7.2861e-02 | 8.1406e-05 / 8.1440e-05 / 8.1459e-05 | 9.7111e-10 / 9.7292e-10 / 9.7402e-10 | — | — | — | 5.043e-14 |
| 0.85 | 4.2856e-20 | 8.6645e-02 / 8.6645e-02 / 8.6651e-02 | 1.9659e-04 / 1.9658e-04 / 1.9664e-04 | 3.9539e-08 / 3.9530e-08 / 3.9572e-08 | 6.1561e-14 / 6.1466e-14 / 6.1669e-14 | — | — | 4.946e-19 |
| 0.9 | 4.2322e-23 | 9.2761e-02 / 9.2766e-02 / 9.2768e-02 | 2.6879e-04 / 2.6885e-04 / 2.6887e-04 | 1.0724e-07 / 1.0731e-07 / 1.0734e-07 | 2.2002e-12 / 2.2031e-12 / 2.2043e-12 | 2.5394e-22 / 2.5057e-22 / 2.5033e-22 | — | 4.562e-22 |
| 1.0 | 6.2828e-30 | 1.0337e-01 / 1.0335e-01 / 1.0335e-01 | 4.2879e-04 / 4.2830e-04 / 4.2840e-04 | 4.0610e-07 / 4.0486e-07 / 4.0511e-07 | 7.5944e-11 / 7.5411e-11 / 7.5512e-11 | 1.1701e-15 / 1.1512e-15 / 1.1545e-15 | 3.4708e-23 / 3.3175e-23 / 3.3369e-23 | 6.078e-29 |
| **Phi limit** (nu^Phi_n, COMPUTED) | 0 | 1.5110e-01 | 1.7849e-03 | 1.1640e-05 | 5.6175e-08 | 2.2567e-10 | 8.0108e-13 | 0 |

### Table D. The second normal: atom values a_n = atom_n(g)/||g||^2 at the ODD ground state (N = 96)

| L | lambda_odd0 | a_2 | a_3 | a_4 | a_5 | a_6 | a_7 |
|---|---|---|---|---|---|---|---|
| 0.45 | 2.406e-03 | -2.427e-01 | — | — | — | — | — |
| 0.54 | 2.461e-05 | -3.683e-01 | — | — | — | — | — |
| 0.6 | 5.966e-07 | -4.303e-01 | -2.414e-04 | — | — | — | — |
| 0.7 | 2.564e-10 | -4.994e-01 | -2.038e-03 | -5.928e-10 | — | — | — |
| 0.75 | 3.394e-12 | -5.258e-01 | -3.426e-03 | -1.793e-07 | — | — | — |
| 0.85 | 4.886e-17 | -5.674e-01 | -6.663e-03 | -4.338e-06 | -2.272e-11 | — | — |
| 0.9 | 7.372e-20 | -5.845e-01 | -8.436e-03 | -1.019e-05 | -5.976e-10 | -3.625e-19 | — |
| 1.0 | 1.679e-26 | -6.111e-01 | -1.182e-02 | -3.031e-05 | -1.303e-08 | -4.536e-13 | -3.715e-20 |
<!-- /TABLES -->

**Reading Table A (the coordinate chords).** (i) The "+" half-chord of e_n equals lambda_min(L)/nu_n(L) (Table C, last column
scaled) to 0.01-0.5 % for every pinned atom: the supporting hyperplane at the minimiser IS the boundary on that side, and
X3's tolerances (an upper bound from one witness) are the class value itself, e.g. X3's 7.1e-14 on Lambda(2) at L = 0.75 against
the pencil's 5.0117e-14 sqrt 2 = 7.088e-14 (CERTIFIED). (ii) The "-" half-chord of e_n equals lambda_odd,0/|a_n^odd| (Tables B, D)
to the same accuracy, e.g. at L = 1.0: 1.679e-26/0.6111 = 2.747e-26 against t_- = 2.7469e-26. The polyhedron cut out by the ten
lowest eigenvectors of each block reproduces every pinned chord to < 1 % ("fromK" columns in `chords.txt`), and the two ground
states alone reproduce them to < 0.5 %. (iii) Newly entered atoms (n = 4 at 0.7, n = 6 at 0.9, n = 7 at 1.0) are different:
their chords are O(0.1-1), nearly symmetric, and set by HIGH eigenvectors (the K = 10 polyhedron is off by a factor 1.2-2
there): the window sees them only through test functions of high frequency, where the form is far from its bottom. (iv) The
N-dependence is 0.1-0.5 % for L <= 0.75, 1-3 % at 0.85-0.9 and 6-10 % at 1.0 (N = 96 -> 128), always downward (the class
grows, the chords shrink, Fact 3): the N = 160 certificates are the binding ones and are what Table A quotes in bold. The
chords at N = oo are not known; the quoted values are upper bounds for the full class and the true chords are expected within
the N-trend of them (COMPUTED, not proved).

**The two-half-space model (COMPUTED; its ingredients PROVED).** Write delta = w - w^zeta. Facts 5-7 and Tables A-D give, at
every window computed,

    S_L near w^zeta  ~  { <nu(L), delta> <= lambda_even,0(L) }  cap  { <a^odd(L), delta> <= lambda_odd,0(L) },

with nu > 0 componentwise (Table C) and a^odd < 0 componentwise (Table D). The first half-space is the certified X3/X1a
"upper" tolerance in every coordinate at once; the second is the "lower" tolerance (X1a's c_lo side, Ec1) in every coordinate
at once. Because both normals are dominated by their n = 2 component (nu_3/nu_2 = 4.1e-3, nu_4/nu_2 = 3.9e-6, nu_5/nu_2 = 7.3e-10
at L = 1; a_3/a_2 = 1.9e-2, a_4/a_2 = 5.0e-5 there), the body is a thin slab transverse to e_2, of thickness
t_+(e_2) + t_-(e_2) = 2.8e-26 in w at L = 1 (4.0e-26 in Lambda(2)), extending in the directions where both normals are small,
which are the higher coordinates: in the (c_2, c_3) plane this is X1a's needle (their L = 0.6: c_2 slack [-1.96e-6, +4.90e-8]
with c_3 fixed; mine, Table A, 1.3843e-6 sqrt 2 = 1.958e-6 and 3.4565e-8 sqrt 2 = 4.888e-8, both CERTIFIED here as outer bounds;
their c_3 slack [-4.02e-3, +1.04e-3] against my 2.3181e-3 sqrt 3 = 4.015e-3 and 5.9936e-4 sqrt 3 = 1.038e-3: X1a's N = 96 float
values are reproduced by the arb/mp pencil to three digits, and now certified). The slab is not a half-space: the second
constraint is as sharp as the first up to the parity gap, and any argument that controls only the hurting direction (upper
bounds on the comb) misses S_L on the other side exactly as W3.1(b) says.

**The asymmetry and the parity gap (COMPUTED).** t_-/t_+ for e_2 is 9.7, 21.6, 40.0, 79.0, 128, 174, 276, 452 at L = 0.45 ...
1.0, equal to (lambda_odd,0/lambda_even,0) (nu_2/|a_2^odd|) with the parity gap 149, 231, 371, 613, 924, 1140, 1742, 2672 and
nu_2/|a_2^odd| = 0.065 ... 0.169. The gap is itself a rung of the ladder (Table B): the spectrum of Q^zeta on the class is a
near-kernel ladder with ratios lambda_1/lambda_0 = 5.9e3 (0.45) rising to 3.8e6 (1.0) on the even block and the odd ground state
sitting between the two lowest even levels. W3 §5.3's sampling count 2 e^{2L} - 7/4 (CITED-READ) of near-kernel modes is 3.2 (0.45), 4.9 (0.6), 7.2 (0.75), 9.2 (0.85),
13.0 (1.0); Table B shows 1, 3, 5, 7, 11 rungs (both parities together) below 1e-3 at those L, about two fewer at every window,
consistent with the count up to the threshold chosen (COMPUTED comparison, not a derivation).

**The identity directions.** (a) Lambda(4) = Lambda(2): the direction d_24 has chord [-7.2255e-10, +9.1685e-12] at L = 0.7,
[-9.0793e-12, +7.0877e-14] at 0.75, [-1.1994e-16, +6.9610e-19] at 0.85, [-1.7470e-19, +6.3052e-22] at 0.9, [-3.4673e-26,
+8.0716e-29] at 1.0 (CERTIFIED outer bounds; t here IS the common shift of c_2 and c_4). The ratio to the e_2 chord is exactly
sqrt 2 (0.7: 9.1685e-12/6.4831e-12 = 1.4142) at every window to four digits: the n = 4 component of both normals is invisible
(nu_4/nu_2 = 2e-11 at 0.7, 3.9e-6 at 1.0). So moving Lambda(4) with Lambda(2) costs nothing and buys nothing: the identity reduces
the dimension of the comb and does not change the pinning of Lambda(2) (X3 §4, confirmed). (b) Lambda(6) = 0: e_6 is a
coordinate direction, chord [-0.1018, +0.0763] in w at L = 0.9 ([-0.249, +0.187] absolute on Lambda(6); X3 had <= 0.41 from the
minimiser alone) and [-3.2867e-14, +5.0110e-15] at L = 1.0 ([-8.05e-14, +1.23e-14] on Lambda(6); X3: 1.3e-14), CERTIFIED outer
bounds. The support relation first bites at 2L ~ 1.9-2.0, as X3 said; both signs are now pinned.

**The worst direction and the second-order model.** The point of the boundary nearest to w^zeta lies, to first order, in the
direction nu at distance lambda_min/||nu||_2 = 1.02e-3 (0.45), 3.10e-6 (0.54), 3.46e-8 (0.6), 6.50e-12 (0.7), 5.04e-14 (0.75),
4.95e-19 (0.85), 4.56e-22 (0.9), 6.08e-29 (1.0) in w (Table C, last column); the pencil in the direction nu gives t_+ equal to
these to 0.1-2 % (`chords.txt`, "dir nu"), and since nu is e_2 to 4e-3, the worst direction is Lambda(2) itself. The quadratic
model lambda_min(w^zeta + delta) = lambda_0 - <nu, delta> - (1/2) delta^T H delta + O(|delta|^3) with
H_nm = 2 sum_{k >= 1} <g_0 atom_n g_k><g_k atom_m g_0>/(lambda_k - lambda_0) (second-order perturbation theory, PROVED for a
simple eigenvalue; the sum runs over the same parity block since the atoms preserve parity) was computed (`chords/*.json`,
field H_quadratic_w); at the boundary point delta* = (lambda_0/||nu||^2) nu the quadratic term is 1.8e-2 (0.45), 3.5e-3 (0.54),
8.7e-4 (0.6), 2.0e-4 (0.7), 1.1e-4 (0.75), 4.2e-5 (0.85), 1.7e-5 (0.9), 6.7e-6 (1.0) of the linear term (Table B, last column):
the boundary is a hyperplane to that relative accuracy at the scale of the "+" chord, and the principal curvatures there are
irrelevant to the chords. The principal axes of S_L near w^zeta in the brief's sense are therefore not those of H but the two
normals nu and a^odd (the slab), and the remaining directions (orthogonal to both) are long, set by the rungs lambda_k with
k >= 1 and by the just-entered atoms.

**What is CERTIFIED here, exactly.** For every row of Table A: an explicit Legendre polynomial g (exact dyadic coefficients, saved
in `witness/`), balls for Q^zeta(g)/||g||^2 and for s D(g)/||g||^2 with the latter's lower end > 0, and the directed upper end T_s
of their quotient; hence "for every t > T_s the comb w^zeta + s t d has a negative Rayleigh quotient at g, so is not in S_L" is
CERTIFIED (2048 bits), and the explicit witness at t = T_s (1 + 2^-8) has a certified negative quotient (`cert_N96.txt`,
`cert_N128.txt`, `cert_N160.txt`). Nothing two-sided is certified: no comb other than zeta's is shown to be IN S_L at any window (that would be a
positivity theorem; on the class, X1a §5.4 has the certified class-restricted version for its intervals, and I did not repeat
it). The class values (not bold) are COMPUTED at N = 96/128/160 and are upper bounds on the true chords.

## 3. R1: the minimiser condition

### 3.1 The data (COMPUTED)

Table C gives nu_n(L) at the eight windows and three N; `nu_trend.txt` gives nu_n(L) at the 33 grid points of W1 §10 (31) and X3 (2) with L >= 0.34 (gate-0's
N = 96 arb minimisers, the autocorrelation polynomial evaluated exactly in arb) and the float N = 256 minimisers at L <= 0.675
(agreeing to 4-5 digits):

<!-- NUTREND -->
| L | lambda_min | nu_2 | nu_3 | nu_4 | nu_5 | nu_6 | nu_7 | witness |
|---|---|---|---|---|---|---|---|---|
| 0.34 | 1.6091e-03 | — | — | — | — | — | — | N=96 arb |
| 0.346573 | 1.3293e-03 | — | — | — | — | — | — | N=96 arb |
| 0.3466 | 1.3283e-03 | 2.358194e-07 | — | — | — | — | — | N=96 arb |
| 0.35 | 1.1936e-03 | 9.052147e-05 | — | — | — | — | — | N=96 arb |
| 0.36 | 8.4958e-04 | 6.634864e-04 | — | — | — | — | — | N=96 arb |
| 0.375 | 4.9236e-04 | 2.166511e-03 | — | — | — | — | — | N=96 arb |
| 0.4 | 1.8134e-04 | 5.947299e-03 | — | — | — | — | — | N=96 arb |
| 0.425 | 5.8540e-05 | 1.071253e-02 | — | — | — | — | — | N=96 arb |
| 0.45 | 1.6163e-05 | 1.583878e-02 | — | — | — | — | — | N=96 arb |
| 0.475 | 3.8637e-06 | 2.084667e-02 | — | — | — | — | — | N=96 arb |
| 0.5 | 9.3423e-07 | 2.553001e-02 | — | — | — | — | — | N=96 arb |
| 0.525 | 2.7165e-07 | 3.046315e-02 | — | — | — | — | — | N=96 arb |
| 0.54 | 1.0646e-07 | 3.432467e-02 | — | — | — | — | — | N=96 arb |
| 0.549 | 5.6256e-08 | 3.637721e-02 | — | — | — | — | — | N=96 arb |
| 0.55 | 5.3116e-08 | 3.655801e-02 | 1.016145e-09 | — | — | — | — | N=96 arb |
| 0.575 | 9.6934e-09 | 4.162451e-02 | 4.948359e-07 | — | — | — | — | N=96 arb |
| 0.6 | 1.6078e-09 | 4.640793e-02 | 2.484834e-06 | — | — | — | — | N=96 arb |
| 0.625 | 2.7274e-10 | 5.108304e-02 | 6.841284e-06 | — | — | — | — | N=96 arb |
| 0.65 | 3.9625e-11 | 5.604204e-02 | 1.490332e-05 | — | — | — | — | N=96 arb |
| 0.675 | 3.7774e-12 | 6.039533e-02 | 2.567407e-05 | — | — | — | — | N=96 arb |
| 0.7 | 4.1844e-13 | 6.437334e-02 | 3.931858e-05 | 1.308813e-12 | — | — | — | N=96 arb |
| 0.725 | 4.9656e-14 | 6.856292e-02 | 5.779905e-05 | 1.166244e-10 | — | — | — | N=96 arb |
| 0.75 | 3.6736e-15 | 7.285209e-02 | 8.140646e-05 | 9.711062e-10 | — | — | — | N=96 arb |
| 0.775 | 2.5827e-16 | 7.624631e-02 | 1.040796e-04 | 3.351582e-09 | — | — | — | N=96 arb |
| 0.8 | 1.6560e-17 | 7.993586e-02 | 1.327562e-04 | 9.417160e-09 | — | — | — | N=96 arb |
| 0.825 | 8.1196e-19 | 8.341783e-02 | 1.639220e-04 | 2.093702e-08 | 1.998631e-15 | — | — | N=96 arb |
| 0.85 | 4.2856e-20 | 8.664537e-02 | 1.965888e-04 | 3.953875e-08 | 6.156051e-14 | — | — | N=96 arb |
| 0.875 | 1.6364e-21 | 8.995734e-02 | 2.339192e-04 | 6.960993e-08 | 5.327538e-13 | — | — | N=96 arb |
| 0.9 | 4.2322e-23 | 9.276099e-02 | 2.687884e-04 | 1.072442e-07 | 2.200227e-12 | 2.539616e-22 | — | N=96 arb |
| 0.925 | 1.2995e-24 | 9.570541e-02 | 3.086561e-04 | 1.619208e-07 | 7.302830e-12 | 7.955011e-19 | — | N=96 arb |
| 0.95 | 2.6438e-26 | 9.835078e-02 | 3.473926e-04 | 2.274219e-07 | 1.817125e-11 | 2.284267e-17 | — | N=96 arb |
| 0.975 | 5.0146e-28 | 1.009763e-01 | 3.886339e-04 | 3.108797e-07 | 3.994280e-11 | 2.257319e-16 | 7.606476e-28 | N=96 arb |
| 1.0 | 6.2828e-30 | 1.033736e-01 | 4.287923e-04 | 4.060960e-07 | 7.594400e-11 | 1.170079e-15 | 3.470831e-23 | N=96 arb |
| 0.4 | 1.8128e-04 | 5.948812e-03 | — | — | — | — | — | N=256 float |
| 0.45 | 1.6152e-05 | 1.584123e-02 | — | — | — | — | — | N=256 float |
| 0.5 | 9.3341e-07 | 2.553297e-02 | — | — | — | — | — | N=256 float |
| 0.54 | 1.0630e-07 | 3.432974e-02 | — | — | — | — | — | N=256 float |
| 0.549 | 5.6184e-08 | 3.638079e-02 | — | — | — | — | — | N=256 float |
| 0.6 | 1.6028e-09 | 4.641545e-02 | 2.489541e-06 | — | — | — | — | N=256 float |
| 0.65 | 3.9308e-11 | 5.605365e-02 | 1.492653e-05 | — | — | — | — | N=256 float |
| 0.675 | 3.6440e-12 | 6.040546e-02 | 2.570340e-05 | — | — | — | — | N=256 float |
<!-- /NUTREND -->

nu_2(L) is positive and strictly increasing from the entry of 2 on, through the whole range; nu_3, nu_4, nu_5, nu_6, nu_7 are
positive from their entries on and rise steeply (nu_3: 2.5e-6 at 0.6, 3.9e-5 at 0.7, 8.1e-5 at 0.75, 2.0e-4 at 0.85, 2.7e-4 at
0.9, 4.3e-4 at 1.0). The N-dependence is in the fourth-fifth digit (N = 96 -> 160) for every pinned atom. So on the data:

  **liminf_{L} nu_n(L) > 0 for each n = 2, 3, 4, 5 (COMPUTED trend over 0.35 <= L <= 1.0); nu_n(L) > 0 for every n and L
  computed, so along the minimiser the autocorrelation at log n has ONE sign.** The brief's "do both signs occur?" is answered
  no for the minimiser, yes for the body: the odd ground state (Table D) has every atom value negative, and the two together
  are what pins the comb from both sides.

### 3.2 Where the minimiser's Fourier mass sits (COMPUTED, `bands_N96.txt`, `nu_trend.txt`)

For the even pencil witness (= the minimiser to 1e-4 in direction) at every L >= 0.45: 99.98-100 % of ||g||^2 = (1/2pi) int |g-hat|^2
lies in |r| < gamma_1 = 14.13, the peak of |g-hat|^2 is at r = 0, and |g-hat(gamma_k)|^2/||g||^2 at the first five zeros is 1e-9 ...
1e-6 at L = 0.45, 1e-13 ... 1e-8 at 0.54, 1e-17 ... 1e-11 at 0.6, 1e-24 ... 1e-17 at 0.7, 1e-28 ... 1e-21 at 0.75 and below the
float floor (1e-33) from 0.85 on. The odd witness (the one that sets the "-" chords) has 99.2-99.99 % below gamma_1 with its peak
at r = 5.86 (0.45), 5.53, 5.36, 5.17, 5.09, 4.98, 4.92, 4.86 (1.0), moving toward pi/log 2 = 4.53, the frequency at which the
2-atom's symbol 2 cos(r log 2) is most negative. So: **the minimiser does not concentrate near the first zeros; it nulls them
and keeps its mass in the zero-free band |r| < gamma_1** (W3 §5.6's zero-sum anatomy, CITED-READ, is the complementary
statement: the margin is carried by the leakage onto gamma_2 ... gamma_20 and the tail). nu_2(L) = (1/pi ||g||^2) int |g-hat|^2
cos(r log 2) dr is small because |g-hat|^2 is spread over [0, ~10], where cos(r log 2) completes a period (9.06); it grows as
the mass contracts toward r = 0 with L.

### 3.3 The natural limit: the radical kernel Phi (COMPUTED; the limit CONJECTURED)

W3 Theorem W3.2 (CITED-READ, PROVED there modulo admissibility) uses Phi with Phi-hat = Xi, a function in the radical of the
unrestricted Weil form, whose truncation Phi_L has W(Phi_L) = W(Phi 1_{|u|>L}) -> 0 doubly exponentially; gate-3 fitted the
window minimiser as g-hat = Xi(r) e^{a r^2}, a ~ 0.021 e^{-2L} (W3 §5.3, CITED-READ). If the even ground state tends to Phi as
L -> oo (a -> 0), its normal tends to

    nu^Phi_n := 2 f_Phi(log n)/||Phi||^2 = (2 int Xi^2 cos(r log n) dr) / (int Xi^2 dr),

COMPUTED (`x5_phi.py`, mpmath 30 digits, the u-side and the Fourier-side integrals agreeing to 15 digits; int Phi = xi(1/2) =
0.49712077818831 and ||Phi||^2 = 0.319751811961621 as checks, the latter W3's number): nu^Phi_2 = 0.151105, nu^Phi_3 =
1.78487e-3, nu^Phi_4 = 1.16403e-5, nu^Phi_5 = 5.61748e-8, nu^Phi_6 = 2.25669e-10, nu^Phi_7 = 8.01076e-13, nu^Phi_8 = 2.60e-15,
nu^Phi_9 = 7.89e-18, nu^Phi_11 = 6.27e-23, nu^Phi_13 = 4.33e-28. Three remarks. (i) They are all positive, and PROVABLY so given
Phi > 0 (Polya's positivity of Phi, FROM MEMORY; checked here on a grid of 47 points in [0, 2.3], minimum 2.3e-130 > 0, and Phi is
even: the series' evenness checked to 1e-31 at u = 0.5, 1): f_Phi(u) = int Phi(v) Phi(v - u) dv > 0. So the one-signedness of the
minimiser's normal is what the limit predicts. (ii) They decay like n^{9/2} e^{-2 pi n} (the saddle v = u/2 of Phi(v)Phi(u - v),
Phi(u/2)^2 ~ 16 pi^4 e^{9u/2} e^{-2 pi e^{u}}, e^u = n): the limit normal is e_2 to 1.2 %, and the "+" chord of a coordinate n
in the limit regime is lambda_min(L)/nu^Phi_n ~ lambda_min(L) e^{2 pi n} n^{-9/2}: an atom is pinned to relative precision
epsilon once lambda_min(L) < epsilon nu^Phi_n, i.e. (W3's law ln lambda = -9.1 L e^{2L}) once 9.1 L e^{2L} > 2 pi n + log(1/eps):
the quantitative form of "entry at 2L = log n, pinned 0.05 later". (iii) The computed nu_2(L) moves toward 0.151 (0.016 at 0.45,
0.103 at 1.0) but is far from it; the truncations Phi_L have nu^{Phi_L}_2 = 0.084 (0.45), 0.142 (0.6), 0.1500 (0.7), 0.15109
(0.85), 0.151105 (1.0), so the minimiser is NOT close to Phi_L either: gate-3's model g-hat = Xi e^{a r^2} with a = 0.021 e^{-2L}
gives nu_2^model = 0.0114 (0.45), 0.0197 (0.54), 0.0251 (0.6), 0.0332 (0.7), 0.0369 (0.75) against the computed 0.0158, 0.0343,
0.0464, 0.0644, 0.0729, and reproduces them only with a refitted a that falls faster than e^{-2L} (a e^{2L} = 0.019, 0.015,
0.011, 0.005, 0.0014 at those L; `gauss_model.txt`); the same refitted model gets nu_3 wrong by a factor 20-50. So the
one-parameter Gaussian picture describes the zero-nulling but not the normal. **The convergence nu_n(L) -> nu^Phi_n is
CONJECTURED (consistent trend, no proof, no rate).**

### 3.4 The lemma: first-order exclusion, then the unconditional two-sided version

Write W for the full Weil form on the domain (so Q_L^{w^zeta}(g) = W(g) when supp g in [-L, L]) and, for finitely supported
delta (delta in c_00), Q_L^{w^zeta + delta}(g) = W(g) - sum_n delta_n atom_n(g), valid for every admissible g whatever its support
(atoms outside the window vanish on g).

**Lemma A (first-order exclusion; PROVED, elementary, no RH).** Let g_L be admissible with supp g_L in [-L, L], ||g_L|| = 1 and
limsup_{L -> oo} W(g_L) <= 0. If delta in c_00 satisfies liminf_L sum_n delta_n atom_n(g_L) > 0, then w^zeta + delta is not in S_L
for all large L. *Proof.* Q_L^{w^zeta + delta}(g_L) = W(g_L) - sum_n delta_n atom_n(g_L) is eventually negative. QED.
The minimisers qualify: W(g_L) = lambda_min(L) <= 16 pi^4 e^{9L} e^{-2 pi e^{2L}} -> 0 is W3.2's radical bound (PROVED modulo
admissibility, CITED-READ), so limsup_L W(g_L) <= 0 UNCONDITIONALLY; W(g_L) -> 0 holds under RH (then lambda_min > 0), and
without RH lambda_min(L) may become negative, which only strengthens the conclusion. (Revision 1: the first version wrote
"lambda_min(L) -> 0 is unconditional", which is wrong as stated, since unconditionally only the upper bound is known; bb's
X5-B1. Lemma A needs only the limsup, and Lemma B is unaffected.) Then the lemma excludes every delta with liminf <delta, nu(L)> > 0; with the computed one-signed nu this is
every INCREASE of a weight (delta = t e_n, t > 0) and every delta whose nu-weighted sum is eventually positive. **The hypothesis
that is not proved is liminf_L nu_n(L) > 0** (section 3.1, COMPUTED; 3.3, CONJECTURED limit). The lemma says nothing about
decreases of a weight: along the minimiser the quotient then increases, and a different test function is needed, which is what
Lemma B supplies.

**Lemma B (two-sided exclusion from the radical; PROVED-sketch).** For a real polynomial p let g_p := p(-i d/du) Phi, so that
g_p-hat(r) = Xi(r) p(r), with Phi, Xi as in W3.2 (Xi(r) = xi(1/2 + ir), Phi-hat = Xi). Then:
(i) g_p lies in the radical of W: W(g_p, h) = 0 for every admissible h. *Reason.* By the explicit formula the zero side of
W(g_p, h) is a sum over the zeros rho = beta + i gamma of terms each carrying the factor g_p-hat(gamma - i(beta - 1/2)) =
Xi(gamma - i d) p(.) with Xi(gamma - i d) = xi(1/2 + i gamma + d) = xi(rho) = 0 (gate-0's convention for Phi_f(rho), weil_arb.py
header and W1 wf64.zero_side, CITED-READ): every term vanishes, on or off the line. UNCONDITIONAL. The routine step is the
validity of the explicit formula for f = g_p * h~ with g_p of super-exponential decay (Phi and its derivatives decay like
exp(-pi e^{2|u|}) times e^{O(|u|)}), the same admissibility W3.2 assumes and does not re-verify (W3 §5.4, CITED-READ).
(ii) For the truncations g_{p,L} := g_p 1_{[-L,L]} and h_{p,L} := g_p - g_{p,L}: W(g_{p,L}) = W(g_p) - 2 W(g_p, h_{p,L}) +
W(h_{p,L}) = W(h_{p,L}) by (i), and W(h_{p,L}) -> 0 doubly exponentially in L by W3.2's estimate (each piece of W(h) is bounded
by norms of h that decay like Phi(L)^2 e^{O(L)} = exp(-2 pi e^{2L} + O(L))); PROVED-sketch exactly as W3.2 (constant chase not
done). COMPUTED for p = 1: W(h_L)/||Phi_L||^2 = 7.0e-4, 1.2e-7, 1.2e-14, 6.9e-27, 1.3e-47 at L = 0.5, 0.75, 1, 1.25, 1.5 (W3 §5.4).
(iii) atom_n(g_{p,L}) -> atom_n(g_p) = 2 f_{g_p}(log n) = (1/pi) int_R Xi(r)^2 p(r)^2 cos(r log n) dr as L -> oo (g_{p,L} -> g_p in
L^2, f continuous in L^2 x L^2). PROVED.
(iv) For delta in c_00, delta != 0, put D_delta(r) := sum_n delta_n cos(r log n). It is a non-zero continuous almost-periodic
function (the frequencies log n are distinct and positive, so the cosines are linearly independent: Fourier uniqueness) with
Bohr mean zero (no constant term); an almost-periodic function that is <= 0 everywhere with mean zero vanishes identically
(it is bounded away from zero on a relatively dense set of intervals wherever it is non-zero), so D_delta takes positive values
on some open interval J. PROVED. Then
sum_n delta_n atom_n(g_p) = (1/pi) int Xi^2 p^2 D_delta dr, and **polynomials are dense in L^2(Xi(r)^2 dr) (PROVED; the
argument is bb's, REVIEW_X5.md 188236c6, replacing revision 0's appeal to Carleman and M. Riesz from memory).** Proof. Xi(r) =
O(e^{-pi |r|/4} |r|^{7/4}) (Stirling for Gamma(s/2) at s = 1/2 + ir and the polynomial bound for zeta on the line; standard, the
exponential rate is all that is used), so int e^{c|r|} Xi(r)^2 dr < oo for every c < pi/2. Let h in L^2(Xi^2 dr) be orthogonal to
every polynomial and put F(z) := int e^{izr} h(r) Xi(r)^2 dr. For |Im z| < c/2, Cauchy-Schwarz gives int |e^{izr} h| Xi^2 dr <=
||h||_{L^2(Xi^2)} (int e^{2|Im z||r|} Xi^2 dr)^{1/2} < oo, uniformly on compact subsets of the strip, so F is analytic there, and
F^{(k)}(0) = i^k int r^k h Xi^2 dr = 0 for every k >= 0. Hence F == 0 on the strip, in particular on R: the Fourier transform of
h Xi^2 in L^1(dr) vanishes, so h Xi^2 = 0 a.e., i.e. h = 0 in L^2(Xi^2 dr). QED. Approximating 1_J in L^2(Xi^2 dr) by a polynomial p
gives int Xi^2 p^2 D_delta > 0 (the error is bounded by ||D_delta||_oo ||p - 1_J|| ||p + 1_J|| in L^2(Xi^2 dr), and
int_J Xi^2 D_delta > 0 since Xi has only isolated zeros). For the coordinate and identity directions no density argument is
needed: explicit p are tabulated below.
(v) Conclusion. With such a p, Q_L^{w^zeta + delta}(g_{p,L}) = W(h_{p,L}) - sum_n delta_n atom_n(g_{p,L}) -> -(1/pi) int Xi^2 p^2
D_delta dr < 0, so **w^zeta + delta is not in S_L for all L >= L_delta.** QED (modulo the one named routine input, admissibility).

**Theorem (rigidity of zeta's comb among finite perturbations; PROVED-sketch, UNCONDITIONAL).**
(cap_L S_L) cap (w^zeta + c_00) is contained in {w^zeta}; it equals {w^zeta} iff RH (Fact 3). Nothing in the proof assumes
anything about the location of the zeros: the radical property of Xi p holds because xi vanishes at every zero wherever it is.

**Explicit radical witnesses for the coordinate directions (COMPUTED, `phi.txt`; the sign is what matters).** The table gives
nu^{g_p}_n = atom_n(g_p)/||g_p||^2 = 2 int Xi^2 p^2 cos(r log n) / int Xi^2 p^2 (over r >= 0, the integrands being even):

| p (g_p-hat = Xi p) | n = 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| 1 (Phi itself) | +0.1511 | +1.78e-3 | +1.16e-5 | +5.6e-8 | +2.3e-10 | +8.0e-13 | +2.6e-15 | +7.9e-18 |
| r (Phi') | **-0.1915** | +0.1272 | +4.9e-3 | +7.7e-5 | +7.7e-7 | +5.6e-9 | +3.4e-11 | +1.8e-13 |
| r^2 | +0.846 | **-0.2180** | +0.0298 | +3.9e-3 | +1.3e-4 | +2.3e-6 | +2.8e-8 | +2.7e-10 |
| r^3 | +0.891 | +0.0972 | **-0.0419** | **-3.2e-3** | +2.3e-3 | +1.7e-4 | +5.2e-6 | +1.0e-7 |
| r^4 | +0.692 | +0.662 | -0.175 | +0.0342 | **-8.2e-3** | +6.9e-4 | +1.5e-4 | +8.3e-6 |
| r^5 | +0.941 | +0.801 | +0.130 | -0.0910 | +0.0193 | **-2.1e-3** | **-2.2e-4** | +6.5e-5 |
| r^6 | +1.103 | +0.682 | +0.454 | -0.103 | +2.2e-3 | -5.6e-4 | +8.4e-4 | **-2.3e-4** |

So for every n <= 9 there is an explicit radical function with atom_n > 0 (p = 1) and one with atom_n < 0 (bold), and for the
identity direction d_24 the pair (1, r) does it (0.1511/sqrt 2 + 1.16e-5/2 > 0; -0.1915/sqrt 2 + 4.9e-3/2 < 0). For these
directions Lemma B is PROVED-sketch with COMPUTED signs (the integrals are not enclosed; the signs are at the 1e-1 ... 1e-4
level against 30-digit quadrature, far from marginal); for general delta it rests on the density step, now PROVED.

**What the theorem does and does not say about the computed chords.** The radical witnesses give the chords only as
<= W(h_{p,L})/|atom_n(g_{p,L})|, which is larger than the computed class chords by the factor W(h_L)/lambda_min(L) = 7.5e2
(L = 0.5), 3.3e7 (0.75), 1.9e15 (1.0) (W3 §5.4 against Table B): the window minimiser improves on the truncated radical function
by the Gaussian factor (gate-3), and the sharp finite-L shape is Table A, not the theorem. The theorem gives the qualitative
two-sided statement unconditionally and with an explicit, doubly exponential rate in L; the computations give the sharp shape
at the windows where it can be seen.

**Which hypotheses are unproved, exactly.** For the lead's conditional R1 as posed (minimisers + liminf of nu): the liminf
(3.1, 3.3). For the unconditional Theorem: (a) admissibility of g_p and g_p * h~ in the explicit formula (routine, the step
W3.2 shares, not written out); (b) for the tabulated directions, the COMPUTED signs of eleven integrals (the density step
for general delta is PROVED above). Nothing else.

## 4. R2: what rigidity buys and does not buy

The lead's reading stands and is sharpened, not changed. (1) Rigidity does not prove RH. The Theorem says the comb body's
intersection cap_L S_L meets every finite-dimensional affine slice w^zeta + span(e_{n_1}, ..., e_{n_k}) in at most one point,
and RH is the statement that it meets it at all (at w^zeta). The uniqueness half is now UNCONDITIONAL (PROVED-sketch); the
existence half is RH, untouched. (2) It is a statement about FINITE perturbations only. Infinitely supported perturbations are
not covered: the fakes of W1 in zeta's frame (TW is such a perturbation and leaves S_L at 0.358; whether some infinite
perturbation stays in every S_L is the question whether a Weil-positive object with zeta's archimedean data other than zeta
exists), and perturbations that are not combs at all (a measure cos(r_0 u) du on the u-side, which corresponds to adding a
point mass at r_0 to the zero measure and does stay positive; its "comb" has D_delta = a negative delta function, one-signed,
exactly the case the mean-zero argument excludes for finite delta). So rigidity among finite perturbations is a property of
the finite Dirichlet structure (D_delta has mean zero), not a property of zeta. (3) Quantitatively, the body is thin in a way
that no inequality family on the record approaches: at 2L = 2 its extent in Lambda(2) is [-3.5e-26, +8.1e-29] around log 2 and
shrinks like exp(-9.1 L e^{2L}) on the + side and like the odd rung on the - side; by Fact 2 these are the extents at every
larger window too. (4) The reframing's value, as the lead put it: positivity is overdetermined, the archimedean data plus
positivity on all windows pin the primes. The present results make that precise in two ways: the pinning acts through exactly
two directions per window (the two parity ground states), and the pinning is unconditional in the sense of the Theorem.
Nothing here suggests how to produce a point of cap_L S_L without the zeros; everything here says how small the target is.
(5) Scope. The Theorem is not about zeta: for any object F with a functional equation (completed function Xi_F entire after the
polar factor, with the usual decay on horizontal lines) the radical functions Xi_F p, the truncation argument and the mean-zero
step are verbatim the same, so F's comb is rigid among finite perturbations in F's frame (PROVED-sketch, same inputs). What it
pins is the finite Dirichlet structure of a comb against a fixed functional equation; it claims nothing about infinitely
supported perturbations, nothing about existence, and nothing about RH (bb's scope point).

## 5. Consistency checks against the record (COMPUTED unless marked)

- lambda_min(L) at N = 96 reproduces gate-0 / W1 §10 to all printed digits at the eight windows (`mats_N96.log`).
- X3 Table 2 (CERTIFIED there) against Table A here: tol_2(0.75) = 7.1e-14 vs 5.0117e-14 sqrt 2 = 7.088e-14; tol_3(0.75) = 7.8e-11
  vs 4.4702e-11 sqrt 3 = 7.743e-11; tol_4(0.75) = 7.6e-6 vs 3.5488e-6 x 2 = 7.098e-6; tol_6(1.0) = 1.3e-14 vs 5.011e-15 sqrt 6 =
  1.227e-14; tol_2(0.54) = 4.39e-6 vs 3.0883e-6 sqrt 2 = 4.368e-6. The pencil values are 0.5-7 % below X3's (X3's witness is
  the minimiser; the pencil vector is the optimum for that direction), as they must be.
- X1a §0 and §4.1 (CERTIFIED outer bounds there) against Table A: at L = 0.6, c_2 slack [-1.96e-6, +4.90e-8] vs [-1.958e-6,
  +4.888e-8]; c_3 slack [-4.02e-3, +1.04e-3] vs [-4.015e-3, +1.038e-3]. At L = 0.45 (2L = 0.9) X1a's I_L = [0.67936, 0.69456],
  i.e. [-1.38e-2, +1.41e-3] about log 2, vs [-9.7521e-3 sqrt 2, +1.0018e-3 sqrt 2] = [-1.379e-2, +1.417e-3]. Agreement to three
  digits in every case (X1a: float N = 96/192; here arb/mp N = 96-160 and certified).
- W3 §3.4's decomposition at the minimiser (CITED-READ) is consistent with nu_2 = 2 f(log 2)/||g||^2: PR(g*) = 2 Lambda(2)
  2^{-1/2} f(log 2)/||g||^2 = (log 2/sqrt 2) nu_2 gives 1.251e-2 at L = 0.5 from nu_2 = 0.02553 (W3: 1.251e-2) and 2.275e-2 at 0.6 from
  0.04641 (W3: 2.275e-2).
- X1a (cstar.md, md5 4cd6221f at the end of this session; the lead quoted 49389ca8 at launch; unreviewed) is the source for the
  e_2 chord below 2L = log 3 and for the (c_2, c_3) needle below log 4, with its own CERTIFIED outer bounds (`X1a/out/cert_runs.txt`)
  and class-restricted PD certificates (`xcert_matrix.py`); those are cited, not redone. My windows 0.45, 0.54, 0.6 overlap its
  range only as a cross-check (above), and my certification route is X3's (W1's `wcert2` on exact dyadic witnesses) rather than
  X1a's `xcert.py`, which wraps the same engine; the block-by-block reading of the normal the lead asked for is Tables C (even)
  and D (odd), and X1a's "c_lo > 0 because the prime 2 carries positivity against the pole on odd g" is Table D's a_2^odd < 0.
- The 226 certificates: every explicit witness quotient negative (`cert_N96.txt`, `cert_N128.txt`, `cert_N160.txt`); every sD lower end positive.

## 6. For the lead and for X2 (no score; KT-CX1 v2 is X2's to apply)

1. A Type (B) uniform zeta-only inequality (PLAN.md §C) must, at each window, control the comb in BOTH parity ground states:
   from above on the even one to lambda_even,0(L) and from below on the odd one to lambda_odd,0(L), in the directions nu(L)
   (Table C) and a^odd(L) (Table D). "Consistent with nu_L's behaviour" means concretely: the argument's error in Lambda(2),
   whatever its form, must be below t_+ sqrt 2 on one side and t_- sqrt 2 on the other (Table A, bold), and it must not disturb
   Lambda(3), Lambda(4), ... by more than their own chords, which are larger by factors e^{2 pi (n - 2)} n^{-9/2} in the limit regime
   (Table C's last row) but still 1e-11 ... 1e-5 at 2L = 1.5. The two-sidedness is W3.1(b)'s, now with the exact directions.
2. The exact identities (X3 §4) do not change the budgets: d_24's chord is the e_2 chord times sqrt 2 to four digits at every
   window; Lambda(6) = 0 is pinned to 1.2e-14 at 2L = 2 from both sides. X2 can use them to reduce the comb's dimension and for
   nothing else (X3's conclusion, confirmed from both sides).
3. The Theorem of section 3.4 is an obstruction-shaped positive statement X4 can use with the scope sentence of KT-CX1 v2 §C: "no
   finite modification of zeta's comb is window-positive at every L; positivity on all windows pins the comb to zeta among
   finite perturbations, unconditionally". It is not a class theorem and bars no inequality by itself (it bars combs, not
   arguments; the scope sentence applies as X3 §4 says for Lemma P).
4. What X2 cannot get from here: any lower bound on a chord (that is positivity for a perturbed comb), any statement about
   infinitely supported perturbations, any statement at a window beyond L = 1.0 except by nesting (Fact 2: the chords at
   L > 1 are inside those at L = 1).

## 7. What is not established

- Every chord value is class-restricted (Legendre degree < N, N <= 160) and an UPPER bound on the full-class chord; the
  N-trend (0.1 % to 10 %) is the only indication of the full-class value. No lower bound on any chord is proved or certified.
- The two-half-space model and the "entry rule" are COMPUTED descriptions at eight windows, not theorems.
- liminf nu_n(L) > 0 and nu_n(L) -> nu^Phi_n: COMPUTED trend and CONJECTURED limit; the odd ground state's atom values are
  COMPUTED to move away from the Phi' limit (a_2: -0.24 -> -0.61 against -0.19 for p = r), so the identification of the odd
  ground state's limit is open.
- Lemma B / the Theorem: PROVED-sketch. The admissibility of g_p in the explicit formula is the step W3.2 also leaves routine;
  the density of polynomials in L^2(Xi^2 dr) is PROVED (bb's argument, revision 1; revision 0 had it from memory); the signs
  of the tabulated radical atom values are COMPUTED (30-digit quadrature, not enclosed). Polya's Phi > 0 is FROM MEMORY and
  checked on a grid.
- gate-0's arb matrices have unenclosed quadrature (gate-0's own caveat; W1 §10 T16 says what is and is not certified about
  them); the certificates of section 2 do not depend on them (they use W1's exact-witness engine on the saved vectors).
- Fact 3's domain remark: Weil's criterion is CITED, not re-proved; the computations are on polynomial test functions, inside
  the domain.
- Nothing here passes or fails KT-CX1 v2; nothing here is a kill-test candidate. conjecture1_proved = False.

## 8. Reproduce (python3 3.9.6, numpy 1.23.5, scipy 1.13.1, mpmath 1.3.0, python-flint 0.6.0; BLAS pinned to one thread in
every process; at most 8 processes at any time; all under `cx1/X5/out/`)

| script | does | writes |
|---|---|---|
| `x5_arbmats.py L N prec digits` | gate-0's arb engine (read-only): B = arch + pole, every atom matrix, Gram, consistency with gate-0's H | `mats/L*_N*_p*.json`, `mats_N96.log`, `mats_N128.log`, `mats_N160.log`, `mats_N160b.log` |
| `run_mats.sh N prec`, `run_mats160b.sh` | the eight windows per N | (as above) |
| `x5_chords.py L N prec dps` | spectrum, normal nu, atom values on the ten lowest eigenvectors, pencil chords in every direction, quadratic model, witnesses | `chords/L*_N*.json`, `witness/*.json`, `chords.txt`, `chords_N*.log` |
| `run_chords.sh N prec dps` | the eight windows per N (waits for the matrices) | (as above) |
| `x5_cert.py N` | CERTIFIED outer bounds T_+- for every witness (wcert2, 2048 bits) + explicit negative witness | `cert_N96.json/txt`, `cert_N128.json/txt`, `cert_N160.json/txt` |
| `x5_phi.py` | Phi > 0, evenness, int Phi = xi(1/2); nu^Phi_n; truncations Phi_L; radical functions g_p and their atom signs | `phi.txt`, `phi.json` |
| `x5_nu_trend.py` | nu_n(L) at gate-0's N = 96 arb minimisers on W1's grid + X3's two points; float N = 256 minimisers; Fourier band shares | `nu_trend.txt`, `nu_trend.json` |
| `x5_bands.py N` | Fourier mass of the e_2 witnesses: shares below gamma_1/20/30/50, peak, |g-hat(gamma_k)|^2 | `bands_N96.txt` |
| `x5_gauss_model.py` | gate-3's Xi e^{a r^2} model against the computed nu_2, refitted a | `gauss_model.txt` |
| `x5_summary.py`, `x5_tables.py` | the N-convergence summary and the Markdown tables of this memo | `summary.txt`, `tables.md` |

Timings: matrices 12 s (N = 96), 36 s (128), 67 s (160) per window; chords 15-50 s (96), 1-3 min (128), 5-12 min (160) per window;
certificates 1-4 s each. Imports from `ww1/W1/out` and `gate0/weil_ladder` are read-only.

## 9. Label summary

PROVED: Facts 1, 2, 4, 5, 6, 7 of section 1; Lemma A; steps (iii), (iv) of Lemma B including the density of polynomials in
L^2(Xi^2 dr) (bb's argument); the second-order model's form. PROVED-sketch
(modulo named routine steps): Lemma B (i), (ii), (v) and the Theorem. CERTIFIED (arb 2048 bits, W1's exact-witness engine): the
226 outer chord bounds (the per-direction minima are Table A's bold entries) with their explicit negative witnesses. COMPUTED: everything in Tables A-D not in
bold; the spectra; the normals; the band shares; nu^Phi_n and the radical table; the Gaussian-model comparison. CITED-READ:
the lead's note, PLAN.md with Addenda 1-3, X3 ledger.md, X1a cstar.md §0/2/4, W1 crossings.md §0/§10, W3 margin.md, the engines'
headers; bb's REVIEW_X5.md 188236c6 (the density proof). FROM MEMORY: Weil's criterion's exact domain statement; Polya's
positivity of Phi; the asymptotic size of Xi(r) (only its exponential rate is used). CONJECTURED: nu_n(L) -> nu^Phi_n.
conjecture1_proved = False.

## 10. Revision history

Revision 0: md5 c1d717c9, 616 lines (the version bb reviewed, REVIEW_X5.md 188236c6). Revision 1 (2026-10-18, after bb's
review via the lead; pre-edit copy `out/rigidity_pre_v2.md`, md5 c1d717c9): (1) X5-B1, binding: Lemma A and sections 0/3.4 now
state limsup_L W(g_L) <= 0 (unconditional for the minimisers by W3.2) instead of "lambda_min -> 0 unconditional"; Lemma B
unaffected. (2) The density of polynomials in L^2(Xi^2 dr) is PROVED by bb's strip-analyticity argument in Lemma B (iv); the
Carleman / M. Riesz appeal from memory is removed; labels in sections 0, 3.4, 7, 9 updated. (3) Scope wording in sections 0 and 4:
the Theorem holds for any object with a functional equation, is a property of finite Dirichlet structure, not of zeta, and is not
progress on RH. No number changed.

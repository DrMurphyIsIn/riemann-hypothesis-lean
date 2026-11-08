# SQ-1 / habiro: pre-registration (2026-11-05, before any computation)

Track habiro of round SQ-1 (RULES.md 22f84669; PLAN.md v2.1 29e839d7, KT-SQ1 v2.1 in force). conjecture1_proved = False.
Nothing here is progress on RH. Written BEFORE the control run and before any Arb computation.

## 0. Object under test

The Habiro / cyclotomic configuration of twoleg/W2 (md5 53157e30): the curves C_n = Spec Z[zeta_n] = V(Phi_n) on A^1_Z,
finite intersection C_a . C_{a p^k} = phi(a) log p (PROVED there, 1770 pairs checked), Delta-row C_1 . C_n = Lambda(n).
Basis e_n = n^{-1/2} C_n (Weil normalisation), smeared as Gaussian bumps h_n(x) = exp(-(x - log n)^2 / 2 sigma^2) on the log
line (W2 s4.1); for a pair (m, n) the cross-correlation is F_mn(x) = sigma sqrt(pi) exp(-(x - (log m - log n))^2 / 4 sigma^2),
hhat_mn(r) = 2 pi sigma^2 exp(-sigma^2 r^2) exp(i r (log m - log n)).  Metric G_mn = F_mn(0) (L^2 Gram of the bumps);
lambda_min always means the smallest generalised eigenvalue of (M, G), as in W2 s4.2.

Explicit-formula pieces (record conventions, ww1/W1/out/wobjects.py and twoleg/C/harness.py): for an object with
Lambda(s) = Q^s prod_j Gamma(lam_j s + mu_j) F(s), r_F poles at 0 and 1, -F'/F = sum c(n) n^{-s}:
  M^Weil_mn = r_F [Phi_mn(0) + Phi_mn(1)] + 2 log Q F_mn(0) + (1/2pi) int hhat_mn(r) sum_j 2 lam_j Re psi(lam_j/2 + mu_j + i lam_j r) dr
              - sum_n c(n) n^{-1/2} [F_mn(log n) + conj-term F_mn(-log n)]
with Phi_mn(s) = int F_mn(u) e^{(s-1/2)u} du = 2 pi sigma^2 exp((s-1/2) D + sigma^2 (s-1/2)^2), D = log m - log n.
Modulated families (gamma != 0): h_n -> e^{-i gamma x} h_n, i.e. F_mn -> e^{-i gamma x} F_mn, hhat_mn(r) -> hhat_mn(r - gamma)
(sign fixed by the zero-side closure check, below).

Objects (record definitions; FROM the files named, not from memory):
  zeta : Gamma_R(s), Q = pi^{-1/2}, r = 1, c(p^k) = log p.
  chi5 : Gamma_R(s), Q = (5/pi)^{1/2}, r = 0, c(p^k) = chi_5(p^k) log p (chi_5 = [0,1,-1,-1,1] mod 5, even).
  DH   : Gamma_R(s+1), Q = (5/pi)^{1/2}, r = 0, c(n) from a(n) periodic mod 5 = (0, 1, kappa, -kappa, -1), all n.
  EP5  : Gamma_C(s) = 2 (2pi)^{-s} Gamma(s), Q = sqrt(20)/(2pi), r = 1, c(n) from a(n) = r_Q(n), Q = m^2 + 5 n^2, a(1) = 2.
  W    : Weng Z_{2,Q} = A(s)(1 + eps(s)), A(s) = zeta*(2s)/(s-1), eps = A(1-s)/A(s) (WENG_ZOO_DRAFT.md; formula_check.md).
         Explicit formula derived in MEMO s3 (contour Re s = c > 1, FE, dominance |eps| < 1 on Re s > 1/2 for T >= 1):
         sum_rho hhat(gamma_rho) = Phi(0) + Phi(1) + [ -2 log pi F(0) + (1/2pi) int hhat(r) 2 Re psi(1/2 + i r) dr ]
                                   - sum_n 2 Lambda(n) n^{-1} [F(2 log n) + F(-2 log n)]  (comb on squares, c(p^{2k}) = 2 log p)
                                   - int_0^oo [F(u) + F(-u)] e^{u/2} du                   (Ker: the 1/(s-1) of A)
                                   + (1/2 pi i) int_{(c)} kappa(s) [Phi(s) + Phi(1-s)] ds,   kappa = eps'/(1 + eps)  (Corr).
         W_T (T = 0.5, 0.8): A_T(s) = -zeta*(2s) T^{s-1}/(s-1), eps_T = -((s-1)/s) (zeta*(2s-1)/zeta*(2s)) T^{1-2s}; the
         conductor shifts (2 log Q -> 2 log Q + 2 log T), Ker and comb unchanged, Corr with kappa_T. For T < 1 the dominance
         fails, so the contour for Corr must avoid zeros of 1 + eps_T on Re s > 1/2: Corr for W_T is computed on Re s = c = 5/4
         and the zeros of 1 + eps_T with Re s > 5/4 (if any below the cut-off height) are added explicitly; if this cannot be
         made rigorous within budget, W_T is reported COMPUTED (float, zero side from WENG_ZOO_DRAFT's certified zeros) not
         CERTIFIED, and said so.
  Validation of every object: float closure ||M^Weil - zero side|| / ||M^Weil|| <= 1e-10 against the record's zero lists
  (zeta: B/scripts/zeros2000.json; DH, EP5: wall2/H/out *_zeros_on.npy + wall1/C/out *_zeros.csv (off-line); W: w8 zeros_weng.json,
  200 zeros to 198.5, COMPUTED) on the families whose hhat is negligible beyond the list's height. A family/object pair that
  fails closure is not reported.

Candidates (the pairing on span{e_n}):
  WEIL : M^Weil above (inserted; the reference and the calibration of what the WINDOW can see).
  R0   : the radial (scaling, R*_+) completion of the configuration. MEMO s2 argues that the only FORCED archimedean Green's
         function is Connes's local term at the diagonal point q = 1 (the fixed point of q -> q^u), which depends on the pair
         only through the scaling ratio n/m (Toeplitz in log), i.e. Weil's archimedean term; the torsion points of C_n (n >= 2)
         carry no R*_+-action (the deck translation and the dilations generate the affine group, which does not descend to
         R/2piZ). Hence R0 = poles(Weil) + arch(Weil) - finite(Habiro), with finite(Habiro) the W2 s4 prime side with
         multiplicity r(m, k) = phi(m)/m on the pair (m, m k), k a prime power, and r = 0 otherwise.  R0 IS W2 s4's "Habiro"
         candidate; its reproduction is the control.
  R2   : the degree-weighted extension, POSITED (recorded as such from the start: no theorem or admissibility condition forces
         it; it is the Hadamard product M^Weil o R with R_mn = phi(gcd(m, n))/gcd(m, n), which agrees with Habiro on every pair
         carrying a finite term and extends the weight to the archimedean and pole parts "by the gcd rule"). Computed only to
         record the fate of that branch; it cannot pass KT-SQ1 item 4 whatever its sign.
  HONEST: the construction as a construction is defined only for zeta (the curves C_n and the lengths phi(min) log p are
         ring invariants of Z[q]); for chi5, DH, EP5, W, W_T the formal mode applies the multiplicity rule to the object's own
         -F'/F coefficients (W2 s4.1 'formal'), and for W/W_T (KT-SQ1 item 6, K3) the comb on squares c(p^{2k}) = 2 log p is
         the Euler-type input, with Arch, poles, Ker and Corr carried unweighted in R0 and gcd-weighted in R2.

## 1. Families (label sets S, smearing sigma, modulation gamma)

  F1  W2 s4.2: S = {1..12}, sigma = 0.04, gamma = 0.
  F2  W2 s4.2: S = 3-smooth numbers <= 72 (18 labels), sigma = 0.05, gamma = 0.
  F3  W2 s4.2: S = {1..24}, sigma = 0.025, gamma = 0.
  F4-F7  W2 s4.4 windows: S = {1..K}, sigma = 0.6/K, K in {6, 12, 24, 48}, gamma = 0.
  F8-F11 the lead's windows L in {0.3, 0.5, 0.75, 1.0}: S = {n : log n <= 2L} = {1}, {1,2}, {1..4}, {1..7}, sigma = 0.04, gamma = 0.
  F12 modulated DH window: S = {1..48}, sigma = 0.0125, gamma = 85.699 (DH's first off-line zero 0.8085 + 85.699i, wall1/C).
  F13 modulated EP5 window: S = {1..48}, sigma = 0.0125, gamma = 15.668 (EP5's first off-line zero 0.9330 + 15.668i, wall1/C).
Objects x families: zeta, chi5, DH, EP5 on F1-F13; W, W_0.5, W_0.8 on F1-F6 and F8-F11 (Corr integrals at K = 48 and on the
modulated families are out of this track's budget; pre-registered omission).

## 2. Certification

Arb (python-flint 0.9.0, [local venv]), ctx.prec = 128 bits; every integral by acb.integral with rel/abs tol
2^-80 and an explicit tail bound; the comb, poles and Ker in closed form (balls); lambda_min(M, G) both sides: with a float
Cholesky factor L0 of G, A = L0^{-1} M L0^{-H} and E = L0^{-1} G L0^{-H} - I in balls; eigenvalues of the Hermitian ball
matrix A by acb_mat.eig; lambda_min(M, G) in [lam/(1 + ||E||_F), lam/(1 - ||E||_F)] (ordered by sign), lam the smallest
certified eigenvalue ball of A. Reported as [lo, hi] with both endpoints rigorous. A cell whose [lo, hi] straddles 0 is
reported as UNDECIDED (not as pass or fail).
Control (float, [local engine dir] venv): w2_2_harness_witt.py re-run unchanged into habiro/control/out; the s4.2 numbers must
reproduce to the printed digits.

## 3. Predictions (what would falsify them)

P1 (control) The three s4.2 zeta/Habiro values reproduce (-0.2243, -1.26, -0.33 with inertias (11,0,1), (14,0,4), (22,0,2)),
   and the Arb cells for R0 on F1-F3 contain them (|float - ball centre| < 1e-6). Falsified by any mismatch.
P2 (R0 on zeta) lambda_min < 0 CERTIFIED on F1-F7 and on F11 (L = 1.0, S = {1..7}); on F8-F10 (L <= 0.75) R0 differs from
   WEIL at most on the pair (2, 4), and lambda_min > 0: those windows are uninformative (SCOUT s5 trap). Falsified if any of
   F1-F7 is certified positive; a positive F11 would not rescue the branch (the pairing is one object, item 4).
P3 (R2 on zeta) lambda_min < 0 on every family with >= 6 labels (the gcd weight lowers the diagonal entries (p, p) of a
   nearly singular PSD matrix: WEIL's lambda_min on F1 is 2.3e-4 of lambda_max). Even if falsified, R2 is posited and the
   branch is closed at item 4; a positive R2 would be the A2 situation (a weight chosen to fit R).
P4 (what the windows can see, WEIL) chi5 > 0 and W > 0 everywhere; EP5 < 0 on F1-F7, F13 (its off-line zero at height 15.67
   lies inside the Gaussian's frequency band 1/sigma >= 12.5); DH > 0 on sigma >= 0.04, DH < 0 on F7 and F12 (band 80 resp.
   centred at 85.7); W_0.5 < 0 on F1-F6 (zero 0.147 + 9.99i); W_0.8 < 0 on F1-F6 (zero -1.41 + 15.6i, outside the strip).
   A DH or EP5 cell that is positive under WEIL is uninformative for item 6 at that window and is marked so.
P5 (R0 on the fakes, formal mode) no prediction of sign: the formal rule also zeroes DH's and EP5's non-prime-power
   coefficients, which is a device, not the construction. The HONEST verdict is pre-registered: UNDEFINED on DH and EP5 at
   the Euler-product step (no local factors, no curves C_n, no lengths), UNDEFINED on W and W_T (no Euler product; the comb
   c(p^{2k}) = 2 log p is Euler data of zeta(2s), not of Z_{2,Q}, and Corr is a zero functional). Formal-mode W cells are
   expected positive (R0 leaves Corr, which carries W's positivity (S42), untouched); a formal-mode pass on W is NOT evidence
   for closure (iii), since the sign is inserted through Corr (KT1).
P6 (theory) MEMO s2 will show: (T1) the ONLY forced radial Green's function is Connes's term at q = 1 (theorem: Connes 1999
   / Meyer 2005 trace formula as transcribed in W2 s5.2), Toeplitz in log(n/m), blind to phi(n); (T2) PROVED, elementary: no
   R*_+-action on the torsion circle compatible with the Adams flow on the universal cover (affine group), so the phi(n)
   torsion points of C_n have no radial position; (T3) every degree-consistent radial Green's function is a choice of
   smooth corrections to Green's functions (Gillet-Soule freedom), i.e. posited, and by GATE_ESC1 A2 one that matches R
   exists iff RH. Falsified by: a named admissibility condition or theorem on the scaling site that assigns the torsion
   points radial positions; if found, it is written down and computed instead of R2.

## 4. What counts as success (binding)

The repair succeeds only if a FORCED Green's function (named theorem or admissibility condition, item 4 K1) gives, CERTIFIED,
lambda_min(zeta) > 0 on EVERY family F1-F13 (one object, not window by window), lambda_min(DH) < 0 and lambda_min(EP5) < 0 on
every family where WEIL fails them (or the construction is UNDEFINED there with the step named), W not failed by any step other
than inserted zero data, W_T failed. Anything short of that: verdict NO on KT-SQ1 items 4, 6, 7 for this branch, with the
reproduced negative certified. Early stop (b) of KT-SQ1 applies to R2 (posited) from the start.

## 5. Budget

<= 12 CPU-h, <= 4 workers, BLAS pinned; W/W_T Corr integrals are the only expensive part and are scoped above.

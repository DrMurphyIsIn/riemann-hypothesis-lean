# SQ-1 / habiro: the archimedean repair of the cyclotomic (Habiro) configuration (2026-11-05)

Track habiro of round SQ-1 (RULES.md 22f84669; PLAN.md v2.1 29e839d7; KT-SQ1 v2.1 in force). PREREG.md 9f3524b8 (unchanged),
PREREG_AMEND.md (A1 R2's precise form, A2 W_T computed-only, A3 comb remainders), both written before the runs.
conjecture1_proved = False. Nothing here is progress on RH. bb review: sq1/REVIEW_SQ1_HABIRO.md ed45758e (NO on item 4
confirmed; H1 checked by hand; 12 cells and the witness reproduced); fixes Q1, E1, E2, R2-closure applied in this version
(pre-edit copy MEMO_pre_bb.md d33ec2c8).

## 0. Summary and verdict (8 lines)

1. Control reproduced: W2 s4 re-run bit-for-bit (habiro/control/out/w2_2_harness_witt.txt, md5 8a3de532 = W2's), and the
   three s4.2 zeta/Habiro values are now CERTIFIED (Arb, both sides): see s4.
2. The radial (R*_+, Connes) completion has exactly one forced Green's function at infinity: Weil's Gamma_R-term, the local
   trace of the scaling flow at its unique fixed point q = 1 (Theorem H1 + Corollary H2, s2). It is Toeplitz in log(n/m) and
   blind to deg C_n = phi(n), because the torsion circle carries no R*_+-action (H1, PROVED, elementary).
3. Hence the radial repair IS W2 s4's Habiro candidate (R0). It fails on zeta on 7 of the 12 distinct families (F1-F5, F7,
   F13; F6 = F3), CERTIFIED, and passes F8-F12 (F11 +0.0487, F12 +0.0946); one object must pass every window (s4).
4. Every degree-consistent radial Green's function is a choice of smooth corrections (Gillet-Soule freedom) with no
   admissibility condition selecting it; by GATE_ESC1 A2 one matching R exists iff RH: posited (KT1). The simplest one (R2) was
   computed to record its fate: it fails zeta too (CERTIFIED, s4). That branch closes at KT-SQ1 item 4 (K1: a fitted
   archimedean part), not by early stop (b), which means "= R by definition".
5. Calibration (s4): under Weil itself this grid of windows resolves only EP5 on F2 (DH needs L >= 2; chi5, W pass everywhere);
   under R0 in formal mode EP5/F2 PASSES, because the formal rule deletes the non-prime-power coefficients (a device, P5); the
   HONEST verdict is UNDEFINED on DH, EP5, W, W_T at the Euler-product step (K3 pre-registered). Telp's kernel-checked
   witness v has v^T M v = -1.094e7 on R0 (= telp's value) and -1.255e7 on R2: no proposed Gram passes the first gate (s2.6).
   The radial completion raises the numerical rank from 2 to full on every window (lead's question, s2.6); the sign is lost.
6. Verdict against KT-SQ1 items 2-7 (s5): 2 PASS, 3 PASS (W2), 4 FAIL (forced archimedean part gives a negative Gram;
   any other is posited), 5 not reached, 6 vacuous/uninformative, 7 n/a (no sign to collapse). Gate: NO.

## 1. Control: W2 s4 reproduced

`control/scripts/` = copy of twoleg/W2/scripts (md5s in s6), run unchanged with [local engine dir]/venv (its original venv) into
`control/out/`: the output file is byte-identical to twoleg/W2/out/w2_2_harness_witt.txt (md5 8a3de532cac2b71e778bf04c4488fe44
both). The s4.2 numbers: zeta, Habiro rule: F1 (N1-12, s = .04) lam_min -2.243e-01 (11,0,1); F2 (3-smooth <= 72, s = .05)
-1.258e+00 (14,0,4); F3 (N1-24, s = .025) -3.341e-01 (22,0,2); Weil closure to 2000 zeros 3.0e-15 / 7.0e-15 / 8.8e-15.
`control/dump_grams.py` saves W2's float Grams (Weil and Habiro rules, G) for the entry-wise comparison with the Arb engine
(s3.5): max entry difference 2.1e-16 on F1 (and F2, F3: s4), i.e. the Arb engine computes W2's object.

## 2. The radial completion and its Green's function

### 2.1 Setting (CITED-RECORD W2 s1, s5)
Surface A^1_Z = Spec Z[q]; curves C_n = V(Phi_n) = Spec Z[zeta_n]; finite pairing C_a . C_{a p^k} = phi(a) log p, C_1 . C_n =
Lambda(n), 0 otherwise (W2 s2.1, PROVED there). Archimedean fibre X_inf = A^1(C) with coordinate q; C_n(C) = primitive n-th
roots of unity on the torsion circle |q| = 1. Standard Arakelov completion: Green's functions on P^1(C) admissible for the
Fubini-Study form; the archimedean part of C_a . C_b is -sum_{z in C_b(C)} log|Phi_a(z)| + metric constants, which cancels the
finite part exactly (product formula; W2 s5.1, PROVED + COMPUTED 1e-13): the Gram on all C_n has rank <= 2 (the pole plane).
Weil's archimedean term lives instead on the radial direction R*_+ of G_m(C), where the Adams flow psi_u: q -> q^u acts
(W2 s5.2, s6): "replace the archimedean completion by the radial one" is the task.

### 2.2 Theorem H1 (the torsion circle has no radial structure; PROVED, elementary)
Let U = C be the universal cover of C^x via h -> q = e^h, deck group Gamma = 2 pi i Z. The Adams flow lifts to the dilations
delta_u: h -> u h, u in R*_+ (for u in Z this is the unique lift of psi_u fixing h = 0). Then:
(a) delta_u descends to C^x iff u in Z: delta_u tau_k delta_u^{-1} = tau_{uk} (tau_k = translation by 2 pi i k), so delta_u
    normalises Gamma iff u Gamma = Gamma iff u in Z.
(b) The lifted torsion is 2 pi i Q subset iR. For u irrational, delta_u(2 pi i Q) meets 2 pi i Q only in {0}. So the only
    subset of the torsion invariant under the whole flow is {0} = the lift of q = 1 = C_1 cap X_inf, and the flow has
    exactly one fixed point on U, namely h = 0 (delta_u h = h iff h = 0 for u != 1).
(c) For integer u = 1 + k n the descended map psi_u fixes mu_n pointwise, with derivative u at each fixed point
    (d/dq q^u = u q^{u-1} = u on mu_n): the cyclotomic points are fixed points of the integer-time maps, each with the
    same local index 1/|1-u| as q = 1, and they are not a flow-invariant locus.
Consequently a radial (R*_+-equivariant) completion of the configuration assigns to every C_n one archimedean datum, the
scaling by n (the time n of the flow applied to the diagonal point), the same for all phi(n) conjugates; the degree phi(n)
is invisible to the radial fibre. Proof: (a)-(c) are the displayed identities. QED.

### 2.3 Corollary H2 (the forced Green's function; the identification of the trace term is CITED-RECORD)
In Connes's adele-class picture the archimedean pairing of two scaling classes is the local trace of their composite at its
fixed point, with index 1/|1-u|_v (record: W2 s5.2, where the Habiro completion along Delta base-changed to the adeles gives
exactly these local terms, "design (i)"; the transcription of the archimedean local term into the psi-integral form used
by the harness is derived in ww1/W1/out/wobjects.py lines 9-18, CITED-RECORD). With e_n = the scaling by n, the composite of
e_m and e_n is the scaling by n/m, so the archimedean pairing depends on (m, n) only through log(n/m): it is the Weil
Gamma_R-term of the cross-correlation F_mn,
   g_inf(e_m, e_n) = -log(pi) F_mn(0) + (1/2pi) int hhat_mn(r) Re psi(1/4 + i r/2) dr
                   = (log(1/pi) - gamma_E) F_mn(0) + int_0^oo [2 F_mn(0) - e^{3t/2} (F_mn(t) + F_mn(-t))] / (e^{2t} - 1) dt,
with poles Phi_mn(0) + Phi_mn(1) attached to the two fibre classes (Z5 Theorem M's hyperbolic plane). Equivariance alone
(H1: one fixed point, one invariant datum per curve) forces only the TOEPLITZ FORM g_inf(e_m, e_n) = k(log(n/m)) for some
kernel k; the KERNEL is fixed by the CITED-RECORD trace formula (W2 s5.2, wobjects.py), which is what is used here. Every
other Toeplitz kernel, in particular a conductor shift k -> k + c delta (c F_mn(0), which moves lambda_min by exactly c and
passes every family for c > 1.26), is a K1 parameter fitted to R (bb Q1): item 4. Grafting the trace-formula kernel onto the
finite Habiro pairing gives
   R0 = poles + g_inf - finite_Habiro,   finite_Habiro(e_m, e_{mk}) = (phi(m)/m) Lambda(k) k^{-1/2}  (k a prime power),
which is W2 s4.1's "Habiro" candidate, line for line. So the radial repair is the control, and it fails on 7 of 12 distinct
families (s4, CERTIFIED).

### 2.4 Observation H3 (why no trace-type archimedean term can carry phi)
Every Lefschetz/trace term is a function of the composite correspondence, hence Toeplitz in log(n/m) on the label span.
The finite Habiro pairing is not: C_m . C_{m p^k} = phi(m) log p counts the WHOLE curve C_m mod p (Phi_{m p^k} is a power of
Phi_m in F_p[q], so C_m lies in the intersection), a global degree, not a local index. The mismatch is structural: the
finite side is a surface intersection on a ruled surface, the archimedean side a trace on a flow with one fixed point.
(Weil's own multiplicity m = sum_{d | m} phi(d) is the full torsion mu_m = psi_m^* Delta, whose pairwise intersections on
A^1_Z are infinite (shared components); W2 s3 "no exact match".)

### 2.5 The non-forced alternatives (each posited; recorded and stopped, KT1 / GATE_ESC1 A2)
(i) Torsion-circle Arakelov Green's functions: forced by admissibility (Arakelov), but they are the product-formula mirror of
    the finite part: rank <= 2, world-independent (W2 s5; the harness entry "Arakelov q-surface FS" passes every world,
    i.e. is not a test). Not a repair.
(ii) "Wick rotation" of the torsion angle to a scaling, theta = 2 pi a/n -> u = e^{theta} or u = a/n, giving C_n phi(n) radial
    points and a pairing sum_{a, b} g_inf(log(b n/(a m)))-type: needs a lift of (Z/n)^x to R*_+; by H1(a) no lift is
    flow-compatible, and the choice of representatives a in (0, n) is not canonical (changing a -> a + n changes the ratio).
    Posited; not computed.
(iii) Degree-weighted radial term, R2 := R0 + (phi(gcd(m,n))/gcd(m,n) - 1) o (poles + g_inf) (PREREG_AMEND A1): agrees with
    the finite Habiro weights on every pair that carries a finite term and extends them to the archimedean and pole parts by
    the gcd rule. Nothing forces it. In Gillet-Soule generality the archimedean part of D1^ . D2^ is g_2(D_1(C)) + int g_1 w_2
    for ANY smooth Green's currents, so any Hermitian Gram of the right signature is realisable by a choice of currents, and
    a choice realising R exists iff nu_-(R) = 1 iff RH (GATE_ESC1 Theorem A2, CITED-RECORD). Computed only to record its fate:
    it fails zeta (s4). It closes at item 4 (K1), not by early stop (b).
(iv) A "radial fibre with phi(n) copies of the point u = n" (each conjugate contributing g_inf(log n/m)) is the diagonal
    congruence D g_inf D with D = diag(phi(n)/sqrt(n)) on the archimedean part only; it is not forced (same objection as
    (ii)) and its finite part would be phi(m) phi(mk)/(m sqrt k), not Habiro's. Not computed.
### 2.6 The lead's sharper question: does the radial completion RAISE the numerical rank (growth Lemma W; W2 s5.1)?
Yes, and that is exactly the problem. The torsion-circle (admissible) completion has numerical rank 2 on every label span
because its archimedean part is the product-formula mirror of the finite part (W2 s5.1). The radial completion replaces the
mirror by Weil's Gamma_R-term, which cancels nothing: R0 = poles + g_inf - finite_Habiro has FULL rank on every window
(inertia (11,0,1), (14,0,4), (22,0,2) on F1-F3; s4 for the rest), i.e. the rank the window dimension allows, in line with
growth's Lemma W (R has infinite rank on every window; a level pairing can only be a finite-rank approximation of -R). So
the dilation law C_a . C_{a p^k} = phi(a) log p is kept, the archimedean part is forced (H2), the rank is raised from 2 to
full, and the price is the sign: the forced archimedean term is Toeplitz and the finite part is not (H3), and the
difference is indefinite on zeta on 7 of 12 distinct families. Rank is not the obstruction for Habiro either; the sign is.
The two forced completions bracket the configuration: admissible (rank 2, no sign content) and radial (full rank, wrong
sign); anything between them is a choice of currents (2.5(iii)).

Telp's gate (sq1/telp/MEMO.md 77fb2a69; t3_instance.json): the kernel-checked witness v = (-8303, -10000, -6436, -5717,
-2966, -1685, 1353, 6590, 9025, 9793, 7276, 6793) for F1/zeta has, in Arb (out/telp_witness.json; telp's Mint = round(1e12 R0),
max deviation 0.48 in the last integer place),
   v^T M v:  WEIL +3079985.11985 (+- 4e-6);  R0 -10940108.0588 (+- 3.4e-5) (= telp's -10940108.0590, kernel-checked);
             R2 -12553906.0736 (+- 2.3e-5).
No repaired Gram proposed here passes the first gate.

Search for an admissibility condition on the scaling site (PREREG P6 falsifier): Connes-Consani's scaling site has the periodic
orbits C_p = R*_+/p^Z as its curves (record Z5 B1, closed in ESC-1) and no roots of unity; the arithmetic site's points over
R^max_+ are the adele classes Q^x \ A_Q / Z^x^, in which every 2 pi a/n is identified with 2 pi: the torsion collapses to one
point, consistent with H1. No condition found; none claimed.

## 3. Formulas, bounds and validation (for bb)

### 3.1 Pieces (PREREG s0; scripts/arbgram.py header)
F0_mn(x) = sigma sqrt(pi) exp(-(x - D)^2/4 sigma^2), D = log(m/n); modulated F = e^{-i gamma x} F0; Phi_mn(s) = 2 pi sigma^2
exp((s-1/2-i gamma) D + sigma^2 (s-1/2-i gamma)^2); metric G = F0(0). M = r [Phi(0)+Phi(1)] + 2 log Q F0(0) + sigma^2 int
e^{-sigma^2 u^2} e^{i u D} K(gamma+u) du - comb [+ Ker + Corr], K(r) = sum_j lam_j [psi(a_j + i lam_j r) + psi(a_j - i lam_j r)].
Objects: zeta (1/2, 0; 2 log Q = -log pi; r = 1); chi5 (1/2, 0; log 5 - log pi; 0); DH (1/2, 1/2; log 5 - log pi; 0; c(n) by the
Dirichlet-inverse sieve of a(n) = (0, 1, kappa, -kappa, -1) mod 5 in balls); EP5 (1, 0; log 20 - 2 log 2pi; 1; a(n) = r_Q(n)/2
exact, Q = m^2 + 5 n^2); W (1, 0; -2 log pi; 1; comb 2 Lambda(n) at k = n^2; Ker; Corr); W_T (2 log Q + 2 log T; Corr_T).

### 3.2 Weng's explicit formula (PROVED here from the FE and L-S (41); W2/record conventions)
Z = A(s)(1 + eps(s)), A = zeta*(2s)/(s-1), eps = A(1-s)/A(s) = -((s-1)/s) zeta*(2s-1)/zeta*(2s). Z(1-s) = Z(s); simple poles at
0, 1 only (residue (pi/3 - 1)/2 at 1; checked), zeros on Re s = 1/2 (L-S Thm 1). For c > 1 the rectangle 1-c < Re s < c
contains all zeros and both poles; (1/2 pi i) oint (Z'/Z) Phi = sum_rho Phi(rho) - Phi(0) - Phi(1), and the two vertical sides
combine with Z'/Z(1-s) = -Z'/Z(s) to (1/2 pi i) int_{(c)} (Z'/Z)(s) [Phi(s) + Phi(1-s)] ds. With Z'/Z = A'/A + kappa,
kappa = eps'/(1+eps), and A'/A = -log pi + psi(s) + 2 zeta'/zeta(2s) - 1/(s-1):
  psi - log pi: shift to Re s = 1/2 (no poles crossed): -2 log pi F(0) + (1/2pi) int hhat(r) 2 Re psi(1/2 + i r) dr;
  2 zeta'/zeta(2s) = -sum 2 Lambda(n) n^{-2s}, absolutely convergent on Re s = c: (1/2 pi i) int_{(c)} n^{-2s} Phi(s) ds =
    n^{-1} F(2 log n), likewise F(-2 log n) for Phi(1-s): the comb -sum_n 2 Lambda(n) n^{-1} [F(2 log n) + F(-2 log n)];
  -1/(s-1): (1/2 pi i) int_{(c)} e^{(s-1)u}/(s-1) ds = 1_{u>0} (c > 1), so Ker = -int_0^oo [F(u) + F(-u)] e^{u/2} du
    = -(sigma sqrt pi)^2 sum_{+-} e^{beta D_+- + sigma^2 beta^2} erfc(-(D_+- + 2 sigma^2 beta)/(2 sigma)), beta = 1/2 -+ i gamma;
  Corr = (1/2 pi i) int_{(c)} kappa Psi ds, Psi = Phi(s) + Phi(1-s). On Re s > 1/2, |eps| < 1 (L-S eq. (41), the dominance
    |xi(2s)/xi(2s-1)| > 1; eps = -xi(2s-1)/xi(2s) exactly, formula_check.md), so log(1+eps) is holomorphic there and Psi is
    entire with Gaussian decay: the contour may be moved to Re s = 8 and Corr = -(1/2pi) int log(1+eps(8+it)) Psi'(8+it) dt
    (integration by parts; boundary terms vanish), Psi'(s) = Phi(s)(D + 2 sigma^2 (s - 1/2)) - Phi(1-s)(D + 2 sigma^2 (1/2 - s)).
Independent check (mpmath, dps 25, direct kappa form on Re s = 5/4, D = 0, sigma = .04): poles 0.0201142371, arch 0.1549159029,
comb 4e-132, Ker -0.0102840531, Corr 0.0027026526; total 0.16744873941472 vs the 200-zero side 0.16744873941667 (2e-12, the
200-zero truncation). The Arb pieces agree with these to all printed digits (s3.5).

### 3.3 Bounds used for the tails (PROVED here, elementary)
(B1) For Re z = a > 0: |psi(z)| <= log(|z| + 1/a) + pi/2 + 1/(2a) + 1/(12 a^2). Proof: psi(z) = log z - 1/(2z) - int_0^oo
     phi(t) e^{-zt} dt with phi(t) = (1/2) coth(t/2) - 1/t, and 0 <= coth x - 1/x <= x/3 (x > 0; partial fractions
     coth x - 1/x = sum_k 2x/(x^2 + k^2 pi^2) <= 2x sum 1/(k pi)^2 = x/3), so 0 <= phi <= t/12 and the integral is
     <= 1/(12 a^2); |log z| <= |log|z|| + pi/2 and |log|z|| <= log(|z| + 1/a).
(B2) Archimedean tail: for |u| >= R, |K(gamma + u)| <= A0 + A1 |u|/R (log(a + lam(|gamma| + |u|) + 1/a) <= log(a + lam(|gamma| + R)
     + 1/a) + |u|/R by log y <= y - 1), A0 = sum 2 lam_j [log(a_j + lam_j(|gamma| + R) + 1/a_j) + pi/2 + 1/(2a_j) + 1/(12 a_j^2)],
     A1 = sum 2 lam_j; tail <= (A0 + A1) e^{-sigma^2 R^2}/R using int_R^oo e^{-s^2 u^2} du <= e^{-s^2 R^2}/(2 s^2 R) and
     int_R^oo u e^{-s^2 u^2} du = e^{-s^2 R^2}/(2 s^2). sigma^2 R^2 = 70.
(B3) |eps(c + it)| <= E(c) := (1 + 1/c) sqrt(pi) Gamma(c - 1/2)/Gamma(c) zeta(2c-1) zeta(2c) for Re s = c > 1: |(s-1)/s| <= 1 + 1/c;
     |Gamma(s-1/2)/Gamma(s)| = |B(s-1/2, 1/2)|/sqrt(pi) <= B(c-1/2, 1/2)/sqrt(pi) (Beta integral, |x^{s-3/2}| = x^{c-3/2});
     |zeta(2s-1)| <= zeta(2c-1), 1/|zeta(2s)| = |sum mu(n) n^{-2s}| <= zeta(2c). E(8) = 0.7404 (Arb). Then
     |log(1 + eps)| <= -log(1 - E).
(B4) Corr tail (c = 8, gamma = 0): |Psi'(c+it)| <= amp (|D| + 2 sigma^2 (c - 1/2 + |t|)) e^{-sigma^2 t^2}, amp = 4 pi sigma^2
     e^{(c-1/2)|D| + sigma^2 (c-1/2)^2}; tail <= (-log(1-E)) amp e^{-sigma^2 R'^2} [(|D| + 2 sigma^2 (c-1/2))/(2 sigma^2 R') + 1]/pi.
     sigma^2 R'^2 = 90.
(B5) Comb remainders (PREREG_AMEND A3): for k > N0 = e^{|D| + 24 sigma}, e^{-(log k - |D|)^2/4 sigma^2} <= e^{6|D|/sigma} k^{-6/sigma}
     and |c(k)| <= C0 k^ex log k <= C0 k^{ex+1}; sum_{k > N0} k^{-a} <= N0^{1-a}/(a-1), a = 6/sigma - ex - 1/2. Growth bounds:
     zeta, chi5: |c| <= log n; DH: the Dirichlet inverse b of a with a(1) = 1, |a| <= 1 satisfies |b(n)| <= H(n) (ordered
     factorisations, b(n) = -sum_{d|n, d>1} a(d) b(n/d)) and H(n) <= n^2 (induction: sum_{d|n, d>1} (n/d)^2 <= n^2 (zeta(2) - 1)),
     so |c(n)| <= log n sum_{d|n} |b(d)| <= zeta(2) n^2 log n <= 1.65 n^2 log n; EP5: |a(n)/a(1)| = r_Q(n)/2 <= 2n gives
     |b(n)| <= n^4 (2 zeta(3) n^4 sum... <= 0.41 n^4) and |c(n)| <= 2 zeta(3) n^4 log n <= 2.5 n^4 log n; W: |c| <= 2 log n.
(B6) lambda_min(M, G): float Cholesky L0 of G, C = L0^{-1} exact as balls, A = C M C^T, E = C G C^T - I, e = ||E||_F (ball upper
     bound); eigenvalue enclosures of the Hermitian ball matrix A by acb_mat.eig (Rump); with a = lambda_min(A) in [a_lo, a_hi]:
     lambda_min(M, G) in [a_lo/(1-e), a_hi/(1+e)] if a_hi < 0, [a_lo/(1+e), a_hi/(1-e)] if a_lo > 0, else [a_lo/(1-e), a_hi/(1-e)]
     (x^H (I+E) x in [(1-e), (1+e)] ||x||^2). e ~ 1e-15 in every cell.

### 3.4 Precision
ctx.prec 128 (200 for Corr); acb.integral rel 2^-70, abs 2^-100 (Corr: the integrator reports the achieved radius);
entry radii ~1e-23 (arch/comb), ~1e-20 (W, Corr-limited); lambda_min enclosure widths reported per cell (s4).

### 3.5 Validation (float level; out/checks.txt)
(a) Arb Weil and R0 Grams for zeta on F1-F3 vs W2's float Grams: max entry difference <= 2.2e-16 (and G to 1.1e-16).
(b) Zero-side closure ||M^Weil - sum_rho Phi(rho)||/||M^Weil||: zeta (2000 zeros) 1.5e-15 on F1; DH (2029 zeros to T = 2000
    incl. off-line and mirrors) 1.5e-15; EP5 (3987 zeros) 1.9e-13; W (200 zeros to 198.5, COMPUTED list) 2.1e-16 on F9;
    full table in out/checks.txt.

## 4. Results (CERTIFIED unless marked)

Each cell: midpoint of the certified enclosure of lambda_min(M, G), its width w (hi - lo), the inertia (+,0,-) from the eigenvalue enclosures, and the verdict (FAIL: hi < 0; PASS: lo > 0; UNDEC: straddles 0). Families: PREREG s1 (F6 = F3). Objects enter in FORMAL mode except zeta (s5). W_T cells are COMPUTED (PREREG_AMEND A2).

**zeta**

| family (labels, sigma, gamma) | WEIL | R0 (radial-forced = W2 Habiro) | R2 (posited) |
|---|---|---|---|
| F1 W2 s4.2 N1-12 (K=12, s=0.04, g=0) | +2.2763e-04 (w 2e-19) 12,0,0 PASS | -2.2427e-01 (w 2e-16) 11,0,1 FAIL | -2.7728e-01 (w 2e-16) 8,0,4 FAIL |
| F2 W2 s4.2 3-smooth<=72 (K=18, s=0.05, g=0) | +9.6603e-05 (w 1e-19) 18,0,0 PASS | -1.2582e+00 (w 2e-15) 14,0,4 FAIL | -5.2859e-01 (w 7e-16) 10,0,8 FAIL |
| F3 W2 s4.2 N1-24 (= s4.4 K=24) (K=24, s=0.025, g=0) | +3.0643e-05 (w 8e-20) 24,0,0 PASS | -3.3409e-01 (w 6e-16) 22,0,2 FAIL | -4.7282e-01 (w 9e-16) 18,0,6 FAIL |
| F4 W2 s4.4 K=6 (K=6, s=0.1, g=0) | +3.8665e-06 (w 2e-20) 6,0,0 PASS | -2.9894e-01 (w 3e-16) 4,0,2 FAIL | -2.4724e-01 (w 2e-16) 3,0,3 FAIL |
| F5 W2 s4.4 K=12 (K=12, s=0.05, g=0) | +2.4476e-05 (w 5e-20) 12,0,0 PASS | -3.1666e-01 (w 5e-16) 10,0,2 FAIL | -3.3636e-01 (w 5e-16) 7,0,5 FAIL |
| F7 W2 s4.4 K=48 (K=48, s=0.0125, g=0) | +3.4785e-05 (w 1e-19) 48,0,0 PASS | -3.3915e-01 (w 8e-16) 47,0,1 FAIL | -6.0657e-01 (w 1e-15) 41,0,7 FAIL |
| F8 L=0.3 (K=1, s=0.04, g=0) | +6.4765e-01 (w 1e-16) 1,0,0 PASS | +6.4765e-01 (w 1e-16) 1,0,0 PASS | +6.4765e-01 (w 1e-16) 1,0,0 PASS |
| F9 L=0.5 (K=2, s=0.04, g=0) | +3.2406e-01 (w 6e-17) 2,0,0 PASS | +3.2406e-01 (w 6e-17) 2,0,0 PASS | +1.2390e-01 (w 1e-17) 2,0,0 PASS |
| F10 L=0.75 (K=4, s=0.04, g=0) | +8.8739e-02 (w 1e-17) 4,0,0 PASS | +1.5545e-01 (w 6e-17) 4,0,0 PASS | -2.8387e-02 (w 7e-18) 3,0,1 FAIL |
| F11 L=1.0 (K=7, s=0.04, g=0) | +9.5680e-03 (w 5e-18) 7,0,0 PASS | +4.8658e-02 (w 2e-17) 7,0,0 PASS | -5.3923e-02 (w 2e-17) 6,0,1 FAIL |
| F12 modulated DH (K=48, s=0.0125, g=85.6993) | +6.5694e-04 (w 3e-18) 48,0,0 PASS | +9.4604e-02 (w 2e-16) 48,0,0 PASS | -2.6859e+00 (w 7e-15) 41,0,7 FAIL |
| F13 modulated EP5 (K=48, s=0.0125, g=15.6682) | +4.7253e-05 (w 2e-19) 48,0,0 PASS | -3.2019e-01 (w 7e-16) 47,0,1 FAIL | -5.9857e-01 (w 1e-15) 41,0,7 FAIL |

**chi5**

| family (labels, sigma, gamma) | WEIL | R0 (radial-forced = W2 Habiro) | R2 (posited) |
|---|---|---|---|
| F1 W2 s4.2 N1-12 (K=12, s=0.04, g=0) | +2.4207e-01 (w 2e-16) 12,0,0 PASS | +1.7157e-01 (w 2e-16) 12,0,0 PASS | -2.7591e-01 (w 2e-16) 11,0,1 FAIL |
| F2 W2 s4.2 3-smooth<=72 (K=18, s=0.05, g=0) | +4.6506e-02 (w 6e-17) 18,0,0 PASS | +3.8539e-02 (w 5e-17) 18,0,0 PASS | -1.3094e-01 (w 2e-16) 15,0,3 FAIL |
| F3 W2 s4.2 N1-24 (= s4.4 K=24) (K=24, s=0.025, g=0) | +1.3709e-01 (w 2e-16) 24,0,0 PASS | +2.9974e-02 (w 6e-17) 24,0,0 PASS | -4.1516e-01 (w 8e-16) 22,0,2 FAIL |
| F4 W2 s4.4 K=6 (K=6, s=0.1, g=0) | +4.8766e-02 (w 5e-17) 6,0,0 PASS | -7.1963e-02 (w 8e-17) 5,0,1 FAIL | -2.6242e-01 (w 3e-16) 4,0,2 FAIL |
| F5 W2 s4.4 K=12 (K=12, s=0.05, g=0) | +1.0362e-01 (w 2e-16) 12,0,0 PASS | -2.7766e-02 (w 5e-17) 11,0,1 FAIL | -3.3431e-01 (w 5e-16) 10,0,2 FAIL |
| F7 W2 s4.4 K=48 (K=48, s=0.0125, g=0) | +1.6038e-01 (w 4e-16) 48,0,0 PASS | +7.3479e-02 (w 2e-16) 48,0,0 PASS | -9.3887e-01 (w 2e-15) 45,0,3 FAIL |
| F8 L=0.3 (K=1, s=0.04, g=0) | +1.9734e+00 (w 2e-16) 1,0,0 PASS | +1.9734e+00 (w 2e-16) 1,0,0 PASS | +1.9734e+00 (w 2e-16) 1,0,0 PASS |
| F9 L=0.5 (K=2, s=0.04, g=0) | +1.6176e+00 (w 2e-16) 2,0,0 PASS | +1.6176e+00 (w 2e-16) 2,0,0 PASS | +8.7180e-01 (w 1e-16) 2,0,0 PASS |
| F10 L=0.75 (K=4, s=0.04, g=0) | +1.0998e+00 (w 4e-16) 4,0,0 PASS | +1.1777e+00 (w 2e-16) 4,0,0 PASS | +5.4352e-01 (w 2e-16) 4,0,0 PASS |
| F11 L=1.0 (K=7, s=0.04, g=0) | +7.5995e-01 (w 4e-16) 7,0,0 PASS | +8.1469e-01 (w 4e-16) 7,0,0 PASS | +8.9669e-02 (w 4e-17) 7,0,0 PASS |
| F12 modulated DH (K=48, s=0.0125, g=85.6993) | +8.4097e-01 (w 2e-15) 48,0,0 PASS | +1.0085e+00 (w 2e-15) 48,0,0 PASS | -4.2340e+00 (w 1e-14) 43,0,5 FAIL |
| F13 modulated EP5 (K=48, s=0.0125, g=15.6682) | +1.8324e-01 (w 4e-16) 48,0,0 PASS | +1.0587e-01 (w 3e-16) 48,0,0 PASS | -1.4601e+00 (w 4e-15) 45,0,3 FAIL |

**DH**

| family (labels, sigma, gamma) | WEIL | R0 (radial-forced = W2 Habiro) | R2 (posited) |
|---|---|---|---|
| F1 W2 s4.2 N1-12 (K=12, s=0.04, g=0) | +4.0064e-01 (w 3e-16) 12,0,0 PASS | +4.4567e-01 (w 4e-16) 12,0,0 PASS | -1.4360e-01 (w 1e-16) 11,0,1 FAIL |
| F2 W2 s4.2 3-smooth<=72 (K=18, s=0.05, g=0) | +5.2076e-02 (w 6e-17) 18,0,0 PASS | +3.5780e-02 (w 5e-17) 18,0,0 PASS | -6.4827e-01 (w 9e-16) 15,0,3 FAIL |
| F3 W2 s4.2 N1-24 (= s4.4 K=24) (K=24, s=0.025, g=0) | +2.6512e-01 (w 5e-16) 24,0,0 PASS | +3.1518e-01 (w 6e-16) 24,0,0 PASS | -2.5701e-01 (w 5e-16) 23,0,1 FAIL |
| F4 W2 s4.4 K=6 (K=6, s=0.1, g=0) | +1.6114e-01 (w 2e-16) 6,0,0 PASS | +4.3929e-02 (w 4e-17) 6,0,0 PASS | -2.2107e-01 (w 2e-16) 5,0,1 FAIL |
| F5 W2 s4.4 K=12 (K=12, s=0.05, g=0) | +2.1214e-01 (w 4e-16) 12,0,0 PASS | +2.3421e-01 (w 4e-16) 12,0,0 PASS | -2.1955e-01 (w 3e-16) 11,0,1 FAIL |
| F7 W2 s4.4 K=48 (K=48, s=0.0125, g=0) | +3.1845e-01 (w 8e-16) 48,0,0 PASS | +3.4930e-01 (w 8e-16) 48,0,0 PASS | -9.8202e-01 (w 2e-15) 46,0,2 FAIL |
| F8 L=0.3 (K=1, s=0.04, g=0) | +2.0442e+00 (w 4e-16) 1,0,0 PASS | +2.0442e+00 (w 4e-16) 1,0,0 PASS | +2.0442e+00 (w 4e-16) 1,0,0 PASS |
| F9 L=0.5 (K=2, s=0.04, g=0) | +1.8375e+00 (w 2e-16) 2,0,0 PASS | +1.8375e+00 (w 2e-16) 2,0,0 PASS | +9.8188e-01 (w 2e-16) 2,0,0 PASS |
| F10 L=0.75 (K=4, s=0.04, g=0) | +1.2516e+00 (w 4e-16) 4,0,0 PASS | +1.2549e+00 (w 2e-16) 4,0,0 PASS | +5.7093e-01 (w 1e-16) 4,0,0 PASS |
| F11 L=1.0 (K=7, s=0.04, g=0) | +8.6012e-01 (w 4e-16) 7,0,0 PASS | +1.0615e+00 (w 4e-16) 7,0,0 PASS | +2.4086e-01 (w 1e-16) 7,0,0 PASS |
| F12 modulated DH (K=48, s=0.0125, g=85.6993) | +1.1190e+00 (w 3e-15) 48,0,0 PASS | +1.2191e+00 (w 3e-15) 48,0,0 PASS | -4.2308e+00 (w 1e-14) 43,0,5 FAIL |
| F13 modulated EP5 (K=48, s=0.0125, g=15.6682) | +3.5033e-01 (w 8e-16) 48,0,0 PASS | +3.8232e-01 (w 9e-16) 48,0,0 PASS | -1.4804e+00 (w 4e-15) 46,0,2 FAIL |

**EP5**

| family (labels, sigma, gamma) | WEIL | R0 (radial-forced = W2 Habiro) | R2 (posited) |
|---|---|---|---|
| F1 W2 s4.2 N1-12 (K=12, s=0.04, g=0) | +1.5015e+00 (w 1e-15) 12,0,0 PASS | +1.8864e+00 (w 2e-15) 12,0,0 PASS | +7.3592e-01 (w 7e-16) 12,0,0 PASS |
| F2 W2 s4.2 3-smooth<=72 (K=18, s=0.05, g=0) | -9.6993e-02 (w 1e-16) 16,0,2 FAIL | +2.6094e-01 (w 3e-16) 18,0,0 PASS | -4.9441e-01 (w 7e-16) 17,0,1 FAIL |
| F3 W2 s4.2 N1-24 (= s4.4 K=24) (K=24, s=0.025, g=0) | +1.0858e+00 (w 2e-15) 24,0,0 PASS | +1.4480e+00 (w 3e-15) 24,0,0 PASS | +2.1039e-01 (w 4e-16) 24,0,0 PASS |
| F4 W2 s4.4 K=6 (K=6, s=0.1, g=0) | +1.0311e+00 (w 9e-16) 6,0,0 PASS | +1.7152e+00 (w 2e-15) 6,0,0 PASS | +6.7935e-01 (w 7e-16) 6,0,0 PASS |
| F5 W2 s4.4 K=12 (K=12, s=0.05, g=0) | +1.1929e+00 (w 2e-15) 12,0,0 PASS | +1.6802e+00 (w 3e-15) 12,0,0 PASS | +5.8152e-01 (w 9e-16) 12,0,0 PASS |
| F7 W2 s4.4 K=48 (K=48, s=0.0125, g=0) | +1.4324e+00 (w 4e-15) 48,0,0 PASS | +1.7595e+00 (w 4e-15) 48,0,0 PASS | -1.9598e+00 (w 5e-15) 47,0,1 FAIL |
| F8 L=0.3 (K=1, s=0.04, g=0) | +4.0782e+00 (w 0e+00) 1,0,0 PASS | +4.0782e+00 (w 0e+00) 1,0,0 PASS | +4.0782e+00 (w 0e+00) 1,0,0 PASS |
| F9 L=0.5 (K=2, s=0.04, g=0) | +3.9792e+00 (w 4e-16) 2,0,0 PASS | +3.9792e+00 (w 4e-16) 2,0,0 PASS | +2.0343e+00 (w 4e-16) 2,0,0 PASS |
| F10 L=0.75 (K=4, s=0.04, g=0) | +3.6034e+00 (w 9e-16) 4,0,0 PASS | +3.6034e+00 (w 9e-16) 4,0,0 PASS | +1.8907e+00 (w 4e-16) 4,0,0 PASS |
| F11 L=1.0 (K=7, s=0.04, g=0) | +2.3269e+00 (w 9e-16) 7,0,0 PASS | +2.8981e+00 (w 1e-15) 7,0,0 PASS | +9.3250e-01 (w 4e-16) 7,0,0 PASS |
| F12 modulated DH (K=48, s=0.0125, g=85.6993) | +2.6242e+00 (w 7e-15) 48,0,0 PASS | +2.8788e+00 (w 7e-15) 48,0,0 PASS | -8.2379e+00 (w 2e-14) 43,0,5 FAIL |
| F13 modulated EP5 (K=48, s=0.0125, g=15.6682) | +1.4821e+00 (w 4e-15) 48,0,0 PASS | +1.7978e+00 (w 4e-15) 48,0,0 PASS | -2.8705e+00 (w 7e-15) 47,0,1 FAIL |

**W**

| family (labels, sigma, gamma) | WEIL | R0 (radial-forced = W2 Habiro) | R2 (posited) |
|---|---|---|---|
| F1 W2 s4.2 N1-12 (K=12, s=0.04, g=0) | +2.3748e-01 (w 5e-14) 12,0,0 PASS | +2.1647e-01 (w 4e-14) 12,0,0 PASS | -4.2550e-01 (w 1e-14) 10,0,2 FAIL |
| F2 W2 s4.2 3-smooth<=72 (K=18, s=0.05, g=0) | +1.6871e-01 (w 2e-07) 18,0,0 PASS | +7.1924e-02 (w 1e-07) 18,0,0 PASS | -1.1944e+00 (w 7e-08) 13,0,5 FAIL |
| F4 W2 s4.4 K=6 (K=6, s=0.1, g=0) | +4.4822e-02 (w 6e-16) 6,0,0 PASS | +4.2435e-02 (w 6e-16) 6,0,0 PASS | -2.5881e-01 (w 6e-16) 4,0,2 FAIL |
| F5 W2 s4.4 K=12 (K=12, s=0.05, g=0) | +9.2660e-02 (w 2e-14) 12,0,0 PASS | +6.2670e-02 (w 2e-14) 12,0,0 PASS | -4.1729e-01 (w 9e-15) 10,0,2 FAIL |
| F8 L=0.3 (K=1, s=0.04, g=0) | +2.3618e+00 (w 0e+00) 1,0,0 PASS | +2.3618e+00 (w 0e+00) 1,0,0 PASS | +2.3618e+00 (w 0e+00) 1,0,0 PASS |
| F9 L=0.5 (K=2, s=0.04, g=0) | +2.2674e+00 (w 4e-16) 2,0,0 PASS | +2.2674e+00 (w 4e-16) 2,0,0 PASS | +1.1203e+00 (w 2e-16) 2,0,0 PASS |
| F10 L=0.75 (K=4, s=0.04, g=0) | +1.8528e+00 (w 4e-16) 4,0,0 PASS | +1.8528e+00 (w 4e-16) 4,0,0 PASS | +8.9854e-01 (w 3e-16) 4,0,0 PASS |
| F11 L=1.0 (K=7, s=0.04, g=0) | +1.2025e+00 (w 1e-15) 7,0,0 PASS | +1.2029e+00 (w 1e-15) 7,0,0 PASS | +8.0941e-02 (w 4e-16) 7,0,0 PASS |

**W0.5**

| family (labels, sigma, gamma) | WEIL | R0 (radial-forced = W2 Habiro) | R2 (posited) |
|---|---|---|---|
| F4 W2 s4.4 K=6 (K=6, s=0.1, g=0) | +2.7331e-01 (w 3e-08) 6,0,0 PASS COMPUTED | +2.7921e-01 (w 3e-08) 6,0,0 PASS COMPUTED | +3.3337e-01 (w 3e-08) 6,0,0 PASS COMPUTED |

**W0.8**

| family (labels, sigma, gamma) | WEIL | R0 (radial-forced = W2 Habiro) | R2 (posited) |
|---|---|---|---|
| F4 W2 s4.4 K=6 (K=6, s=0.1, g=0) | -1.6615e+00 (w 9e-08) 5,0,1 FAIL COMPUTED | -1.6694e+00 (w 9e-08) 5,0,1 FAIL COMPUTED | -1.7637e+00 (w 1e-07) 4,0,2 FAIL COMPUTED |

Notes on the table.
- F3/W: the Corr integrals at sigma = 0.025 (R' = 379) did not converge in Arb's integrator (non-finite result at c = 8 and at
  c = 6; 180 tasks); not retried within budget. W is therefore reported on F1, F2, F4, F5, F8-F11 (closure to the 200-zero side
  1e-15 on each, out/checks.txt). F2/W cells have enclosure width 2e-7 (integrator-limited), still decisive.
- W_T: only F4 converged (direct kappa form, PREREG_AMEND A2: COMPUTED, no tail bound); the sigma = 0.04 tasks returned
  non-finite results (92 tasks). W_0.8 fails every candidate on F4 (its zero -1.41 + 15.6i lies outside the strip); W_0.5 passes
  on F4 (its first zero 0.147 + 9.99i is too close to the line for a K = 6 window). Uninformative for the verdict (s5).
- Pre-registered predictions: P1 CONFIRMED (control bit-identical; Arb cells F1-F3/R0 contain -0.2243, -1.258, -0.3341 to 1e-4,
  inertias (11,0,1), (14,0,4), (22,0,2) reproduced). P2 CONFIRMED for F1-F7 and F13 (R0 fails zeta, CERTIFIED); its F11 sub-prediction (fail at L = 1.0) is WRONG: F11 passes
  (+0.0487), as does F12 (+0.0946); F8-F10 pass (pre-registered uninformative); neither F11 nor F12 rescues: one object must
  pass every window. [Lead's edit per bb REVIEW_SQ1_HABIRO b22df14c, residual.]
  P3 CONFIRMED (R2 fails zeta on every family with >= 4 labels). P4 PARTLY FALSIFIED, counts: predicted EP5 < 0 under WEIL
  on 8 families (F1-F7, F13), observed 1 (F2); predicted DH < 0 on 2 (F7, F12), observed 0; chi5 and W predicted > 0
  everywhere, observed so (12 and 8 families). Under WEIL, EP5 fails only on F2 (its
  off-line zero at 15.67 has Re = 0.93, and the unmodulated Gaussian families do not resolve the sign elsewhere), and DH passes
  everywhere including F7 and F12 (the label span reaches log 48 = 3.9, i.e. L ~ 1.9, just below the record's "L >= 2 at
  gamma = 85.7" threshold, twoleg/C harness.md :83); chi5 and W pass everywhere under WEIL as predicted. So the only window
  in this grid where a fake fails under WEIL is F2/EP5, and there R0 (formal) PASSES EP5: the formal rule deletes EP5's
  non-prime-power coefficients and removes the failing direction, which is the device, not a detection (P5). P6: no
  admissibility condition found (s2.5).
- Honest mode (the construction as a construction): defined for zeta only; its verdict is the R0 zeta row: FAIL.


## 5. Verdict against KT-SQ1 v2.1 items 2-7 (gate default NO)

- 2 (alpha): PASS as before (W2: every prime p is met by C_a and C_{a p^k} for all a; the Habiro ring is non-noetherian).
- 3 (beta): PASS as before (the C_n are closed horizontal curves beyond the fibres and carry classes in Div(A^1_Z)).
- 4 (gamma, K1): FAIL. The finite part is Euler data (unchanged). The archimedean part: the only R*_+-forced choice is Weil's
  Gamma_R-term at the diagonal point (H1; kernel from the CITED-RECORD trace formula, H2), and the resulting pairing R0 has
  lambda_min < 0 on zeta on 7 of the 12 distinct families (CERTIFIED), so it is not one positive object. Every other
  equivariant kernel (a conductor shift c F(0) included: c > 1.26 would pass every family) and every non-equivariant
  radial choice (Gillet-Soule currents) is a parameter fitted to R (K1); the one computed (R2) also fails zeta. No pairing
  fixed by the geometry has the sign. (The torsion-circle choice is forced and has rank <= 2.) R2 closes at item 4 (K1).
- 5 ((W1)-(W4) / (W2')): not reached (no candidate pairing survives item 4); track rr owns (W1)+(W3) on this configuration.
- 6 (calibration): honest construction UNDEFINED on DH, EP5 (no Euler product: no local factors, no curves, no lengths) and on
  W, W_T (no Euler product; the comb c(p^{2k}) = 2 log p is Euler data of zeta(2s)); formal-mode cells are reported but carry
  no weight: the formal rule deletes DH's and EP5's non-prime-power coefficients and leaves W's Corr (its zero functional,
  S42) untouched, so a formal pass on W is inserted zero data (KT1), and formal fails on DH/EP5 are the device, not the
  construction. Clause (iii)-(v): met vacuously (undefined), as pre-registered (K3).
- 7 (no collapse): nothing to collapse; the candidate has no positivity. R2, had it passed, would have been the A2 case.
- Early stop (b) does not apply (no candidate is R by definition); the degree-weighted radial variants close at item 4 (K1).

What would reopen the branch: a named admissibility condition or theorem on the scaling site (or on any R*_+-equivariant
completion of A^1_Z) that assigns radial positions to the torsion points of C_n, i.e. a flow-compatible lift of (Z/n)^x to
R*_+, contradicting H1(a) for the Adams flow; it would have to use a different flow. Not found.

## 6. Files, md5s, cost

| file | md5 | role |
|---|---|---|
| PREREG.md | 9f3524b8b8b90817851de9dfd9d5622d | pre-registration (unchanged) |
| PREREG_AMEND.md | fc9bcfc7336b9ad8374d85ebf456fbb3 | A1 R2 form, A2 W_T computed-only, A3 remainders |
| control/scripts/w2_2_harness_witt.py | 2605c4f6f1d553fa82d9a4cf5ab94187 | = twoleg/W2/scripts (identical md5) |
| control/out/w2_2_harness_witt.txt | 8a3de532cac2b71e778bf04c4488fe44 | = twoleg/W2/out (identical md5) |
| control/dump_grams.py | fa547ee94d274c32aa61c9758d4dce94 | W2 float Grams for the entry-wise check |
| scripts/arbgram.py | d74c7db78461b0b3ffa3314865595a5b | the Arb engine (tables, assembly, certification) |
| scripts/check.py | a268ea0ef174565d84c2373a72f35048 | float validation (W2 Grams, zero sides) |
| scripts/render.py | 5c32e684fbef1b1ef86baba2edfb5e91 | table rendering |
| scripts/run_all.sh | 761abbc6694054a943db734baaa9ae77 | the chain (4 workers) |
| out/tables.json | f12d44bfab8139d46bbd8c019359d2a9 | all integrals as exact (mantissa, exponent) balls |
| out/results.json / results.txt | bb53ab7bd82b6c64046b047b63c3e0a7 | every cell: lo, hi, lmax, inertia, e, radii |
| out/checks.txt | 1765e85ee01bfcaaf69e107761159025 | validation lines (s3.5) |
| out/telp_witness.json | 0bc6511a6408a9a9cb660522e1951495 | v^T M v for telp's witness (s2.6) |
Record files read: twoleg/W2/witt_surface.md 53157e30; next1104/esc1/GATE_ESC1.md 17d43f9f; next1104/cal/WENG_ZOO_DRAFT.md
ce46af09; [local engine dir] w8 formula_check.md aa18ac73; ww1/W1/out/wobjects.py 39228e11; twoleg/C/harness.py 3d8d6547;
sq1/telp/out/t3_instance.json (witness). PLAN.md v2.1 29e839d7 (KT-SQ1 v2.1); RULES.md 22f84669.
Cost: tables for zeta/chi5/DH/EP5 (7188 integrals) 987 s x 4 workers = 1.1 CPU-h; W Corr (IBP form) 2694 s x 4 = 3.0 CPU-h; W_T
2046 s x 4 = 2.3 CPU-h (mostly non-convergent); assembly, checks, development ~0.6 CPU-h. Total ~7 CPU-h of the 12 budgeted.


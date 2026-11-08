# MEMO: track growth (SQ-1). Theorem T with rank growth; sharpness; the deciding inequality for zeta

2026-11-05. Theory with light Arb calibration. AI work, unaudited. conjecture1_proved = False; nothing here is progress on RH.
PREREG.md md5 06a0446640a2fa39d0504b810ce3d4a4 (written before any computation; unchanged). RULES.md 22f84669 and PLAN.md v2.1
(29e839d7; KT-SQ1 v2.1 in force) bind. Labels as in RULES.md.

## 0. Verdict (one paragraph)

(1) GROWTH THEOREM (Theorem T', section 3, PROVED): Theorem T holds with rk E_n, rk E'_n <= r_n and gives the quantitative bound
    (M,M) <= 4 liminf_n Phi_n / n^2,   Phi_n := r_n (delta_n^+ + log C_n) + (r_n/2) log r_n + t_n/2,
where delta_n bounds the evaluation degrees, C_n the sup/L^2 constant, t_n = max(0, -tau_n) the anomaly. With affine evaluation
degrees delta_n = A_n + n B_n this is bb's D2 form; for B_n >= b > 0 it forces r_n = o(n) along a subsequence (and then
(r_n/2) log r_n = o(n^2) is automatic, so the PLAN's second condition is redundant in the generic case). The number J_n of
evaluation curves MUST grow (Lemma 3.2: sum_j [K_j:Q] >= r_n is forced by (T4) itself) and may grow freely: only delta_n = max_j
and C_n = max_j enter. The jets route (Theorem T'', section 4) has the same shape with the jet count e_n in place of r_n plus a
normal-bundle cost e_n^2 (|(P,P)| + d log(1/rho))/2.
(2) SHARPNESS (Theorem S, section 5, PROVED; K5 counter-model): for EVERY sequence r_n -> inf there is an abstract theta-RR datum
meeting (T1), (T2) exactly (h^1_n >= 0, tau_n = 0), (T4') with C = 1 and evaluation degrees delta_n = sigma n^2 / (4 r_n), and
(M,M) = sigma > 0; at r_n = c n the degrees are affine, delta_n = (sigma/4c) n, i.e. Theorem T's (T4) shape verbatim. It attains
the bound of Theorem T' with equality whenever r_n log r_n = o(n^2). So the threshold is exact: r_n B_n = o(n) along a
subsequence is necessary and sufficient for the mechanism to conclude. CERTIFIED (Arb) at (n, r_n) = (4,4), (10,10), (50,50).
(3) ZETA (Theorem Z, section 6, PROVED under the pre-registered type S): a level-n object of finite genus g_n that sees the zeros
up to height T(n) has 2 g_n = 2 N(T(n)) and FORCED rank r_n >= N(T(n)) - 1 (RR on the fibre). The deciding inequality is
    liminf_n N(T(n)) (A_n + n B_n) / n^2 = 0,   i.e. for bounded B_n >= b > 0:  liminf_n N(T(n)) / n = 0,
    i.e. T(n) log(T(n)/2 pi e) = o(2 pi n) along a subsequence (T(n) = o(n / log n)).
VERDICT on PLAN 1 and KT-SQ1 early stop (a): the n <-> T(n) relation is NOT fixed by Theorem T's mechanism (level n is the n-th
power of a FIXED class M = D'_g; T(n) is the height the level-n object carries), so the tolerated growth exceeds the forced growth
for every coupling with N(T(n)) = o(n): W2 is NOT the obstruction for towers, and early stop (a) is NOT triggered. For couplings
with N(T(n)) >= eta n (C-fast) the THEOREM-T ROUTE for type S closes, sharply (Theorem S padded to |J_n| >= 2N - 1): it is the
inference from type S's hypotheses that closes, not squares themselves, which may carry structure beyond the hypotheses (K2 (a2)).
The single full-fibre object (T(n) = inf, r_n = inf at every level) is OUTSIDE the route's hypotheses ((T1)/(T3') fail: W2 as
already stated), not closed by (a); the "level = window" coupling T(n) ~ 2 pi e e^{2n} is an illustration of C-fast only (sampling
heuristic; no construction proposes it). What the growth theorem cannot supply is
upstream: a prime-defined level-n pairing of finite rank converging pointwise to -R (Lemma W, section 6.4: R has infinite rank
on every window, so finite genus at level n forces the level-n pairing to be an approximation of R, and a truncation by zeros is
read off R, KT1). PREREG P1-P5 confirmed; no falsifier occurred.

## 1. Sources read this session (CITED-READ, page numbers of the arXiv v2 pdf)

- Bost, 1512.08946 v2: Prop 2.3.1 (h^0_theta, h^1_theta >= 0, > 0 for positive rank) and the Riemann inequality (2.3.1)-(2.3.2)
  p. 14; Prop 2.3.2 (monotonicity under injective norm-<= 1 maps) p. 14; Cor 2.3.5 (2.3.12): 0 <= h^0_theta(E) - h^0_theta(E (x)
  O(-delta)) <= rk E [K:Q] delta, p. 16; tau(x) := log sum_{m in Z} e^{-pi x m^2} with (2.4.1) tau(x) = tau(1/x) - (1/2) log x,
  p. 17; (2.6.1) theta_E(t) = t^{-rk E/2} covol(E)^{-1} theta_{E^v}(1/t), p. 20; Prop 2.7.3 (h^0_theta(L) <= 1 + t if deg L <= t,
  t >= 0; <= exp(2 pi t) <= 1 if t <= 0), p. 24; Prop 2.8.1 (subadditivity on admissible short exact sequences), p. 25;
  Thm 3.1.1 (3.1.1)-(3.1.2) and Cor 3.1.2: lambda_1(E) >= 1 => h^0_theta(E) <= -log(1 - 1/2pi) + (1/2) rk E log rk E, p. 30;
  Lemma 3.1.5 (log theta_E(t) decreasing, log theta_E(t) + (rk E/2) log t increasing), p. 31.
- Record (CITED-RECORD): next1104/he/MEMO.md (7351bbb1) sections 3 (S0-S9), 4 (Lemma 4.1), 5 (Theorem T), 6 (C1);
  REVIEW_NEXT1104_BATCH.md section 2 (bb PASS of S0-S9, Lemma 6.1, Lemma 4.1); dq1/Z5/memo.md sections 1, 3, 4.1-4.2 (Theorem HI,
  Proposition D, Theorem M, M1 identity); sq1/REVIEW_KT_SQ1.md (K2 a1-a3, K4, K5, D2).
- N(T) = (T/2 pi) log(T/2 pi e) + O(log T): the brief / PLAN 1 (Riemann-von Mangoldt; classical, FROM MEMORY as to the source,
  Titchmarsh 9.4; used only through "N(T) ~ (T/2 pi) log T").

## 2. Setup and the lattice lemma at arbitrary rank

Notation as in the he memo section 5. For a Euclidean lattice E of rank r >= 1 (a Hermitian vector bundle over O_K pushed down
to Z is allowed throughout), h^0_theta(E) = log sum_{v in E} e^{-pi ||v||^2}, lambda_1(E) its first minimum, and
  C_r := -log(1 - 1/2pi) + (r/2) log r   (so C_1 = -log(1 - 1/2pi) = 0.1737..., C_r increasing in r).

**Lemma 2.1 (= he Lemma 6.1, re-derived from (2.3.12)). PROVED.** h^0_theta(E) <= C_r + r log^+(1/lambda_1(E)).
Proof. If lambda_1 >= 1 this is Cor 3.1.2 (p. 30). If lambda_1 < 1 put delta := log(1/lambda_1) > 0. By (2.3.12) with K = Q,
h^0_theta(E) <= h^0_theta(E (x) O(-delta)) + r delta. The lattice E (x) O(-delta) is E with norms multiplied by e^{delta} = 1/lambda_1
(Bost 2.6.1, p. 19), so its first minimum is 1 and Cor 3.1.2 gives h^0_theta(E (x) O(-delta)) <= C_r. QED. (This is the he memo's
proof with (2.3.12) in place of the theta inversion; bb passed the latter.)

**Lemma 2.2 (product formula on an arithmetic curve; = he S8, Bost 1.3). PROVED (standard).** Let Lambda be a Hermitian line bundle
over O_K, d = [K:Q], and 0 != t in Lambda. Then deg Lambda = log #(Lambda / O_K t) - sum_{w | inf} eps_w log ||t||_w
>= - sum_w eps_w log ||t||_w, with sum_w eps_w = d. In particular if ||t||_w <= C lambda for all w (C >= 1, lambda > 0) then
deg Lambda >= d (log(1/lambda) - log C), and if moreover log(1/lambda) >= log C then deg Lambda >= log(1/lambda) - log C (as d >= 1).

## 3. Theorem T' (growth version, Banaszczyk route)

**Hypotheses.** (V, ( , )) a real vector space with a symmetric bilinear form, omega, M in V, and for every n >= 1:
 (T1)  Euclidean lattices E_n, E'_n and a real number h^1_n >= 0;
 (T2') h^0_theta(E_n) - h^1_n + h^0_theta(E'_n) = (1/2) n^2 (M,M) - (1/2) n (M,omega) + c + tau_n, with tau_n >= -t_n, t_n >= 0;
 (T3') rk E_n, rk E'_n <= r_n, r_n >= 1;
 (T4') for each n and each F in {E_n, E'_n}: a finite set J_n, number fields K_{j,n} (j in J_n), Hermitian line bundles
       Lambda_{j,n}(F) over O_{K_{j,n}}, and Z-linear maps ev_{j,n} : F -> Lambda_{j,n}(F) such that
       (a) ||ev_{j,n}(s)||_w <= C_n ||s||_F for all w | inf, with C_n >= 1;
       (b) deg Lambda_{j,n}(F) <= delta_n for all j;
       (c) every nonzero s in F has ev_{j,n}(s) != 0 for some j.
Put  Phi_n := r_n (delta_n^+ + log C_n) + (r_n/2) log r_n + t_n/2.

**Theorem T' (PROVED).** If (M,M) = sigma > 0 then for EVERY n >= 1
  (3.1)   Phi_n >= sigma n^2 / 4 - (1/4) |(M,omega)| n + c/2 + log(1 - 1/2pi).
Consequently  (M,M) <= 4 liminf_{n -> inf} Phi_n / n^2;  in particular liminf Phi_n / n^2 = 0 implies (M,M) <= 0.

Proof. Fix n. By (T2') and h^1_n >= 0,
  h^0_theta(E_n) + h^0_theta(E'_n) >= G_n := (1/2) sigma n^2 - (1/2) |(M,omega)| n + c - t_n.
Let F_n in {E_n, E'_n} have the larger h^0_theta, so h^0_theta(F_n) >= G_n/2.
Case A: F_n = 0 or G_n/2 <= C_{r_n}. If F_n = 0 then 0 >= G_n/2, so t_n/2 >= sigma n^2/4 - (1/4)|(M,omega)| n + c/2 and (3.1) holds
(log(1 - 1/2pi) < 0, the other terms of Phi_n are >= 0). If G_n/2 <= C_{r_n} = -log(1 - 1/2pi) + (r_n/2) log r_n then
(r_n/2) log r_n + t_n/2 >= sigma n^2/4 - (1/4)|(M,omega)| n + c/2 + log(1 - 1/2pi), which is (3.1).
Case B: F_n != 0 and G_n/2 > C_{r_n}. Let r := rk F_n in [1, r_n]. Lemma 2.1 and C_r <= C_{r_n} give
  r log^+(1/lambda_1(F_n)) >= G_n/2 - C_{r_n} > 0,  hence  log(1/lambda_1(F_n)) >= (G_n/2 - C_{r_n}) / r_n > 0.
Let s in F_n attain lambda_1(F_n) and, by (T4')(c), j with t := ev_{j,n}(s) != 0 in Lambda := Lambda_{j,n}(F_n). By (T4')(a),
||t||_w <= C_n lambda_1(F_n) for all w | inf. Sub-case B1: log(1/lambda_1) >= log C_n. Lemma 2.2 and (T4')(b):
  delta_n >= deg Lambda >= log(1/lambda_1(F_n)) - log C_n >= (G_n/2 - C_{r_n}) / r_n - log C_n.
Sub-case B2: log(1/lambda_1) < log C_n: then log C_n > (G_n/2 - C_{r_n}) / r_n directly. In both sub-cases
  r_n (delta_n^+ + log C_n) >= G_n/2 - C_{r_n} = sigma n^2/4 - (1/4)|(M,omega)| n + c/2 - t_n/2 + log(1 - 1/2pi) - (r_n/2) log r_n,
which is (3.1). The "consequently" is the contrapositive with sigma arbitrary: if sigma > 4 liminf Phi_n/n^2 then (3.1) fails
along the subsequence realising the liminf, for n large. QED.

**Corollary 3.1 (the cases; PROVED from (3.1)).** Write delta_n = A_n + n B_n (affine evaluation degrees, A_n, B_n >= 0).
 (i) If A_n, B_n, C_n are bounded and t_n = O(n): (M,M) <= 4 B liminf r_n / n (B = limsup B_n). So r_n = o(n) along a
     subsequence gives (M,M) <= 0; and r_n <= eta n for all large n gives (M,M) <= 4 B eta. The condition
     r_n log r_n = o(n^2) is then implied by r_n = o(n) and adds nothing (PLAN 1's second clause is redundant when B > 0).
 (ii) If B_n = 0 (evaluation curves on which M has degree 0), A_n, C_n bounded, t_n = O(n): the binding term is
     (r_n/2) log r_n + r_n A_n, and r_n = o(n^2 / log n) suffices.
 (iii) If delta_n ~ n^a (0 <= a <= 1), A_n, C_n bounded, t_n = O(n): the condition is r_n n^a + (r_n/2) log r_n = o(n^2); for
     a > 0 the first term binds and r_n = o(n^{2-a}) suffices (then r_n log r_n = O(n^{2-a} log n) = o(n^2)); for a = 0 it is
     case (ii), r_n = o(n^2 / log n).
 (iv) If C_n grows: r_n log C_n = o(n^2) is a separate requirement (bb K4 (ii)); on a fixed surface C_n is constant (he S7).
 (v) Anomaly: t_n = o(n^2) suffices and is what (T2') needs (bb K4 (v)); the truncation anomaly of section 6 is of this kind.
This is bb's D2 condition  r_n (n B_n + A_n + log C_7(n)) + (r_n/2) log r_n = o(n^2), plus tau_n >= -o(n^2), with the constant
made explicit: (M,M) <= 4 liminf [r_n (n B_n + A_n + log C_n) + (r_n/2) log r_n + t_n/2] / n^2.

**Lemma 3.2 (evaluation coverage is forced to grow). PROVED.** Under (T4')(c) the joint map F -> (+)_{j in J_n} Lambda_{j,n}(F)
is injective; each Lambda_{j,n} is a free Z-module of rank [K_{j,n}:Q]; hence
   rk F <= sum_{j in J_n} [K_{j,n}:Q],   so   |J_n| >= rk F / max_j [K_{j,n}:Q].
In particular Theorem T as stated in the he memo (J and K_j fixed) implies bounded rank by itself, and a growth version must let
|J_n| (or the field degrees) grow at least like r_n. This growth is harmless for the proof: Case B uses one j = j(n) per n and
only max_j deg Lambda_{j,n} = delta_n and max_j C_n enter; the he memo's "some j recurs infinitely often" is not needed. On a
surface of genus g, J = 2g - 1 points are needed for E'_n (he S8); on a level object of genus g_n, J_n >= 2 g_n - 1 curves, or
jets (section 4).

## 4. Theorem T'' (growth version, jets / filtration route; Lemma 4.1 with growth)

**Hypotheses.** (T1), (T2') as above and, in place of (T3')+(T4'):
 (T4'') for each n and F in {E_n, E'_n}: a filtration F = F_0 ⊃ F_1 ⊃ ... ⊃ F_{e_n + 1} = 0 by saturated submodules (quotients
       with the quotient metrics: admissible sequences), a number field K_n (d_n = [K_n:Q]) and, for 0 <= i <= e_n, an injective
       Z-linear map F_i / F_{i+1} -> Lambda_{i,n} into a Hermitian line bundle over O_{K_n} with operator norm <= C_n rho^{-i}
       (0 < rho <= 1) at every w | inf, and deg Lambda_{i,n} <= delta_n + i eta_n (eta_n >= 0).
Put  Psi_n := (e_n + 1)(1 + delta_n^+ + d_n log C_n) + (e_n (e_n + 1)/2)(eta_n + d_n log(1/rho)).

**Theorem T'' (PROVED).** h^0_theta(F) <= Psi_n for each F, hence (1/2) sigma n^2 - (1/2)|(M,omega)| n + c - t_n <= 2 Psi_n and
   (M,M) <= 4 liminf_n (Psi_n + t_n/2) / n^2.
Proof. Bost Prop 2.8.1 (p. 25) iterated along the filtration: h^0_theta(F) <= sum_{i=0}^{e_n} h^0_theta(F_i/F_{i+1}). Twist the
target by O(kappa_i), kappa_i := log C_n + i log(1/rho): the map F_i/F_{i+1} -> Lambda_{i,n} (x) O(kappa_i) has operator norm
<= 1, so Prop 2.3.2 (p. 14) gives h^0_theta(F_i/F_{i+1}) <= h^0_theta(Lambda_{i,n} (x) O(kappa_i)), and
deg(Lambda_{i,n} (x) O(kappa_i)) = deg Lambda_{i,n} + d_n kappa_i <= delta_n + i eta_n + d_n (log C_n + i log(1/rho)). Prop 2.7.3
(p. 24) gives h^0_theta(L) <= 1 + (deg L)^+ for every Hermitian line bundle L. Summing over i gives Psi_n. QED.
Remarks. (a) On a surface (he Lemma 4.1): e_n = deg N_K (0 for M^n, 2g - 2 for omega (x) M^{-n}), eta_n = |(P,P)|, delta_n the
affine degree |deg P^*N_n|: Psi_n = O(n), (M,M) <= 0. (b) With growing genus g_n on the level-n object: e_n = 2 g_n - 2, and
   Psi_n ~ 2 g_n (A_n + n B_n) + 2 g_n^2 (eta_n + d log(1/rho)).
   If eta_n = |(P,P)| is FIXED, the threshold is g_n B_n = o(n), the same as the Banaszczyk route, with ONE curve instead of
   2 g_n - 1. If the curve is the diagonal of a product-type object with adjunction (Delta,Delta) = 2 - 2 g(fibre) (true on C x C:
   N_Delta = T_C; FROM MEMORY as a fact about the level-n object, PROVED for C x C), then eta_n = 2 g_n - 2 and the jets cost is
   ~ 4 g_n^3, so the threshold tightens to g_n = o(n^{2/3}). If (P,P) > 0 (Bost-Charles pseudoconcavity) the pieces with
   i (P,P) > delta_n + ... contribute <= 1 each and the cost is ~ delta_n^2 / (2 (P,P)) + e_n: BC's count (he section 4 (delta)).
(c) e_n + 1 >= rk F / d_n (each graded piece has rank <= d_n), so (T4'') implies (T3') with r_n = d_n (e_n + 1): the jet count is
   the rank in another guise, consistent with he Remark (e).

## 5. Sharpness: the abstract counter-model (K5) and the quantitative constant

**Theorem S (PROVED).** Let (r_n) be any sequence of positive integers and sigma > 0. Define for each n:
  delta_n := sigma n^2 / (4 r_n);   E_n = E'_n := e^{-delta_n} Z^{r_n} (the standard lattice with norms scaled by e^{-delta_n});
  h^1_n := 2 r_n tau(e^{2 delta_n}) = h^0_theta(E_n^v) + h^0_theta(E'_n^v) (the dual of e^{-delta} Z^r is e^{delta} Z^r, so this is
  the Poisson / Serre DUALITY value of h^1, the He/Bost shape of he Remark (a), not merely an abstract h^1 >= 0; >= 0 by Prop
  2.3.1; bb's strengthening);  tau_n := 0;  (M,M) := sigma, (M,omega) := 0, c := 0 (V = R^2 with the
  form having these values, omega = 0 say);
  (T4'): J_n = {1..r_n}, K_{j,n} = Q, Lambda_{j,n} = (Z, ||1|| = e^{-delta_n}) (deg = delta_n), ev_{j,n}(v) = v_j.
Then (T1), (T2'), (T3'), (T4') hold exactly with C_n = 1, t_n = 0 and evaluation degree delta_n, and (M,M) = sigma > 0. Moreover
  Phi_n = sigma n^2 / 4 + (r_n/2) log r_n,  so  4 Phi_n / n^2 -> sigma  whenever r_n log r_n = o(n^2):
the bound (M,M) <= 4 liminf Phi_n/n^2 of Theorem T' is attained with equality.
Proof. h^0_theta(e^{-delta} Z^r) = r tau(e^{-2 delta}) (the sum factorises over coordinates), and by (2.4.1) (p. 17)
tau(e^{-2 delta}) = delta + tau(e^{2 delta}). So h^0_theta(E_n) + h^0_theta(E'_n) - h^1_n = 2 r_n delta_n = sigma n^2 / 2, which is
(T2') with the stated constants. (T4')(a): ||ev_j(v)||_{Lambda} = |v_j| e^{-delta_n} <= e^{-delta_n} |v| = ||v||_{E_n}: C_n = 1.
(T4')(b): deg Lambda_{j,n} = delta_n. (T4')(c): v != 0 has some v_j != 0. QED.
Consequences. (i) At r_n = c n: delta_n = (sigma / 4c) n, AFFINE in n with A = 0, B = sigma/4c: the counter-model meets Theorem T's
(T4) literally (degrees affine in n), except that J_n = r_n grows, which Lemma 3.2 shows is forced anyway. For every prescribed
(c, B) the model has (M,M) = 4 c B > 0: Corollary 3.1 (i)'s bound (M,M) <= 4 B eta at r_n = eta n is sharp. (ii) r_n = o(n) is
therefore NECESSARY for the mechanism to conclude when B_n >= b > 0, and sufficient by Theorem T': the threshold is exact.
(iii) Geometric instance (he (C1)): M arithmetically ample on a genuine arithmetic surface, deg M_K = m > 0: rk E_n = d(n m + 1 - g)
for n large (RR on X_K), delta_n affine (he S8), (M,M) > 0, and He's RR holds for every Hermitian line bundle; the anomaly is the
analytic torsion of M^n, O(n log n) by Bismut-Vasserot (FROM MEMORY, not load-bearing; it is within t_n = o(n^2)). This is the
honest-surface version of the same failure: rank ~ n and no conclusion (correctly). (iv) The (r_n/2) log r_n term is Banaszczyk's
constant (Bost 3.5: essentially optimal by Siegel's mean value theorem; not needed for sharpness of the route, K5).
CERTIFIED calibration (scripts/growth_calib.py, out/growth_calib.json): for (n, r_n, sigma/2) = (4,4,1), (10,10,1), (50,50,1), both
inequalities  kappa n^2 <= h^0_theta(E_n) <= kappa n^2 + r_n log(1 + 3 e^{-pi e^{2 delta_n}})  hold with Arb balls on both sides
(cert_lower = cert_upper = True), and at (4,4) a direct summation of theta (400000 terms + tail bound) overlaps the
functional-equation value ([16.000000000000000000 +/- 3e-23] vs [16.000000000000000000 +/- 1e-23]). For n >= 100 the correction
term is below 10^{-10^{86}} and Arb returns an indeterminate ball straddling 0: NOT certified there (nothing is at stake: the bounds
are the theorem tau > 0, Prop 2.3.1, and (2.4.3)). PREREG (i) falsifier did not occur.

## 6. The deciding inequality for zeta

### 6.1 Type S (pre-registered in PREREG P5; the hypotheses K2 (a1) asks for)

A square of type S for zeta consists of:
 (S0) a fixed real g in C_c^inf((-L, L)) (window L; g * g~ has support [-2L, 2L]), the degree-0 class M := D'_g in H^perp with
      (M,M) = -R(g * g~) (Z5 Theorem M (M1), the record's identity; R = W_inf - sum_p W_p = Q - Q_pole);
 (S1) LEVEL n := the n-th tensor power M^n of this fixed class (Theorem T's level; the window L does not change with n);
 (S2) for each n a LEVEL-n OBJECT X_n of Theorem-T type: lattices E_n = H^0(X_n, M^n), E'_n = H^0(X_n, omega_n (x) M^{-n}),
      h^1_n >= 0, evaluation data (T4') with delta_n = A_n + n B_n (or jets (T4'')), sup/L^2 constants C_n;
 (S3) the RR SHAPE (T2') on X_n with quadratic term the LEVEL-n pairing (M,M)_n and anomaly tau_n^(0) >= -O(n):
      h^0_theta(E_n) - h^1_n + h^0_theta(E'_n) = (1/2) n^2 (M,M)_n - (1/2) n (M,omega)_n + c_n + tau_n^(0),
      with (1/2) n |(M,omega)_n| + |c_n| = O(n) (bounded linear and constant terms; the he memo's A n + B);
 (S4) "X_n SEES THE ZEROS UP TO HEIGHT T(n)": (M,M)_n = Q_pole(g * g~) - Z_{T(n)}(g), where Z_T(g) is the explicit-formula zero
      side truncated at height T: Z_T(g) := sum_{rho: |Im rho| <= T} g^(rho) g^~(rho) (the zero side of Weil's form restricted to
      the zeros of height <= T, with multiplicity; Z_inf(g) = Q(g * g~) is the full zero side of Z5 section 1);
 (S5) FINITE GENUS g_n: (a) rk E'_n >= g_n - 1 (RR on the fibre: on a curve of genus g, h^0(omega (x) M^{-n}) in {g - 1, g} for
      deg M = 0, he S5), and (b) 2 g_n = #{rho : |Im rho| <= T(n)} = 2 N(T(n)) (the Lefschetz count: the Frobenius eigenvalues on
      H^1 of a curve of genus g are 2g in number; here they are the zeros X_n carries), and the evaluation coverage is
      |J_n| >= 2 g_n - 1 curves (or e_n = 2 g_n - 2 jets).
Nothing in (S0)-(S5) fixes the function n -> T(n): it is the construction's (bb K2 (a3): "the n <-> T(n) relation is the crux,
and it is the construction's to define"). Type S is the class of all couplings.

### 6.2 Theorem Z (PROVED under type S)

Let a type-S square for zeta be given, with B_n <= B, C_n <= C, and A_n = O(g_n) (adjunction-type growth of the omega-part of
the evaluation degrees is allowed; A_n bounded is the special case).
 (i) FORCED growth: r_n >= rk E'_n >= N(T(n)) - 1 for every n. [(S5)(a)+(b).]
 (ii) TRUNCATION ANOMALY: for the fixed g, Z_T(g) -> Z_inf(g) as T -> inf (the sum over zeros converges absolutely: g^ is entire
     of exponential type L with |g^(sigma + i t)| <= C_k e^{L |sigma - 1/2|} (1 + |t|)^{-k} for every k, and #{|Im rho| <= T} =
     O(T log T)), so (T2') holds with the FIXED quadratic term (M,M) and
       t_n = t_n^(0) + (1/2) n^2 |Z_inf(g) - Z_{T(n)}(g)| = O(n) + o(n^2)   whenever T(n) -> inf.
     [PROVED; no RH input: off-line zeros are included in Z_T with their own terms.]
 (iii) DECIDING INEQUALITY. By Theorem T' / Corollary 3.1 with r_n from (i):
       -R(g * g~) = (M,M) <= 4 liminf_n [ N(T(n)) (A_n + n B_n + log C) + (N(T(n))/2) log N(T(n)) + t_n/2 ] / n^2
                          = 4 B liminf_n N(T(n)) / n    (A_n = O(g_n), C bounded, t_n = o(n^2)).
     Hence R(g * g~) >= 0 (Weil positivity at g) follows whenever  liminf_n N(T(n)) / n = 0,  i.e. (Riemann-von Mangoldt)
       liminf_n  T(n) log(T(n) / 2 pi e) / (2 pi n) = 0,   i.e.  T(n) = o(n / log n) along a subsequence.
     Conversely, if N(T(n)) >= eta n for all large n, Theorem S supplies an abstract datum meeting (T1), (T2') (with h^1_n the
     duality value, section 5), (T3') with r_n = N(T(n)), (T4') with affine degrees B = sigma/(4 eta), C = 1, and (M,M) = sigma
     > 0 for every 0 < sigma <= 4 eta B. Type S's coverage clause |J_n| >= 2 g_n - 1 = 2 N(T(n)) - 1 is met by padding the
     counter-model with duplicate evaluation maps (ev_{j} := ev_{j mod r_n}; (T4')(a)-(c) are unchanged, delta_n and C_n too).
     So NO inference from type S's hypotheses alone can give the sign: the THEOREM-T ROUTE for type-S squares with N(T(n)) >=
     eta n closes. This is a statement about the inference, not about squares: a genuine square may carry structure beyond the
     hypotheses (e.g. constrained h^0_theta), K2 (a2). The deciding inequality is exact.
 (iv) Jets route (Theorem T''): with one curve of fixed self-intersection, the same inequality; with the diagonal of a
     product-type level object ((Delta,Delta) = 2 - 2 g_n), the stronger requirement g_n^3 = o(n^2), i.e. N(T(n)) = o(n^{2/3}).
Proof: (i) is (S5); (ii) is the absolute convergence stated; (iii) is Corollary 3.1 (i) with r_n = N(T(n)) + O(1) and the
counter-model of Theorem S; (iv) is Theorem T'' remark (b). QED.

Numerical calibration of (iii) (COMPUTED with rigorous Arb brackets; out/growth_calib.json "threshold"; main term of N only):
the root T of (T/2pi) log(T/2 pi e) = eps n is T = 238.37 (eps = 1, n = 10^2), 1421.1 (10^3), 9878.8 (10^4), 7.49e4 (10^5),
6.00e5 (10^6), 4.99e6 (10^7), 4.27e7 (10^8); T/(n/log n) decreases slowly from 11.0 to 7.86 towards 2 pi eps = 6.28. For eps = 0.1
the same T values occur at n ten times larger. The "level = window" coupling (6.3 below), T = 2 pi e e^{2L}: N_main(T)/L = 40.2
(L = 1), 297 (2), 2193 (3), 1.6e4 (4), 1.2e5 (5), 8.8e5 (6), 6.5e6 (7): N(T(n))/n -> inf, closed.

### 6.3 The verdict on PLAN 1 and on KT-SQ1 early stop (a)

PLAN 1 asked (a) the tolerated growth, exact and sharp: r_n B_n = o(n) along a subsequence (Theorem T' + Theorem S), with the
secondary conditions r_n log C_n = o(n^2), t_n = o(n^2), |J_n| >= r_n / max [K_j:Q]; (b) the forced growth: r_n >= N(T(n)) - 1 under
type S; so the route is open iff N(T(n)) = o(n) along a subsequence (B bounded away from 0), i.e. T(n) = o(n / log n).
Which side of the inequality a square falls on is decided by its coupling n -> T(n), and type S leaves it free. Three cases:
 (C-full) the level-n object is the FULL zeta-fibre at every n (T(n) = inf; the natural reading of a single (alpha)-object whose
   H^1 carries all zeros): r_n = inf for all n, the level lattices are not finitely generated, (T1)/(T3') FAIL, and the route
   does not apply. This is a hypothesis failure, OUTSIDE the route's hypotheses (W2 as already stated), not a closure by early
   stop (a); the growth theorem adds nothing here.
 (C-tower) T(n) -> inf with N(T(n)) = o(n) (any tower X_T of finite-genus level objects evaluated at a slowly growing T(n); the
   truncation anomaly is o(n^2) by Theorem Z (ii)): the forced growth is BELOW the tolerated growth. W2 is NOT the obstruction.
   In fact growth is not even needed here: Theorem T at FIXED T (bounded rank g_T) gives Z_T(g) >= Q_pole(g * g~) for each T, and
   T -> inf gives Weil positivity at g; the growth version only adds the freedom to let T drift with n.
 (C-fast) N(T(n)) >= eta n: the THEOREM-T ROUTE for type-S squares with this coupling closes, sharply (Theorem Z (iii)
   converse, counter-model padded to |J_n| >= 2N - 1); the closure is of the inference, not of squares (K2 (a2)). ILLUSTRATION
   ONLY (not a theorem; no construction on record proposes it): if the level-n sections were those of window n (support 2n,
   the Frobenius-powers-up-to-n reading of C x C), the sampling count 2 T L / pi of a band-limited window-L space against
   2 N(T) zeros suggests T(n) = 2 pi e e^{2n} (COMPUTED heuristic, section 8 item 5) and N(T(n)) ~ n e^{2n} >> n. That coupling
   is not Theorem T's level (S1): nD'_g is D'_{ng}, same window. It closes nothing by itself.
KT-SQ1 early stop (a): NOT triggered for type S as a whole (case C-tower is open, as a hypothetical). The only honest theorem
among the "closed" sub-cases is C-fast, and it closes "the Theorem-T route for type-S squares with N(T(n)) >= eta n", after bb's
independent check (REVIEW_SQ1_GROWTH.md); C-full is a hypothesis failure, not a closure. The lead's PLAN 1 alternative "if above,
(W2) is not the obstruction" is the outcome: for towers, W2 is not the obstruction.

### 6.4 Where the burden goes: Lemma W and KT1

**Lemma W (the window form has infinite rank). PROVED.** For every L > 0 and T > 0, the quadratic form
g -> sum_{|Im rho| <= T} |g^(rho)|^2 on C_c^inf((-L, L)) has rank between the number of distinct zeros rho with |Im rho| <= T
up to conjugation and twice that number (for real g, g^(rho) and g^(rho-bar) are conjugate, so each conjugate pair contributes
at most two real functionals Re g^, Im g^; bb's precision), and the full zero side g -> Z_inf(g) has infinite rank on every window.
Proof. g^(rho) = int g(x) e^{i rho x} dx (up to the record's normalisation), and the functions x -> e^{i rho x} for distinct rho
are linearly independent on any interval (a vanishing finite combination is an exponential polynomial vanishing on an interval,
hence identically; distinct exponents give linearly independent exponentials). So the functionals g -> g^(rho) are linearly
independent on C_c^inf((-L,L)) (the dual of a space on which finitely many independent continuous functionals are given has
the corresponding rank), and a sum of |.|^2 of k independent functionals has rank k. QED.
Consequence (PROVED). On a type-S square, the level-n pairing restricted to the window-L classes V_L = {D'_g} factors, by (S4),
through the 2 N(T(n)) + 2 functionals (g^(rho), |Im rho| <= T(n); and the two pole functionals), so it has finite rank, while
-R has infinite rank on V_L (Lemma W). Hence (M,M)_n != -R(g * g~) as forms on V_L for every n: the level-n RR identity is
necessarily APPROXIMATE on the window, pointwise in g (Theorem Z (ii)), never uniform. This is ff1 gate0 (iii) "unbounded genus =
infinite rank of N(S)/H" in exact form: a finite-genus level object approximates R by a finite-rank form.
What this means for KT-SQ1 item 4 (KT1): the finite-rank approximation (S4) is a truncation BY ZEROS, i.e. it is read off R.
A tower whose level-n pairing is defined by zeros of height <= T(n) is posited (GATE_ESC1 A2, KT1) and fails item 4 by
construction. A tower truncated on the PRIME side (window 2L = log X, primes <= X) does NOT truncate zeros at all (Lemma W: the
window-L form already has infinite rank), so its levels have infinite genus unless the archimedean/global structure supplies the
cutoff -- which is exactly what no construction on record supplies (Z5 4.2). The growth theorem therefore relocates the SQ-1
question from W2 (rank growth: settled, not the obstruction for towers) to W3/(gamma): a prime-defined, finite-rank level-n
pairing converging pointwise to -R. That is the tower track's limit theorem, and this memo cannot supply it.

## 7. Calibration (CORE closure rule (i)-(v); KT-SQ1 item 6; bb K3)

Theorem T', T'', S mention no L-function: they are statements about Euclidean lattices and a bilinear form (he section 7). The
closure-rule cells are therefore met VACUOUSLY for this track, and the reason is that the track supplies no construction: it
constrains constructions. Per zoo object, under type S: DH/EP5 -- a type-S square whose level objects carry DH's zeros would
have, at every T beyond the first off-line zero, a truncated form Z_T with nu_-(Q_pole - Z_T) >= 2, while a finite-genus object
with (W1)-(W4) at level T yields Z_T >= Q_pole by Theorem T (bounded rank): so NO level object of type S exists for DH/EP5 beyond
that height (Lemma M-fake's "the construction of the level objects is the failing input", located at (S5)(b)+(T2')). W, W_T --
no Euler product; the growth theorem takes no Euler-product input, so (iii)/(iv) are vacuous for it (K3's reading "out of scope
at the Euler step" does not even arise: there is no Euler step here). Lifts (v): nothing runs through a lift. The calibration
set for THIS memo is therefore empty by design; the calibration burden sits with the constructions (tracks habiro, tower, rr).

## 8. Open items and FROM MEMORY inputs

1. N(T) = (T/2pi) log(T/2pi e) + O(log T): classical; the memo uses only N(T) ~ (T/2pi) log T, and the exact threshold table is
   a COMPUTED calibration of the main term.
2. Bismut-Vasserot analytic torsion asymptotics for the geometric instance (section 5 (iii)): FROM MEMORY, not load-bearing (the
   abstract Theorem S is the K5 counter-model).
3. (Delta,Delta) = 2 - 2 g_n on a product-type level object (Theorem T'' remark (b)): PROVED for C x C, assumed for the level
   object; it only sharpens the jets threshold to g_n = o(n^{2/3}) and does not affect the Banaszczyk-route verdict.
4. Not done: a Lean statement of Theorem T' (the record's `hodge_index` abstract axiom set, project_rr_square_lean, would take
   the degree bound h^0 <= C_r + r log^+(1/lambda_1) with r = r_n and the affine evaluation degree; the countermodel would be
   Theorem S). Proposed for track telp or a later round; not required by the brief.
5. The window-coupling T = 2 pi e e^{2L} is a sampling heuristic used only to exhibit a coupling with N(T(n)) >= eta n.
6. bb's four checks: ball domain (Arb: the certified rows only), bound direction (Lemma 2.1 is an UPPER bound on h^0_theta;
   Lemma 2.2 a LOWER bound on deg; Theorem S's inequalities both directions, each certified), tail integrability (the theta
   tails are bounded explicitly in the script), split consistency (Case A/B, sub-cases B1/B2 exhaust).

## 9. Files

- sq1/growth/PREREG.md         md5 06a0446640a2fa39d0504b810ce3d4a4 (unchanged)
- sq1/growth/MEMO.md           (this file; rev2 after bb REVIEW_SQ1_GROWTH 91aa4562: wording edits 1-4 + Cor 3.1(iii); pre-edit copy memo_pre_bb_83ac31d1.md)
- sq1/growth/scripts/growth_calib.py   md5 785e29c9e647ddce4bdfa353e5a80c5b
- sq1/growth/out/growth_calib.json     md5 b9c3375b3e244e0cf89987d6f5a7ef13
Cost: 1 alphaXiv read (Bost ch. 2-3), one Arb run (< 1 CPU-min), no Lean, no subagents.

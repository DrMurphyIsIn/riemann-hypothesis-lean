# MEMO: SQ-1 track rr. Integral section lattices and Riemann-Roch on the cyclotomic configuration

2026-11-05. RULES.md 22f84669, PLAN.md 29e839d7 (v2.1, KT-SQ1 v2.1 in force), PREREG.md 6793dcb5 (written first, unchanged).
AI work; revised after bb REVIEW_SQ1_RR 8f8100de (R1-R5 applied; pre-edit copy MEMO_pre_bb_6fc19a5d.md). conjecture1_proved = False. Nothing here is progress on RH.
Labels as in RULES: PROVED (argument here), CITED-READ, CITED-RECORD (file:section), EXACT (integer identity checked in fmpz),
CERTIFIED (Arb balls, rigorous tail), COMPUTED (floating), FROM MEMORY.
Scripts: rr_1.py -> out/rr_1.txt (main), rr_2.py -> out/rr_2.txt (supplement). Single process, 256-bit Arb, ~12 CPU-min.

## 0. Verdict (what was asked, in order)

1. (W1) Lattices EXIST and are explicit; there are three families and they do different things:
   (L1) ambient H^0(P^1_Z, O(D)) with Arakelov metrics: on the degree-0 classes it is Z with norm exactly 1, for every D and every
        n (rank 1, PROVED + CERTIFIED), because in CH-hat^1(P^1_Z) every cyclotomic curve is a multiple of ONE class,
        C-hat_n = phi(n) H-hat (sharpens W2 5.1 "rank <= 2" to rank 1; PROVED, section 3);
   (L2) O(D)|_{Y_N} on the truncation curve Y_N = Spec Z[q]/(q^N - 1): the lattice sqrt(N) Z^N for every degree-0 D and every
        n (rank N, chi = -(N/2) log N constant in n; PROVED);
   (L3) structure lattices R_D = Z[q]/(prod Phi_n^{m_n}) of the (non-reduced) subscheme D, with the JET metric: integral Gram
        G_ij = sum_n sum_{k<m_n} C(i,k)C(j,k) c_n(i-j) (c_n = Ramanujan sum; PROVED, EXACT), rank deg D.
2. (W3) The cyclotomic Gram IS the quadratic term of an exact identity, with no anomaly and no fitted parameter:
   Theorem R (PROVED, EXACT on 1248 divisors):  deg R_D = h^0_theta(R_D) - h^1_theta(R_D) = -(1/2) (D, D + K)
   with (C_a,C_b) = log|Res(Phi_a,Phi_b)| (a != b), (C_n,C_n) = log|d_n| - phi(n) log lambda, (K, C_n) = phi(n) log lambda,
   lambda the archimedean scale of dq on the unit circle. (K + C_n).C_n = log|d_n| = deg omega_{Z[zeta_n]/Z} for every lambda:
   (K + C_n)|_{C_n} is the different (adjunction); K_lambda itself is the archimedean class phi(n) log lambda, 0 at lambda = 1.
   Content (any quadratic polynomial in m with no constant term is of the form -(1/2)(D,D+K)): (i) the cross terms are exactly
   the cyclotomic Gram = the gluing index of the configuration's structure orders; (ii) (K + C_n).C_n = log|d_n|.
   This is the ADJUNCTION half of surface RR (chi(O_D) = -(1/2) D.(D+K)).
   The He-shape identity chi(O(nD)) - chi(O) = (1/2)(nD, nD - K) with the cyclotomic Gram FAILS on every surface lattice available:
   on (L1) the left side is 0 for all n while (1/2) G(D,D) n^2 != 0 (witness D = C_2 - C_1: G(D,D) = -2 log 2), so no K helps;
   on (L2) chi is constant in n. Reason (PROVED, section 4.3): the surface quadratic term is the degree of the normal bundle, which
   is algebraically trivial on A^1_Z, so it is purely archimedean; with admissible metrics it is the rank-1 form, with the
   trivial metric it is 0, and no C^1 metric on the unit-circle fibre reproduces the cyclotomic cross terms (orbit-sum/Moebius
   argument, bb REVIEW_SQ1_RR 8f8100de; for merely continuous metrics the question is OPEN).
3. (W2) rank growth: (L1) r_n = 1, (L2) r_n = N, both with ZERO quadratic term; (L3) r_n = n deg D (linear; at lambda = 1 B_n = 0 and the K4
   sum is (1/2) n deg D log(n deg D) = o(n^2), so item 5 is MOOT: Theorem T then yields only (D,D)_1 >= 0 on effective D,
   trivial; for lambda != 1 the sum is Theta(n^2)) with chi(R_{nD}) = -(1/2) n^2 (D,D) - (1/2) n (D,K) (negative leading term,
   h^1-dominated; h^0_theta(R_{nD}) is bounded BELOW by log(1 + 2 e^{-pi #supp D(C)}) > 0 since 1 in R_{nD} has fixed norm:
   PREREG P6's "h^0 -> 0" is FALSIFIED, the rest of P6 confirmed). Degree-0 obstruction for ANY future surface: the bare
   cyclotomic Gram is indefinite on the degree-0 hyperplane (C_1 - C_2 + C_3 - C_6 has Q = 2 log(9/8) > 0, CERTIFIED), so by
   Theorem T itself no (W1)-(W4) object has it as pairing without a diagonal (archimedean self-intersection) shift; the shift
   needed grows on the computed range, s_N ~ 0.4 log N (COMPUTED, N <= 55440; unboundedness NOT proved, section 5.2), and with
   the jet diagonal the required scale is the jet row itself, lambda_N >~ N^{0.82} at N = 2520 with the ratio rising (COMPUTED):
   a window-by-window family, not one object (KT-SQ1 item 4).
KT-SQ1 v2.1 on this track's object: NO (item 4, resting on section 4.3 PROVED; item 5 moot; section 6). PREREG: P1-P5 confirmed, P6 partly falsified (above).

## 1. Setup

X = P^1_Z, the projective closure of A^1_Z = Spec Z[q]. C_n = Spec Z[zeta_n] = div(Phi_n), closed in P^1_Z (the roots of unity
do not meet q = infinity). Truncation at N: D = sum_{n|N} m_n C_n, f_D = prod Phi_n^{m_n}, deg D = sum m_n phi(n) (degree over
Spec Z = intersection with a vertical fibre). Y_N = Spec R_N, R_N = Z[q]/(q^N - 1) = union of the C_n, n | N (Wagner's q-W_N(Z),
CITED-RECORD W2 1.2). The cyclotomic Gram of the record is the finite intersection pairing on A^1_Z,
   G(a,b) = log #Z[q]/(Phi_a, Phi_b) = log|Res(Phi_a, Phi_b)| = phi(min(a,b)) log p if b/a = p^{+-k}, else 0 (a != b)
(W2 2.1, re-checked EXACT on all 1770 pairs a < b <= 60, rr_1 [0]). The record's Gram has no diagonal; the diagonal below is
what each lattice forces.
Bost's conventions (CITED-RECORD he/MEMO 2): for a Euclidean lattice E, h^0_theta(E) = log sum_{v in E} e^{-pi ||v||^2},
h^1_theta(E) = h^0_theta(E^v), h^0_theta - h^1_theta = deg E = -log covol(E) (Poisson). For a Hermitian module over O_K pushed to
Z, deg_{O_K} = deg_Z + (1/2) rk log|D_K| (He 2.2.1, CITED-RECORD he/MEMO 2).

## 2. The lattices (W1)

### 2.1 (L3) structure lattices with the jet metric (PROVED)

For D effective, R_D = Z[q]/(f_D) is a free Z-module of rank d = deg D with basis q^i, 0 <= i < d. R_D (x) C = C[q]/(f_D) =
(+)_{zeta in supp D(C)} C[q]/((q - zeta)^{m(zeta)}) is the space of jets, and the jet metric is
   ||x||^2 = sum_zeta sum_{k < m(zeta)} | lambda^{-k} x^{(k)}(zeta)/k! |^2 .
Lemma 2.1 (PROVED). At lambda = 1 the Gram matrix of {q^i} is integral: G_ij = sum_n sum_{k<m_n} C(i,k) C(j,k) c_n(i - j),
c_n(k) = sum_{d | gcd(n,k)} mu(n/d) d.  Proof: (q^i)^{(k)}(zeta)/k! = C(i,k) zeta^{i-k}; |zeta| = 1 gives conj(zeta)^{j-k} =
zeta^{k-j}; sum over the primitive n-th roots is the Ramanujan sum.  (Cross-checked against the confluent Vandermonde B^H B in
Arb on a random 15% of the 1248 divisors of [1]: all balls contain the integers.)
Lemma 2.2 (EXACT, n <= 12). R_{nC_1} = Z[q]/(q-1)^n is ISOMETRIC to Z^n: Gram = Pascal * Pascal^T, det Pascal = 1 (basis (q-1)^k).
Lemma 2.3 (PROVED). Y_N reduced: G = N * Id (sum_{n|N} c_n(k) = N [N | k]), so R_N = sqrt(N) Z^N, covol N^{N/2}, deg = -(N/2) log N.
The components: R_D sits in prod_n Z[q]/(Phi_n^{m_n}), each a filtered Z[zeta_n]-module (graded pieces Phi_n^k/Phi_n^{k+1} ~ Z[zeta_n]),
so these are the "Z[zeta_n]-modules with Hermitian norms" of the brief; the Hermitian norms come from the N points of Y_N(C)
and their jets, i.e. from the archimedean data of the configuration and ONE scale lambda.

### 2.2 (L1) ambient lattices and the class of the configuration (PROVED, CERTIFIED at sample points)

Arakelov Green function on P^1(C) with the Fubini-Study probability measure mu: g(w,z) = -log( |z-w|^2 / ((1+|z|^2)(1+|w|^2)) ) - 1,
dd^c g(w,.) = mu - delta_w, int g(w,z) dmu(z) = 0 (derivation: int log|z-w|^2 dmu(w) = log(1+|z|^2), int log(1+|w|^2) dmu = 1;
checked by quadrature to 1e-5 at three points, COMPUTED, rr_1 [3]). Admissible metric on O(C_n): -log||1_{C_n}||^2 = g_{C_n} =
sum_{zeta in C_n(C)} g(zeta, .), and C-hat_n = (C_n, g_{C_n}) in CH-hat^1(P^1_Z).
Lemma 2.4 (PROVED).  C-hat_n - phi(n) inf-hat - div-hat(Phi_n) = a(psi_n) with psi_n = sum_zeta g(zeta,z) + log|Phi_n(z)|^2
- phi(n) g(inf,z) = phi(n) log 2, a CONSTANT, because every root lies on the unit circle where 1 + |zeta|^2 = 2.  Hence
   C-hat_n = phi(n) H-hat,   H-hat := inf-hat + a(log 2),   in CH-hat^1(P^1_Z)   (div-hat of a rational function is 0).
CERTIFIED: psi_n(z) = phi(n) log 2 within 4e-11 at three random z for n = 1,2,3,4,6,12 (rr_1 [3]).
Consequences. (i) The Gram of the C-hat_n is phi(a) phi(b) H-hat^2: RANK ONE on the whole configuration (W2 5.1 said <= 2).
(ii) Every degree-0 class D is 0 in CH-hat^1(P^1_Z): O(D) = O with the generator f_D^{-1} of pointwise norm 1:
log||f_D^{-1}||^2(z) = deg D (1 - log 2 - log(1+|z|^2)) (CERTIFIED at random z for five D, rr_1 [3]). So
H^0(P^1_Z, O(nD)) = Z f_D^{-n}, a rank-1 lattice with norm 1, h^0_theta = log theta(1) = 0.0829015200310547 for all n, and
chi-hat(O(nD)) - chi-hat(O) = 0 for all n (He Thm 2.8 applied to the trivial Hermitian bundle).
(iii) For deg D = d > 0: H^0 = homogeneous forms of degree d, rank d + 1 (linear), the lattice of O(d) with the FS metric up to
the constant (e/2)^d: nothing cyclotomic survives in it.

### 2.3 (L2) restriction to the truncation curve (PROVED)

O(D)|_{Y_N} = R_N f_D^{-1} ~ R_N as a module (f_D is a global equation). With the admissible metrics, ||f_D^{-1}|| = 1 at every
root of unity when deg D = 0 (2.2 (ii)), so O(nD)|_{Y_N} = sqrt(N) Z^N for every n: rank N, deg = -(N/2) log N, constant in n.
For deg D != 0 the norms are rescaled by (e/2)^{deg D} pointwise: deg is AFFINE in n. No quadratic term in either case
(Y_N is a curve; deg of a line bundle on a curve is linear in the bundle).

## 3. Theorem R: the adjunction identity with the cyclotomic Gram (W3, the half that holds)

**Theorem R (PROVED).** For every effective D = sum m_n C_n and every lambda > 0,
   deg(R_D, jet_lambda) = -(1/2) [ sum_{a != b} m_a m_b G(a,b) + sum_n m_n^2 (log|d_n| - phi(n) log lambda) + sum_n m_n phi(n) log lambda ],
i.e. with (C_a,C_b) := G(a,b) (a != b), (C_n,C_n)_lambda := log|d_n| - phi(n) log lambda, (K_lambda, C_n) := phi(n) log lambda:
   chi(O_D) := h^0_theta(R_D) - h^1_theta(R_D) = -(1/2) (D, D + K_lambda).
Proof. covol(R_D)^2 = |det B|^2 with B the confluent Vandermonde matrix of the monomial basis at the jets (rows (zeta,k), entries
lambda^{-k} C(i,k) zeta^{i-k}); |det B| = prod_{zeta != zeta'} |zeta - zeta'|^{m(zeta) m(zeta')/2} * prod_zeta lambda^{-m(zeta)(m(zeta)-1)/2}
(confluent Vandermonde determinant). Pairs from different components give prod |Res(Phi_a,Phi_b)|^{m_a m_b}; pairs inside C_n give
|disc Phi_n|^{m_n^2} = |d_n|^{m_n^2}; the lambda-powers give lambda^{-phi(n) m_n(m_n-1)/2}. Take -log. The grouping into
-(1/2)[(D,D)_lambda + (D,K_lambda)] is the identity m^2 (log|d| - phi log lambda) + m phi log lambda = m^2 log|d| - phi m(m-1) log lambda.
Second proof of the off-diagonal part (CRT index): [prod_n Z[q]/(Phi_n^{m_n}) : R_D] = prod_{a<b} |Res(Phi_a^{m_a}, Phi_b^{m_b})|
= prod_{a<b} |Res(Phi_a,Phi_b)|^{m_a m_b}, the index of the "partial normalisation" that separates the components: the cyclotomic
Gram is the GLUING LENGTH of the configuration (the delta-invariant generalised to multiplicities), which is exactly what the
arithmetic genus of a plane curve with smooth branches sees (delta = sum_{i<j} C_i.C_j in the geometric case).
EXACT check (rr_1 [1]): det G = prod_{a<b} Res^{2 m_a m_b} * prod_n |d_n|^{m_n^2} on all 1248 divisors with n | N,
N in {2,3,4,6,8,12}, 0 <= m_n <= 3, deg D <= 12: 0 mismatches (PREREG P2 confirmed; falsifier F2 did not occur).
Adjunction reading. (K_lambda + C_n).C_n = log|d_n| = deg omega_{Z[zeta_n]/Z} for EVERY lambda: (K + C_n)|_{C_n} is the
different; K_lambda itself is the archimedean class with K_lambda.C_n = phi(n) log lambda, 0 at lambda = 1. What the identity
constrains (any quadratic polynomial in m without constant term can be written -(1/2)(D, D+K)): (i) the cross terms are exactly
the cyclotomic Gram, i.e. the gluing index; (ii) (K + C_n).C_n = log|d_n|. The only freedom is how log|d_n| splits between C_n^2 and K.C_n, and that split is the one
archimedean scale lambda of the conormal (= W2 5.1's "Delta^2 is a free metric constant", now with its exact role). At lambda = 1
(|dq| = |d theta| on the circle): K.C_n = 0 and C_n^2 = log|d_n|. Nothing is fitted; the identity holds for all lambda.
Weil normalisation (e_n = C_n / sqrt(phi(n)); EXACT for n <= 200, rr_2 [a]): e_n^2 = log|d_n|/phi(n) - log lambda
= log n - sum_{p|n} log p/(p-1) - log lambda. The intrinsic diagonal of the cyclotomic configuration is "log n minus the
Euler-factor defect at the primes of n"; the defect is the same local family as W2 3's sqrt(p/(p-1)) ramification step.

chi table (rr_1 [2]; h^0_theta CERTIFIED: Fincke-Pohst in Arb with exact integer leaf check, tail <= e^{-pi T/2}(1 + sqrt(2/mu))^d
with mu a rational lower bound on lambda_min certified by exact LDL^T; deg EXACT; h^1 = h^0 - deg; lambda = 1):

| D | rank | det G | deg = chi(O_D) | h^0_theta | h^1_theta |
|---|---|---|---|---|---|
| Y_2 = C_1 + C_2 | 2 | 4 | -0.693147 = -log 2 | 0.0074558562417344 | 0.700603 |
| Y_3 | 3 | 27 | -1.647918 = -(3/2) log 3 | 4.8415803515e-4 | 1.648403 |
| Y_4 | 4 | 256 | -2.772589 = -4 log 2 | 2.7898641558e-5 | 2.772617 |
| Y_6 | 6 | 46656 | -5.375278 = -3 log 6 | 7.8148945124e-8 | 5.375279 |
| Y_8 | 8 | 2^24 | -8.317766 = -12 log 2 | 1.9458490735e-10 | 8.317766 |
| Y_12 | 12 | 12^12 | -14.909440 = -6 log 12 | 1.0178763e-15 | 14.909440 |
| C_3 (= Z[zeta_3], Minkowski) | 2 | 3 | -0.549306 = -(1/2) log 3 | 0.011142387929827 | 0.560449 |
| C_5 | 4 | 125 | -2.414157 = -(3/2) log 5 | 3.5003059645e-5 | 2.414192 |
| C_12 | 4 | 144 | -2.484907 = -(1/2) log 144 | 4.1847670465e-5 | 2.484949 |
| 2C_1 | 2 | 1 | 0 | 0.16580304006211 (= 2 log theta(1)) | 0.165803 |
| 6C_1 | 6 | 1 | 0 | 0.49740912018633 (= 6 log theta(1)) | 0.497409 |
| 2C_1 + C_2 | 3 | 16 | -1.386294 = -2 log 2 | 0.0040576465370964 | 1.390352 |
| C_2 + C_4 | 3 | 16 | -1.386294 = -2 log 2 | 6.6629831463e-4 | 1.386961 |
| C_2 + C_3 | 3 | 3 | -0.549306 = -(1/2) log 3 | 0.094043907960882 | 0.643350 |
| 2C_3 | 4 | 81 | -2.197225 = -2 log 3 | 0.0037696589351988 | 2.200994 |
| 2(C_1+C_2) | 4 | 256 | -2.772589 = -4 log 2 | 0.0037418774659692 | 2.776331 |
| 4(C_1+C_2) | 8 | 2^32 | -11.090355 = -16 log 2 | 0.0037349028056252 | 11.094090 |
| 2 Y_6 | 12 | 6^24 | -21.501114 = -12 log 6 | 1.3024824357e-8 | 21.501114 |

Every deg equals -(1/2)(D, D + K_1) read off the Gram (e.g. 2C_1 + C_2: -(1/2)(2*2*1*log 2 + 0 + 0) = -2 log 2; C_2 + C_3: -(1/2)(0 + 0 + log 3);
2 Y_6: -(1/2)(4*(2 log 6 + ... ) ...) = -12 log 6 = 4 * deg Y_6). Code sanity (rr_1 [2]): for five lattices of rank <= 4 the dual theta
sum was enumerated directly and h^0_theta(R_D^v) overlaps h^0_theta(R_D) - deg to 1e-12 (Poisson, a theorem; this checks the code).
The h^0_theta values are tiny (R_D is far from unimodular) and the identity is carried by h^1_theta ~ -deg: the structure lattices
are h^1-dominated (section 5).

## 4. The He-shape test (W3, the half that fails)

### 4.1 Statement tested
   (He)   chi(nD) - chi(0) = (1/2) (nD, nD - K) + tau_n,  tau_n >= -O(n),  (.,.) = cyclotomic Gram (+ some diagonal), some K.

### 4.2 On the ambient lattices (L1): FAILS, no K (PROVED, CERTIFIED)
For degree-0 D, chi-hat(O(nD)) - chi-hat(O) = 0 for every n (2.2 (ii)). The right side is (1/2) n^2 G(D,D) - (1/2) n G(D,K) + tau_n.
D = C_2 - C_1: G(D,D) = -2 G(1,2) = -2 log 2 != 0, so the right side is -n^2 log 2 + O(n) with every K and every tau_n >= -O(n):
unbounded below, left side 0. Any diagonal c_n added to G changes G(D,D) by c_1 + c_2; a diagonal cannot be chosen to kill
G(D,D) for all degree-0 D simultaneously either (D = C_1 - C_2 + C_3 - C_6 needs c_1 + c_2 + c_3 + c_6 = -2 log(9/8),
D = C_4 - C_2 - C_1 needs c_1 + c_2 + c_4 = 2 log 2, D = C_3 - 2 C_1 needs 4 c_1 + c_3 = 4 log 3, ...: the diagonal would be
fitted class by class, and the identity would then say 0 = 0: KT-SQ1 item 4, posited). The quadratic parts differ as forms on
the degree-0 subspace: on (L1) the quadratic form is phi(a) phi(b) H-hat^2 (rank 1, zero on degree 0), the cyclotomic one is not.
Faltings/He RR holds on P^1_Z with the Arakelov pairing (He Thm 2.8, CITED-RECORD): the cyclotomic Gram is simply not in it.
This is W2 5.1's mirror cancellation in its sharpest form: C-hat_n = phi(n) H-hat.

### 4.3 Why: the quadratic term of a surface RR is the normal bundle, and on A^1_Z it is purely archimedean (PROVED)
Along 0 -> O((k-1)D) -> O(kD) -> O_D(kD) -> 0, chi(O(nD)) - chi(O) = sum_{k=1}^n chi(O_D(kD)), and on the curve D,
chi(O_D(kD)) = chi(O_D) + k deg N_D, N_D = O(D)|_D the Hermitian normal bundle. So
   chi(O(nD)) - chi(O) = (1/2) n(n+1) deg N_D + n chi(O_D) = (1/2) n^2 deg N_D - (1/2) n [ (D,D+K) - deg N_D ],
and the He shape holds iff deg N_D = (D,D). Theorem R supplies chi(O_D) = -(1/2)(D,D+K) with the cyclotomic Gram. The normal bundle
N_{C_n} = (Phi_n)/(Phi_n^2)^v is ALGEBRAICALLY TRIVIAL (Phi_n is a global equation; W2 2.1 for Delta), so deg N_D is purely
archimedean: N_{C_n} has the generator s dual to Phi_n, with jet-scale norm ||s||(zeta) = lambda/|Phi_n'(zeta)|, so
deg_{O_K} N_{C_n} = -sum_{zeta in C_n(C)} log ||s||(zeta) = log prod_zeta |Phi_n'(zeta)| - phi(n) log lambda = log|d_n| - phi(n) log lambda
= (C_n,C_n)_lambda (the diagonal of Theorem R is the normal-bundle degree, as adjunction demands), and for
a != b, deg_{O_K} O(C_a)|_{C_b} = G(a,b) - sum_{zeta in C_b(C)} log ||1_{C_a}||(zeta). For the cross terms to be G(a,b) for all b != a the
ORBIT SUMS must vanish: sum_{zeta in C_b(C)} log||1_{C_a}||(zeta) = 0 for every b != a (pointwise = 1 is sufficient, not
necessary; my first draft's density argument proved nothing, bb R2). bb's proof for a = 1 (REVIEW_SQ1_RR 8f8100de, CITED-RECORD):
write ||1_{C_1}||(z) = |z - 1| e^{u(z)}; since sum_{C_b} log|zeta - 1| = Lambda(b), the conditions read sum_{C_b} u(zeta) =
-Lambda(b) for all b >= 2, hence sum_{mu_N} u = u(1) - log N for all N. If u is C^1 then sum_k d(k)|u-hat(k)| < infinity, so
N sum_m u-hat(mN) = u(1) - log N, u-hat(0) = 0, and Moebius inversion (justified by that absolute convergence, with
sum mu(d)/d = 0, sum mu(d) log d/d = -1) gives u-hat(N) + u-hat(-N) = 1/N, contradicting sum |u-hat| < infinity. The formal
solution u = -log|1 - z| is the trivial metric, which does not vanish on C_1. So no C^1 metric (in particular no smooth
Arakelov-type metric) on O(C_1) gives G(1,b) = Lambda(b); for merely continuous metrics the Moebius step is unjustified: OPEN. With admissible metrics, -sum log||1_{C_a}|| = -G(a,b) + phi(a)phi(b)H-hat^2:
the mirror (W2 5.1). With the TRIVIAL metric (O(D) = O, ||f_D^{-1}|| = 1, the metric of 2.2 (ii) on degree 0), deg N_D = 0 and
chi(O(nD)) - chi(O) = n chi(O_D) is LINEAR in n: the quadratic term is 0 and the cyclotomic Gram survives only in the linear term
-(1/2) n (D, D+K). So on the configuration the cyclotomic Gram lives in chi(O_D) (gluing lengths, finite, canonical) and never in
deg N_D (archimedean, metric-dependent), and a He-shape identity with it as quadratic term requires an archimedean fibre on which
the cross terms G(a,b) are NORMAL-BUNDLE data. That is the radial completion track habiro is building; the torsion circle cannot
do it (the reason is a theorem about C^1 metrics, bb's proof above, not a window computation).

### 4.4 On (L2): FAILS (no quadratic term; 2.3). On the formal completion along Y_N: no finite-rank sections (W1 fails)
The (q^N - 1)-adic completion of Z[q] has H^0(O(D)) of infinite Z-rank for every D; the only finite lattices on the completion are
the curve lattices (L2)/(L3) at finite thickness, which is (L3) with m_n = k for all n | N: R_{k Y_N}, rank kN, chi = -(1/2) k^2 (Y_N,Y_N) - ...
= k^2 * (-(N/2) log N) (Theorem R with Y_N: (Y_N, Y_N + K) = N log N since disc(q^N - 1) = N^N). PREREG P4 confirmed.

## 5. Rank growth (W2), for track growth (numbers only; nothing sent)

### 5.1 The three families
| lattice | rank r_n | chi(nD) | quadratic term | leading sign |
|---|---|---|---|---|
| (L1) H^0(P^1_Z, O(nD)), deg D = 0 | 1 | 0 | none | - |
| (L1), deg D = d > 0 | nd + 1 | Faltings on O(nd) | (1/2) n^2 d^2 H-hat^2 (rank-1 form) | + |
| (L2) O(nD)\|_{Y_N} | N | -(N/2) log N (deg D = 0) | none | - |
| (L3) R_{nD}, D effective | n deg D | -(1/2) n^2 (D,D)_lambda - (1/2) n (D,K_lambda) | cyclotomic Gram | NEGATIVE |
(L3) numbers (rr_1 [5], CERTIFIED): D = C_1 + C_2: deg R_{nD} = -n^2 log 2 exactly for n = 1..6 (rank 2n); D = Y_6: -3 n^2 log 6
(rank 6n). h^0_theta(R_{nD}) does NOT tend to 0: for D = C_1 it is n log theta(1) (R_{nC_1} = Z^n, Lemma 2.2); for D = C_1 + C_2 it
converges to 0.0037349 = log(1 + 2e^{-2 pi} + ...) because the constant 1 has jet norm #supp D(C) for every n. PREREG P6's
"h^0 -> 0" is FALSIFIED; its rank, chi and sign claims hold. Against KT-SQ1 item 5 (K4): r_n = n deg D and B_n >= b > 0 give
r_n n B_n = Theta(n^2), not o(n^2): (L3) FAILS the growth version at the boundary; (L1)/(L2) pass (W2) with nothing to prove.

### 5.2 The degree-0 obstruction to ANY surface with the cyclotomic pairing (PROVED + CERTIFIED + COMPUTED)
Theorem T concludes (M,M) <= 0 for every degree-0 class of an object with (W1)-(W4). The bare cyclotomic Gram (zero diagonal)
has, on the degree-0 hyperplane sum m_n phi(n) = 0 of the truncation {n | 6}:
   Q(C_1 - C_2 + C_3 - C_6) = 2 (2 log 3 - 3 log 2) = 2 log(9/8) = 0.235566071313 > 0 (CERTIFIED, rr_1 [4]),
and this class embeds in every truncation with 6 | N and every window {1..N}, N >= 6. Hence (PROVED): no object satisfying
(W1)-(W4) has the bare cyclotomic Gram as its pairing on any truncation with 6 | N. A diagonal c_n (archimedean self-intersections)
is REQUIRED, and it must make the form <= 0 on degree 0. In the Weil normalisation (e_n = C_n/sqrt(phi n)) with a uniform diagonal
-s, the minimal s is s_N = lambda_max of the degree-0 restriction (COMPUTED, numpy; witnesses with Q > 0 CERTIFIED up to N = 360):

| truncation N | 6 | 12 | 24 | 30 | 60 | 120 | 360 | 720 | 2520 |
|---|---|---|---|---|---|---|---|---|---|
| s_N (zero diag) | 0.084 | 0.469 | 0.835 | 0.888 | 1.383 | 1.770 | 2.370 | 2.707 | 3.314 |
| s_N / log N | 0.047 | 0.19 | 0.26 | 0.26 | 0.34 | 0.37 | 0.40 | 0.41 | 0.42 |
| s_N with the jet diagonal log\|d_n\|/phi(n) added | 0.41 | 1.10 | 1.79 | 2.01 | 2.71 | 3.40 | 4.50 | 5.19 | 6.45 |
| window {1..N}: s_N (zero diag) | 0.566 (6) | 1.089 (12) | 1.660 (24) | 2.325 (48) | 3.043 (100) | 3.749 (200) | | | |

Larger truncations (rr_2 [c], COMPUTED): N = 5040: s_N = 3.636 (0.427 log N); 27720: 4.258 (0.416); 55440: 4.563 (0.418);
the ratio s_N / log N is flat at 0.41-0.43 from N = 720 on (further rows in out/rr_2.txt). s_N GROWS on the computed range
(COMPUTED; unboundedness is NOT proved by a finite range, bb R5; PREREG P5's "unbounded" clause is supported only on N <= 55440;
the rate is ~0.42 log N on truncations and ~0.7 log N on windows, below the
"at least log N" wording of P5, which was too strong; whether s_N/log N stays at 0.42 or saturates beyond 55440 is open). Read in lambda: the jet diagonal is
log|d_n|/phi(n) - log lambda with ONE lambda, so the uniform shift is -log lambda and the exact requirement is log lambda_N =
the jet row of the table (lambda_max of the degree-0 restriction of G_e + J): 0.41, 1.10, 1.79, 2.71, 3.40, 4.50, 6.45 at
N = 6, 12, 24, 60, 120, 360, 2520, ratio log lambda_N / log N = 0.23, 0.44, 0.56, 0.66, 0.71, 0.76, 0.82 and rising, i.e.
lambda_N >~ N^{0.82} at N = 2520 (COMPUTED; bb recomputed both rows). (s_N + max_n log|d_n|/phi(n), my first bound, is only an
UPPER bound since lambda_max(A + J) <= lambda_max(A) + max J, bb R3.) So the archimedean normal scale must grow with the truncation. For track growth: whatever square carries
the cyclotomic finite part, its archimedean diagonal at level N is forced to grow with the level (log lambda_N >= 0.82 log N at
N = 2520, ratio rising, COMPUTED), so it is a level-dependent family unless that growth is derived (KT-SQ1 item 4: ONE object). This matches W2 4.5 (Habiro shift plateaus near
0.34 for the smeared windows; the unsmeared Hodge threshold runs to -142 at N = 200 with fibres (1,n)): the two are different
normalisations of the same indefiniteness.

### 5.3 K1 and K4 data per lattice family (lead's request; PLAN v2.1 items 4 and 5)
K1 (archimedean data fixed by the geometry, nothing fitted). (L1): the Arakelov-FS Green function is canonical (dd^c g = mu - delta,
int g mu = 0); no parameter. (L2): the same metrics; no parameter. (L3): the jet metric has ONE parameter, the scale lambda of dq
on the unit circle; Theorem R holds for every lambda, K and C_n^2 move together with (K + C_n).C_n = log|d_n| fixed; nothing is
fitted to R or zeros (no L-function enters). lambda = 1 is the coordinate scale |dq| = |d theta|; any other value is POSITED, and
section 5.2 shows a Hodge-compatible diagonal would need lambda_N >~ N^{0.82} at N = 2520 (rising), level-dependent: that
choice would be posited.
K4 (r_n, A_n, B_n, log C_7(n), tau_n, J_n), evaluation on the diagonal C_1 (P = C_1, K_1 = Q) and on the other components:
| family | r_n | B_n = max_j \|deg P_j^* M\| | A_n | log C_7(n) | tau_n | pieces J_n (T4') |
|---|---|---|---|---|---|---|
| (L1), deg D = 0 | 1 | 0 (f_D^{-n} has norm 1 on every C_j) | 0 | 0 (sup = L^2 = 1) | 0 (He Thm 2.8 on the trivial bundle: every term 0) | 1 |
| (L2) | N | 0 | 0 | 0 (ev = one coordinate of sqrt(N) Z^N) | relative to the cyclotomic Gram: -(1/2) n^2 (D,D)_cyc + O(n); for (D,D)_cyc > 0 this is < -o(n^2): anomaly FAILS | N |
| (L3) R_{nD}, D effective | n deg D | deg D \|log lambda\| (jet pieces have degrees k log lambda, k <= n deg D) | 0 | 0 (jets are coordinates of the jet norm) | 0 exactly (Theorem R) | n deg D (all jets at all components) |
K4 sum for (L3): r_n (n B_n + A_n + log C_7) + (r_n/2) log r_n = (deg D)^2 \|log lambda\| n^2 + (1/2) n deg D log(n deg D): o(n^2) iff
lambda = 1 (B_n = 0, the case PLAN item 5 says does not force r_n = o(n)); but the RR quadratic term is then -(1/2)(D,D)_1 <= 0 for
every effective D (it is a sum of lengths and discriminants), so Theorem T concludes nothing beyond (D,D)_1 >= 0, which is
trivial; degree-0 classes are not effective and have no R_D: at lambda = 1 item 5 is MOOT, not failed (bb R4). (T4') pieces
J_n = n deg D grow linearly; per bb, growth's Lemma 3.2 says J_n growth is harmless for T', so this is noted, not used.
(L1)/(L2) meet every K4 bound with everything equal to 0 because their pairing on degree 0 is 0.

## 6. KT-SQ1 v2.1 on the object of this track (R_D with Theorem R, the only new positive)

0 exact statement: yes (sections 1-3). 1 labels: Theorem R PROVED, checks EXACT/CERTIFIED; He Thm 2.8 and Bost CITED-RECORD via
he/MEMO (not re-read this session). 2 (alpha): the truncation is noetherian; the limit over N is the Habiro completion (W2 1.2);
every prime is met by two components in any truncation with p | N (G(1,p) = log p): yes in the limit. 3 (beta): the C_n carry
classes: yes. 4 (gamma): finite part = resultants (Euler data, no R); archimedean part = jet scale lambda, fixed by the geometry up
to lambda; but Theorem R is a CURVE identity (adjunction), and the surface pairing it would feed does not exist on the configuration
(4.3): item 4 is not met by a surface pairing. 5: at lambda = 1 (L3) meets the K4 sum (o(n^2)) but Theorem T then yields only the trivial (D,D)_1 >= 0; (L1)/(L2)
have no quadratic term: MOOT. 6: vacuous (PREREG K3 clause; no L-function enters). 7: no collapse (nothing is read off R). 8: bb PASS on the NO (REVIEW_SQ1_RR 8f8100de).  Verdict NO (item 4, on 4.3).
Early stop (b) does not apply (nothing here is R by definition). Nothing here is progress on RH.

## 7. PREREG scorecard
P1 EXACT (1248 Grams integral, Arb cross-check). P2 EXACT (0 mismatches). P3 PROVED + CERTIFIED (psi_n = phi(n) log 2; generator
norm 1; h^0 = log theta(1)). P4 PROVED (4.3-4.4). P5: indefiniteness CERTIFIED; s_N growing on the computed range (COMPUTED), unboundedness NOT proved, rate ~0.42 log N
(the ">= log N" wording was too strong). P6: ranks and chi EXACT, sign confirmed; "h^0_theta -> 0" FALSIFIED (bounded below by the
constants' theta). No PREREG_AMEND needed; the falsified sub-claim is reported, not repaired.

## 8. What is new relative to the record, in one paragraph
W2 5.1 recorded "rank <= 2" and "Delta^2 is a free metric constant"; this memo sharpens the first to C-hat_n = phi(n) H-hat (rank 1,
all degree-0 cyclotomic classes vanish in CH-hat^1(P^1_Z)) and gives the second its exact role: the cyclotomic Gram is the quadratic
form of the arithmetic genus of the truncations, deg R_D = -(1/2)(D, D + K) with (K + C_n)|_{C_n} the different, K_lambda archimedean (0 at lambda = 1) and one scale lambda
(Theorem R, PROVED, EXACT on 1248 cases), and it is NOT the normal-bundle form of any C^1 archimedean metric on the circle
(4.3, bb's orbit-sum proof; continuous metrics open). So on the cyclotomic configuration (W3) holds in its adjunction half and fails in its surface half, (W1) holds, (W2) is moot
at lambda = 1 and holds only where the pairing is zero, and the degree-0 indefiniteness forces a level-dependent archimedean
diagonal (5.2). For track
growth the usable numbers are: r_n = 1 (L1), N (L2), n deg D (L3); s_N ~ 0.42 log N on N <= 55440 (COMPUTED); lambda_N >~ N^{0.82} at N = 2520, rising.

## 9. Files
sq1/rr/PREREG.md (6793dcb5, unchanged), rr_1.py, rr_2.py, out/rr_1.txt, out/rr_1.err (empty), out/rr_2.txt, MEMO.md.
Cost: ~12 CPU-min (rr_1) + ~15 CPU-min (rr_2 to N = 55440), one process, no Lean, no subagents, no reads outside the internal tree.
rr_2 is still running (N = 720720 truncation, windows to 800) at the time of this memo; if it lands, its rows go into a dated
addendum ADDENDUM_rr2.md, not into this file.

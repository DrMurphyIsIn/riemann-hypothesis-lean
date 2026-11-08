# MEMO: track "he" (next1104 step 5). Mattuck-Tate on He's theta-RR for an arithmetic surface

2026-11-04. Theory only (no code, no Lean). AI work, unaudited. conjecture1_proved = False; nothing here is progress on RH.
PREREG.md md5 32c18e20 (written before this memo; unchanged).

Labels: PROVED (argument written here, unaudited); CITED-READ (read at source this session, location given); CITED-RECORD
(file:section in the internal tree); FROM MEMORY (not load-bearing unless flagged otherwise).

## 0. Verdict

Outcome (i), inequality form. The Mattuck-Tate/Grothendieck proof goes through for f: X -> Spec O_K once the geometric
vanishing lemma is replaced by a lattice bound at BOUNDED RANK (Bost Cor 3.1.2 + scaling = He Prop 2.1(i)) and the geometric
effectivity "D effective => D.H >= 0" is replaced by the product formula on a horizontal curve (Bost's filter, ff1/B 3.4).
A second, cheaper closure (section 4 (delta), Lemma 4.1; added after esc1's input via the lead) uses Bost-Charles's filtration
by vanishing order along one horizontal curve (2206.14242 Thm 8.2.2 / Prop 1.4.1) with Bost's subadditivity and the rank-one
Riemann bound h^0_theta <= 1 + deg^+: at most 2g-1 graded pieces, each O(n), against RR's n^2 (M,M)/2.
Neither Neron-Tate heights nor Zariski's lemma is used. PREREG P1 (the LITERAL transcription fails at effectivity) is
confirmed; PREREG P2 (the bounded-rank substitute closes it) is confirmed; PREREG P3 (vertical case not needed separately) is
confirmed. None of the falsifiers F1-F6 occurred. One analytic input is FROM MEMORY (S3, analytic torsion bounded above on a
flat family); it is flagged, and the weak form needed is stated.

What it proves: for a Hermitian line bundle M on X with deg M_K = 0, (M, M) <= 0 (Faltings-Hriljac / Yuan-Zhang Thm 1.1, n = 1,
inequality only; the equality case is NOT obtained). This is a known theorem; the content of the test is the MECHANISM: the
sign is supplied by (bounded rank) + (Banaszczyk's lattice bound) + (product formula), not by heights or fibres.

## 1. Sources read this session

- He, 2512.01811 v1 (CITED-READ, full text): Def 2.5 (p. 7), Rem 2.6 and (2.7) (p. 8), Prop 2.1 (p. 6), Prop 2.7 (p. 8),
  Thm 1.1 = Thm 2.8 (pp. 2, 9), Prop 3.1 (p. 9), Thm 1.3 = Thm 3.5 (pp. 2, 11). Thm 2.8 is deduced from Faltings/Deligne/
  Gillet-Soule RR (2.4) and Prop 2.7; the only He-specific input used below is the DEFINITION of h^1_X (Def 2.5) and (2.7).
- Bost, 1512.08946 v2 (CITED-READ): (2.2.1)-(2.2.3) p. 13; (2.2.5)-(2.2.6) pp. 13-14; Prop 2.3.1 and (2.3.1)-(2.3.2) p. 14;
  Prop 2.3.2 (monotonicity) p. 14; (2.6.1)-(2.6.3) pp. 19-20; Prop 2.6.2 and (2.6.4)-(2.6.6) p. 21; Prop 2.7.1 (2.7.4)-(2.7.5)
  p. 23; Prop 2.7.2-2.7.3 p. 24; Prop 2.8.1 p. 25; Thm 3.1.1 and Cor 3.1.2 p. 30; Thm 10.3.2 (10.3.3)-(10.3.4) p. 186.
- Bost-Charles, 2206.14242 v2 (CITED-READ, added after esc1's input via the lead): Prop 1.4.1 and (1.4.2)-(1.4.7) p. 11 (the
  geometric filtration by vanishing order along C, graded pieces of dimension <= (1 + deg M|_C - i deg N_C V)^+); Thm 8.2.2
  (8.2.1)-(8.2.3) p. 127 (asymptotic theta-vanishing (8.2.2) when deg P^*M < 0; the limsup bound (8.2.3)); its proof reference
  to Bost 10.7.1/10.7.4 and Lemma 10.7.2 (Schwarz lemma 10.5.5), pp. 127-128; Prop 8.2.6 and (8.2.9)-(8.2.11) pp. 130-131
  (Hodge-index-shaped L.L <= (alpha^*L.(P,g))^2 / deg N_P for nef and big L, from (8.2.3) + arithmetic Hilbert-Samuel).
- Record: dq1/Z5/memo.md 2.5, 4.2-4.3 (CITED-RECORD); ff1/B/ingredients.md 3.4 (CITED-RECORD); review_1104/SCOUT.md 1 rank 2
  (CITED-RECORD); dq1/M1/memo.md 9 and memory project_rr_square_lean (CITED-RECORD): the Lean `hodge_index` abstract axioms
  (deg, eff, compat, RR index + Serre, h1 >= 0) + degree bound h0 <= beta(deg), and `countermodel` without the degree bound.
- Faltings, Calculus on arithmetic surfaces (1984): NOT available (not indexed); its proof route for Hodge index is FROM MEMORY
  only (section 9).

## 2. Setup and conventions (He's and Bost's, as read)

K a number field, O = O_K, d = [K:Q]. f: X -> Spec O a regular arithmetic surface, generic fibre X_K smooth geometrically
connected of genus g. omega = omega_{X/Z} with the Arakelov metric (He fixes this). For a Hermitian line bundle L on X:

  h^0_X(L) = h^0_theta(f_* L),      h^2_X(L) = h^0_theta(f_*(omega (x) L^v)),
  h^1_X(L) = h^0_O(omega_O (x) (f_*L)^v) + h^0_O(f_*(omega_{X/O} (x) L^v)^v)
             + (1/2)(deg det H^1(X,L)_t + deg det H^1(X, omega (x) L^v)_t)                        [He Def 2.5]
           = h^1_theta(f_*L) + h^1_theta(f_*(omega (x) L^v)) + (1/2)(log #H^1(X,L)_t + log #H^1(X, omega (x) L^v)_t),

the second line by Bost (2.2.5) h^1_theta(E) = h^0_theta(E^v (x) omega_{O/Z}) and omega_X = omega_{X/O} (x) f^* omega_O (He
Rem 2.6, Prop 2.7 proof), and by He 2.2.1: -log(covol F / #F_t) = deg det F - rk F log sqrt|D_K|, so for a torsion module
deg det F_t = log #F_t >= 0. chi_X = h^0_X - h^1_X + h^2_X. He (2.7): chi_X(L) = chi_O(f_*L) + chi_O(f_*(omega (x) L^v))
- (1/2)(torsion logs).

He Thm 2.8 (= 1.1):  chi_X(L) + (1/2) log det Delta_{L_inf} = (1/2)(L, L (x) omega^v) + chi_X(O_X) + (1/2) log det Delta_{O_inf},
with ( , ) the Arakelov pairing and det Delta_{L_v} = exp(-zeta'_{L_v}(0)) the analytic torsion of L_v on X_v(C) (He 2.1.2).

Bost: for a Euclidean lattice E of rank r >= 1, h^0_theta(E) = log sum_{v in E} e^{-pi ||v||^2} > 0 (Prop 2.3.1);
h^0_theta - h^1_theta = deg (2.2.3); theta_E(t) = t^{-r/2} covol(E)^{-1} theta_{E^v}(1/t) (2.6.1);
Cor 3.1.2: lambda_1(E) >= 1 => h^0_theta(E) <= -log(1 - 1/2pi) + (r/2) log r =: C_r.
For a Hermitian vector bundle over O_K, h^i_theta is that of the direct image to Z (2.2.4).

## 3. The proof attempt, step by step

Hypothesis: M a Hermitian line bundle on X with deg M_K = 0. Suppose (M, M) > 0; derive a contradiction.

**S0. Reduction to an admissible metric. PROVED (elementary).**
Any smooth metric on M_v differs from an admissible one (c_1 = deg(M_K) mu_Ar = 0, i.e. flat unitary) by e^{-phi},
phi smooth real, since c_1(M_v, h) is exact with integral 0. Writing M_phi = M_adm (x) (O_X, e^{-phi}):
(M_phi, M_phi) = (M_adm, M_adm) + 2 int phi c_1(M_adm) + ((O, e^{-phi}))^2 = (M_adm, M_adm) - (positive const) int dphi ^ d^c phi
<= (M_adm, M_adm), the middle term vanishing because c_1(M_adm) = 0 and the last being minus a Dirichlet energy (Z5 2.5 quoting
YZ p. 14, CITED-RECORD; the Dirichlet-energy sign is elementary). So it suffices to prove (M_adm)^2 <= 0. From now on M is
admissible: M_v and all M^n_v are flat unitary line bundles of degree 0 on X_v(C). (This step is NOT the Hodge index for the
archimedean part; it is the trivial half of it, Dirichlet energy >= 0.)

**S1. RR for M^n. CITED-READ (He Thm 2.8) + bilinearity.**
(M^n, M^n (x) omega^v) = n^2 (M,M) - n (M, omega). Hence for every n >= 1
  chi_X(M^n) = (1/2) n^2 (M,M) - (1/2) n (M, omega) + chi_X(O_X) + (1/2) log det Delta_{O_inf} - (1/2) log det Delta_{M^n_inf}.
(F6 of PREREG does not occur: Thm 2.8 is stated for any Hermitian line bundle with omega Arakelov-metrized.)

**S2. Positivity: h^1_X >= 0, hence chi_X <= h^0_X + h^2_X. PROVED from the definitions.**
By section 2, h^1_X(L) is a sum of two h^1_theta (>= 0, Bost Prop 2.3.1) and two halves of log # of finite groups (>= 0).
So chi_X(M^n) <= h^0_theta(E_n) + h^0_theta(E'_n), where
  E_n := f_* M^n,   E'_n := f_*(omega_X (x) M^{-n})    (Hermitian vector bundles over O with the L^2 metrics).
(F1 of PREREG does not occur. This is the arithmetic "h^1 >= 0" of the geometric proof; it is Bost's Riemann inequality
(2.3.1) in disguise, see section 4 (gamma).)

**S3. Analytic torsion bounded above along the flat family. FROM MEMORY (flagged; not read at source).**
Claim: there is C_3 with log det Delta_{M^n_v} <= C_3 for all n and all v | inf. Reason: M^n_v ranges in the compact torus
Pic^0(X_v(C)) with its flat unitary metrics; the Laplacians Delta_L = dbar^* dbar on Omega^{0,0}(L) form a smooth family in
L; for L non-trivial ker Delta_L = H^0(L) = 0 and det Delta_L is continuous in L; as L -> O, det Delta_L = mu_1(L) det'(...)
-> 0 (the smallest eigenvalue tends to 0 while the rest tends to det' Delta_O, finite); at L = O He's zeta-function is over the
non-zero spectrum and det' Delta_O is finite. So sup_{Pic^0} det Delta_L < inf. Equivalent standard form: the Quillen metric
is smooth over Pic^0 (Quillen 1985 / Bismut-Gillet-Soule), and det Delta_L = ||.||^2_{L^2} / ||.||^2_Q on det RGamma.
WEAK FORM SUFFICIENT for everything below: log det Delta_{M^n_inf} <= eps n^2 + O(n) for some eps < (M,M). (PREREG F3 does not
occur to my knowledge; this is the only step of the proof not verified at source this session.)

**S4. The growth inequality. PROVED from S1-S3.**
There are constants A, B (A = (1/2)|(M, omega)|, B = -chi_X(O_X) - (1/2) log det Delta_{O_inf} + (1/2) sum_v C_3) with, for
all n >= 1,
  (G_n)   h^0_theta(E_n) + h^0_theta(E'_n) >= (1/2) n^2 (M,M) - A n - B.
If (M,M) > 0 the right side -> +inf quadratically.

**S5. Bounded rank. PROVED (RR on the generic fibre).**
f_* commutes with the flat base change to K, so rk_O E_n = h^0(X_K, M_K^n) and rk_O E'_n = h^0(X_K, omega_{X_K} (x) M_K^{-n}).
A degree-0 line bundle on a curve has h^0 <= 1; a degree-(2g-2) line bundle has h^0 <= g. Hence, as Euclidean lattices
(direct images to Z), rk E_n <= d and rk E'_n <= g d. Put r := max(1, g) d. (PREREG F2 does not occur.) This is the ONLY
place where "deg M_K = 0" is used, and the only place where "Spec O_K is the base" (proper fibres, finite h^0) is used.
Contrast: for deg M_K > 0, rk E_n ~ n d deg M_K -> inf and the theta-growth n^2 (M,M)/2 of Bost Thm 10.3.2 (10.3.3)
(CITED-READ p. 186) is carried by rank growth with no short vector; the argument below then correctly concludes nothing.

**S6. Quantitative effectivity at bounded rank: a huge h^0_theta forces an exponentially short vector. PROVED (from Bost).**
Lemma 6.1. For a Euclidean lattice E of rank r >= 1 with first minimum lambda_1 = lambda_1(E):
  h^0_theta(E) <= C_r + r log^+(1 / lambda_1),   C_r = -log(1 - 1/2pi) + (r/2) log r.
Proof. If lambda_1 >= 1 this is Bost Cor 3.1.2 (CITED-READ p. 30; via Banaszczyk, Thm 3.1.1 (3.1.2)). If lambda_1 < 1,
put t' := lambda_1^{-2} > 1. By (2.6.1) and the monotonicity of theta_{E^v} in its argument, for 1 <= t': theta_E(1) =
covol^{-1} theta_{E^v}(1) <= covol^{-1} theta_{E^v}(1/t') = t'^{r/2} theta_E(t'). And theta_E(t') = theta of E with norms
scaled by 1/lambda_1, whose first minimum is 1, so log theta_E(t') <= C_r. Hence h^0_theta(E) <= (r/2) log t' + C_r =
r log(1/lambda_1) + C_r.  (This is Bost (2.3.12) and He Prop 2.1(i) [Groenewegen Prop 5.4], CITED-READ p. 6, in the form
needed.)  For E = 0, h^0_theta = 0.
Consequence. By (G_n), for each n one of F_n in {E_n, E'_n} has h^0_theta(F_n) >= (1/4) n^2 (M,M) - (A n + B)/2, so by Lemma 6.1
(and rk F_n <= r, F_n != 0 for n large)
  (Q_n)   lambda_1(F_n) <= exp( - n^2 (M,M)/(4 r) + (A n + B + 2 C_r)/(2 r) ).
Let s_n in F_n be a vector attaining lambda_1(F_n): a NONZERO global section of N_n := M^n (if F_n = E_n) or N_n := omega_X (x)
M^{-n} (if F_n = E'_n), with sum_{v|inf} eps_v ||s_n||^2_{L^2, v} <= lambda_1(F_n)^2, hence ||s_n||_{L^2,v} <= lambda_1(F_n)
for every v.
This is the substitute for "h^0(nD) > 0 => nD effective": theta-growth at bounded rank is converted into an honest integral
section of doubly-exponentially small size.

**S7. Sup-norm versus L^2-norm, uniformly in n. PROVED (sketch, elementary).**
M_v is flat unitary (S0). Cover X_v(C) by finitely many coordinate discs D_i; on each, M_v^{+-n} has a flat unitary frame
e_i^{(+-n)}, so a section of N_n reads s = phi(z) (dz)^a (x) e with a in {0,1} and ||s||^2(z) = |phi(z)|^2 ||dz||_Ar^{2a}.
The sub-mean-value inequality for the holomorphic phi on a smaller disc, with ||dz||_Ar bounded above and below on the compact
D_i, gives ||s||_{sup,v} <= C_7 ||s||_{L^2,v} with C_7 depending on the cover and the Arakelov metric only, not on n.
(PREREG F4 does not occur.) [For a non-flat metric one would use Gromov's inequality, polynomial in n; also sufficient.]

**S8. The sign: the product formula on a horizontal curve. PROVED (standard).**
Choose closed points P_1, ..., P_J of X_K with J = max(1, 2g-1), K_j := K(P_j), and let P_j : Spec O_{K_j} -> X be the
closures (horizontal curves). For a Hermitian line bundle N on X, P_j^* N is a Hermitian line bundle over O_{K_j}, P_j^* is
additive, so
  deg P_j^* N_n = a_j - n b_j   with a_j = deg P_j^* omega_X or 0, b_j = -+ deg P_j^* M:   affine-linear in n.
A nonzero section s_n of N_n restricts to a nonzero element of P_j^* N_n for some j: if N_n = M^n, s_n is nowhere zero on
X_K (a nonzero section of a degree-0 bundle on a curve); if N_n = omega (x) M^{-n}, s_n vanishes at <= 2g-2 points of X_K and
J = 2g-1 > 2g-2. For that j, t := s_n|_{P_j} != 0 and, for every w | inf of K_j, ||t||_w = ||s_n(P_{j,w})||_{v} <= ||s_n||_{sup,v}
<= C_7 lambda_1(F_n). The Arakelov degree of a Hermitian line bundle Lambda over O_{K_j} with a nonzero t is
  deg Lambda = log #(Lambda / O_{K_j} t) - sum_{w|inf} eps_w log ||t||_w >= - sum_{w|inf} eps_w log ||t||_w
(Bost 1.3; this is the product-formula effectivity of ff1/B 3.4, "f in Q^x with |f|_v <= e^{D_v} for all v forces deg D >= 0",
CITED-RECORD). Therefore, with (Q_n),
  a_j - n b_j = deg P_j^* N_n >= -[K_j:Q] (log C_7 + log lambda_1(F_n)) >= [K_j:Q] ( n^2 (M,M)/(4 r) - O(n) ).
The left side is O(n), the right side -> +inf quadratically (there are finitely many j, so some j recurs infinitely often).
Contradiction. Hence (M, M) <= 0.  QED (inequality).
(PREREG F5 does not occur. No ample or nef class H is used; both branches E_n and E'_n are handled by the same inequality,
which has no sign hypothesis on (N_n, H).)

**S9. Classical form. PROVED from S8.**
If H is a Hermitian line bundle with deg H_K = h > 0 and (H,H) >= 0 (e.g. arithmetically ample) and (D, H) = 0, put
D' = D - (deg D_K / h) H: deg D'_K = 0, so (D',D') <= 0, and (D',D') = (D,D) + (deg D_K / h)^2 (H,H) >= (D,D). So (D,D) <= 0.

## 4. Where the literal transcription fails, and the three substitutes (PREREG P1; the brief's list)

Literal Mattuck-Tate uses: (V) h^0(nD) = 0 for D.H < 0; (E) h^0(nD) > 0 => nD effective => nD.H >= 0. With theta invariants:
(V) is FALSE as stated: h^2_X(M^n) = h^0_theta(E'_n) > 0 for all n when g >= 2 (rank g-1 >= 1, Bost Prop 2.3.1); and (E) is
EMPTY: h^0_theta > 0 says nothing. SCOUT's prediction and ff1/B 3.4's warning are confirmed at the literal level.

(alpha) He Prop 2.1(ii) (= Bost Prop 2.7.1): h^0_theta(L) <= 3^d (1 - 1/2pi) e^{-pi d e^{-2 deg L / d}} for a Hermitian LINE
bundle over O_K of degree <= 0 ("almost effective with error term"). As a degree statement it BREAKS: E'_n has O-rank g-1
(>= 2 for g >= 3), and its degree is not known a priori: deg E'_n is what RR computes, i.e. the unknown. Used as a bound on a
rank-1 piece it gives nothing uniform. What survives is its first-minimum form (Bost Prop 2.6.2 / Cor 3.1.2 for arbitrary
rank), which is Lemma 6.1: the substitute works in the lambda_1 form, not in the degree form.
(beta) Limiting over L^n with the n^2 term: this is the route taken (S4-S8). It is NOT an error-term argument: the n^2
growth at bounded rank produces a single short vector (S6), and the product formula on a horizontal curve (S8) converts that
vector into a linear-in-n quantity that must exceed a quadratic one. Works.
(gamma) Bost's Riemann inequality h^0_theta >= deg (2.3.2): it has the WRONG direction for a vanishing lemma and cannot
replace (V). But its content (h^1_theta >= 0, Poisson-RR (2.2.3)) IS the arithmetic "h^1 >= 0" of S2, i.e. chi <= h^0 + h^2.
So it is used, as the positivity step, not as effectivity.

(delta) Bost-Charles's filtration proof of (8.2.3) with ASYMPTOTIC theta-vanishing (esc1's input, GATE_ESC1.md 1.4 and 6
item 2; BC Thm 8.2.2, Prop 1.4.1, CITED-READ). BC bound h^0_theta(M^D) on a pseudoconcave formal-analytic surface by filtering
sections by order of vanishing i along the section P: the graded pieces inject into the rank-one Hermitian line bundles
P^*M^D (x) N_P^{-i} over O_K, of degree D deg P^*M - i deg N_P -> -inf in i, whose h^0_theta is bounded by Bost's convex majorant
chi(x) = 1 + x (x >= 0), e^x (x <= 0) ((10.7.3)-(10.7.5)); subadditivity (Bost Prop 2.8.1) sums the pieces; pseudoconcavity
deg N_P > 0 makes the tail summable (the asymptotic vanishing), and the sum is ~ D^2 (M.P)^2/(2 deg N_P): the D^2 term comes
from the NUMBER of pieces (~ D deg P^*M / deg N_P), not from any single piece. Transposed to the test, it CLOSES, and more
cheaply than (beta):
  Lemma 4.1 (PROVED). Let P be a horizontal curve (closure of a closed point of X_K, P = Spec O_{K'}, Cartier since X is
  regular) and N a Hermitian line bundle on X with deg N_K = e >= 0 and admissible metric (so S7 holds). Filter
  E := f_*N by E_i := f_*(N(-iP)) (vanishing order >= i along P). Then E_{e+1} = 0 (a section vanishing to order > deg N_K
  at a point of X_K is zero on X_K, hence zero), the quotients E_i/E_{i+1} inject by the i-th jet into Lambda_i := P^*N (x)
  N_P^{-i} (N_P = P^*O(P) the metrized normal bundle, deg N_P = (P,P)), with operator norm <= C_7 r^{-i} by the Cauchy estimate
  on a disc of radius r around P_w; hence, with the quotient metrics (admissible sequences), by Bost Prop 2.8.1 (subadditivity),
  Prop 2.3.2 (monotonicity after the twist O(log C_7 + i log(1/r))) and Prop 2.7.3 (h^0_theta <= 1 + t for deg <= t, t >= 0):
    h^0_theta(f_* N) <= sum_{i=0}^{e} ( 1 + |deg P^*N - i (P,P)| + [K':Q](log C_7 + i log(1/r)) ).
  Applied to N = omega_X (x) M^{-n} (e = 2g-2) and N = M^n (e = 0): deg P^*N is affine-linear in n (P^* additive), the number
  of pieces is <= 2g-1 independent of n, so h^0_theta(E_n) + h^0_theta(E'_n) = O(n). With (G_n): n^2 (M,M)/2 - O(n) <= O(n),
  hence (M,M) <= 0. QED (second proof).
  Where the sign sits in (delta): in Bost Prop 2.7.2-2.7.3, whose proof rests on (2.7.1) lambda_1(pi_*L)^2/[K:Q] >= e^{-2 deg_n L}
  (CITED-READ p. 23): a nonzero element of a rank-one Hermitian O_K-module of degree t has norm >= e^{-t/[K:Q]}, i.e. the
  product formula again. So (beta) and (delta) have the same sign source and differ only in how the n^2 growth is converted:
  (beta) via one short vector (Banaszczyk) evaluated at P; (delta) via Riemann's upper bound on each of boundedly many jets at P.
  What (delta) does NOT need: Banaszczyk/Cor 3.1.2, lambda_1, the product-formula inequality written out, and
  pseudoconcavity (P,P) > 0: the bounded vanishing order on the generic fibre (bounded rank in another guise) replaces the
  asymptotic vanishing of the tail. For deg M_K > 0 the number of pieces grows ~ n deg M_K and (delta) gives O(n^2) with no
  conclusion, consistent with (C1); with (P,P) > 0 it gives BC's count limsup <= (M.P)^2/(2 (P,P)) and, against Hilbert-Samuel
  (BC (8.2.9) = Bost Thm 10.3.2), BC's Hodge-index-shaped Prop 8.2.6 (M.P)^2 >= (M,M)(P,P) for nef and big M: that is a
  DIFFERENT mechanism (Andreotti's pseudoconcave count, no Serre duality, no h^2, needs the nef/big class), and on the
  formal-analytic surfaces it is zeta-blind on the negative cone (SCOUT rank 1, T1a). On a projective arithmetic surface the
  Mattuck-Tate form (delta) above needs neither nef nor big: deg M_K = 0 does the work.
  Status of esc1's point: CONFIRMED in the strong form. SCOUT's "fails at effectivity because h^0_theta > 0" is wrong as an
  objection to the mechanism, for two independent reasons: (beta) a short vector, (delta) BC's filtration with the rank-one
  Riemann bound (asymptotic vanishing is more than is needed; O(n) per piece suffices when the piece count is bounded).

Net: the geometric pair (V)+(E) is replaced either by (bounded rank: S5) + (lattice bound at bounded rank: S6) + (product
formula on a horizontal curve: S8), or by (bounded vanishing order) + (BC filtration + subadditivity + rank-one Riemann bound:
Lemma 4.1). In both the sign enters only through the product formula on an arithmetic curve (explicitly at S8; inside Bost
(2.7.1) in Lemma 4.1): the finite part of div(t) is effective. That is exactly ff1/B 3.4's "BS positivity step present only for
the integer-valued H^0".

## 5. Theorem T: the abstract mechanism "theta-RR of He's shape => Hodge index"

**Theorem T (PROVED by S4-S8; abstract hypotheses, no scheme).**
Let (V, ( , )) be a real vector space with a symmetric bilinear form, omega, M in V. Suppose given, for every n >= 1:
 (T1) Euclidean lattices E_n, E'_n (finitely generated free Z-modules with Euclidean norms; Hermitian vector bundles over
      any O_K pushed down to Z are allowed) and a real number h^1_n >= 0;
 (T2) the RR identity  h^0_theta(E_n) - h^1_n + h^0_theta(E'_n) = (1/2) n^2 (M,M) - (1/2) n (M, omega) + c + tau_n  with
      tau_n >= -A n - B  (constants independent of n);
 (T3) bounded rank: rk E_n, rk E'_n <= r for all n;
 (T4) evaluation data: finitely many number fields K_1..K_J and, for each n and each F in {E_n, E'_n}, Hermitian line bundles
      Lambda_{j,n}(F) over O_{K_j} with deg Lambda_{j,n}(F) affine-linear in n, and Z-linear maps ev_j : F -> Lambda_{j,n}(F)
      with ||ev_j(s)||_w <= C ||s||_F for all w | inf (C independent of n), such that every nonzero s in F has ev_j(s) != 0
      for some j.
Then (M, M) <= 0.
Proof: (T2)+(T1) give (G_n); (T3)+Lemma 6.1 give (Q_n); (T4) and the product formula on O_{K_j} give the contradiction.
Remarks. (a) (T1)'s h^1_n >= 0 is free when h^1 is DEFINED by Serre duality as a sum of theta invariants of duals plus
torsion orders (He Def 2.5): then positivity is Bost Prop 2.3.1. (b) The only sign input is the product formula in (T4).
(c) (T3) is where a genuine surface uses "deg M_K = 0 on a proper fibre"; without it the theorem is false in general (ample M:
rank growth, Bost Thm 10.3.2), matching the record's Lean `countermodel` (project_rr_square_lean: without the degree bound
h^0 <= beta(deg) there is a Hodge-violating model). Lemma 6.1 at bounded rank IS the degree bound of that Lean statement in
theta form: h^0_theta <= C_r + r log^+(1/lambda_1), and for rank-1 bundles Bost Prop 2.7.3 gives h^0_theta <= 1 + deg^+.
(e) BC form of the hypotheses (Lemma 4.1): (T3)+(T4) may be replaced by (T4') for each n and each F in {E_n, E'_n} an
admissible filtration of F with at most J graded pieces (J independent of n), each admitting an injective norm-<= C map into a
rank-one Hermitian line bundle over some O_{K_j} of degree affine-linear in n. Then (M,M) <= 0 with Bost 2.8.1 + 2.3.2 + 2.7.3
in place of Lemma 6.1 and the product formula. On the square, (T4') is "jets along the diagonal", with the degree-0 classes
having boundedly many jets: the same finite-genus requirement (W2) in jet form.
(d) The record's `countermodel` also notes the h^0(K - nD) branch was skipped in an earlier derivation; here both branches
(E_n and E'_n) are closed by the same inequality (S8), because the product formula bounds deg Lambda from below for ANY
Lambda carrying a tiny section, with no sign hypothesis on an auxiliary class H.

**What an RR of this shape for the arithmetic square Spec Z x_{F_1} Spec Z would have to supply** (for the classes D_g of
Z5's M1 identity -<D_g, D_g> = W_inf(g) - sum_p W_p(g), CITED-RECORD Z5 4.2):
 (W1) LATTICES: Z-modules of "sections" H^0(square, D_g^n) with Euclidean norms, i.e. integrality (requirement 5), so that
      Banaszczyk's bound applies. This is new relative to M1 (whose objects are kernels on the adelic square with no
      Z-structure) and relative to CC's C_p (R_max-valued functions, no lattice).
 (W2) BOUNDED RANK for the degree-0 classes along the ruling: rk H^0(D_g^n) <= r for all n, while the "ample" class may have
      rank growth ~ n^2. This is the finite-genus condition; ff1 gate0 (iii) "unbounded genus = infinite rank of N(S)/H" and
      SCOUT's Bost-Charles reading (signature (1, inf), rank growth O(D^2)) say that every known candidate FAILS here.
      Theorem T makes the requirement precise: the degree-0 part of Pic(square) must have bounded-rank section lattices.
 (W3) THE RR IDENTITY with the M1 pairing as its quadratic term and a torsion/anomaly term tau_n >= -O(n); h^1 can then be
      defined by duality and is automatically >= 0.
 (W4) EVALUATION on a horizontal curve of the square with the product formula: the diagonal Spec Z (or Frobenius graphs)
      with ev = restriction, sup/L^2 comparison uniform in n.
Given (W1)-(W4), Theorem T yields <D_g, D_g> <= 0 for the degree-0 classes, i.e. W_inf(g) >= sum_p W_p(g), Weil positivity,
with NO separate sign axiom: the sign is the product formula on Q. So M3 (the sign) collapses into M1 (the pairing and the
section lattices) plus finiteness (W2).

## 6. Consistency checks of the mechanism (PROVED, sketches)

(C1) M ample (deg M_K > 0): rk E_n ~ n d deg M_K, (T3) fails; (G_n) is satisfied by rank growth (Bost Thm 10.3.2, h^0_theta
(pi_* L^D) = h_L D^2/2 + o(D^2), CITED-READ p. 186) and no short vector is forced. Correctly no conclusion ((M,M) > 0 is true).
(C2) M = f^* N, N over O_K: (M,M) = 0; E_n = N^n (rank 1), E'_n = f_* omega (x) N^{-n} (rank g); (G_n) is linear in n on both
sides (h^0_theta(N^n) ~ n deg N for deg N > 0). Consistent.
(C3) Vertical divisor V, a proper subdivisor of a fibre X_p (PREREG P3): H^0(X, O(nV)) = O (a function with poles only along V
is constant on the generic fibre, hence pulled back from Spec O, hence has poles along full fibres only), so h^0_theta(E_n) is
constant; E'_n = f_* omega(-nV) is a sublattice of f_* omega, so h^0_theta(E'_n) <= h^0_theta(f_* omega) (Bost Prop 2.3.2);
O(V)_inf is trivial with constant metric, so the analytic torsion is n-independent. Then (G_n) reads const >= n^2 V^2/2 - O(n),
hence V^2 <= 0: the semi-definite half of Zariski's lemma is a CONSEQUENCE of He's RR + positivity, not an input. (Faltings'
RR identity (2.4) is itself proved from the Deligne isomorphism with no sign input, so this is not circular.) This matches
the geometric fact that Zariski's semi-definiteness follows from the Hodge index theorem (apply it to V - (V.H / F.H) F).
(C4) M_K torsion of order m: covered by S5-S8 unchanged (rank still bounded; sections of M^{km} are nowhere zero on X_K).
No case split is needed.

## 7. Calibration (Amendment F6 sense; the brief's question)

DH, EP5, Blaschke fakes, Gdiv, H: UNDEFINED. Theorem T mentions no L-function; it is a statement about lattices and a
bilinear form. The hypotheses a fake would have to meet are (W1) lattices and (W2) bounded rank; a DH-analogue of (W1) does
not exist because its coefficients are neither integral nor multiplicative (no Z-structure on "sections", no Euler
product to make the degree-0 part finite-dimensional), so the first failing hypothesis is (W1), i.e. requirement (5)
integrality and (3)/(4) through (W2). Nothing in the MECHANISM is zeta-specific. What would make it zeta-specific is only the
construction of (W1)-(W3) for the square, which is M1 verbatim. So the test changes the division of labour, not the location
of the open problem.

## 8. What this changes in the record (one paragraph, for Z5 section 4.2's M3 template)

Z5 4.2 records M3 as "a surface version (H^0, H^1, H^2 of a divisor on the square, Serre duality with a canonical class, and
'D effective => D.H_0 > 0') does not exist", and 2.5 locates the sign of the arithmetic Hodge index in Neron-Tate positivity and
the special fibres (Spec O_K the base). This memo corrects the second half and sharpens the first: on a genuine arithmetic
surface the Hodge index inequality follows from He's theta-RR (= Faltings/Deligne RR with h^1 defined by Serre duality) plus
Bost's positivity, Banaszczyk's lattice bound at bounded rank, and the product formula on one horizontal curve, with no height,
no Zariski lemma and no ample class (Theorem T, section 5; PROVED here, unaudited; S3 FROM MEMORY). The "effectivity" axiom
of the M3 template is therefore NOT a separate sign source to be found for the square: it is the product formula on Q, which
the square already has on its diagonal (Bost's filter, ff1/B 3.4). What the square lacks is upstream of the sign: integral
section LATTICES (W1) of BOUNDED RANK on the degree-0 classes (W2), and the RR identity (W3) with M1's pairing as its quadratic
term. The record's Lean `hodge_index` axiom set (project_rr_square_lean: RR + Serre + h^1 >= 0 + degree bound => Hodge index;
`countermodel` without the degree bound) is the same mechanism in abstract form, and Lemma 6.1 identifies its "degree bound"
with Bost's h^0_theta <= C_r + r log^+(1/lambda_1) at bounded rank. Proposed edit to Z5 4.2 (not made; see PROPOSED_EDITS.md
in this directory): replace "the sign is imported from Neron-Tate positivity and the special fibres; the mechanism does not
transcribe" by "the sign is the product formula on a horizontal curve, given bounded-rank section lattices and a theta-RR
(next1104/he/MEMO.md Theorem T); for the square the missing items are (W1)-(W3), i.e. M1 plus finite genus, not a sign axiom."
This is not progress on RH: (W1)-(W3) for the square are exactly M1's open content plus the finite-genus condition that ff1
gate0 (iii) and SCOUT's Bost-Charles reading say no known construction satisfies.

## 9. Open items and the FROM MEMORY inputs

1. S3 (analytic torsion bounded above over Pic^0 with flat metrics): FROM MEMORY; standard (Quillen 1985, BGS). Weak form
   needed: log det Delta_{M^n_inf} <= eps n^2 + O(n), eps < (M,M). To be read at source before any load-bearing use.
2. Faltings 1984, Calculus on arithmetic surfaces, Theorem 4: FROM MEMORY that his own Hodge-index proof is of this
   geometry-of-numbers type (RR + Minkowski + degree on a section), Hriljac's being the Neron-Tate route. If so, Theorem T is
   Faltings' proof in theta language and nothing in section 3 is new; the record (Z5 2.5 via YZ) would then be quoting the
   Yuan-Zhang/Hriljac route only. Not verifiable this session (paper not indexed).
3. The equality case ((M,M) = 0 iff M in f^* Pic-hat(O_K) up to torsion and fibres) is NOT obtained by this mechanism.
4. He 2512.01811 is a v1 preprint (Dec 2025); only Def 2.5, (2.7) and the deduction of Thm 2.8 from (2.4) are used, all
   checked line by line here; the pairing bilinearity and (2.4) are Faltings/Deligne/Gillet-Soule.
5. bb review: the four-check list (ball domain, bound direction, tail integrability, split consistency) applies to S6 (bound
   direction: Lemma 6.1 is an UPPER bound on h^0_theta, used to force lambda_1 small) and S8 (sign of deg: lower bound).

## 10. Files

- next1104/he/PREREG.md  md5 32c18e20 (unchanged)
- next1104/he/MEMO.md    (this file)
- next1104/he/PROPOSED_EDITS.md  (proposed wording for Z5 4.2 and KT_INDEX; not applied)
- next1104/he/PREREG_AMEND.md  (substitute (delta) added after esc1's input; predictions unchanged)
Cost: 4 alphaXiv reads (He full text; Bost ch. 2-3 and 10.3 twice; Bost-Charles ch. 1, 6, 8), no compute.

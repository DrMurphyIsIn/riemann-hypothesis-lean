# ORTH-1 track "convex": geodesic convexity as a sign source. MEMO (2026-11-05)

Agent orth1-convex (Fable). RULES.md 21e04f36, PLAN.md 653a920c, lead's gate PREREG_LEAD.md dbf545c6 bind. Own
pre-registration PREREG.md 45bfad6b (written before any computation; unchanged). Script tc1.py ed86cbd3, output tc1.out
6fe00940 (python-flint Arb, 512 bits, record engine weil_arb.py read-only). conjecture1_proved = False. Not RH progress.
Rev. 2 (2026-11-05): bb REVIEW_ORTH1_CONVEX.md 582da725 C-1, C-2 and the section 1.6 nit applied; pre-edit copy MEMO_ae5e4a3a.md.
Rev. 3 (2026-11-05): bb delta 2528437c R1 (Erbar-Maas rho != 1, RCD and K5 moved to section 6 OPEN; K3 closed by KT1), R2 and
nits applied; pre-edit copy MEMO_48b4e932.md.

Labels as in RULES.md. CITED-READ this session: Lott-Villani arXiv:math/0412127 v4 (Def. 7.1, Thm 7.3(b), Appendix D
(D.11)-(D.13)); Lott arXiv:math/0612562 v2 ((2.4) Otto metric, (4.15) connection, (4.25) geodesic equation, Cor. 5.15).
CITED-RECORD: nip1/SCOPE.md section 2 (Lemma K, Theorem N1); gate0/weil_ladder.md sections 1-3 and
weil_arb.py (docstring convention); KT_INDEX.md:132 (KT4); next1104/cal/WENG_ZOO_DRAFT.md section 1; CORE.md v18.3
(closure rule, (Precision), SYNTHESIS note 2).

## 0. Verdict in one paragraph

The lead's gate question G-C is answered YES, by theorem, for every functional of the class under test and in fact for
every geodesically convex functional on any geodesic space: the Hessian at a point is a Gram (Kolmogorov) form, and a Gram
form equal to the window Weil form is, by NIP-1 Lemma K, represented by a positive measure nu in K_L, i.e. it is
phi(pi(f)pi(f)*) for a positive weight phi on the window algebra: a state-type source in N1's sense (Theorem C6). In the
Lott-Sturm-Villani / Bakry-Emery / Otto class (Lott-Villani (D.11)) this is explicit: the Hessian at mu_0 is the mu_0-average
of pointwise LOCAL positive forms, and the global convexity theorem (Ric_infinity >= K, Thm 7.3(b)) is EQUIVALENT to that
pointwise positivity, so the "global convexity" contributes exactly the sign at mu_0 and nothing else; all zeta-content
would sit in the identity Hess F(mu_0) = R, which is then an explicit prime-built Kolmogorov decomposition of the window
form: N1(c)(ii)'s object (a nu_Lambda in K_L computed without the zeros), the same open object as Connes's Delta_Lambda.
The one-point formulation is tautologically equivalent to window PSD (Prop. C1). The natural candidate, the prime jump
generator on the dilation line with its Bakry-Emery Gamma_2, is zero-blind: its Gamma_2 form is a SQUARE of the symbol
(Lemma C5), SYNTHESIS note 2 witness (i). The window Weil form itself is a positive Levy Dirichlet form minus a mass
M_L ~ 4e^L (Prop. C7, PROVED by its algebra; the TC-1 numbers are the record's window margin restated as r_L = lam_min(H)/M_L,
CERTIFIED: 2.5e-7, 1.0e-13, 8.9e-16 at L = 0.5, 1.0, 1.5; not a numerical test of the decomposition, bb C-2), so a curvature argument would have to produce a window (killed) spectral gap
equal to an exponentially growing constant to super-exponential precision: the (Precision) obstruction in Bakry-Emery
dress. For DH the Levy measure is SIGNED (b(3) < 0, CERTIFIED): the reading fails at the axiom "non-negative local data of
the Euler product", before any zero is seen (closure rule (i) satisfied for the reformulation); the Gamma_2 candidate
fails rules (i) and (iv) by theorem. EARLY STOP (a) for the LSV / Bakry-Emery / Otto class (Theorem C6') and for translation-
invariant jump structures on the dilation line (Lemma C5), and early stop (b) for the one-point realisation (Prop. C1, R by
definition). Theorem C6 is the generic N1 equivalence (any PSD form is a Gram form) and closes nothing by itself (bb C-1). A
convexity source on a non-LSV space whose convexity theorem itself carries Euler-product data (a curvature bound that is a theorem
about a prime-built space, not free) is OPEN: no candidate is known or proposed. Verdict under KT-ORTH1 (v2 scoring in
VERDICT_V2.md): NO. Cost: < 1 CPU-minute.

## 1. The N1 gate

### 1.1 Definitions

A convexity source on the window of half-width L is (M, d, F, mu_0, iota): (M, d) a geodesic space; F: M -> (-inf, +inf]
geodesically K-convex (K-convex along geodesics; for K = 0, convex); mu_0 in M with F(mu_0) < inf; iota a linear map from
C_c^inf(-L, L) (real-valued, or complex with the obvious Hermitian extension) to initial velocities of geodesics from
mu_0, such that Hess F|_{mu_0}(iota f, iota f) := d^2/dt^2|_{t=0} F(gamma_{iota f}(t)) exists and equals W(f * f~), W the
Weil distribution in Bombieri's normalisation (nip1/SCOPE.md section 2 definition; the ladder's convention, section 3 below).
Theorem N1's state-type source: (A, pi, phi), pi a *-homomorphism of the convolution algebra, phi a positive weight,
phi(pi(f)pi(f)*) = W(f * f~) on the window (CITED-RECORD nip1/SCOPE.md:253-259).

### 1.2 Proposition C1 (one point; PROVED). For a Hermitian form Q on V = C_c^inf(-L, L): Q >= 0 iff Q is the Hessian at
a point of a convex functional on a geodesic space containing V's directions.
Proof. (<=) second-order condition along the geodesic t -> gamma_v(t): F o gamma_v convex, so its second derivative at 0,
which is Q(v, v), is >= 0. (=>) take M = V with the flat metric, F(v) = (1/2) Q(v, v), convex iff Q >= 0, Hessian Q. []
Consequence: "R is the Hessian of a convex functional at a point" is EQUIVALENT to window PSD with no new input, and the
flat realisation F = (1/2) R is the KT1 collapse in its purest form (F is defined from R). Lemma K then gives nu in K_L and
Theorem N1(a) a state-type triple: the one-point formulation is state-type. (On the dilation line itself, P_2(R) with W_2 is
flat in quantile coordinates, FROM MEMORY and not load-bearing; so for the space of measures on the dilation group,
"displacement convex" is literally "convex" and Prop. C1 applies verbatim.)

### 1.3 Theorem C6 (the gate G-C; PROVED). Let (M, d, F, mu_0, iota) be a convexity source on window L. Then:
(a) the form Q(f) := Hess F|_{mu_0}(iota f, iota f) is a Gram form: Q(f) = <v_f, v_f>_H in a Hilbert space H with
f -> v_f linear (Kolmogorov), and Q = W(. * .~) on the window;
(b) hence (Lemma K) there is a positive Radon measure nu in K_L with W(f * f~) = int |f^|^2 dnu, and (A, pi, phi) :=
(L^inf(nu), f -> f^|_{supp nu}, int . dnu) is a state-type source with phi(pi(f)pi(f)*) = Hess F|_{mu_0}(iota f, iota f);
(c) conversely every state-type source yields a convexity source (Prop. C1). So convexity sources exist iff state-type
sources exist iff the window form is PSD: G-C = YES, for the whole class and for any geodesic (M, d).
Proof. (a) Q is PSD by K-convexity with K >= 0 (for K < 0 one has Q >= K|iota f|^2 and the argument below applies to
Q - K|iota .|^2, see Remark). Any PSD Hermitian form is a Gram form: H := completion of V/N under Q, v_f := class of f.
(b) is Lemma K (the window form is a Hermitian distribution, PSD on the window by (a)) plus N1(a, <=) verbatim. (c) is C1. []
Remark (K < 0). If F is only K-convex with K < 0, the source gives W(f * f~) >= K |iota f|^2, a lower bound, not a sign;
the record's "semibounded Weil form is RH" (search2/M2/approximants.md:400-406, CITED-RECORD) says the same thing from the
other side: a semibounded window form with the shift K|iota f|^2 is window positivity of a shifted form (Suzuki's H(T_a),
nip1 section 1.5). Nothing new.

### 1.4 Theorem C6' (the LSV / Bakry-Emery / Otto class: the convexity theorem is pointwise; PROVED from CITED-READ inputs)
Setting (Lott-Villani App. D, CITED-READ): M a smooth compact Riemannian manifold, nu = e^{-psi} dvol, F = E(mu) =
int U(dmu/dnu) dnu with U convex, p(r) = rU'(r) - U(r), p_2(r) = r p'(r) - p(r); tangent vectors at mu = rho nu represented
by functions phi via d mu/dt = -div(mu grad phi) (D.2), Otto's inner product int |grad phi|^2 dmu (Lott (2.4)); along a
Wasserstein geodesic (D.4),
  d^2E/dt^2 = int [ |Hess phi|^2 + grad phi . (Ric + Hess psi) grad phi ] p(rho) dnu + int ( -Delta phi + grad psi . grad phi )^2 p_2(rho) dnu   (D.11),
and if Ric_N >= K g then d^2E/dt^2 >= K int |grad phi|^2 p(rho) dnu (D.13). Thm 7.3(b): Ric_infinity := Ric + Hess psi >= K g
<=> H_infinity (the relative entropy) is weakly K-displacement convex on P_2(M) <=> every U in DC_infinity has U_nu weakly
lambda(U)-displacement convex. For U = r log r: p = r, p_2 = 0, and (D.11) is int Gamma_2(phi) dmu_0 with Gamma_2 the
Bakry-Emery operator of L = Delta - grad psi . grad (Bochner's formula; the CD(K, N) equivalence is Lott-Villani p. 41,
"The statement Ric_N >= K g is equivalent to ... Bakry's curvature-dimension condition CD(K, N)").
Claim. For a convexity source in this class with mu_0 = rho_0 nu, rho_0 > 0 smooth, and phi_f := iota f:
(i) Q(f) = int < A_x phi_f, A_x phi_f >_x dmu_0(x) + int (B_x phi_f)^2 p_2(rho_0) dnu with A_x phi = (Hess phi(x),
Ric_infinity(x)^{1/2} grad phi(x)) when Ric_infinity >= 0 and B_x phi = (-Delta phi + grad psi . grad phi)(x): an EXPLICIT
Kolmogorov decomposition, H = L^2(mu_0; Sym^2 T* (+) T*) (+) L^2(p_2(rho_0) nu), v_f = (A phi_f, B phi_f) with p, p_2 >= 0
(U in DC_infinity, Lemma 5.7 there, used in (D.12)).
(ii) The hypothesis of the global convexity theorem (Ric_infinity >= K) is a pointwise condition on M, independent of mu_0
and of F's point of evaluation; its only consequence at mu_0 is the sign of the local forms in (i). The family
mu -> Q_mu(f) := Hess F|_mu(iota f, iota f) is affine in mu for fixed U (through p(rho), p_2(rho) it is not affine in
general; for the entropy, p = rho, it is: Q_mu = int Gamma_2(phi_f) dmu), and PSD at every mu. So the Weil form would be
one member, at one mu_0, of a convex family of PSD forms whose positivity is a property of M alone.
(iii) Therefore the whole zeta-content of such a source is the IDENTITY int Gamma_2(phi_f) dmu_0 = W(f * f~) (for the
entropy; the general U case is the same with p, p_2): an explicit prime-built Kolmogorov decomposition of the window Weil
form, i.e. an element nu of K_L computed without the zeros, together with the claim that it equals W on the window. That is
precisely N1(c)(ii) (nip1/SCOPE.md:319-323): "a candidate must present a FAMILY nu_Lambda in K_L computed WITHOUT the zeros,
together with a DERIVED convergence of nu_Lambda to Weil's spectral side on every window; the limiting equality is the global
trace formula, RH-equivalent (Connes 1999 Thm 5)". The curvature-dimension condition is FREE (flat M has Ric = 0; any
psi with Hess psi >= 0 works) and carries no zeta; the Euler product can enter only through (mu_0, iota), i.e. through the
identity. Hence: NOT orthogonal to NIP-1; a sub-case of it. []
Jump processes (Erbar-Maas discrete transport): at rho = 1 (the invariant measure) the Gamma_2 form is int Gamma_2 dx =
||L psi||^2 (Lemma C5(a) below), a square: CLOSED. At rho != 1 the Erbar-Maas Hessian formula is FROM MEMORY and not
load-bearing; that case is listed in section 6 as OPEN (no candidate), not closed. Non-smooth RCD spaces (Ambrosio-Gigli-Savare,
BE(K, inf) <=> RCD(K, inf), FROM MEMORY): same status, OPEN, not load-bearing.

### 1.5 Lemma C5 (translation-invariant Gamma_2 is a square; PROVED). Let L be a symmetric operator on L^2(R, dx) with
real symbol -S(t) (i.e. (L psi)^(t) = -S(t) psi^(t), S real), e.g. a Levy generator L psi(x) = sum_a Pi(a)(psi(x + a) - psi(x))
with Pi symmetric, S(t) = sum_a Pi(a)(1 - cos(ta)) (for a finite comb; for the prime comb at sigma = 1/2 with a cut-off
n < e^{2L}, which is what the window sees). With Gamma(f, g) = (1/2)(L(fg) - f Lg - g Lf) and Gamma_2(f) =
(1/2)(L Gamma(f) - 2 Gamma(f, Lf)):
  (a) int Gamma_2(f) dx = ||L f||^2 = int |f^(t)|^2 S(t)^2 dt   (any symmetric L with invariant measure m, m = dx here);
  (b) for the jump generator, pointwise Gamma_2(f)(x) = (1/4) sum_{a,b} Pi(a) Pi(b) (D_a D_b f(x))^2, D_a f = f(. + a) - f.
Proof. (a) int L(.) dm = 0 and symmetry give int Gamma(f, g) dm = -<f, Lg>, so int Gamma_2(f) dm = 0 - int Gamma(f, Lf) dm
= <f, LLf> = ||Lf||^2; Plancherel. (b) D_b[(D_a f)^2] = 2 D_a f D_a D_b f + (D_a D_b f)^2 since the shifts commute; insert in
L Gamma(f) = (1/2) sum_{a,b} Pi(a)Pi(b) D_b[(D_a f)^2] and 2 Gamma(f, Lf) = sum_{a,b} Pi(a)Pi(b) D_a f D_a D_b f. []
Consequence (candidate K1 below). The Bakry-Emery object of the prime jump structure on the dilation line (Pi = the
prime comb Lambda(n) n^{-1/2} at lags +- log n, plus the archimedean kernel K(u) du of Prop. C7 if one wishes) is
int |f^|^2 S^2: the SQUARE of the first-power symbol whose sign is Weil positivity. A square is PSD for every real symbol,
hence for zeta, DH, EP5, Weng W and W_T alike, at every window: zero-blind. This is SYNTHESIS note 2's witness (i)
(a positivity vacuous by multiplicative structure: here the convolution structure makes Gamma_2 a square). Pointwise, (b)
says Gamma_2 is a sum of squares of DOUBLE prime differences D_{log m} D_{log n} f with weights Lambda(m)Lambda(n)/sqrt(mn):
the "square of the prime side".

### 1.6 Proposition C7 (the Levy / Dirichlet-form reading of the window Weil form; PROVED by its algebra. TC-1 restates the
record's window margin and does NOT test C7: lam_min(H_E) = lam_min(H) + M_L identically, bb C-2)
In the ladder's convention (CITED-RECORD weil_arb.py docstring: supp g in [-L, L], f = g * g~, f(0) = ||g||^2, f_e the even
part), with D_a g := g(. + a) - g, the identities (1/2)||D_u g||^2 = f(0) - f_e(u) and -2 f_e(a) = ||D_a g||^2 - 2||g||^2 give
  W_zeta(f) = (1/2) int_0^{2L} ||D_u g||^2 K(u) du + sum_{n<e^{2L}} w_n ||D_{log n} g||^2 + |int g e^{u/2}|^2 + |int g e^{-u/2}|^2 - M_L ||g||^2,
  K(u) = 2e^{-u/2}/(1 - e^{-2u}) > 0,  w_n = Lambda(n)/sqrt n > 0,  M_L := 2 sum_{n<e^{2L}} w_n - psi(1/4) + log pi - int_{2L}^inf K,
(the pole terms are |Laplace transforms|^2; for u >= 2L, ||D_u g||^2 = 2||g||^2, which is why the archimedean tail and the
primes n >= e^{2L} sit in the constant). So W_zeta = E_Pi(g) + poles(g) - M_L ||g||^2 with E_Pi the Dirichlet form of the
POSITIVE symmetric Levy measure Pi = K(u) du + sum_n w_n (delta_{log n} + delta_{-log n}) on the dilation line, restricted to g
supported in the window, and M_L = 2 psi_{1/2}(e^{2L}) + 4.227... ~ 4 e^L (psi_{1/2}(x) = sum_{n<x} Lambda(n)/sqrt n ~ 2 sqrt x;
KT38's F0). Window Weil positivity at L <=> the Dirichlet (killed-outside-the-window) bottom eigenvalue of the Levy generator
with Levy measure Pi, plus the rank-2 pole form, is >= M_L. For DH the same identity holds with K_3, c_dh and w_n = b(n)/sqrt n,
but the weights are SIGNED (section 3: b(3) = -kappa log 3 < 0, and 17 negative weights below e^{3.9}), so Pi_DH is not a
Levy measure: no Markov generator, no entropy, no CD condition exists for DH; the reading fails at the step "non-negative
local data of the Euler product" (CORE's P* clause; Lambda(n) >= 0 is equivalent to an Euler product with non-negative local
data in the record's sense), BEFORE any zero is seen. For EP5 (Epstein zeta of x^2 + 5y^2, not multiplicative) the formal
coefficients of -F'/F are of mixed sign for the same reason (PROVED: the first non-multiplicative coefficient of log F is
negative); for Weng W the prime side c(p^{2k}) = 2 log p >= 0 (CITED-RECORD WENG_ZOO_DRAFT section 1) so the reading EXISTS
(positive control not failed); for W_T the clause is undefined (not a Dirichlet series in n; F6).
Why this is (Precision) and N1, not an opening. A curvature-dimension bound (Gamma_2 >= K Gamma, Bakry-Emery, or
Ric_infinity >= K, Lott-Villani Thm 0.16 / Cor. 0.19) yields a Poincare inequality on the WHOLE space with constant K; for a
translation-invariant generator on R the whole-space bottom of the spectrum is 0 (constants), K = 0, Cor. 0.19 is empty.
The window gap M_L is entirely a boundary (killing) effect of restricting to supp g in (-L, L): the "non-invariant" part, and
N1 says its content is window positivity. Quantitatively (section 3; this is the record's window margin restated, r_L =
lam_min(H)/M_L, not a test of the decomposition) the gap equals M_L to relative precision 2.5e-7 (L = 0.5),
1.0e-13 (L = 1.0), 8.9e-16 (L = 1.5) in the N = 16 Legendre class, and 6.3e-30 / 10 at L = 1 in the ladder's N = 96 class:
a curvature argument would have to produce an exponentially growing constant to super-exponential precision, window by
window, with no inductive step. That is CORE's (Precision) line verbatim.

## 2. Candidates attempted (task 2), each with the obstruction it hits

- K1. Prime jump generator on the dilation line, Bakry-Emery Gamma_2 (the "prime metric measure space" of PLAN section 1):
  dead by Lemma C5 (square; zero-blind; SYNTHESIS note 2 (i)). Closure rule: fails (i) on DH and EP5 (never fails), fails
  (iv) on W_T (never fails), passes (iii) on W vacuously; (v) undefined (no lift). PROVED; no computation (PREREG P4).
- K2. Relative entropy Ent(. | m) on P_2(R) (dilation line), m = e^{-V} dx with V from prime data, mu_0 prime-built, phi_f = f:
  the Hessian (D.11) is int rho_0 [(f'')^2 + V''(f')^2] dx, a LOCAL (differential) form; W couples f to its prime shifts
  tau_{log n} f (two bumps at distance log 2 are coupled by W, not by any local form): no (rho_0, V) gives W. Making phi_f = T f
  with a non-local T is the fit (KT1); then Theorem C6' applies and the content is the identity. PROVED.
- K3. Free energy of the Bost-Connes gas, log Z(beta) = log zeta(beta), and its multi-parameter versions (chemical potentials
  per prime): Hessians are covariances of the Gibbs (KMS) state, sigma-invariant: M1 section 27 Lemma 27.1 (block-diagonal,
  wrong-signed) and NIP-1 section 1.1 close them (CITED-RECORD). Log-determinant F(A) = -log det A: Hessian tr(A^{-1}HA^{-1}H) =
  ||A^{-1/2} H A^{-1/2}||^2, a Gram form of a fitted map A: closed by KT1 (A is fitted).
- K4. Interaction energy (1/2) int int W(x - y) dmu dmu with the Weil distribution as interaction kernel: displacement convexity
  needs W convex as a FUNCTION (McCann; Lott-Villani section 3.2 examples), but W is a distribution with negative point masses
  at +- log n; the displacement Hessian involves W'' against mu_0 x mu_0 and is not W(f * f~) in any direction. Undefined /
  false; and the flat Hessian of the same functional is Prop. C1. PROVED.
- K5. Fisher-Rao / Hellinger-Kantorovich metrics: the Hessian at a point is still a PSD form (Theorem C6); the spaces are
  positively curved (Fisher-Rao is a sphere quadrant in L^2) with few geodesically convex functions; no F is proposed:
  no candidate, status OPEN in the non-LSV class (section 6).
No candidate survives the gate; task 2's "compare with R on a small window" is therefore run on the only non-fitted object
in sight, the Levy reading of R itself (Prop. C7), and on the record's DH control (section 3).

## 3. TC-1 results (CERTIFIED; PREREG.md 45bfad6b P1-P3; tc1.out 6fe00940)

Record engine weil_arb.py, Legendre class, 512 bits, rigorous acb eigenvalue enclosures (rump); G = I to 1e-139.
| object | L | N | gam | negative w_n | lam_min(H) | lam_min(H_E) | M_L | r_L = (lam_min(H_E) - M_L)/M_L |
|---|---|---|---|---|---|---|---|---|
| zeta | 0.5 | 16 | 0 | none (1 weight) | 9.63456025748e-7 +- 4.3e-19 (> 0) | 3.85519816474 +- 1.8e-12 (> 0) | 3.85519720129 | 2.4991096e-7 +- 2e-15 |
| zeta | 1.0 | 16 | 0 | none (5) | 9.76241840922e-13 +- 4.4e-25 (> 0) | 9.74768810712 +- 1.1e-12 (> 0) | 9.74768810712 | 1.0015112e-13 +- 4e-21 |
| zeta | 1.5 | 16 | 0 | none (12) | 1.55843354518e-14 +- 1.3e-26 (> 0) | 17.4948736842 +- 2.5e-12 (> 0) | 17.4948736842 | 8.9079440e-16 +- 3e-24 |
| DH | 0.6 | 24 | 0 | n = 3: -0.18018682 | 0.138485849755 (> 0) | 0.448238301794 (> 0) | 0.309752452038 | 0.447 |
| DH | 1.95 | 24 | 85.70 | 17 of 48 (n = 3, 4, 9, 12, 13, 14, 19, 23, 27, 29, 34, 36, 39, 42, 43, 48, 49) | -0.397374943438 +- 2.3e-13 (< 0) | -1.23246608672 (< 0) | -0.835091143285 | 0.476 |
P1 HOLDS (all three caps met; H_E PSD; r_L >= 0). P2 HOLDS (n = 3 negative as predicted; at L = 1.95 even sum_n w_n < 0, so
DH's "mass" M_L is negative and H_E^DH is itself indefinite: the Levy reading has no object for DH). P3 HOLDS (KT4 reproduced:
lam_min(H_DH) < 0 at L = 1.95 in the modulated class, certified). Nothing in the table is RH progress. Since G = I and
H_E = H + M_L G, lam_min(H_E) = lam_min(H) + M_L identically and r_L = lam_min(H)/M_L: P1 could not have failed on an error in
Prop. C7's algebra, so TC-1 is the ladder's window margin re-certified and restated as r_L, plus the record's DH calibration
numbers, as pre-registered; it is not an independent check of C7 (bb C-2).

## 4. Obstruction checklist (PLAN section 2)

- N1: the closed classes are C6' (LSV / Bakry-Emery / Otto: the curvature bound is zeta-free, the content is the identity),
  C5 (translation-invariant jump structures: a square) and C1 (one-point, stop (b)). Theorem C6 is the generic N1 equivalence
  (any PSD form is a Gram form; it would "reduce" a successful derived-sign source too) and closes nothing by itself (bb C-1).
  Non-LSV convexity with a zeta-carrying convexity theorem: OPEN, no candidate. Hypotheses stated in 1.1 and 1.4 before the proofs.
- Canonical-height mirror (SQ-2): not reached (no arithmetic surface, no product formula is used); in the Levy reading the
  prime side and the archimedean side are both explicit and do NOT cancel (W = E_Pi + poles - M_L), consistent with PLAN
  section 0's "what does not cancel is the remainder".
- Lemma W (infinite rank): not an issue; the Hessian form on the window has the rank of W. Lemma H: no Hecke algebra enters.
- KT1: Prop. C1 is the collapse itself; in class C6' the identity Hess F = R is where any fitting would sit (mu_0 and iota are
  the only free data), and the curvature hypothesis is free. KT39: the identity, if derived, is an explicit formula on the
  window; its RH-equivalent version is the global trace formula (N1(c)(ii)). KT73: nothing passes item 2 of KT-SYN (no sign
  derived from primes that is not a square or window positivity).
- (Precision): the Levy reading IS it (Prop. C7, last paragraph). (Phase), (Reach), AH: not applicable (no large-value route,
  no height input, no correlation statistics are used; AH is not what excludes anything here, N1 is).
- SYNTHESIS note 2: K1 is witness (i) (square); the Levy reading is of type (ii) in the sense that the sign is paid by the
  archimedean Dirichlet form plus the short-jump prime energies against the mass M_L, and nothing in the construction says
  why it is paid (window by window, that is the record's margin table, ladder section 3).

## 5. KT-ORTH1 v1 (DRAFT; nothing claimed until in force) item by item

0 Statement exact: yes (section 1.1, 1.4). 1 Labels: every step PROVED or CITED-READ / CITED-RECORD; FROM MEMORY items
are marked and not load-bearing. 2 Derived sign: NO; the only derived positivities are a square (K1) or the window form's own
GNS (C6); the curvature condition is free of zeta. 3 zeta content: only through the identity Hess F = R, which is the window
form (N1(c)(ii)). 4 Orthogonality: FAILS at N1 (reduction PROVED). 5 Calibration: for the Levy reading, DH and EP5 fail at
the axiom (signed weights; DH CERTIFIED), W does not fail (iii), W_T undefined (F6); for K1, (i) and (iv) FAIL by theorem.
6 No collapse: FAILS (C1 is a collapse; C6' places all content in a posited-or-derived identity). 7 bb: pending.
Verdict: NO. Early stop (a) for the LSV / Bakry-Emery / Otto class (Theorem C6') and for translation-invariant jump structures
(Lemma C5); early stop (b) for the one-point realisation (Prop. C1). Non-LSV convexity whose convexity theorem carries zeta:
OPEN, no candidate. (v2 scoring, items 0-8: VERDICT_V2.md.)

## 6. What is NOT closed, honestly

- OPEN (bb C-1): a convexity source on a non-LSV space whose convexity theorem itself uses Euler-product data, i.e. a curvature
  bound that is a theorem about a prime-built space and not free, is NOT closed here; its sign would be derived, not free. No
  candidate is known; none is proposed. Theorem C6 is the generic N1 equivalence (existence <=> window PSD) and closes nothing
  by itself; the closed classes are C6', C5 and C1 only.
- C6' does not close the open object inside N1 either: a prime-built nu_Lambda in K_L with a
  DERIVED convergence to Weil's spectral side (N1(c)(ii), Connes's Delta_Lambda) remains where NIP-1 left it (finite S closed
  at 2L = log q, M1 Thm 20.4; global = Nyman-Beurling outerness). A convexity functional whose Hessian identity were such a
  derived decomposition would be that object wearing a different coat; the coat adds nothing (C6').
- The window-gap reading (Prop. C7) is a reformulation; whether some non-translation-invariant Markov structure on the
  window could carry a curvature-type proof of the gap M_L is not excluded in the abstract, but N1 says its content is the
  window form and (Precision) says there is no inductive step; a concrete such structure would have to be exhibited and
  would be judged by N1 item 2 (its nu computed without the zeros on [0.45, 0.55] even sector).
- OPEN, no candidate (bb R1): (i) the Erbar-Maas entropic Hessian of a prime jump chain at a density rho != 1 (the formula is
  FROM MEMORY; only the invariant-measure case rho = 1 is closed, Lemma C5(a)); (ii) non-smooth RCD spaces (AGS BE <=> RCD,
  FROM MEMORY); (iii) Fisher-Rao / Hellinger-Kantorovich geometries (K5): no F proposed. All three sit in the open non-LSV
  class above. FROM MEMORY and not load-bearing anywhere: the 1-D quantile isometry. Lemma C5 and Theorems C6, C6' use none
  of these.

## 7. Files

MEMO.md (this, rev. 3), PREREG.md 45bfad6b, PREREG_LEAD.md dbf545c6 (lead's), tc1.py ed86cbd3, tc1.out 6fe00940,
VERDICT_V2.md (the v2 item scoring; supersedes MEMO_ADDENDUM.md 75edeb87, kept as MEMO_ADDENDUM_75edeb87.md and marked
superseded), pre-edit copies MEMO_ae5e4a3a.md, MEMO_48b4e932.md, VERDICT_V2_adfcaaef.md, VERDICT_V2_48ccf0ea.md. bb reviews:
orth1/REVIEW_ORTH1_CONVEX.md (582da725 first pass; 2528437c delta). No other directory written. No subagents. No git.

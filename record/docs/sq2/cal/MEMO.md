# MEMO -- track cal (SQ-2): calibration (K3/S4) and the trivial-character locator (S3) for the CM graph design

2026-11-05, revision 2 after bb REVIEW_SQ2_CAL b3d9d98f (F1-F5 and the C1 sentence applied; pre-edit copy MEMO_pre_bb_83e3f9f4.md).
Theory; two illustrative floating runs (scripts/cal_illustrative.py, out/cal_illustrative.txt; scripts/cal_illustrative_v2.py,
out/cal_illustrative_v2.txt). AI work, unaudited. PREREG.md f79addfb (written before the first run; unchanged); PREREG_AMEND.md
(bb F1/F2: corrections to P3's scope and P4's illustration, written before the second run). Binding: sq2/RULES.md eac63f88, sq2/PLAN.md v2.1 ad25e799
(S1-S4, T3 in force), KT81 by reference. conjecture1_proved = False. Nothing here is progress on RH.

Labels: PROVED (argument written here, unaudited); CITED-READ (read at source this session, location given); CITED-RECORD
(file:line in the internal tree); COMPUTED (floating, illustrative); FROM MEMORY (never load-bearing).

## 0. Verdict (one paragraph)

The step that MUST fail is the pairing itself, at KT81 item 4, before any question of rank, convergence or GRH arises.
Theorem C (PROVED; stated at source as Yuan-Zhang 1304.3538 Example 1.4(3)): on an abelian scheme A = E^k, every arithmetic
intersection number of k+1 SYMMETRIC line bundles carrying their canonical (cubical / Neron, adelic) metrics is ZERO. The design's
classes Gamma_alpha = phi_alpha^* O_E(0) and every geometric polarisation H are symmetric and canonically metrized, so with "the
archimedean part fixed by the geometry" (PLAN s1, K1) the level pairing G_k(alpha, beta) = (Gamma_alpha . Gamma_beta . H^{k-1}) is
identically 0 at every level of every tower in PLAN s2 (Theorem P). With any other archimedean metric it is "archimedean in every
term" (Theorem C': a sum of integrals of the chosen functions against the flat canonical Chern forms; no prime enters), which is
SYNTHESIS note 2 (ii) verbatim. The generic-fibre Gram (bb T2) is the rank-1 Hermitian form alpha betabar: SYNTHESIS (i). Its finite part
at (beta, beta gamma) is supported on Bad U Supp(beta) U Supp(gamma - 1): not dilation-invariant, and the primes of gamma enter only
through beta or gamma - 1, never as Lambda_K(N gamma) (Theorem S, scope per bb F1); its Lefschetz content at the Frobenius lifts
pi = psi_E(p) is #E(F_{N p^n}), the local data of L(s, psi_E) (Theorem L). What is special to the trivial character: nothing in the pairing;
zeta_K enters only through the degree function N(alpha) on the pole plane H (Hecke's theta identity, a Dirichlet-series fact, not a
pairing), and on R_K's own test-function class (angle-invariant functions) the design's primitive Gram vanishes identically
(Theorem U). Calibration: DH, W, W_T UNDEFINED (F6); EP5 DEFINED via Q(sqrt(-5)) (S4) and the design fails it at the SAME step as
for h = 1 (Theorem C holds verbatim), i.e. not at the Euler-product axiom: closure rule (i) FAILS. Under KT81 + S1-S4 the verdict
this track can contribute is NO at item 4 (and item 6), theorem-grade. The decisive builder test is s9: one 3 x 3 block on
y^2 = x^3 - x, prediction identically 0, no log 5 at the label pair (1, 2+i).

## 1. Sources

CITED-READ (this session, via alphaXiv PDF pages):
- Yuan-Zhang, 1304.3538v1. Thm 1.1 (p. 3): Faltings-Hriljac (n = 1) / Moriwaki 1996 (general n): X regular arithmetic variety of
  relative dimension n, M Hermitian, L ample Hermitian, M_K . L_K^{n-1} = 0 => Mbar^2 . Lbar^{n-1} <= 0, equality iff M = pi^* M_0 when L
  ample with strictly positive metric. Thm 1.3 (p. 4): adelic version, M integrable, L_i nef and big, M . L_1 ... L_{n-1} = 0 =>
  Mbar^2 . Lbar_1 ... Lbar_{n-1} <= 0; signature reading (p. 4): on V^perp the pairing is negative semi-definite, V = pi^* Pic(K) a maximal
  isotropic subspace. Def 1.2 (p. 3): nef = uniform limit of nef model metrics; integrable = difference of nef. Example 1.4(3)
  (p. 5): abelian variety, f = [2], N_1, N_2 symmetric ample, f^* N_i = 4 N_i, Nbar_i the f-invariant adelic bundles: "we have
  Nbar_1^j . Nbar_2^{n+1-j} = 0 for any j by f^* Nbar_i = 4 Nbar_i". Section 2.3 (pp. 18-19): for curves Mbar^2 = Mbar_0^2 + Nbar^2 with
  Mbar_0^2 = -2 hhat(M) (Neron-Tate) and Nbar vertical. Projection formula under finite maps used at p. 18 ("limit of the projection
  formula") and p. 28 ((f^* xi_1, f^* xi_2) = q (xi_1, xi_2)).
CITED-RECORD:
- sq2/REVIEW_SQ2_KT.md (bb T1-T3): the geometric identity e_alpha . e_beta = |g| + |g|^{-1} - 2 Re(g/|g|), g = alpha/beta; EP5 as the
  h = 2 case; T3(c): R_K's archimedean kernel 2 Re psi(1/2 + ir) of |d_K|^{s/2} Gamma_C(s).
- next1104/he/MEMO.md s5 Theorem T (T1-T4; "the only sign input is the product formula") and s7 (F6 sense).
- sq1/growth/MEMO.md s6.4 Lemma W (R has infinite rank on every window); s7 (calibration vacuous for a constraint).
- sq1/tower/MEMO.md s2 Lemma H, s8.2 Lemma H', s8.3 (torsion-circle Habiro: rank 2 per level), :157 (FF graphs compose as a group).
- sq1/habiro/MEMO.md s2.2 Theorem H1 (the forced kernel is Weil's Gamma_R term).
- ff1/A/anatomy.md s5 (Weil's proof: Gamma . h_1 = 1, Gamma . h_2 = q, Gamma . Delta = nu_1, Hodge index on the primitive part gives
  |nu_1 - q - 1| <= 2g sqrt q); dq1/Z5/memo.md s3 Lemmas D1-D2 (H = span(e_1, e_2) hyperbolic, Castelnuovo-Severi = negativity on
  H^perp); next/abs/sphere.md s4.2 (E/F_p: Gram signature (1,3) iff |a| < 2 sqrt p, COMPUTED there).
- CORE.md v18.2: closure rule (i)-(v); SYNTHESIS note 2 (i) (multiplicative trivialisation, Brandén-Huh) and (ii) (archimedean in
  every term, Bost-Charles); KT1, KT39 (KT_INDEX :129, :167).
- next1104/cal/WENG_ZOO_DRAFT.md s1-s2 (W, W_T definitions; W has no Euler product); sq1/habiro/PREREG.md :27 (EP5 = Epstein zeta of
  m^2 + 5n^2, off-line zero 0.9330 + 15.668i; via bb T1).
FROM MEMORY (flagged where used): Zhang 1995 "Small points and adelic metrics" Thm 2.2 (existence/uniqueness of the f-invariant adelic
metric; the exact numbering); Neron's decomposition hhat = sum_v lambda_v with hhat(torsion) = 0; the equidistribution of torsion
points; Fontaine's theorem (no everywhere-good-reduction CM curve over Q(i), Q(sqrt(-3)) themselves); Gurney/Borger-Gurney on
Lambda_{O_K}-structures. None is load-bearing for Theorems C, C', S, L, U, P, V.

## 2. Setup (the design as PLAN s1-s2 specifies it)

K imaginary quadratic, h(K) = 1 (Q(i) or Q(sqrt(-3))), E/K with End(E) = O_K, deg(alpha) = N(alpha). For alpha in O_K the graph
Gamma_alpha = {(x, alpha x)} in E x E is the zero locus of phi_alpha : E x E -> E, (x, y) -> alpha x - y, a homomorphism; so
O(Gamma_alpha) = phi_alpha^* O_E(0). O_E(0) is symmetric ([-1]^* O(0) = O(0)); the pullback of a symmetric line bundle by a homomorphism
is symmetric. Canonical metric: for a symmetric L on an abelian variety A/K there is a unique adelic metric with [2]^* Lbar = Lbar^4
(Zhang's Tate-limit construction; CITED-READ as used in YZ Ex. 1.4(3) "the f-invariant adelic line bundles extending N_i"; it is nef
for L ample and integrable for L symmetric, since L (x) H and H are symmetric ample for H symmetric ample and canonical metrics are
multiplicative). Pullback compatibility: since [2] commutes with phi_alpha, phi_alpha^*(canonical metric on O(0)) satisfies
[2]^*(.) = (.)^4 and is therefore THE canonical metric on O(Gamma_alpha) (uniqueness). The same for p_i^* O(0) (fibres f_1, f_2) and
for any symmetric polarisation H on E^k. "The archimedean part fixed by the geometry" (PLAN s1, bb S2 precision) = these metrics.
At bad primes the canonical adelic metric encodes the Neron model (the construction is adelic; no regular model is needed for the
number, only for its model-theoretic reading); the cubical metric on the Neron model (Moret-Bailly) agrees with it (FROM MEMORY,
not used).

## 3. Theorem C (cubical cancellation) and Theorem C' (archimedean in every term)

**Theorem C (PROVED; = YZ Example 1.4(3) in its mixed form).** Let A/K be an abelian variety of dimension n and Lbar_0, ..., Lbar_n
symmetric line bundles with their canonical adelic metrics. Then (Lbar_0 . Lbar_1 ... Lbar_n) = 0.
Proof. Let f = [2], a finite flat endomorphism of degree 4^n. f^* Lbar_i = Lbar_i^{4} as adelic line bundles (definition of the canonical
metric). The arithmetic intersection number of integrable adelic line bundles is multilinear and satisfies the projection formula
for finite morphisms (YZ p. 18, p. 28: (f^* xi_1 . f^* xi_2) = deg(f) (xi_1 . xi_2); multilinearity: YZ s2.1-2.2, the number is a limit
of model intersection numbers, Gillet-Soule). Hence
   4^n (Lbar_0 ... Lbar_n) = (f^* Lbar_0 ... f^* Lbar_n) = 4^{n+1} (Lbar_0 ... Lbar_n),
so (Lbar_0 ... Lbar_n) = 0. QED. (YZ state exactly this for Lbar_i in {Nbar_1, Nbar_2} symmetric ample, p. 5, as the reason their
equality case needs "L_i ample": the mixed products of two non-proportional symmetric canonical polarisations all vanish.)
Remark (the antisymmetric part). For antisymmetric canonical bundles ([-1]^* L = L^{-1}, i.e. Pic^0 classes with the Neron-Tate
metric) f^* Lbar = Lbar^2, so a product of j antisymmetric and n+1-j symmetric canonical bundles scales by 2^{j} 4^{n+1-j} / 4^n
= 2^{2-j}: it vanishes unless j = 2, and for j = 2 it is the Neron-Tate height pairing of the two Pic^0 classes (times the degree of
the symmetric part). The ONLY nonzero canonical pairing on A is Neron-Tate on A^vee(K) (x) Q, i.e. Mordell-Weil data.

**Corollary C1 (the design's Gram is zero).** On E^k (relative dimension k over O_K, arithmetic dimension k+1), for alpha, beta in
O_K and any symmetric canonical polarisation H, G_k(alpha, beta) := (Gammabar_alpha . Gammabar_beta . Hbar^{k-1}) = 0; also
(Gammabar_alpha . fbar_i . Hbar^{k-1}) = 0 and (fbar_1 . fbar_2 . Hbar^{k-1}) = 0: the pole-plane entries vanish too. The arithmetic Hodge
index (YZ Thm 1.3; hypotheses: Gammabar_alpha integrable, Hbar nef and big: met) holds with EQUALITY on the whole graph span, which is
the case "M numerically trivial w.r.t. the pairing" of YZ p. 4: the graph span lies in the radical. The sign (S2) is free and empty.
Non-symmetric auxiliary class (bb): a canonical Hbar = S (x) P with P in Pic^0(E^k)(K) contributes only through terms with two
P-factors (Theorem C Remark), i.e. Neron-Tate hhat(P) times geometric numbers, and only for k >= 3 (Hbar^{k-1} needs >= 2 factors):
Mordell-Weil data chosen with P, a constant (K1), never prime data. (Theorem C applies on E^k directly, q^* Gamma_alpha being a
symmetric canonical pullback; the push-forward step in Theorem P(i) is not needed.)
(Reading via heights: Gamma_alpha and Gamma_beta meet on the generic fibre in the torsion subscheme E[alpha - beta]; the restriction
of Hbar to it has arithmetic degree sum over P in E[alpha - beta] of hhat_H(P) = 0; Theorem C says the archimedean Green's-function
correction is zero as well.)

**Theorem C' (any other archimedean metric: archimedean in every term; PROVED).** Write each bundle as Lbar_i = Lbar_i^{can} (x)
(O, e^{-f_i}) with f_i a smooth real function on A(C) (any metric with the same underlying bundle differs from the canonical one by
such a factor). Multilinear expansion of (Lbar_0 ... Lbar_n): the term with all factors canonical is 0 (Theorem C); every other term
contains at least one (O, e^{-f_i}), whose arithmetic class is purely archimedean (0 at every finite place), so that term is an
integral over A(C) of f_i against a product of Chern forms c_1(Lbar_j^{can}) and dd^c f_j. The canonical Chern forms on an abelian variety
are the translation-invariant representatives (the curvature of the cubical metric is flat; the unique invariant form in the class).
Hence G(alpha, beta) = sum of archimedean integrals; no finite place contributes. If only the polarisation is changed (Hbar =
Hbar^{can} (x) (O, e^{-f})), the Gram is G_k(alpha, beta) = (int_{A(C)} f dmu_Haar) . (Gamma_alpha . Gamma_beta . H^{k-1})_geom, the GEOMETRIC
Gram times one constant (the invariant forms wedge to the cohomological intersection number times the Haar volume form). QED.
Consequence (K1). "Faltings heights, Chowla-Selberg, torsion-point heights" (PLAN cm) can enter only through such f (Arakelov/
Faltings metrics on omega or O(0)); they enter as constants multiplying the geometric Gram, i.e. as pole-plane / scalar data (a
Chowla-Selberg value is a Gamma-product = L'(0, chi_K)-type datum: a value, not a zero). No choice of f produces prime data.
Finite-place changes (bb F3): another integral model or a vertical twist adds terms (O(F_p) . Gammabar_alpha . Hbar^{k-1}) = log p x
geometric numbers at CHOSEN primes: constants, posited (K1), never Lambda_K(n/m). With this, "any other metric" is complete.

## 4. The geometric Gram: Theorems S, L, U (what the intersection numbers see)

Geometric intersection numbers on E_K x E_K (PROVED, standard): f_1 . f_2 = 1, f_i^2 = 0, Gamma_alpha . f_1 = 1, Gamma_alpha . f_2 =
N(alpha), Gamma_alpha^2 = 0 (adjunction, Gamma_alpha = E, K_{E x E} = 0), Gamma_alpha . Gamma_beta = #E[alpha - beta] = N(alpha - beta)
(transversal in characteristic 0). Primitive classes Gamma'_alpha = Gamma_alpha - N(alpha) f_1 - f_2 satisfy Gamma'_alpha . f_i = 0 and
   Gamma'_alpha . Gamma'_beta = N(alpha - beta) - N(alpha) - N(beta) = -Tr(alpha betabar) = -2 Re(alpha betabar).
So the primitive Gram is minus the trace form of O_K: negative definite of rank 2; inertia of the full Gram on {f_1, f_2, graphs} is
(1, 3) for every label set (COMPUTED on 80 labels in Z[i] and Z[sqrt(-5)]: (1, 3, 78); bb's identity e_alpha . e_beta = |g| + |g|^{-1}
- 2 Re(g/|g|) reproduced to 9e-16 / 4e-15; out/cal_illustrative.txt). This is Hodge index on E x E and it is EXACTLY the positivity
of the norm form on K (x) R = C.

**Why characteristic 0 recovers only |pi| = sqrt p (PROVED, two lines).** For the Frobenius lift pi at a split p = pi pibar, Hodge
index on the span {f_1, f_2, Delta, Gamma_pi} is the Cauchy-Schwarz inequality of the trace form, Tr(pi)^2 <= 4 N(pi), i.e. |a_p| <=
2 sqrt p, i.e. |pi|^2 = N(pi) = p: Hasse's bound, which for pi in O_K is the tautology N(pi) = pi pibar. In Weil's proof over F_q the
same inequality on C x C IS RH because Z(C, t) is a finite product over the Frobenius eigenvalues; over O_K it is the Ramanujan
(unitarity) bound |psi_E(p)| = N(p)^{1/2} of the Hecke character, one prime at a time, with no coupling between primes. The design
assembles infinitely many such local statements; a global statement (zeros) needs the pairing to couple all primes through the
archimedean term, which Theorem C makes zero.

**Theorem S (prime support; PROVED).** For any metrics, the finite part of G(alpha, beta) is supported on Bad(E) together with the
primes p | (alpha - beta): the finite-place contributions come from the 1-cycle Gamma_alpha cap Gamma_beta = E[alpha - beta]
meeting the divisors of the polarisation's sections, and a point of E[alpha - beta] meets the zero section at p only if it lies in the
formal group, i.e. only if p divides its order (good reduction: torsion of order prime to p injects into the special fibre). Scope (bb F1):
alpha - beta = beta (gamma - 1) with gamma = alpha/beta, so the finite part at (beta, beta gamma) is supported on
Bad U Supp(beta) U Supp(gamma - 1). It is NOT dilation-invariant (it depends on the base point beta), and the primes of gamma enter
only through beta or through gamma - 1, never as Lambda_K(N gamma). What survives of "never at the ratio's prime": the rational
dilation pairs (1, p^n), p good (p^n - 1 = -1 mod p), and p = (pi) at (1, pi^n) (pi^n - 1 = -1 mod pi). It FAILS at (pi^m, pi^n),
m >= 1 (p | pi^m: e.g. (pi, pi^2), pi^2 - pi = pi (pi - 1)), and pbar can divide pi^n - 1 (for psi_E(p) = -1 + 2i on y^2 = x^3 - x:
iff 4 | n; for the twist generator 2 + i: iff n even; COMPUTED, out/cal_illustrative_v2.txt and out/cal_illustrative.txt). R_K's
entry at ratio p^n is Lambda_K(p^n) p^{-n/2} = (#{p | p}) log p . p^{-n/2} != 0, supported at p alone and depending on the ratio
only; the design's finite entries are functions of the pair, carrying log q for q | beta (gamma - 1) with local intersection
multiplicities of torsion points, and no normalisation or archimedean choice moves a finite-place term from one prime to another. (This is the precise form of "the intersection numbers do not see
zeta_K": the geometric object at (alpha, beta) is the DIFFERENCE alpha - beta, Weil's object at (m, n) is the RATIO n/m; over F_q the
two coincide because F^a - F^b = F^b (F^{a-b} - 1) and the fixed points of F^{a-b} ARE the closed points of degree | a - b, i.e. the
primes of the function field. Over O_K the fixed points of alpha are torsion points of E, never primes of Spec O_K: there is no
endomorphism of E^k whose fixed points are the closed points of the base.)

**Theorem L (Lefschetz content = the Hecke character; PROVED).** At a split good prime p = pi pibar with pi = psi_E(p) the Frobenius
lift (the Grossencharacter value, the generator of p with pi = Frob_p on E mod p; for y^2 = x^3 - x at p = (2 + i) it is -1 + 2i,
NOT 2 + i: #E(F_5) = 8 and N(psi^n - 1) = 8, 32, 104, 640 = #E(F_{5^n}), bb F2, COMPUTED v2; N((2 + i)^n - 1) = 2, 20, 122, 640 counts
the fixed points of the quartic twist [-i] o Frob), Gamma_{pi^n} . Delta = N(pi^n - 1) = p^n + 1 - (pi^n + pibar^n) = #E(F_{p^n}),
the local data of L(E/K, s) = L(s, psi_E) L(s, psibar_E);
in the unitary normalisation the primitive entry is -2 cos(n theta_p), -(pi^n + pibar^n)/p^{n/2} = -Lambda_E(p^n)/(p^{n/2} log p): the
von Mangoldt data of the Hecke L-function WITHOUT the log p. At inert good p (supersingular, Frob_{p^2} = -p in O_K) the lift is
[-p] and Gamma_{(-p)^n} . Delta = N((-p)^n - 1) = (p^n -(-1)^n)^2 = #E(F_{p^{2n}}): again L(E)-data. So the construction's natural
L-function (S1, S3) is L(s, psi_E): the entire primitive part is the angle character u(alpha) = alpha/|alpha| of bb T2, which is the
infinity-type of psi_E. This is "recorded as a calibration fact, not a pass" (S1).

**Theorem U (where the trivial character sits; PROVED).** R_K lives on angle-invariant (norm-only) test functions (bb T3(d)): g(alpha)
depending on N(alpha) only, hence invariant under the unit group mu_w = O_K^x (w = 4 or 6). On such g the design's primitive form is
   sum_{alpha, beta} g(alpha) g(beta) (-2 Re(u(alpha) ubar(beta))) = -2 | sum_alpha g(alpha) u(alpha) |^2 = 0,
because each unit orbit contributes g(alpha) u(alpha) sum_{zeta in mu_w} zeta = 0. So on R_K's test-function class the primitive Gram
vanishes identically and only the pole form |g| + |g|^{-1} (the hyperbolic plane H of Z5 Theorem M, the classes f_1, f_2 that KT81
item 4 lets one subtract) survives. The trivial character of K sits in H and nowhere else; the Dirichlet-series identity
sum_{alpha} N(alpha)^{-s} = w zeta_K(s) is the pole-plane degree function read as a Mellin transform of the norm-form theta series
(Hecke's proof of the functional equation), a statement about the DEGREES Gamma_alpha . f_2, not about any pairing entry. This
answers S3: the design is not special to the trivial character; it is special to the NON-trivial infinity-type u, and even that only
as a Ramanujan bound.

## 5. Theorem P (towers are level-blind on the dilation classes; PROVED)

(i) E^k with the diagonal O_K-action: the graph classes of PLAN are pulled back from E x E along a projection q: E^k -> E x E (or are
graphs of alpha . Id_{E^{k-1}}, which are q^* of the E x E graph tensored with trivial factors). For symmetric canonical polarisation
Hbar on E^k, G_k(alpha, beta) = (q^* Gammabar_alpha . q^* Gammabar_beta . Hbar^{k-1}) = (Gammabar_alpha . Gammabar_beta . q_*(Hbar^{k-1}))
(projection formula), and q_*(Hbar^{k-1}) is a symmetric canonical class on E x E (push-forward of invariant classes under a
homomorphism); so G_k = 0 by Theorem C, and with a non-canonical Hbar it is c_k . G_1^{geom}, c_k > 0 (Theorem C'). Rank growth in
NS(E^k) = Herm_k(O_K) (rank k^2) sits in classes (Hermitian matrices) not indexed by the dilation monoid; Lemma W's "rank -> infinity" is
met in the wrong classes, and the dilation-indexed entries never move with k. (ii) Isogeny covers [pi^k]: E -> E is the same curve;
([pi]x[pi])^* Gamma_alpha = sum over t in E[pi] of the translate Gamma_alpha + (0, t): symmetric part + Pic^0 classes of torsion
points, whose Neron-Tate pairing is 0 (Theorem C Remark): G unchanged (times deg). (iii) Level covers by torsion: base change to
K(E[N]) multiplies every arithmetic intersection number by [K(E[N]) : K] (projection formula on the base). In all three towers the
level-k Gram on the dilation classes is a positive multiple of the level-1 Gram, which is 0 (canonical) or geometric (any f). No
pointwise convergence to -R_K is possible: the entries at ratio p^n are 0 for every k, R_K's are not.

## 6. Theorem V (the surface variant, "elliptic Habiro"; PROVED from YZ s2.3)

If the build is moved to the arithmetic SURFACE E/O_K with the torsion configuration D_a = E[a] (horizontal divisors of degree N(a);
the elliptic analogue of the cyclotomic curves C_n, with the Lubin-Tate formal group of K_p in place of mu_{p^infty}; at split p
this IS the cyclotomic theory of Q_p), Faltings-Hriljac in the form YZ p. 19 gives for degree-0 classes M = D_a - N(a) (0):
Mbar^2 = Mbar_0^2 + Nbar^2 with Mbar_0^2 = -2 hhat(M) and Nbar vertical. The class of sum_{P in E[a]} P - N(a) . 0 in Pic^0(E_K) is the
point sum_{P in E[a]} P, which is 0 (the sum of all elements of the finite abelian group E[a] = O_K/a is its unique element of order
2 if there is exactly one, else 0; nonzero only for a = (1+i) in Z[i] and a = (sqrt(-3)) or (2) type cases of 2-rank 1; in every
case a torsion point), so hhat(M) = 0 and Mbar^2 = Nbar^2 <= 0 with Nbar the vertical correction, which is 0 at every prime of good
reduction (irreducible fibre: D . F = deg D = 0 needs no correction). Hence the degree-0 Arakelov Gram of the torsion configuration
is supported on the BAD primes only; the Lubin-Tate lengths at good p | a (the elliptic analogue of C_a . C_{a p^k} = phi(a) log p,
present in the finite part) are cancelled EXACTLY by the archimedean Arakelov term. This is W2 s4-5's "archimedean = mirror of the
finite part" (sq1/tower :107, CITED-RECORD) as a THEOREM on a genuine surface, with the mirror forced by hhat(torsion) = 0: on a
genuine abelian scheme the Hodge-index sign is Neron-Tate positivity, which is vacuous on torsion. Nothing resembling Gamma_C's
kernel appears (T3(c)); the archimedean term is minus the Lubin-Tate comb plus bad-prime vertical data.

## 7. T3 (conditions on R_K): what the construction converges to, K1 against Gamma_C, global transfer (OBSERVATION)

(d) Form converged to: with canonical metrics, the zero form on O_K \ 0 labels at every level; at the generic fibre (and for any f
in Theorem C'), the form |g| + |g|^{-1} - 2 Re u(g) on functions of alpha in O_K \ 0 (NOT unit-invariant: Gamma_{zeta alpha} != Gamma_alpha),
whose restriction to the angle-invariant subspace where R_K lives is the pole form alone (Theorem U). Its positivity on the primitive
part is 2 |sum g u|^2 >= 0: the Ramanujan bound |u| = 1, Hasse. (c) K1 against Gamma_C: the canonical archimedean term at the graphs
equals minus the finite part (product formula on torsion; Theorem C), a function of the DIFFERENCE alpha - beta with support in
Supp(alpha - beta), not a kernel in log N(alpha/beta); the kernel 2 Re psi(1/2 + ir) of |d_K|^{s/2} Gamma_C(s) is produced by no theorem
on record or at source from the cubical metric, and any metric that produces it is inserted (K1), exactly Theorem H1's situation for
the torsion circle. (a)/(b): no transfer arises; K is fixed and nothing splits zeta_K, trivially.

## 8. The locator (S3), answered

(a) The GRH-sanity reading of PLAN s1: the design, if its mechanism were sound, would apply verbatim to L(s, psi) for every Hecke
character of the relevant infinity-type, because nothing in (graphs, canonical metrics, arithmetic Hodge index, lambda-tower) uses the
trivial character; its Lefschetz content is L(s, psi_E) (Theorem L), and R_K's content sits in the pole plane only (Theorem U). As bb T2
says, this cannot falsify; S4 can.
(b) The step that MUST fail, located: KT81 item 4, the pairing. With the archimedean part fixed by the geometry the level pairing is
identically zero on the graph span (Theorem C, C1, P); with any other archimedean part it is archimedean in every term (Theorem C',
SYNTHESIS (ii)); its generic-fibre part is a rank-1 Hermitian form alpha betabar (SYNTHESIS (i)) with finite support Bad U Supp(beta) U Supp(gamma - 1) at
(beta, beta gamma), not dilation-invariant and never Lambda_K(N gamma) (Theorem S), and no log p at the Lefschetz entries (Theorem L). The four candidates in the brief, in order: finite rank (Lemma W) is NOT the obstruction
(Theorem P: rank grows, in the wrong classes); the archimedean term IS (Theorem C: it is minus the finite part, Theorem V on the
surface); bad-reduction primes are a secondary gap (zeta_K's Euler product includes p | f where no Frobenius lift exists; for
y^2 = x^3 - x that is (1+i)); the intersection numbers see zeta_K only through the degree function (norm-form theta series) on H.
(c) The one-sentence reason, for the record: Weil's F_q proof works because the relative Frobenius of C over F_q acts on C x C with
fixed points = closed points of the BASE (the primes of the function field), so Gamma_{F^n} . Delta is von Mangoldt data; the CM
lifts psi_p act on the FIBRE E, their fixed points are torsion points of E, and no endomorphism of E^k has the closed points of
Spec O_K as fixed points. Hodge index on E x E in characteristic 0 is the positivity of the norm form, i.e. Hasse / Ramanujan for
psi_E, one prime at a time.

## 9. Calibration (K3, S4; CORE closure rule (i)-(v)); pre-registered in PREREG s2-s3

| Object | How it enters the design | Status | Clause | What the design does |
|---|---|---|---|---|
| DH | no CM variety, no Dirichlet-series input | UNDEFINED (F6) | (i) | fails (i) by F6; no Euler step to fail at |
| EP5 | DEFINED: K = Q(sqrt(-5)), E with CM by Z[sqrt(-5)] over H = Q(sqrt(-5), i), End(E) only: degree series w . EP5 (bb T1; COMPUTED r_{Q1} + r_{Q2} = 2 #ideals for k <= 60, r_{Q1} != 2 #ideals at k = 2, 3, 7, 8, ...) | DEFINED (S4) | (i), (iv) within-family | Theorems C, C', S, L, U, P hold VERBATIM (nothing uses h = 1): the design fails the EP5 target at the pairing (Gram 0 / archimedean / wrong support), the SAME step as for h = 1, NOT at the Euler-product axiom. Closure rule (i) FAILS. With the isogeny-class sum (Hom(E_i, E_j)) the graphs of isogenies are symmetric canonical pullbacks on E_i x E_j: Gram 0 again, no pass on zeta_{Q(sqrt(-5))} either |
| W (Weng) | no CM variety, no Euler product, no comb consumed | UNDEFINED (F6) | (iii) | fails (iii) by F6 |
| W_T, T < 1 | as W | UNDEFINED (F6) | (iv) | fails (iv) by F6 |
| zeta_K verified zeros | Gram 0 | vacuous | (ii) | nothing to be consistent with |
| lifts | nothing runs through a Weng lift | vacuous | (v) | -- |

Where h(K) = 1 enters the design (the only two places, PROVED by inspection): the Dirichlet-series identity on the pole plane
(w zeta_K vs the principal-class partial zeta), and the existence of Frobenius-lift ENDOMORPHISMS at every prime (for h > 1 the lift at
a non-principal p is an isogeny E -> E^sigma). Neither is used by the sign or by the pairing, which is why the h = 2 counterfeit is
not failed at the Euler step. A construction that claimed to pass on End(E) for Q(sqrt(-5)) would contradict KT77 (EP5's
kernel-checked off-line zero); Theorems C/C' show it cannot claim anything: the Gram is zero / archimedean there too.

## 10. The decisive test for the builders (pre-registered, PREREG s4)

E: y^2 = x^3 - x over Z[i] (CM by Z[i]; bad prime (1+i); fix the good-reduction model once, S2), p = (2 + i), p = 5 split,
pi = psi_E(p) = -1 + 2i the Frobenius lift (bb F2; with 2 + i instead, drop the identification with #E(F_5), everything else below
holds), canonical metrics on O(Gamma_1), O(Gamma_pi), O(Gamma_{pi^2}), Hbar = p_1^* O(0) (x) p_2^* O(0):
 (T1) the 3 x 3 block of TOTAL numbers G(alpha, beta), alpha, beta in {1, pi, pi^2}, is identically 0;
 (T2) its Neron local decomposition (finite local heights of the points of E[alpha - beta] against Hbar, plus the origin's term, see
      below) at (1, pi): finite part supported on (1+i) only (pi - 1 = -2 + 2i, N = 8, no 5 since pi = 3 mod pbar), archimedean part
      equal to minus it; NO log 5 at (1, pi), whereas R_K(1, 5) = Lambda_K(5) 5^{-1/2} = 2 log 5 / sqrt 5. At (pi, pi^2) a log 5 term IS
      expected (from p | pi), and at (1, pi^2) from pbar if pbar | pi^2 - 1 (for 2 + i yes; for -1 + 2i only at 4 | n, so not at
      n = 2; bb F1, PREREG_AMEND A1): these are cancelled in the TOTAL by the archimedean part and do not refute Theorem C.
      The origin (bb F5): the zero section lies in every Gamma_alpha cap Gamma_beta and in the divisor of the canonical section of
      Hbar, an improper intersection; its contribution is the normal-bundle / omegahat term, label-independent, supported on
      Bad U infinity; cm should state it in the same decomposition.
 (T3) replacing the metric on Hbar by any other changes G by c . (geometric 3 x 3 block), c = int f dmu_Haar.
Cost: PARI/GP local heights, minutes. A single nonzero TOTAL entry in (T1) refutes Theorem C and this memo is withdrawn; a log 5 term
in the finite part at (1, pi) in (T2) refutes Theorem S's support statement. A pass of (T1)-(T2) closes the design at KT81 item 4 by a theorem, independent of level and of RH.

## 11. Verdict against KT81 + SQ-2 items, and what remains

Items 0-1: the design's statement is exact enough to be killed (s2). Item 2 (alpha): E^k over O_K meets every prime with
horizontal components (the graphs are horizontal surfaces meeting every fibre), PROVED trivially. Item 3 (beta): graphs are closed
subvarieties beyond fibres, PROVED. Item 4 (gamma, K1): FAILS, theorem-grade: with the geometry-fixed archimedean part the pairing is
0 (Theorem C); otherwise archimedean in every term (C'); the finite part never carries the ratio's prime (S); its relation to R_K is
not a theorem but a contradiction. Item 5: moot. Item 6: FAILS (EP5 defined and not failed at the Euler step; DH, W, W_T undefined,
F6). Item 7: nothing to collapse. S1: content = L(s, psi_E), recorded. S2: the Hodge-index hypotheses are met (YZ Thm 1.3) and the sign
is vacuous (equality case). S3: answered (s8). S4: MET (EP5 failed at a named step, the pairing, with no false pass; bb F4); item 6 FAILS on CORE
closure rule (i), the failing step not being the Euler-product step. T3: answered (s7). Verdict this track proposes: NO at items 4 and 6.
What would still escape (honest): a configuration on E^k NOT consisting of symmetric canonical classes, i.e. Pic^0 (Mordell-Weil)
classes with Neron-Tate pairing -- these carry heights of rational points (Gross-Zagier territory: L'(1) values, not zeros), and for
y^2 = x^3 - x over Q(i) the Mordell-Weil rank is 0 (FROM MEMORY), so nothing; or non-abelian lambda-varieties (track lam). The
one thing the design does deliver is the identification of the arithmetic Hodge-index sign on a CM abelian scheme with Neron-Tate
positivity, vacuous on every class indexed by the dilation monoid.

## 12. Files, md5s, cost

- PREREG.md f79addfb49b7a466d894e2c8f4c10a02 (unchanged since written); PREREG_AMEND.md (bb F1/F2); pre-edit copy
  MEMO_pre_bb_83e3f9f4.md; bb review sq2/REVIEW_SQ2_CAL.md b3d9d98f. md5s of all files in out/MD5SUMS.txt.
- scripts/cal_illustrative.py; out/cal_illustrative.txt (COMPUTED, illustrative: inertia (1,3,78) on Z[i] and Z[sqrt(-5)],
  primitive rank 2, bb identity to 4e-15; N((2+i)^n - 1) factorisations, which are TWIST counts, PREREG_AMEND A2; r_{Q1} + r_{Q2}
  = 2 #ideals(k) for k <= 60 and r_{Q1} alone != at k = 2, 3, 7, 8, 10, 12, 15, 18).
- scripts/cal_illustrative_v2.py; out/cal_illustrative_v2.txt (COMPUTED: N(psi^n - 1) = #E(F_{5^n}) for psi = -1 + 2i, n <= 6, by the
  zeta function from a_5 = -2; F1 support illustration on {1, pi, pi^2}).
- Cost: < 1 CPU-min. No Arb, no Lean (nothing here is a numerical claim).

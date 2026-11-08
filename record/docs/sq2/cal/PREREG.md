# PREREG -- track cal (SQ-2): calibration table + GRH/trivial-character locator

2026-11-05, written BEFORE any computation and BEFORE MEMO.md. Binding: sq2/RULES.md eac63f88; sq2/PLAN.md v2.1 ad25e799
(S1-S4, T3 IN FORCE; bb REVIEW_SQ2_KT Delta 2 PASS). KT81 by reference. conjecture1_proved = False. Nothing here is progress on RH.
No PREREG predates the in-force KT (this file is the first in cal/).

## 0. What this track will do

Theory first. The only computations are illustrative (floating, labelled COMPUTED): the geometric graph Gram and its inertia on
Z[i] and Z[sqrt(-5)], and prime factorisations of N(alpha - beta) at Frobenius-lift labels. No computation decides a claim; every
load-bearing claim is PROVED (argument written in MEMO.md) or CITED-READ/CITED-RECORD.

## 1. Predictions (each with its falsifier)

P1 (Theorem C, cubical cancellation; PROVED in MEMO s2). On an abelian scheme A/O_K of relative dimension n (A = E^k), for n+1
SYMMETRIC line bundles carrying their canonical (cubical / Neron, adelic at bad primes) metrics, the arithmetic intersection number
(L_0 ... L_n) is 0. The design's classes Gamma_alpha = phi_alpha^* O_E(0) (phi_alpha(x,y) = alpha x - y) and every symmetric cubical
polarisation H are of this kind, so the design's Gram G(alpha, beta) = (Gamma_alpha . Gamma_beta . H^{k-1}) is IDENTICALLY ZERO on the
graph span at every level k, including the pole-plane entries against the fibres.
  Falsifier: a nonzero canonical triple intersection of symmetric cubical bundles on an abelian variety, exhibited by cm/ltower
  with the Neron local-height decomposition, or in the literature (it would contradict h_{L}(A) = 0 for canonical metrics).

P2 (Theorem C', archimedean in every term). For ANY other archimedean metrics on the same bundles, G differs from 0 by a sum of
archimedean integrals of the chosen functions against the flat (translation-invariant) canonical Chern forms; no prime enters.
  Falsifier: a finite-place contribution in G that depends on the archimedean metric choice.

P3 (Theorem S, prime support). Gamma_alpha and Gamma_beta meet, on the generic fibre, in the torsion subscheme E[alpha - beta]; hence
the finite part of G(alpha, beta) (for any metrics) is supported on Bad(E) together with the primes 𝔭 | (alpha - beta). For the rational
dilation labels (1, p^n), p good, the finite support avoids p (p does not divide p^n - 1); for the Frobenius-lift labels (1, pi^n),
𝔭 = (pi) is never in the support (pi^n - 1 = -1 mod 𝔭). R_K's entry at ratio p^n is Lambda_K(p^n) p^{-n/2} != 0, supported at p alone.
  Falsifier: a log p term at p in the finite part of G(1, p^n), p good, computed by cm.

P4 (Theorem L, Lefschetz content). At a split good prime p = pi pibar with pi the Frobenius lift, Gamma_{pi^n} . Delta = N(pi^n - 1)
= #E(F_{p^n}) = the local data of L(E/K, s) = L(s, psi_E) L(s, psibar_E); the geometric primitive Gram is -Tr(alpha betabar) (rank 2,
negative definite), the unitary angle character (bb T2). The trivial character sits only in the pole plane H (degrees N(alpha)),
and only as the Dirichlet series sum N(alpha)^{-s} (Hecke's theta identity), never as a pairing entry Lambda_K(n/m).
  Falsifier: a pairing entry of the design (any metrics, any level) equal to Lambda_K(n/m)(n/m)^{-1/2} on a window containing two
  distinct primes, with the matching log p weights.

P5 (towers are level-blind on the dilation classes). For the three towers of PLAN s2 (E^k with the diagonal action; [pi^k]; level
covers by torsion), the Gram on the classes pulled back from E x E is the level-1 Gram times a positive degree factor (projection
formula). Rank growth lives in NS(E^k) = Herm_k(O_K) (rank k^2), in classes not indexed by the dilation monoid.
  Falsifier: a level-k entry G_k(alpha, beta), alpha, beta in O_K, not equal to c_k G_1(alpha, beta) with c_k > 0.

P6 (surface variant, Theorem V). If the build is moved to the arithmetic SURFACE E/O_K with the torsion configuration
D_𝔞 = E[𝔞] (the elliptic Habiro), Faltings-Hriljac + hhat(torsion) = 0 give: the Arakelov Gram on the degree-0 part is the vertical
correction form Phi^2 at the BAD primes only; the Lubin-Tate (cyclotomic-type) finite lengths at good 𝔭 | 𝔞 are cancelled exactly by the
archimedean term (the W2 "mirror", now a theorem on a genuine surface). No Gamma_C kernel appears.
  Falsifier: a torsion configuration on E/O_K whose degree-0 Arakelov Gram has a nonzero entry supported at a good prime.

P7 (T3(c), K1 against Gamma_C). The cubical archimedean term at the graphs is minus the finite part (product formula on torsion),
not the kernel 2 Re psi(1/2 + ir) of |d_K|^{s/2} Gamma_C(s). No theorem on record or at source produces Gamma_C's kernel from the
canonical metric; any metric that does is inserted (K1).

## 2. The S4 treatment of K = Q(sqrt(-5)) (pre-registered as PLAN v2.1 S4 requires)

- End(E) / principal form only: the degree series is w . EP5 (bb T1, CITED-RECORD sq1/habiro/PREREG.md :27). Theorems C, C', S, L
  hold verbatim for E with CM by Z[sqrt(-5)] over its Hilbert class field H = Q(sqrt(-5), i): nothing in them uses h(K) = 1.
  Prediction: the construction FAILS on the EP5 target at the SAME step as for h = 1 (the Gram is 0 / archimedean in every term /
  wrong prime support), i.e. NOT at the Euler-product step. Under the closure rule (i) that is a FAIL of item 6 (the design does not
  fail EP5 at exactly the axiom EP5 breaks, because it consumes no Euler product).
- Isogeny-class sum (Hom(E_i, E_j), i, j over the class group): targets zeta_{Q(sqrt(-5))}; the same theorems apply bundle by bundle
  (graphs of isogenies are symmetric cubical pullbacks on E_i x E_j), so the Gram is again 0 with canonical metrics. No pass.
- The ONLY place h(K) = 1 enters the design is the Dirichlet-series identity sum N(alpha)^{-s} = w zeta_K(s) on the pole plane and
  the existence of Frobenius-lift ENDOMORPHISMS at every prime (for h > 1 the lift at a non-principal 𝔭 is an isogeny E -> E^sigma).
  Neither is used by the sign (Hodge index) or by the pairing.

## 3. Calibration table (K3), pre-registered per object

- DH: no geometric object; the design takes no Dirichlet series as input. UNDEFINED (Amendment F6: fails (i)).
- EP5: DEFINED via K = Q(sqrt(-5)), End(E) only (S4). Must fail at a named step: predicted the cubical cancellation, common to h = 1.
- W (Weng, positive control): no CM variety, no Euler product. UNDEFINED (F6: fails (iii)). No comb reading is available: the
  design consumes no comb.
- W_T (T < 1): UNDEFINED (F6: fails (iv)).
- (ii) consistency with zeta_K's verified zeros: vacuous (the Gram is 0).
- (v) lift blindness: nothing runs through a lift; vacuous.

## 4. The decisive test for the builders (pre-registered)

On E: y^2 = x^3 - x over Z[i] (CM by Z[i]; bad prime (1+i) only; fix the good-reduction model once, S2), pi = 2 + i (p = 5 split),
with the canonical (cubical) metrics on O(Gamma_1), O(Gamma_pi), O(Gamma_{pi^2}) and H = p_1^* O(0) (x) p_2^* O(0):
  (T1) the 3 x 3 block G(alpha, beta), alpha, beta in {1, pi, pi^2}, is identically 0 (P1);
  (T2) its Neron local decomposition at (1, pi): finite part supported on (1 + i) only (N(pi - 1) = N(1 + i) = 2), archimedean part
       = minus that (P3, P7); no log 5 anywhere, while R_K(1, 5) = Lambda_K(5) 5^{-1/2} = 2 log 5 / sqrt 5.
  (T3) replacing the metric on H by any other changes G by c . (geometric Gram) with c = int f dmu_Haar (P2).
A single nonzero entry in (T1), or a log 5 term in (T2), refutes the locator; then Theorem C is wrong and the memo is withdrawn.

## 5. Cost

Theory; < 1 CPU-min of Python (floating, illustrative). No Arb, no Lean.

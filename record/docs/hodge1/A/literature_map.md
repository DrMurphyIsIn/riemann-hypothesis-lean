# HODGE-1 / A: literature and derivation map for the one-prime window (2026-10-12)

**Question.** What is the most promising conceptual route to Weil positivity for g supported in [-L, L],
(log 2)/2 < L < (log 3)/2, where the only prime term is p = 2 (semilocal S = {inf, 2})?

`conjecture1_proved = False`. This file is a literature map plus derivations. It is not a proof. Tags:
PROVED (argument given here), VERIFIED-TEXT (I read the statement in the source), UNVERIFIED (abstract,
figure, or garbled extraction only), CONJECTURED. The small numbers here come from `lit_numbers.py`, with
output in `lit_numbers.out`. The PDFs were read via pdftotext in the session scratch directory.

**Answer in one paragraph.** No published argument gives Weil positivity past 2L = log 2 by a
non-numerical method. Every result past that point is a certified computation: our KWin2, Zhu
arXiv:2608.24827 up to L = 0.8, and Liu (alphaxiv, 2026) at L = 1 and 17/16. The only published
conceptual mechanisms are:

- Yoshida, Bombieri and Suzuki: log(1/a)-dominance for sufficiently small a, which is non-effective;
- Connes-Consani (CC1): the Sonin trace, for 2L <= log 2 with the poles killed.

The semilocal objects that would carry CC1 past log 2 now exist as *structure*: CCM Theorem 2 (Sonin
stability), the semilocal trace formula of Connes 1999 Theorem 4, and Li arXiv:2404.13427 (a semilocal
positive operator whose trace equals the Weil distribution minus an explicit remainder). None of them
comes with a positivity estimate. The most promising route is **Strategy II** below. It uses the
rank-one Schur split, with the near-null vector supplied conceptually by the CC2/CCM map E (the radical
of the Weil form), together with a Temple-Kato lower bound. It is the only strategy that "knows" why the
even-sector margin is 1e-7, and its fake-prime failure is built in. Strategies I and III are fallbacks
with precise kill tests.

---

## 0. Normalisation (as in PLAN.md) and two elementary identities

- Setting: H = L^2[-L, L] with sectors even and odd, f = g * g~, Q2(g) = f(log 2) + f(-log 2) = 2<g, tau g>
  where tau g(x) = g(x - log 2), and w2 = log 2/sqrt 2 = 0.490129.
- The form is W = A - w2 Q2 with A = K + P. The pole part P is +2<p,g>^2 on even g (p = cosh(x/2)) and
  -2<q,g>^2 on odd g (q = sinh(x/2)).
- Write I+ = [log 2 - L, L] and I- = [-L, L - log 2]. Each has length delta = 2L - log 2 (0.4049 at
  L = 0.549), and Q2(g) = 2 int_{I+} g(x) g(x - log 2) dx. **The prime couples only the two end caps.**

**Identity 1 (PROVED; it is CCM 2310.18423 Prop 4.6(ii)/(57)-(58) at p = 2).** Let
theta g := g - 2^{-1/2} tau g, which is w_S of the class of sigma_2 (x) g, with
sigma_2 = eps_0 - (1/2) eps_1 the generator of the Z_2^*-invariant local Sonin space (CCM Prop 4.5,
VERIFIED-TEXT). Then

    ||theta g||^2 = (3/2)||g||^2 - sqrt2 f(log 2),   hence
    w2 Q2(g) = log 2 * [ (3/2)||g||^2 - ||theta g||^2 ],
    W(g) = [A(g) - (3/2) log 2 ||g||^2] + log 2 * ||theta g||^2.

The proof is one line of expansion. `lit_numbers.py` checks it numerically on a random g; both sides
come out at -5.63143e-4. On the Fourier side, theta is multiplication by
(1 - 2^{-1/2 - it}) = L_2(1/2 + it)^{-1}. So **the prime term is log 2 times the semilocal S = {inf, 2}
norm of theta g, minus a constant**. The Euler factor at 2 enters as a norm, not as an indefinite
perturbation.

**Identity 2 (PROVED, standard).** Since 2 log 2 > 2L, the m >= 2 prime-power terms are invisible on the
window. The p = 2 symbol may therefore be taken as the full local factor:

    -2 log 2 Re[z/(1 - z)] = log 2 (1 - P(t)),   z = 2^{-1/2} e^{it log 2},
    P(t) = (1/2)|L_2(1/2+it)|^2  in [0.1716, 5.828].

This is the CCM measure density dm_S/dm_inf (CCM (6), VERIFIED-TEXT). Symbol-level positivity stays
hopeless whatever gauge is chosen:

| symbol at t = 0 | value |
|---|---|
| Psi(0) | -5.372 |
| Psi(0) with the m = 1 multiplier | -6.352 |
| Psi(0) with the full Euler factor | -8.719 |

Positivity has to come from the support restriction plus the pole.

---

## 1. Connes-Consani-Moscovici arXiv:2310.18423 (Ann. Funct. Anal. 15 (2024) 87): what holds for S = {inf, p}

VERIFIED-TEXT:

- **Theorem 1 (= Props 4.1, 4.2).** It gives the canonical form of the cyclic pair (S, xi_S) on
  L^2(X_S)^{K_S}, via the semilocal Hardy-Titchmarsh transform V_S = M_S o U_S. The measure is
  dm_S = prod_{v in S}|L_v(1/2 - is)|^2 ds.
  - eta_S(f) = class of 1_{R_S} (x) f satisfies F_mu w_S eta_S f = prod_p L_p(1/2 - is) F_mu w_inf f (47).
  - eta_S(P_lambda) is contained in P^S_lambda (Prop 4.1(ii)), and F_S o eta_S = eta_S o F~_R.
- **Theorem 2 (= Thm 4.6).** For every finite S containing inf and every lambda > 0, theta_S : f -> [sigma_S (x) f]
  is a *hilbertian* isomorphism S_lambda(R, e_inf) -> S_lambda(X_S, alpha).
  - "Hilbertian" means bounded with bounded inverse, not unitary. On the Mellin side theta_S multiplies
    by prod_p L_p(1/2 + is)^{-1} (58).
  - Prop 4.7(iii) gives <theta_S f | eta_S g> = <f | g>.
  - Prop 4.8 identifies all S_lambda(X_S) with one de Branges space B_lambda. The inner product depends
    on S, as the paper itself stresses (§4.8).
- **Theorem 4.1.** This is a *candidate* semilocal Hermite operator N_S, with eigenfunctions
  eta_S(P_n^S(x) e^{-pi x^2}), and a candidate prolate W_{lambda,S} = (H + 1/2)^2 + lambda^2 N_S.
  - Remark 4.2 says N_S o eta_S != eta_S o N_inf unless S = {inf}.
  - The Jacobi coefficients for general S, and "a second candidate for the semilocal prolate operator",
    are deferred to a forthcoming paper (p.5 and the abstract).
- **Positivity.** The intro (pp.2-3) proposes comparing "the trace functional associated to the operator
  - which is automatically positive for a selfadjoint operator - with the Weil functional". **No
  positivity statement for any S containing a prime is proved.**

The semilocal trace formula that is actually proved is Connes, Selecta 5 (1999), arXiv:math/9811068,
**Theorem 4** (VERIFIED-TEXT). For any finite S and compactly supported h on C_S,

    Tr(R_Lambda U(h)) = 2h(1) log' Lambda + sum_{v in S} int' h(u^{-1})/|1-u| d*u + o(1),   Lambda -> oo,

with R_Lambda = P^_Lambda P_Lambda. It is asymptotic in Lambda and carries no sign information. Theorem 5
there (positive characteristic) shows that the analogous formula *with the Sonin-type projection Q_Lambda*
is equivalent to RH. So the hard content sits exactly in replacing R_Lambda by the Sonin projection.

**Left open for S = {inf, 2}:**
- (a) the exact (non-asymptotic) semilocal analogue of CC1 Thm 4.7, Tr(theta(f) Pi_S) = W_inf(f) + W_2(f) + E_S(f);
- (b) any sign or size control of E_S on a window;
- (c) the semilocal prolate operator.

Li, arXiv:2404.13427 (v1, 2024; refereed status UNVERIFIED), comes closest to (a), with
S = {inf, p < mu^{-1}} (VERIFIED-TEXT):

- T = S_Lambda(1 - E_S Z_Lambda E_S^{-1})S_Lambda >= 0 (Thm 1.1).
- V(h)T is trace class with eigenvalues >= 0 (Thms 1.2, 1.3).
- Thm 1.6: trace(V(h)T) = Delta(h) - [two explicit log|v| integrals over |v| < 1], on the class
  h^(0) = h^(1) = 0.

So Delta(h) >= (remainder), the exact shape of CC1's "W_inf + E >= 0" (Cor 2.3/Thm 4.7). Li proves no
sign for the remainder. Caution: the same author's arXiv:0807.0090 RH claim was withdrawn. Re-derive
before using.

## 2. arXiv:2511.22755 and 2511.23257

**Correction to the brief.** 2511.22755 is by **Connes-Consani-Moscovici** ("Zeta spectral triples"),
not Connes-van Suijlekom. Only 2511.23257 is Connes-van Suijlekom (published as CMP 406:312 (2025), per
ref. [7] of 2511.22755).

**CvS 2511.23257 Thm 6.1 (VERIFIED-TEXT).**

- Statement: let D be a real distribution on [0, L]. Suppose the quadratic form with kernel D~(x - y) is
  a lower-bounded essentially self-adjoint operator on L^2([-L/2, L/2]), and its lowest spectral value is
  a simple isolated eigenvalue with even eigenfunction xi. Then xi^ has only real zeros.
- Proof: Toeplitz Caratheodory-Fejer (Prop 2.2), then a continuous kernel case (Thm 3.1), then the
  "spectral action" matrix structure (Thm 5.6), then Hurwitz.
- Remark 4.3 warns that D must be taken on [0, L], not symmetrised.
- **Positivity is a hypothesis, not a conclusion.** The intro says "the key difficulty ... becomes the
  verification that zero is indeed the (simple) minimal eigenvalue".

**CCM 2511.22755 (VERIFIED-TEXT).**

- Setting: QW_lambda is the Weil form on L^2([lambda^{-1}, lambda], d*u), with primes p <= lambda^2 (3.19).
  Our L equals log lambda, and the window is lambda^2 in (2, 3).
- Thm 3.6: A_lambda has discrete, lower-bounded spectrum.
- Thm 1.1 = 5.10: *assuming* the smallest eigenvalue eps_N of the N-truncation is simple with even
  eigenvector, D_log^{(lambda,N)} is self-adjoint and xi^ has real zeros equal to its spectrum.
- §6 is numerics (200 digits, first case lambda = 3, N = 120).
- **§8 "The missing steps"** names two:
  - (1) simplicity and evenness of the smallest eigenvalue;
  - (2) that k_lambda = E(h_lambda) approximates the ground state xi_lambda.
- Here h_lambda is the combination of the prolate functions h_{0,lambda}, h_{4,lambda} of
  PW_lambda = -d(lambda^2 - x^2)d + (2 pi lambda x)^2 with vanishing integral ((7.5)-(7.6)).
  E(f)(u) = u^{1/2} sum_{n>=1} f(nu) (7.2), and Lemma 7.1 gives E(h)^ = Xi.
- Fig. 4 compares log eps_lambda with log(1 - chi(lambda)), the prolate concentration defect, over
  mu = lambda^2. The values are read off a plot: UNVERIFIED.

So neither paper proves positivity with finitely many primes. **What they contribute:**
- (i) a candidate *explicit* near-null vector k_lambda for the knife-edge sector;
- (ii) the explanation that eps_lambda is a prolate concentration defect;
- (iii) the statement that a simple even ground state is the open spectral hypothesis.

Zhu 2608.24827 (abstract, VERIFIED) certifies by computation that the ground state at L = 0.8 is simple
and even. Our window lies inside that range. Our own Legendre data agree: even floor 5.6e-8, odd min
1.5e-5 at L = 0.549.

## 3. Burnol, Yoshida, Bombieri, Suzuki: positivity or a mechanism near log 2?

**Yoshida 1992** (Adv. Stud. Pure Math. 21, 281-325). I could not access the text; content as reported
by Suzuki 2606.09096 §1.1 (VERIFIED-TEXT there):
- Prop 1: odd-sector positivity implies RH.
- Lemma 2: the infimum of the Rayleigh quotient on K(a) is positive for *sufficiently small* a.
- Lemma 3: positivity on finite-codimension subspaces K_N(a).
- Thm 2: nondegeneracy on the completion is equivalent to RH.

CC1 (p.2, per our B/connes_consani_reading.md) credits Yoshida with the archimedean positivity on
support (1/2, 2) with f^(+-i/2) = 0. None of this is explicit past log 2.

**Bombieri.**
- Rend. Lincei 11 (2000) 183-233 (abstract via search, UNVERIFIED from text): the minimum on supports in
  an interval is attained; Yoshida's theorem is reproved; if only finitely many zeros are off the line,
  the number of negative eigenvalues is half their number.
- CPAM 56 (2003), "A variational approach to the explicit formula": problems A/B, Thms 4.3 and 4.4.
- Suzuki 2606.09096 (p.2, VERIFIED-TEXT) says Bombieri's continuity claim [1, Thm 5] "calls for a more
  careful analysis" and proves continuity itself (Thm 1.3).
- No explicit window.

**Suzuki 2606.09096 (v3, 2026-09-23), the unifying reference (VERIFIED-TEXT).**
- The screw function g_zeta (1.3) is the double integral of the Weil distribution. It contains
  +sum_{n<=e^{|t|}} Lambda(n) n^{-1/2}(|t| - log n), so p = 2 enters as a *ramp* at |t| = log 2.
- A_a is the Friedrichs extension of D* G_a D (Thm 1.1), and lambda_a is continuous in a (Thm 1.3).
- Near 0, g = (1/2)|t| log|t| + A|t| + primes + O(t^2), with A = 0.707546 (2.2). On (-1, 1),

      R(a, w) = -log a - (2A+1) + L(w)/||w||^2 - [prime overlaps] - a<r'' w, w>/||w||^2      (4.5)

  where L(w) = (1/4) double-integral |w(x)-w(y)|^2/|x-y| - (1/2) int |w|^2 log(1-x^2) is a Dirichlet
  form (Fourier side: log|z| + C_0, (4.6)).
- Thm 1.4 (positive, simple, even ground state) holds only for *sufficiently small* a, and (5.1) is
  stated for a < (1/2) log 2.
- At a = 0.549 the constant is -log a - (2A+1) = -1.815. The 5.6e-8 floor is therefore a cancellation
  among O(1) terms, and **perturbative log-dominance cannot reach the window**.
- The paper's value here is the framework: Krein-Langer screw functions, de Branges spaces, and a
  continuity theorem that holds without parity restriction.

**Burnol.**
- math/9902080 (VERIFIED-TEXT, abstract and intro): every local Weil term is the spectral multiplier of
  the conductor H_v = log|x|_v + log|y|_v on L^2(Q_v). On a Sonin space where f = 0 and Ff = 0 for
  |.| < 1, H_v >= 0 trivially. This is the local mechanism behind CC1, and at p it is the CCM Prop 4.5
  vector sigma_p.
- math/0112254 (Forum Math.): co-Poisson intertwining, Sonine spaces K_lambda as de Branges spaces, and
  a Krein string for zeta. Burnol says explicitly that nothing about RH follows.
- math/0208121: explicit E(z) for the cosine-Sonine de Branges spaces (abstract only, UNVERIFIED).
- No window positivity.

**Item 4 (published positivity strictly past log 2 by a non-numerical argument).** None found.
- Zhu 2608.24827 states that bounded-support positivity "is classical for supp f in
  [-(log 2)/2, (log 2)/2] (Yoshida; Connes-Consani)" and goes further only "by certified computation".
- Liu (alphaxiv "Certified Weil Positivity Beyond the Unit Window") is computer-assisted.
- CC1 states the extension only as a programme (p.2), and CC2 §2.2 shows it numerically.
- CCM 2511.22755 §8 lists the needed spectral facts as missing.
- Desogus arXiv:2609.20367 ("Three Gates") claims odd-channel positivity at all radii via a Schur
  induction with a finite computation. It is unrefereed and I have not checked it: treat it as an
  unverified claim. It is in any case not a conceptual proof in the window.

---

## 4. Candidate strategies (each chain in our normalisation)

Notation: B = K - w2 Q2 on the even sector, s = <p, B^{-1}p>. PLAN's (S) reads rho = 2s <= -1.

### Strategy II (recommended): Schur split plus a radical trial vector plus Temple-Kato

Chain, even sector (odd is analogous, with margin 9e-4):

1. **(H) Hyperplane.** C := B restricted to p-perp satisfies C >= mu_H > 0. *Standard form; NEW proof
   needed.* The measured margin is about 1.1e-3, from the spline basis.
2. **Exact Schur (PROVED, linear algebra).** If (H) holds, B has at most one negative eigenvalue, and
   W >= 0 on even g iff s <= -1/2 iff b + 2||p||^2 >= beta* C^{-1} beta. Here
   b = B(e)/||e||^2-normalised and beta is the off-diagonal part relative to e = p/||p||.
3. **Change the pivot.** The pivot e = p gives a crude bound, because ||beta||^2/mu_H is far above
   the 1e-7 margin. Pivot instead on an explicit trial vector v close to the ground state. **Temple's
   inequality** (standard) gives

       lambda_min(W_even) >= rho_v - ||(W - rho_v)v||^2 / (mu_2 - rho_v),   rho_v = W(v)/||v||^2,

   valid whenever mu_2 > rho_v is a lower bound for the second even eigenvalue.
4. **Trial vector (NEW, CCM/CC2).** Take v = restriction to [-L, L] (log variable) of k_lambda = E(h_lambda)
   from CCM 2511.22755 (7.6), or the Ritz vector in span{E(phi_n)}, n <= nu(mu) ~ 2mu - 1 (CC2 §3, as in
   B/connes_consani_reading.md §4).
   - Conceptual content (CONJECTURED, to be derived): E(h) lies in the radical of the full-line form
     (CC2), so W(v) equals the Weil form of the *outside tail* E(h) 1_{|x|>L}.
   - That makes rho_v a prolate concentration defect of size about 1 - chi(lambda) (CCM Fig. 4).
   - **The tail form has no a priori sign.** The sign of rho_v must be computed. This is the one
     knife-edge scalar.
5. **mu_2.** A lower bound comes from (H) plus min-max: the second even eigenvalue is >= the hyperplane
   minimum.

**What is standard:** steps 2 and 3 and min-max. **What is new:**
- (a) a proof of (H) at margin 1e-3;
- (b) the radical-tail identity for W(v);
- (c) the observation that the residual of v is small enough for Temple to close.

**Controls:** for a fake prime location q, E is unchanged, so v is no longer near-null and the bound must
fail. DH needs its own E_a with DH coefficients. **Cost:** one high-precision scalar W(v), one residual
norm, and one gap bound. This replaces the 60-dimensional Gram certificate. It matches the "split form"
probe queued in kwin2_one_prime_decision.md.

### Strategy I: semilocal Sonin trace (the CC1 route for S = {inf, 2})

Let Pi_S be the orthogonal projection onto M S(1,1). Here M = 1 - 2^{-1/2} theta(2) (theta = unitary
dilation, which is translation by log 2 in x), derived here from the proof of CCM Prop 4.6(ii). M is
invertible because ||2^{-1/2} theta(2)|| < 1.

1. Tr(theta(g) Pi_S theta(g)*) >= 0. *Standard* (a positive operator).
2. Tr(theta(f) Pi_S) = W_inf(f) + W_2(f) + E_S(f), the semilocal CC1 Thm 4.7. *NEW.*
   Pi_S != M Pi_inf M^{-1}, because |M|^2 does not commute with the Sonin projection. Li 2404.13427
   Thm 1.6 is a cousin, with a cutoff operator in place of the Sonin projection.
3. W(g) = Tr(...) - E_S(f) + pole terms >= -E_S(f) + pole terms. One then needs E_S <= (pole and Sonin
   surplus) on the window. *NEW:* this is the CC1 §5-6 Toeplitz analysis redone with E_S.

**Risk.** Our own archimedean version already stalls at L ~ 0.279 for the one-condition class, and the
needed margins shrink like e^{-(60..80)L^2} (ARCHIMEDEAN_PROGRAMME_SUMMARY). Strategy I survives only
if E_S is much smaller than E_inf on the window, that is, if the Euler factor in the Sonin space
cancels most of the remainder.

### Strategy III: continuation in the window (Suzuki Thm 1.3 plus Hellmann-Feynman plus Gronwall)

1. lambda_a is continuous (Suzuki Thm 1.3), and lambda_a > 0 for 2a <= log 2 (CC1/KWin; standard).
2. On the even sector, lambda_a is simple and C^1 in a, with derivative given by boundary data of the
   normalised ground state v_a at +-a. This is a Hadamard-type formula; its exact form for A_a is
   CONJECTURED and must be derived from the D* G_a D representation.
3. If lambda_a' >= -kappa(a) lambda_a with an explicit kappa (NEW), then
   lambda_L >= lambda_{(log 2)/2} exp(-int kappa) > 0.

The prime enters continuously, because the cap length delta grows from 0. The measured decay is about
exp(-57.4 L) over [0.50, 0.549]. Kill test: if -lambda'/lambda is not controlled by boundary data, drop
this strategy. Fake prime: kappa would have to blow up. That is plausible, since the q-window closes
like 1e-7.

*(Discarded: symbol-plus-gauge or Krein-extension certificates. The gauge is invisible on the window,
the pole kernel 2cosh((x - y)/2) is indefinite, and at t = 0 every gauge leaves the symbol at
-5.4 to -8.7 (§0). A positive extension of D exists under RH, namely the zeros, and Caratheodory-Fejer/CvS
describes the extremal extension once positivity is known. That is the dual of the problem, not a
route to it.)*

---

## Test quantities for B

All at L in {0.45, 0.50, 0.52, 0.549}, even and odd sectors, Legendre basis N = 24 and 40 per sector,
60 digits. Report margins as numbers with precision.

1. **(H) margins.** mu_H = lambda_min of B = K - w2 Q2 on {<p, g> = 0} (even) and {<q, g> = 0} (odd).
   Also report lambda_min of K alone there, and the end-cap test lambda_min(K - w2 1_{I+ union I-}) on
   the same hyperplanes. If the end-cap test is positive, (H) needs no prime-specific step.
2. **Second even eigenvalue mu_2 of W**, and the Temple denominator mu_2 - lambda_1.
3. **Radical trial vector.** v_E = restriction of E(h_lambda) to [-L, L], with lambda = e^L and
   h_lambda in span{h_{0,lambda}, h_{4,lambda}}, prolate PW_lambda, int h_lambda = 0 (CCM 2511.22755
   (7.5)-(7.6)). Report:
   - (a) the overlap |<v_E, xi_1>|/||v_E|| with the true even ground state xi_1;
   - (b) the Rayleigh quotient rho_v versus the floor (5.65e-8 at 0.549);
   - (c) the residual ||(W - rho_v)v||/||v||;
   - (d) the Temple bound rho_v - ||r||^2/(mu_2 - rho_v).

   Repeat with the Ritz vector on span{E(phi_n) restricted to the window, n <= 5}, where phi_n are the
   Slepian functions with c = 2 pi e^{2L} (CC2 §3).
4. **Same quantities for the fake-prime controls** q in {2 - 1e-6, 2 + 3e-5, 1.8, 2.2} and for DH. The
   Temple bound must go negative where the floor does.
5. **Semilocal remainder (Strategy I).** E_S(g) := Tr(theta(g) Pi_S theta(g)*) - (W_inf + W_2)(g),
   with M = 1 - 2^{-1/2} theta(2) acting on CC1's S(1,1). Report its top eigenvalue on the two-condition
   class next to the archimedean E_inf(g). Kill Strategy I if |E_S| >= |E_inf|.
6. **Continuation rate (Strategy III).** kappa(a) = -d log lambda_a/da on a grid in [0.30, 0.549], step
   0.005, by central differences of floors. Report kappa(a) next to v_a(a)^2 (boundary value of the
   L^2-normalised even ground state) and next to their ratio.
7. **Sanity checks from §0** (already in lit_numbers.out). Verify that Q2 is supported on cap pairs, with
   cap length delta = 0.4049 at 0.549, and that Identity 1 holds on the Legendre Gram matrices to 1e-50.

---

## 5. Addendum (2026-10-12, after notes from e9 and from the #699 author)

**5.1 The pole must be used exactly.** Under RH the even Schur margin equals
min sum_gamma |f^(gamma)|^2 / (2|f^(i/2)|^2) (e9). A strategy that drops or bounds the pole crudely cannot
see the knife edge. Davenport-Heilbronn has no pole and no knife edge, which is consistent with this.

| strategy | uses the pole exactly? | how |
|---|---|---|
| II | yes | p is the Schur pivot; the trial vector v is compared with the full W including 2<p,v>^2 |
| I | yes | the exact identity below keeps the pole terms as they are |
| III | yes | follows lambda_a of the full form |

**5.2 The exact Sonin identity, from Lean.** For every g and every support,
SoninTr(g) = archW(g) + Re E_plus(g) (`ArchS7.cc_thm47`, which is CC1 Thm 4.7). On the window this gives

    W(g) >= 0  <=>  SoninTr(g) - Re E_plus(g) + pole(g) >= w2 Q2(g).

Strategy I becomes: bound the prime coupling w2 Q2 by the Sonin trace plus pole surplus, net of E_plus.
In the Sonin picture Q2(g) = 2 Re<g, tau g>, where tau = translation by log 2, which is the dilation
theta(2). theta(2) maps S(1,1) (f = 0 on |x| < 1 and f^ = 0 on |y| < 1) onto S(2, 1/2). So the prime
couples S(1,1) with its dilate.

**Is there a published norm bound for this coupling? No.** What I found:

- **CCM Thm 2 (= 4.6) with Prop 4.7(iii).** These give only the hilbertian constants of theta_S. On the
  Mellin side theta_S multiplies by 1 - 2^{-1/2-is}, whose modulus lies in [1 - 2^{-1/2}, 1 + 2^{-1/2}],
  so ||theta g||^2 lies in [0.0858, 2.914]·||g||^2. Fed through Identity 1 this only recovers the
  trivial |w2 Q2| <= sqrt2 log 2 ||g||^2.
  Prop 4.7(iii), <theta_S f | eta_S g> = <f|g>, is an exact biorthogonality identity, not a bound.
- **Burnol (co-Poisson, math/0112254; conductor, math/9902080).** These give intertwining identities and
  local positivity of log|x| + log|y|. They give no two-scale estimate.
- **The local 2-adic side, CCM Prop 4.5.** The Z_2^*-invariant Sonin space S_1(Q_2) is one-dimensional,
  spanned by sigma_2. On the 2-adic factor the coupling is therefore fixed exactly by one vector. The
  difficulty is entirely archimedean.
- **CONJECTURED: no gain from the Sonin structure alone.** S(1,1) and S(2,1/2) both contain S(2,1),
  which is infinite-dimensional. Sonin space also contains vectors whose Mellin transform is concentrated
  near s in (2 pi/log 2)Z, where 2^{is} = 1. If so, the compression S theta(2) S has norm 1, and a useful
  coupling bound must come from the window, through theta(g) with supp g in [-L, L], and not from the
  Sonin structure alone.

**5.3 Mechanisms that make "uses log 2 exactly" natural.** Each of these breaks for a fake location q:

1. Identity 1 and the vector sigma_2 = eps_0 - (1/2) eps_1. It is F_{e_2}-self-dual, and the prime term
   is exactly log 2 times ||theta g||^2 minus a constant.
2. The map E(f)(u) = u^{1/2} sum_n f(nu). Its range lies in the radical because E(h)^ = Xi (CCM 2511.22755
   Lemma 7.1). That cancellation uses the integer 2 exactly. The trial vector of Strategy II inherits this.
3. Suzuki's screw function, in which p = 2 is the ramp (log 2/sqrt 2)(|t| - log 2)_+.

At the top of the window, positivity pins q to about 7 digits. Mechanism 2 is the one that would carry
that precision into a short, mostly conceptual argument. The single scalar W(v) at the end would still
be computer-assisted.

**5.4 Plausible range per strategy (CONJECTURED, to be tested).** The realistic first target is
2L <= 0.9. There the Schur margin is about 10^4 times larger than at L = 0.549 (e9), and the floor is
1.6e-5 at L = 0.45.

| strategy | plausible range | reason |
|---|---|---|
| II | 2L <= 0.9 conceptually up to one scalar; the full window with a computer-assisted final scalar | (H) is comfortable throughout. Temple closes if ||r||^2 < rho_v (mu_2 - rho_v), so the residual must be about 1e-2.5 relative near 0.45 and about 1e-5 near 0.549. |
| I | only slightly past log 2 (2L <~ 0.8) unless the coupling has a window gain | its error budget is CC1-type, about 1e-3 (fixed c = 2 pi on [-1, 1]); the archimedean version already stalls at L ~ 0.279 in the one-condition class |
| III | from 2L = log 2 to about 0.9, if kappa can be bounded | lambda falls by about e^{-57.4 dL}, so a provable kappa <= 60 over [0.3466, 0.45] costs a factor of about e^{-6} on a starting floor of order 1e-3 |

### Test quantities for B (additions)

8. **Two-scale coupling on the window.** Report
   gamma(L) := sup_g |w2 Q2(g)| / (SoninTr(g) - Re E_plus(g) + pole(g)) on the even and odd Legendre
   spaces (Strategy I needs gamma < 1, with a margin). Report SoninTr, Re E_plus and the pole term
   separately at the even minimiser. Also give the top singular value of the compressed coupling
   S theta(2) S restricted to span{theta(g)* e : g in the window basis}. That tests whether the window
   gives the gain that S(1,1) alone does not (5.2).
9. **Schur margin profile.** Report -1 - rho_even and 1 - rho_odd at L in {0.36, 0.40, 0.42, 0.45,
   0.50, 0.549}. Also give the RH-side check min sum_gamma |f^(gamma)|^2 / (2|f^(i/2)|^2) at the
   minimiser, to fix the 2L <= 0.9 target margin numerically.

## Sources

arXiv: 2006.13771 (CC1), 2106.01715 (CC2), 2310.18423 (CCM), 2511.22755 (CCM), 2511.23257 (CvS),
math/9811068 (Connes), 2404.13427 (Li), 2606.09096, 2206.03682, 2209.04658 (Suzuki), math/9902080,
math/0112254, math/0208121 (Burnol), 2608.24827 (Zhu), 2609.20367 (Desogus). Yoshida, Adv. Stud. Pure
Math. 21 (1992) 281-325, and Bombieri, Rend. Lincei 11 (2000) 183-233 and CPAM 56 (2003): not read
directly, content via Suzuki §1.1 and abstracts.

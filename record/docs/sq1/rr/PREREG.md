# PREREG: track rr (SQ-1), lattices and Riemann-Roch on the cyclotomic configuration

2026-11-05. Written BEFORE any computation. RULES.md 22f84669, PLAN.md 29e839d7 (v2.1, KT-SQ1 v2.1 in force) bind.
conjecture1_proved = False. Nothing here is progress on RH.

## Objects (fixed now)

Ambient surface X = P^1_Z (projective closure of A^1_Z = Spec Z[q]). Curves C_n = Spec Z[zeta_n] = div(Phi_n) in A^1_Z,
closed in P^1_Z (they do not meet q = infinity). Truncation at N: the divisors D = sum_{n | N} m_n C_n. deg D := sum m_n phi(n)
(degree over Spec Z = intersection with the vertical fibre). Degree-0 classes: deg D = 0.
Cyclotomic Gram (finite part, twoleg/W2 2.1): G(a,b) = log |Res(Phi_a, Phi_b)| = phi(min(a,b)) log p if b/a = p^{+-k}, else 0,
for a != b. The diagonal is NOT part of the record's Gram; it will be whatever the lattice definition forces (see P4).

Three candidate lattice families, all explicit:
 (L1) ambient: E_D = H^0(P^1_Z, O(D)) with the metric induced by Arakelov-admissible (Fubini-Study) Green functions on each C_n;
 (L2) restriction to the truncation curve Y_N = Spec Z[q]/(q^N - 1): O(D)|_{Y_N}, an R_N-module of Z-rank N;
 (L3) structure lattices of the (non-reduced) subscheme D (D effective): R_D = Z[q]/(f_D), f_D = prod Phi_n^{m_n},
      with the JET metric: ||x||^2 = sum_{zeta in supp D(C)} sum_{k < m(zeta)} |lambda^{-k} (x^{(k)}(zeta)/k!)|^2,
      lambda > 0 one archimedean scale (the norm of dq on the unit circle); lambda = 1 is the computed case.
chi(D) for (L3) := h^0_theta(R_D) - h^1_theta(R_D) = deg R_D = -log covol(R_D) (Bost 2.2.3, Poisson); for (L1) chi is
Faltings/He's chi-hat (CITED via he/MEMO 2, He Thm 2.8).

## Predictions

P1 (exact Gram). For (L3) at lambda = 1 the Gram matrix of the monomial basis {q^i} is integral:
    G_ij = sum_n sum_{k < m_n} C(i,k) C(j,k) c_n(i - j), c_n = Ramanujan sum.
P2 (covolume = cyclotomic Gram). det Gram(R_D) = prod_{a<b} |Res(Phi_a,Phi_b)|^{2 m_a m_b} * prod_n |d_n|^{m_n^2},
    d_n = disc Q(zeta_n), EXACTLY (integer identity) for every D with n | N, N in {2,3,4,6,8,12}, 0 <= m_n <= 3, deg D <= 12.
    Hence  deg R_D = -(1/2) [ sum_{a != b} m_a m_b G(a,b) + sum_n m_n^2 log|d_n| ]  (lambda = 1), and for general lambda
    deg R_D = -(1/2)[(D,D)_lambda + (D, K_lambda)] with (C_n,C_n)_lambda = log|d_n| - phi(n) log lambda,
    (K_lambda, C_n) = phi(n) log lambda, i.e. (K + C_n).C_n = log|d_n| = deg omega_{Z[zeta_n]/Z} (adjunction) for every lambda.
    This is an identity of ADJUNCTION shape (chi(O_D) = -(1/2) D.(D+K)), with the off-diagonal cyclotomic Gram as its quadratic
    term, no anomaly, and ONE archimedean scale lambda that moves mass between K.C_n and C_n^2 only.
P3 (ambient). In CH-hat^1(P^1_Z)_Q with admissible metrics, C-hat_n = phi(n) H-hat for ONE class H-hat (the Green-function
    constants t_n are proportional to phi(n) because all roots lie on the unit circle). Hence every degree-0 cyclotomic class
    is 0 in CH-hat^1_Q, H^0(P^1_Z, O(nD)) = Z with the generator f_D^{-n} of norm exactly 1, h^0_theta = log sum_k e^{-pi k^2}
    for all n, chi-hat(O(nD)) - chi-hat(O) = 0 for all n. The He-shape identity with the cyclotomic Gram FAILS on (L1) for
    every K: witness D = C_2 - C_1 (G(D,D) = -2 log 2 != 0 while the left side is 0 for all n). No parameter can fix a
    quadratic mismatch.
P4 (what carries the Gram). The surface-RR quadratic term splits as deg(normal bundle O_D(D)) + (arithmetic-genus term).
    The genus term carries -(1/2)(D,D)_cyc canonically (P2, gluing index). The normal-bundle term needs a surface: on P^1_Z
    it is the archimedean mirror and cancels the Gram (W2 5.1); on the formal completion along Y_N the section modules have
    infinite rank (no (W1)). So a He-shape RR with the cyclotomic Gram as quadratic term exists on no object available here
    without positing the normal-bundle metric.
P5 (degree-0 sign). The bare cyclotomic Gram (zero diagonal) is INDEFINITE on the degree-0 hyperplane: Q(C_1 - C_2 + C_3 - C_6)
    = 2 log(9/8) > 0 (deg = 1 - 1 + 2 - 2 = 0). By Theorem T no surface with (W1)-(W4) can have it as its pairing without a
    diagonal shift; the minimal uniform diagonal shift s_N (Weil normalisation e_n = C_n/sqrt(phi(n))) making the degree-0
    restriction <= 0 is UNBOUNDED in N (prediction: grows at least like log N on N = 6, 12, 24, 60, 120, 360).
P6 (rank growth, for track growth). (L1): rank 1 for every n (bounded, pairing 0). (L2): rank N for every n (bounded, chi affine
    in n, no quadratic term). (L3): rank of R_{nD} = n deg D (LINEAR, r_n = Theta(n)), h^0_theta(R_{nD}) -> 0 and
    chi(R_{nD}) = -(1/2) n^2 (D,D)_lambda - (1/2) n (D,K_lambda): quadratic with NEGATIVE sign (h^1-dominated).

## Falsifiers

F1: a non-integral or wrong Gram (P1). F2: any D with det Gram != the product formula (P2). F3: t_n not proportional to phi(n),
or the degree-0 generator norm != 1 (P3). F4: a finite-rank section module on the completion along Y_N (P4). F5: s_N bounded
in N (P5). F6: R_{nD} of rank != n deg D, or chi(R_{nD}) not quadratic in n with negative leading term (P6).

## KT-SQ1 v2.1 item 6 (K3), per object

The objects of this track (lattices (L1)-(L3), the adjunction identity) take no L-function as input: nothing is evaluated on
zeta, DH, EP5, W or W_T. Clause 6 is met VACUOUSLY for this track; the calibration of the cyclotomic Gram against zeta/W lives
in track habiro's harness, not here. The track's deliverable is structural (lattice definition, RR shape, rank growth).

## Compute plan

python-flint 0.9.0 (venv314), exact fmpz/fmpq for Grams, resultants and discriminants; Arb (acb/arb) for theta sums with a
rigorous tail bound; eigenvalue computations for P5 are COMPUTED (mpmath/numpy), the sign of the witness in P5 is CERTIFIED
(exact integer combination of log 2, log 3 evaluated in Arb). Single process, < 1 CPU-h.

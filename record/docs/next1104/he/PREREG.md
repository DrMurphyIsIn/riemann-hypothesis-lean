# PREREG: track "he" (next1104 step 5), Mattuck-Tate test on He's theta-RR

Written 2026-11-04 before MEMO.md. Theory only; no code, no Lean. Not to be edited afterwards (PREREG_AMEND.md if needed).

## The test
Run the Mattuck-Tate / Grothendieck proof of the Hodge index theorem on an arithmetic surface f: X -> Spec O_K using
He 2512.01811 (chi_X, h^0_X, h^2_X, Theorem 2.8) in place of the geometric RR, Serre duality h^2(L) = h^0(omega (x) L^v),
and Bost 1512.08946 theta-invariants in place of the vanishing lemma. Forbidden inputs: Neron-Tate heights, Zariski's
lemma on fibres (vertical intersection matrix negative semi-definite).

## Predictions
P1 (SCOUT rank 2, recorded in review_1104/SCOUT.md): the LITERAL transcription fails at effectivity, because
h^0_theta(E) > 0 for every lattice of positive rank (Bost Prop 2.3.1), so "h^0(nD) = 0 for D.H < 0" has no theta analogue
and "h^0 > 0 => effective => D.H >= 0" cannot be invoked. I expect P1 to be confirmed as stated: the literal step fails.

P2 (this track, formed after reading He Def 2.5 / Rem 2.6 / Prop 2.1 and Bost 2.3, 2.6, 2.7, 3.1 at source, before writing the
proof): the SUBSTITUTE "quantitative effectivity under bounded rank" closes the argument for the Faltings-Hriljac / Yuan-Zhang
form (deg M_K = 0 => (M,M) <= 0). Mechanism predicted:
  (a) He's h^1_X(L) >= 0 (sum of two h^1_theta and two torsion logs), so chi_X(L) <= h^0_X(L) + h^2_X(L);
  (b) for deg M_K = 0 the lattices f_* M^n and f_*(omega_X (x) M^{-n}) have rank bounded in n (<= 1 and <= g over O_K);
  (c) Bost Cor 3.1.2 + scaling (2.3.12): h^0_theta(E) <= C_r + r log^+(1/lambda_1(E)) for rank r; hence theta-growth ~ n^2 M^2/2
      at bounded rank forces a nonzero section with L^2-norm <= exp(-c n^2);
  (d) sup/L^2 comparison uniform in n for a flat (admissible, degree 0) M;
  (e) the product formula on a horizontal curve P (a closed point of X_K; 2g-1 of them suffice to avoid the zero locus) turns a
      section of sup-norm e^{-B} of N into deg P^*N >= [K(P):Q] B, while deg P^*(omega (x) M^{-n}) is linear in n.
  Contradiction, so (M,M) <= 0. The sign source is the product formula on an arithmetic curve (Bost's filter, ff1/B 3.4
  "integer-valued effectivity"), not Neron-Tate and not Zariski. Predicted verdict: outcome (i), inequality only (no equality case).

P3: the vertical (Zariski) case is NOT needed separately: M_K torsion is covered by the same argument; moreover He's RR + torsion
positivity alone gives V^2 <= 0 for a proper vertical divisor V (consistency check, predicted to pass).

## What would falsify P2 (each is a named step; MEMO.md must report which, if any, fails)
F1. He's h^1_X is not >= 0 (sign convention of deg det of the torsion modules H^1(X,L)_t). Checked against He (2.6)-(2.8).
F2. rank_O f_*(omega_X (x) M^{-n}) is unbounded in n for deg M_K = 0. (Would contradict h^0 of a degree-(2g-2) bundle on X_K <= g.)
F3. The analytic-torsion term -(1/2) log det Delta_{M^n_infty} in Theorem 2.8 is not bounded below by -(epsilon n^2) with
    epsilon < M^2/2; i.e. log det Delta of a flat unitary line bundle is not bounded above on Pic^0(X_v(C)). FROM MEMORY input.
F4. No sup/L^2 constant uniform in n for sections of omega (x) M^{-n}, M flat unitary.
F5. deg P^*N >= -sum_w eps_w log ||s(P_w)||_w fails, or P^* is not additive, or s|_P = 0 for every P in the chosen finite set.
F6. He's Theorem 2.8 does not apply to L = M^n with the metrics used (admissible on M, Arakelov on omega).
If any F_i holds the verdict is (ii) with that step named.

## Calibration (fixed now)
DH: undefined (no scheme). The mechanism uses no L-function. The hypotheses that a fake could not meet are: lattice structure in
(c) (Banaszczyk's bound is about discrete subgroups: requirement (5) integrality) and bounded rank in (b) (properness of the
fibre: a ruling with finite h^0). These are what an RR "of He's shape" for the square would have to supply.

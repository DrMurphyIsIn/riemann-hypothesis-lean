# PREREG: ORTH-1 track "convex" (geodesic convexity source), 2026-11-05

Agent orth1-convex (Fable). RULES.md 21e04f36 and PLAN.md 653a920c bind. conjecture1_proved = False.
Written BEFORE any computation. Never edited afterwards (amendments, if any, go to PREREG_AMEND.md).

## 0. Status of the track when this is written

The N1 gate (task 1) is decided by theorem in MEMO.md (drafted after this file; the theorems were derived before
any computation and use no numerics): a "Hessian of a geodesically convex functional at a point" source is state-type
in the sense of NIP-1 Theorem N1 (its Hessian form is a Gram/Kolmogorov form; existence <=> window PSD; and in the
Lott-Sturm-Villani / Bakry-Emery / Otto class the global convexity theorem contributes exactly the sign and nothing else:
the Hessian at mu_0 is the mu_0-average of pointwise local PSD forms, Lott-Villani Appendix D (D.11)). The track therefore
closes by early stop at the N1 gate. The computation below does NOT decide that; it decides two subsidiary, falsifiable
claims made in the memo about the one "natural" candidate (K1: prime jump generator on the dilation line) and about the
Levy / Dirichlet-form reading of the window Weil form (Prop C7 of the memo), and it runs the record's own engine as the
independent check of my bookkeeping.

## 1. Objects

Engine: gate0/weil_ladder/weil_arb.py (record, CITED-RECORD; Arb, python-flint), class WeilForm(L, N,
kind="leg", which in {"zeta","dh"}, gam, group="all"). Its convention (docstring): W(f) = f(0)[c_which + int_{2L}^inf K] +
int_0^{2L} [(f(0) - f_e)K + (poles, zeta only)] du - 2 sum_{n<e^{2L}} w_n f_e(log n), with c_zeta = psi(1/4) - log pi,
c_dh = psi(3/4) + log(5/pi), K_zeta(u) = 2e^{-u/2}/(1-e^{-2u}), K_dh = 2e^{-3u/2}/(1-e^{-2u}), w_n = Lambda(n)/sqrt n (zeta),
b(n)/sqrt n (DH, b = coefficients of -f_DH'/f_DH). Matrices exposed: H (Weil Gram), Harch (arch + poles + constant*G),
Hprime["all"], G (basis Gram, ~ identity), plist (the (n, label, w_n)).

Definitions used by the test (my bookkeeping, Prop C7 in the memo):
  S_w := sum_{n<e^{2L}} w_n ;  cst := c_which + int_{2L}^inf K ;  M_L := 2 S_w - cst ;
  H_E := H + M_L * G   (claimed = arch Dirichlet form + poles + sum_n w_n ||D_{log n} g||^2, D_a g = g(.+a) - g).
Since the basis is L2-orthonormal (G = I up to Arb width), lam_min(H_E) = lam_min(H) + M_L exactly.

Parameters: prec 512 bits; kind "leg"; zeta: L in {0.5, 1.0, 1.5}, N = 16, gam = 0; DH: L in {0.6, 1.95}, N = 24,
gam = 0 at L = 0.6 and gam = 85.70 at L = 1.95 (the record's modulated class, ladder section 1).
Cost bound: < 10 CPU-minutes, 1 process.

## 2. Predictions (each can fail) and what falsifies them

P1 (zeta; Prop C7 sign bookkeeping + the ladder's record). For each L: all w_n > 0; the rigorous Arb enclosure of
lam_min(H_E) has lower bound > 0 (H_E is PSD), and r_L := (lam_min(H_E) - M_L)/M_L satisfies 0 <= r_L <= 1e-4 at L = 0.5,
0 <= r_L <= 1e-7 at L = 1.0, 0 <= r_L <= 1e-7 at L = 1.5 (at N = 16 the restricted lam_min(H) is >= the N = 96 value of the
ladder: 9.3e-7, 6.3e-30, 8e-56 resp., and M_L is of order 10). Falsified by: a negative lower bound of lam_min(H_E) (my
decomposition would then not be a sum of PSD pieces: Prop C7 wrong), or r_L < 0 (window positivity failing for zeta in the
ladder's class at N = 16: against the record), or r_L above the stated caps (then the N = 16 class is far from the ladder's
minimiser; a precision statement only, recorded as such).
  Reading if P1 holds: the window Weil form is a positive Levy Dirichlet form minus the mass M_L ~ 4e^L, and window
  positivity is the statement that the Dirichlet gap of the window-killed prime+archimedean Levy generator equals M_L to
  relative precision r_L. That is the (Precision) obstruction in Bakry-Emery dress; it is the memo's point, not a result.

P2 (DH; calibration (i) of the Levy reading, named step). At L = 0.6 and L = 1.95 the DH weight list contains at least one
NEGATIVE w_n (predicted: n = 3, b(3) = -kappa log 3 < 0, kappa = 0.2840...; lag log 3 = 1.0986 < 2L for both L). Hence the DH
"Levy measure" is signed: there is no Markov generator, no entropy, no CD condition for DH; the Levy/convexity reading
fails for DH at the step "non-negative local data of the Euler product" (CORE's P* clause), BEFORE any zero is seen.
Falsified by: all DH weights >= 0 at these L.

P3 (DH; KT4 reproduction, the record's number). At L = 1.95, gam = 85.70, N = 24: the enclosure of lam_min(H_DH) has upper
bound < 0 (DH's window form is not PSD past L* ~ 1.86-1.888 in the modulated class, ladder section 1 / KT4). Falsified by:
lam_min(H_DH) >= 0 there; then I raise N to 32 and L to 2.0 once; if still >= 0 the record's L* for this class is not
reproduced at these parameters and that is reported as a finding against the ladder's numbers, not against the memo.
  Together with P2: on DH the Levy reading fails at P2's step (the axiom) and, separately, the window form fails at P3
  (through the zero). The convexity reading is therefore calibrated at the axiom, as the closure rule requires, by
  THEOREM (signed weights), not by the zero.

P4 (candidate K1, the prime Bakry-Emery Gamma_2 form; by theorem, NOT computed). Lemma C5 (memo): for any translation-
invariant symmetric operator with real symbol S(t) on the dilation line, int Gamma_2(psi) dx = ||L psi||^2 =
(1/4) int |psi_hat|^2 S(t)^2 dt, a square. So K1 is PSD for zeta, DH, EP5, Weng W and W_T alike, at every window:
it does not fail on DH/EP5 at any step (closure rule (i) FAILED), does not fail on W_T at DOM (rule (iv) FAILED), passes
W vacuously (rule (iii)). No computation is run for P4 because a sum of squares cannot be made negative by any
basis choice; running it would be theatre. If a reviewer wants the matrix, it is H_L^2 for the symmetric generator
matrix H_L in any basis.

P5 (EP5, Weng W, W_T for the Levy reading; by inspection, NOT computed with the engine, which lacks them). EP5 (the
Epstein zeta of x^2+5y^2, no Euler product): the formal coefficients of -F'/F are real and of mixed sign (F is not
multiplicative), so the Levy reading fails at P2's step, as for DH; Weng W: prime side c(p^{2k}) = 2 log p >= 0 (CITED-
RECORD next1104/cal/WENG_ZOO_DRAFT.md section 1), the Levy reading EXISTS for W, consistent with W being RH-true (rule
(iii) not failed); W_T (0 < T < 1): not a Dirichlet series in n (frequencies log n +- log T), the clause is UNDEFINED
for the Levy reading (F6) and no claim is made. These are statements about the reformulation, not tests of the memo's
verdict, and are labelled PROVED (W: CITED-RECORD; EP5: elementary, by the first non-multiplicative coefficient) in the memo.

## 3. What would change the verdict

Nothing in sections 2 changes the N1-gate verdict (theorem). A failure of P1 would show an error in my Prop C7 bookkeeping
and would be reported as such; P2/P3 failures would be reported as record discrepancies. The verdict NO under KT-ORTH1 v1
(items 2, 3, 4 failed by reduction to N1) rests on MEMO.md section 1-2 and not on this computation.

Script: tc1.py (in this directory); output tc1.out; md5s in MEMO.md.

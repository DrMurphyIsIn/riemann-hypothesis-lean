# G-variations: nuanced forms of the 199 programme (v1, lead, 2026-10-27; applies bb REVIEW_G_VARIATIONS 24af2728; planning/EXPLORATORY)

The user asked for "a targeted research dive into nuanced variations of the 199 programme". Nothing here is a result. The numbers
are EXPLORATORY (float bisection on Arb M - B: g_window_curve.py, md5 0b14c970, output c6eab0f8, using the pinned rcs_grh bfcf5805).

## V0. What the reduction actually needs (the key observation)

- Under h = 1, the Chowla-Selberg expansion gives zeta_K(sigma) >= M(sigma, d) - B(sigma, d). Since zeta(sigma) < 0 on (0, 1), this forces
  L(sigma, chi_{-d}) < 0 on the WHOLE interval I_d = {sigma in (1/2, 1): M - B > 0}.
- **I_d's shape (bb (i)).** By exact algebra, M = zeta(2s) [1 - (d_M(s)/d)^(s - 1/2)], so M > 0 exactly when d_M(s) < d. B only
  rescales d by 1 - O(e^{-pi sqrt d}), which is negligible but must be carried.
  - So IF d_M is increasing on (1/2, 1), then I_d = (1/2, d_M^{-1}(d)) for every d > 199.12077, all at once.
  - My scan computed only sup I_d. The lower end 1/2 and the interval property were INFERRED, not checked.
  - bb's point scan (evidence, not a certificate) found d_M strictly increasing at all 2001 steps. d_M is FLAT at 1/2
    (d_M ~ 199.12077 + 1.07e3 delta^2, as the functional equation's s <-> 1 - s symmetry suggests), so a certificate needs an analytic
    expansion near 1/2.
  - Proving d_M increasing also closes rcs_grh's open H4.
- **What a contradiction needs (bb (ii): the CLOSED window).** At sigma* = sup I_d, M - B = 0 gives only Z_Q >= 0, i.e. L(sigma*) <= 0, and
  L(sigma*) = 0 is CONSISTENT with h = 1. So a contradiction needs ANY ONE of:
  - (a) L(sigma, chi_{-d}) >= 0 at a point of the OPEN interval I_d (at sigma* only L > 0 counts);
  - (b) no real zero in the CLOSED window [sigma*(d), 1), i.e. beta < sigma*(d). Equivalently, no zero in (sigma', 1) for a
    certified interior sigma' with M - B > 0 strictly.
- The uniform strip (S) is the special case "(b) with a fixed sigma_0 for all d >= D". The 652 crossing is unaffected: 7/8 is an
  open half-plane, and sigma*(d) > 7/8 strictly for d > 653.99.

## V2. The per-d window and the requirement curve (COMPUTED, exploratory)

| d | 200 | 260 | 300 | 400 | 500 | 652 | 1000 | 2000 | 1e4 | 1e5 | 1e6 | 1e7 | 6.5e7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| w = 1 - sigma*(d) | 0.471 | 0.289 | 0.246 | 0.187 | 0.154 | 0.125 | 0.092 | 0.058 | 0.022 | 0.0064 | 0.0020 | 0.00061 | 0.00024 |
| c_req = w log d | 2.50 | 1.61 | 1.40 | 1.12 | 0.96 | 0.81 | 0.63 | 0.44 | 0.21 | 0.074 | 0.027 | 0.0098 | 0.0043 |
| kappa_req = w sqrt d | 6.67 | 4.66 | 4.26 | 3.73 | 3.45 | 3.20 | 2.90 | 2.59 | 2.23 | 2.03 | 1.95 | 1.93 | 1.92 |

- **One curve unifies every zero-input route in the survey.** An explicit bound (1 - beta) log q >= c(q) gives D0 = min{D: c(q) >=
  c_req(q) for all q >= D}.
  - 7/8 (1 - beta >= 1/8, so c = log q / 8) meets c_req at q = 652. That is CN-1's d <= 652.
  - Kimura's chain constants (about 0.0043 near log q = 17.7) meet c_req near 6.5e7. That is the survey's 6.47e7 row.
  - Leaderboard QRH improvements (0.8746 to 0.874) move only the crossing near 652.
- **What 652 -> 199 needs:** a uniform statement for the conductors q in [200, 652], with CLOSED windows from w = 0.47 (q = 200) to
  0.125 (q = 652). (bb counts 137 fundamental d there. That count is for orientation only and is NOT the framing, since it invites
  the finite reading.)
- **U3 in operational form (bb).** The statement must hold for all odd primitive real chi of conductor q in [Q0, Q1], as a function
  of REAL q, using no per-chi values except properties every such chi has, with a mechanical audit (like KT-KC1's A1).
  - Under U3, a per-conductor computation does not count. That kind of computation is exactly what shows these characters have no
    real zeros at all (Watkins; Platt-Trudgian, FROM SECOND-HAND).
  - So the analytic content of "199 via CS" is: a UNIFORM argument giving beta < sigma*(q) (strict) for small conductors.
- **Asymptotically the requirement is WEAK** (kappa_req -> 6/pi = 1.91, a sqrt-scale bound). Large q is already covered (Kimura). The
  difficulty is concentrated entirely at SMALL conductors.

## V3. Pointwise positivity

- By V0(a), L(1/2 + eps, chi_{-d}) >= 0 (a point of the OPEN interval I_d) for all d >= 200 would already give D0 = 199, since the OPEN interval (1/2, sigma*(d)) always contains
  1/2 + eps for d >= 200.
- So nonnegativity near the central point suffices. That is a Chowla-type conjecture: L(1/2, chi) >= 0 for real chi follows from GRH,
  and is open unconditionally (FROM MEMORY).
- More generally, P(sigma_0): "L(sigma_0, chi_{-d}) >= 0 for all d >= d_M(sigma_0)" gives D0 = d_M(sigma_0). It is weaker than the
  strip at sigma_0.
- **Question for G2:** is anything known about the SIGN of L(sigma_0, chi) at a fixed sigma_0 in (1/2, 7/8), uniformly in q, that is
  not a corollary of a zero-free region?
- **Zero-count parity (bb).** L(1) > 0, so L(sigma_0) >= 0 means an EVEN number of real zeros in (sigma_0, 1), counted with
  multiplicity, while h = 1 forces an ODD number. This is not to be confused with sieve parity.

## V4. A collision with a Goldfeld-Schinzel-type bound (bb: plausible and EXPECTED, prior LOW, read priority MEDIUM)

- Under h = 1, Z_Q ~ 2 zeta(2) + 2 pi/(sqrt d (s - 1)) near 1, so the forced zero sits at 1 - beta ~ 6/(pi sqrt d). That is Lemma Z's
  6/pi.
- The Goldfeld-Schinzel main term (FROM MEMORY, bb's recall as well) is (6/pi^2) L(1, chi) (sum' 1/a)^{-1}. With h = 1 (one form,
  a = 1, L(1) = pi/sqrt d) it equals 6/(pi sqrt d), the same value.
- So it is the SAME Epstein expansion, and bb recalls 6/pi^2 as sharp: there is no first-order gain.
- Questions for the source read:
  - (1) Is it asymptotic, or an explicit inequality?
  - (2) Is it derived from the same form expansion (and so circular)?
  - (3) If independent, is c > 6/pi^2, or does the error term have a usable sign?
- It applies to large q only, where 7/8 and the v7 tail already apply, so it CANNOT move 199.

## V5. The hybrid inside the reduction (G3, refined)

- The determinant method uses R1-R3 rigorously through prime sums.
- In the CS reduction, R1 (all p < q/4 inert) makes the "head" of L's Euler product behave like zeta(2s)/zeta(s), which is negative on
  (1/2, 1). That is the heuristic reason h = 1 forces negativity.
- A rigorous two-sided use (the CS upper and lower information, plus R1-R3-based prime sums for L near sigma*(q)) is the G3 question,
  now with explicit targets: the window widths w(q) of V2 for q in [200, 652].
- This uses h = 1 inside the REDUCTION, not as a zero-free input, so U4 is not violated. The same status as the determinant method.
- **KT branch (bb).** V5's inputs (R1-R3) are FALSE at h > 1 BY DESIGN, so KT-G0's Gate 1 would kill it. V5 is a CLASS-NUMBER
  argument (the determinant-method class), not (S).
  - KT-G0 is branched (proposed): zero-input candidates (A, B, C, V3, V4, and D as a zero-free argument) go under (2) and (3).
    h = 1-using candidates (V5, and D as a class-number argument) go under KT-KC1's A1-A3 discipline: real-q field-free bands, a
    bridge with R1-R3 and the deny-list, and mechanical assembly.
  - V5's bands face the same p-/p+ problem as sieve.row_check, so that structure is reused.

## V6. The floor of the reduction itself (correct, granting d_M increasing; Bateman-Grosswald is still to be cited at source)

- 199 is the floor of ANY argument using only the sign of zeta_K on the real axis. For d in (163, 199], a hypothetical h = 1 field's
  Z_Q has no real zero in (1/2, 1): the Bateman-Grosswald threshold k = sqrt(d)/2 > 4 pi e^{-gamma} = 7.0555 (FROM MEMORY).
- Going below 199 needs information beyond real-axis signs (complex points, or several forms). This is out of scope; recorded for
  completeness.

## G-track changes (bb-agreed; for the user's approval with KT-G0)

- **G4 (YES), first item:** a certificate that d_M is increasing on (1/2, 1), with an analytic expansion near 1/2. It also closes H4.
  Then the certified sigma*(q) for the fundamental q in [200, 652], and c_req to 1e8, with the CLOSED-window convention.
- **G2** adds Goldfeld-Schinzel, Haneke and Pintz (MEDIUM priority, with the three questions), plus Bateman-Grosswald and the V3
  sign question.
- **G1** is cut to the DEGENERATE step.
- **G3** targets the V2 windows, under the right KT branch, stated at its top.
- **KT-G0** is branched as in V5. This is a change to the PROPOSED KT-G0, which the user approves before any G memo runs.

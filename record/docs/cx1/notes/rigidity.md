# CX-1 lead note: the admissible comb body and rigidity (lead, 2026-10-18; design note, not a memo of record; scores nothing)

conjecture1_proved = False. Prompted by X3 (ledger.md 35088d8b, unreviewed) and the user's suggestion to turn this to advantage.

## Objects (PROVED, elementary)

Fix the archimedean data (Γ_R(s), q = 1) and ζ's pole (r = 1). For a weight vector w = (w_n)_{n ≥ 2} on the atoms at ±log n
(W1's normalisation: ζ has w^ζ_n = Λ(n) n^{−1/2}), let Q_L^w = arch + pole − Σ_n w_n·atom_n on the window class at L, and

  S_L := { w : Q_L^w ⪰ 0 }   (only the coordinates with log n ≤ 2L enter).

1. S_L is closed and convex: Q_L^w(g) is affine in w for each g, so S_L is an intersection of closed half-spaces.
2. Nesting: the window classes nest, so a w with Q_{L'}^w ⪰ 0 has Q_L^w ⪰ 0 for L < L'.
3. RH ⇔ w^ζ ∈ S_L for every L (the window criterion; KWin/KWin2 prove it for 2L ≤ 1).
4. The one-prime and two-prime functions of X1a are slices of S_L: c*_L is the support function of S_L in the direction e_2 at the
   other coordinates' ζ values, for 2L < log 3 (where e_2 is the only coordinate).

## What X3 adds (CERTIFIED, unreviewed)

X3's certificate (a): for each of 14 windows, w^ζ + t·e_n has a certified negative Rayleigh quotient for t > tol_n(L) = U_L/S_n. So
the chord of S_L through w^ζ in the direction +e_n has length at most tol_n(L) on that side, and tol_2(L)/w^ζ_2 falls from 6.3e−6
(L = 0.54) to 1.2e−28 (L = 1.0). These are unconditional statements: no RH is assumed.

## The rigidity question (OPEN; the lead's framing)

**R1 (conditional rigidity).** Assume RH. Is w^ζ the unique point of ∩_L S_L within w^ζ + c_00 (perturbations of finitely many
weights)? Sketch of what a proof needs: λ_min(ζ, L) → 0 is UNCONDITIONAL (W3.2's radical bound, PROVED modulo admissibility); if the
window minimisers g_L also satisfy liminf_L |(g_L ⋆ g̃_L)(log n)|/‖g_L‖² > 0 with both signs available along subsequences, then
every finite perturbation leaves S_L for large L. The open input is the minimisers' autocorrelation at log n.

**R2 (what rigidity would and would not buy).** Rigidity does not prove RH. It turns RH into an EXISTENCE question: some point of
∩_L S_L near w^ζ, i.e. a positive spectral measure with ζ's archimedean data and Fourier support on {±log n}; uniqueness would then
force it to be ζ's comb. Existence is Hilbert–Pólya-strength. Under the record's obstructions this is expected to be hard; the
reframing's value is that positivity is OVERDETERMINED: the archimedean data plus positivity on all windows pin the primes.

**R3 (testable now, unconditional, banking-free reading).** The shape of S_L near w^ζ: its widths in the coordinate directions and
in the exact-identity directions (Λ(4) = Λ(2), Λ(6) = 0, X3's "dimension, not precision"), both signs. A quantitative statement of
the form "every w ∈ S_L with w_n = w^ζ_n for n ≠ 2 has |w_2 − w^ζ_2| ≤ tol" is a certified one-sided fact today (X3); the two-sided
version needs a certified LOWER bound on λ_min, i.e. positivity, available only where POS is proved (2L ≤ 1).

## Use in CX-1

- X2: Type (B) candidates must be built from exact identities (X3); R1's minimiser condition is a concrete analytic statement a
  Type (B) argument would have to be consistent with.
- X4: if CX-1 ends in the obstruction, R1–R3 give its positive content ("positivity pins the primes to τ(L)"), stated with the
  scope sentence of KT-CX1 v2 §C.
- A possible track X5 (not launched; after X1a reports): compute S_L's local shape near w^ζ (both signs, coordinate and identity
  directions) and test R1's minimiser condition numerically. Launch only with the user's word.

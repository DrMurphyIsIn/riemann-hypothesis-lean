# WALL-4: attacking the wall as sharpened by WALL-3 (P, E)

2026-10-15. Written by the lead. Independent auditor: bb. All AI work. conjecture1_proved = False. WALL-3
tracks R (resonance) and B (the ζ-strength Beurling fake) are still running; their results feed in when they land.

## The wall now (WALL-1/2/3; paper v1.2 §8; wall3/P/turan.md and wall3/E/fe.md, both reviewed)
- **The missing step.** Given density, RH needs a LOWER bound on near-coincidences near a hypothetical off-line zero
  (F1's (W), equivalent to RH). Every tool examined gives only upper bounds.
- **WALL-3 so far.**
  - Turán + integrality: NO. KT20 (self-normalisation / derivation from a zero-free region) and KT21
    (positivity–growth reach, uniform growth only).
  - Functional equation: NO. KT22: FE inputs offered as a source of a lower bound are dead. It is carved out for
    Hardy/Selberg/Levinson/Conrey.
- **The ingredient lattice.**
  - The genus-2 FF fake refutes FORMAL FE + product over places + integrality.
  - DMV/BZ refute EP + (R) + weak (F) + density.
  - EP5/DH refute FE + integrality.
  - **No known object refutes: archimedean Γ-factor + FE + Euler product over independent primes + density +
    ζ-strength (F).**
  - Those are essentially the Selberg-class axioms. Conjecturally no Selberg-class element violates GRH, so the
    missing calibration object for this combination is conjecturally NONEXISTENT. That is a structural statement
    about the wall.
- **The weak target.** A lower bound T^κ (κ > 0) for ONE fixed disc. DH and the FF fake SATISFY it, so nothing
  calibrates it from the "no" side.

## Tracks
- **S. The Selberg-class axiom audit** (S/).
  - Make the observation above precise.
    - Which axioms of the Selberg class S (Dirichlet series, analytic continuation, FE with Γ-factors, Ramanujan,
      Euler product) does each WALL-1/2/3 mechanism actually use?
    - Is "a mechanism using exactly the S axioms + density" equivalent to "GRH for all of S", or weaker?
    - What is known unconditionally for all of S: Kaczorowski–Perelli degree classification (d < 2), zero-density
      for S (Kaczorowski–Perelli), Conrey–Ghosh, Bombieri–Hejhal, Selberg's orthonormality conjecture?
  - Build "almost-S" fakes, each violating exactly ONE axiom, with off-line zeros, as calibration per axiom: drop
    Ramanujan, or drop polynomial Euler product (allow general Euler product), or a non-standard Γ-factor.
  - Which axiom is load-bearing for the empty step? Is there a Selberg-class-internal reason the calibration object
    can't exist that is weaker than GRH?
  - Kill test proposals: KT26+.
- **W. Calibrating the weak target** (W/).
  - Nothing calibrates the fixed-disc T^κ target from the "no" side. Find an object with an off-line zero whose
    recurrence near that zero is sub-polynomial (violating T^κ), together with the ingredients it has.
  - Candidates:
    - BZ (F1's float scan found recurrence only at τ ≈ 0 and τ ≈ −2γ; is that a theorem for finitely-many-zero
      objects?);
    - DMV;
    - Selberg zeta (finitely many real exceptional zeros);
    - Beurling systems with isolated off-line zeros.
  - If such an object has an Euler product + (R) + density, then the weak target is NOT a consequence of those, and
    the tracks must say exactly what extra it needs.
  - Use F1's recurrence-set machinery (wall2/F1/), the harness (wall2/H/) and Telperion Arb (arb_fakes on Arda main
    2dfc6eeee; pass poles= for boxes containing s = 1).
- **Telperion:** WALL-3's track T (wall3-T-telperion) continues and also certifies WALL-4's numerics. Tracks
  coordinate with it via wall3/T/TOOLS3.md.

## Rules
Same as WALL-3 (wall3/PLAN.md §Rules).
- Labels; primary sources where claims matter.
- Kill tests from KT26 up (KT20–25 are WALL-3: P 20–21, E 22, R 23, B 24–25); the lead assigns final numbers.
- At most 2 heavy processes per track; no Lean, no git.
- Any claimed full lower bound is a BUG to hunt (it would prove RH).
- Each track states its weaker target up front.
- Every report goes to bb before promotion.

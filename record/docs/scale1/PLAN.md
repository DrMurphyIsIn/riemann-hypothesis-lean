# SCALE-1: a Hermitian polarization from the scaling direction (2026-10-13)

## Goal and honest framing
The open core of RH, attacked at its sharpest point: an archimedean positivity structure coupled to the primes, the
analogue of the Hodge index theorem on a surface, with the sign coming from the continuous scaling flow rather than
from discrete Hecke data. Nobody has this construction yet. Others' decades without success are evidence of difficulty, not of
impossibility (operator, 2026-10-13). So the aim is to try to BUILD it: candidates pushed as far as they go, with
only proved impossibilities counted as obstructions. Ambition in the attempt, honesty in the report.
conjecture1_proved = False.

## What the programme already knows (do not redo; read first)
- **23's revised hypothesis (H1).** The sign must be a HERMITIAN polarization born at the archimedean place and
  propagated to the global square: ASSESSMENT_RH_2026-10-12.md, section 4 and the "Synthesis across
  the three surveys".
  - Deninger, arXiv:2204.02714 (PROVED): no real-coefficient Weil cohomology for Spec O_K. The loopholes are
    Hermitian/complex or infinite-dimensional theories.
  - The only native positivity near the problem is the polarized twistor structure at ∞ (twistor P¹; Connes-Consani,
    "The Absolute Twistor Line", arXiv:2609.00299).
  - Missing piece (d), a polarization propagated from the twistor positivity at ∞, is UNATTEMPTED.
- **Gate 3 (23).** W_∞ is Burnol's operator log|x| + log|ξ|. It splits as
  W_∞(g) = (ψ(1/4) − log π)‖g‖² + (positive jump energy, density e^{u/2}/sinh u), so ALL the archimedean negativity
  sits in one diagonal constant, ψ(1/4) − log π ≈ −5.37.
- **Gates 6 to 8 and RR-□ (23, e9).** Weil's proof first fails over ℚ at the Hodge index. Conjecture RR-□, a
  Riemann-Roch index identity on a constructed square, implies RH: kernel-checked, PRs #711/#712.
- **e9's function-field filter.** Hodge index over Galois-automorphism graphs depends only on zero COUNTS; the sign
  comes only from the q-Frobenius graph, the degree-averaged Hecke operator, whose number-field analogue is the R_{>0}
  scaling direction ([auditor's tree]/q2_funcfield/FUNCFIELD_FILTER_2026-10-12.md).
- **Gate 5 (d-ladder).** de Branges and Lax-Phillips structures below shift 1 exist exactly when ζ is zero-free there:
  they RECORD a zero-free region rather than produce one. Any candidate must pass "existence without zeros".
- **Local Lefschetz (lefschetz/STATUS.md).** At each prime, the weight is a genuine geometric fixed-point
  term. Every place has the shape "positive transverse weight off the diagonal plus a finite part on it".

## Phase 0 (no Lean; two agents in parallel)
- **A `twistor-polarization`.** Does the polarized twistor / R-Hodge structure that realises Γ_R produce a positive
  term which exactly accounts for W_∞'s diagonal constant ψ(1/4) − log π?
  - Read Serre/Deninger 1991 (Γ-factors as regularised determinants of R-Hodge structures), Simpson's twistor
    picture, and CC 2609.00299.
  - Write the Hodge-Riemann bilinear form for the relevant weight and Tate twist.
  - Compute what it gives on test functions in our normalisation, against gate 3's decomposition.
  - Output: A/twistor.md, with numbers and scripts.
- **B `similitude-model`.** Rosati/similitude on Deninger's Frobenius suspension over a curve C/F_q.
  - Make explicit the positive-definite Hermitian form scaled by e^t under the suspension flow (Frobenius =
    time-log q map), which forces the flow spectrum onto Re = 1/2.
  - Identify exactly which arithmetic input produces its positivity (Rosati positivity / theta divisor / Riemann-Roch).
  - Determine which axiom the Carlitz and Davenport-Heilbronn-type fakes violate.
  - State the ℚ-target precisely ("similitude polarization"), with its relation to RR-□ (equivalent, weaker or
    stronger) and to the gate-5 existence test.
  - Output: B/similitude.md, with numbers and scripts.

### Gate 0 (gates/gate0.md)
- **GO for A**, if the twistor form demonstrably produces the diagonal constant's sign and size, or a precise positive
  replacement for it.
- **GO for B**, if the similitude target is strictly weaker than RH and not already equivalent to a zero-free statement
  (i.e. it passes gate 5's existence test in principle).
- **Otherwise**, record the obstruction precisely.

## Rules
- No Lean builds, no git commits or pushes. Write only under scale1/.
- Pin BLAS threads; use mpmath for small quantities.
- Mark each claim PROVED (with argument), COMPUTED (with script), CITED (with arXiv id and theorem) or CONJECTURED.
  Mark citations not read in full as UNVERIFIED.
- Never present a reformulation of RH as progress.

## Revision after 23's reply (2026-10-13)
- **Agent A is DROPPED as a separate agent.** Gate 3 (g3_arch_polarization.md) already tested twistor and
  polarized-Hodge candidates: they reduce to H - Phi(0), a shift by exactly the constant, with no polarization.
- **The constant is a band.** The one constant ψ(1/4) − log π = −5.372 produces a whole band of negative directions,
  |t| < r0 = 6.2898, with negative index about 2L·r0/π on half-width L. A compensating positive term must cancel that
  band, not one direction.
- **The archimedean place alone is blind to DH,** which at ∞ is an odd character mod 5. A step where the primes
  enter is required.
- **A's live remnant is folded into B as the "band condition":** any ℚ-target must say how the prime terms cancel
  the archimedean band.
- **B's reading list (23):**
  - gate6/g6_ff_dictionary.md: on curves the sign comes only from the ampleness of f1 + f2 via Riemann-Roch on the
    surface; an on-circle fake with N1 < 0 passes Hodge index and fails only effectivity.
  - gate6/g6_transport.md (Lemmas A and B).
  - RRSquare*.lean on main (collapse, hodge_index_of_domain).
  - e9's FUNCFIELD_FILTER (positions filter, Carlitz) and krein_filter (Krein-Langer).
  - gate4/g4_axis_half.md, gate5/g5_dladder_structures.md, and ASSESSMENT sections 7 to 13.

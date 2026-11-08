# WALL-5: digging deeper (the user: "very intriguing and beautiful; dig deeper")

2026-10-15. Lead: session e4. Independent auditor: bb. All AI work. conjecture1_proved = False.
- Inputs:
  - the lead's notes N1–N4 (wall5/LEAD_NOTES.md), which are HEURISTIC and to be checked;
  - WALL-3 B (wall3/B/beurling3.md: the twist ζ_TW, Beurling-RH(θ), KT24/KT25);
  - WALL-3 E (the genus-2 FF fake);
  - WALL-4 S/W, which are running in parallel.
- The rules are those of wall3/PLAN.md §Rules.
- Kill tests are numbered KT30 and up. The lead assigns final numbers; KT26–29 are reserved for WALL-4.

## Tracks
- **D1. The θ–β frontier for Beurling systems** (D1/).
  - (a) Verify or refute N2. Derive the twist's mean-square and pointwise θ as functions of η = sup Re of ζ's zeros
    and β0, rigorously.
    - Is "unconditional constructive θ < 1/2 with a zero beyond (1+θ)/2 needs η < 3/4" correct?
    - What do the project's 7/8 (unrefereed replay) and Liu's 0.874957 (unrefereed preprint) give?
    - What does the classical unconditional Vinogradov–Korobov region give?
  - (b) Check N3's continuous construction: a smooth prime density with a planted oscillation.
    - Compute ζ_P exactly or numerically, and the achievable θ (mean-square and pointwise).
    - Compare with Broucke 2409.10051 §6.1, read from the primary source. Is (1+θ)/2 exactly the
      continuous-world limit?
    - Can damping the planted factor's vertical growth beat it?
  - (c) The regime θ < 1/3, below where B's integer twists stop. Find a discrete construction with an off-line zero,
    or a method obstruction. Keep (a) a method obstruction separate from (b) a non-existence theorem.
  - (d) Beurling-RH(θ): β ≤ θ + 1/2. Search for a counterexample at some θ > 0; any construction beating the twist
    line. Or find the structural reason twists are extremal.
- **D2. The archimedean place and the FF/Q asymmetry** (D2/).
  - Make N4 precise.
    - Does an FE with Γ-factors of positive degree force non-lattice (rank ≥ 2, or infinite-rank) frequency sets,
      so that FF-type periodic fakes are excluded?
    - Use Kaczorowski–Perelli degree theory, read from primary sources: degree 0, the classification of degrees
      below 2, the structure of S#.
  - Are there "hybrid" objects with an archimedean Γ-factor but lattice-like frequencies? Or a theorem forbidding
    them?
  - Establish: Γ is necessary (any mechanism not using it is refuted by FF fakes) but not sufficient (DH/EP5).
    Precisely which Γ-property (degree, conductor, the FE itself, Stirling growth) is what the FF fakes lack?
  - Relate this to paper v1.2's archimedean-end results (Gate 10: twist-invariant, DH-blind). Does that combine with
    N4 into a sharp statement: the archimedean place is necessary for the empty step, but its only contribution is
    excluding periodic fakes?
- **Telperion:** wall3-T-telperion certifies D1/D2 numerics (Arb), and kernel-checks finite facts where cheap.

## Gate
Every result goes to bb. For each track: GO / NO / OPEN, with exact statements and labels.

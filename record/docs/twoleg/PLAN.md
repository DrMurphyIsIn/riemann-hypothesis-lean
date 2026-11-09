# TWOLEG: the two-leg object over Q (2026-10-13)

## Aim (operator)
Find or design the two-leg object over Q: the analogue of a curve times itself with a separate Frobenius on each
factor, carrying a sign that constrains the PHASES. Ambition in the attempt, honesty in the report.
conjecture1_proved = False. A reformulation of RH is never progress.

## Target, as sharpened by gates 1-9 (23's ASSESSMENT §14) and LY-1
Over F_q the object is C×C (= the base of GL₁ shtukas with two legs; Drinfeld's lemma), with partial Frobenii F×1 and
1×F. Weil's sign is the Hodge index on NS(C×C), applied to span{fibres, Δ, Γ_{F^n}}. It bounds the trace Σα^n, a sum
over PHASES, for every n. Over Q we need:
- **T1** two commuting "partial scalings" (an R₊² or (Q₊^×)²-type action) whose diagonal recovers the scaling flow of
  the adele class space, with periodic data of length log p (Deninger/Connes);
- **T2** an intersection pairing on graph-type classes Γ_{(a,b)} whose Gram matrix is DERIVED, not inserted, and equals
  the Weil form (G1: no inserted Weil, so no collapse into RH);
- **T3** a sign (Hodge-index / Riemann-Roch / RR-□ type) that constrains the phases. G5 (LY-1): it must distinguish ζ
  from its unimodular twists z_p → e^{iθ_p}z_p. G2: positions filter. G4: archimedean band |t| < 6.29. Plus the DH
  control and the collapse guard;
- **T4** the local pieces must match what is proved: the local Lefschetz term 1/|1−u|_p at p (lefschetz),
  and W_∞'s end constant ψ(1/4) − log π.

Known constraints that must not be re-derived:
- Lemma C: Rosati-positive continuous scalings are not map-induced.
- The weight lemma: ζ is never in a pure non-toric H¹.
- Hom(E_p, E_q) = 0 (conjectured).
- Characteristic one sees only |z|; the angle lives on the real FF curve.
- Modulus vs phase: every known sign controls √p only.
- Deninger 2204.02714: no real-coefficient Weil cohomology.

## Phase 0: three agents, no Lean, no git
- **A `tl-landscape` → A/landscape.md**
  - **Existing two-leg objects and where each stops.**
    - Fargues–Scholze: Spd Q_p ×_{Spd F_p} Spd Q_p with partial Frobenius (Y/φ^Z), local shtukas with two legs,
      Drinfeld's lemma for diamonds.
    - The archimedean leg: Scholze's twistor-P¹ geometrisation of real local Langlands (2024), CC's absolute twistor
      line (2609.00299), the real FF curve.
    - Global attempts: Clausen–Scholze analytic stacks / Habiro ring; the CC arithmetic-site / scaling-site square
      and its Frobenius correspondences Ψ(λ); Haran's F₁ product; Borger's λ-rings / big Witt; Deninger's
      foliations; Kapranov–Smirnov; Durov.
  - **The function-field (FF) dictionary, exactly:** how the C×C Hodge-index sign constrains phases. Explain why it
    is NOT only a modulus constraint, reconciling this with gate 9's "every sign controls the modulus".
  - **For each candidate:** T1-T4 and G1-G5 status, with citations (UNVERIFIED if not read).
- **B `tl-local` → B/local.md**
  - The local two-leg piece at one prime p and at ∞.
  - Can the proved local Lefschetz term (and the archimedean end constant) serve as local intersection numbers of
    graph classes on a local square? Compute the local Gram matrices for true vs twisted local factors.
  - Is there a local sign? (In FF there is none locally; the sign is global via ampleness / Riemann-Roch.)
  - What must the gluing supply for RR-□ (kernel-checked RR-□ ⇒ RH, PRs #711/#712; read RRSquare*.lean and
    gate6) to be well-posed?
  - Deliver a precise "gluing obligation".
- **C `tl-harness` → C/harness.md + scripts**
  - A numerical phase test. Given a candidate pairing on a finite family of graph classes (test functions or
    (Q₊^×)² labels), compute its Gram matrix for ζ, for twisted ζ, for L(χ), for DH and for function-field
    true/fake, and report signature and twist sensitivity.
  - Calibrate on FF C×C (true curve vs fakes FK1-FK4) and on the Weil form itself.
  - Then attempt ONE or TWO concrete designs of a two-leg pairing over Q (own design, e.g. (R₊)² partial scalings on
    A_Q/Q^× × A_Q/Q^× restricted to a diagonal-transverse slice) and run them through the harness and the guards.

### Gate 0 (gates/gate0.md)
- **GO** if some candidate or design has T1 and T2 derived and passes G5 (twist-sensitive) without inserting the Weil
  form, OR if B yields a gluing obligation strictly weaker than RH that is testable.
- **Otherwise** record the sharpened obstruction.

## Rules
- No Lean, no git. Write only under twoleg/.
- Pin BLAS threads; use mpmath where needed.
- Labels: PROVED / COMPUTED / CITED (with arXiv id and theorem) / CONJECTURED, plus UNVERIFIED for anything not read.
- Do not repeat gate 9's candidates without new input; cite them.

## Scope exclusion (coordination with 23's gate 10, 2026-10-13)
- 23 owns Connes's global cutoff, CC ζ-cycles, and archimedean-end corrections on A_Q/Q^× (gate10/).
  TWOLEG agents cite those, read-only, and do NOT compute them.
- TWOLEG covers the SQUARE: two legs, partial Frobenii, and the intersection pairing on graph classes.
- If a design needs an end term, it states the requirement and defers to gate 10.

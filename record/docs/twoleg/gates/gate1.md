# TWOLEG Gate 1 (lead), 2026-10-13: Witt/Habiro route, NO

## Lead verification
- **Cyclotomic intersections (W2 §2).** |Res(Φ_a, Φ_b)| = p^{φ(a)} when b/a = p^k, checked on 150 divisible pairs
  (a ≤ 24, b ≤ 48) with 0 mismatches. Φ_n(1) = p on prime powers and 1 otherwise, so the Δ-row of log lengths is Λ(n).
  CONFIRMED (sympy).
- W1's FF ghost intersections (1,710 pairs) and W2's harness runs were NOT re-run by the lead.

## Findings
- **W1 (FF calibration): PARTIAL, not Weil's square.**
  - Borger's W_S(S) over F_q[t] reproduces the Δ-row exactly (Σ_{deg f = n} = N_n, including ∞ when S is projective).
  - It maps densely into S ×_k S (Borger 0906.3146 §7.3-7.4). That map needs additive Teichmüller (equal
    characteristic), which has no analogue over Z.
  - Every sign-bearing piece of C×C is missing from Spec W: the fibres, Δ² = 2 − 2g, the q^a multiplicities and
    ampleness. All of these come from S ×_k S over the absolute point Spec k.
- **W2 (Q): the surface around the ghosts is A¹_Z ⊃ μ_∞.**
  - It is the cyclotomic curves; q-Witt and Habiro are its completions. That is P¹_{F₁} × Spec Z, a RULED surface
    whose NS has rank 2 (the pole plane), not Spec Z × Spec Z.
  - The projection-formula degree φ(d) gives Weil's comb, up to the local Euler factor on the ramified step.
  - The Arakelov completion has an ample class, but its finite lengths are cancelled exactly by their archimedean
    mirror (product formula), and its Gram has rank ≤ 2.
  - No derived constant matches ψ(1/4) − log π.
  - Grafting the derived prime sides onto Weil's archimedean term makes ζ FAIL on every window.
  - Along Δ, Habiro reproduces Connes's local terms, which is C's design (i), collapsing to −Weil.

## Verdict
NO for Gate 1: no derived Δ², no end term, and no useful ample class.

TWOLEG's obstruction, sharpened: every two-leg candidate found so far either
- (a) is a local two-leg base with no intersection theory (FS),
- (b) is a 1-dimensional or ruled object whose sign-bearing classes are only the pole plane (Witt/Habiro/cyclotomic),
  or
- (c) reproduces Weil by construction (the Lefschetz square).

The missing ingredient is exactly W1's: an arithmetic analogue of the absolute point Spec k over which Spec Z × Spec Z
is a genuine product, carrying fibres and Δ². Borger states that no such analogue is known.

conjecture1_proved = False. TWOLEG Phase 1 CLOSED. Files: W1/witt_ff.md, W2/witt_surface.md.

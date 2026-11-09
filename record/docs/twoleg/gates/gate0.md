# TWOLEG Gate 0 (lead), 2026-10-13

**Decision: GO for the literal criterion is NOT met.** The one candidate that meets it (C's design (i)) has a
primitive Gram exactly equal to −Weil, which is Connes's reformulation. The criterion is therefore amended: **T3 must be
derived, too.** There is one constructive lead with concrete missing pieces, so on the operator's "proceed" it is taken
to a narrow Phase 1. conjecture1_proved = False.

## Lead re-verification
- A's Witt ghost intersections (A/scripts/witt_graphs.py): the closed form holds on all 852 pairs; the m=1 row equals
  Λ(n)n^{-1/2}. CONFIRMED by rerunning the output check.
- B's FK5 (q=5, g=1, P = 1 − 5T + 5T²): roots α, β = (5 ± √5)/2 ≈ 3.618, 1.382 are real, and |α| ≠ √5, so it
  violates RH. N_n = 5^n + 1 − α^n − β^n > 0 for all n (since α < 5). It has the FE (αβ = q) and positive counts.
  CONFIRMED by hand.
- Not re-derived: B's Weil-Gram reconstruction (1e-14) and C's calibration tables. These are cross-checked between
  agents of this session only.

## Findings
1. **Weil's FF sign is a MODULUS constraint; phases are pinned by DERIVATION.** (A §1.2, PROVED)
   - "T_N ⪰ 0 ∀N" ⇔ |z_j| = 1, for all phases.
   - The phases are fixed because Gram entries are intersection numbers of real cycles (fixed-point counts) and
     effective.
   - So G5 is a T2 property: a derived, real Gram is automatically twist-sensitive. This reconciles gate 9 with LY-1.
2. **Saturation (C, COMPUTED).** The true object sits on the boundary of the cone. Its sign margin moves at first
   order in twist ε, in both FF and Q. The ζ archimedean constant is exact to about 1e-13 in that sense.
3. **Local pieces (B, COMPUTED/PROVED).**
   - The proved local terms (1/|1−u|_p and the Burnol/Lévy form at ∞) plus the fibre form reproduce the Weil Gram.
   - Every local Gram is indefinite: a PSD Dirichlet part minus scalar constants (ψ(1/4) − log π at ∞; Artin
     conductors at p).
   - Twist sensitivity requires label collisions between places, which come from the archimedean leg.
4. **Gluing obligation = (K) + (E) + (H).**
   - (K), the canonical class / product formula, is blind.
   - (E), effectivity, is strictly weaker than RH and is NOT sufficient (FK5).
   - (H), a function-field datum with RR-leading inequality, is RH-equivalent on V (kernel-checked collapse) and
     ill-posed beyond V, because no square exists.
   - Gate 10's corner U(1) data = (H1) with unitary coefficients: it selects the Hecke graph and gives no sign.
5. **Landscape (A).**
   - FS gives the exact local two-leg base Y_S = S × Spd E, with partial Frobenii and the Drinfeld lemma, but its
     graph divisors are pairwise disjoint and there is no intersection theory or sign.
   - The archimedean twistor draft has no Frobenius and only one-leg Hecke operators.
   - Global F₁ squares collapse or stop.
   - **NEW (A §4.6, PROVED via Dwork plus COMPUTED):** in Borger's Spec W(Z) = "Spec Z ×_{F₁} Spec Z", the ghost
     graphs Γ_m, Γ_n meet with length (1 + min v_p) log p when n/m = p^{±k}, and are disjoint otherwise. The Δ-row
     is EXACTLY Λ(n)n^{-1/2}: a DERIVED prime side.
   - This is the FF pattern Γ_{a,b} = q^{min(a,b)}Γ_{b−a} (B), with the multiplicative degree q^{min} replaced by the
     additive length 1 + min v_p.
   - It is 1-dimensional: there are no fibres, no Δ², and no ample class.
6. **Designs (C).**
   - (i) is the partial-scaling Lefschetz square. Its T2 is derived and it passes G2-G5, but its Gram is −Weil and
     the second leg is inert.
   - (ii) is the Bohr square, coupled through the archimedean phase. Its sign is FALSE for ζ: it ranks ζ below DH,
     and arch-only passes. DEAD.

## Sharpened target (replaces T3)
A SATURATED sign, i.e. ampleness on an ambient 2-dimensional object, applied to a DERIVED real trace Gram that includes
the prime side, exact to the archimedean end constant.

## Phase 1 (narrow; operator said "proceed")
The Witt/Habiro lead (A §5): find the ambient surface around Borger's ghost graphs.
- **W1 `tl-witt-ff` (FF calibration, decisive).** Carry out Borger-style Λ-ring / Witt ghost-graph intersections
  over F_q[t] (Carlitz/Drinfeld Λ-structures, relative to F_q). Do they reproduce C×C's graph intersections for
  C = P¹ (and higher genus if possible), including the fibre degrees and Δ² = 2 − 2g? If they DON'T match C×C over
  F_q, the Witt route is not Weil's square, and we stop.
- **W2 `tl-witt-surface` (Q).**
  - Complete the Witt intersection theory on Spec W(Z): self-intersection or normal data of ghost components; whether
    the Habiro completion (Scholze 1606.01796, GSWZ 2412.04241) supplies the formal neighbourhood of Δ, Δ² and the
    archimedean term.
  - The projection-formula degree mismatch, 1 + v_p(m) versus m.
  - Whether ANY ample-type class exists.
  - Run the full Witt Gram through C's harness against −Weil.
- No Lean, no git. Gate 1: GO only if W1 matches C×C AND W2 produces a derived Δ² or end term matching
  ψ(1/4) − log π (or the FF 2 − 2g) without inserting zeros.

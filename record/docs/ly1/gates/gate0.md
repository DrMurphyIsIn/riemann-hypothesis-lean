# LY-1 Gate 0 (lead), 2026-10-13

**Decision: NO-GO for the torus-wide Lee-Yang programme as posed.** It fails the GO criterion: the property fails for ζ itself.
One line-level finding survives (see "What survives"); it is recorded but not progress. conjecture1_proved = False.

## Lead re-verification (independent mpmath, 30 digits)
- GM ζ_3 off-line zero at 0.762805 + 1020.288158i: residual 4e-29. CONFIRMED.
- Regime ζ_33 off-line zero at 0.576484 + 7005.084141i: residual 1.7e-27. It sits between the ζ zeros 7005.0629 and
  7005.1006, a Lehmer-type close pair. CONFIRMED (B's close-pair artefact claim).
- Not re-derived by the lead: the Thm C factorisation, the twist theorem, and the T2/T3 tables. Agents A and B derived
  Thm C independently and agree (cross-check, not an independent session).

## Why NO-GO
1. **Torus-wide HB fails for ζ's Dirichlet lifts from N = 3 at every height** (A Thm B; B T2, to N = 60). For N ≥ 19 it
   fails up to σ ≥ 1.
2. **Euler-product lifts.** The torus sup factorises over primes. Full-strip HB fails at every height for every X.
   Near-line HB needs Q > exp(S_X), i.e. X ≲ (log Q)²/16, so it fails in the approximation regime and as X → ∞.
3. **Twist invariance (PROVED).** z_p → e^{iθ_p}z_p preserves the torus-wide condition. It therefore cannot distinguish
   ζ from any completely multiplicative unimodular twist. At fixed N, ζ and its twists coincide numerically
   (12.0% vs 11.5%).
4. **Heat coupling.** It is a rank-one Curie-Weiss ferromagnetic coupling along the Kronecker direction (PROVED, algebra).
   It makes torus-wide HB hold only for x ≥ exp(C/t), C ≈ 5-9. There is no feature at t = 0.2812: "Lee-Yang at coupling
   Λ" is a restatement. This is exactly Polymath15's architecture.
5. **History.** Kac, Newman and Ruelle posed the Ising-behind-ζ programme. Knauf's chain is a proved ferromagnet, but
   the zeros sit past its phase transition, where Lee-Yang does not apply.

## What survives (recorded, not progress)
- **ζ's specialness is a property of the line, not of the torus.** In the regime N ≈ √(t/2π), the position of a short
  Kronecker segment relative to the archimedean phase is what matters.
- **Off-line rates of GM truncations:** genuine L-functions 0.7-1.4%, DH 8%. FE-mismatched fakes give 13-31%, but
  those controls are unfair (their FE is mismatched by construction).
- **ζ's regime off-line zeros are truncation artefacts at close pairs, and vanish at heat time t ≈ 0.1.** Any statement
  of this kind that is uniform in N is RH-equivalent: Bagchi's strong recurrence, or Lagarias's Re ξ'/ξ > 0 on the curve.
- **Possible small theorem (A's Q1, restricted).** RH for the holomorphic Euler model E_X + X·E_X(1−s) in the strip
  1/2 < σ < 1/2 + y_c, above the explicit height Q_X(y_c).
  - It is new but modest: a fixed-X statement and a Rouché-level argument.
  - It does not approach ζ: X is fixed, and Q_X grows like exp(c√X).
  - Not pursued without operator direction.

## Connection to the programme's obstruction map
This is the same wall as SCALE-1, seen from the Bohr side. Any positivity continuous on the prime torus is
translation-blind (twist-invariant), hence cannot be ζ-specific. ζ-specificity enters only through the archimedean
phase on the actual curve.

The three-way requirement from SCALE-1 stands:
- an e^t multiplier on a connected scaling family;
- a preserved nef cone;
- a non-toric H¹.
LY-1 adds a fourth, sharper form: **the positivity must be non-translation-invariant on the Bohr torus, i.e. it must
see the position of the Kronecker line relative to the archimedean coordinate**. The Dyson/Lee-Yang machinery (ACV,
Kurasov-Sarnak) is intrinsically translation-invariant on the torus, so it cannot supply this.

Files: A/map.md, B/torus.md, and the scripts in A/scripts and B/.

## Cross-reference: 23's gate 9 (2026-10-13; gate9/, assessment v22 §14)
- **Result:** 18 candidate geometries were tested across the foliated, char-one and automorphic families. None meets
  SCALE-1's three properties while passing G1-G5 (G5 = this LY-1 twist guard).
- **Unifying pattern:** the return map at a closed orbit is √p × a rotation.
  - Every known sign (unitarity, Rosati, Hodge index, Δ ≥ 0, ...) constrains the MODULUS only.
  - The phases, where the Kronecker positions live, are unconstrained. This is the same split LY-1 found: torus-wide
    HB sees |z_p|, and ζ-specificity lives in the phases.
- **Missing object:** a two-leg object over Q, the analogue of C×C with partial Frobenii, whose sign constrains the
  phases.

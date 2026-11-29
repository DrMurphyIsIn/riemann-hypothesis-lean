# Gate 9 brief: construct a geometry meeting the three-way obstruction (2026-10-13)

conjecture1_proved = False. This is research. A construction meeting the three properties is NECESSARY, not sufficient, for the
missing surface. Expect failure; the value is an explicit construction plus a precise account of which property or guard breaks.

## Targets (SCALE-1, scale1/gates/gate0.md and J/jacobian.md, read only)
1. SCALE: a cohomology theory on the object in which a CONNECTED scaling family φ_t (t ∈ R) acts with multiplier e^t on the
   relevant class (e.g. φ_t* L = e^t L for the polarising class). Proved impossibility: compact Kähler with a continuous flow
   (φ_t* = id on homotopy-invariant cohomology), so the object must be characteristic one, foliated, non-compact, or similar.
2. NEF: a nef cone (or an ample/polarising class) PRESERVED BY THE GEOMETRY, not imposed by definition.
3. NON-TORIC H¹: an H¹ that is not of G_m / toric / mixed-area (Minkowski) type, so the resulting intersection form can see ζ.
   Toric/mixed-area forms are Lorentzian for every coefficient choice and blind to zero positions (SCALE-1 J memo, C5).

## Guards (each candidate must be checked against all four)
G1 COLLAPSE / LEMMA B: the intersection or trace form on the graph span must come from the object's own geometry. If Weil's form
   is inserted by definition, the construction is worthless (RRSquare.collapse on Arda main; gate6/g6_transport.md Lemma B).
G2 POSITIONS FILTER: in the function-field analogue, the sign must depend on where the Frobenius eigenvalues sit, not only on
   how many there are ([auditor's tree]/q2_funcfield/FUNCFIELD_FILTER_2026-10-12.md).
G3 DAVENPORT-HEILBRONN: the construction must not exist for DH (no Euler product), or must fail for DH at a definite step.
G4 BAND: the archimedean negative band (|t| < r₀ = 6.2898; about 2L·r₀/π negative directions on a window of half-width L) must
   be cancelled by the prime terms; an archimedean-only structure is DH-blind (gate3/g3_arch_polarization.md).

G5 TWIST INVARIANCE (Riemann session, LY-1, ly1/gates/gate0.md, A/map.md, B/torus.md, read only; AI work, not
   reviewed): any positivity continuous and invariant under the prime-phase twists z_p → e^{iθ_p} z_p on the Bohr torus T^∞ is
   blind to the twist class, so it cannot separate ζ from its completely multiplicative unimodular twists (a collapse).
   Torus-wide Hermite-Biehler / Lee-Yang already FAILS for ζ's own lifts from N = 3 (an off-line Gonek-Montgomery ζ₃ zero at
   0.762805 + 1020.288i, verified). ζ-specificity lives only in the POSITION of the actual Kronecker line relative to the
   archimedean phase χ. Test: is the candidate's positivity invariant under these twists? If so, it fails.
   TENSION (state it up front): Hecke eigenvalues fix positions (good for G5), but discrete Hecke data carries no sign by the
   function-field filter G2. A candidate must resolve this, not just meet one side.

## Required reading (all under [Arda checkout] unless noted)
ASSESSMENT_RH_2026-10-12.md §§ 7-13; riemann-missing-surface.html; gate6/g6_ff_dictionary.md (sign source on curves = ampleness of
f₁ + f₂ via Riemann-Roch); gate6/g6_transport.md; gate8/g8_cc_square.md (CC's square: excess intersection along Δ_B);
gate4/g4_axis_half.md and gate5/g5_dladder_structures.md (Theorem Q: constant terms give integer shifts; innerness);
[auditor's tree]/lemma_s/LEMMA_S_STEP0_2026-10-13.md (cone-point excess; OWNED BY e9, do not duplicate).

## Output for each candidate
(a) explicit construction (objects, cohomology, flow, classes); (b) a proof or precise failure for each of 1-3; (c) G1-G4;
(d) the function-field version and whether it reproduces Weil's proof; (e) verdict: MEETS ALL THREE AND PASSES GUARDS / MEETS
ALL THREE, FAILS GUARD Gk / FAILS PROPERTY k, with the precise reason. Label claims PROVED, COMPUTED, CONJECTURED, SPECULATIVE.

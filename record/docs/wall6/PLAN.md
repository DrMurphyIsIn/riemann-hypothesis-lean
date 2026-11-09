# WALL-6: the quasicrystal lens (the user's suggestion: look at the quasicrystal's refraction)

2026-10-15. Lead: session e4. Independent auditor: bb. All AI work. conjecture1_proved = False.
The rules are those of wall3/PLAN.md §Rules: labels, primary sources, no self-audit, machine limits, no Lean
except via leanlock, and no git. Kill tests are numbered KT38 and up (KT37 = WALL-5 BDR-deletion calibration); the lead assigns final numbers.

## Why
- Under RH, the explicit formula makes the zero measure μ = Σ δ_γ a tempered measure whose Fourier transform is:
  - a discrete part on ±log p^k, with weights Λ(n)/√n;
  - plus an absolutely continuous archimedean part (the Γ-factor term).
- Dyson (2009, FROM MEMORY) proposed classifying 1-D quasicrystals as a route to RH.
- WALL-3/4/5 results translate directly:
  - FF fakes: lattices on both sides, true crystals; Lev–Olevskii-type rigidity (FROM MEMORY). D2's Theorem A is the
    Γ-side statement of this.
  - Γ-factor = the continuous part of the diffraction, shared with DH (D2).
  - N8 / D1's ζ_A: a continuous or atomic real-weight prime side gives no constraint on zeros.
  - N9 / Prop D: keeping the spike positions but changing the weights costs regularity, much more so for integer
    weights.
- **Caveat up front.** "Discrete arithmetic spectrum + the right continuous part + positivity ⇒ zeros real" is Weil's
  criterion, ⇔ RH. The lens earns its keep only if some quasicrystal THEOREM uses an input that kill tests KT1–KT36 do
  not already cover.

## Tracks
- **Q1. Dictionary and calibration** (Q1/).
  - Using the Telperion calibration-fake library (branch telperion/fake-library, being built), write for each certified
    fake (EP5, EPQ2, DH, TW_raw/TW_fix, ZP, ZP5, SH, SYM, genus-2 FF, H, N8, ζ_A):
    - its "diffraction data": the support of the prime side (arithmetic log n? lattice? continuous? atomic
      non-arithmetic?), its weights (sign, integrality), its continuous/archimedean part, whether the zero measure is a
      tempered measure with measure Fourier transform (crystalline? Fourier quasicrystal in the Lev–Olevskii /
      Meyer sense?), and the uniform discreteness of each side.
  - Output a table, and say which quasicrystal properties separate ζ from ALL the fakes. That would be a candidate
    ingredient; then check it against KT1–KT36.
- **Q2. Literature: crystalline measures and Fourier quasicrystals** (Q2/). Read the PRIMARY sources:
  - Lev–Olevskii (Inventiones 2015/16?: measures with uniformly discrete support and spectrum);
  - Meyer (crystalline measures, 2016+);
  - Kurasov–Sarnak (2020: crystalline measures from stable polynomials);
  - Olevskii–Ulanovskii (Fourier quasicrystals with unit masses);
  - Alon–Cohen–Vinzant / Alon–Kummer–Kurasov–Vinzant (Fourier quasicrystals ⇔ Lee–Yang polynomials, 2023–24);
  - Dyson, "Birds and Frogs" §(quasicrystals).

  For each theorem, state:
  - its hypotheses exactly;
  - whether ζ's zero measure satisfies them (unconditionally or under RH). ζ's sides are not uniformly discrete, since
    zero spacing and log n gaps → 0. Which theorems survive that?
  - whether it distinguishes ζ from DH / EP5 / TW. Many structure theorems are blind to arithmetic, so apply the KT14
    calibration logic.

  In particular, does the Kurasov–Sarnak / Alon–Vinzant "Lee–Yang ⇒ Fourier quasicrystal" direction run backwards for
  Dirichlet series? Relate it to the project's earlier LY-1 Lee–Yang torus NO-GO (twist-invariant) and say whether
  that NO-GO already kills it.
- **T.** wall3-T-telperion, or a second T agent if load requires, certifies any finite numerics (Arb).

## Gate
GO / NO / OPEN per track, with exact statements. Every result goes to bb. Expected outcome: a precise statement of
which quasicrystal properties are (i) shared with fakes, (ii) equivalent to RH, (iii) neither. Category (iii) would be
the only interesting outcome.

## Q3. Moiré: correlation fringes of zeros and primes (Q3/), added at the user's request
- **Framing.** Three overlays.
  - (1) zeros with themselves: pair/n-level correlation, Montgomery, GUE.
  - (2) the prime lattice log n with itself: off-diagonal log(m/n) terms, i.e. Montgomery–Vaughan, resonance and
    Hardy–Littlewood correlations (Bogomolny–Keating).
  - (3) ζ with its vertical translate: F1's recurrence (W), which IS the wall.
- **Expected negative.** Correlation statistics are averages, blind to density-zero defects (KT19). The value is a clean,
  checkable statement of exactly what the fringes do and do not see.
- **Data.** Zero lists to T = 2000 in wall2/H/out/ (zeta_zeros_on, DH/EP5/EPQ2 _on and _near .npy; see
  wall2/H/README for provenance and validation). TW shares ζ's zeros in Re s > 1/2 except ρ0 (under RH), and its
  poles are ζ's zero pattern shifted by ρ0 − 1.
- **Tasks.**
  - (a) Pair correlation (unfolded spacings, nearest-neighbour spacing, the 2-point form factor) for ζ, DH, EP5 and
    EPQ2 on-line zeros, against GUE and against the "superposition of two independent GUE" prediction for objects
    built from two L-functions. Use the Rudnick–Sarnak / Bombieri–Hejhal literature (READ primaries where possible).
  - (b) Does anything in the fringes locate or detect the off-line zeros (DH's 5 to T = 300, EP5's)? A local test near
    them versus far away. Quantify the sensitivity at this finite height (what size of defect could be seen).
  - (c) The form factor's |u| < 1 / |u| > 1 split: which side is "prime diagonal" (Montgomery, under RH) and which is
    "prime off-diagonal" (HL). For the fakes, what replaces the prime side? Compute the explicit-formula prediction
    of the fakes' form factor where feasible.
  - (d) Overlay (3): visualise or compute the τ-recurrence fringes of ζ versus EP5 near a fixed disc, reusing F1's
    machinery (wall2/F1/), and state the relation to (W) precisely.
- **Labels.** COMPUTED (float) unless certified. Finite-height caveats are explicit. Kill tests are KT38+ and shared
  with Q1/Q2; the lead assigns them.

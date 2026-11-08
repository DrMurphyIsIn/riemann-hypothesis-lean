# WALL-3 Gate 0 (lead, session e4), 2026-10-15. Reviewed by bb (six fixes + two conjecture fixes applied); bb: good

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH.
- Every track was independently reviewed by session bb, and its corrections are applied.
- Reviews: [auditor's tree]/review_wall3_{P,E,R,B}/.
- Track T's certificates are on the unpushed local branch wall3/telperion-certs (latest commit 545b21697).

## Verdict: the wall HOLDS. Three frontal attacks failed for named reasons; the calibration slot is filled conditionally

**The wall (paper v1.2 §8; WALL-2 gate 0).** Given density, RH is the step from "density zero" to "empty". On the
frontal side it needs a LOWER bound on near-coincidences near a hypothetical off-line zero (F1's (W), ⇔ RH per disc).

**What WALL-3 adds.**
- The three classical sources of lower bounds were tried against that step: Turán power sums with integrality,
  the functional equation, and the resonance method. Each fails for a reason that can be stated as a kill test.
- Track B fills the "missing calibration object" slot of KT14, conditional on RH: a θ < 1/2 Beurling system with an
  Euler product, (R), positive weights and an exact zero beyond its natural line (1+θ)/2.
- Track B also shows the slot was mis-specified: (1+θ)/2 is where density theorems stop (Broucke §6), not where zeros
  stop. The sharper target, CONDITIONAL on the discrete Beurling-RH(θ) conjecture below (the measure version is struck),
  is the line θ + 1/2, which at θ = 0
  is RH.

## Track outcomes
| track | verdict | named obstruction / result |
|---|---|---|
| P Turán + integrality | NO | KT20 (self-normalisation: the upper-bound half must be *derived from* inputs that do not already encode a zero-free region containing ρ0); KT21 (positivity–growth reach: uniform growth + positivity cannot reach beyond r*(t) → 0, even under RH-strength growth). Integrality enters VK at the first display of the proof of Ford Lemma 5.1 (reused in (6.1)), and again at Lemma 6.1 and §7 (7.1). ζ_TW is added as the sharpest "integrality not sufficient" witness (conditional on RH): it passes both the integrality and the positivity steps and has a zero at 0.85 + 14.13i. |
| E functional equation | NO | KT22 (FE transport test, scoped to FE inputs offered as the source of a lower bound at full (W) strength; carved out for Hardy/Selberg/Levinson/Conrey). The AFE's dual term is the Dirichlet tail (Lemma E1), the FE partner gives no second equation (E2), and the χ phase does not propagate. By-product: the genus-2 function-field fake (FE + product over places + integer place counts + off-line zero), bb-verified and T-certified. |
| R resonance method | NO | KT23 (tilt test), a corollary of KT19: for FIXED resonators (Lemma R1), every resonance model main term is an expectation under a law absolutely continuous to Haar; for T-dependent resonators it holds by the definition of "model main term". In both cases the zero-carrying ball is Haar-null, so the main term is 0 (Props R2/R3). Escape clause: finite-T concentration of a T-dependent resonator, which is again (W). |
| B θ < 1/2 Beurling fake | GO, conditional on RH | ζ_TW = ζ(s)/(ζ(s+1−ρ0)ζ(s+1−ρ̄0)) (small-prime fix for dN ≥ 0). Under RH: Euler product, (R), positive weights, support exactly ℕ, θ = 1/(4−2β0) pointwise, θ_2 = β0 − 1/2 in mean square (with Ω), exact simple zero at ρ0. Beyond its line for β0 > 0.691, i.e. θ ∈ (0.382, 1/2). Unconditionally only θ ≤ β0 + ε. Existence of the slot is unconditional only non-constructively (if RH fails, ζ itself; if RH holds, TW). TWI (integer multiplicities, random) is the same with θ = 1/(3−β0), GAP until Lemma L is written. TWI appears to contradict Hilberdink–Lapidus Case A's "infinitely many" literally (moderate confidence; unverified; their proof gives "at least one"). |
| T Telperion | certificates SOUND after fix | Arb certificates for B's TW runs: 5 beyond-line objects with full zero counts (β0 = 0.75; 0.85 × four γ0), winding-1 boxes, residue A to 1e-14. The γ0 = 21.02 cross-wiring (a parametrised copy kept the 14.13 comparison value) is fixed and the cert regenerated; a machine audit (b_residue_check.py, B_residue_audit.cert.json) now checks all 7 residues against their own (β0, γ0). P's window comparisons are informational only. |

## New kill tests (numbers final)
- **KT20** self-normalisation / explicit-formula duality (P).
- **KT21** positivity–growth reach (P). PROVED-SKETCH, under uniform-in-t growth inputs only.
- **KT22** FE transport test, scoped (E).
- **KT23** tilt test, a corollary of KT19 (R).
- **KT24** beyond-the-density-line test (B). Refutes, conditional on RH, any mechanism deriving "no zero beyond
  (1+θ)/2" from EP + (R) + F_θ (θ < 1/2) + density + positive weights + integer frequencies. NOT touched: mechanisms
  using the functional equation, integer COEFFICIENTS, or θ ≤ 0.382 (TW) / θ ≤ 0.438 (TWI), in particular θ = 0.
- **KT25** twist line, mean-square equality case (B). Refutes, conditional on RH, "all zeros strictly left of
  θ_2 + 1/2"; says nothing about the pointwise θ unless (iii-d) is proved.

## KT14 amended
- The "missing calibration object" of WALL-2 is now filled, conditional on RH, for θ ∈ (0.382, 1/2).
- **The uncalibrated core (bb's wording).** Under RH, the uncalibrated core shrinks to mechanisms using integer
  coefficients, a Γ-FE, or (F) at θ ≤ (3−√5)/2 ≈ 0.382, any one of them. Unconditionally only the slot's non-emptiness
  is known (the non-constructive dichotomy, on which no mechanism can be run).

## New precise statements (CONJECTURED; falsifiable)
bb's review: TW has real, non-integer multiplicities, so it is not a discrete system. The conjecture is therefore
stated in two classes; the measure version (and its mean-square variant) is now struck by N8, so only the discrete
version survives as a conjecture. WALL-5 D1(c)/(d) target it.
- **Measure version: STRUCK (2026-10-15, WALL-5 lead note N8, bb in-session check; T certification and D1 memo
  pending; novelty not claimed, likely a known exercise).**
  - The positive continuous system dΠ = (1 − 2u^{β0−1}cos(γ0 log u)) du/log u on [u0, ∞), u0 ≥ 2^{1/(1−β0)}, has
    log ζ_P = E1((s−1)v0) − E1((s−ρ0)v0) − E1((s−ρ̄0)v0).
  - So ζ_P has one pole, and its only zeros are ρ0 and ρ̄0. ζ_P − 1 ≪_σ 1/|t|, which gives N = Ax + B + O_a(x^{−a}),
    and |dM| ≤ dN.
  - So positive-measure systems with EP + (R) + F at θ = 0 can have an off-line zero at any β0 < 1: finitely many
    zeros are unconstrained in the continuous world. The mean-square variant falls with it.
  - TW remains a calibration object for KT24/KT25 (integer support), but it is no longer "extremal" for any
    surviving conjecture.
- **Beurling-RH(θ), discrete version (SURVIVES):** every discrete Beurling system (integer multiplicities) with EP, (R)
  and F_θ (pointwise), θ < 1/2, has all zeros at Re s ≤ θ + 1/2.
  - N8 does not touch it. The known discretisations of a continuous system (Broucke–Vindas, BDR) cost an N-error of
    about x^{1/2}, i.e. θ ≈ 1/2, where the statement is vacuous.
  - TWI is the relevant test object (conditional on RH + Lemma L, still a GAP). TW does NOT bear on this version.
- At θ = 0 the discrete version contains RH, so a proof for all systems in the class is RH-hard. A counterexample at some
  θ > 0 would show that no argument from EP + (R) + F_θ + density alone that is stable in θ can prove RH: any such proof
  must use integrality, the FE or the archimedean place, or must exploit θ = 0 exactly. It would not constrain a θ = 0
  proof otherwise. This is WALL-5 D1(d)'s target.

## What this does NOT establish
- No mechanism toward RH survived. Every GO here is a calibration object, i.e. a tool for refuting mechanisms.
- TW's properties are conditional on RH for ζ itself. It cannot be used to argue anything about RH.
- No non-existence theorem for Beurling systems is claimed.
- TW's placement beyond its natural line needs RH. Unconditionally only θ ≤ β0 + ε is known, which does NOT place the
  zero beyond (1+θ)/2.
- The P/E/R calibration numerics are float (COMPUTED), apart from the Arb certificates listed in the T row.

## Hand-offs
- WALL-4 S (Selberg-class axiom audit) and W (weak target): running; review of S started (bb).
- WALL-5 D1 (θ–β frontier, Beurling-RH(θ)) and D2 (archimedean place; lattice case PROVED, finite rank OPEN).
- Paper, registry and any release are the user's call.

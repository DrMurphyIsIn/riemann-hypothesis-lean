# SEARCH-2: new mechanisms (on the user's request to continue the search, 2026-10-14)

conjecture1_proved = False. Ambition in the attempt, honesty in the report. A reformulation of RH is never progress.

## Requirements (published map, Zenodo 10.5281/zenodo.23369683, plus BRIDGE gate bridge/gates/gate0.md)
A candidate sign must:
- (a) hold for ζ and be provable WITHOUT going through Weil positivity (amended G1);
- (b) FAIL for sums of Euler products sharing one FE: EP5 = Epstein x²+5y² = ζL(χ₋₂₀) + L(χ₋₄)L(χ₅), with an
  off-line zero at 0.93766690670 + 29.98339523516i; and DH;
- (c) pass FF calibration: true curves pass; FK1/2/4 and FK5 (P = 1 − 5T + 5T²: positive Euler coefficients, FE,
  violates RH) fail;
- (d) pass G2-G5: positions, the archimedean band, twists.
Tools:
- the harness twoleg/C/harness.py;
- the fake zoo (rr_square gen_lean.py on Arda main, [auditor's tree]/q2_funcfield/);
- EP5 code bridge/B1/t3b_epstein_zeros.py;
- zeros2000.json.
Dead ends to cite, not redo: everything in the map plus BRIDGE (theta-square; Fesenko-Suzuki = Landau + collapse).

## Tracks
- **M1 `mult-positivity`.** Schur/Schoenberg/Lévy-Khinchin: positive-definiteness is product-closed but not
  sum-closed, which is exactly the ζ vs EP5/DH asymmetry.
- **M2 `approximants`.** The Hurwitz route: structural RH-satisfying families converging to ξ.

## Rules
- No Lean, no git. Write only to your own directory. Pin BLAS threads; use mpmath.
- Label every claim PROVED / COMPUTED / CITED-READ / UNVERIFIED / CONJECTURED.
- Kill fast: run (b) and (c) EARLY for each candidate and report the first failure.
- End with GO or NO plus the precise failure point.

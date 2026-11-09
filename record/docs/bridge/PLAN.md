# BRIDGE: a construction past the obstruction (2026-10-14)

The operator wants a construction past the obstruction. Build boldly, test strictly, report honestly.
conjecture1_proved = False. A reformulation of RH is never progress.

## The target, exactly (from the published obstruction map, Zenodo 10.5281/zenodo.23369683)
1. A SIGN that comes from geometry, established WITHOUT passing through Weil positivity. This is the amended G1:
   "not RH-equivalent by collapse".
2. Acting on DERIVED intersection numbers of graph classes, including Δ², and
   - matching Weil's prime side Λ(n)n^{-1/2} on the Δ-row;
   - matching the archimedean constant c_∞ = ψ(1/4) − log π = −2ζ'/ζ(1/2) at u=1.
3. Passing G2-G5: positions, DH fails, the archimedean band |t| < 6.29, and twist sensitivity. Also the fake zoo
   FK1-FK5.
4. FF calibration FIRST: over F_q the construction must reproduce Weil's C×C sign (true curves pass; FK1/2/4/5 and
   point twists fail). If it doesn't, stop.

Known dead ends (cite, don't redo): {scale1,ly1,twoleg,next}/gates/*.md,
ASSESSMENT_RH_2026-10-12.md §§9-20, and obstruction/paper.pdf.
Tools: the phase harness twoleg/C/harness.py (calibrated), the zeros file, and the fake zoo generators.

## Tracks
- **B1 `theta-square`.** Van der Geer–Schoof Arakelov h⁰(D) = log Σ_{x∈O} e^{−π‖x‖²_D} (nonnegative; exact RR via
  Poisson). Lift it to rank-2 / two-leg data and construct sections, graph classes and intersection numbers. The
  questions: is Δ² derived from Poisson self-duality, and does h⁰ ≥ 0 give the Hodge sign?
- **B2 `fesenko`.** Fesenko's 2D adelic analysis on arithmetic surfaces (mean-periodicity, boundary-function
  positivity) and Suzuki's positivity results. Test whether P¹_Z or elliptic surfaces give a geometric sign for ζ.

## Rules
- No Lean and no git unless a gate says GO.
- Write only to your own directory. Pin BLAS threads; use mpmath where needed.
- Label every claim PROVED / COMPUTED / CITED-READ / UNVERIFIED / CONJECTURED.
- Each track ends with a verdict: GO (a candidate passes FF calibration plus the amended G1, with the others at
  least plausible) or NO plus the precise failure point.

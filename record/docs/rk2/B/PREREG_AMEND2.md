# RK-2 track B PREREG_AMEND2: an extension set for REAL-zero pairs (written after observing the P2 real-zero miss)

PREREG.md 62a6aadd and AMEND1 447770f8 stay binding. conjecture1_proved = False.

Observed (deciding run D1, out/zeros/, 2026-11-06 ~13:58): all 7 candidates are admitted with a CERTIFIED complex off-line zero, but
NONE of D = −35, −40, −52 has a real sign change on (0.5, 1): Z_Q(σ) < 0 on the scanned grid (e.g. x² + 13y²: Z(0.501) = −1.345).
So P2's real-zero half is a MISS (the "k > 7.0067" threshold FROM MEMORY was wrong as used). It stays recorded as a miss.

Why extend: a real off-line zero at height 0 is the Siegel-type counterfeit KT-RK2 item 5 (K-2) asks for, so track A needs at least one
such pair. Z_Q(½) increases with Im τ on the 7 forms (−2.59 at 1.94 … −1.35 at 3.61), so a real zero should appear for larger Im τ.

Extension set (principal forms, h(D) = 2 asserted at run time; a D with h ≠ 2 is dropped): D = −88, −91, −115, −148, −187, −232,
−235, −403, −427. Same D1 procedure (real scan on (0.5, 1) first; then the lowest complex box). Same D2–D4 for every admitted
extension pair.

Predictions (fixed now):
- E1. At least one extension D has a CERTIFIED real zero β ∈ (½, 1); real zeros appear exactly above some threshold Im τ = y*,
  with y* ∈ (3.6, 6.0), monotonically (every D with Im τ > y* in the set has one, none below).
- E2. For the real-zero pairs, P3 (L_w ∈ [0.5, 2.5]), P4 and P5 apply unchanged.
Cost cap for the extension: 1 CPU-h of the 4.

# V4(a2): does V2-B's admissible Andersson progression cap M0's class 𝒟? No. V4 is OPEN, together with (a1)

rk4-N, 2026-11-07. COMPUTED (float), unreviewed. conjecture1_proved = False. Nothing here is progress on RH.
Binding: PLAN_II §5.1 (72579e69); **V4/PREREG.md 2193bca7** (md5 sent to the lead before any run).

## Setup

- **Library.**
  - M/V1/v1_float.py (e2ba4725) is imported unchanged: F, K, contrib and POLY.
  - M/test_m0_lib_quadrature.py (025703a1, m0_lib da786b9f) re-run gives **FAILS 0**; this covers v1_float's I and φ̂ at complex
    arguments (out: V4/test_m0_lib_quadrature_rerun.out 540a13c3).
  - n_adm comes from N/V2/v2_admiss.py's definitions (6b38f742), executed without its driver.
- **Configuration.**
  - The target is (u = 0, η = ½ − ε).
  - The companions are 2n zeros at the SAME η, at heights u = A·k/n, k = ±1…±n, with n = n_adm(A, ε, T) = min(local lemma, HSW).
- **Class 𝒟.**
  - all 4 P;
  - δ ∈ {0.2, 0.3, 0.4, 0.5, 0.6, log 2}, a ∈ {0.75, 1, 1.25, 1.5};
  - L ∈ [1.5δ, max(1.2·L_hi, 50)), step 1/8;
  - v on the zeros' span ± 3 (401 points), plus ±0.25 around each zero (51 points).

## Result (out/sup.out f93be19c; V4/v4_sup.py 55bf2510)

| T | ε | A = 0.1: n, sup F | A = 0.3: n, sup F | control n = 0: sup F |
|---|---|---|---|---|
| 3e12 | 0.00626 | 0, 7.3e19 | 1, 9.1e19 | 7.3e19 |
| 3e12 | 0.0125 | 0, 1.3e9 | 1, 3.0e18 | 1.3e9 |
| 3e12 | 0.025 | 0, 5.7e3 | 1, 8.7e12 | 5.7e3 |
| 1e20 | 0.00391 | 1, 2.2e20 | 5, 4.2e22 | 9.5e20 |
| 1e20 | 0.00781 | 1, 1.8e16 | 5, 2.5e22 | 4.1e15 |
| 1e20 | 0.0156 | 1, 1.7e15 | 5, 6.4e21 | 9.9e6 |
| 1e100 | 0.000781 | 15, 3.0e95 | 45, 1.7e95 | 3.0e95 |
| 1e100 | 0.00156 | 15, 3.2e87 | 45: NOT COMPLETED (killed at budget) | 3.5e86 |
| 1e100 | 0.00313 | 15, 3.8e24 | 45, 3.5e24 | 3.1e23 |

- **Some detector fires (sup F > 0) in every completed cell.** The firing detector is mostly EFS₈, and dlVP at 10²⁰ with n = 5. It
  is often at the top of the L range.
- The control (target only) fires everywhere: **PASS**.
- **Prediction (P = 0.75: does NOT cap): HIT.**
- **Why.** Equal-η companions on an equally spaced progression add Re φ̂(u − iη)² terms of either sign, each of size ≍ e^{2ηL}.
  Mostly they ADD firing (sup F grows against the control by up to ~10¹⁵ at 1e20).
- At 3e12 with A = 0.1, n_adm = 0, so no companion is even admissible.

## Outcome

- **"Caps" has two meanings (bb's nit; rev 1, pre-edit copy MEMO_995b1561.md).**
  - For 𝒟 it means sup F ≤ 0: no detector fires.
  - For (R2) it means no guaranteed signal above e^{−Cn}|z₀|^ν on the μ-ranges where D-3 holds; Turán still fires at its own threshold.
  - (a2)'s answer is "no", so no joint barrier is stated and the distinction is recorded for the record only.
- **V4 is OPEN, together with (a1).** V2-B's progression caps (R2, ν/n ∈ (0, 2π)) in the (R2) sense, but does not cap 𝒟 in the 𝒟 sense
  (sup F > 0). V1's barrier caps neither 𝒟's full
  max-over-P nor (R2).
- So no joint barrier for 𝒟 ∪ (R2) is exhibited. Not a candidate either: there is no ∀Z∃d proof, and any such proof would inherit the
  far-field hypothesis (6c).
- **Scope.**
  - The detector grid is finite. A positive sup on the grid already shows "does not cap".
  - The one cell not completed (1e100, ε = 0.00156, A = 0.3) does not change the outcome.
  - Other A values or non-equal-η superpositions were not searched (PLAN_II §5(b)); that is OPEN.
- **Cost.** About 0.45 CPU-h, over the 0.3 budget, because the n = 45 cells at 1e100 were slow; the last run was killed. No process is
  left running.

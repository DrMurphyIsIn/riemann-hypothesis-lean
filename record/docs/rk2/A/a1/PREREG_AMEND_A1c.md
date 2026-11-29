# PREREG_AMEND_A1c: feasibility only (β_min fallback for fixed and T1 cells; an empty prime comb)

Agent A1, 2026-11-06. This amends PREREG_A1 17fc4be5, AMEND_A1 2c65aaa1 and AMEND_A1b 63b622b6, all unedited. It is written during
the resumed queue, after observing two things, and BEFORE any cell it governs runs. conjecture1_proved = False.

## What was observed

1. **Seven fixed cells at L = 2.0 came back OVER_CAP and produced no data.** They are the p_ni = 2 contrasts −20950639, −35230607,
   −36254767, −51599567, −80149519, −96295543 and −114148511.
   - Their design used β_min = 1.25·μ_up (μ_up ≈ 14), which pushes T♯ to about 900 and N_cut to 2601 or more, above the cap of 2000.
   - The registered rule (PREREG_A1 §1.2) required β_min ≥ μ_up only so that the floor is not capped by λ_D ≈ β. The factor 1.25
     was slack.
2. **The T1 cell K-3163 at L = 0.34375 CRASHED in the design**, with a division by zero.
   - At L′ = L + ε/2 < ½ log 3, the only prime power below e^{2L′} is 2, which is inert for D = −3163. So the comb is empty and λ + A = 0.
   - No certificate was attempted. It is a crash, not a failure, and it is rerun under §2(b).

## Rules (governing every cell not yet run, and the reruns below)

**(a) β_min fallback.** It applies to fixed and T1 cells, uniformly. If the design with β_min = 1.25·μ_up exceeds the cap, redesign
with β_min = 1.05·μ_up. If that still exceeds the cap, use β_min = 0.05. The resulting floor is then labelled "β-capped: lower
bound only".

**(b) Empty or sparse comb.**
- The design uses max(λ + A, 10⁻⁶) in its planning target.
- If the Schur record's A is below λ, the run passes A_common = λ (mkparams' existing A_common argument).
- This is valid because Theorem RK needs only A ≥ sup|comb| and (H3) A ≥ λ, and any larger A keeps both.

**(c) Reruns.**
- The 7 OVER_CAP fixed cells are rerun under (a). Their run-1 directories move to out/cells_overcap/.
- K-3163 at L = 0.34375 is rerun under (b). Its directory moves to out/cells_crash/.
- If the K-3163 rerun fails to certify, that is a T1 STOP.

**(d) T2 scoring with a β-capped floor.**
- A β-capped floor is a lower bound only.
- A pair comparison "c(X) > c(Y)" is scored only if it holds with X's certified floor against Y's floor, where Y's floor must not be
  β-capped. Otherwise the pair is UNDECIDED and counts as a tie, which counts against both hypotheses.
- Separately, μ_up (an Arb upper bound) is reported for both members.

Everything else is unchanged, including every STOP rule and the AMEND_A1b fallback.

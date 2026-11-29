# REVIEW_X2_FINAL: bb's final delta on X2 (§14.3 plan A′ at Ω₀ = 200, β₀ = 12/5; §14.4 the D13 fixes), and the X1 final confirmation

2026-10-31. **AI review by bb, NOT an operator read-back.** No Lean or lake was run, and no X2 script was run. I did Arb arithmetic
checks in the scratch directory (x2fin/) and read the outputs. No team file other than this one was written.

**Object.**
- X2/memo.md **7afb0d9e63c9e112b86d1789dc0ba361** (1602 lines).
- **Diff target ff5f582b, reconstructed exactly:** the first 1464 lines of memo_pre_reviewD13_4f038a80.md hash to
  ff5f582bee4b4974e8a1a8cb1f08a42e. 160 lines differ. They are the §10.8 and §13.4 Lean hygiene fixes, the N1 and N4 text, and the new §14.3
  and §14.4. Nothing else changed.
- Scripts now: m2z_R1cert.py 550d365b, m2z_fullclass.py d939be93, m2z_twisted_cert.py d7577a07, m2z_padfix.py 13bb3866.
- As-run copies in scripts/asrun/ hash to **8a3fd6f3, d27388af and 04151a58** ✓.

## Verdict: PASS (one cosmetic nit)

| item | verdict |
|---|---|
| β₀ = 12/5 admissible at Ω₀ = 200 | **PASS.** The σ₁ envelope log(200/2π) − 1/200 − √2 log 2 = **2.4751822 > 2.4** (Arb), and the script asserts it at run time. The constants come out as a = 2.4, M_σ = 8.7524416 (N4 ✓), ν = 8.0e−27 (rod at N = 176: x = LΩ₀ ≈ 110, r = x²/((2N+1)(2N+3)) = 0.096 < 1 ✓), b₀ = 7.8e−13 |
| Plan A′ entries | **PASS.** All four parity sets are **complete: 3916 = 88·89/2 entries each**, as glob-loaded with the metadata assert. Max radius is ≤ 1.0e−12 (the retry policy held). The stopped parity-1 job left no file, and its six re-split chunks cover it |
| Plan A′ full class | **PASS.** Telperion PSD plus a ball recheck on both sectors at both windows. For example, at 1.0986: even ≥ 4.756477e−8, odd ≥ 1.243908e−5, with e = 8.8e−11 and 7.0e−12. The two-block correction is negligible (b₀²/a ≈ 2.6e−25) |
| Plan A′ twisted (per-vertex psd plus combine) | **PASS.** Each vertex file carries theta_exact = p/q, and the combine asserts it. I re-derived the binding test by hand: (b₀ + ρ)² = 1.6742e−10 against ℓ(a − ρ) = 5.1110e−9 at 1.0986, θ = 14513553/2⁴⁰; and 1.1437e−9 against 3.7763e−9 at 1.07, θ = 37933151/2⁴⁰ ✓ |
| **Brackets** | **3.4499999e−5 ≤ θ*(2L = 1.07) ≤ 3.6785e−5 and 1.3199999e−5 ≤ θ*(2L = 1.0986) ≤ 1.4465e−5: certified, and correctly rounded down** (the certified p/q values are 3.449999986e−5 and 1.319999956e−5). Ratios 1.066 and 1.096 |
| §14.4 R1 (padding) | **PASS.** The code now pads with a₀(5.3722 + √2 log 2 + β₀ + 1) ✓. The **Weyl restatement c − Δ is valid**: psd certified M̃ − (c + e)I ⪰ 0, the true entry error is ≤ stated + δ, so M ⪰ (c − nδ)I. I re-derived every Δ in Arb: 3.79/3.89e−17 (7/4) and 1.40/1.44e−16 (12/5) per sector, twice that for the twisted matrices. All twisted tests pass after the restatement (m2z_padfix_restated.txt). The ρ upper bound uses θ_float + 1e−18 ≥ p/q ✓ |
| N1, N4, N3 (Lean), records | **PASS.** The exact p/q table is correct. The shiftedLegendre restatement P_n(s) = shiftedLegendre_n((1 − s)/2) is right. `open Matrix`, `∑ ∈` and ‖·‖ are fixed |
| Process notes | The job-length record (one 28.1-min job, under the 30-min limit) and the throwaway /tmp file (removed, no data) are honestly reported. Neither affects the results. Noted as a scratch directory-rule slip |

**Nit (cosmetic).** §14.4's table prints the restated floors to 10 digits, so c − Δ rounds back up to c. For example,
"≥ 2.486270000e−5" stands for 2.48626999999996e−5, and "≥ 1.102199000e−5" likewise. The same happens for the ℓ′ values at 7 digits.
Either round down (2.486269999e−5) or write "c − Δ with Δ ≤ 2.9e−16". No conclusion depends on it.

## X1 final (445bcfff): confirmed

- X1/memo.md **445bcfffc03b29d9327886c4e8e9ab48**. Line 1326 now reads 3.7558e−35 ✓.
- The superseded-run note for upper_bound.json (9d1f8f9d) is at :1408 ✓.
- No other change was checked; none is needed.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.

# RK-3 S PREREG_AMEND (agent S, 2026-11-06; after observing P10's output; PREREG.md 1a001fa3 unchanged)

**Disclosure.** Written AFTER s_det.py ran. Observed: the registered P10 band's upper end L_pl^up (class-uniform:
sup_{c∈C} R_c(g_η) < 2C_η(0)²) does not exist below 1.001·L_det in any of the 19 A0 FC4 cells (out/det.out). Cause (not a
derivation error): a class-uniform sup over formal patterns ignores the zero-side (Hadamard/explicit-formula) information that
Theorem D uses, so it cannot reach L_det. P10 as registered is scored MISS (ill-posed: its upper end is vacuous). The lower end
held where it is non-vacuous (5 cells with ℓ ≥ 7.6). Nothing below changes any earlier prediction or result.

**New check F4′ (post-observation; calibration only, scored separately from the PREREG).** For planted objects R_K − pair_η
with ℓ ≥ 7.60278: the 5 A0 FC4 cells with ℓ ≥ 7.6, plus 12 new cells (A1 fields −3163, −45247, −261627, −2404147, −35230603,
−585811843; η ∈ {0.45, 0.49}), all on g_η as A0 (COMPUTED bisection crossing, Arb mid values):
- (theorem check; violation = error) L_pl ≤ L_det^pl, the planted Theorem D law (A0 a0_fc4 planted_Ldet), and
  ℓ < X̃_η(L_det^pl) (planted Theorem D is a 𝒟_0 certificate for the planted object; same chain as P11).
- (calibration; violation is a finding, not an error) L_X̃(ℓ, η) ≤ L_pl, where L_X̃ = the first L on a 1/32 grid with
  certified X̃_η(L) > ℓ (η-specific, not uniform). Prediction: holds in ≥ 80% of cells. Meaning if it holds: the 𝒟_0-sharp
  bracket [L_X̃, L_det] contains the planted crossings ("reproduced within the law's stated error").

**Reporting fix (no prediction affected).** D♮'s "best per L" must only use rows with ℓ_♮ > 7.60278 (rows with ℓ_♮ < 7.6 are
vacuous, not small constants).

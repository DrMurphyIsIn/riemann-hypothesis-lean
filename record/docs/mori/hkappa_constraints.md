# The `3/4 ≤ κ` use-sites in OpenAI's Lean, as explicit constraints (Phase 2b input for the sweep)

Session e4, 2026-10-15. Source tree: openai/math @ adc7f124, read in the built workspace
`telperion/examples/liu_dbn_bridge/work/oai/OAI/NumberTheory/DirichletL/` (read-only).
Spellings matched: `3/4≤κ`, `(3/4:ℝ)≤κ`, `3/4 ≤ κ`, `3/4≤kappa`, `3/4 ≤ kappa`. **58 occurrences in 42
files**, every one listed below. Free symbols: κ (and q := 6κ−1), ell (total slot length, z ≤ ell), M
(band width; A = total + ell is the plain length), ξ (support slack), e (clipping defect), M₀ (the width
floor used by `robust_fixed_slack`), c₀ (the M₀ divisor, 56 in the tree). "Feeds" says what the site
feeds: all of them feed `terminal_certificate` (Energy/CertifiedExistence.lean:40) → `CertifiedBand` →
Liu's `fixed_kappa_terminal_certificate` → the plain moment with capacity n₁+n₂+6κz ≤ M → the row count
R*(δ,x;κ) → the terminal exponent E(δ,x) → θ. The κ-dependence of θ itself enters only through (i) the
admissibility of κ (premise β* ≤ (1+κ)/2, i.e. κ ≥ 2β*−1) and (ii) the row count's c = 1/(3κ) (Mori
Prop 4.1 / Liu RHCount). The sites below constrain (i) from below; none of them touches (ii).

`conjecture1_proved = False`; this is bookkeeping for a half-plane constant.

## A. Sites where hκ is consumed arithmetically (the constraints)

| # | file:line | lemma | how hκ is used | constraint with free symbols | κ-threshold |
|---|---|---|---|---|---|
| A1 | Energy/ReferenceLowBranchGeometry.lean:22 | `slot_budgets` | `7/2·ell ≤ q·ell` | from 5M/6 ≤ total+ell and total+ell+q·ell ≤ M: q·ell ≤ M/6 (κ-free) and **ell ≤ M/(6q)** (stated as ell ≤ M/21, which needs q ≥ 7/2) | statement: κ ≥ 3/4; generic form: any q > 0 |
| A2 | Energy/ReferenceLowBranchGeometry.lean:30 | `reflected_low` | passes hk; consumes `he : ell ≤ M/21`, `hbudget : q·ell ≤ M/6` | A_comp := reflected+short+z ≤ (2/3 + 2·zcap)·M + ξ and A_comp + q·z ≤ (5/6 + 2·zcap)·M + ξ, where zcap = M-coefficient of the z cap (1/21 in the tree; 1/(6q) generically). Tree constants 16/21, 13/14 | as A1 |
| A3 | Energy/ReferenceLowBranchGeometry.lean:53 | `deleted_reference_cases` | passes hk to A1/A2 and to `balanced_reference_geometry` | — | as A1 |
| A4 | Energy/ReferenceLowBranchGeometry.lean:89 (no hκ; closes A2) | `reflected_low_admissible` | — | **ξ ≤ M·(1/6 − 2·zcap)** so that A_comp ≤ 5M/6 and A_comp + q·z ≤ M; tree: ξ ≤ M/14 (16/21+1/14 = 5/6, 13/14+1/14 = 1); generic with zcap = 1/(6q): ξ ≤ (1/6 − 1/(3q))M, positive iff q > 2 iff κ > 1/2 | κ > 1/2 for a positive reserve |
| A5 | Energy/ReferenceState.lean:76 | `balanced_reference_geometry` | `7/2·ell ≤ q·ell` → `ell ≤ M/21` (independent re-derivation of A1); also M/2 ≤ log(X₁X₂), log(X₁X₂) − M/4 ≤ M | same as A1 | as A1 |
| A6 | Energy/ReferenceState.lean:97 | `balanced_reflection_margins` | passes hκ to A5 and to A8 | reflected + M/4 + ell ≤ 23M/30 + ξ and + q·ell ≤ 14M/15 + ξ (rounded constants) | κ ≥ 13/18 via A8 |
| A7 | Energy/LiveClippingDefect.lean:187 | `robust_slot_budgets` | `7/2·ell ≤ q·ell` | from 5M/6 − e ≤ total+ell and total+ell+q·ell ≤ M: q·ell ≤ M/6 + e and **ell ≤ M/(6q) + e/q** (tree: M/21 + 2e/7) | as A1 |
| A8 | Moments/ReflectionRetainedLength.lean:62 | `positive_slot_width_drop` | `7/2·z ≤ q·z` → z ≤ M/21 → statement 23M/30, 14M/15 | from 5M/6 ≤ A, A + q·z ≤ M: z ≤ M/(6q); statement needs z ≤ M/20, i.e. **q ≥ 10/3** | **κ ≥ 13/18** (statement); proof text uses 7/2 |
| A9 | Energy/LiveClippingDefect.lean:200 | `robust_balanced_long_nonneg` | passes hk to A7 | 15M/28 − 9e/7 ≤ total − M/4 (tree); generic: (7/12 − 1/(6q))M − (1 + 1/q)e ≤ total − M/4 | as A1 |
| A10 | Energy/LiveClippingDefect.lean:210 | `robust_reflected_low` | passes hk; consumes `he : ell ≤ M/21 + 2e/7`, `hbudget : q·ell ≤ M/6 + e` | A_comp ≤ 16M/21 + ξ + 4e/7, A_comp + q·z ≤ 13M/14 + ξ + 11e/7 (tree); generic e-coefficients 2/q and 1 + 2/q | as A1 |
| A11 | Energy/LiveClippingDefect.lean:235 (no hκ; closes A10) | `robust_reflected_low_admissible` | — | **ξ + (1 + 2/q)e ≤ (1/6 − 1/(3q))M** (tree: ξ + 11e/7 ≤ M/14) | κ > 1/2 |
| A12 | Energy/LiveClippingDefect.lean:264 (no hκ) | `robust_fixed_slack` | — | with e = ξ = M₀/c₀ and M ≥ M₀: **(2 + 2/q)/c₀ ≤ 1/6 − 1/(3q)**; tree c₀ = 56 (minimum 36 at q = 7/2); at q = 10/3 the minimum is 39, so c₀ = 56 still closes | none new |
| A13 | Energy/PositiveHighSource.lean:57 | `balanced_volume_bound` | `nlinarith` on `length X₁ + length X₂ + 6κ·Σw ≤ width ≤ Mcap` to get X₁X₂∏Z^{w_i} ≤ Z^{Mcap} | needs Σw ≤ 6κ·Σw, i.e. **6κ ≥ 1** | κ ≥ 1/6 |
| A14 | Energy/PositiveHighParameters.lean:53 | `balanced_log_volume` | passes hκ to A13 | — | κ ≥ 1/6 |
| A15 | Energy/PositiveBalancedAdmission.lean:67 | `four_upper_scales` | derives `1/6 ≤ κ` (`original_scale_caps`), passes hκ to A13 | — | κ ≥ 1/6 |
| A16 | Energy/PositiveBalancedAdmission.lean:96 | `state_capacity_packet` | passes hκ to A13/A14 | — | κ ≥ 1/6 |
| A17 | Energy/OriginalHighReflectionPower.lean:41 (use at :79) | `original_high_power` | `1 ≤ 6κ` times a nonneg sum | **6κ ≥ 1** | κ ≥ 1/6 |
| A18 | Energy/OriginalHighReflectionBounded.lean:42 (use at :80) | `original_high_power` | as A17 | 6κ ≥ 1 | κ ≥ 1/6 |
| A19 | Energy/NaturalLowStage.lean:45 | `actual_low_from_bands` | `0 ≤ κ` (for `bounds`, `margins`), `1/6 ≤ κ` | κ ≥ 1/6 | κ ≥ 1/6 |
| A20 | Energy/NaturalLowPhysical.lean:39 | `actual_natural_low_physical` | `1/6 ≤ κ`; passes hκ to `parameter_gates` (A25) | κ ≥ 1/6 | κ ≥ 1/6 |
| A21 | Energy/PositiveHighPhysical.lean:38 | `actual_positive_high_physical` | `1/6 ≤ κ`; passes hκ | κ ≥ 1/6 | κ ≥ 1/6 |
| A22 | Energy/ZeroGrowthPhysical.lean:35 | `actual_growth_physical` | `1/6 ≤ κ`; passes hκ | κ ≥ 1/6 | κ ≥ 1/6 |
| A23 | Energy/NaturalHighStage.lean:38 | `actual_high_stage` | `0 ≤ κ` | κ ≥ 0 | κ ≥ 0 |
| A24 | Energy/NaturalZeroStage.lean:28 | `actual_zero_stage` | `0 ≤ κ` | κ ≥ 0 | κ ≥ 0 |
| A25 | Energy/FirstSourceParameters.lean:34 | `parameter_gates` | `0 ≤ κ` (for `bounds`; mesh M B κ ε > 0) | κ ≥ 0 (mesh positivity) | κ ≥ 0 |
| A26 | Energy/FirstSourceParameters.lean:65 | `eventually_actual_four_fit` | `0 ≤ κ` | κ ≥ 0 | κ ≥ 0 |
| A27 | Energy/CappedLowStage.lean:29 | `actual_capped_low` | `0 ≤ κ` | κ ≥ 0 | κ ≥ 0 |
| A28 | Energy/CappedAnalyticSuccessor.lean:34 | `actual_successor` | `0 ≤ κ` (`fineMesh_pos`) | κ ≥ 0 | κ ≥ 0 |
| A29 | Hecke/DetectorRowCountCrossing.lean:104 | `plain_capacity_bound` | `0 < 6κ`, `nlinarith` | (1−2m)/(6κ) ≤ 2/27 for 1/3 ≤ m ≤ 1/2; generic ≤ 1/(18κ). **No consumer in the tree** (grep for the name, `2/27`, `8/39`, `prime_supply_margin` finds only this file) | not binding |

## B. Sites where hκ is only passed through (statement-level `3/4 ≤ κ →` or forwarded)

| # | file:line | lemma | forwards to |
|---|---|---|---|
| B1 | Energy/PositiveHighBound.lean:56 | `actual_high_from_physical` | energy-band interface (`3/4≤κ→`) |
| B2 | Energy/OriginalHighReflectionOriginal.lean:44 | `original_high_from_low` | interface; carries `xi ≤ s.width/14` at :45 |
| B3 | Energy/OriginalHighReflectionGeometry.lean:15 | `original_long_positive` | A1 (`slot_budgets`) |
| B4 | Energy/OriginalHighReflectionGeometry.lean:42 | `actual_deleted_gates` | A1/A2; carries `hxiM : xi ≤ s.width/14` |
| B5 | Energy/OriginalHighReflectionSymmetricBounded.lean:43 | `original_unbalanced_from_low` | interface |
| B6 | Energy/ReferenceDivisors.lean:46 | `balanced_divisor_range` | A5 |
| B7 | Energy/ReferenceLivePower.lean:39 | `original_reference_power_live` | interface |
| B8 | Energy/ReferenceDeletionClipped.lean:15 | `deleted_long_le_width` | A5 |
| B9 | Energy/ReferenceDeletionClipped.lean:31 | `clipped_reflected_bound` | B8 |
| B10 | Energy/OriginalHighReflectionDeleted.lean:42 | `deleted_original_from_low` | interface; `xi ≤ s.width/14` at :43 |
| B11 | Energy/ReferenceDeletionCapacity.lean:30 | `deleted_reflection_excess` | A5 (via `balanced_reference_geometry`) |
| B12 | Energy/ReferenceDeletionCapacity.lean:60 | `deleted_reflection_removal` | B11 |
| B13 | Energy/PositiveHighAssemblyBounded.lean:50 | `actual_high_source_split` | interface |
| B14 | Energy/PositiveHighAssembly.lean:62 | `actual_high_source_split` | interface |
| B15 | Energy/ReferenceLowWindow.lean:30 | `deleted_reference_window` | A3, A4; carries `hxiM : xi ≤ M/14` |
| B16 | Energy/ReferenceLowDeletedGeometry.lean:19 | `actual_deleted_gates` | A3/A4; carries `hxiM : xi ≤ s.width/14` |
| B17 | Energy/ReferenceLiveBounded.lean:39 | `original_reference_power_live` | interface |
| B18 | Energy/ReferenceRobustPower.lean:41 | `original_reference_power_robust` | interface; derives `xi + 11(ρ/100)/7 ≤ s.width/14` at :71 |
| B19 | Energy/CertifiedExistence.lean:22 | `certified_bands` | all of the above |
| B20 | Energy/CertifiedExistence.lean:43 | `terminal_certificate` | B19 (the entry point Liu calls with κ = 3/4) |
| B21 | Energy/OriginalHighReflectionSymmetric.lean:86 | `original_unbalanced_from_low` | interface |
| B22 | Energy/ReferenceRobustOriginal.lean:44 | `original_reference_from_low_robust` | interface; `xi + 11·defect/7 ≤ s.width/14` at :45 |
| B23 | Energy/PositiveHighSource.lean:91 | `actual_positive_source_entry` | A13 |
| B24 | Energy/PositiveHighSourceBound.lean:78 | `actual_high_stage_from_physical` | interface |
| B25 | Energy/ReferenceRobustBounded.lean:42 | `original_reference_power_robust` | interface; `xi + 11(ρ/100)/7 ≤ s.width/14` at :72 |
| B26 | Energy/DeletedRobustGeometry.lean:19 | `actual_deleted_gates` | A7-A11; carries `hreserve : xi + 11e/7 ≤ s.width/14` |
| B27 | Energy/ReferenceRobustDeletedEnergy.lean:42 | `deleted_energy_from_low_robust` | interface; `xi + 11·defect/7 ≤ s.width/14` at :43 |
| B28 | Energy/PositiveHighSourceBounded.lean:57 | `actual_positive_source_entry` | A13 |
| B29 | Energy/LiveClippingDefect.lean:243 | `robust_deleted_cases` | A7, A10, A11 |
| B30 | Energy/LiveClippingDefect.lean:276 | `robust_deleted_reference_cases` | A9, A10, A11 |
| B31 | Energy/LiveClippingDefect.lean:323 | `robust_deleted_reference_window` | B30, A11 |
| B32 | Energy/LiveClippingDefect.lean:354 | `live_profiles_reference_window` | B31 with e = ξ = M₀/56 (A12) |

Count: 29 A-rows with an hκ hypothesis (A4, A11, A12 carry none and are listed because they close the
band) + 32 B-rows = 58 hκ occurrences. ✓

## C. The ξ-reserve sites (13) and the M₀ divisor

`xi ≤ width/14` or `xi + 11e/7 ≤ width/14`: OriginalHighReflectionOriginal:45, OriginalHighReflectionGeometry:42,
OriginalHighReflectionDeleted:43, OriginalHighReflectionPower:72, OriginalHighReflectionBounded:73,
ReferenceLowBranchGeometry:89, ReferenceLowWindow:30, ReferenceLowDeletedGeometry:19, ReferenceRobustPower:71,
ReferenceRobustBounded:72, ReferenceRobustOriginal:45, ReferenceRobustDeletedEnergy:43, DeletedRobustGeometry:19,
LiveClippingDefect:196,203,235,245,265,277,324. Generic reserve: ξ + (1 + 2/q)e ≤ (1/6 − 1/(3q))M.
M₀ divisor: LiveClippingDefect:264-265, 366-376 (c₀ = 56); constraint A12.

## D. What the sweep should find (stated before the sweep, to be confirmed or refuted)

Collecting A1-A29 with q = 6κ−1 free:
- A8 (statement constants 23/30, 14/15) needs q ≥ 10/3, i.e. κ ≥ 13/18 = 0.7222; re-threaded with
  κ-dependent constants it needs only a positive reserve, q > 2, i.e. κ > 1/2.
- A4/A11/A12 need (1/6 − 1/(3q)) > 0: κ > 1/2; and (2 + 2/q)/c₀ ≤ 1/6 − 1/(3q). With c₀ = 56, multiply by
  168q: 6q + 6 ≤ 28q − 56 ⟺ q ≥ 31/11 ≈ 2.818 ⟺ κ ≥ 7/11 ≈ 0.636. With c₀ free it is only q > 2.
- A13-A18: κ ≥ 1/6. A19-A28: κ ≥ 0. A29: no consumer.
- Upper side (not an hκ site but in the same argument): Mori Prop 4.1's r* ≥ 23/37 needs κ ≤ 3/4
  (kernel-checked in `MoriCount.rstar_range`).
So the Lean argument's own admissible κ-range, after re-threading, is (1/2, 3/4] (or [13/18, 3/4] with the
rounded constants). The premise β* ≤ (1+κ)/2 forces κ ≥ 2β* − 1 ≥ 2B_L − 1 = 0.74991414 (with the best
proved β*), which dominates every constraint above by a wide margin. θ_min(κ) along the route is Mori's
B(κ) = (7 + 18δ_c(κ))/(9 + 18δ_c(κ)), increasing in κ, so the κ chase is bounded by the bootstrap fixed
point θ = B(2θ − 1), about 6e−11 below θ*; freeing κ buys the 8th digit and nothing more. If the
independent sweep finds θ_min materially lower, the binding constraint it names is the thing to study.

# Mori's κ-extension of Liu's zero-free half-plane: what is kernel-checked, what is not (2026-10-15)

Session e4, Arda branch `rh/mori-kappa-extension` (local, not pushed), island `telperion/examples/liu_dbn_bridge/`,
modules `ArdaMoriRational.lean`, `ArdaMoriPremise.lean`, `AxiomGuardMori.lean`. Owner's scope decision:
**stop after the arithmetic phase**. Reviewed by bb (plan review) and a contrarian session (scale, gate).
`conjecture1_proved = False`: everything here concerns a zero-free HALF-PLANE Re s > θ* ≈ 0.874957; RH is
Re s > 1/2, and nothing here is progress on it.

## The claim

R. Mori (Zenodo 10.5281/zenodo.23355293, 14 Oct 2026; certificate 10.5281/zenodo.23356078; unrefereed; heavy
GPT/Claude use disclosed) takes Liu's Theorem 21.1, β* ≤ B_L = (1507 − 2√921)/1653, as premise, frees OpenAI's
moment parameter from κ = 3/4 to κ* = 37495707/50000000, and claims β* ≤ θ* = 43747851/50000000. At κ = 3/4
everything reduces to Liu. The gain is 4.98e−8 in θ.

| | B_L (Liu, kernel-checked) | θ* (Mori, claimed) | gain |
|---|---|---|---|
| θ | 0.87495706980 | 0.87495702000 | 5.0e−8 |
| Λ ≤ 2(θ−1/2)² | 0.2811856084 | 0.2811855337 | 7.5e−8 |
| 3/4 − κ* = 8.6e−5; dB/dκ ≈ 6e−4; bootstrap fixed point θ = B(2θ−1) ≈ θ* − 6e−11; Polymath15's numerical Λ ≤ 0.22 for scale. | | | |

Freeing κ over its admissible range buys the 8th digit. This is consistent with `LIU_DBN_BRIDGE_2026-10-11.md`
§2: Liu's B_L is the optimum of OpenAI's architecture **at κ = 3/4**; a better Λ needs a new input, not more
tuning. κ* is **not** an optimum: it is the premise boundary, κ* ≈ 2B_L − 1 with margin 4.0166e−10.

## Kernel-checked (Lean v4.34.1 / Mathlib d13f23b, the Liu island's pin; axioms = propext, Classical.choice, Quot.sound)

Compiled 2026-10-15 02:29 EDT (three modules, exit 0, 0 errors, 0 `sorry`; 43 `#print axioms` lines, all
`[propext, Classical.choice, Quot.sound]`). Logs: `mori/logs/` and
`telperion/examples/liu_dbn_bridge/logs/mori_axioms_2026-10-15.txt`. Build method: PLAN.md §0 (read-only
use of the [Arda checkout] workspace; `lean -o` into a scratch directory).

`ArdaMoriRational.lean` (imports Mathlib only):
- **Mori Lemma 5.1** `Mori.strict_endpoint`: E(δ,x) < −1/(5·10⁹) on 0 ≤ δ ≤ 5/6, 0 ≤ x ≤ 1/2, where E is Liu's
  (18.4) at d = h with Mori's row count R*(δ,x;κ*). Proof: Mori's Q = −2JE, the completed square
  4AQ = (2Aδ + D₁)² + V with the Appendix-A coefficients (transcribed from CERTIFICATE.json by script),
  coefficientwise positivity, A(1/2) = 25006447/18750000 < 2, V(0) > 10⁻⁸, 5/8 < J ≤ 5/2. This is Liu's
  `RHV2.universal_endpoint` (E ≤ 0, tight) made strict at κ*.
- **Mori Lemma 5.2** `gates`, `supply`, `savings`, `intermediate_range`, `central_slope`, `zeta_choice`.
- **(3.3)** `kappa_window`; **(3.5)-(3.7)** `slot_cap` (κ ≥ 7499/10000) and `slot_cap_sharp` (only κ ≥ 13/18 is
  needed); `band_closure` (ξ ≤ M/15) and `band_closure_fourteenth_fails`.
- `slot_budgets_old_fails`: OpenAI's Lean step `ell ≤ M/21` (`ReferenceLowBranchGeometry.slot_budgets`, which
  needs 3/4 ≤ κ) has a counterexample at κ = 7499/10000 (ell = 2500/52491 > 1/21), so a κ-extension of the Lean
  must re-thread that constant.
- **Mori Prop 4.1, algebraic part** `MoriCount.*`: Liu's `RHCount` with c = 1/(3κ) free: `rstar_range`
  (r* ≥ 23/37 for c ∈ [4/9, 10000/22497], i.e. κ ∈ [7499/10000, 3/4]; this is where κ ≤ 3/4 is used),
  `complementary_range`, `inverse_capacity_bound`, `plain_capacity_bound` (≤ 1/(18κ₀) = 5000/67491 < 7/37 < 1/5),
  `weighted_identity`, `crossing_identity`, `balanced_counts`, `affine_choice_bound`, `balance_is_minimax`,
  `J_bounds`, `t_range`, `Rstar_range`.

`ArdaMoriPremise.lean` (imports ArdaLiuBridge, hence Liu's kernel-checked Lean at pin 7d10420):
- **Mori (2.2)** `theta_lt_liu` (θ* < B_L), `liu_gap_bounds` (4.9799e−8 < B_L − θ* < 4.98e−8),
  `two_liu_minus_one_lt_kappa` (2B_L − 1 < κ*), `premise_margin_at_certificate_bound` (the certificate's
  11/27550000000 equals the margin at Mori's lower √921 endpoint), `premise_margin_certified`
  (11/27550000000 < κ* − (2B_L − 1): the certificate field is a certified LOWER bound on the margin; the
  √921 lower-bound tolerance is ≈ 1.66e−7).
- **Mori's premise, supplied by Liu** `premise_of_liu : HeckeZeroSupremum.beta ≤ (1 + κ*)/2`, from
  `CombinedPaper.algebraic_family_bound` (Liu Thm 21.1 for the Hecke FAMILY; our registered ζ node
  `RH.zeta_zero_free_liu` is its specialisation).
- `count_reduces_to_liu`, `tstar_reduces_to_liu`, `Rstar_reduces_to_liu`: at c = 4/9 the κ-generic algebra is
  Liu's `RHCount` / `RHV2.R`.

Mori's own checker (`verify_certificate.py`) covers the rational algebra; it was run here (`"ok": true`,
exit 0, with and without `-O`). The Lean above covers the same algebra plus the premise step and the Prop 4.1
algebra. No arithmetic error was found in Mori.

## NOT verified: Mori's analytic steps

- **Prop 3.1** (the moment extension from 3/4 ≤ κ ≤ 1 to 7499/10000 ≤ κ ≤ 3/4) and **the analytic half of
  Prop 4.1** (the row count with plain capacity (1−2m)/(6κ)) are unverified, and the §6 assembly at the new
  geometry (b*, ℓ*, θ*) is unverified. Mori says so himself; nothing here changes that.
- In OpenAI's Lean the hypothesis `3/4 ≤ κ` appears **58 times in 42 files** under
  `OAI/NumberTheory/DirichletL/{Energy,Moments,Hecke}`. It is consumed arithmetically as 0 ≤ κ, 1/6 ≤ κ,
  1 ≤ 6κ, and, genuinely, as 6κ−1 ≥ 7/2 in four lemmas (`slot_budgets`, `balanced_reference_geometry`,
  `robust_slot_budgets`, `positive_slot_width_drop`), giving ell ≤ M/21 → 16M/21, 13M/14 → reserve ξ ≤ M/14
  (with defect constants 2/7, 4/7, 11/7, 15/28, 9/7 and ~13 reserve sites). OpenAI's TeX derives z < M/21 and
  then ROUNDS to M/20 (23/30, 14/15, ξ ≤ ρ/30); Mori's (3.5)-(3.7) are that display; the Lean keeps the
  unrounded constant. So a κ-extension of the Lean is **an Arda fork of 42 OpenAI files**, re-threading
  M/21 → M/(6(6κ−1)), 16/21 → 2/3 + 1/(3q), 13/14 → 5/6 + 1/(3q), ξ-reserve → (1/6 − 1/(3q))M, followed by a
  κ-generic row count (`DetectorRowCountCrossing`, `Endpoint`, `NonfloorSourceCount`) and a re-instantiation
  of Liu's ~70 `analytic_high_v2` modules at Mori's geometry. Label for any such work: *"Arda's κ-extension
  of the OpenAI Lean, following Mori"*, not "a formalisation of Mori". It is not authorised; it is the
  user's call by name.
- **No conditional theorem.** A draft "ζ zero-free beyond θ* given the probe estimates at θ*" was found by
  the reviewer to have a hypothesis equivalent to its conclusion (the probe Prop has the shape
  `boundary < beta → …`; bb's `[auditor's tree]/review_mori_plan/ProbesIffDemo.lean` proves the abstract
  equivalence in core Lean with no axioms), i.e. it assumed Mori's Theorem A under another name. It was
  struck, not reworded, and the module was deleted.
  Any future conditional must satisfy: (G1) no field mentions β's bound or carries a `boundary < beta`
  antecedent, each field is the κ-generic form of a named OpenAI lemma whose proof uses hκ; (G2) each
  field's 3/4 instance closes by OpenAI's existing proof term; (G3) the conclusion follows by OpenAI's route.

## Unverified EXPECTATION about the κ chase (not computed; Phase 2b was not chosen)

The constraint inventory `mori/hkappa_constraints.md` (58 `3/4 ≤ κ` sites, extracted before the
scope decision; no sweep was run or commissioned) shows that, after re-threading, the Lean-side constraints
bound κ below only by a positive band reserve (κ > 1/2; κ ≥ 13/18 with the rounded constants; κ ≥ 7/11 with
the tree's M₀/56) and above by r* ≥ 23/37 (κ ≤ 3/4, kernel-checked), while the premise κ ≥ 2β* − 1 = 0.74991
dominates every Lean-side constraint. So θ_min along the route would be the bootstrap fixed point
θ = B(2θ − 1), ≈ 6e−11 below θ*. This is an expectation, not a computed or verified result. Also recorded:
`Hecke/DetectorRowCountCrossing.plain_capacity_bound` (the 2/27 statement) has no consumer in the tree.

## Registry

No node registered (owner scope). The three Liu nodes are unchanged. The wording "optimum at κ = 3/4" is
already on main (#745). Full map: `mori/PLAN.md`; review: `[auditor's tree]/review_mori_plan/`;
constraint list (extracted before the scope decision, not pursued): `mori/hkappa_constraints.md`.

# Formalising Mori's κ-extension on top of the Liu replay: the map

Session e4 (lead), 2026-10-15. All AI work. Independent auditor: bb, via the lead; a third
(contrarian) session contributed the scale table and the structural gate (CONTRARIAN_NOTES.md).
Worktree: `[Arda checkout]` on `rh/mori-kappa-extension` off `origin/main` at `17e5b83d3`. Nothing pushed.

**Scope statement, repeated in every document of this round.** `conjecture1_proved = False`. Mori's
Theorem A is a zero-free *half-plane* Re s > θ* := 43747851/50000000 = 0.874957020 for ζ (and the Hecke
family over Q(√−3)). The Riemann Hypothesis is Re s > 1/2. Nothing here is progress on RH.

**Labelling (adopted 2026-10-15).** Any κ-generic re-threading of OpenAI's Lean is *"Arda's κ-extension
of the OpenAI Lean, following Mori"*, not "a formalisation of Mori": Mori's (3.5)-(3.7) are the paper's
rounded constants (M/20, 23/30, 14/15) and the Lean keeps the paper's unrounded intermediate ones
(M/21, 16/21, 13/14). κ* is NOT an optimum. It is the premise boundary: κ* ≈ 2B_L − 1 with margin
4.0166e−10 (the certificate's 11/27550000000 = 3.993e−10 is a certified LOWER bound on that margin, not
the margin). Mori's own bootstrap fixed point (β ≤ θ ⇒ κ = 2θ − 1 ⇒ θ = B(2θ−1)) lies ~6e−11 below θ*.

## 0. Scale, sources, toolchain, and how builds are done

**Scale (contrarian, floats; exact rationals in ArdaMoriPremise).** B_L = 0.87495706980 → θ* =
0.87495702000: θ gain 5.0e−8. Λ bound 2(θ−1/2)²: 0.2811856084 → 0.2811855337, gain 7.5e−8 (Polymath15's
numerical 0.22 for scale). 3/4 − κ* = 8.6e−5, so dB/dκ ≈ 6e−4 (secant). Freeing κ over its admissible
range buys the 8th digit. This is consistent with LIU_DBN_BRIDGE §2: "a better Λ needs a new input, not
more tuning".

| Source | Where |
|---|---|
| Mori preprint (pdftotext, 529 lines) | `mori/mori-zero-free-half-plane-quasi-RH-v1.txt` (Zenodo 10.5281/zenodo.23355293, CC BY 4.0) |
| Mori certificate + checker | `mori/CERTIFICATE.json`, `verify_certificate.py` (Apache-2.0). **Ran it:** `python3 -B verify_certificate.py` and `python3 -B -O verify_certificate.py` both print `"ok": true`, exit 0 (20 checks, 2 mutation rejections). |
| bb's comparison and plan review | `[auditor's tree]/review_mori_qrh/COMPARE_mori_vs_liu_replay_2026-10-15.md`; `[auditor's tree]/review_mori_plan/REVIEW_mori_plan_2026-10-15.md` (+ `checks.py`, `ProbesIffDemo.lean`) |
| Liu's paper (arXiv:2610.12234v1) | `[local path] improved ... .pdf`, pdftotext in scratch directory (2414 lines); §§9, 10, 18-26 read |
| Liu's Lean (commit 7d10420) | `[local path]`, `CombinedPaperVerification.lean`, `V2Conditional.lean`, `analytic_high_v2/{V2MomentCertificate,V2TerminalCertificate,V2CentralExponent,V2AdaptiveExponent}.lean`, `moment_adapters/DetectorPlain{MomentParameters,Capacity}.lean` |
| OpenAI's Lean (openai/math @ adc7f124) | built workspace `telperion/examples/liu_dbn_bridge/work/oai/OAI/NumberTheory/DirichletL/{Energy,Moments,Hecke,PrimeRows}/`, `Endpoint.lean` (READ ONLY) |
| OpenAI's TeX (30 Sep 2026) | `[local path]` (16,677 lines; `lem:plain` l. 12531, the `M/21`/`M/20` step l. 12946-12978) |
| Arda main | `telperion/examples/liu_dbn_bridge/` (README, `lean/*.lean`, `LIU_PIN`, `liu_materialize.sh`), nodes `RH_zeta_zero_free_liu.toml`, `RH_dbn_real_zeros_of_liu_unconditional.toml`, `RH_dbn_real_zeros_ge_2811857.toml`, docs `LIU_DBN_BRIDGE_2026-10-11.md`, `SEXTIC_BOTTLENECK_2026-10-11.md`, [an internal note] |

**Toolchain correction.** The brief expected a v4.32.0 Mathlib pin. The Liu island is **Lean v4.34.1 /
Mathlib d13f23b** (OpenAI's and Liu's pin; `LIU_PIN`, `lakefile-stanza.lean`). Every module here must
compile at that pin. `[local path]` (v4.32) cannot be used for anything that imports
Liu or OpenAI.

**Build mechanism and HARD RULES (review (e), applied).** The only built environment at the pin is
`W = telperion/examples/liu_dbn_bridge/work/oai` (20 GB `.lake`, all Liu and OpenAI oleans),
which belongs to another session's worktree. It is used READ-ONLY:
- Compile with plain `lean -o $SCRATCH/X.olean -i $SCRATCH/X.ilean X.lean`, with `LEAN_PATH` =
  `$SCRATCH` + the workspace build dirs (obtained from `lake env` run in `W`, which only prints/sets
  environment and writes nothing; `lake env lean` alone would write no olean). Lean 4.34 with `-o`
  derives the module name from the path relative to its root directory (= cwd) and refuses a file outside
  it ("input file must be contained in root directory"), so the sources are COPIED into `$SCRATCH` and
  `lean` runs with cwd = `$SCRATCH`, never with cwd = `W`. Script: `scratch directory/lean/compile_mori.sh`,
  wrapped in `ARDA_LEAN_SLOTS=1 leanlock`.
- Never edit `W/lakefile.lean` (it would reconfigure the workspace and write `.lake/config`).
- Never `cp` new `.lean` files into `W`.
- Never run `liu_materialize.sh` with HERE = `[Arda checkout]` (line 51 does `rm -rf "$WORK"`).
- Nothing is written under `[Arda checkout]` or `[the shared Arda checkout]`. New modules live in `.../lean/`
  and are picked up by the island's own recipe (line 151) and the appended `ArdaMori` stanza in
  `lean/lakefile-stanza.lean` (the island's stanza file, not the workspace lakefile).
- Disk: 138 GB free; stop below 40 GB. No new Mathlib download; no second 20 GB workspace this round.

## 1. Mori's argument as a dependency graph

Legend: **[LIU]** = Liu's theorem, kernel-checked in our replay (exact Lean name given); **[OAI]** =
OpenAI's Lean, kernel-checked inside the same workspace, with the hypothesis that blocks reuse;
**[MORI]** = new in Mori, not machine-checked anywhere; **[RAT]** = exact rational algebra
(CERTIFICATE.json; Python-checked; Lean-checked in Phase 2).

```
Theorem A: β* ≤ θ* := 43747851/50000000; hence ζ(s) ≠ 0 for Re s > θ*
 │
 ├─ §6 terminal contradiction  [MORI, structure = Liu Prop 3.1 (continuation criterion, OpenAI Prop 2.1)]
 │    Lean: RHZeroFreeExtension.ActualPrimitiveContinuation.beta_le_of_uniform_physical_probes (boundary := θ*)
 │    takes 1/2 ≤ boundary ≤ 7/8 and `boundary < beta → probes`; then
 │    RHZeroFreeExtension.ActualDirichletTransfer.zeta_nonzero_of_hecke_bound  [LIU, κ-free].
 │    NOTE (review (c)): `boundary < beta → probes` at θ* is EQUIVALENT to β* ≤ θ*, i.e. to Theorem A
 │    itself; see §2.3.  No honest conditional theorem lives on this interface.
 │
 ├─ §6 direct bound |J_η| ≪ Z^{C_b(θ*)+ε}, C_b = l_x/2 + b/12   [LIU Prop 16.2; in Lean the analytic_high_v2
 │    modules are specialised to RHV2.{b,ell,boundary}]
 ├─ §6 principal factor, Lemma 17.1 / Prop 17.2 at (b*, ℓ*, θ*)        [LIU, same specialisation issue]
 ├─ Lemma 5.2 geometric gates and savings                                                      [RAT]
 │    = Liu's RHV2.gate_* lemmas at the new rationals.
 ├─ Lemma 5.1  E(δ,x) < −1/(5·10⁹) on [0,5/6]×[0,1/2], E = Liu (18.4) at d = h with R* of Prop 4.1  [RAT]
 │    = Liu's RHV2.universal_endpoint (E ≤ 0, tight) made strict, at κ*.  Proof: Q = −2JE,
 │      4AQ = (2Aδ+D₁)² + V, A,V coefficientwise positive, A(1/2) < 2, V(0) > 1e−8, 5/8 < J ≤ 5/2.
 │
 ├─ Prop 4.1  changed row count  R*(δ,x;κ) = 1−δ + (α−δ)δP_x / (2J),  c = 1/(3κ), A_c = 2−2cx,
 │    D_x = A_c+1−x, P_x = A_c(1−x), J = (α−δ)D_x + δP_x                                         [MORI]
 │    (a) algebra: r*(t) ≥ 23/37 (needs κ ≤ 3/4; r*(1,1/2) = (3−c)/(5−2c), r* − 23/37 = (9c−4)/(37(5−2c))),
 │        1/3 ≤ t−r* ≤ 1/2, inverse capacity ≤ 7/37, plain capacity (1−2m)/(6κ) ≤ 1/(18κ₀) < 7/37  [kernel-checkable]
 │        = Liu's RHCount.* with 8/9 → 2c, 17/9 → 1+2c, 2/9 → 1/(6κ).
 │    (b) analytic: OpenAI prop:detector-counts / Liu Prop 18.1 with plain capacity z_S = (1−2m)/(6κ).
 │        κ = 3/4 is BAKED IN: OAI/.../Hecke/DetectorRowCountCrossing.lean (denominator x = 3−17x/9,
 │        primeWeight, crossing), OAI/.../Endpoint.lean (denominator y = (37+34y)/18, primeWeight y,
 │        balancedRowCount), consumed by PrimeRows/NonfloorSourceCount.adaptiveRowExponent and Liu's
 │        `count_range` / V2AdaptiveExponent.adaptive_mixed_saving.  Not checked: further κ-constants there.
 │
 └─ Prop 3.1  κ-extension of OpenAI lem:plain from 3/4 ≤ κ ≤ 1 to 7499/10000 ≤ κ ≤ 3/4, premise β* ≤ (1+κ)/2  [MORI]
      │  In Lean: `3/4 ≤ κ` appears 58 times in 42 files under OAI/NumberTheory/DirichletL (list:
      │  mori/hkappa_constraints.md).  Liu instantiates κ = 3/4 via `kappaPlain D := 3/4`
      │  (moment_adapters/DetectorPlainMomentParameters.lean:30; analytic_high_v2/V2MomentCertificateAdapters.lean:1778),
      │  fed to OAI `terminal_certificate ... (hκ0 : 3/4 ≤ κ) (hκ : 2*beta−1 ≤ κ)` (Energy/CertifiedExistence.lean:40-44)
      │  through Liu's `fixed_kappa_terminal_certificate D F (hOld : beta ≤ 7/8) hBeta` (V2TerminalCertificate.lean:13).
      │
      ├─ premise β* ≤ (1+κ*)/2    [LIU: RHV2.beta_star_le / CombinedPaper.algebraic_family_bound : beta ≤ B_new,
      │                             plus 2B_L − 1 < κ* (margin 4.0166e−10; √921 lower-bound tolerance ≈ 1.66e−7)]
      │   This is Liu's FAMILY bound (Thm 21.1 for all Hecke L over Q(√−3)), not only our registered ζ node.
      ├─ (3.3) numerics on I = [κ₀, 3/4]: 6κ−1 ≥ 17497/5000 > 10/3                               [RAT]
      ├─ (3.5) z < M/(6(6κ−1)) ≤ M/20   (needs only κ ≥ 13/18); the TeX derives z < M/21 from 6κ−1 ≥ 7/2
      │   and then ROUNDS to M/20 (paper.tex l. 12950); the Lean keeps the unrounded M/21                [MORI/RAT]
      ├─ (3.6)-(3.7) A_comp ≤ 23M/30 + ξ,  A_comp + (6κ−1)z ≤ 14M/15 + ξ  = TeX eq:comparison-uncentered-margin
      │   VERBATIM (l. 12971-12978, "margin M/15, choose ξ ≤ ρ/30").  As functions of q = 6κ−1 (review (a)):
      │   z ≤ M/(6q); A_comp ≤ (2/3 + 1/(3q))M + ξ; A_comp + qz ≤ (5/6 + 1/(3q))M + ξ; reserve ξ ≤ (1/6 − 1/(3q))M;
      │   with a defect e the e-coefficients are 1/q, 2/q, 1+2/q and reserve 1+2/q.
      │   q = 7/2 (Lean): M/21, 16/21, 13/14, ξ ≤ M/14; e: 2/7, 4/7, 11/7, 15/28 − 9e/7; min M₀-divisor 36.
      │   q = 10/3 (κ ≥ 13/18, rounded): M/20, 23/30, 14/15, ξ ≤ M/15; e: 3/10, 3/5, 8/5, 8/15 − 13e/10; min divisor 39.
      │   M₀/56 → M₀/60 is NOT needed (1/56·13/5 < 1/15); the upstream ρ/100 choices also still close.
      ├─ (3.4), (3.8)-(3.10) point evaluation, strictly smaller children, excess ratio 1/6     [OAI, κ-generic
      │   given 0 ≤ κ, 1/6 ≤ κ, 1 ≤ 6κ, 0 ≤ 6κ−1; all other arithmetic uses of hκ are of this kind]
      └─ exceptional rows / induction envelope                                                   [OAI, κ-free as stated]
```

### How the pieces are wired in Liu's Lean (what a κ-extension would have to re-wire)

```
RHV2.zeta_nonzero  ←  zeta_nonzero_of_hecke_bound  ←  hecke_nonzero  ←  beta_star_le
   ←  beta_le_of_uniform_physical_probes boundary (PhysicalProbeEstimates)
   ←  V2FullVerification / analytic_high_v2 (≈70 modules, all at RHV2.{b,ell,boundary,h,x,y})
        ├─ V2CentralExponent.balanced_physical_margin  ←  RHV2.universal_endpoint (E ≤ 0)      [Lemma 5.1 slot]
        ├─ V2AdaptiveExponent.adaptive_mixed_saving   ←  count_range, OAI adaptiveRowExponent (κ=3/4) [Prop 4.1 slot]
        └─ V2MomentCertificate.fine_moments_of_original_headline (hOld : beta ≤ 7/8)
              ←  fixed_kappa_terminal_certificate  ←  OAI terminal_certificate (3/4 ≤ κ, 2β−1 ≤ κ)   [Prop 3.1 slot]
```

## 2. Lean modules (all in `telperion/examples/liu_dbn_bridge/lean/`, same workspace, same pin)

Picked up by `liu_materialize.sh` line 151 (`cp lean/*.lean work/`) and the `ArdaMori` /
`AxiomGuardMori` stanza appended to `lean/lakefile-stanza.lean`. Nothing of Liu's or Mori's is vendored;
Mori's certificate is Apache-2.0 and its numbers are transcribed by script as literals with attribution.
Names reused, never redefined: `riemannZeta`, `CombinedPaper.B_new`, `RHV2.boundary`, `RHV2.beta_star_le`,
`CombinedPaper.algebraic_family_bound`, `RHV2.PhysicalProbeEstimates` (as the template whose vacuity is
proved), `RHCount.*`, `RHV2.R`, `HeckeZeroSupremum.beta`, `beta_le_of_uniform_physical_probes`,
`zeta_nonzero_of_hecke_bound`, `sqrt921_bounds`, `liu_boundary_eq` (ArdaLiuBridge).

### 2.1 `ArdaMoriRational.lean` (imports Mathlib only) — Lemma 5.1, Lemma 5.2, (2.2)/(3.3), (3.5)-(3.7), Prop 4.1 algebra
`MoriCount.*` (κ-generic count algebra with c = 1/(3κ) as parameter, hypotheses 0 ≤ c ≤ 10000/22497 and
4/9 ≤ c where κ ≤ 3/4 is used), `Mori.{κ,B,ℓ,b,lx,ly,h,c,C0,R,E,Q,Acoef,D1coef,Gcoef,V}`,
`Mori.quadratic_identity`, `discriminant_identity`, `complete_square`, `Acoef_pos`, `Acoef_lt_two`,
`V_lower`, `Q_lower`, `exponent_identity`, **`strict_endpoint : E δ x < −(1/(5·10⁹))`** on the rectangle,
`gates`, `supply`, `savings`, `intermediate_range`, `central_slope`, `zeta_choice`, `kappa_window`,
`slot_cap`, `slot_cap_sharp` (κ ≥ 13/18), `slot_budgets_old_fails` (OpenAI's `ell ≤ M/21` has a
counterexample at κ = 7499/10000: ell = 2500/52491), `band_closure`, `band_closure_fourteenth_fails`.

### 2.2 `ArdaMoriPremise.lean` (imports ArdaLiuBridge) — Mori (2.2) in Liu's vocabulary
`theta_lt_liu : θ* < B_L`, `B_lt_B_new`, `liu_gap_bounds : 4.9799e−8 < B_L − θ* < 4.98e−8`,
`two_liu_minus_one_lt_kappa : 2B_L − 1 < κ*`, **`premise_of_liu : HeckeZeroSupremum.beta ≤ (1+κ*)/2`**
(from `CombinedPaper.algebraic_family_bound`), `count_reduces_to_liu`, `tstar_reduces_to_liu`,
`Rstar_reduces_to_liu` (at c = 4/9 the generic algebra is Liu's `RHCount`/`RHV2.R`), `c_strict`.

### 2.3 Phase 4 STRUCK; `ArdaMoriConditional.lean` DELETED (the owner's scope decision: stop after the arithmetic phase)
The draft module stated `Mori.ProbeEstimates` (Liu's probe Prop at θ*) and would have derived ζ zero-free
beyond θ* from it. bb showed `ProbeEstimates ↔ beta ≤ θ*` (forward: the continuation criterion; backward:
ex falso), i.e. the hypothesis IS Mori's Theorem A for the family; the abstract equivalence is proved in
bb's `[auditor's tree]/review_mori_plan/ProbesIffDemo.lean` (core Lean, no axioms). The module was deleted
and nothing from it is a deliverable or registered.

**Structural gate for any future conditional (contrarian; endorsed by bb and the lead).**
(G1) No bundle field may mention β's bound or carry a `boundary < beta` antecedent; each field must be
the κ-generic form of a NAMED OpenAI lemma whose proof uses hκ, with κ free and β absent.
(G2) Each field's 3/4 instance must close by OpenAI's existing proof term for that lemma, not by Liu's
conclusion. (G3) The conditional theorem must follow from the bundle by OpenAI's own route.
The probe interface cannot satisfy (G1), so there is no honest conditional theorem on it; Phase 4 is
struck rather than reworded. A bundle that satisfies G1-G3 would be the κ-generic `terminal_certificate`
(Mori's Prop 3.1, owner Mori), the κ-generic row count (Prop 4.1, owner Mori) and Liu's analytic_high_v2
re-instantiated at Mori's geometry (owner: a re-instantiation of Liu); G3 for it IS the 42-file fork plus
the 70-module re-instantiation, which is not authorised (user's call by name).

### 2.4 `AxiomGuardMori.lean` — `#print axioms` for every name above; expected `[propext, Classical.choice, Quot.sound]`.

## 3. Kernel-checkable now / needs a fork / may not be provable as stated

**Kernel-checkable this round (exact rationals):** §2.1, §2.2, and the two lemmas of §2.3. This is what
Mori's own checker covers, plus the premise step, plus the Prop 4.1 algebra, plus the demonstration that
OpenAI's Lean step `ell ≤ M/21` does not extend below κ = 3/4.

**Needs a fork of OpenAI's and Liu's Lean (NOT this round; NOT authorised):**

1. *Prop 3.1 in Lean* = "Arda's κ-extension of the OpenAI Lean, following Mori": re-prove the energy
   induction with `(hκ : 7499/10000 ≤ κ)` (or `13/18 ≤ κ`) in place of `3/4 ≤ κ`. The hypothesis appears
   58 times in 42 files (hkappa_constraints.md). It is consumed arithmetically as `0 ≤ κ` (8 files),
   `1/6 ≤ κ` (4), `1 ≤ 6κ` (OriginalHighReflection{Power,Bounded}), and the one genuine fact `6κ−1 ≥ 7/2`
   is derived in FOUR lemmas (review (a)): `ReferenceLowBranchGeometry.slot_budgets`,
   `ReferenceState.balanced_reference_geometry` (proves `ell ≤ M/21` itself), `LiveClippingDefect.robust_slot_budgets`
   (`ell ≤ M/21 + 2e/7`, with 4e/7, 11e/7, reserve ξ + 11e/7 ≤ M/14, and 15M/28 − 9e/7 in `robust_balanced_long_nonneg`),
   and `Moments/ReflectionRetainedLength.positive_slot_width_drop` (statement already 23/30, 14/15; proof via M/21).
   The ξ-reserve `ξ ≤ width/14` or `ξ + 11e/7 ≤ width/14` occurs at ~13 sites (OriginalHighReflection{Geometry,
   Original, Deleted, Power, Bounded}, ReferenceLowWindow, ReferenceLowDeletedGeometry, ReferenceRobust{Power,
   Bounded, Original, DeletedEnergy}, DeletedRobustGeometry, LiveClippingDefect). Only STATEMENT constants
   change; no parameter choice (M₀/56, ρ/100) has to change. `Hecke/DetectorRowCountCrossing.plain_capacity_bound`
   (≤ 2/27) has no consumers in the tree.
2. *Prop 4.1 in Lean* = κ-generic `DetectorRowCountCrossing`, `Endpoint` (`denominator`, `primeWeight`,
   `balancedRowCount`), `NonfloorSourceCount.adaptiveRowExponent` and their consumers up to Liu's `count_range`.
3. *Liu's analytic_high_v2 at the new geometry* = ~70 modules + 18 moment adapters, with `universal_endpoint` →
   `Mori.strict_endpoint`, the gates → `Mori.gates`, `hOld : beta ≤ 7/8` → `Mori.premise_of_liu`.

**Might not be provable as stated (flags; none found false):** r*(t) ≥ 23/37 holds on I with equality only
at κ = 3/4 (kernel-checked in `rstar_range`); the premise margin is 4.0166e−10 and the √921 lower-bound
tolerance is ≈ 1.66e−7 (7 decimals suffice, 6 fail; `sqrt921_bounds` has width 1e−10); `R_mid = 76/75 − 2δ/3`
is κ-free; Mori's §6 parameter ordering is prose with no Lean counterpart to compare against.

## 4. Phase 2b: the hκ constraint list and the TRUE optimum of the Lean argument in κ

Deliverable `mori/hkappa_constraints.md`: per hκ use-site, file:line, lemma, the inequality with
κ (q = 6κ−1), ell, the M-ratios and the M₀ divisor as FREE symbols, and which bound it feeds. The contrarian
session runs an independent exact-rational sweep for θ_min(κ) with the binding constraint set. Expectation
stated in advance (to be confirmed or refuted by the sweep): the Lean's own constraints bound κ below only
by the band reserve (1/6 − 1/(3q)) > 0, i.e. κ > 1/2, far below the premise constraint κ ≥ 2β−1 ≈ 0.74991;
so the κ chase on this route is bounded by the bootstrap fixed point θ = B(2θ−1), ~6e−11 below θ*, and
"freeing κ buys the 8th digit" stands.

## 5. Registry plan (status draft, no grant)

Namespace `RH.*`, artifacts in `liu_dbn_bridge/lean/`, statements via the mission CLI (verbatim
extracts; vocabulary added to `Statements/RHDefs.lean` by `build_rhdefs.py` from line ranges of
`ArdaMoriRational.lean`, as the DBN block was).

| node | statement | kind | depends_on | label |
|---|---|---|---|---|
| `RH.mori_strict_endpoint` | `Mori.strict_endpoint` (Lemma 5.1 at κ*) | lemma | — | KERNEL (Mathlib only) |
| `RH.mori_count_rstar_range` | `MoriCount.rstar_range` (r* ≥ 23/37 on c ∈ [4/9, 10000/22497]) | lemma | — | KERNEL |
| `RH.mori_slot_cap` | `Mori.slot_cap` ((3.5)-(3.7) for κ ≥ 7499/10000) | lemma | — | KERNEL |
| `RH.mori_theta_lt_liu` | `Mori.theta_lt_liu` (θ* < B_L) | lemma | — | KERNEL |
| `RH.mori_zeta_zero_free` | `∀ s, θ* < s.re → riemannZeta s ≠ 0` (unconditional) | milestone | `RH_zeta_zero_free_liu` (Mori's premise) | **BLOCKED**; no artifact |

Not registrable in RHDefs vocabulary (they mention OpenAI's `HeckeZeroSupremum.beta`): `premise_of_liu`,
`probes_iff_beta_le`, `zeta_zero_free_of_hecke_beta_le`; they stay in the island and the docs. The Liu
nodes are not touched. The former Phase-4 node `RH.mori_zeta_zero_free_of_probes` is struck.

## 5a. Scope decision (owner, 2026-10-15): STOP AFTER THE ARITHMETIC PHASE

Only Phase 2 (the kernel-checked rational core and premise lemmas) is finished. `ArdaMoriConditional.lean`
was removed from the island (its finding, the probe-interface vacuity, is recorded in §2.3 and in NOTE.md);
Phase 2b (the κ-sweep) is dropped (hkappa_constraints.md was extracted before the decision and is left
as-is, not pursued); no registry node is created; the fork is not authorised. Deliverables: the two Lean
modules + AxiomGuardMori, `mori/NOTE.md`, this plan, a local commit (no push, no PR).

## 6. Order of work

1. Phase 1 (this file) → reported. Review applied (below).
2. Phase 2: compile the four modules (queued on the single Lean slot), `#print axioms`, report.
3. Phase 2b: hkappa_constraints.md → lead → contrarian sweep; report separately.
4. One-page note: "analytic content unverified; a κ-extension of the OpenAI Lean is a fork of 42 files"
   (telperion/docs/MORI_KAPPA_EXTENSION_2026-10-15.md).
5. Registry drafts (§5), commit locally with the required trailers; do not push.

## Review applied (bb, 2026-10-15; REVIEW_mori_plan_2026-10-15.md)

- (a) GAP → §1 and §3 now carry the four derivation sites of `6κ−1 ≥ 7/2`, the defect constants
  (2/7, 4/7, 11/7, 15/28, 9/7 → 3/10, 3/5, 8/5, 8/15, 13/10), the ~13 ξ-reserve sites, "58 times in 42
  files", and the correction that M₀/56 → M₀/60 is unnecessary (minimum divisor 39). The claim that
  `slot_budgets` is the only site was wrong and is withdrawn.
- (b) wording → "the Lean keeps the paper's unrounded intermediate constant", not "sharper"; the TeX also
  uses κ ≥ 3/4 in its derivation and its displayed conclusion holds for κ ≥ 13/18.
- (c) WRONG → Phase 4 struck. `probes_iff_beta_le` kernel-checks the vacuity. No node for the transfer
  lemma. G1-G3 recorded.
- (d) SOUND → the certificate's 11/27550000000 is a certified lower bound on the premise margin (4.0166e−10),
  and the √921 lower-bound tolerance is ≈ 1.66e−7, not 1e−10; `ArdaMoriPremise.lean`'s docstring was
  corrected accordingly.
- (e) GAP → §0 build rules; the compile script uses plain `lean -o` into the scratch directory with `LEAN_PATH`
  from `lake env`, never touches `W`'s lakefile or files, never runs the materialize script against `[Arda checkout]`.
- Contrarian additions → labelling and scale (§0), structural gate (§2.3), Phase 2b (§4), fork not authorised.

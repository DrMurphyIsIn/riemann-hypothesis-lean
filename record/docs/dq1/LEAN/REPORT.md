<!-- Assembled by the lead from dq1_LEAN's 8 messages (the subagent could not write files); text verbatim. -->

# DQ-1 Lean statement layers: build report

2026-10-31. DQ-1 Lean builder (one session). I applied bb's corrections to the Telperion statement layers of S1–S4, P1–P4 and X1–X4, proved what I could, and built every file with the Lean kernel. P5 is in the addendum. **Nothing in this directory is progress on RH.** conjecture1_proved = False.

## 0. Summary (12 original memos; P5 rows are in the addendum)

| status | count |
|---|---|
| PROVED | 111 |
| FALSE | 3 (P1 T6 and P1 T9, both flagged by bb; **X1 `high_band_operator`, new**) |
| ILL-TYPED | 3 (S2 TS12, P3 L5, X1 `head_L115_even_posdef`) |
| NEEDS-MACHINERY | 9 (P2 L6 ×6, P3 L1, P3 L6, P4 `farey_cutnorm`) |
| OPEN | 7 (S2 TS6, S3 L3, P1 T5(c), P2 L5, X1 `shift_pair_le`, X1 `schur_shift_bound`, X2 `legendre_fourier_bound`) |
| **total** | **133** |

**New FALSE finding (beyond bb's flags): X1 `high_band_operator`** (X1/memo.md §10).
- The binder of `∫ t, _` takes its body at precedence 60, and `-` is 65. So the right-hand side `(1 / (2 * Real.pi)) * ∫ t, ‖gh t‖ ^ 2 * Ω t - primeForm` parses as (1/2π)·∫ (‖ĝ‖²Ω − primeForm) dt.
- For primeForm ≠ 0 that integrand is not integrable on ℝ, so Lean's integral of it is 0, and the statement then claims LHS ≤ 0.
- The claim fails, and the failure is kernel-checked (`high_band_operator_false`). The witness is ĝ = 1_[0,1], Ω ≡ 1, μ = 0, primeForm = −1: the left side is 1/2π > 0 and the right side is 0.
- The intended reading, `((1/2π) * ∫ t, ‖gh t‖^2 * Ω t) - primeForm`, is PROVED as `high_band_operator_parenthesized`. That is a separately named theorem, not the memo's statement.

**Other things the build turned up:**
- **P1 T9 does not elaborate as written.** `(3 : ℚˣ)` has no numeral instance, and the pinned Mathlib's `PowerSeries.coeff` takes the ring implicitly, so `PowerSeries.coeff ℚ n` is a type error. bb's corrected form needs the same `coeff n` syntax fix, which I applied. The intended meaning of the original (with the unit 3 written `Units.mk0 3 _`) is FALSE, and that is kernel-witnessed (`F3_deletion_count_invUnitsSub_false`).
- **X2 `affine_psd_hull` elaborates only with `open scoped ComplexOrder`.** Its `≤` is the order on ℂ, which Mathlib scopes. I added that `open` around it and changed no text.
- **S1's two Telperion-emitted theorems were not saved to disk** (no emitted `.lean` text in S1/). I reconstructed them from the memo's description and marked them RECONSTRUCTED.
- **Placeholders I instantiated:**
  - `χ₅` (S2): Mathlib's `quadraticChar (ZMod 5)` pushed to ℂ, i.e. "Legendre mod 5".
  - `smooth23`, `q`, `qdot`, `cmax`, `D` (P3), exactly as the memo describes them.
  - `piq` (P1), by the memo's Möbius formula over ℚ.
  - `ψ` (S2 TS4), the memo's ∑' n:ℕ+, exp(−πn²x).
  - `Astar` and `riemannChi` (P3, used only in recorded `Prop`s).
- **TS3 is proved, not just stated.** The proof does both obligations: rootNumber χ₅ = 1 (via the explicit Gauss sum √5) and χ₅⁻¹ = χ₅. I also proved TS3's hypothesis `χ₅.IsPrimitive`, so `S2.Λ25_fe_uncond` holds unconditionally (it is not vacuous).

## 1. Build

**Environment.** I used only the private env [local tools]/lean-env: Lean v4.35.0, Mathlib v4.35.0, `import Mathlib`.
- No `lake` was run, [local path] replay tools] and the shared packages dirs were not touched, and no git was used.
- Each file was built on its own, with plain lean through the machine-wide lock, in the foreground, one at a time:

    P=[local tools]/lean-env/.lake/packages
    LP=$(ls -d $P/*/.lake/build/lib/lean | tr '\n' ':')
    cd dq1/LEAN && ARDA_LEAN_SLOTS=1 LEAN_PATH="$LP" leanlock \
      [local path] DQ1_<memo>.lean

**Final builds** of the files in this directory, as copied here:

| file | md5 | lines | exit | errors | warnings (all linter) | `#print axioms` lines | elapsed |
|---|---|---|---|---|---|---|---|
| DQ1_S1.lean | 53c7acbdaf079ef73e7f0dcb2dea625e | 340 | 0 | 0 | 1 | 12 | 12 s |
| DQ1_S2.lean | 5e2407ee963b57fbcd62d8615b380c51 | 454 | 0 | 0 | 5 | 12 | 6 s |
| DQ1_S3.lean | c3d5450056ec9843b9d1bd8b514eae66 | 499 | 0 | 0 | 3 | 10 | 6 s |
| DQ1_S4.lean | 9c63775a8de6170f34fba24add16bae4 | 205 | 0 | 0 | 1 | 14 | 6 s |
| DQ1_P1.lean | 7251e42eac35ef53fe23c7cc6ee5b2ec | 392 | 0 | 0 | 4 | 14 | 6 s |
| DQ1_P2.lean | 20ed14dc416cef662cd497f09ed6473c | 218 | 0 | 0 | 2 | 6 | 5 s |
| DQ1_P3.lean | 5a5099a819277055c6b67de9db504451 | 242 | 0 | 0 | 2 | 3 | 7 s |
| DQ1_P4.lean | ac8224396b2da363f400fe021ffc0e22 | 247 | 0 | 0 | 0 | 12 | 6 s |
| DQ1_X1.lean | 30c18982d90ab04f27789d88111538e0 | 292 | 0 | 0 | 2 | 5 | 6 s |
| DQ1_X2.lean | 65787521d1d9af4b082de32540e3fd89 | 334 | 0 | 0 | 8 | 8 | 6 s |
| DQ1_X3.lean | 4d4ee699235f24df663667ef05bdfad6 | 102 | 0 | 0 | 1 | 9 | 5 s |
| DQ1_X4.lean | 50700f42f69d5239e0b8cb6a24720560 | 85 | 0 | 0 | 1 | 11 | 5 s |

(The first cold build of each file took 20–40 s, which is Mathlib .olean loading.)

**Axioms.** All 116 `#print axioms` outputs fall into three groups:
- 114 are exactly `[propext, Classical.choice, Quot.sound]`;
- `DQ1.P1.flip_exponent` is `[propext]`;
- `DQ1.P1.E1_weight4` "does not depend on any axioms".

That makes 115 "depends on axioms" lines. No `sorryAx` appears anywhere.

**Forbidden tokens.** A grep of all files finds no `sorry`, `admit`, `axiom` declarations, `native_decide`, `implemented_by` or `@[extern]`. (The only grep hit is the English word "admits" in an S4 docstring.) `decide` appears as plain kernel `decide`, for `E1_weight4`, for `quadraticChar (ZMod 5)` values, and for small finsets of `ZMod 5`.

**Warnings** are linter-only: deprecations (`if_pos`, `PNat.one_le`, `Set.mem_setOf_eq`, `tendsto_finset_sum`), six unused simp arguments, one no-op `push_cast`, one duplicated-namespace note (`perprime_ratio.perprime_ratio`, the emitted name), and unused hypotheses. **The unused hypotheses matter for faithfulness**, and are listed in §3.

**Unproved statements** appear in the files only as `def … : Prop := …`, so the build shows that they elaborate. The exceptions are the three ILL-TYPED ones, which cannot be elaborated and are present as comments. No unproved statement is stated as a `theorem`.

**Faithfulness check (mechanical).** `faith.py` (scratch directory) strips whitespace and comments from each delivered theorem's signature and searches for it in the memo text plus that memo's emitted outputs.
- Every memo theorem I label "verbatim" below is found verbatim.
- The intentional differences are exactly the corrected or reconstructed ones: P1 T1/T6/T9, S1's two emitted, P2 L6 (numerals per bb), P4 `farey_cutnorm` (bb's ∀ε∃C form, plus `∑ x in` → `∑ x ∈` syntax).
- That leaves the `Prop` records and the helper lemmas.

## 2. Statement table

The columns are memo | name | status | file:line | axioms | faithfulness note. All files are in dq1/LEAN/. The axioms column uses std = [propext, Classical.choice, Quot.sound]. Helper lemmas (marked "Helper (new)" in the files) are not listed.

### S1 (memo §F.2; REVIEW_S1 §7: all true as written)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| S1 | lagarias_factor_strict | PROVED | DQ1_S1.lean:11 | std | verbatim; memo's nlinarith body closes |
| S1 | hb_zero_on_line | PROVED | DQ1_S1.lean:16 | std | verbatim; no differentiability needed (as bb said) |
| S1 | family_online_implies_zero_free | PROVED | DQ1_S1.lean:33 | std | verbatim. Proof: \|E\|−\|E^#\| is continuous and never 0 on the connected half-plane (any zero gives a θ with an off-line family zero), and is >0 at s₀ (IVT). Only continuity of E is used |
| S1 | universal_profile_bounded | PROVED | DQ1_S1.lean:95 | std | verbatim |
| S1 | multiplier_limit_const | PROVED | DQ1_S1.lean:152 | std | verbatim; four σ cases as bb sketched; ℕ-subtraction harmless |
| S1 | jensen_deg2_pos | PROVED | DQ1_S1.lean:271 | std | verbatim; memo body |
| S1 | cosh_quadratic_model | PROVED | DQ1_S1.lean:276 | std | verbatim; ring |
| S1 | cosh_heat_quadratic | PROVED | DQ1_S1.lean:281 | std | verbatim; ring |
| S1 | pair_variance_law | PROVED | DQ1_S1.lean:286 | std | verbatim; ring |
| S1 | homotopy_double_zero_iff | PROVED | DQ1_S1.lean:292 | std | verbatim (bb did not list it; checked TRUE here) |
| S1 | LagariasShiftFactor.lagariasshiftfactor | PROVED | DQ1_S1.lean:318 | std | **RECONSTRUCTED**: emitted text not on disk. Memo says "0 ≤ 4*p*q"; hypotheses 0 ≤ p, q assumed (as for every `prove` emission). Positivity core only |
| S1 | JensenDeg2Turan.jensendeg2turan | PROVED | DQ1_S1.lean:324 | std | **RECONSTRUCTED** from "0 ≤ d + b² + 2bcx + c²x² for b, c, d, x ≥ 0". Orthant core only; the all-ℝ version is jensen_deg2_pos |

### S2 (memo §12.5, §9 for the TS3 definition; REVIEW_S2 + REVIEW_S2_DELTA)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| S2 | TS1 S2_dlVP_trig.s2_dlvp_trig | PROVED | DQ1_S2.lean:13 | std | verbatim; hx unused (0 ≤ 2x² for all x) |
| S2 | TS2 S2.cos_two_pi_div_five | PROVED | DQ1_S2.lean:23 | std | verbatim |
| S2 | TS3 S2.Λ25_fe | PROVED | DQ1_S2.lean:114 | std | statement and Λ25 definition (:110) verbatim from §9/§12.5 (REVISED, completed objects). `χ₅` defined at :18 as quadraticChar (ZMod 5) → ℂ. The proof discharges rootNumber χ₅ = 1 (Gauss sum = √5 computed explicitly) and χ₅⁻¹ = χ₅. Holds at every s, poles included |
| S2 | TS3 hypothesis | PROVED | DQ1_S2.lean:153, :168 | std | `χ₅_isPrimitive` (new), so `S2.Λ25_fe_uncond` holds unconditionally: TS3 is not vacuous |
| S2 | TS4 S2.Phi_eq_jet | PROVED | DQ1_S2.lean:398 | std | verbatim; ψ (:347) defined as the memo specifies. Termwise differentiation (Mathlib `hasDerivAt_tsum_of_isPreconnected` on y > x/2). `deriv` here is not junk: ψ is shown differentiable at e^{4u} and deriv ψ is computed on a neighbourhood |
| S2 | TS5 S2.gk_edge | PROVED | DQ1_S2.lean:171 | std | verbatim |
| S2 | TS5 S2.half_shift_critical | PROVED | DQ1_S2.lean:172 | std | verbatim |
| S2 | TS6 S2.simple_zero_persists | OPEN | DQ1_S2.lean:432 (Prop) | — | elaborates (the memo's auto-bound s₀ γ₀ made explicit binders). Needs the implicit-function theorem in ℝ×ℝ (from AnalyticAt) with a continuous branch; Mathlib's IFT exists but the adaptation was beyond the budget |
| S2 | TS7 S2.card_divisors_le | PROVED | DQ1_S2.lean:175 | std | verbatim |
| S2 | TS8 S2.leech_tail | PROVED | DQ1_S2.lean:268 | std | verbatim. Proof bounds every finite partial sum (so it does not rest on tsum's junk value; the series is in fact summable) via \|τ n\|n^{−σ} ≤ 2n^{6−σ} (TS7) and the sum–integral comparison |
| S2 | TS9 S2.hecke_multiplier | PROVED | DQ1_S2.lean:213 | std | verbatim |
| S2 | TS10 S2.conductor_one_involution | PROVED | DQ1_S2.lean:230 | std | verbatim; hdet unused (as bb noted) |
| S2 | TS11 S2.universal_factor_monotone | PROVED | DQ1_S2.lean:248 | std | verbatim; ha unused (x = 0 gives the junk factor 1, still monotone) |
| S2 | TS12 S2.heat_multiplier | ILL-TYPED | — (comment, DQ1_S2.lean) | — | `S2.DoubleExpDecay` is never defined (REVIEW_S2: "the predicate is still to be defined"): unknown constant. Once defined, it needs differentiation under the integral (Mathlib has `hasDerivAt_integral_of_dominated_loc_of_deriv_le`) |

### S3 (memo §FINAL F.2 L1–L9 + L10 addition)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| S3 | L1 sqrt5_bracket | PROVED | DQ1_S3.lean:10 | std | verbatim; the emitted body closes as written |
| S3 | L1′ goldenConj_abs_lt_one | PROVED | DQ1_S3.lean:16 | std | verbatim |
| S3 | L2 zphi_one_separated | PROVED | DQ1_S3.lean:22 | std | verbatim; norm form a²+ab−b² ≠ 0 via irrationality of √5 |
| S3 | L3 rough_crystal_bragg | OPEN | DQ1_S3.lean:482 (Prop) | — | elaborates; TRUE on paper. Needs the Ramanujan sum c_q(a) = μ(q) for (a,q) = 1 and the CRT split of (ℤ/P)ˣ; neither is in Mathlib |
| S3 | L4 log_primes_linearIndependent | PROVED | DQ1_S3.lean:222 | std | verbatim; denominators cleared, then the p-adic valuation of ∏p^{z_p} = 1 |
| S3 | L5 kappa_window_mem_Icc | PROVED | DQ1_S3.lean:325 | std | verbatim; via Mathlib's prodPrimeFactors_one_sub_of_squarefree on r = ∏_{p^k ∣ n} p. hk unused (also true for k = 0) |
| S3 | L6 sqrt13_bracket | PROVED | DQ1_S3.lean:62 | std | verbatim; emitted body |
| S3 | L7 salem_quartic_reduction | PROVED | DQ1_S3.lean:68 | std | verbatim; the memo's field_simp; ring closes |
| S3 | L8 sqdiv_weight_mul | PROVED | DQ1_S3.lean:74 | std | verbatim; bijection (d₁,d₂) ↦ d₁d₂, inverse d ↦ (gcd d m, gcd d n) |
| S3 | L9 kronecker_lemma_real | PROVED | DQ1_S3.lean:165 | std | verbatim; Abel summation plus a Toeplitz helper |
| S3 | L10 salem_quartic_irreducible | PROVED | DQ1_S3.lean:425 | std | verbatim; Gauss's lemma (`IsPrimitive.Int.irreducible_iff_irreducible_map_cast`), then no linear factor (integer root check) and no monic quadratic factor (coefficient system over ℤ) |

### S4 (memo §12.3)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| S4 | reflect_dist_lt | PROVED | DQ1_S4.lean:11 | std | verbatim |
| S4 | finite_contraction | PROVED | DQ1_S4.lean:21 | std | verbatim (handles a reflected factor equal to 0) |
| S4 | poisson_term_pos | PROVED | DQ1_S4.lean:39 | std | verbatim |
| S4 | sarnak_vacuous | PROVED | DQ1_S4.lean:46 | std | verbatim; trivially true by design (the name says so) |
| S4 | pick_depth_finite | PROVED | DQ1_S4.lean:55 | std | verbatim |
| S4 | herglotz_nonvanishing | PROVED | DQ1_S4.lean:67 | std | verbatim |
| S4 | partner_cs | PROVED | DQ1_S4.lean:95 | std | verbatim |
| S4 | ep5_isotypic_split | PROVED | DQ1_S4.lean:104 | std | verbatim; ring identity |
| S4 | exists_cutoff | PROVED | DQ1_S4.lean:107 | std | verbatim |
| S4 | extra_term_rank_one | PROVED | DQ1_S4.lean:130 | std | verbatim |
| S4 | arg_mem_of_im_neg | PROVED | DQ1_S4.lean:138 | std | verbatim (the strict, corrected form) |
| S4 | axis_multiplier_conj | PROVED | DQ1_S4.lean:143 | std | verbatim |
| S4 | exists_truncation_height | PROVED | DQ1_S4.lean:156 | std | verbatim |
| S4 | no_truncation_offline | PROVED | DQ1_S4.lean:185 | std | verbatim; elementary only (the docstring's caveat stands) |

### P1 (memo §13.2; REVIEW_P1 §8)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| P1 | T0 g0tail | PROVED | DQ1_P1.lean:17 | std | verbatim (closed numeric fact, intended) |
| P1 | T1 graft_weights_neg_inf_often | PROVED | DQ1_P1.lean:33 | std | **bb's Multiset fix**: a b : Multiset ℂ, sums written `(a.map (· ^ k)).sum`; otherwise verbatim. hreal is unused (not needed) |
| P1 | T2 E1_weight4 | PROVED | DQ1_P1.lean:127 | none | verbatim; kernel `decide` |
| P1 | T3 base_is_zeta | PROVED | DQ1_P1.lean:160 | std | verbatim; uses two primes > q (bb: "needs two primes not dividing q") |
| P1 | T4 pair_sum_swap | PROVED | DQ1_P1.lean:189 | std | verbatim |
| P1 | T5(a) fe_pair_small_root | PROVED | DQ1_P1.lean:203 | std | verbatim |
| P1 | T5(b) poly_no_roots_eq_one | PROVED | DQ1_P1.lean:226 | std | verbatim |
| P1 | T5(c) FE splitting | OPEN | — | — | the memo gives no Lean statement ("left to the lead's choice of encoding"); nothing to build |
| P1 | T6 eta_pos (∑' form, as written) | FALSE (bb) | DQ1_P1.lean:268 | std | kernel witness `eta_pos_tsum_form_false`: for 0<σ<1 the series is not summable, ∑' = 0, so `0 < ∑' …` fails |
| P1 | T6 eta_pos (corrected) | PROVED | DQ1_P1.lean:238 | std | the lead's/bb's partial-sum form: ∃ L, 0 < L ∧ Tendsto (partial sums) (𝓝 L). h1 (σ < 1) unused: positivity holds for all σ > 0 |
| P1 | T7 flip_exponent | PROVED | DQ1_P1.lean:287 | [propext] | verbatim; hypothesis h unused (ring identity) |
| P1 | T8 pi2_le_pi3 | PROVED | DQ1_P1.lean:294 | std | `piq` (:292) defined by the memo's Möbius formula over ℚ; statement verbatim |
| P1 | T8 necklace | PROVED | DQ1_P1.lean:336 | std | verbatim (Möbius inversion) |
| P1 | T9 F3_deletion_count (invUnitsSub, as written) | FALSE (bb); also ILL-TYPED as written | DQ1_P1.lean:366 | std | as written it does not elaborate (`(3 : ℚˣ)` has no OfNat; `coeff ℚ n` is the old API). Witness `F3_deletion_count_invUnitsSub_false` (unit 3 = `Units.mk0 3 _`): at n = 1 the coefficient is −5/9 ≠ 1 |
| P1 | T9 F3_deletion_count (corrected) | PROVED | DQ1_P1.lean:357 | std | bb's `PowerSeries.mk (fun k => (3:ℚ)^k)`, plus the API syntax `PowerSeries.coeff n` (meaning unchanged) |

### P2 (memo §12; REVIEW_P2 R1)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| P2 | L1 perprime_ratio_le | PROVED | DQ1_P2.lean:13 | std | verbatim; the memo's own body closes |
| P2 | emitted perprime_ratio.perprime_ratio | PROVED | DQ1_P2.lean:212 | std | verbatim (hash b1396f88); the normalised form only, not the substituted lemma (bb N3) |
| P2 | L2 fejer_kernel_nonneg | PROVED | DQ1_P2.lean:22 | std | verbatim |
| P2 | L3 pair_kernel_cosine | PROVED | DQ1_P2.lean:56 | std | verbatim; via ∫₀^L(1−x/L)e^{zx} = (e^{zL}−1)/(z²L) − 1/z, and Re(1/z₁+1/z₂) = 0 |
| P2 | L4 cesaro_comb_integral | PROVED | DQ1_P2.lean:95 | std | verbatim (FTC with an explicit antiderivative) |
| P2 | L5 Lemma D | OPEN | — | — | prose only in the memo (no Lean text); nothing to build |
| P2 | L6 slice_margin_pos ×6 (1e13/W100/X1e4, 1e13/W1000/X1e5, 1e13/W100/X1e6, 1e13/W5/X1e7, 1e20/W100/X1e5, 1e13/W1000/X1e7) | NEEDS-MACHINERY | DQ1_P2.lean:122–152 (Props) | — | bb's R1 form: one statement per certificate, numerals only (the free-binder version is FALSE, per bb). Needs a verified digamma enclosure and a kernel replay of the Arb step list over a 10⁴–10⁷-term Λ(n) sum; not feasible without an interval-arithmetic emitter |
| P2 | L7 bspline_weight_tail | PROVED | DQ1_P2.lean:159 | std | verbatim; `integral_mono_of_nonneg` against 96/(πδ³)u^{−4} (no integrability of the left side needed, so no junk value can make it true) |

### P3 (memo §10.3; REVIEW_P3 N3/R4)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| P3 | L1 ulift_dstable | NEEDS-MACHINERY | DQ1_P3.lean:216 (Prop), Astar :213 | — | elaborates with `Astar` instantiated as the memo describes. Needs the maximum principle on the polydisc's distinguished boundary (not in Mathlib) |
| P3 | L1′ thmA'_box_instance | PROVED | DQ1_P3.lean:75 | std | verbatim, **including bb's s > 0 conjunct**. Placeholders instantiated (:22–35): smooth23 = 3-smooth 1 ≤ n ≤ N, q p = ⌊64 log p⌋, qdot = q·α, cmax = max_S qdot, D p = max_S v_p. The first conjunct is true by construction (as bb noted). The second is proved from cmax/64 ≤ log 10⁴, D₂ ≤ 13, D₃ ≤ 8 and 0 ≤ r_p ≤ 1/64 |
| P3 | L2 b1_150_liouville_neg | PROVED | DQ1_P3.lean:54 | std | verbatim; **the real M = 150 target** (the six emitted M150 theorems are vacuous `0 ≤ c` and are not reused) |
| P3 | L3 tail_23_1e4 | PROVED | DQ1_P3.lean:145 | std | verbatim; exact difference 6x+6y of the two Euler factors (x² = 1/2, y² = 1/3), and the smooth sum bounded below through the exponent box with rational brackets |
| P3 | L5 lemmaC'_identity | ILL-TYPED | — | — | does not elaborate: `Flocked`, `χ.eval`, the `•` action on `Primes → ℂˣ` and unqualified `Primes`/`conj` are undefined (schematic statement) |
| P3 | L6 chi_locked_phase | NEEDS-MACHINERY | DQ1_P3.lean:232 (Prop), riemannChi :229 | — | elaborates with riemannChi = 2^s π^{s−1} sin(πs/2) Γ(1−s). Needs complex Stirling for log Γ with an explicit error term |

### P4 (memo §17.1 + §11; REVIEW_P4 §10)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| P4 | p4_t5_affine_inf, p4_t3_ivic_h, p4_t8_alpha_le_1_8, p4_t6_cutnorm_beats_energy, p4_t2_k4_infeasible, p4_t9_dfp_short | PROVED (6 rows) | DQ1_P4.lean:12, 16, 20, 24, 28, 32 | std | verbatim (emitted, telperion_runs.txt). Each is the positivity core in the nonnegative reparametrisation |
| P4 | p4_tc1_no_refutation_below_a_1_10, p4_tc2_msum_no_refutation_below_a_1_12 | PROVED (2 rows) | DQ1_P4.lean:36, 40 | std | verbatim (emitted, telperion_closure.txt) |
| P4 | p4_tc4a_offpart_mvt, p4_tc4b_offpart_target | PROVED (2 rows) | DQ1_P4.lean:44, 48 | std | verbatim (emitted, telperion_tc4.txt) |
| P4 | addEnergy_le_pow_mul | PROVED | DQ1_P4.lean:145 | std | statement and `addEnergy` def (:54) verbatim. E_{k+1} ≤ \|A\|²E_k by the shifted-coincidence bound 2ab ≤ a²+b² |
| P4 | sq_integral_le_measure_mul | PROVED | DQ1_P4.lean:163 | std | verbatim; the AM–GM g ≤ g²/2c + (c/2)1_S, then optimise c (valid even if ∫g were junk) |
| P4 | farey_cutnorm | NEEDS-MACHINERY | DQ1_P4.lean:227 (Prop) | — | bb's corrected ∀ε>0 ∃C>0 ∀W T B α β form (elaborates; `∑ x in` → `∑ x ∈`). Needs a discrete mean-value theorem for Dirichlet polynomials at 1-separated points |

### X1 (memo §10)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| X1 | path_adj_le | PROVED | DQ1_X1.lean:12 | std | verbatim; weighted AM–GM with Perron vector sin(kπ/(m+1)) |
| X1 | high_band_scalar | PROVED | DQ1_X1.lean:172 | std | verbatim; e < 2.7182818286, π < 3.141593, 12-term Taylor bound (margin 0.4%) |
| X1 | head_L115_even_posdef | ILL-TYPED (data missing) / NEEDS-MACHINERY | — (comment) | — | `DQ1.X1.headL115Even` was never emitted: unknown constant. Proving it also needs a kernel LDLᵀ-certificate replay at 64×64 with 60-digit entries (no psd emitter) |
| X1 | shift_pair_le | OPEN | DQ1_X1.lean:270 (Prop) | — | elaborates; TRUE on paper. Needs the orbit decomposition of the shift on L²[−L,L] (Fubini over a fundamental domain, plus path_adj_le per orbit) |
| X1 | schur_shift_bound | OPEN | DQ1_X1.lean:277 (Prop) | — | elaborates; TRUE on paper (weighted Schur test). Same measure-theory plumbing |
| X1 | **high_band_operator** | **FALSE (new)** | DQ1_X1.lean:198 (Prop), :208 (witness) | std | **as written the RHS is (1/2π)∫(‖ĝ‖²Ω − primeForm)** (integral binder scope), which is 0 for primeForm ≠ 0. Witness: ĝ = 1_[0,1], Ω ≡ 1, μ = 0, primeForm = −1. The intended parenthesised reading is PROVED at :251 (`high_band_operator_parenthesized`); not the memo's statement |
| X1 | high_band_scalar_135 | PROVED | DQ1_X1.lean:182 | std | verbatim; tight margin (3.4e-4 in log) |
| X1 | band_inequality | — | — | — | commented out in the memo ("deferred: no explicit formula"); no statement |

### X2 (memo §13.4, with REVIEW_X2_D13 N3)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| X2 | expI_sub_one_abs | PROVED | DQ1_X2.lean:14 | std | verbatim |
| X2 | twoState_pos | PROVED | DQ1_X2.lean:19 | std | verbatim; hb unused |
| X2 | twoBlock_lower | PROVED | DQ1_X2.lean:37 | std | verbatim. hℓ, ha, hb, hX, hY are all unused: the bound is the exact minimum eigenvalue of [[ℓ,−b₀],[−b₀,a]] and holds for all reals (bb already noted b₀ ≥ 0 unneeded). Not vacuous; stronger than stated |
| X2 | planewave_tail | PROVED | DQ1_X2.lean:157 | std | verbatim (§13.4 version, no hL; vacuous for L < 0 as bb noted). Imaginary-argument Taylor remainder by induction plus a fencing theorem |
| X2 | legendre_fourier_bound | OPEN | DQ1_X2.lean:174 (Prop) | — | bb's shiftedLegendre restatement (elaborates). Needs n-fold integration by parts from Rodrigues (Mathlib has `factorial_mul_shiftedLegendre_eq`) plus the Beta integral; beyond the budget |
| X2 | affine_psd_hull | PROVED | DQ1_X2.lean:185 | std | verbatim, under `open scoped ComplexOrder` (needed to elaborate the ℂ order) |
| X2 | local_eventually_const | PROVED | DQ1_X2.lean:223 | std | verbatim; bb's w = p^{k−e} + q/p^e; hq unused |
| X2 | shift_zero_of_two_primes | PROVED | DQ1_X2.lean:286 | std | verbatim |
| X2 | twist_rows_on_imag_axis | PROVED | DQ1_X2.lean:308 | std | verbatim |

### X3 (memo §8, rev 2; REVIEW_X3 + REVIEW_X3_DELTA)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| X3 | dominance_ne_zero | PROVED | DQ1_X3.lean:10 | std | verbatim |
| X3 | inert_factor_one | PROVED | DQ1_X3.lean:17 | std | verbatim |
| X3 | reduced_form_bound | PROVED | DQ1_X3.lean:25 | std | verbatim |
| X3 | window_exactness | PROVED | DQ1_X3.lean:35 | std | verbatim (rev 2) |
| X3 | rs_no_empty_window | PROVED | DQ1_X3.lean:49 | std | verbatim (rev 2, RHS 1 + x); evaluate at x = 1; hα unused |
| X3 | rs_second_coeff | PROVED | DQ1_X3.lean:57 | std | verbatim (rev 2) |
| X3 | no_offline_pairs | PROVED | DQ1_X3.lean:71 | std | verbatim; trivial bookkeeping, and the sign-change step is the hypothesis hS (as the docstring says) |
| X3 | a1_pointwise | PROVED | DQ1_X3.lean:76 | std | verbatim |
| X3 | emitted X3ReducedFormBound.x3reducedformbound | PROVED | DQ1_X3.lean:88 | std | verbatim; positivity core only (bb §8) |

### X4 (memo §8)

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| X4 | x4_t1_iwaniec_deficit_ge_7_24, x4_t2_iwaniec_capped_1_8, x4_t3_dfp_no_e4_k2_gap, x4_t7_dfp_no_e4_k3, x4_t5_local_amplifier_in_bblr_range, x4_t8_coprime_core_deficit_ge_7_34, x4_t9_amp_implies_mu_below_13_84 | PROVED (7 rows) | DQ1_X4.lean:11, 13, 16, 18, 21, 24, 28 | std | verbatim (emitted). Each is the positivity core in the reparametrisation; the endpoint values rest on the script asserts (bb N5) |
| X4 | wb_weight_nonneg | PROVED | DQ1_X4.lean:32 | std | verbatim |
| X4 | wb_root_on_line | PROVED | DQ1_X4.lean:39 | std | verbatim |
| X4 | amp_cap_identity | PROVED | DQ1_X4.lean:65 | std | verbatim; X4's own untested script closes |
| X4 | q2_const_pos | PROVED | DQ1_X4.lean:71 | std | verbatim; hℓ unused |

## 3. Vacuity audit (rule 4)

- **Unused variables in the goal / closed constant goals.**
  - None among the delivered theorems except the intended numeric facts: g0tail, E1_weight4, b1_150_liouville_neg, tail_23_1e4, the two sqrt brackets and the two X1 scalar thresholds. Each carries √, log, π or e content and is not constant-folded.
  - The P3 M150 emissions (closed `0 ≤ c`) were **not** reused; L2 is the real target.
- **Unused hypotheses** (Lean linter):
  - P1 T1 hreal, T6 h1 (σ < 1), T7 h;
  - S2 TS1 hx, TS10 hdet, TS11 ha;
  - S3 L5 hk;
  - X2 twoState_pos hb, twoBlock_lower hℓ ha hb hX hY, local_eventually_const hq;
  - X3 rs_no_empty_window hα;
  - X4 q2_const_pos hℓ.

  In each case the theorem is simply stronger than stated. None of them makes a goal trivial.
- **Hypotheses never satisfiable?** None found.
  - TS3's χ₅.IsPrimitive is discharged.
  - S1's hE and hfam are satisfied by E = exp.
  - P1's hDir is Dirichlet's theorem.
- **Junk values.**
  - Gamma at its poles: TS3 uses only the completed objects and holds at every s.
  - tsum of a non-summable series:
    - TS8 bounds every partial sum, so it does not lean on the junk 0;
    - TS4's sums are summable and its `deriv` is computed from a proved HasDerivAt;
    - P1 T6's ∑' form is FALSE precisely because of this junk value (witnessed).
  - Division by zero: P2 L2's v ≠ 0 is not even needed (0/0 = 0, as bb said).
  - Integral of a non-integrable function: this is exactly how X1 `high_band_operator` fails; P2 L7 and P4 A1(b) are proved by `integral_mono_of_nonneg`, which does not need the left side to be integrable.
- **Universal quantifier over a range that does not hold.** P2 L6's free-binder version is FALSE, per bb; it is restated per certificate and is NEEDS-MACHINERY.

## 4. Files

Everything is in dq1/LEAN/: DQ1_S1 … DQ1_X4.lean (md5s in §1), DQ1_P5.lean (see the P5 addendum) and REPORT.md, saved by the lead from these parts. The md5 of REPORT.md is computed when it is saved, since a file cannot carry its own md5. The work copies, the per-file build logs (final_*.log) and faith.py are in the builder's session scratch directory dqlean/.

**Inputs read (md5).**
- Memos: S1 117d576a, S2 7802741e, S3 f60377f1, S4 bed7b9c5, P1 c3fb1a42, P2 b6f9cfc7, P3 bc247d4c, P4 93035d9e, X1 445bcfff, X2 194b3384, X3 c75f2257, X4 c9cfae36, P5 92cb55ec.
- Reviews: REVIEW_S1 79c36755, REVIEW_S2 ac702e36, REVIEW_S2_DELTA 1fc3308e, REVIEW_P1 6d519383, REVIEW_P2 af9bf132, REVIEW_P3 d24f063a, REVIEW_P4 1444e925, REVIEW_X2_D13 1ea31cf4, REVIEW_X3 f9572d44, REVIEW_X3_DELTA 32773aa8, REVIEW_P5_FINAL 9ae4f16c.

conjecture1_proved = False.

## Addendum: P5 (verbatim from dq1_LEAN)

## P5 (memo §A.13.4, memo.md 92cb55ec; REVIEW_P5_FINAL 9ae4f16c notes 1–3)

**Build.** DQ1_P5.lean: md5 01a24ec68592020eb4c33192cfb91b9d, 346 lines, exit 0, 0 errors, 18 s.
- 1 linter warning: the auto-included section variable [NeZero m] is unused in C2bound_lt_9_32. It is harmless and comes from the memo's own `variable` line.
- 5 `#print axioms` lines, all std.
- No sorry and no axiom. The §A.13.4 shared definitions (parity, IsRealChar, xi, H, S, Lc, L0, tmin, bC2, kC2, TC2, C2bound, InDomain) are verbatim. The block is identical in memo_pre_final2 (1994d136); only two table caveats differ.

| memo | name | status | file:line | axioms | faithfulness |
|---|---|---|---|---|---|
| P5 | C2bound_lt_9_32 | PROVED | DQ1_P5.lean:145 | std | verbatim. **Analytic, no Arb input, no ARB-CERTIFIED hypothesis** (bb note 2). It does not use T's monotonicity on [L₀, 4e4]. Instead it shows T(L) ≤ 1e-4 + f(k) with f(k) = log(1+k/2)/k (N ≤ 2+k, D ≥ 2), proves f antitone on (0,∞) (tangent bound for log plus log y ≥ 1 − 1/y), and uses L ≥ L₀ ≥ 17.25 (exp/π bounds), k ≥ 3.925 and b ≤ 1/17.25². That gives C2bound ≤ 1e-4 + 1.0862/3.925 + 1/(2·17.25²) = 0.27852 < 9/32 for every m ≥ 1e8. This is cruder than Arb's 0.27643, but it suffices |
| P5 | STL_applies | PROVED | DQ1_P5.lean:190 | std | verbatim. For L > 4e4: tmin = 4/L and k ≥ 17884, so T ≤ 1e-4 + 9.15/17884 = 6.1163e-4 ≤ 6.125e-4 (bb note 2, via the log(1+k/2)/k bound). Also t ≥ 4/L ⇒ (1+√5)/2 + tL/4 ≥ 2.618. The hypothesis L₀ ≤ L is not used |
| P5 | H_conj | PROVED | DQ1_P5.lean:233 | std | new, for bb note 3: H_t(−z̄) = conj H_t(z). Proved from Gamma_conj, cpow_conj (positive base) and integral_conj, plus the **explicit hypothesis** hLconj : ∀ s, L(s̄,χ) = conj L(s,χ). That reflection is true for real χ but is not in Mathlib (provable via the identity theorem; a follow-up) |
| P5 | S_neg | PROVED | DQ1_P5.lean:262 | std | new: S(−x,p,t) = S(x,p,t) under hLconj (deriv_conj_conj + deriv_comp_neg; valid even where H is not differentiable) |
| P5 | TL_floor_C2_of_nonneg | PROVED | DQ1_P5.lean:292 | std | new: the floor for x ≥ 0 implies it for all real x, under hLconj (bb note 3) |
| P5 | C2_large_conductor | CITED-INPUT | :308 (Prop) | — | verbatim, with the section variables made explicit binders. Rests on FGMPS Thm 2.6 / 4.3 / Prop 4.18, Planat Thm 2.1 / Prop 2.3, H-B Thm 9, P2′ and the TL floor |
| P5 | TL_floor_C2 | NEEDS-MACHINERY | :314 (Prop) | — | verbatim. Arb certificates G1 + LX + STL; negative x reduces to x ≥ 0 via TL_floor_C2_of_nonneg |
| P5 | P2'_uniform | CITED-INPUT | :319 (Prop) | — | verbatim. FGMPS Thm 4.3 / Prop 4.18 plus Arb p2z constants |
| P5 | LX | NEEDS-MACHINERY | :327 (Prop) | — | verbatim. Arb cover (lx_cover, worst −0.7689) |
| P5 | STL | CITED-INPUT | :334 (Prop) | — | **with bb's added hL : 40000 < Lc m** (note 1). Special-function bounds plus Arb constants |

P5 counts: PROVED 5, CITED-INPUT 3, NEEDS-MACHINERY 2. Combined totals over 13 memos: PROVED 116, FALSE 3, ILL-TYPED 3, NEEDS-MACHINERY 11, CITED-INPUT 3, OPEN 7; 143 rows.

**Junk-value audit for P5.**
- **The integral H** is a Bochner integral whose integrability is NOT proved in Lean. If the integrand were non-integrable, Lean's H would be 0 and S would be 0. Mathematically the Gaussian e^{−v²} beats the growth of ξ along the horizontal line (≈ exp(O(|σ| log|σ|))), so H is well-defined. Every cited statement (TL_floor, LX, STL, P2′, C2) is faithful only given this. They also need H to be complex-differentiable in z; otherwise `deriv` would be junk 0.
- **Gamma poles.** (s+a)/2 ∈ −ℕ meets the integration line only when Re z = 0, and then at countably many v. That is a null set, so it does not affect H; there Lean's xi = 0 while the true ξ ≠ 0.
- **t ≤ 0.** √t = 0 makes H reduce to ξ((1+iz)/2), the correct t = 0 value; for t < 0 it is junk. Every statement uses t > 0: C2bound > 0, tmin > 0, and STL has 0 < t.
- **The proved items** (C2bound_lt_9_32, STL_applies) involve only real logs, √5, min and division, with every denominator shown positive. They do not touch H.

## Totals including P5 (lead)
PROVED 116 (111 + 5), FALSE 3, ILL-TYPED 3, NEEDS-MACHINERY 11 (9 + 2), CITED-INPUT 3, OPEN 7; 143 rows. Lead independently
rebuilt all 13 files in the pinned env: exit 0, 0 errors, all axioms standard, no sorry/admit/axiom/native_decide.

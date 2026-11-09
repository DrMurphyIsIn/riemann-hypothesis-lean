# EHC-1 SCOPE v4: the version 2 statements and routes, with a label on every step

ehc1-o, 2026-10-24, for bb's V8. This replaces SCOPE v3, which still described version 1. SCOPE v3 is kept unchanged as
SCOPE_pre_v4.md (`62306a4f`). Its v1 material is superseded as listed in §6. Not RH work; conjecture1_proved = False.
Nothing leaves the team without the user's word.

**Attribution.**
- The 7/8 zero-free region is OpenAI's theorem (openai/math), replayed here and used only at real points.
- The lower-bound route descends from LemmaLab's class-sum extension in Tao's thread (comment 698478). The d^{3/8}
  bound is LemmaLab's (comment 698484, prior and primary). The lead's Theorem A (GEN-H) is an independent derivation.
- The per-class minimum route is BEST.md's (ehc1-best-o).
- The class number formula track is cnf-o's; the Pólya–Vinogradov track is pv-o's.

**Labels.**
- **PROVED**: already kernel-checked in the vendored CN-1/HCN tree (tenth-discriminant v1.2.0, vendored byte for byte;
  vendor_md5s.txt `0dc30f3e`), cited by file:line in the vendored copy. CITED-READ: read in this session.
- **NEW**: a BoundariesOfClass declaration, cited by file:line. Every NEW step below is built, with 0 `sorry`. "In dOf
  form" means stated with CN-1's `dOf m`; the bridge to `|discr K|` is not yet built (bb N2).
- **CITED**: Mathlib d13f23b, by name.
- **COMPUTED**: mpmath or PARI/GP; never load-bearing in Lean.

## 1. The statements

BoundariesOfClassChallenges/BoundaryV2.lean, statements v2 rev 3 (28 theorems; the md5 is pinned in KT item 0). Rev 3
differs from rev 2 (`9ceeb7b5`) in S4 (`∃` → `∃!`, renamed `existsUnique_LFunction_factorisation`) and in docstrings
only.

| group | statements | route |
|---|---|---|
| (L′), (P′) | `classNumber_lower`, `classNumber_ge_rpow` | §2 |
| (B′), (B*) | `abs_discr_le_of_classNumber_le`, `abs_discr_le_of_classNumber_le'` | §2, then algebra |
| (T) | ten thresholds `abs_discr_lt_of_classNumber_le_*` and three points `classNumber_ge_of_*_le` | §2 |
| S1–S5 | `norm_LFunction_one_le`, `LFunction_one_eq_general`, `LFunction_one_eq`, `existsUnique_LFunction_factorisation`, `classNumber_le_sharp` (U′) | §3 |
| P1–P6 | `norm_sum_le_of_isPrimitive`, `norm_LFunction_one_le_of_isPrimitive`, `norm_LFunction_one_le_loglog`, `classNumber_le_half_log`, `classNumber_le_loglog`, `isPrimitive_of_factorisation` | §4 |

Version 1 (Boundary.lean, `714363e8`) is archived as lean/v1/Boundary.lean, outside every Lean library, in namespace
`BoundariesOfClassV1`.

## 2. The lower-bound route: (L′), (P′), (B′), (B*) and (T)

Every class sum is taken at a real σ ∈ [7/8, 1). Every non-principal class is charged the exact minimum over its
leading coefficient of its Chowla–Selberg main term; the principal class has a = 1; the remainder is the exact
K_{1/2} kernel bound (R2).

**2.1 Inputs (PROVED, vendored).**
- Class partition with Hermite representatives, principal class a = 1, a ≤ (2/3)√d:
  `HCN.Epstein.exists_classReps` (HCN/Statements/ClassPartition.lean:523).
- General Chowla–Selberg: `HCN.CS.CS_main_general` (HCN/Statements/GeneralCS.lean:164).
- The per-term kernel bound and summability: `HCN.CSAux.norm_T_le` (HCN/CS/Remainder.lean:64),
  `HCN.CSAux.summable_norm_T` (:104). **Not used:** `HCN.CSAux.norm_tsum_T_le`, which v1 used and which is absent from
  every v2 closure (KT 1b).
- Continuation to real σ: `CN1.CS.eq_at_ofReal_of_differentiableOn_sdiff` (CN1/ChowlaSelberg/Continuation.lean:132).
- Positivity from OpenAI's theorem at real points: `CN1.LFunction_ofReal_re_pos_of_seven_eighths_lt`
  (CN1/Assembly/Positivity.lean:152), the single edge into the third-party set T.
- ζ_K = ζ · L: `CN1.Epstein.dedekindZeta_eq_riemannZeta_mul_LFunction` (CN1/Epstein/Factorization.lean:86).
- Brackets at 7/8: `CN1.Numerics.riemannZeta_seven_quarters` (ZetaValues.lean:130), `riemannZeta_three_quarters`
  (:108), `CN1.Numerics.Gamma_ratio_enclosure` (GammaRatio.lean:167), `HCN.Numerics.pi_rpow_78_le`
  (HCN/Numerics/Threshold.lean:85), `HCN.Numerics.exp_neg_three_pi_div_four_le` (:123), `HCN.Numerics.rpow_le_of_pow_le`
  (:61); Bohr–Mollerup pieces `CN1.Numerics.Gamma_add_ge` (GammaBounds.lean:57), `Gamma_add_nat_eq` (:29);
  Euler–Maclaurin `CN1.Numerics.riemannZeta_ofReal_eulerMaclaurin` (ZetaReal.lean:304).

**2.2 NEW: the per-class floor and the R2 remainder.**
- The Bernoulli floor g(a) = a^{-σ}Z − K a^{-δ} ≥ −(1 − δ/σ)K u*, u* = (δK/(σZ))^{δ/(1−2δ)}: `floor_le`
  (Analytic/Floor.lean:26); κ and its monotonicity `kappa_nonneg` (:89), `rpow_neg_mul_kappa_mono` (:95).
- The exact K_{1/2} kernel bound, ∫ t^{ν−1} e^{−(At+B/t)} ≤ (√(B/A))^{ν−1/2} √(π/A) e^{−2√(AB)}:
  `integral_exp_neg_sq_sub_div` (CS/BesselHalf.lean:95), `integral_rpow_neg_half_exp` (:165), `kernF_symm` (:217),
  `integral_rpow_kernF_symm` (:225), `integral_rpow_kernF_le` (:280). bb re-derived it (REVIEW_EHC1_V2 §3): NEW
  mathematics, not a vendored lemma.
- The remainder with R2: `norm_I_ofReal_le_half` (CS/RemainderHalf.lean:31), `norm_T_le_half` (:56),
  `norm_tsum_T_le_half` (:119), `norm_Eg_ofReal_le_half` (:137), `norm_Eg_ofReal_le_half_max` (:179, uniformly up to
  a_max = (2/3)√d, κ at 3π/2).
- The class sum: `LFunction_ofReal_re_nonneg` (Assembly/FloorSum.lean:111), `classSum_core` (:222),
  `re_class_ge_floor_half` (:280), `re_class_ge_principal_half` (:308), `classSum_floor_half` (:325, σ ∈ [7/8, 1)).

**2.3 NEW: σ = 7/8 and the thresholds (T).**
- Γ(7/8) ≥ 1.0861 by Bohr–Mollerup at n = 16: `gamma_seven_eighths_ge` (Numerics/SevenEighths.lean:33);
  κ(3π/2) ≤ (4767/50000)²/(1 − (4767/50000)²)²: `kappa_three_pi_div_two_le` (:81).
- The threshold engine: `lt_classNumber_of_bounds_real` (:101), `lt_classNumber_of_bounds` (:228).
- Fourteen instances, `lt_classNumber_of_le_dOf_*` (Numerics/Thresholds.lean; data from numerics/gen_T_instances.py, the
  N1 drop-in `d0b9b311`). The ten challenge thresholds, N = 20 (solution side only) and the three points. In dOf form.

**2.4 NEW: (L′).**
- Part A, log d ∈ [8, 16], σ = 7/8: eighteen intervals, `third_sqrt_div_log_le_A` (Numerics/LprimeA.lean:330), with
  `exp_nat_add_div_ge` (:22) and `exp_one_div_64_le` (:32). σ = 7/8 is optimal there; bb's scan finds it optimal up to
  L = 18 (R1).
- Part B, log d ≥ 16, σ = 1 − 2/log d (so d^{2/log d} = e² exactly, `rpow_div_log`, Assembly/Common.lean:37):
  `third_sqrt_div_log_le_B` (Numerics/LprimeB.lean:144), with `one_add_half_div_le_riemannZeta` (:29; Euler–Maclaurin,
  M = 1), `sub_one_le_Gamma` (:48; convexity of Γ), `one_le_Gamma_of_le_one` (:74), the tan-form Γ bracket
  `Gamma_ratio_le_tan` (Analytic/GammaNearOne.lean:224) and `sin_div_mul_cos_le` (:245), `coeffR_one_le_minus_tan`
  (CS/RealSigma.lean:225), `riemannZeta_ofReal_bracket` (Analytic/ZetaNearOne.lean:27), `riemannZeta_ofReal_re_neg` (:36),
  and the rational inequality `lprimeB_numeric` (Numerics/LprimeBNum.lean:65; `TB_le` :34, `kapB_le` :32). Uniform in
  log d, never a finite scan (STOP (ii)). bb: the Lean constant is ≥ 0.36385 > 1/3.
- Gluing: `classNumber_ge_third` (Assembly/Version2.lean:29), with `eight_lt_log` (Assembly/Common.lean:23). In dOf form.
- On "the optimal δ": δ = 2/L (σ = 1 − 2/L) is optimal only asymptotically; for the floor route σ = 7/8 is best up to
  L ≈ 18 (bb R1). The route uses 7/8 on [8, 16] and 1 − 2/L beyond, and both pieces close.

**2.5 NEW: (P′).** `rpow_le_classNumber` (Numerics/PowerBound.lean:153): a head of five integer thresholds (N = 1 to 5,
exact at 3166, 7998, 15438, 25709 and 39001), and the tail `rpow_lt_classNumber_tail` (:39) for d ≥ 39001, the engine at
X = d with data in w = d^{1/16}. The tail margin Lean checks is 0.307 (numerics/margin_table.out). In dOf form.

**2.6 NEW: (B′) and (B*).** `dOf_le_cutoff_v2` (Assembly/Version2.lean:39), with `exp_le_of_exp_le_mul`
(Assembly/Cutoff.lean:30): the inversion of (L′) with A = 6h. `dOf_le_cutoff_star` (:71): the inversion of (P′), and the
min with (B′). Algebra only. In dOf form.

**2.7 Not yet built.** The bridge from `dOf m` to `|discr K|` and the solution main module, on hold until KT v2 is in
force.

## 3. The class number formula route: S1–S5, including (U′) — adopted from cnf-o by md5

The labelled route is cnf-o's, adopted by md5:
- cnf/CNF_SCOPE.md (`f08efe6207edfb6757952c734652a21a`) §3, "The route";
- cnf/CNF_FACTS.md (`a59e56209653636a7d1303ea7c18d675`; §2 identical to `61080dc0`) §2, "The argument, with its Lean names": the PROVED / CITED /
  NEW label of every step;
- the seven modules BoundariesOfClass/ClassNumberFormula/{Invariants, CharSum, LOne, LOneEven, Residue, Main, MainEven},
  copied verbatim into the main tree (merge_cnf_pv_md5s.txt `802d48da`).

In short: (CNF) from Mathlib's residue formula `NumberField.tendsto_sub_one_mul_dedekindZeta_nhdsGT` (CITED) and CN-1's
factorisation (PROVED); r₁ = 0, r₂ = 1 and regulator 1 are NEW (Invariants.lean); (L1) by partial summation (NEW,
CharSum.lean, LOne.lean); (U′) combines the two (NEW, Main.lean:147). No zero-free region, no class sums, no
Chowla–Selberg.

S4 in rev 3 is `∃!`. Its solution adds one step to cnf-o's existence: uniqueness from `ζ(s) ≠ 0` on Re s > 1 (CITED,
`riemannZeta_ne_zero_of_one_lt_re`) and L-series uniqueness, pv-o's `Primitivity.eq_of_LFunction_eq`
(Primitivity/Field.lean:29, NEW). Feasibility probe: probe/S4Unique.lean. Where that step lives (cnf-o's Main.lean or the
solution main module) is the lead's decision; it changes S4's module set in KT 3(h)(b).

If either file changes, this section is re-pinned to the new md5.

## 4. The Pólya–Vinogradov route: P1–P6 — adopted from pv-o by md5

The labelled route is pv-o's, adopted by md5: pv/PV_FACTS.md (`7780c7c34abd6b85fad31d4d004f3ad7; §2 identical to `552a8169`, pre-edit copy pv/PV_FACTS_pre_lead_relabel.md`) §2, "The argument, with
its Lean names", and the eight modules BoundariesOfClass/PolyaVinogradov/{GaussSum, Geometric, Main, HalfLog,
ClassNumber} and Primitivity/{Criterion, Kronecker, Field}, copied verbatim (merge_cnf_pv_md5s.txt `802d48da`).

In short: Gauss sums and the DFT from Mathlib (CITED: Stoll's Gauss sums; Loeffler's DFT on ZMod N and the primitive
Fourier formula); geometric sums ≤ 1/sin(πv/q) and the harmonic bound (NEW); the half-log split (NEW, reusing cnf-o's
CharSum and LOne); P4/P5 by the class number formula and `kroneckerChar_isPrimitive` (NEW); P6 by L-series uniqueness and
the primitivity criterion (NEW). No zero-free region, no HCN.

If PV_FACTS changes, this section is re-pinned to the new md5.

## 5. Which manifest STOP (iii) uses

- **Lower-bound statements:** KT 1b (must-contain sets, now the R2 route) and §2 of this file.
- **S1–S5:** KT 1b(i), the CNF manifest (from KT_CNF), with CNF_FACTS §2 (`a59e5620`, §2 identical to `61080dc0`) as the label source. Re-pinned by the lead (bb V8-r): CNF_FACTS.md is now `a59e56209653636a7d1303ea7c18d675`; the only changes from `61080dc0` are two appended lead notes after §2 (pre-edit copies CNF_FACTS_pre_lead_note.md = `61080dc0` and CNF_FACTS_pre_lead_note2.md = `e51746b8`) (cnf/CNF_FACTS_pre_lead_note.md reconstructs `61080dc0` exactly), so §2 is unchanged.
- **P1–P6:** KT 1b(ii), the PV manifest (from KT_PV), with PV_FACTS §2 (`7780c7c3`; §2 identical to `7780c7c3`, §2 identical to `552a8169`) as the label source.
A NEW lemma not in these is a route deviation under STOP (iii).

## 6. Superseded v1 material (in SCOPE_pre_v4.md)

- §1's statements (c1 = 9/50, c2 = 6/5, A = 100h/9; the old path lean/EHCChallenges/Boundary.lean): superseded by §1.
- §2.4's "HCN.CSAux.norm_tsum_T_le PROVED and reused": superseded. v2 uses the R2 remainder of §2.2.
- §3 (the v1 class-sum upper bound (U)): superseded. (U′) is cnf-o's route, §3 here.
- **§5's recommendation against route 3 (the residue formula): superseded and reversed.** Route 3 is exactly (U′)'s
  route, built by cnf-o.
- The numerics corrections already made in SCOPE v3 (the Γ-ratio wording, 0.18374 vs 0.18355, 0.19145, the 2^40 values,
  the cumulative D(h) slack) stay valid for v1 and are kept there.

## 7. Pointers

- Statements and compile log: lean/BoundariesOfClassChallenges/BoundaryV2.lean, BoundaryV2_compile.log (with command
  and exit code).
- Kill test: KT_EHC1_v2.md; review: REVIEW_EHC1_V2.md (`4277a330`).
- Ledger: LEAN_FACTS.md. Numerics: numerics/margin_table.out, calib_v2.out, v2_rational.out, pprime_plan.out, gen_K1.out.
- CNF and PV: cnf/CNF_SCOPE.md, cnf/CNF_FACTS.md, pv/PV_FACTS.md (md5s in §3 and §4).

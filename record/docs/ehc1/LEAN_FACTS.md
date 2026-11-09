# EHC-1 LEAN_FACTS: the running ledger for the paper

Kept by ehc1-o. This file says what is in Lean, where it is, how long it is, and what part it plays in the argument. A
separate agent will draft the paper from it. Every statement below has been built in ehc1/lean (Lean
v4.34.1, Mathlib d13f23b, the openai/math 7/8 environment).

"Built" means it compiled, with no `sorry`. `#print axioms` gives [propext, Classical.choice, Quot.sound] for the five
headline theorems (probe/Axioms2a.out). That is supporting evidence only. The closure audit, Comparator under both
kernels, and bb's replay are still to come (KT-EHC1 items 5 and 6, in Phase 2b).

Not RH work. conjecture1_proved = False.

Last updated 2026-10-23, at the end of Phase 2a.

## Update, 2026-10-23 evening: rename, re-vendor, public-facing docstrings

- **Namespace and library rename.** `EHC` is now `BoundariesOfClass` and `EHCChallenges` is now
  `BoundariesOfClassChallenges`. A third library, `BoundariesOfClassNegControls`, is declared but still empty.
  Declaration names change only in their namespace, for example `BoundariesOfClass.Assembly.classNumber_ge`.
- **Re-vendor.** CN1/, HCN/ and HCNChallenges/ are now byte-identical to tenth-discriminant v1.2.0
  `hcn/formalization/`: 76 files, with git blob ids matching the tag (vendor_md5s.txt). The internal-only libraries
  CN1Challenges and HCNNegControls were removed from the project; copies are kept in ehc1/vendor_removed/.
  Line numbers of vendored lemmas are now those of v1.2.0. For example, `exists_classReps` is at
  ClassPartition.lean:523, and its a = 1 conjunct is at :527.
- **No interface structures.** `Assembly.Common` no longer defines `eFacts` and no longer imports
  HCN.Assembly.LowerBound. Lower and Upper use the unconditional `HCN.Epstein.exists_classReps`,
  `IsHermite.one_le_formA` and `IsHermite.formA_le_absNorm` directly (bb K4).
- **Docstrings.** They are scrubbed for the public repository: no internal names, paths or round labels.
- **Build.** Full rebuild after the re-vendor: build_boc.sh, 167 s wall. The challenge library is 8,925 jobs, exit 0,
  with exactly three `sorry` warnings (Boundary_compile_714363e8.out). The solution library is 11,914 jobs, exit 0.
  `#print axioms` on the five headline theorems still gives the standard three (probe/Axioms2a_boc.out).
- **Size.** BoundariesOfClass is now 1,307 lines. Line ranges in the tables below are from before the rename. They
  shift by a few lines and will be regenerated at the freeze.
- **The challenge file is now `714363e80f5b267ddf6615f05760c14f`.** Only its module docstring and its two namespace
  lines differ from bb's reviewed `dda1fa56`. Putting `EHC` back in the namespace lines of the pre-docstring-edit copy
  reproduces dda1fa56 exactly.

## Status in one paragraph

All three results, (L), (U) and (B), are built **in CN-1's `dOf m` vocabulary** (d = `dOf m`, with m ∉ {1, 3} as
hypotheses):
- `BoundariesOfClass.Assembly.classNumber_ge`: (9/50) √d / log d ≤ h, for d ≥ 2981.
- `BoundariesOfClass.Assembly.classNumber_le`: h ≤ (6/5) √d log d, for d ≥ 2981.
- `BoundariesOfClass.Assembly.dOf_le_cutoff`: h(K) ≤ h implies d ≤ max(2981, (A(log A + log(2 log A)))²), with A = (100/9)h.

Two steps are left for Phase 2b, which waits for bb's verdict on the statements. First, a thin bridge to
BoundariesOfClassChallenges/Boundary.lean: replace `dOf m` with |discr K| using CN-1's `discr_eq`, and derive m ∉ {1, 3} from
d ≥ 2981. Second, Comparator, the closure audit and the controls.

## Build record (current; 2026-10-23 evening)

- **Project.** ehc1/lean. The vendored `CN1/`, `HCN/` and `HCNChallenges/` (76 .lean files) are
  **byte-identical to tenth-discriminant tag v1.2.0** (commit 7486b7ae), path `hcn/formalization/`. vendor_md5s.txt
  records the md5, the local git blob and the tag's git blob per file: 76 files, 0 mismatches. The files were
  extracted with `git archive`, and [local path] was not modified.
  - This supersedes the earlier copy from the internal tree hcn/lean (copy_md5s.txt), which differed from
    the release in comments and docstrings.
- **Lakefile.** The libraries are `BoundariesOfClassChallenges`, `CN1`, `HCNChallenges`, `HCN`, `BoundariesOfClass`
  (the default target) and `BoundariesOfClassNegControls` (declared, still empty). The OAI dependency is a local path
  with a shared packagesDir, so no package is fetched.
  - Release checklist (Phase 2b): a fresh-clone build of the public layout `formalization/`, with the published-style
    lakefile (OAI git dependency + `scripts/apply_oai_patches.sh`, as in v1.2.0), then Comparator and the controls on
    that build.
- **Full rebuild after the re-vendor** (build_boc.sh; df checked first, 64 GB free; 167 s wall in total):
  - `BoundariesOfClassChallenges`: 8,925 jobs, exit 0, exactly three `sorry` warnings (Boundary_compile_714363e8.out,
    md5 712022ae49e85824e1a34c1bfaf1a4ec);
  - `BoundariesOfClass`: 11,914 jobs, exit 0 (build_boc.log md5 bc3c84d7c483869d2c48b33217a584ae).
  - The vendored modules recompiled because their docstrings changed. The BoundariesOfClass modules needed no proof
    changes. The only edits were the rename, the docstrings, and the K4 refactor (no `EFacts`).
- **Earlier timing.** A clean rebuild of the then-`EHC` library alone took 59 s wall over 11,915 jobs, with the
  per-module times below. That was before the rename, against the internal-tree copy.

| module | time |
|---|---|
| Analytic.ZetaNearOne | 23 s |
| Assembly.Common | 23 s |
| Numerics.Uniform | 23 s |
| Analytic.GammaNearOne | 24 s |
| CS.RealSigma | 5.4 s |
| Assembly.PerClass | 6.2 s |
| Assembly.Lower | 9.8 s |
| Assembly.Upper | 10 s |
| Assembly.Cutoff | 5.0 s |

  The first four ran in parallel, and most of their 23–24 s is loading the imports.
- **Size and hygiene.** No `sorry`, no `native_decide`, no new axiom. `#print axioms` gives the standard three for
  the five headline theorems (probe/Axioms2a_boc.out). That is supporting evidence only.

| file | lines | md5 |
|---|---|---|
| BoundariesOfClass/Numerics/Uniform.lean | 156 | 4525791e7e59618a2e2660086874deba |
| BoundariesOfClass/Analytic/GammaNearOne.lean | 183 | 722822a3443ea7fe76f2954c75211e41 |
| BoundariesOfClass/Analytic/ZetaNearOne.lean | 90 | 861552246bd7bc832fbd87144e7c2f40 |
| BoundariesOfClass/CS/RealSigma.lean | 224 | e15c0eb9585e25ad199ae001e9247362 |
| BoundariesOfClass/Assembly/PerClass.lean | 108 | 01ec611affc23044c79e6cc1a46016a6 |
| BoundariesOfClass/Assembly/Common.lean | 35 | 4a7dbf7209127f1b2242baf350f36eb2 |
| BoundariesOfClass/Assembly/Lower.lean | 206 | 7c8e5390869c7713cbda3c55fb43dd0f |
| BoundariesOfClass/Assembly/Upper.lean | 216 | fdeec41c7431a918a0143553e2d79ff6 |
| BoundariesOfClass/Assembly/Cutoff.lean | 89 | 1ea933cfb388dc59f6111eef647c9efa |
| BoundariesOfClassChallenges/Boundary.lean | 67 | 714363e80f5b267ddf6615f05760c14f |

## The argument, step by step, with its Lean names

Line ranges are approximate. Each runs from the declaration to the start of the next one, so it includes the next
declaration's docstring.

### Step 0. Inputs reused from HCN and CN-1 (already kernel-checked; tenth-discriminant v1.2.0 tree)

- `HCN.Epstein.exists_classReps` (HCN/Statements/ClassPartition.lean:525). Over the class group,
  ζ_K = Σ_Cl ½ Z_{Q_Cl} on Re s > 1. Each class has a Hermite representative with 1 ≤ a ≤ (2/3)√d, and the
  principal class has (1, 0, 1).
- `HCN.CS.CS_main_general` and `differentiableOn_mainTermg_add_Eg` (HCN/Statements/GeneralCS.lean:166, :221). These
  give Chowla–Selberg for a general positive form, and its holomorphy on {Re s > 1/2} \ {1}.
- `HCN.CSAux.norm_tsum_T_le` (HCN/CS/Remainder.lean:119). The sharp remainder kernel bound, for every Re s > 1/2.
- `CN1.Epstein.dedekindZeta_eq_riemannZeta_mul_LFunction` (CN1/Epstein/Factorization.lean:88). ζ_K = ζ · L(·, χ_{-d}).
- `CN1.CS.eq_at_ofReal_of_differentiableOn_sdiff` (CN1/ChowlaSelberg/Continuation.lean:132). The identity theorem at
  any real x < 1.
- `CN1.LFunction_ofReal_re_pos_of_seven_eighths_lt_of_isQuadratic` (CN1/Assembly/Positivity.lean:187). L(σ, χ) > 0
  for real σ > 7/8. **This is the only place OpenAI's 7/8 theorem enters, at a real point.**
- `CN1.Numerics.riemannZeta_ofReal_eulerMaclaurin` (CN1/Numerics/ZetaReal.lean:304). Euler–Maclaurin for ζ at real
  σ > 0, with an explicit remainder.
- `HCN.Numerics.exp_neg_three_pi_div_four_le` (HCN/Numerics/Threshold.lean:122). e^{-3π/4} ≤ 4767/50000.

### Step 1. ζ and L near 1 (BoundariesOfClass/Analytic/ZetaNearOne.lean)

| declaration | lines | statement | role |
|---|---|---|---|
| `riemannZeta_ofReal_bracket` | 27–35 | σ > 0, σ ≠ 1 ⟹ ζ(σ) real and 1/(σ-1) + 1/2 ≤ ζ(σ) ≤ 1/(σ-1) + 1/2 + σ(σ+2)/8 | every ζ value near 1, both routes |
| `riemannZeta_ofReal_re_neg` | 36–43 | 0 < σ < 1 ⟹ ζ(σ) < 0 | sign of ζ(σ) and of ζ(2σ-1) in (L) |
| `thirteen_eighths_le_riemannZeta` | 44–63 | 1 < x ≤ 2 ⟹ ζ(x) ≥ 13/8 (Euler–Maclaurin, M = 1) | the principal class's ζ(2σ) in (L) |
| `norm_LFunction_le_riemannZeta` | 64–90 | real σ > 1, any Dirichlet χ ⟹ ‖L(σ, χ)‖ ≤ ζ(σ) | ζ_K ≤ ζ² in (U); Mathlib has no such lemma |

Of these, the paper must state exactly the **Euler–Maclaurin bracket with M = 0 and its explicit remainder**,
because every constant downstream comes from it.

### Step 2. The Γ-ratio near 1 (BoundariesOfClass/Analytic/GammaNearOne.lean)

| declaration | lines | statement | role |
|---|---|---|---|
| `Gamma_sq_le_Gamma_two_mul_add_one` | 29–42 | Γ(1+δ)² ≤ Γ(1+2δ) (log-convexity) | used in both brackets |
| `Gamma_one_sub_two_mul_cos_le` | 43–81 | 0 < δ < 1/2 ⟹ Γ(1-2δ) cos(πδ) ≤ Γ(1-δ)² (reflection, sin x ≤ x, log-convexity) | key new inequality |
| `Gamma_ratio_le` | 86–103 | Γ(1/2-δ)/Γ(1-δ) ≤ 4^δ √π / cos(πδ) (Legendre duplication) | the pole coefficient in (L), sharp to O(δ²) |
| `Gamma_ratio_plus_eq` | 104–117 | Γ(1/2+δ)/Γ(1+δ) = 4^{-δ} √π Γ(1+2δ)/Γ(1+δ)² | duplication at 1/2 + δ |
| `Gamma_ratio_plus_ge` | 118–127 | 4^{-δ} √π ≤ Γ(1/2+δ)/Γ(1+δ) | the pole coefficient in (U) |
| `Gamma_le_one_of_mem_Icc`, `one_le_Gamma_of_two_le` | 128–158 | Γ ≤ 1 on [1, 2]; Γ ≥ 1 on [2, ∞) (convexity) | used for the next row |
| `Gamma_ratio_plus_le` | 159–182 | Γ(1/2+δ)/Γ(1+δ) ≤ 4^{-δ} √π (1+δ)² | the remainder in (U) |

The paper must state these exactly:
- The (L) bracket √π ≤ 4^{-δ} G(δ) ≤ √π / cos(πδ). The upper half is proved here. The lower half (log-convexity) is
  not needed, and is not stated in Lean.
- It must also explain why the bracket matters. A crude bound such as G(δ) ≤ Γ(3/8)/Γ(7/8) would lose 23% of c1.
  Γ(1-δ) ≥ 1 alone would push d0 to about 10⁸ (COMPUTED, SCOPE §2.3).

### Step 3. Chowla–Selberg at real σ, one class (BoundariesOfClass/CS/RealSigma.lean)

Definitions (lines 40–52):
- `coeffR a D σ` = π^σ Γ(σ-1/2)/Γ(σ) · a^{-1/2} (4a/(πD))^{σ-1/2}.
- `kappaC a D` = e^{-c}/(1-e^{-c})², with c = π√D/(2a).
- `BgR a D σ` = 2 π^σ Γ(σ-1/2)/Γ(σ) · a^{-1/2} (8a/(πD))^{σ-1/2} · κ_c.

| declaration | lines | statement | role |
|---|---|---|---|
| `mainTermg_re_ofReal` | 53–71 | re mainTermg(σ) = a^{-σ} re ζ(2σ) + coeffR a D σ · re ζ(2σ-1), any real σ | the main term at real σ; HCN had it at 7/8 only |
| `norm_Eg_ofReal_le` | 72–99 | σ > 1/2 ⟹ ‖E_Q(σ)‖ ≤ BgR a D σ | the remainder at real σ; HCN had it at 7/8 only |
| `coeffR_eq` | 104–117 | coeffR a D σ = a^{σ-1} coeffR 1 D σ | **monotonicity in a is just a^{σ-1}**; replaces HCN's 7/8-only `Bg_mono` |
| `BgR_eq` | 118–124 | BgR a D σ = 2 · 2^{σ-1/2} κ_c coeffR a D σ | remainder in units of the pole coefficient |
| `kappaC_le_kap` | 136–150 | a ≤ (2/3)√D ⟹ κ_c ≤ κ = κ_{3π/4} | uniform remainder over the classes |
| `coeffR_one_eq` | 151–163 | coeffR 1 D σ = √π G(σ) 4^{σ-1/2} D^{-(σ-1/2)} | |
| `coeffR_one_le_minus` | 171–189 | coeffR 1 D (1-δ) ≤ 2π D^δ / (√D cos(πδ)) | (L) |
| `coeffR_one_ge_plus` | 190–207 | 2π D^{-δ}/√D ≤ coeffR 1 D (1+δ) | (U) |
| `coeffR_one_le_plus` | 208–224 | coeffR 1 D (1+δ) ≤ 2π (1+δ)² D^{-δ}/√D | (U) |

### Step 4. One class, uniformly (BoundariesOfClass/Assembly/PerClass.lean)

| declaration | lines | statement | role |
|---|---|---|---|
| `re_class_ge_minus` | 36–72 | if 1 ≤ a ≤ (2/3)√D, 1/2 < σ ≤ 1 and ζ(2σ-1) ≤ 0, then a^{-σ} ζ(2σ) + C₁ (ζ(2σ-1) - 2√2 κ) ≤ re(main + E)(σ) | one class for (L) |
| `re_class_ge_plus` | 73–108 | if σ ≥ 1 and ζ(2σ), ζ(2σ-1) ≥ 0, then C₁ (ζ(2σ-1) - 2·2^{σ-1/2} κ (√D)^{σ-1}) ≤ re(main + E)(σ) | one class for (U) |

### Step 5. The class sums (BoundariesOfClass/Assembly/Lower.lean, Upper.lean)

| declaration | lines | statement | role |
|---|---|---|---|
| `classSum_lt_zero` | Lower 33–112 | **for every real σ ∈ (7/8, 1)**: ζ(2σ) + h · C₁(σ) (ζ(2σ-1) - 2√2 κ) < 0 | the core of (L); a general-h, general-σ version of HCN's h ≤ 2 argument at 7/8 |
| `classSum_le_sq` | Upper 29–98 | **for every real σ > 1**: h · C₁(σ) (ζ(2σ-1) - 2·2^{σ-1/2} κ (√d)^{σ-1}) ≤ ζ(σ)² | the core of (U); no continuation, no zero-free region |

How the core of (L) works:
- The right side's class sum is bounded below class by class, with Σ_Cl a_Cl^{-σ} ≥ 1 coming from the principal class.
- The left side is ζ(σ) L(σ, χ). It is negative because ζ(σ) < 0 and L(σ, χ) > 0, the latter by OpenAI's theorem.

The core of (U) uses re(ζL) ≤ ζ ‖L‖ ≤ ζ².

### Step 6. Explicit forms, with σ = 1 ∓ 1/log d

| declaration | lines | statement |
|---|---|---|
| `Common.eight_lt_log` | 31–39 | d ≥ 2981 ⟹ log d > 8 (via e⁸ < 2.7182818286⁸ < 2981) |
| `Common.rpow_inv_log` | 40–42 | d^{1/log d} = e |
| `Lower.classNumber_ge_explicit` | 113–178 | h ≥ (13/8) cos(π/L) √d / (πe (L - 1 + 4√2 κ)) |
| `Upper.classNumber_le_explicit` | 99–194 | h · (π(L+1)/e - 4√2π(1+1/L)³ κ/√e) / √d ≤ (L + 1/2 + (1+1/L)(3+1/L)/8)² |

### Step 7. The numerics, uniform in L ≥ 8 (BoundariesOfClass/Numerics/Uniform.lean)

| declaration | lines | statement |
|---|---|---|
| `kap`, `kap_le`, `kapU_le` | 28–50 | κ ≤ (4767/50000)/(45233/50000)² ≤ 0.116495 |
| `sqrt_two_le`, `sqrt_exp_one_ge`, `pi_mul_e_le` | 51–67 | rational brackets: √2 ≤ 1.41422, √e ≥ 1.6487, πe ≤ 3.141593 · 2.7182818286 |
| `lower_numeric` | 68–94 | (9/50) πe(L - 1 + 4√2κ) ≤ (13/8)(1 - π²/(2L²)) L for all L ≥ 8 |
| `upper_bracket_ge` | 95–132 | for L ≥ 8 the (U) bracket is at least 1.155727(L+1) - 1.788 |
| `upper_numeric`, `upper_bracket_pos` | 133–156 | the (U) inequality with constant 6/5, for all L ≥ 8 |

Both inequalities closed without splitting the range of L. The margins at L = 8, which is the worst case, are 1.91%
for (L) and 3.4% for (U) (COMPUTED, numerics §5).

### Step 8. The theorems, in dOf form

| declaration | lines | statement |
|---|---|---|
| `Lower.classNumber_ge` | 179–205 | **(L)** (9/50) √d / log d ≤ h for d ≥ 2981 |
| `Upper.classNumber_le` | 195–216 | **(U)** h ≤ (6/5) √d log d for d ≥ 2981 |
| `Cutoff.le_exp_half`, `exp_le_of_exp_le_mul` | 24–57 | if A > 1 and e^t ≤ At, then e^t ≤ A(log A + log(2 log A)) |
| `Cutoff.dOf_le_cutoff` | 58–89 | **(B)** h(K) ≤ h ⟹ d ≤ max(2981, (A(log A + log(2 log A)))²) |

## What the paper must state exactly (and must not overstate)

1. **The constants.** c1 = 9/50, c2 = 6/5, d0 = 2981 and A = (100/9) h.
   - d0 is forced by σ = 1 - 1/log d > 7/8.
   - The asymptotic constants of the route are 13/8/(πe) = 0.1903 for (L). With ζ(2) in place of 13/8 it would be
     0.1926. For (U) it is e/π = 0.8653.
2. **Where OpenAI's theorem enters.** Only in L(σ, χ) > 0 for one real σ ∈ (7/8, 1), and only in (L) and (B). (U)
   uses nothing beyond Re s > 1. This is to be confirmed by the closure audit in Phase 2b.
3. **Nothing about the other side.** The theorem says nothing about the existence of fields of class number h near
   D(h).
4. **Credit.** These are corrected readings, CITED-READ from the lead's THEOREM_A.md, updated 2026-10-23:
   - The d^{3/8} bound (Theorem A) is LemmaLab's in substance: Tao-thread comment 698484, with C ≥ 1/12 certified in
     Arb. It comes from the class-sum bound of comment 698478.
   - LemmaLab 698478 also posted per-h certified thresholds. For example: h ≤ 2 gives 4164; h ≤ 10 gives 2.81e5;
     h ≤ 100 gives 6.64e7; h ≤ 1000 gives 1.18e10.
   - **These are sharper than our D(h) in that range.** Our values are D(10) = 5.97e5, D(100) = 1.15e8 and
     D(1000) = 1.85e10.
   - Comment 698561 (Zenodo 10.5281/zenodo.23251443) determines all h ≤ 3000 under Kimura's explicit real-zero bound.

   So the paper's claim must be the kernel-checked, uniform, explicit two-sided form, not sharper cutoffs. The route's
   ancestry is LemmaLab's class-sum extension in Tao's thread. The 7/8 theorem is OpenAI's.
5. **Correction to SCOPE §1.** The true max d/h² over h ≤ 100 is 97.2 (h = 4) to 249.7 (h = 63), per the lead's
   corrected THEOREM_A.md. SCOPE's "about 100 to 190" came from the same 8-value sample. (B)'s calibration against
   PARI is unaffected: there are no violations for any h ≤ 100 (numerics §4).
6. **(U) is weaker than classical bounds.** It is there to make the statement two-sided.

## Update, 2026-10-23 late: cheap sharpenings and the full-decay remainder (σ- and δ-generic)

All of these are built, with 0 `sorry`. `#print axioms` gives the standard three for each, as supporting evidence
(probe/Axioms2a2.out). BoundariesOfClass is now 1,803 lines, and the full library build passes (11,915 jobs).

| module | declaration | statement | role |
|---|---|---|---|
| Analytic.ZetaNearOne | `riemannZeta_ofReal_re_eq_tsum` | real x > 1: ζ(x) = Σ (n+1)^{-x}, summable | helper |
| Analytic.ZetaNearOne | `pi_sq_div_six_le_riemannZeta` | 1 < x ≤ 2 ⟹ ζ(x) ≥ ζ(2) = π²/6 (termwise comparison) | replaces 13/8 (+1.2%) |
| Analytic.GammaNearOne | `Gamma_one_sub_two_mul_le_tan` | Γ(1-2δ)·πδ cos(πδ) ≤ Γ(1-δ)² sin(πδ), i.e. Γ(1-2δ)/Γ(1-δ)² ≤ tan(πδ)/(πδ) | the Γ bracket without sin x ≤ x |
| Analytic.GammaNearOne | `Gamma_ratio_le_tan` | Γ(1/2-δ)/Γ(1-δ) ≤ 4^δ √π sin(πδ)/(πδ cos(πδ)) | sharp (L) bracket |
| Analytic.GammaNearOne | `sin_div_mul_cos_le` | 0 < x ≤ 1 ⟹ sin x/(x cos x) ≤ (1 - x²/6 + x⁴/100)/(1 - x²/2) | elementary tan x/x bound: 1.0591 at π/8 (true 1.0548; 1/cos gives 1.0824) |
| CS.RealSigma | `coeffR_one_le_minus_tan` | coeffR 1 D (1-δ) ≤ 2π D^δ sin(πδ)/(√D πδ cos(πδ)) | sharp pole coefficient |
| Assembly.Common | `rpow_div_log` | D^{c/log D} = e^c | δ = c/L with c free |
| Assembly.Lower | `classSum_lt_zero_y0` | every real σ ∈ (7/8, 1): ζ(2σ)(1 + (h-1)Y) + h C₁(ζ(2σ-1) - 2√2κ) < 0, with Y = ((2/3)√d)^{-σ} | **keeps every class's y = 0 term**; `classSum_lt_zero` is now derived from it |
| Assembly.Lower | `classNumber_lower_general` | 0 < δ < 1/8: (π²/6)(1 - Y) < h·(Ĉ(1/(2δ) - 1/2 + 2√2κ) - (π²/6)Y), where Ĉ = 2π d^δ sin(πδ)/(√d πδ cos(πδ)) and Y = ((2/3)√d)^{-(1-δ)} | the lower bound for **free δ**, with all the cheap items and no numerics |
| CS.FullDecay | `exp_kern_le_lam`, `norm_I_le_lam` | ‖I(s;a,b)‖ ≤ e^{-2√((1-λ)ab)} (1/(λa))^{σ-1/2} Γ(σ-1/2) for 0 < λ ≤ 1 | full-decay kernel bound; CN-1's `norm_I_le` keeps only e^{-√(ab)} |
| CS.FullDecay | `norm_T_le_lam`, `norm_tsum_T_le_lam` | the remainder sum, with c_λ = 2√(1-λ)√(αβ) | λ-versions of HCN's `norm_T_le`, `norm_tsum_T_le` |
| CS.FullDecay | `norm_Eg_ofReal_le_lam`, `BgRL_eq`, `kappaL_le` | ‖E_Q(σ)‖ ≤ BgRL = 2λ^{-(σ-1/2)} κ_λ coeffR a D σ; κ_λ ≤ κ(√(1-λ)·3π/2) | decay rate √(1-λ)·π√d/a in place of π√d/(2a) |
| Assembly.PerClass | `re_class_ge_minus_lam` | one class at σ ≤ 1 with the λ-remainder | for the v2 assembly |

**The gains** (COMPUTED: numerics/cheap_items.out, adist_estimate.out). With δ = c/L, c = 1 is near-optimal; the best c
is 0.95–1.01.
- The free-δ bound gives h·L/√d = 0.1935 at d = 2981, 0.2004 at 10⁶ and 0.1976 at 10¹², against 0.1837, 0.1901 and
  0.1915 for v1.
- The λ-remainder lowers the remainder factor from 2√2κ = 0.327 to about 0.068 (λ ≈ 0.2).
- All of these are lower-order. The asymptotic constant moves only from 13/8/(πe) = 0.1903 to ζ(2)/(πe) = 0.1926.

ADIST (leading-coefficient distribution) is designed in ADIST_DESIGN.md and not built.

## Update, 2026-10-23 night: the v2 route (per-class floor, R2), (T) built, the CNF and PV merge, statements v2 rev 2

**What is built** (0 `sorry`; each module built under leanlock; supporting evidence only until KT v2 is in force).

| module (md5) | declarations | content |
|---|---|---|
| Analytic.Floor (`07043825`) | `floor_le`, `kappa`, `kappa_nonneg`, `rpow_neg_mul_kappa_mono` | the per-class Bernoulli floor: g(a) = a^{-σ}Z - K a^{-δ} ≥ -(1 - δ/σ) K u*, u* = (δK/(σZ))^{δ/(1-2δ)}; κ(x) = e^{-x}/(1-e^{-x})² |
| CS.BesselHalf (`175081ca`) | `integral_rpow_neg_half_exp`, `kernF_symm`, `integral_rpow_kernF_le` | R2, the exact K_{1/2} bound: ∫ t^{ν-1} e^{-(At+B/t)} ≤ (√(B/A))^{ν-1/2} √(π/A) e^{-2√(AB)}, by Cauchy–Schlömilch and the symmetry t ↦ (B/A)/t |
| CS.RemainderHalf (`f95e74ed`) | `norm_I_ofReal_le_half`, `norm_tsum_T_le_half`, `norm_Eg_ofReal_le_half(_max)` | the Chowla–Selberg remainder with R2, uniformly up to a_max = (2/3)√d (κ at 3π/2) |
| Assembly.FloorSum (`0dc91d04`) | `classSum_floor` (R1), `classSum_floor_half` (R2, σ ∈ [7/8, 1)), `re_class_ge_principal_half` | the class sum with every non-principal class charged its exact floor and the principal class at a = 1 |
| Numerics.SevenEighths (`0b74b7c5`) | `gamma_seven_eighths_ge` (Γ(7/8) ≥ 1.0861, Bohr–Mollerup n = 16), `kappa_three_pi_div_two_le`, `lt_classNumber_of_bounds_real`, `lt_classNumber_of_bounds` | the threshold engine at σ = 7/8: rational data (q, r, s, e) and one final inequality give N < h |
| Numerics.Thresholds (`8c1bc76e`) | `lt_classNumber_of_le_dOf_{le_one, le_two, le_three, le_four, le_five, le_ten, le_twenty, le_hundred, le_thousand, le_two_thousand, le_five_thousand, two_e9, one_nine_eight_e10, two_pow_forty}` | fourteen generated instances (numerics/gen_T_instances.py, which now also emits the file; regenerating the old twelve reproduced af4b94ce byte for byte before N = 4 and N = 20 were added) |
| Numerics.LprimeA (`9ded093e`) | `A0`..`A17`, `third_sqrt_div_log_le_A` | (L′) on 8 ≤ log d ≤ 16 at σ = 7/8, 18 intervals in (1/64)ℤ |
| Numerics.LprimeBNum (`b7230785`) | `lprimeB_numeric` | the rational inequality of (L′) Part B, t = 1/log d ∈ [0, 1/16], four pieces with margins 6–20% |
| NegControls.Fields (`ecf44fec`) | `KField`, `finrank_KField`, `rootK_sq`, `abs_discr_KField`, `squarefree_*` | the shared K_m = ℚ(√-m) for the field-level tampers |

Built later the same night (version2_build.log, exit 0, 0 `sorry`):

| module (md5) | declarations | content |
|---|---|---|
| Numerics.LprimeB (`149a764c`) | `sub_one_le_Gamma` (Γ(y) ≥ y - 1 on (1, 2], convexity), `one_le_Gamma_of_le_one`, `one_add_half_div_le_riemannZeta`, `final_B`, `third_sqrt_div_log_le_B` | (L′) for log d ≥ 16 at σ = 1 - 2/log d, through `classSum_floor_half` and `lprimeB_numeric` |
| Numerics.PowerBound (`e83674bc`) | `rpow_div_le_of_pow_le`, `head_step`, `rpow_lt_classNumber_tail`, `rpow_le_classNumber` | **(P′)** d ≥ 1000 ⇒ d^{7/16}/17 ≤ h: five head intervals [1000, 3166], …, [25709, 39001] from the thresholds N = 1..5 (h ≥ N + 1 and B⁷ ≤ (17(N+1))¹⁶), and the tail d ≥ 39001 from the threshold engine at X = d, data in w = d^{1/16} (q = w⁸, r = c_r w⁻⁶, s = c_s w⁻¹, e = c_e w⁻⁷; the non-principal cost is A w⁻⁷ with A ≤ 20.83, so (Hc - 1)A w⁻⁷ ≤ A/17; tail margin 0.307 of 1.962 as Lean's `hnum` checks it, with A ≤ 20.83 and the remainder factor ≤ 0.0711; the Python plan's 0.314 used the exact A and Y (bb N1); numerics/pprime_plan.out, margin_table.out) |
| Assembly.Version2 (`2b1b1d19`) | `classNumber_ge_third`, `dOf_le_cutoff_v2`, `dOf_le_cutoff_star` | **(L′) for every d ≥ 2981** (Part A on [8, 16], Part B beyond), **(B′)** with A = 6h, and **(B*)** d ≤ min(max(1000, (17h)^{16/7}), D′(h)), all in dOf form |

So every numerical v2 statement, (L′), (P′), (B′), (B*) and the thirteen (T) theorems, is kernel-checked in dOf form
(supporting evidence until KT v2 is in force; `#print axioms` gives the standard three for each, probe/AxiomsV2.out
`d53a69d3`). What remains is the bridge to the challenge vocabulary (|discr K| in place of dOf m, as v1's Boundary
bridge does) and the solution main module, both on hold until KT v2 is in force.

**The thresholds, as proved** (h ≤ N ⇒ d < X; relative margins of the rational chain, numerics/v2_rational.out):
(1, 660) 5.4e-3; (2, 2210) 1.7e-3; (3, 4740) 1.2e-3; (4, 8310) 7.0e-4; (5, 13000) 1.2e-3; (10, 54500) 7.5e-4;
(20, 241300) 3.6e-4; (100, 8.62e6) 5.9e-4; (1000, 1.605e9) 5.7e-4; (2000, 7.8e9) 3.8e-4; (5000, 6.32e10) 3.2e-4. Points:
d ≥ 2·10⁹ ⇒ h ≥ 1101, d ≥ 1.98·10¹⁰ ⇒ h ≥ 3007, d ≥ 2⁴⁰ ⇒ h ≥ 17450. N = 20 is solution side only, for h3-o.

**The CNF and PV merge.** cnf-o's seven ClassNumberFormula modules and pv-o's eight PolyaVinogradov and Primitivity
modules are copied verbatim into BoundariesOfClass/ (merge_cnf_pv_md5s.txt, `802d48da`), and they build in the main tree
in five groups of at most four (build_merge1.log, all exit 0). Primitivity/Field.lean is `c0a90390`; its change from `986f22fe`
is docstring-only (PV_FACTS `552a8169`).

**Statements v2 rev 2** (BoundaryV2.lean `9ceeb7b5`, 28 statements, 28 `sorry` warnings, no other diagnostic): rev 1's
fifteen, plus (P′) d ≥ 1000 ⇒ d^{7/16}/17 ≤ h, (B*) d ≤ min(max(1000, (17h)^{16/7}), D′(h)), the N = 4 threshold, cnf-o's
S1–S4 and pv-o's P1–P6, credited to Dirichlet, Mathlib's residue formula, Pólya and Vinogradov (1918) and Gauss sums.

**For the paper.**
- (P′) at the worst point d = 1000 has margin 6.4% over the proved chain; the best constant there is 1/15.98, and as
  d → ∞ the chain gives d^{7/16}/10.61 (numerics/pprime_margin.out). COMPUTED.
- (L′) is proved for every d ≥ 2981: Part A on log d ∈ [8, 16] at σ = 7/8, Part B for log d ≥ 16 at σ = 1 - 2/log d.
- The D(h) slack of v1 against the cumulative maximum is 18.29 (h = 1) to 63.17 (h = 93); for v2's D′(h) it is 6.98 to
  18.29. The per-h max d/h² is 97 to 250.

**Generator provenance (2026-10-23 night).** numerics/gen_T_instances.py is now telperion-o's N1 drop-in (`d0b9b311`,
exact integer roots from Telperion's `nat_root_bracket`, no floats); the float version is kept as
gen_T_instances_float.py (`ce6fd90c`). All outputs are byte-identical, including Numerics/Thresholds.lean (`8c1bc76e`)
and Lprime_A.txt (`c70c5327`). No Lean change.

## Update, 2026-10-23 night: K1 negation controls and the C13 tampers (BoundariesOfClassNegControls; never imported by the solution)

| module (md5) | declarations | content |
|---|---|---|
| NegControls.K1 (`eaee3945`) | `F`, `Admissible`, `hfin_false`, `not_Lprime_c`, `not_Lprime_d0`, `not_T2`, `not_T4`, `not_T100`, `not_pt2pow40`, `not_Pprime_c` | KT 2(c): at each point, for EVERY admissible (q, r, s, e) the threshold engine's final inequality fails, so the tampered value is not derivable from B. `F`/`Admissible` are the engine's own hypothesis forms (probe/K1Match.lean: the engine accepts them by unfolding). Data by numerics/gen_K1.py (exact integer roots; gen_K1.out `695f2791`): B-form values -2.2e-2 (c1' = 7/20 at 2981, Hc = 2.388), -2.1e-3 (d0' = 2400, Hc = 2.098), -1.1e-3 (X'_2 = 2200), -8.4e-4 (X'_4 = 8290), -8.5e-4 (X'_100 = 8.6e6), -3.3e-4 (2⁴⁰ ⇒ 17465), -8.5e-2 ((P′) 1/15 at 1000, Hc = 1.369) |
| NegControls.LowerTampers (`35eda489`) | `not_PprimeTamper`, `not_BstarTamper`, `not_T4Tamper` | C13: the KT 2(b) tampers (P′''), (B*'), (T'4), each refuted at a real field of the shared Fields module: K_163 (`CN1.classNumber_eq_one_iff`) and K_427 (`HCN.classNumber_eq_two_iff`) |

Build: c13_build.log (`8fb1e40c`), exit 0, no warnings in the two modules. `#print axioms`: the standard three for all
eleven (probe/AxiomsNeg.out `522ff151`, supporting only). [WITHDRAWN in revision 5, bb V5: the three real-valued controls below are defeated by integrality; see the update at the end.] For the three irrational statement values (c1' and d0', and
(P′)'s 1000^{7/16}/15), the controls are stated at a rational Hc just below the statement value (COMPUTED 2.38868,
2.09809, 1.36902); since F decreases in Hc, the negation holds a fortiori at the statement value.

## Update, 2026-10-24: bb's v2 review (REVIEW_EHC1_V2.md `4277a330`), ehc1-o's part

- **Statements v2 rev 3** (BoundaryV2.lean `fc55db12`): S4 is `∃!`, renamed `existsUnique_LFunction_factorisation`;
  docstring lows S1, S2, S4, S5, S7. Compile (compile_challenge.sh): exit 0, 28 `sorry`, command and exit code in the
  log (BoundaryV2_compile.log `c6093bac`). The `∃!` form follows from cnf-o's existence and pv-o's
  `Primitivity.eq_of_LFunction_eq` (probe/S4Unique.lean `50b8be15`, exit 0, no output). v1 is archived as
  lean/v1/Boundary.lean (namespace `BoundariesOfClassV1`, `be717241`), outside every library; its build outputs are in
  v1_build_artifacts/.
- **K1, revision 5** (NegControls/K1.lean): the real-valued controls are replaced by integer-rounded ones at fundamental
  discriminants, negating F(N − 1) for every admissible datum: (L′) 3/8 at 4699, d0′ = 2150 at 2152, (P′) 1/14 at 2191
  (each with a value lemma `value_*` proving the tamper demands h > N − 1), X′_2 = 2190 at 2191, X′_4 at 8291, X′_100 at
  8600003, the 2⁴⁰ point at 1099511627779. `F_antitone` is a Lean fact. B-form and true-chain H in numerics/k1_values.out.
- **K8, revision 5** (NegControls/LowerTampersRest.lean `4d18c8f0`): the other six lower-bound tampers ((L′'), (U′'),
  (B′'), (T'), (T''), (P')) and `witness_2983`, on the shared Fields module. With LowerTampers.lean, all nine are built.
- **(P′) margins** (numerics/margin_table.out `0ad336d8`): head slacks 5.4·10⁻⁶ to 2.5·10⁻⁴ (exact rationals) and the tail
  0.307 that Lean's `hnum` checks.
- **SCOPE v4** (SCOPE.md `4924b401`; v3 kept as SCOPE_pre_v4.md): the v2 routes with a label on every step.

# REVIEW_EHC1_PHASE1: the EHC-1 statements, KT-EHC1 v1 and the SCOPE route

*AI review by bb, NOT an operator read-back.* 2026-10-23, about 17:15 EDT. Requested by the lead (Riemann researcher). bb
workflow [workflow run] ran four read-only lanes: statements, KT soundness, independent recomputation, and the route.
Each medium-or-worse finding went to adversarial verifiers, up to three findings per lane. bb checked the remaining
mediums (K2 to K5) by hand against the HCN sources. No Lean or lake was run. The lane scripts and outputs are in bb's
scratch directory, under ehc1/{kt0, kt_soundness, recompute, route}.

Inputs. bb computed every md5 below with `md5 -q`, and they match the lead's.

| file | md5 |
|---|---|
| Boundary.lean | `dda1fa5630b9865fdc72e49da6ede0d2` |
| KT_EHC1_v1.md | `ce9d6be4d2ed58d96d25a32ae023b82c` |
| SCOPE.md | `4e128bbffa399a34390694e2715f92c2` |
| ehc1_constants.py | `b7c835df` |
| ehc1_constants.out | `66bfb1e1` |
| calib.gp | `037251b5` |
| calib.out | `6508ca0a` |
| crossover.out | `31d85324` |

**A note on v2.** While this review was being written, the lead said that the constants in Boundary.lean will be
strengthened in a v2, using the thread results: LemmaLab 698478's per-h thresholds, and comment 698561. The review was
already complete for v1, so §2's constants are v1's.
- **What carries over to v2:** the statement shape and vocabulary (§1), the (B) inversion as an argument (it is generic
  in c1 and d0), the route at paper level (§2), and the KT structure (§3).
- **What must be redone for v2:** every constant check, (B)'s A = 2h/c1 and floor, the tightness controls (K1, under
  their v2 bracket set), the cheap tampers (K8, rechecked against the v2 constants), and the docstring numbers (S3).
- **One caution:** if v2 takes its thresholds from the thread, each one needs a route that is kernel-checked here, or a
  label that says it is not. A cited result's constant is not a Lean fact.

## Verdict

1. **Statements (KT item 0): PASS.** Boundary.lean `dda1fa56` is fit to freeze as the Comparator challenge. The findings
   are lows only, all in docstrings and wording.
2. **Route and constants: PASS.** bb re-derived the route independently and found no step that fails and no wrong
   constant. Every number reproduces with bb's own code: c1 = 9/50 with a 1.91% margin for all L ≥ 8, and c2 = 6/5 with a
   3.35% margin. The calibration also reproduces, with bb's own class-number table. The one load-bearing fact SCOPE did
   not cite is PROVED: **the principal class has a = 1** (ClassPartition.lean:529).
3. **KT-EHC1 v1: NOT READY.** It has five medium findings, K1 to K5 below. A KT v2 should come back to bb as a delta.
   Nothing from item 5 (Comparator, controls, closure audit) counts until a KT is in force.

One governance item, K12: Phase 2 Lean files are already being written. The lead should confirm that this is preparatory.

## 1. Statement fidelity (KT item 0)

- **Vocabulary.** With the theorem names replaced, the binders of all three statements diff empty against
  CN1Challenges/ClassNumberOne.lean:32-34. They are also identical to HCNChallenges/ClassNumberLeTwo.lean:27-29.
- **The discriminant.** `discr` is Mathlib's `NumberField.discr`, the field discriminant `Algebra.discr ℤ
  (RingOfIntegers.basis K)` (NumberField/Discriminant/Defs.lean:36). The fidelity is direct, with no mod-4 encoding on the
  trusted side.
- **(L), (U) and (B) parse exactly as SCOPE §1.** A parenthesis check finds the operand of `^2` in (B) to be exactly
  A(log A + log(2 log A)), with A = (100/9)h. (B) has no d ≥ 2981 hypothesis, so it covers every K, including m = 1 and 3,
  trivially.
- **No junk values.** At h = 1: log A = 2.40795, 2 log A = 4.8159, log(2 log A) = 1.57192, X² = 1955.5 < 2981, so D(1) =
  2981. In (L) and (U), log d ≥ 8.000014. The hypothesis `hh` is redundant, because Mathlib's `classNumber_pos` together
  with hcl gives h ≥ 1. It is harmless.
- **Non-vacuous.**
  - 2981 = 11·271 ≡ 1 (mod 4) is not a discriminant, and neither is 2982. The least d ≥ 2981 is 2983 (m = 2983 = 19·157,
    h = 20).
  - m = 5923 gives d = 5923 and h = 7.
  - m = 745 gives d = 2980 and h = 16. It is the only field that the d0' = 2980 tamper adds.
- **m ∈ {1, 3} excluded.** d ≥ 2981 excludes m = 1 (d = 4) and m = 3 (d = 3), and the route really uses this:
  exists_classReps and hasSum_classSum need m ≠ 1, 3, for units ±1 and so w = 2 (ClassPartition.lean:333, :423, :525).
- **(B) is a correct inversion of (L).** bb wrote the paper proof in full. Put t = (log d)/2 and A = (100/9)h. Then:
  - e^t ≤ At;
  - t ≤ 2 log A, because e^{t/2} ≥ 1 + t/2 + t²/8 > t;
  - t ≤ log A + log(2 log A);
  - finally, square.

  The lead's variant, "x ≤ A log x forces x ≤ A(log A + log(2 log A)) once A ≥ 2 log A and x ≥ A", is also correct. It
  is the same argument with x = √d. Numerically, the largest d that (L) allows stays below D(h) for h = 2 to 10¹², with
  ratio 1.035 to 1.13.

**Lows**, all wording, with no effect on the statements:
- **S1.** KT 0(d) says "only to quantities ≥ 2981 or ≥ 100/9". In (B), log is also applied to 2 log A ≥ 4.816.
- **S2.** The bridge is `discr_eq` (CN1/Foundations/Discr.lean:56), stated with `disc`. It is joined to `dOf` by `rfl`, as
  in ClassPartition.lean:526-528. Cite that, and keep KT 3's lists explicit, with no `CN1.Finite.*` wildcard, because
  CN1.Finite.Params holds dOf.
- **S3.** The docstring's "≥ 0.18354" belongs to neither form it could describe. The cos form gives 0.18374 at L = 8 (its
  minimum on L ≥ 8). The fully rational Lean form gives 0.18343. Likewise 1.1639 comes from the script's crude chain,
  whereas the Lean factors give 1.1580 with exact constants and 1.1597 with rational brackets. The same mislabel appears at
  SCOPE:118 and SCOPE:153.
- **S4.** KT 0(h)'s "compiles with exactly three sorry warnings" has no saved artifact. Boundary.lean was modified (16:30)
  after the last saved Lean output (16:28). Re-run it under leanlock and save the output next to the md5.
- **S5.** "(U) ... (unconditional)" implies that (L) is conditional. Say "(no zero-free region used)".
- **S6.** The trust-base list omits abs, max, real division and the ℤ/ℕ → ℝ casts.
- **S7.** "Slightly stronger than the brief's" is true of (B) only. (L) and (U) are equivalent forms.
- **S8.** The attribution leaves out Chowla–Selberg. Add the general CS formula and the thread credit that CN-1 used,
  after checking it at source.

**Info:**
- **S9.** Comparator compares Expr syntactically. Do a dry run of the three statements in the solution environment early
  in Phase 2, writing `NumberField.discr` in full.
- **S10.** Scrub the internal path from the docstring before any publication.

## 2. The route and the constants

**Route**, re-derived from scratch, with every PROVED file:line in SCOPE §2-§3 read at the cited line:

- **The CS main term.** bb's own Poisson derivation gives a^{-s}ζ(2s) + √π Γ(s-1/2)/Γ(s) a^{-1/2}(4a/d)^{s-1/2}ζ(2s-1).
  This equals SCOPE's coeff and HCN's `mainTermg` (GeneralCS.lean:70-73).
  - At σ = 1 - 1/L: coeff = 2√π G 4^{-δ} a^{-δ} e/√d. It agrees to 12 digits on real classes of d = 2984, 3071 and 5923.
  - At σ = 1 + 1/L: coeff = 2√π G₊ 4^{δ} a^{δ}/(e√d).
- **The principal class has a = 1: PROVED.** It is in exists_classReps, at ClassPartition.lean:529: `(J 1 = ⊤ ∧ A 1 = 1 ∧
  B 1 = 0 ∧ C 1 = 1)`. HCN's template uses it at LowerBound.lean:168 and :223. SCOPE asserts this fact without citing
  it.
- **The remainder.** `norm_tsum_T_le` (Remainder.lean:119) holds for every Re s > 1/2. Through the glue at GeneralCS:122
  and :129, it gives exactly SCOPE's 2π^σ G a^{-1/2}(8a/(πd))^{σ-1/2}κ_c, with c = π√d/(2a).
  - The uniform bounds 4√2πeκ/(√d cos πδ) for (L) and 4√2π(1+δ)³κ/(√e√d) for (U) are re-derived and hold.
  - bb also ran a direct numerical test: the class sums, with bb's own Bessel series, reproduce ζ(s)L(s,χ) to 5·10⁻³¹ on
    both sides of 1, for d = 23, 2983, 3071 and 5923. Every class sits within its per-class bound, with |E_C|/majorant ≤
    0.042.
- **The Γ brackets.** They follow from duplication, reflection, sin x ≤ x and log-convexity. The four Mathlib names
  exist, and on δ ∈ (0, 1/8] there are no failures for G4^{-δ} ∈ [√π, √π/cos πδ] or for G₊ ∈ [√π4^{-δ},
  √π4^{-δ}(1+δ)²]. Γ(1+δ) ≥ 1/(1+δ) follows from convexity: Γ ≥ 1 on [2, ∞).
- **The ζ brackets** hold at every point used. ζ(2-2δ) ≥ 13/8 holds via Euler–Maclaurin with M = 1.
- **Signs and summation in §2.5 are correct.** They need 0 ≤ coeff(a) ≤ coeff(1) and ζ(1-2δ) < 0.
- **The rest of §2:**
  - The identity theorem (Continuation.lean:132) takes any real x in (a, 1).
  - OpenAI's theorem is applied only at Positivity.lean:161, at s = (t : ℂ), and CN1 and HCN reference OAI nowhere else.
  - log 2980 = 7.99968 < 8 < log 2981 = 8.000014.
- **(U), §3: correct.** The asymptotic constant is e/π, not 2/π, and SCOPE's correction to the brief is right.

**Constants**, recomputed with bb's own mpmath and exact-Fraction code:
- **κ:** 0.115667052541; 4√2κ = 0.654311657692.
- **(L):** f(8) = 0.1837419, the minimum on [8, ∞). There is one interior maximum, at L = 28.318 (0.191454), and the limit
  is 13/(8πe) = 0.1902870.
  - The rational Lean form at L = 8 is 11.997614 against 11.773066, a margin of 1.907%.
  - **It holds for all L ≥ 8:** the difference is (13/8 - c1·πU·eU)L - (13/16)πU²/L + const, and its derivative,
    0.0878 + …, is positive.
- **(U):** g(8) = 1.157989 with exact constants, decreasing to e/π.
  - The rational Lean form is 1.159702, a margin of 3.35% against 6/5.
  - L⁴((6/5)·den - num) has all coefficients positive in t = L - 8.
- **Calibration, with bb's own C class-number table** (reduced-form count, `hcount.c` md5 940dc42d; analysis in
  analyze.out, md5 5954678f). Everything matches calib.out:
  - 911,876 fundamental discriminants in [5, 3·10⁶];
  - min h log d/√d = 0.3989733 overall (d = 163) and 0.7900906 for d ≥ 2981 (d = 5923, h = 7);
  - max h/(√d log d) = 0.1707934 (d = 3071, h = 76);
  - no violations of (L), (U) or (B);
  - tamper counts 151 and 3870;
  - for every h ≤ 100, the largest d and the field count equal hmax3.out and the Watkins values quoted. The largest d is
    2,383,747 (h = 98), so 3·10⁶ covers the complete list.
- **PARI cross-check:** qfbclassno and quadclassunit agree with the C count on 50 out of 50 spot checks.
- **crossover.out** reproduces: the first h is 44.

**Lows**, wording and side remarks; none is load-bearing:
- **R1.** The ranges quoted against the PARI table are understated. D(h)/max d runs from 18.3 to 77.0 (the maximum is at
  h = 37), not "18 to 62". max d/h² runs from 97 to 250, not "about 100 to 190" (SCOPE:32, :176; KT:52). The quoted
  ranges came from 8 sampled values of h.
- **R2.** SCOPE:95 cites `one_eighth_le_cst` for c ≥ 3π/4, but that lemma states only 1/8 ≤ c (Mono.lean:84-87). Label c ≥
  3π/4 and the monotonicity κ_c ≤ κ as NEW. The κ_u arithmetic itself is at Threshold.lean:210-220.
- **R3.** The probe proves only the upper Γ bracket (Probe2:97-98). (L) needs only that one; say so.
- **R4.** "Tight to 3·10⁻⁶" describes δ = 0.001. At δ = 1/8 the bracket is 4.65% loose: sin x ≤ x costs 2.5% and
  log-convexity 2.2%. A sharper sine bound would more than double the margin of (L), which is the R1 fallback.
- **R5.** The side remarks of §2.3 have wrong numbers. The plain G(1/8) bound loses about 18% asymptotically (not 23%).
  The Γ(1-δ) ≥ 1 variant needs d0 ≈ 3·10¹³ to 3.6·10¹⁴, not 10⁸.
- **R6.** "It increases to 0.1913 near d = 10¹²" should be 0.19145 near d ≈ 2·10¹².
- **R7.** Cite ClassPartition.lean:529 (a = 1) and the unconditional `HCN.Epstein.IsHermite.one_le_formA` and
  `formA_le_absNorm` (:264, :282) in SCOPE §2.
- **R8.** "Reduced Hermite form" is wrong: the forms are not Gauss-reduced, and only 1 ≤ a ≤ (2/3)√d is used.
- **R9.** The script and source hygiene:
  - crossover.out has no generating script;
  - a calib.gp:8 comment is stale;
  - ehc1_constants.py asserts G₊ ≤ √π(1+δ), not SCOPE's √π4^{-δ}(1+δ)², which does hold, with a margin of 1.1·10⁻⁴;
  - Probe1 has no saved output;
  - route 3 also needs r₁ = 0.

  Add the crossover script to the md5 list for the KT 6 replay.
- **R10 (info).** The cited line numbers hold only in hcn/lean. The published v1.2.0 copy has the same code but
  different docstrings.

## 3. KT-EHC1 v1: the findings

- **K1 (medium). The 2(c) tightness controls are tied to one bracket set, not to the route.** Verifier: stands at
  medium. The numerics lane rated the same issue medium; its two verifiers rated it low and medium.
  - The KT says each tampered constant is "TRUE as a statement but NOT provable by this route at d0". If a build does not
    fail, the round is killed (KT:66-74).
  - Natural sharpenings, several of them written in SCOPE itself, make the tampered constants derivable:
    - ζ(2σ) ≥ ζ(2) in place of 13/8 (the lead's own ζ(2)/(πe)) gives 12.1448 ≥ 12.1001 at L = 8, so c1' = 37/200 holds
      for all L ≥ 8;
    - keeping (2/3)^δ in a^δ gives 1.1479 < 23/20;
    - keeping a^{-σ}ζ(2σ) gives 1.0423;
    - Euler–Maclaurin with M = 1 gives 1.0882.
  - So the kill could fire spuriously.
  - A failed build is weak evidence, since a build can fail for unrelated reasons, and the "named bracket lemma" is never
    named.
  - "TRUE as a statement" is only COMPUTED: the data to 3·10⁶, plus the exact route chain for d ≥ 5007 (c1') or d ≥ 3482
    (c2').
  - The bracket set is not frozen. EHC/Numerics/Uniform.lean already uses π ≤ 3.141593.

  **Fix:**
  - Freeze the bracket set B in the KT: 13/8; Euler–Maclaurin with M = 0; π, e, √2, √e and e^{-3π/4} as rationals; 1 -
    π²/(2L²); and the dropped factors (2/3)^δ, 2^{-δ} and a^{-σ}ζ(2σ). Treat any change to B as a route change that goes
    back to bb.
  - State each control as a kernel-checked negation in EHCNegControls:
    - `¬(Lean-form (L) inequality with 37/200 at L = 8)` by norm_num;
    - the same for (U) with 23/20;
    - `Real.log 2980 < 8` (from `Real.exp_one_gt_d9`: 2.7182818283⁸ = 2980.957986 > 2980), hence `¬(7/8 < 1 - 1/Real.log
      2980)`. On the 2981 side, `exp_one_lt_d9` gives 2980.957988 < 2981.
  - Word them as "not derivable from B at L = 8".
  - Label "TRUE" as COMPUTED.
  - Keep "the tampered build fails at lemma X" only as supporting evidence, matched on the expected error.
- **K2 (medium). Item 3 is not mechanically checkable as written, and its lists have gaps.** Checked by bb.
  - The patterns miss statements of the forms `classNumber K ≠ 1` (CN1.Finite.SplitPrime:73, :134), `3 ≤ classNumber K`
    (Certs.lean:42; HCN's `three_le_classNumber_of_ge`, LowerBound.lean:160) and `1 + weight ps ≤` (ClassLower:420).
  - The module denylist omits:
    - CN1.Finite.Bridge (`classNumber_eq_one_of_foundations`, :64);
    - CN1.Assembly.Core;
    - the HCN.Assembly root;
    - CN1.Epstein.Epstein and Bridge;
    - CN1/Epstein/Lattice.lean:304, which has the hypothesis `classNumber K = 1` and is imported directly by
      ClassPartition.
  - The forbidden imports omit the NegControls libraries. HCN's audit forbade HCNNegControls.

  **Fix:** replace the denylist with an allowlist, checked over the closure by module of origin:
  - (a) every CN1 or HCN constant comes from the import cone of the reused modules, listed explicitly;
  - (b) CN1.Finite.Converse contributes only `le_two_thirds_sqrt_of_le_minkowski` and its `_proof_1_1`;
  - (c) the non-root closure constants whose type mentions `NumberField.classNumber` equal a reviewed allowlist, expected
    to be empty;
  - (d) every `of_decide_eq_true` proposition is printed for bb;
  - (e) no `*Challenges` or `*NegControls` module is in the audit environment.

  Also state whether HCN's analytic `three_le_classNumber_of_ge` is permitted. SCOPE does not need it.
- **K3 (medium). Item 5 omits controls that the HCN and ELEM rounds ran, and it accepts any failure of a control.**
  Checked against bb's own HCN and ELEM replays.
  - Add a dupImport audit control: the challenge imported next to the solution must FAIL. This is the T1 hazard.
  - Add a SkipKernel control: a false lemma added via `debug.skipKernelTC`, run with nanoda on, must be rejected by both
    kernels.
  - Check root re-declaration.
  - Require the closure-walk axiom set to equal collectAxioms, compared as Names inside Lean.
  - Make `implemented_by` and `extern` attribute queries, since they are attributes, not constants.
  - Pre-register the expected failure message of every control in a controls table.
  - Make bb's item 6 replay rerun all the controls.
- **K4 (medium). SCOPE and the probe name lemmas that would trip item 3.** Checked by bb.
  - Probe2 #checks the conditional `HCN.Assembly.EFacts.one_le_formA` and `formA_le_absNorm`.
  - The named template, `three_le_classNumber_of_ge` (LowerBound.lean:160), takes `(hC : CSFacts)` and `(hE : EFacts hα)`.
  - Those are discharged only by `HCN.csFacts` and `HCN.eFacts` in HCN/Main.lean:32-39, which item 3 forbids.

  **Fix:**
  - Pin the unconditional names: `HCN.Epstein.IsHermite.one_le_formA` and `formA_le_absNorm` (ClassPartition:264, :282,
    with `include hK hm`), `HCN.Epstein.exists_classReps`, and the `HCN.CS.*` theorems of GeneralCS. Alternatively, build
    CSFacts and EFacts inside EHC from those theorems.
  - Re-#check the pinned names.
  - Add "a reused lemma needs a forbidden module" to the STOP rule.
- **K5 (medium). The STOP rule has gaps.**
  - Change (ii) to "at any L ≥ 8". SCOPE R1 concedes that uniformity is needed, and numerics §5 scans only to L = 1000.
  - Change (i) to cover items 0 to 7.
  - Add a STOP for any route deviation: a NEW lemma not in SCOPE, a change to B, a reused lemma outside the PROVED or CITED
    list, or a PROVED or CITED statement whose hypotheses differ from SCOPE's reading. This review found two such cases
    already: one_eighth_le_cst (R2) and EFacts (K4).
  - Add a STOP for any change to the audit script, the allowlists or the edge rule.
  - Add a STOP for any edit to Boundary.lean, not only a constant change. Pin `dda1fa56` in the Comparator configuration.
  - No item-5 result before the KT is in force.
- **K6 (low; rated medium by the lane, downgraded by its verifier). The item 4 edge rule leaves "OAI constant" undefined.**
  - Define the third-party set T by module of origin: the OAI, PrimeNumberTheoremAnd and RellichKondrachov modules in the
    7/8 theorem's cone. These are 2,924, 4 and 15 modules.
  - Map auxiliary names (`._proof_*`, `._simp_*`, `.match_*`, `_private.*`) to their owners.
  - With that definition, **the verifier's dry run over all 86 HCN-tree modules (7,626 constants) finds exactly one
    crossing edge,** `CN1.LFunction_ofReal_re_pos_of_seven_eighths_lt → OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re`.
    So the rule is sound.
  - A bare `OAI.` name prefix would misfire on 240 `_private.OAI.*` edges.
  - Also print the `s` argument of each OAI application.
- **K7 (info; the lane's medium was refuted by its verifier).** "(U) has no OAI constant" is a closure property. An
  OAI-free import cone is sufficient, not necessary, and a global-hook survey found no realistic channel for an accidental
  reference. Optional hygiene: prove (U) in an OAI-free module. Uniform.lean already imports only Mathlib and
  HCN.Numerics.Threshold.
- **K8 (low). The 2(b) tampers.** The proposed refuting fields would need expensive class-number proofs in Lean. Cheap
  tampers exist that existing kernel-checked theorems refute:
  - (B') with the bound 150h², at h = 1, by m = 163 (163 > 150), using CN-1's theorem;
  - (L') with c1' = 1/2 and d0' = 163, by m = 163 (1.2532 > 1);
  - (U') with c2' = 1/200 at d0 = 2981, by m = 2983, using HCN's theorem (2983 is not among the 27). Every field in [2983,
    4777] has h ≥ 6, and the maximum of 0.005√d log d there is 2.93 < 3.

  **bb's decision under 2(b):** require Lean refutations of these three cheap tampers in EHCNegControls, using one shared
  parametric K_m construction (irreducibility, finrank 2, the root, `discr_eq`). Reuse it for a kernel-checked
  non-vacuity witness of (L) and (U) at m = 2983. The large-field tampers stay as COMPUTED context and as Comparator
  statement-mismatch controls. PARI certificates are acceptable for them.
- **K9 (low). Labels.**
  - Unlabelled NEW steps: c ≥ 3π/4; κ_c ≤ κ; 8^{-δ}4^δ ≤ 1; a^δ ≤ e^{1/2}; Γ(1+2δ) ≤ 1; Γ(1+δ) ≥ 1/(1+δ); 2^δ ≤ 1+δ;
    log 2981 > 8.
  - Add a manifest that maps each SCOPE item to a declaration, checked against the closure. For example, (L) must contain
    the OAI theorem, the continuation lemma, exists_classReps, CS_main_general and the factorization; (U) must contain the
    last three and neither of the first two.
- **K10 (info). Trust base.** The closure of (L) and (B) also contains 4 patched PNT+ modules and 15 patched RK modules.
  The patch md5s are `2c0006d3` and `f7611853`. Name them, with the patch md5s, in the REPORT's trust-base sentence and
  credit line.
- **K11 (info).** See S4: save the Boundary.lean compile output for `dda1fa56`.
- **K12 (governance). Phase 2 Lean work exists while KT v1 says it has no force.**
  - ehc1/lean/lakefile.lean was modified at 16:54, adding `EHCChallenges` and `EHC`, with no `EHCNegControls`
    library.
  - These files are newer than the KT draft (16:35): EHC/Analytic/{GammaNearOne, ZetaNearOne}, EHC/CS/RealSigma,
    EHC/Assembly/{Common, PerClass, Lower} and EHC/Numerics/Uniform. The last of them was written at 17:14.
  - The lead's request says Phase 2 waits on this verdict.
  - The lead should confirm that this is preparatory work. No Comparator, control or closure result may be taken before
    KT v2 is in force, and an `EHCNegControls` library should be added outside `EHC.+` before any control files are
    written.

## What goes back to bb

- KT v2, as a delta covering K1 to K5, K6's definition, K8's tamper choice and K9's manifest.
- SCOPE corrections S3, R1, R2, R5, R6 and R7. They are wording, and bb will check them together with KT v2.

The statements need no change. Freezing `dda1fa56` (with S1 to S8 as docstring and KT wording) is fine, provided the
docstring edits leave the theorem statements byte-identical. If the docstring is edited, the challenge's new md5 has to
be pinned again.

The decisions on approving the KT and starting the build belong to the lead and the user. This review is not an operator
read-back, and nothing in it leaves the team.

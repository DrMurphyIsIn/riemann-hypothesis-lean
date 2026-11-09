<<<header>>>
# KT-EHC1 v2 (DRAFT, revision 3; for bb's review; not in force)

This is the kill test for EHC-1, the explicit two-sided bounds and the class number boundary. Drafted by ehc1-o on
2026-10-23, as a delta on KT-EHC1 v1 (ce9d6be4) under bb's REVIEW_EHC1_PHASE1.md (24e7c863).

**Status (revision 3, 2026-10-23 night).**
- Revision 2 (`4d0c6bb0`, kept as KT_EHC1_v2_pre_rev3.md) had K2–K7, K9, K10, S1–S8, bb's early comments, and K1 and K8
  filled against statements v2 rev 1 (`7e44b336`, kept as ../BoundaryV2_pre_rev2.lean).
- **Revision 3 is against statements v2 rev 2**, BoundariesOfClassChallenges/BoundaryV2.lean, md5
  `9ceeb7b5def361180d46664ba47aa6b6`, 28 theorems: rev 1's fifteen, plus (P′), (B*), the N = 4 threshold, cnf-o's four
  class number formula statements and pv-o's six Pólya–Vinogradov statements.
- **Folded in:** cnf-o's KT_CNF v1 (`ed1ebf48ed19c302b0342d94677b85b0`) and pv-o's KT_PV v1 revision 2
  (`4d6a85f87f957ebe09531ef74ad76ffc`; its revision 1 is KT_PV_v1_pre_r2.md, `c574bfc4`). Their tables are copied verbatim into items 0–6
  and the STOP rule, marked "(from KT_CNF)" and "(from KT_PV)". The rewordings are C-CNF7, C-CNF8 and C-PV7, which now
  refer to the merged challenge, and C1, C-CNF6 and C-CNF7, which become origin checks (item 5).
- **pv-o's finding on dupImport (KT_PV C-PV6, reported to the lead).** At this pin, importing a challenge module and the
  solution together does NOT fail: the first import wins, silently. Every dupImport control (C1, C-CNF6, C-CNF7) is
  therefore replaced by pv-o's origin check, and the T1 hazard is guarded by the audit, not by an import error.
  CITED-READ (ehc1-o read pv-o's outputs, not reproduced, since the hard rule forbids such imports outside a control):
  pv/controls/CPV6Diag.out, with the challenge imported first, gives module of origin BoundariesOfClassChallenges.PolyaVinogradov
  and `sorryAx` for `norm_sum_le_of_isPrimitive` and `classNumber_le_half_log`; CPV6DiagRev.out, solution first,
  gives the solution modules and the standard three axioms.
- **The shared K_m module is named:** `BoundariesOfClassNegControls.Fields` (item 2(b)).
- New in this revision: the D(h) slack against the cumulative maximum (2(a)), the calib_v2 rerun (2(a)), K8 tampers and
  K1 tightness controls for the new statements (2(b), 2(c)), and the per-statement margin table (2(d)).

<<<end>>>
<<<item0>>>
**Statements v2 rev 2** are BoundariesOfClassChallenges/BoundaryV2.lean, md5 `9ceeb7b5def361180d46664ba47aa6b6`:
28 theorems, Mathlib only.
- **Lower bounds.**
  - (L′) `classNumber_lower`: (1/3)√d/log d ≤ h, for d ≥ 2981.
  - (P′) `classNumber_ge_rpow`: d^{7/16}/17 ≤ h, for d ≥ 1000. NEW in rev 2.
- **The class number formula and (U′)** (cnf-o's S1–S5; item 0(b)). S1–S4 are copied verbatim from cnf-o's draft
  ClassNumberFormula.lean (`36ba4d75`). S5 = (U′) `classNumber_le_sharp` was already in rev 1 with the same statement
  text, and it is declared once.
- **Pólya–Vinogradov** (pv-o's P1–P6; item 0(c)), copied verbatim from probe/PVStatements_v2.lean
  (`a646519ce0cd4783f5c0a1cd0673fa3c`). That file differs from the reviewed `06d1bc37` only in P6's docstring;
  everything from `theorem` to `sorry` is unchanged in all six (diff checked).
- **The boundary.**
  - (B′) `abs_discr_le_of_classNumber_le`, with A = 6h.
  - (B*) `abs_discr_le_of_classNumber_le'`: d ≤ min(max(1000, (17h)^{16/7}), D′(h)), with D′(h) the (B′) bound. NEW in
    rev 2. (B′) is kept as well.
- **(T):** ten threshold theorems, h ≤ N ⇒ d < X_N, with (N, X_N) = (1, 660), (2, 2210), (3, 4740), **(4, 8310)**,
  (5, 13000), (10, 54500), (100, 8.62·10⁶), (1000, 1.605·10⁹), (2000, 7.8·10⁹) and (5000, 6.32·10¹⁰). N = 4 is NEW in
  rev 2. N = 20 (X = 241300) is built on the solution side for h3-o but is not a challenge statement.
- **(T):** three point values, d ≥ X ⇒ h ≥ N, with (2·10⁹, 1101), (1.98·10¹⁰, 3007) and (2⁴⁰, 17450).
- **Compile:** exit 0, exactly 28 `sorry` warnings and no other Lean diagnostic (BoundaryV2_compile.log, md5
  `617c58061c3b1fdd333f73e94ef9d252`; the log also carries lake's "repository has local changes" lines for the shared
  OAI package directory, which are not Lean diagnostics).
- **Diffs:** statements_v1_to_v2.diff (v1 → v2 rev 2, md5 `e4623af94b43c455008d29b3adc11a8f`) and
  statements_v2_rev1_to_rev2.diff (md5 `d8b553b459e26c520db105ba7d1e9e22`). The rev 1 diff is kept as
  statements_v1_to_v2_rev1.diff (`68ad5c58`).
- **Superseded drafts, never imported with BoundaryV2:** cnf-o's ClassNumberFormula.lean (`36ba4d75`, in the cnf copy
  only) and pv-o's BoundariesOfClassChallenges/PolyaVinogradov.lean (`a646519c`, in the pv copy only). Neither is in the
  main tree. cnf-o's collision question (KT_CNF item 0) is settled by its option (b): the statements are merged into one
  v2 challenge.

<<<end>>>
<<<item0cnf>>>
- **0(b) The class number formula statements (from KT_CNF item 0).**

@@CNFTAB@@
@@CNFFID@@  Docstring obligations (KT_CNF): the trust base lists every Mathlib definition used, including `dedekindZeta`,
  `Units.torsionOrder`, `DirichletCharacter.LFunction`, `Int.natAbs`, `NeZero`, the complex norm and the casts; `Real.log`
  only at arguments ≥ 5, or q ≥ 7; the credits are Dirichlet, Mathlib's residue formula and CN-1's factorisation; no
  internal name or path. BoundaryV2 rev 2's docstring carries all of these.
<<<end>>>
<<<item0pv>>>
- **0(c) The Pólya–Vinogradov statements (from KT_PV item 0).**

@@PVTAB@@
@@PVFID@@  Docstring obligations (KT_PV): the trust base adds `DirichletCharacter.IsPrimitive`, `riemannZeta`, `Finset.sum`
  and the casts ℤ → ZMod q and ℕ → ℤ; the credits are Pólya and Vinogradov (1918) and Gauss sums. BoundaryV2 rev 2's
  docstring carries these. Its trust base also lists the real power and `min`, for (P′) and (B*).
<<<end>>>
<<<item1u>>>
- **(P′), (B*) and (T)** have the must-contain set of (L) and (B).
- **(U′) = S5** now follows KT_CNF's manifest (1d below): no class sums, and no constant of T or of HCN. Revision 2's
  "(U) contains the last four and neither of the first two" was for v1's class-sum (U), and it is superseded.
<<<end>>>
<<<item1d>>>
### 1d. The CNF manifest (from KT_CNF item 1)

The supporting run is cnf/probe/ManifestCNF.lean (md5 `5e0abd2d795706790da9bd28da18295b`); its output ManifestCNF.out
(md5 `4c4b0051ff767e65d5833767d905094e`) passes on all five. The file:line references are to
BoundariesOfClass/ClassNumberFormula/, copied verbatim into the main tree (item 6).

@@CNFMAN@@
### 1e. The PV manifest (from KT_PV item 1)

The supporting run is pv/probe/ManifestPV.lean (md5 `d260751f798586f04f94b865e28af584`); its output ManifestPV.out
(md5 `c372f84cfe197d469b39f013d46384ad`) passes on all six.

@@PVMAN@@
<<<end>>>
<<<item1c>>>
- **CNF and PV (from KT_CNF and KT_PV 1c).** Every numeric fact in those closures is a Mathlib bracket
  (`Real.eulerMascheroniSeq'_six_lt_two_thirds`, `Real.pi_pos`, `Real.log_two_gt_d9`, `Real.log_two_lt_d9`,
  `Real.one_half_lt_eulerMascheroniSeq_six`), or follows from these by `linarith`, `nlinarith`, `norm_num` or `omega`
  (log 7 > 1.9365 and √7 > 2.6457 in PV). There is no `native_decide`, and no `decide` in the ClassNumberFormula,
  PolyaVinogradov or Primitivity sources.
<<<end>>>
<<<item2a>>>
- **2(a) Consistency with data.**
  - **The D(h) slack is measured against the CUMULATIVE maximum** max{d : h(-d) ≤ h}, because (B) and (B′) are stated for
    h(K) ≤ h (numerics/ratio_cumulative.py, md5 `f7d248bea1fde5ad49b0309c06af779c`; output md5
    `e44a12721c1e84a2e0a5154e329e26a3`; from hmax3.out `01d049d6`, complete by Watkins for h ≤ 100):
    - v1's D(h) (A = 100h/9): from 18.29 (h = 1) to a maximum of 63.17 (h = 93);
    - v2's D′(h) (A = 6h): from 6.98 (h = 2) to 18.29 (h = 1).
    Revision 2's "18.3 (h = 1) to 77.0 (h = 37)" was the per-h ratio of ratio_all_h.out, the wrong quantity for this
    slack (corrected 2026-10-23; SCOPE.md corrected the same way, pre-edit copy SCOPE_pre_v3.md).
  - The per-h statement is unchanged: max d/h² runs from 97 (h = 4) to 250 (h = 63) (numerics/ratio_all_h.out).
  - bb's independent C table (hcount.c 940dc42d) is the cross-check.
  - **calib_v2 rerun for rev 2** (PARI; numerics/calib_v2.gp md5 `5434ef796b4bafeee70080935f0811f4`, output
    calib_v2.out md5 `13a8003a01fb49fa8a5a2b08974c53ed`; the rev 1 run is kept as calib_v2_pre_rev2.{gp,out}). Over all
    fundamental D ≤ 3·10⁶:
    - (L′): min 3h log D/√D = 2.370 at D = 5923 (h = 7);
    - (P′): min 17h/D^{7/16} = 2.524 at D = 111763 (h = 24);
    - (U′): max πh/(√D(log D + 7/6)) = 0.490 at D = 311 (h = 19);
    - P4: max πh/(√D(½ log D + log(log D + 1/3) + 5/3)) = 0.558 at D = 18191 (h = 213); P5: 0.540, also at D = 18191.
      These agree with pv-o's pv_sanity.out;
    - (B′), (B*) and (T) with N ≤ 100: no violations;
    - (T) slack X_N / max{D : h ≤ N}: 4.05 (N = 1), 5.18, 5.23, 5.34 (N = 4), 4.85, 3.94 (N = 10), 4.12 (N = 20),
      3.62 (N = 100; the cumulative maximum is 2,383,747, h = 98).
  - CNF slack (KT_CNF 2(a)): max L(1)/(log D + 7/6) = 0.490 at D = 311; max L(1) - log D = -0.758 at D = 7.
<<<end>>>
<<<item2b_head>>>
- **2(b) Field-level tampers (K8).** These are refuted in Lean in `BoundariesOfClassNegControls`, using one shared
  parametric construction K_m = ℚ(√-m). **The shared module is `BoundariesOfClassNegControls.Fields`**
  (BoundariesOfClassNegControls/Fields.lean, md5 `ecf44fecc7125f40238cfbdd7b6b96be`, built; imports Mathlib,
  CN1.Foundations.Discr and CN1.Finite.Params only). Its exports:
  - `polyK m = X^2 + C (m : ℚ)`, with `polyK_irreducible` for `[NeZero m]` (Mathlib `X_pow_sub_C_irreducible_of_prime`);
  - `KField m := AdjoinRoot (polyK m)`, a `Field`, and for `[NeZero m]` a `NumberField` (`FiniteDimensional` from the
    power basis);
  - `finrank_KField : Module.finrank ℚ (KField m) = 2`;
  - `rootK m` and `rootK_sq : rootK m ^ 2 = -((m : ℕ) : KField m)`, and `exists_sq_eq_neg`;
  - `abs_discr_KField (hm : Squarefree m) : |(NumberField.discr (KField m) : ℝ)| = (CN1.Finite.dOf m : ℝ)`, through
    `CN1.Foundations.discr_eq` (CN1/Foundations/Discr.lean:56; `disc` = `dOf` by rfl);
  - `squarefree_7`, `_11`, `_23`, `_163`, `_427` (7·61) and `_2983` (19·157).
  pv-o's controls copy it verbatim (same md5 in the pv tree). cnf-o needs m = 7 and 23, pv-o m = 7 and 11; the lower
  bound tampers use m = 163, 427 and 2983. Each refutation applies an existing kernel-checked theorem to one K_m. That
  closure lives only in NegControls and never in a solution closure (item 3).

  **Lower-bound side** (ehc1-o):
<<<end>>>
<<<item2b_new>>>
  | (P′'') | (P′) with d ≥ 1000 → d ≥ 163 and 1/17 → 1/5 | m = 163: 163^{7/16}/5 = 1.857 > 1 = h, from 163⁷ > 5¹⁶ | `CN1.classNumber_eq_one_iff` |
  | (B*') | (B*) with max(1000, (17h)^{16/7}) → max(100, (5h)^{16/7}), at h = 1 | m = 163: max(100, 5^{16/7}) = 100 < 163, from 5¹⁶ < 100⁷ | `CN1.classNumber_eq_one_iff` |
  | (T'4) | X'_4 = 427 (h ≤ 4 ⇒ d < 427) | m = 427 (h = 2 ≤ 4) | `HCN.classNumber_eq_two_iff` |

  The values in the three new rows are COMPUTED in numerics/tight_new.out (md5 `5495e3ade12285433592f204ac9992e9`); each
  Lean refutation needs only the integer comparison shown.
<<<end>>>
<<<item2b_cnfpv>>>

  **CNF side (from KT_CNF 2(b)).**

@@CNFTAMP@@
@@CNFWIT@@
  **PV side (from KT_PV 2(b)).** pv-o's refutations are built in the pv copy, one module each under
  BoundariesOfClassNegControls/PolyaVinogradov/, on the shared Fields module (the stand-in FieldSeven is deleted).

@@PVTAMP@@
@@PVWIT@@
<<<end>>>
<<<item2c_new>>>
    | c' = 1/15 for (P′) | d = 1000, σ = 7/8 | R2, rational B: H(1000) = 1.28475 < 1000^{7/16}/15 = 1.36902 (true chain 1.28490) | — |
    | X'_4 = 8290 for (T) N = 4 | σ = 7/8 | rational B: H < 4 below d = 8299 (true chain crosses at 8296.3) | — |

    The best (P′) constant at d = 1000 is 1000^{7/16}/H = 15.98 (numerics/pprime_margin.out); 1/16 is derivable there
    with 0.1% to spare, and 1/17 is stated. (B*) is the exact inversion of (P′) and needs no control of its own.
    COMPUTED in numerics/tight_new.out.
<<<end>>>
<<<item2c_cnfpv>>>
  - **CNF tightness controls (from KT_CNF 2(c)).**

@@CNFTT@@
  - **PV tightness controls (from KT_PV 2(c)).**

@@PVTT@@
<<<end>>>
<<<item2d>>>
- **2(d) Per-statement margin table** (numerics/margin_table.py md5 `806d4df06dc121e40f2bfa8d25e0c5e6`, output
  margin_table.out md5 `dc39063fa5c10d714c98d8bccd56246e`; COMPUTED). Margin = (value of the chain actually proved, with
  the rational bracket set B and the rational data of the Lean instances) / (statement value) - 1. Loss = (the same chain
  with the true constants) / (the proved chain) - 1: the full rational-bracket loss. The rule asks margin ≥ about 3 × loss
  for statements not yet proved.

  | statement | margin | loss | ratio | status |
  |---|---|---|---|---|
  | T N = 1, X = 660 | 5.42e-3 | 1.10e-4 | 49 | PROVED (Thresholds.lean) |
  | T N = 2, X = 2210 | 1.69e-3 | 1.28e-4 | 13 | PROVED |
  | T N = 3, X = 4740 | 1.18e-3 | 1.34e-4 | 8.8 | PROVED |
  | T N = 4, X = 8310 | 6.96e-4 | 1.36e-4 | 5.1 | PROVED |
  | T N = 5, X = 13000 | 1.22e-3 | 1.38e-4 | 8.8 | PROVED |
  | T N = 10, X = 54500 | 7.49e-4 | 1.40e-4 | 5.3 | PROVED |
  | T N = 20, X = 241300 (solution side only) | 3.65e-4 | 1.42e-4 | 2.6 | PROVED |
  | T N = 100, X = 8.62e6 | 5.87e-4 | 1.41e-4 | 4.2 | PROVED |
  | T N = 1000, X = 1.605e9 | 5.65e-4 | 1.60e-4 | 3.5 | PROVED |
  | T N = 2000, X = 7.8e9 | 3.76e-4 | 1.91e-4 | 2.0 | PROVED |
  | T N = 5000, X = 6.32e10 | 3.16e-4 | 1.98e-4 | 1.6 | PROVED |
  | point 2e9 ⇒ 1101 | 1.74e-3 | 1.59e-4 | 11 | PROVED |
  | point 1.98e10 ⇒ 3007 | 9.51e-4 | 1.98e-4 | 4.8 | PROVED |
  | point 2⁴⁰ ⇒ 17450 | 3.82e-4 | 4.50e-4 | 0.8 | PROVED |
  | (P′), worst point d = 1000 | 6.36e-2 | 1.18e-4 | 540 | PENDING |
  | (L′) Part A, log d ∈ [8, 16], worst interval [11.25, 11.97] | 4.8e-5 (interval slack) | 1.4e-4 | 0.3 | PROVED (LprimeA.lean) |
  | (L′) pointwise, true chain | 3.5% (L = 8), 31% (L = 10), 63% (L = 16), 16% (L = 1000) | — | — | Part B numerics PROVED (LprimeBNum.lean, pieces 6–20%); gluing PENDING |
  | (B′) | ≥ 4.7% for h ≤ 10⁸, algebra on (L′) | 0 | — | PENDING (no numerics) |
  | (B*) | exact inversion of (P′) | 0 | — | PENDING (no numerics) |
  | S1–S5, P1–P6 | Mathlib brackets only (1c) | — | — | PROVED (cnf-o, pv-o) |

  Notes.
  - Every row below ratio 3 is already kernel-checked: the rational chain is exactly what `norm_num` checked, so its
    loss has already been paid and the statement holds. Rounding those X further outward would weaken proved theorems.
    They are flagged for bb and the lead; no change is made without the lead's word.
  - The large loss at 2⁴⁰ comes from rounding the rational data (r, s, e) to 8 digits, not from B. The Part A row
    measures the greedy interval plan's slack, not a bracket loss.
  - The pending statements, (P′), (B′) and (B*), have ratio ≥ 540 or no numerics at all. (L′) Part B's pieces have
    margins 6–20% against a loss of order 10⁻⁴.
<<<end>>>
<<<item3_intro>>>
The check runs over the constant closure of each lower-bound solution theorem: (L′), (P′), (B′), (B*) and the thirteen
(T) theorems. The eleven CNF and PV closures (S1–S5, P1–P6) have their own, stricter allowlist in 3(h).
<<<end>>>
<<<item3h>>>
**(h) The CNF and PV closures (from KT_CNF item 3 and KT_PV item 3).**

*From KT_CNF:*

@@CNF3@@
*From KT_PV:*

@@PV3@@
<<<end>>>
<<<item4>>>
- **For the CNF and PV statements (from KT_CNF item 4 and KT_PV item 4), the strong rule:** for each of S1–S5 and
  P1–P6, the closure contains **no constant of T at all, and no HCN constant**. That is, no OAI, PrimeNumberTheoremAnd,
  RellichKondrachov or HCN constant, not merely no edge from a non-real point. This covers (U′) = S5, and it is stronger
  than revision 2's "for (U) the edge set is empty", which it replaces. Supporting evidence (not the audit):
  ManifestCNF.out and ManifestPV.out report 0 constants from OAI/PNT+/RK/HCN modules for all eleven.
<<<end>>>
<<<item5>>>
**Controls from KT_CNF item 5.** C-CNF6 and C-CNF7 become origin checks (pv-o's finding below); C-CNF8 is reworded for
the merged challenge; the rest is verbatim.

@@CNFCTL@@
**Controls from KT_PV item 5.** C-PV7 is reworded for the merged challenge; C-PV6's "challenge module" is the merged
BoundaryV2.lean. The rest is verbatim, including pv-o's PRE-RUN column, which is evidence only (K12).

@@PVCTL@@
@@PVC6@@
**Controls for the new lower-bound statements.**

| # | control | expected |
|---|---|---|
| C13 | the (P′''), (B*') and (T'4) negations of 2(b) | BUILD PASS (they are theorems) |
| C14 | Comparator against the challenge with (P′''), (B*'), (T'4), and the 2(c) values c' = 1/15 and X'_4 = 8290, substituted | Comparator REJECT, statement mismatch, for each |
<<<end>>>
<<<item6>>>
**Additions for the merged package.**
- **The CNF and PV modules are copied verbatim** into the main tree (merge_cnf_pv_md5s.txt, md5
  `802d48dab9b93d96ff841481f6f79832`): ClassNumberFormula.{Invariants, CharSum, LOne, LOneEven, Residue, Main, MainEven}
  from the cnf copy, and PolyaVinogradov.{GaussSum, Geometric, Main, HalfLog, ClassNumber} and
  Primitivity.{Criterion, Kronecker, Field} from the pv copy. All fifteen md5s equal CNF_FACTS §3 and PV_FACTS §3
  (PV_FACTS `552a8169`). Primitivity/Field.lean is `c0a903909ddbafb22ca7f89d6eda823c`; its last change from `986f22fe`
  is docstring-only (PV_FACTS). pv-o's duplicate CNF copies are not used, and the superseded
  challenge drafts are not copied.
- **They build in the main tree:** five dependency-ordered groups of at most 4 modules, all exit 0, 242 s
  (build_merge1.log, md5 `82f83bc61d0162537f9de311e66d2987`; script build_merge.sh).
- Each root is declared once: `classNumber_le_sharp` only at ClassNumberFormula/Main.lean:147. The solution main
  (Phase 2b, not yet written) imports ClassNumberFormula.Main, PolyaVinogradov.ClassNumber and Primitivity.Field and
  re-declares nothing.
- **From KT_CNF item 6:** bb rebuilds ClassNumberFormula.{CharSum, LOne, Invariants, Residue, Main} (and the side modules
  LOneEven, MainEven) from the md5s in CNF_FACTS §3; reruns ManifestCNF and the closure walk; reruns C-CNF1 to C-CNF9;
  reruns numerics/cnf_sanity.gp and cnf_even.gp.
- **From KT_PV item 6:** bb rebuilds PolyaVinogradov/* and Primitivity/* from the md5s in PV_FACTS §3, on top of cnf-o's
  five files; reruns ManifestPV and the closure walk; reruns C-PV1 to C-PV8; reruns numerics/pv_constants.py,
  pv_sanity.gp and pv_tampers.gp.
- **For rev 2:** bb reruns numerics/calib_v2.gp, margin_table.py, tight_new.py and ratio_cumulative.py, and runs
  Comparator on the pinned BoundaryV2.lean (`9ceeb7b5`) under both kernels, for all 28 declarations.
<<<end>>>
<<<stop>>>
**STOP additions (from KT_CNF and KT_PV):**
- any edit to BoundaryV2.lean after the freeze (this covers S1–S5 and P1–P6);
- any change to the module sets of 3(h);
- any CN1 module entering S1's, S2's, P1's, P2's or P3's closure; any ClassNumberFormula module entering P1's closure;
- any `classSum`, HCN or OAI constant in S5's, P4's or P5's closure;
- importing the superseded ClassNumberFormula.lean or PolyaVinogradov.lean drafts anywhere in the main tree.
<<<end>>>
<<<delta>>>

## Delta from revision 2 (revision 3)

| item | change |
|---|---|
| header | revision 3 status; KT_CNF v1 and KT_PV v1 r2 folded in |
| 0 | statements v2 rev 2 (`9ceeb7b5`, 28 theorems); 0(b) CNF and 0(c) PV fidelity, verbatim |
| 1 | (P′), (B*) and (T) manifests; (U′) = S5 follows KT_CNF; 1d CNF and 1e PV manifests; 1c for CNF/PV |
| 2(a) | D(h) slack against the cumulative maximum (18.29 to 63.17 for v1; 6.98 to 18.29 for v2); calib_v2 rerun |
| 2(b) | the shared K_m module named (`BoundariesOfClassNegControls.Fields`, `ecf44fec`); tampers (P′''), (B*'), (T'4); CNF and PV tampers |
| 2(c) | tightness controls for (P′) and N = 4; CNF and PV tightness controls |
| 2(d) | the per-statement margin table |
| 3 | the scope of 3(a)–(g) restated; 3(h) CNF and PV allowlists and per-declaration module sets |
| 4 | the strong rule for S1–S5 and P1–P6 |
| 5 | C-CNF1–9 (C-CNF7, C-CNF8 reworded), C-PV1–8 (C-PV7 reworded), C13, C14 |
| 6 | the verbatim copies, their build, and the replay additions |
| STOP | the KT_CNF and KT_PV additions |
<<<end>>>

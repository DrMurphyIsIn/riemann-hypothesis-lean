# KT-EHC1 v2 (DRAFT, revision 5, ehc1-o's part; for bb's delta review; not in force)

This is the kill test for EHC-1, the explicit two-sided bounds and the class number boundary. Drafted by ehc1-o on
2026-10-23, as a delta on KT-EHC1 v1 (ce9d6be4) under bb's REVIEW_EHC1_PHASE1.md (24e7c863).

**IN FORCE (2026-10-25).** The user approved the counted run ("Approve the counted run", in answer to the lead's question), after bb's PASS (REVIEW_EHC1_V2 Add.8 1a721c82 and Add.9 c8fb3cde: nothing changed since dry3c). The counted command is exactly `run_kt.sh 7aeb5c3272939560aadb75bc846fb44f specs_ch3 bb696ba486aedf1660286798cf519b2a ehc1/lean 560fbda356eba90d77d10931292ab47a counted1 ehc1/lean/BoundariesOfClassChallenges/BoundaryV2.lean fc55db128ee8596029634ec52e9dea15`, followed by bb's item-6 replay. The previous file is KT_EHC1_v2_pre_inforce.md.

**Status (revision 5, harness v3.3, 2026-10-25).** Phase 2b (the challenge-named solution) is built, and the lake-free Comparator of 5(e) is integrated. dry3c, in counted-mode configuration, passed end to end under manifest 7aeb5c3272939560aadb75bc846fb44f, with Comparator under both kernels. The previous file is KT_EHC1_v2_pre_rev5r8.md. Not in force: bb's delta review, then the user's separate approval for counted runs.

**Status (revision 5, harness v3.2, 2026-10-24).** bb's Add.6 (H1-r1 to H1-r3) is answered by item 5's "Harness version 3.2" block; dry2c passed end to end under manifest 99bb3545dfed2f91def523c98c5aed4b. The previous file is KT_EHC1_v2_pre_rev5r7.md. Not in force: bb's delta review, Phase 2b, dry3 in counted mode, then the user's separate approval for counted runs.

**Status (revision 5, harness v3.1, 2026-10-24).** bb's Add.5 (H1-H5) is answered by item 5's "Harness version 3.1" block, approved as a fix plan by the user (through bb); dry2b passed end to end under manifest ac51a1aab8395cad36749632d608d5bd. The previous file is KT_EHC1_v2_pre_rev5r6.md. Not in force: bb's delta review, Phase 2b, dry3 in counted mode, then the user's separate approval for counted runs.

**Status (revision 5, harness v3, 2026-10-24).** bb's Add.3 found V3 PARTIAL and V4 NOT CLOSED (G1-G6). The lead's answer is item 5's "Harness version 3" block; the previous file is KT_EHC1_v2_pre_rev5r5.md. Not in force: it waits for bb's delta review, a dry run passing end to end under the final harness manifest, and the user's approval for counted runs.

**Status (revision 5, complete, 2026-10-24).** The lead has merged V2, V3, V4, K-L6 and K-L9 into item 5 ("The pinned audit harness"); the previous file is KT_EHC1_v2_pre_rev5r4.md (`b5bd66c7`). This is the complete revision 5 for bb's final delta. It is not in force until bb passes it and the user approves it for counted runs.

**Status (revision 5, 2026-10-24).** Revision 4 (`2dd0f9be`) is kept as KT_EHC1_v2_pre_rev5.md. Revision 5 answers
bb's REVIEW_EHC1_V2.md (`4277a33086902918d97e345f4963a8bc`), whose verdict was: statements PASS, routes and margins
PASS, KT rev 4 NOT READY (V1-V8). This file carries ehc1-o's part: V1, V5, V6, V7 (lower-bound side), V8, the statement
delta and the lows listed in the delta table at the end. V2, V3 and V4 (the audit profile, the pinning of the audit
code, the kill gates) are telperion-o's, and the CNF/PV controls of V7 are cnf-o's and pv-o's; the lead merges them.

**Status (revision 4, 2026-10-23 night).** Revision 3 (`8760844e`) is kept as KT_EHC1_v2_pre_rev4.md. Revision 4
adds, on the lead's instruction:
- the lead's decision on the margin rows below 3× (2(d));
- telperion-o's two dry-run findings (TELPERION_MAP.md `55d7ee5e` §1.1b): the 1b must-contain sets now name the R2
  remainder actually used, and 3(d)'s outside allowlist lists the four HCN constants found;
- the item-5 audit tool: telperion-o's closure_audit KT profile with its duplicate-declaration scan (5(a), 5(b));
- the N1 threshold generator (numerics, generator provenance only; 2(d));
- statuses: (L′), (P′), (B′) and (B*) are now built in `dOf m` form.

**Status (revision 3, 2026-10-23 night).**
- Revision 2 (`4d0c6bb0`, kept as KT_EHC1_v2_pre_rev3.md) had K2–K7, K9, K10, S1–S8, bb's early comments, and K1 and K8
  filled against statements v2 rev 1 (`7e44b336`, kept as ../BoundaryV2_pre_rev2.lean).
- **Revision 3 is against statements v2 rev 2**, BoundariesOfClassChallenges/BoundaryV2.lean, md5
  `9ceeb7b5def361180d46664ba47aa6b6`, 28 theorems: rev 1's fifteen, plus (P′), (B*), the N = 4 threshold, cnf-o's four
  class number formula statements and pv-o's six Pólya–Vinogradov statements.
- **Folded in:** cnf-o's KT_CNF v1 (`ed1ebf48ed19c302b0342d94677b85b0`) and pv-o's KT_PV v1 revision 2
  (`8cc3987c97f277da4c22fe6000edf3ff` = revision 2 `4d6a85f8` plus the lead's C-PV6 correction paragraph, pre-edit copy KT_PV_v1_pre_r3.md; its revision 1 is KT_PV_v1_pre_r2.md, `c574bfc4`). Their tables are copied verbatim into items 0–6
  and the STOP rule, marked "(from KT_CNF)" and "(from KT_PV)". The rewordings are C-CNF7, C-CNF8 and C-PV7, which now
  refer to the merged challenge, and C1, C-CNF6 and C-CNF7, which become origin checks (item 5).
- **pv-o's finding on dupImport (KT_PV C-PV6), CORRECTED in revision 5 (bb V1, verified by bb in the toolchain source,
  Environment.lean:2340-2344).** At this pin, importing two modules that declare the same name with the SAME type does
  not fail. `finalizeImport` replaces the constant-map entry with the LATER import, while `const2ModIdx.insertIfNew`
  keeps the FIRST module. So `env.find?`, the kernel environment, the closure walk and lean4export hold the LAST copy,
  while `getModuleIdxFor?` (the origin check) and `collectAxioms` (`#print axioms`) report the FIRST. Different types
  are refused ("environment already contains"). Revision 3's "the first import wins" described the diagnostics, not
  the environment. **The solution-first order is the dangerous one:** the environment holds the challenge's `sorry`
  terms while the origin check and `#print axioms` look clean (pv-o's CPV6DiagRev). The origin check alone misses that
  case; item 5(b) and C1a/C1b register both orders.
  CITED-READ (ehc1-o read pv-o's outputs, not reproduced, since the hard rule forbids such imports outside a control):
  pv/controls/CPV6Diag.out, with the challenge imported first, gives module of origin BoundariesOfClassChallenges.PolyaVinogradov
  and `sorryAx` for `norm_sum_le_of_isPrimitive` and `classNumber_le_half_log`; CPV6DiagRev.out, solution first,
  gives the solution modules and the standard three axioms.
- **The shared K_m module is named:** `BoundariesOfClassNegControls.Fields` (item 2(b)).
- New in this revision: the D(h) slack against the cumulative maximum (2(a)), the calib_v2 rerun (2(a)), K8 tampers and
  K1 tightness controls for the new statements (2(b), 2(c)), and the per-statement margin table (2(d)).

**Force.** This draft has no force until bb has reviewed it and the lead or the user has approved it.
- No Comparator, control or closure result counts before then (K12).
- The Lean files written so far are preparatory and count for nothing until then (confirmed by the lead).

Not RH work. conjecture1_proved = False. Nothing leaves the team without the user's word.

**Naming.**
- Public repository (planned): DrMurphyIsIn/boundaries-of-class.
- Lean libraries: `BoundariesOfClass` (solution), `BoundariesOfClassChallenges` (challenge) and
  `BoundariesOfClassNegControls` (controls).
- These replace v1's `EHC` and `EHCChallenges`.
- Vendored libraries: `CN1`, `HCN` and `HCNChallenges`, byte-identical to tenth-discriminant v1.2.0 `hcn/formalization/`
  (vendor_md5s.txt: 76 files, 0 mismatches against the tag's git blobs).
- Line numbers below are in the vendored v1.2.0 files. Where bb cited the internal tree, both are given.

## 0. Statement fidelity

**Statements v2 rev 3** (revision 5) are BoundariesOfClassChallenges/BoundaryV2.lean, md5
`fc55db128ee8596029634ec52e9dea15`: 28 theorems, Mathlib only. Rev 3 differs from rev 2 (`9ceeb7b5`, bb PASS, kept as
../BoundaryV2_pre_rev3.lean) in two places, both for bb (statements_v2_rev2_to_rev3.diff,
`8bc00d17b8e025de6df927def3585cd8`):
- **S4 is now `∃!`** and is renamed `existsUnique_LFunction_factorisation` (bb's optional recommendation, Q2): the
  uniqueness the docstrings assert is now a compared statement. The rename keeps cnf-o's `exists_LFunction_factorisation`
  as a solution-side lemma, so no root is re-declared. Feasibility: probe/S4Unique.lean (`50b8be15`) derives the `∃!`
  form from cnf-o's existence and pv-o's `Primitivity.eq_of_LFunction_eq` with `riemannZeta_ne_zero_of_one_lt_re`.
- **Docstrings only** (bb lows S1, S2, S4, S5, S7): the full list of log arguments; the trust base adds `Complex.re`,
  the trivial character `1`, `ExistsUnique`, the cast ℕ → K, natural powers and the field operations; the superseded
  drafts are described without naming files outside the tree; the PV credit names Stoll (Gauss sums) and Loeffler (the
  DFT on ZMod N and the Fourier formula for primitive characters). No other theorem text changes.
Rev 2's description follows; its S4 line now reads `∃!`.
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
- **Compile (rev 3, bb S8):** compile_challenge.sh writes BoundaryV2_compile.log with the file's md5, the exact command,
  the date, the free disk, the full output and the exit code; the expected result is exit 0, exactly 28 `sorry`
  warnings and no other Lean diagnostic (lake's "repository has local changes" lines for the shared OAI package
  directory are not Lean diagnostics). The log's md5 is sent with this revision. The rev 2 log is kept as
  BoundaryV2_compile_rev2.log (`617c5806`).
- **Diffs:** statements_v1_to_v2.diff (v1 → v2 rev 2, md5 `e4623af94b43c455008d29b3adc11a8f`) and
  statements_v2_rev1_to_rev2.diff (md5 `d8b553b459e26c520db105ba7d1e9e22`). The rev 1 diff is kept as
  statements_v1_to_v2_rev1.diff (`68ad5c58`).
- **Superseded drafts, never imported with BoundaryV2:** cnf-o's ClassNumberFormula.lean (`36ba4d75`, in the cnf copy
  only) and pv-o's BoundariesOfClassChallenges/PolyaVinogradov.lean (`a646519c`, in the pv copy only). Neither is in the
  main tree.
- **Version 1 is archived (bb S6).** Boundary.lean (`714363e8`) is moved out of the `BoundariesOfClassChallenges`
  lean_lib to lean/v1/Boundary.lean, in namespace `BoundariesOfClassV1`, with an archive paragraph (now
  `be71724166f226588f849caf62d1207a`; the namespace and that paragraph are the only changes). Its stale build outputs
  (.olean, .ilean, .trace, .c) are moved to ehc1/v1_build_artifacts/, so `import
  BoundariesOfClassChallenges.Boundary` no longer resolves. No module imported it. cnf-o's collision question (KT_CNF item 0) is settled by its option (b): the statements are merged into one
  v2 challenge.

Version 1 is archived (above) and can no longer share a library with v2. The v1 items below are kept for the record;
bb's v1 PASS covers the vocabulary, and bb's v2 review passed the v2 statements.

- **The challenge file** (bb K-L8). BoundariesOfClassChallenges/BoundaryV2.lean, with its 28 statements. Its md5 is
  pinned in the Comparator config and in REPORT. Any edit to it after the freeze is a STOP (K5).
- **Allowed difference from bb's reviewed `dda1fa56`.** Only the module docstring and the namespace line `EHC` →
  `BoundariesOfClass`. Reconstructing the v1 namespace gives md5 `dda1fa56` exactly (Boundary_v1_reconstructed.lean).
- **v2 constants.** If the v2 constants change the statements, item 0 is re-reviewed in full.
- **bb's v2 lows S1-S8 (revision 5).** S1 (log arguments), S2 and S3 (uniqueness: now compared by S4's `∃!`), S4 (trust
  base), S5 (superseded drafts), S6 (v1 archived), S7 (Stoll and Loeffler credited) and S8 (compile log with command
  and exit code) are done, as described above.
- **Docstring obligations** (bb's v1 S1–S8). Each must hold in the challenge docstring before freezing:
  - S1: `log` is applied to quantities ≥ 2981, ≥ 100/9 and ≥ 2 log(100/9) = 4.816.
  - S3: the c1 evidence is quoted as the cos form (0.18374 at L = 8) and the rational Lean form (0.18343). The c2
    evidence is 1.1580 (exact) and 1.1597 (rational brackets); never 0.18354 or 1.1639.
  - S4: the compile output of the frozen challenge is saved next to its md5 and shows exactly three `sorry` warnings
    (v1). For v2 rev 2: exactly 28 `sorry` warnings and no other Lean diagnostic (BoundaryV2_compile.log).
  - S5: only (U) is labelled "no zero-free region used". (L) is not called conditional.
  - S6: the trust base lists abs, max, real division and the casts ℤ → ℝ, ℕ → ℝ.
  - S7: "stronger than the brief" applies to (B) only.
  - S8: Chowla–Selberg is credited, as tenth-discriminant does (S. Chowla and A. Selberg; the thread credits).
  - S10: no internal path or name.
- **0(b) The class number formula statements (from KT_CNF item 0).**

| # | declaration | statement |
|---|---|---|
| S1 | `BoundariesOfClass.norm_LFunction_one_le` | ‖L(1, χ)‖ ≤ log q + 7/6, for every χ ≠ 1 of level q ≥ 7 |
| S2 | `BoundariesOfClass.LFunction_one_eq_general` | L(1, χ) = 2πh/(w√d), for every χ of level d with ζ_K = ζ·L(·, χ) on Re s > 1 |
| S3 | `BoundariesOfClass.LFunction_one_eq` | the same with w = 2: L(1, χ) = πh/√d, for d ≥ 5 |
| S4 | `BoundariesOfClass.existsUnique_LFunction_factorisation` | (revision 5: `∃!`) exactly one such χ exists (non-vacuity of S2 and S3, and uniqueness), compared as a challenge declaration |
| S5 | `BoundariesOfClass.classNumber_le_sharp` | (U′) h ≤ (1/π)√d(log d + 7/6), for d ≥ 5; the v2 headline upper bound |

**The fidelity question for bb (the lead's (a)).** The character is characterised by the factorisation ζ_K = ζ·L(·, χ)
on Re s > 1, because the Kronecker character is not a Mathlib definition. Three questions for bb:
- (i) **Can hχ be satisfied by a wrong χ?** No: L-series coefficients are unique, so hχ determines χ(n) for every n.
  S2 and S3 do not need it. Revision 5 (bb S3): the uniqueness is proved in Lean on the solution side
  (`Primitivity.eq_of_LFunction_eq`, used by P6) and is now also a compared statement, S4's `∃!`.
- (ii) **Can hχ be satisfied by χ = 1, which would make L(1, χ) a junk value?** No. The solution proves this:
  `ne_one_of_factorisation` (Residue.lean:40). It is a lemma in the closure, not part of the statement.
- (iii) **Can hχ be satisfied at all?** Yes, by S4, which is compared.

**Docstring obligations**, to be checked before the freeze:
- the trust base lists every Mathlib definition used, including `dedekindZeta`, `Units.torsionOrder`,
  `DirichletCharacter.LFunction`, `Int.natAbs`, `NeZero`, the complex norm and the four casts;
- `Real.log` is applied only to arguments ≥ 5, or q ≥ 7;
- the credits are Dirichlet, Mathlib's residue formula, and CN-1's factorisation (tenth-discriminant);
- there is no internal name or path. A grep for bb, lead, EHC, KT, Arda, Telperion, the internal tree and agent names is clean.
  Docstring obligations (KT_CNF): the trust base lists every Mathlib definition used, including `dedekindZeta`,
  `Units.torsionOrder`, `DirichletCharacter.LFunction`, `Int.natAbs`, `NeZero`, the complex norm and the casts; `Real.log`
  only at arguments ≥ 5, or q ≥ 7; the credits are Dirichlet, Mathlib's residue formula and CN-1's factorisation; no
  internal name or path. BoundaryV2 rev 2's docstring carries all of these.
- **0(c) The Pólya–Vinogradov statements (from KT_PV item 0).**

| # | declaration | statement |
|---|---|---|
| P1 | `BoundariesOfClass.norm_sum_le_of_isPrimitive` | (PV) primitive χ of level q > 1, M ∈ ℤ, N ∈ ℕ: ‖Σ_{0≤n<N} χ(M+n)‖ ≤ √q (log q + 1/3) |
| P2 | `BoundariesOfClass.norm_LFunction_one_le_of_isPrimitive` | (L½) primitive χ of level q ≥ 7: ‖L(1, χ)‖ ≤ ½ log q + log(log q + 1/3) + 5/3 |
| P3 | `BoundariesOfClass.norm_LFunction_one_le_loglog` | (L½′) the same with ½ log q + log log q + 2 |
| P4 | `BoundariesOfClass.classNumber_le_half_log` | (U″) d = \|disc K\| ≥ 5: h ≤ (1/π)√d(½ log d + log(log d + 1/3) + 5/3); the headline upper bound if PV lands |
| P5 | `BoundariesOfClass.classNumber_le_loglog` | (U″′) d ≥ 5: h ≤ (1/π)√d(½ log d + log log d + 2) |
| P6 | `BoundariesOfClass.isPrimitive_of_factorisation` | K = ℚ(√-m): every χ of level \|disc K\| with ζ_K = ζ·L(·, χ) on Re s > 1 is primitive |

**Fidelity notes for bb:**
- **P1's interval** is M ≤ n < M + N, with M any integer. The hypothesis 1 < q is necessary: the trivial character of
  level 1 is primitive and its interval sums are unbounded.
- **Primitivity** in P1–P3 is Mathlib's `DirichletCharacter.IsPrimitive` (conductor = level). No CN-1 definition
  appears in any statement.
- **P4 and P5** have binders identical to cnf-o's S5 (`classNumber_le_sharp`); only the right-hand side differs.
- **P6** has binders identical to cnf-o's S2 (`LFunction_one_eq_general`). It also answers cnf-o's fidelity question
  (i), "can hχ be satisfied by a wrong χ?", in Lean. The solution proves that hχ forces χ = χ_{−d}
  (`Primitivity.eq_of_LFunction_eq`, by L-series coefficient uniqueness).
- **No junk values.** Every `Real.log` is applied to q ≥ 2, d ≥ 5, or log q ≥ log 7 > 1.

**Docstring obligations**, to be checked before the freeze:
- the trust base lists `DirichletCharacter`, `IsPrimitive`, `LFunction`, `dedekindZeta`, `riemannZeta` (P6),
  `classNumber`, `discr`, `Module.finrank`, `Squarefree`, `Real.sqrt`, `Real.log`, `Real.pi`, `abs`, `Int.natAbs` and
  `NeZero` (P6), the complex norm, real division and the casts ℤ → ZMod q, ℕ → ℤ, ℕ → ℝ and ℤ → ℝ;
- the credits: Pólya and Vinogradov (1918); Gauss sums; Dirichlet (the class number formula); Mathlib's Gauss sums
  (M. Stoll) and the discrete Fourier transform on ZMod N (D. Loeffler); CN-1's factorisation (tenth-discriminant);
- there is no internal name or path. A grep for bb, lead, EHC, KT, Arda, Telperion, the internal tree and agent names is clean.
  Docstring obligations (KT_PV): the trust base adds `DirichletCharacter.IsPrimitive`, `riemannZeta`, `Finset.sum`
  and the casts ℤ → ZMod q and ℕ → ℤ; the credits are Pólya and Vinogradov (1918) and Gauss sums. BoundaryV2 rev 2's
  docstring carries these. Its trust base also lists the real power and `min`, for (P′) and (B*).
- **Comparator dry run (S9).** Elaborate the 28 statements in the solution environment early, with
  `NumberField.discr` written in full.

## 1. Proof labels and the SCOPE manifest (K9)

Every analytic step carries exactly one label:
- PROVED (vendored v1.2.0, with file:line);
- NEW (with its BoundariesOfClass declaration);
- CITED (Mathlib, with name).

### 1a. NEW steps that v1 left unlabelled

These are now named, with their Phase 2a declarations (the v1 class-sum steps; most are not in the v2 closures):

| step | declaration |
|---|---|
| c ≥ 3π/4 from a ≤ (2/3)√d | `BoundariesOfClass.CS.kappaC_le_kap`, first half. NEW; `HCN.CSAux.one_eighth_le_cst` (HCN/CS/Mono.lean) states only 1/8 ≤ c, bb R2 |
| κ_c ≤ κ (x ↦ x/(1-x)² monotone) | `kappaC_le_kap`, `Numerics.div_one_sub_sq_mono` |
| 8^{-δ}4^δ = 2^{-δ} ≤ 1, as 2^{σ-1/2} ≤ √2 | `Assembly.re_class_ge_minus` |
| a^δ ≤ e^{1/2}, as a^{σ-1} ≤ (√d)^{σ-1} and (√d)^δ = √e | `re_class_ge_plus`, `classNumber_le_explicit` |
| Γ(1+2δ) ≤ 1 | `Analytic.Gamma_le_one_of_mem_Icc` |
| Γ(1+δ) ≥ 1/(1+δ), via Γ ≥ 1 on [2, ∞) | `one_le_Gamma_of_two_le`, `Gamma_ratio_plus_le` |
| 2^δ ≤ 1 + δ | Mathlib `rpow_one_add_le_one_add_mul_self`, in `classNumber_le_explicit` |
| log 2981 > 8 | `Assembly.eight_lt_log` |

**1a′. The v2 NEW steps (revision 5, bb V8).** Every one is built with 0 `sorry`, in dOf form. SCOPE v4 §2
(SCOPE.md `4924b4018806c3965efd2221e22f15ac`) carries the full labelled route; file:line is in BoundariesOfClass/.

| step | declaration (file:line) |
|---|---|
| per-class Bernoulli floor | `Analytic.floor_le` (Analytic/Floor.lean:26); `kappa_nonneg` (:89), `rpow_neg_mul_kappa_mono` (:95) |
| R2: the exact K_{1/2} kernel bound (NEW mathematics, bb re-derived it) | `CS.integral_exp_neg_sq_sub_div` (CS/BesselHalf.lean:95), `integral_rpow_neg_half_exp` (:165), `kernF_symm` (:217), `integral_rpow_kernF_symm` (:225), `integral_rpow_kernF_le` (:280) |
| R2: the remainder | `CS.norm_I_ofReal_le_half` (CS/RemainderHalf.lean:31), `norm_T_le_half` (:56), `norm_tsum_T_le_half` (:119), `norm_Eg_ofReal_le_half` (:137), `norm_Eg_ofReal_le_half_max` (:179) |
| the class sum with every class at its floor | `Assembly.LFunction_ofReal_re_nonneg` (Assembly/FloorSum.lean:111), `classSum_core` (:222), `re_class_ge_floor_half` (:280), `re_class_ge_principal_half` (:308), `classSum_floor_half` (:325) |
| Γ(7/8) ≥ 1.0861 (Bohr–Mollerup, n = 16); κ(3π/2) bracket | `Numerics.gamma_seven_eighths_ge` (Numerics/SevenEighths.lean:33), `kappa_three_pi_div_two_le` (:81) |
| the threshold engine at 7/8 | `Numerics.lt_classNumber_of_bounds_real` (:101), `lt_classNumber_of_bounds` (:228); instances in Numerics/Thresholds.lean |
| (L′) Part A | `Numerics.third_sqrt_div_log_le_A` (Numerics/LprimeA.lean:330), `exp_nat_add_div_ge` (:22), `exp_one_div_64_le` (:32) |
| (L′) Part B: ζ and Γ lemmas, the rational inequality | `Numerics.one_add_half_div_le_riemannZeta` (Numerics/LprimeB.lean:29), `sub_one_le_Gamma` (:48), `one_le_Gamma_of_le_one` (:74), `third_sqrt_div_log_le_B` (:144); `lprimeB_numeric` (Numerics/LprimeBNum.lean:65), `TB_le` (:34), `kapB_le` (:32); `Analytic.Gamma_ratio_le_tan` (Analytic/GammaNearOne.lean:224), `sin_div_mul_cos_le` (:245); `CS.coeffR_one_le_minus_tan` (CS/RealSigma.lean:225); `Analytic.riemannZeta_ofReal_bracket` (Analytic/ZetaNearOne.lean:27), `riemannZeta_ofReal_re_neg` (:36); `Assembly.rpow_div_log` (Assembly/Common.lean:37) |
| (P′): head and tail | `Numerics.rpow_le_classNumber` (Numerics/PowerBound.lean:153), `rpow_lt_classNumber_tail` (:39), `head_step`, `rpow_div_le_of_pow_le` |
| (L′), (B′), (B*) in dOf form | `Assembly.classNumber_ge_third` (Assembly/Version2.lean:29), `dOf_le_cutoff_v2` (:39), `dOf_le_cutoff_star` (:71); `Assembly.exp_le_of_exp_le_mul` (Assembly/Cutoff.lean:30) |
| the CNF and PV lemmas | labelled in cnf/CNF_FACTS.md §2 (`a59e56209653636a7d1303ea7c18d675`; §2 identical to `61080dc0`, bb V8-r) and pv/PV_FACTS.md §2 (`7780c7c34abd6b85fad31d4d004f3ad7; §2 identical to `552a8169`, pre-edit copy pv/PV_FACTS_pre_lead_relabel.md`), adopted by md5 in SCOPE v4 §3, §4 |

**Which manifest STOP (iii) uses (revision 5, bb V8):** for the lower-bound statements, 1b and 1a′; for S1–S5, 1b(i)
with CNF_FACTS §2 as the label source; for P1–P6, 1b(ii) with PV_FACTS §2 (SCOPE v4 §5). If CNF_FACTS or PV_FACTS
changes, the md5 here and in SCOPE v4 is re-pinned before the counted run.

### 1b. The manifest

The manifest is a table from each SCOPE item to the declaration that carries it. It is checked against the closure:
each listed declaration must be in the closure of the theorem it serves.

Must-contain sets, checked by the audit:
- **(L) and (B):**
  - `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re`;
  - `CN1.CS.eq_at_ofReal_of_differentiableOn_sdiff` (Continuation.lean:132);
  - `HCN.Epstein.exists_classReps` (ClassPartition.lean:523);
  - `HCN.CS.CS_main_general` (GeneralCS.lean:164);
  - `CN1.Epstein.dedekindZeta_eq_riemannZeta_mul_LFunction` (Factorization.lean:86);
  - `CN1.LFunction_ofReal_re_pos_of_seven_eighths_lt` (Positivity.lean:152, the one edge into T);
  - **the R2 route** (revision 4; revision 3's `HCN.CSAux.norm_tsum_T_le` (Remainder.lean:117) is ABSENT from every
    v2 closure, telperion-o's finding (i)):
    - `BoundariesOfClass.CS.integral_rpow_kernF_le` (CS/BesselHalf.lean; the exact K_{1/2} kernel bound);
    - `BoundariesOfClass.CS.norm_tsum_T_le_half` (CS/RemainderHalf.lean:119);
    - `BoundariesOfClass.CS.norm_Eg_ofReal_le_half_max` (the remainder uniformly up to a_max = (2/3)√d);
    - `BoundariesOfClass.Analytic.floor_le` (the per-class Bernoulli floor);
    - `BoundariesOfClass.Assembly.classSum_floor_half` (the class sum with every class at its floor);
    - `BoundariesOfClass.Assembly.re_class_ge_principal_half` (the principal class at a = 1);
    - `BoundariesOfClass.Numerics.lt_classNumber_of_bounds_real` (the threshold engine at σ = 7/8).
  - Supporting evidence (not the audit): probe/ClosureR2.lean (md5 `d5fb3640fa80156f51660560fa3b2d5d`), output
    ClosureR2.out (`dfe0049cd58fe43397e960624cb3a3bb`), a plain walk over the closures of `classNumber_ge_third`,
    `rpow_le_classNumber`, `dOf_le_cutoff_v2`, `dOf_le_cutoff_star` and the (T) theorems `le_one` and `two_pow_forty`.
    All of the above are present in all six (127,774 to 127,991 constants). Absent from all six: `HCN.CSAux.norm_tsum_T_le`
    and the R1 constants `BoundariesOfClass.CS.norm_tsum_T_le_lam` and `BoundariesOfClass.Assembly.classSum_floor`.
    `HCN.CSAux.norm_T_le` (the per-term kernel bound) is present, through RemainderHalf.
- **(P′), (B*) and (T)** have the must-contain set of (L) and (B). (P′)'s and the thresholds' closures do not need
  `Analytic`'s σ-generic Γ brackets, so those are not listed.
- **(U′) = S5** now follows KT_CNF's manifest (1b(i) below): no class sums, and no constant of T or of HCN. Revision 2's
  "(U) contains the last four and neither of the first two" was for v1's class-sum (U), and it is superseded.
- **The principal class has a = 1.** PROVED inside `exists_classReps`: ClassPartition.lean:527 in v1.2.0 (internal tree
  :529), conjunct `(J 1 = ⊤ ∧ A 1 = 1 ∧ B 1 = 0 ∧ C 1 = 1)`. It is used in `Assembly.classSum_lt_zero` (`hone`).

### 1b(i). The CNF manifest (from KT_CNF item 1)

Label source (restored, revision 5): every step of the CNF route is labelled PROVED (CN-1 v1.2.0, file:line), CITED
(Mathlib) or NEW (a BoundariesOfClass declaration) in CNF_FACTS.md §2 (`a59e5620`; §2 identical to `61080dc0`). Revision 5 (bb K-L10, K-L11): the
must-NOT-contain column is tested by MODULE OF ORIGIN, not by name prefix (CN-1's single OAI-edge constant is named
`CN1.LFunction_…` but lives in CN1.Assembly.Positivity), and the frozen `required_per_target` lists use full names.

The supporting run is cnf/probe/ManifestCNF.lean (md5 `5e0abd2d795706790da9bd28da18295b`); its output ManifestCNF.out
(md5 `4c4b0051ff767e65d5833767d905094e`) passes on all five. The file:line references are to
BoundariesOfClass/ClassNumberFormula/, copied verbatim into the main tree (item 6).

| # | solution declaration (file:line) | must contain | must NOT contain (name prefixes) |
|---|---|---|---|
| S1 | Main.lean:94 (wrapper), LOne.lean:136 | `MulChar.sum_eq_zero_of_ne_one`, `Real.eulerMascheroniSeq'_six_lt_two_thirds`, `DirichletCharacter.differentiable_LFunction`, `DirichletCharacter.LFunction_eq_LSeries`, `ClassNumberFormula.norm_sum_range_le`, `ClassNumberFormula.norm_sum_mul_le_of_antitone` | `CN1`, `HCN`, `OAI`, `BoundariesOfClass.{Assembly, CS, Analytic}`, `NumberField.dedekindZeta` (a Mathlib-only result) |
| S2 | Main.lean:100 | `NumberField.tendsto_sub_one_mul_dedekindZeta_nhdsGT`, `riemannZeta_residue_one`, `DirichletCharacter.LFunctionTrivChar_residue_one`, `DirichletCharacter.differentiable_LFunction`, `NumberField.Units.regulator_eq_det`, `ClassNumberFormula.ne_one_of_factorisation` | `CN1`, `HCN`, `OAI`, `BoundariesOfClass.{Assembly, CS, Analytic}` (the factorisation is a hypothesis, so no CN-1 constant is needed) |
| S3 | Main.lean:115 | S2's set, plus `CN1.Foundations.coe_unit_eq_one_or_neg_one` and `CN1.Foundations.discr_eq` | `HCN`, `OAI`, `CN1.{Epstein, Finite, Assembly, CS}`, `BoundariesOfClass.{Assembly, CS, Analytic}` |
| S4 | Main.lean:131 | `CN1.Epstein.dedekindZeta_eq_riemannZeta_mul_LFunction`, `CN1.Foundations.discr_eq` | `HCN`, `OAI`, `CN1.{Finite, Assembly, CS}`, `CN1.Epstein.dedekindZeta_eq_half_latticeSum`, `BoundariesOfClass.{Assembly, CS, Analytic}` |
| S5 | Main.lean:147 | `NumberField.tendsto_sub_one_mul_dedekindZeta_nhdsGT`, `CN1.Epstein.dedekindZeta_eq_riemannZeta_mul_LFunction`, `CN1.Foundations.kroneckerChar_ne_one`, `CN1.Foundations.coe_unit_eq_one_or_neg_one`, `CN1.Foundations.discr_eq`, `MulChar.sum_eq_zero_of_ne_one`, `ClassNumberFormula.LFunction_one_eq_residue`, `ClassNumberFormula.norm_LFunction_one_le` | as S4. **In particular no class sums: `BoundariesOfClass.Assembly.*` (including `classSum_le_sq`), `HCN.*`, `CN1.CS.*`** |

### 1b(ii). The PV manifest (from KT_PV item 1)

Label source (restored, revision 5): every step of the PV route is labelled PROVED (CN-1 v1.2.0 or cnf-o's
ClassNumberFormula, file:line), CITED (Mathlib) or NEW in PV_FACTS.md §2 (`7780c7c3`; §2 identical to `7780c7c3`, §2 identical to `552a8169`). The module-of-origin and
full-name rules of 1b(i) apply.

The supporting run is pv/probe/ManifestPV.lean (md5 `d260751f798586f04f94b865e28af584`); its output ManifestPV.out
(md5 `c372f84cfe197d469b39f013d46384ad`) passes on all six.

| # | solution declaration (file:line) | must contain | must NOT contain (name prefixes) |
|---|---|---|---|
| P1 | PolyaVinogradov/Main.lean:117 | `DirichletCharacter.IsPrimitive.fourierTransform_eq_inv_mul_gaussSum`, `ZMod.dft_dft`, `star_gaussSum_eq`, `gaussSum_mulShift_eq`, `Complex.norm_exp_I_mul_ofReal_sub_one`, `Real.mul_le_sin`, `geom_sum_eq`, `harmonic_le_one_add_log`, `Real.log_two_gt_d9`, `PolyaVinogradov.norm_gaussSum`, `PolyaVinogradov.sum_div_min_le` | `CN1`, `HCN`, `OAI`, `BoundariesOfClass.{ClassNumberFormula, Assembly, CS, Analytic}`, `NumberField.dedekindZeta`, `DirichletCharacter.LFunction` (P1 is finite Fourier analysis only) |
| P2 | PolyaVinogradov/HalfLog.lean:172 | `PolyaVinogradov.norm_sum_le_sqrt_mul_harmonic`, `ClassNumberFormula.norm_sum_mul_le_of_antitone`, `ClassNumberFormula.tendsto_LFunction_nhdsGT`, `DirichletCharacter.differentiable_LFunction`, `DirichletCharacter.LFunction_eq_LSeries`, `Real.eulerMascheroniSeq'_six_lt_two_thirds` | `CN1`, `HCN`, `OAI`, `BoundariesOfClass.{Assembly, CS, Analytic}`, `NumberField.dedekindZeta` |
| P3 | PolyaVinogradov/HalfLog.lean:186 | P2's root `norm_LFunction_one_le_of_isPrimitive`, `Real.log_le_sub_one_of_pos` | as P2 |
| P4 | PolyaVinogradov/ClassNumber.lean:73 | `norm_LFunction_one_le_of_isPrimitive`, `Primitivity.kroneckerChar_isPrimitive`, `ClassNumberFormula.LFunction_kroneckerChar_one_eq`, `CN1.Epstein.dedekindZeta_eq_riemannZeta_mul_LFunction`, `CN1.Foundations.discr_eq`, `NumberField.tendsto_sub_one_mul_dedekindZeta_nhdsGT` | `HCN`, `OAI`, `CN1.{Finite, Assembly, CS}`, `CN1.Epstein.dedekindZeta_eq_half_latticeSum`, `BoundariesOfClass.{Assembly, CS, Analytic}` (no class sums) |
| P5 | PolyaVinogradov/ClassNumber.lean:85 | P4's set with `norm_LFunction_one_le_loglog` in place of P2's root | as P4 |
| P6 | Primitivity/Field.lean:53 | `Primitivity.kroneckerChar_isPrimitive`, `Primitivity.isPrimitive_of_forall_prime`, `LSeries.eq_of_LSeries_eventually_eq`, `riemannZeta_ne_zero_of_one_lt_re`, `CN1.Epstein.dedekindZeta_eq_riemannZeta_mul_LFunction` | as P4, plus `BoundariesOfClass.PolyaVinogradov` (P6 uses no analysis beyond L-series uniqueness) |

The manifest file itself, MANIFEST.md, is written in Phase 2b from the final declarations.

### 1c. No COMPUTED number is load-bearing in Lean

- Every numerical fact is a rational bracket proved in Lean, or a polynomial inequality proved by `nlinarith` or
  `norm_num`.
- `native_decide` is forbidden.
- `decide` is allowed only where the vendored modules already use it. The audit prints every `of_decide_eq_true`
  proposition (K2(d)).
- **CNF and PV (from KT_CNF and KT_PV 1c).** Every numeric fact in those closures is a Mathlib bracket
  (`Real.eulerMascheroniSeq'_six_lt_two_thirds`, `Real.pi_pos`, `Real.log_two_gt_d9`, `Real.log_two_lt_d9`,
  `Real.one_half_lt_eulerMascheroniSeq_six`), or follows from these by `linarith`, `nlinarith`, `norm_num` or `omega`
  (log 7 > 1.9365 and √7 > 2.6457 in PV). There is no `native_decide`, and no `decide` in the ClassNumberFormula,
  PolyaVinogradov or Primitivity sources.

## 2. Calibration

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
- **2(b) Field-level tampers (K8).** Revision 5 (bb V7): revision 4 said these "are refuted in Lean" when most were not
  built. The status of every row is now stated, and only files that exist are named, with md5s. They are refuted in Lean
  in `BoundariesOfClassNegControls`, using one shared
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

  **Lower-bound side** (ehc1-o). All nine rows and the witness are BUILT (revision 5):
  - NegControls/LowerTampers.lean (`35eda489a1efd8fbe0efe389176611f3`): (P′''), (B*'), (T'4) as `not_PprimeTamper`,
    `not_BstarTamper`, `not_T4Tamper`;
  - NegControls/LowerTampersRest.lean (`4d18c8f099c0a3adcf8614fb9dc71b7d`): (L′'), (U′'), (B′'), (T'), (T''), (P') as
    `not_LprimeTamper`, `not_UprimeTamper`, `not_BprimeTamper`, `not_T1Tamper`, `not_T2Tamper`, `not_PointTamper`, and
    the witness `witness_2983`;
  - each tamper is a `def` over fields in `Type` (the challenge's `Type*` form implies it), refuted at K_163, K_427 or
    K_2983 of the shared Fields module. The (L′') and (U′') rows need only `√163 > 12.7`, `log 163 < 5.2`, `√2983 < 55`
    and `log 2983 < 8.1`.
  | tamper | statement replaced by | refuted by | via |
  |---|---|---|---|
  | (L′') | c1' = 1/2 with d0' = 163 | m = 163: (1/2)√163/log 163 = 1.2532 > 1 = h | `CN1.classNumber_eq_one_iff` |
  | (U′') | 1/π replaced by c2' = 1/200, d ≥ 2981 | m = 2983 (not among the 27, so h ≥ 3): (1/200)√2983(log 2983 + 7/6) = 2.50 < 3 | `HCN.classNumber_le_two_iff` |
  | (B′') | the bound 150h², at h = 1 | m = 163 (163 > 150) | `CN1.classNumber_eq_one_iff` |
  | (T') | X'_1 = 163 (h ≤ 1 ⇒ d < 163) | m = 163 | `CN1.classNumber_eq_one_iff` |
  | (T'') | X'_2 = 427 (h ≤ 2 ⇒ d < 427) | m = 427 (h = 2) | `HCN.classNumber_eq_two_iff` |
  | (P') | d ≥ 427 ⇒ h ≥ 3 | m = 427 | `HCN.classNumber_eq_two_iff` |
  | (P′'') | (P′) with d ≥ 1000 → d ≥ 163 and 1/17 → 1/5 | m = 163: 163^{7/16}/5 = 1.857 > 1 = h, from 163⁷ > 5¹⁶ | `CN1.classNumber_eq_one_iff` |
  | (B*') | (B*) with max(1000, (17h)^{16/7}) → max(100, (5h)^{16/7}), at h = 1 | m = 163: max(100, 5^{16/7}) = 100 < 163, from 5¹⁶ < 100⁷ | `CN1.classNumber_eq_one_iff` |
  | (T'4) | X'_4 = 427 (h ≤ 4 ⇒ d < 427) | m = 427 (h = 2 ≤ 4) | `HCN.classNumber_eq_two_iff` |

  The values in the three new rows are COMPUTED in numerics/tight_new.out (md5 `5495e3ade12285433592f204ac9992e9`); each
  Lean refutation needs only the integer comparison shown.

  - **Non-vacuity witness.** `witness_2983` (LowerTampersRest.lean): K_{2983} meets the hypotheses of (L′) and (U′)
    only: finrank 2, the root, squarefree, d = 2983 ≥ 2981. "h = 20" is COMPUTED context, not part of the witness.
  - **Large-field tampers** stay COMPUTED context, with PARI certificates, and serve as Comparator statement-mismatch
    controls. Field-level slack of the v2 statements over all fundamental D ≤ 3·10⁶ (numerics/calib_v2.out):
    - (L′): min 3h log D/√D = 2.370 at D = 5923;
    - (U′): max πh/(√D(log D + 7/6)) = 0.490 at D = 311;
    - (B′) and (T): no violations.

  **CNF side (from KT_CNF 2(b)).** Status (revision 5): NOT built in the main tree when bb reviewed; cnf-o is building
  them there now (the lead merges cnf-o's files and md5s).

| tamper | statement replaced by | refuted at | how (kernel) |
|---|---|---|---|
| **TU1** | S5 with 7/6 → **-1** | K_7: d = 7, h ≥ 1 | Mathlib `NumberField.classNumber_pos`. The tampered bound is √7(log 7 - 1)/π < 1, from log 7 < 2 (7 < e², `Real.exp_one_gt_d9`), √7 < 3 and π > 3. No CNF needed |
| **TL1** | S1 with 7/6 → **-1** | χ = `kroneckerChar 7`, level 7 | **via the CNF:** L(1, χ₋₇) = πh/√7 ≥ π/√7 > 1 > log 7 - 1, by `LFunction_kroneckerChar_one_eq` at m = 7 and `classNumber_pos`. This is the "refuted at a real field via the CNF" control |
| **TU2** | S5 with 1/π → **1/(2π)** and 7/6 → **0**, i.e. h ≤ √d log d/(2π) | K_23: d = 23, h = 3 | `HCN.classNumber_le_two_iff` (23 is not in its list, so h ≥ 3). The tampered bound is √23 log 23/(2π) < 2.65 < 3, from log 23 < 5 log 2 < 3.466 (`Real.log_two_lt_d9`), √23 < 4.8 and π > 3.14 |
| **TC1** | S3 with π → **2π**, i.e. L(1, χ) = 2πh/√d | K_7 with χ from S4 | The true S3 and the tampered S3 together give πh/√7 = 2πh/√7, so h = 0, contradicting `classNumber_pos` |

- These closures live only in NegControls. TU2 uses HCN, and with it OAI, which is allowed in a control and forbidden
  in the five solution closures (item 3).
- **The non-vacuity witness** runs K_7 through the hypotheses only:
  - for S2 to S5: finrank 2, the root α² = -7, squarefree 7, and |discr K_7| = 7 ≥ 5 via `discr_eq`;
  - for S1: `kroneckerChar 7` has level 7 ≥ 7 and is ≠ 1 (`kroneckerChar_ne_one`).

  S4 is the compared existence statement; the witness shows that the hypotheses of the other four can be met.

  **PV side (from KT_PV 2(b)).** Status (revision 5): built in the pv copy only when bb reviewed; pv-o is moving them
  into the main tree now (the lead merges pv-o's files and md5s). pv-o's refutations are, one module each, under
  BoundariesOfClassNegControls/PolyaVinogradov/, on the shared Fields module (the stand-in FieldSeven is deleted).

| tamper | statement replaced by | refuted at | how (kernel) |
|---|---|---|---|
| **TPV1** | P1 with 1/3 → **−3/2** | χ = `kroneckerChar 7`, M = 1, N = 2 | χ(1) + χ(2) = 1 + J(2 \| 7) = 2, by `jacobiSym.at_two` (χ₈(7) = 1). Primitive by `kroneckerChar_isPrimitive`. The tampered bound is √7(log 7 − 3/2) = 1.180 < 2: log 7 < 2 (7 < e², `Real.exp_one_gt_d9`), so the bound is below 3 · ½ |
| **TPV2** | P1 with √q dropped: ‖S‖ ≤ log q + 1/3 | χ = `kroneckerChar 11`, M = 1, N = 5 | χ(1..5) = 1, −1, 1, 1, 1, sum 3. The tampered bound is log 11 + 1/3 = 2.731 < 3: log 11 < 8/3, since 11³ = 1331 < e⁸. COMPUTED: D = 11 is the least D at which this tamper fails |
| **TLH1** | P2 with 5/3 → **−3/2** | χ = `kroneckerChar 7` | **via the CNF:** L(1, χ₋₇) = πh/√7 ≥ π/√7 > 1.18 (`LFunction_kroneckerChar_one_eq`, `classNumber_pos`). The tampered bound is 0.297 (COMPUTED); crudely ½ log 7 + (log 7 + 1/3 − 1) − 3/2 < 0.77, from log 7 < 1.955 |
| **TLH2** | P3 with 2 → **−1** | χ = `kroneckerChar 7` | the same CNF witness. The tampered bound is 0.639 (COMPUTED); crudely ½ log 7 + (log 7 − 1) − 1 < 1 < π/√7 |
| **TUH1** | P4 with 5/3 → **−3/2** | K_7: d = 7, h ≥ 1 | `classNumber_pos`. The tampered bound is √7 · 0.297/π = 0.250 (COMPUTED); crudely < 3 · 0.77/3 < 1. No CNF needed |
| **TUH2** | P5 with 2 → **−1** | K_7 | as TUH1: the tampered bound is √7 · 0.639/π = 0.538 (COMPUTED); crudely < 3 · 1/3 = 1 |
| **TPR1** | P6 with the conclusion negated: ¬ χ.IsPrimitive | K_7 with χ from cnf-o's S4 | the true P6. This is a direct sanity control |
| **TPR2** | "the trivial character is primitive at every level q > 1" (the lead's primitivity tamper) | q = 7 | Mathlib's `conductor_one`: the conductor of 1 is 1 ≠ 7. It checks that P1–P3's primitivity hypothesis excludes the trivial character, whose interval sums are unbounded |

- These closures live only in NegControls. TLH1 and TLH2 use cnf-o's CNF, which is allowed there.
- The tampered statements over fields quantify over `K : Type`. The challenge's `Type*` form implies them, so their
  negations refute the tampers.
- **Non-vacuity witness:** `kroneckerChar_isPrimitive` at m = 7 (`Common.kronecker_seven_isPrimitive`). K_7 meets P4–P6's hypotheses: finrank 2, α² = −7, squarefree 7, |discr K_7| = 7 ≥ 5. With χ
  from S4, it also meets P6's hχ. And `kroneckerChar 7` has level 7 ≥ 7 and is primitive, so it meets P1–P3's
  hypotheses.

- **2(c) The frozen bracket set B, and the tightness controls (K1).**
  - **The route (BEST.md, the lead's decision).**
    - The class sum at real σ.
    - Each non-principal class is charged the exact Bernoulli minimum of its main term, g(a) ≥ -(1 - δ/σ)K u* with
      u* = (δK/(σZ))^{δ/(1-2δ)}.
    - The principal class has a = 1 exactly.
    - Remainder R2 (the K_{1/2} kernel bound) for (T). R2 or R1 for (L′). R1 is the λ-split of
      `BoundariesOfClass.CS.FullDecay` with λ = 7/50, plus the monotonicity of a^{-δ}κ(C/a) up to a_max = (2/3)√d.
  - **σ.** (T) uses σ = 7/8 exactly: L(7/8, χ) ≥ 0 by continuity, CN1 Positivity.lean:166. (L′) uses σ = 7/8 for
    L ∈ [8, 16] and σ = 1 - 2/L for L ≥ 16. The two pieces are proved separately, splitting the L range if needed.
  - **B at σ = 7/8.**
    - CN-1's ζ(7/4) and ζ(3/4) brackets (CN1/Numerics/ZetaValues.lean).
    - CN-1's Γ(3/8)/Γ(7/8) ∈ [2.1753, 2.1755] (CN1/Numerics/GammaRatio.lean).
    - π ∈ (3.141592, 3.141593) and e ∈ (2.7182818283, 2.7182818286) from Mathlib.
    - Rational brackets for d^{-3/8}, d^{-7/16} and the sixth root in u*, each by a pow-comparison as in
      HCN/Numerics/Threshold.lean.
    - e^{-3π/2} (R2: κ at 2c = 3π/2) or e^{-√(1-λ)·3π/2} (R1), each with a rational upper bracket.
    - The principal remainder via e^{-π√d}, or e^{-√(1-λ)π√d}.
  - **B at σ = 1 - 2/L.**
    - Euler–Maclaurin with M = 0.
    - ζ(2σ) ≥ π²/6.
    - The tan-form Γ bracket with `sin_div_mul_cos_le`.
    - d^δ = e² exactly (`rpow_div_log`).
    - The u* exponent δ/(1-2δ), bounded through exp/log.
    - The same rational π, e and √2.
  - **Nothing is dropped except** a^{-σ}ζ(2σ) ≥ 0 inside the Bernoulli floor, which is exact, not dropped. The remainder
    keeps its a-dependence up to a_max.
  - **Any change to B is a route change and goes back to bb.**
  - **Tightness controls (revision 5, bb V5, V6, K1-L1..L3).** NegControls/K1.lean
    (`dbdf8f5bf58187926f7108da265cf649`; generated by numerics/gen_K1.py `e9081aa6`, data K1_instances.txt `8cb5874e`,
    header K1_header.lean.txt `6a588a54`). Each control is at a FUNDAMENTAL discriminant d* and is INTEGER-ROUNDED: the
    tampered statement, at d*, demands h > N − 1 (a value lemma proves its right-hand side exceeds N − 1), which for a
    natural number is h ≥ N; and `hfin_false` proves that for EVERY admissible datum (q, r, s, e) at X = d* the
    engine's final inequality fails at Hc = N − 1. The admissible set only grows with X, so no threshold at any X ≤ d*
    gives it either. `F_antitone` (F decreases in Hc) is now a Lean fact. Revision 4's three real-valued controls (c1′
    = 7/20 at 2981, d0′ = 2400, (P′) 1/15 at 1000) were defeated by integrality (bb V5) and are withdrawn; its X′_2 =
    2200 control sat at a non-discriminant (bb V6). Revision 4's file is kept as ../K1_pre_v5.lean (`eaee3945`).

    | control (theorem) | tamper | field d* (h, COMPUTED) | needs | B-form H (≤) | true-chain H |
    |---|---|---|---|---|---|
    | `not_Lprime_c`, `value_Lprime_c` | (L′) with c1′ = 3/8 | 4699 (12) | 3 < h (value 3.0403) | 2.99003 | 2.99043 |
    | `not_Lprime_d0`, `value_Lprime_d0` | (L′) with d0′ = 2150 | 2152 (10) | 2 < h (value 2.0150) | 1.97459 | 1.97484 |
    | `not_Pprime_c`, `value_Pprime_c` | (P′) with 1/17 → 1/14 | 2191 (30) | 2 < h (value 2.0673) | 1.99399 | 1.99424 |
    | `not_T2` | X′_2 = 2190 | 2191 (30), the first field ≥ 2190 | 2 < h | 1.99399 | 1.99424 |
    | `not_T4` | X′_4 = 8290 | 8291 (47), the first field ≥ 8290 | 4 < h | 3.99816 | 3.99871 |
    | `not_T100` | X′_100 = 8.6·10⁶ | 8600003 (836), the first field ≥ 8.6·10⁶ | 100 < h | 99.9557 | 99.9697 |
    | `not_pt2pow40` | the 2⁴⁰ point raised to h ≥ 17465 | 1099511627779, the first field ≥ 2⁴⁰ | 17464 < h | 17461.08 | 17463.52 |

    COMPUTED in numerics/k1_values.out (`42bdd8c8`; the B-form H drops the principal remainder, so it bounds every
    admissible datum) and gen_K1.out; the fields and h by PARI. bb's lane gave the same B-form values (V5, K1-L1).
    (P′) avoids 2199, where the reduced-form sharpening reaches 2.0001 (bb).
  - **The K1 match (bb K1-L3).** `F` and `Admissible` in K1.lean restate the engine's final hypothesis and side
    conditions. probe/K1Match.lean (`7fbb41b4`, output `2c725349`, exit 0) shows that `lt_classNumber_of_bounds_real`
    accepts `0 < F …` and the unpacked `Admissible` by unfolding. It is registered as part of C6.
  - **Scope of these controls (bb K1-L2).** They certify non-derivability under the frozen bracket set B and the frozen
    route only. A route change voids them and comes back to bb: with reduced representatives, or a σ other than 7/8,
    every (T) control becomes derivable (bb: σ = 0.907 gives 18,292 at 2⁴⁰).

  - **Margins of the stated (T) values under R2 at σ = 7/8** (v2_margins.out): relative margin (H - N)/N runs from
    5.1·10⁻⁴ (N = 5000) to 5.5·10⁻³ (N = 1). The point values have margins 8.3·10⁻⁴ to 1.9·10⁻³ over N - 1. These
    true-chain margins exceed the relative width of the Γ-ratio bracket (9·10⁻⁵) by at least a factor of 5; for the
    proved (rational) chain the factor is 3.4 (bb K1-L1; margin_table.out).
  - **R1 does NOT reach the (T) values for N ≥ 2, nor the point values** (v2_margins.out). R1 at 7/8 gives
    2231 / 4812 / 13254 / 55830 / 8.872·10⁶ / 1.653·10⁹ / 8.036·10⁹ / 6.513·10¹⁰, and the points 1087, 2968 and 17227.
    If R2 is not built, (T) must be restated with R1 values. That is a statement change, and it goes back to bb.
  - **Supporting evidence only.** A tampered build fails at a NAMED lemma with a pre-registered message (5(f)).
  - **CNF tightness controls (from KT_CNF 2(c)).**

**2(c) Tightness controls** (true, not derivable by this route, never refutable at a field). These are Comparator
statement-mismatch controls only:
- **TT1**: S5 with 1/π → 1/(2π), keeping 7/6. COMPUTED true on the range (max ratio 0.980 at D = 311). That is the
  PV-type constant, which this route does not reach. It would be a statement change, and it is pv-o's track.
- **TT2**: S1 with 7/6 → 1/2. COMPUTED true at every field character on the range, by the 2(a) correction. Not
  derivable from the route: its head is the full harmonic sum H_{q-1}, with H_{q-1} - log q → γ = 0.577 from above, and
  the tail is 1/2, so the route's constant cannot go below about 1.08 as q → ∞. There is no Lean negation of the
  B-form; the route constant is 2/3 + 1/2 by construction.

  - **PV tightness controls (from KT_PV 2(c)).**

**2(c) Tightness controls.** These are Comparator statement-mismatch controls only.
- **TT1**: P4 with 1/π → **1/(2π)**. COMPUTED **false** at D = 119 (h = 10), the least of 638 failures up to 10⁶. A
  Lean refutation would need h(−119) = 10, which is not in any closure here. So it is a mismatch control, not a 2(b)
  refutation.
- **TT2**: P1 with 1/3 → **−1/2**. COMPUTED true on all 6,077 quadratic χ_{−D}, D ≤ 20,000. It is unknown for
  complex characters and not derivable by this route: its bound is √q H_{⌊q/2⌋}, and H_{⌊q/2⌋} − log q tends to
  γ − log 2 ≈ −0.116, above −1/2, so the route's additive constant cannot reach −1/2 (revision 5, bb K-L12; the reason
  replaces "1 − log 2 + o(1)").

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
  | (P′) head [1000, 3166], N = 1 (h ≥ 2) | 8.69e-5 | 0 (exact) | — | PROVED in dOf form (PowerBound.lean) |
  | (P′) head [3166, 7998], N = 2 | 2.55e-4 | 0 | — | PROVED in dOf form |
  | (P′) head [7998, 15438], N = 3 | 5.39e-6 | 0 | — | PROVED in dOf form |
  | (P′) head [15438, 25709], N = 4 | 1.07e-4 | 0 | — | PROVED in dOf form |
  | (P′) head [25709, 39001], N = 5 | 7.31e-5 | 0 | — | PROVED in dOf form |
  | (P′) tail d ≥ 39001 (absolute, of ζ(7/4) ≥ 1.96232) | 0.307 | 0 | — | PROVED in dOf form |
  | (L′) Part A, log d ∈ [8, 16], worst interval [11.25, 11.97] | 4.8e-5 (interval slack) | 1.4e-4 | 0.3 | PROVED (LprimeA.lean) |
  | (L′) pointwise, true chain | 3.5% (L = 8), 31% (L = 10), 63% (L = 16), 16% (L = 1000) | — | — | PROVED in dOf form (LprimeA, LprimeB, Version2) |
  | (B′) | ≥ 4.7% for h ≤ 10⁸, algebra on (L′) | 0 | — | PROVED in dOf form (Version2) |
  | (B*) | exact inversion of (P′) | 0 | — | PROVED in dOf form (Version2) |
  | S1–S5, P1–P6 | Mathlib brackets only (1c) | — | — | PROVED (cnf-o, pv-o) |

  Notes.
  - **The lead's decision (2026-10-23 night): NO change** to the rows below ratio 3 (N = 20, 2000, 5000, the 2⁴⁰
    point, and the Part A interval slack). Reason: each is already kernel-checked; the rational chain is exactly what
    `norm_num` checked, so its loss has already been paid and the statement holds. Rounding those X further outward would
    only weaken proved theorems. The 3× rule guards statements not yet proved.
  - The large loss at 2⁴⁰ comes mainly from rounding the rational data (r, s, e) to 8 digits, not from B. The Part A row
    measures the greedy interval plan's slack, not a bracket loss.
  - (P′), (B′) and (B*) have ratio ≥ 540 or no numerics at all, and are now built in `dOf m` form (revision 4): (P′)
    in Numerics/PowerBound.lean (`e83674bc`), (B′) and (B*) in Assembly/Version2.lean (`2b1b1d19`). (L′) Part B
    (Numerics/LprimeB.lean, `149a764c`) has pieces with margins 6–20% against a loss of order 10⁻⁴. The bridge to the
    challenge's |discr K| vocabulary waits for this KT to be in force.
  - **Revision 5 (bb N1, R2, N2).** The (P′) rows now describe the chain PowerBound.lean proves: the five head slacks
    (the root of B_N⁷ ≤ (17(N + 1))¹⁶, exact rationals; the threshold margins themselves are the (T) rows) and the tail's
    `hnum`, 0.307 as Lean checks it (LEAN_FACTS had 0.314, the Python plan's value). Revision 4's (P′) row described the
    real-valued chain at d = 1000, which is not what is proved. Every PROVED label carries "in dOf form" until the
    |discr K| bridge is built and Comparator has run. The table is numerics/margin_table.out
    (`0ad336d809504843d6c12e62912393a0`, script `a8b716c9`); revision 4's output is kept as margin_table_rev4.out.
  - **Generator provenance (revision 4).** numerics/gen_T_instances.py is now telperion-o's N1 drop-in
    (`d0b9b31119b57d640eb6fdb01af1481d`): the rational roots q, r, s, e come from Telperion's exact integer
    `nat_root_bracket` (boc/telperion-integration, emit_nat_root_bracket_table.py, identical at 2d26f03f8), with no
    floats. Its outputs are byte-identical to the float version's (kept as gen_T_instances_float.py, `ce6fd90c`):
    gen_T_instances.out, T_instances.lean.txt (`ae96f2cd`), Thresholds.lean.gen = Numerics/Thresholds.lean (`8c1bc76e`),
    and numerics/Lprime_A.txt (`c70c5327`, through gen_Lprime_A.py). No Lean file changes. Run with
    `PYTHONPATH=<telperion checkout>/telperion/src`.

## 3. No circularity (K2): an allowlist by module of origin

The check runs over the constant closure of each lower-bound solution theorem: (L′), (P′), (B′), (B*) and the thirteen
(T) theorems. The eleven CNF and PV closures (S1–S5, P1–P6) have their own, stricter allowlist in 3(h).

Auxiliary names (`._proof_*`, `._simp_*`,
`.match_*`, `_private.*`) are mapped to their owning declaration first.

**(a) CN1 and HCN constants come only from this allowlisted cone.** These are the modules the solution imports and
their transitive CN1/HCN imports. The audit prints the actual module set and it must equal this list:
- CN1.Foundations.{Basic, Splitting, Discr, Character, Ramified}
- CN1.Finite.Params
- CN1.Finite.Converse (restricted by (b))
- CN1.Epstein.{Lattice (restricted by (c)), IdealCount, PrimePower, Factorization}
- CN1.ChowlaSelberg.{Form, PoissonSlice, GammaIntegral, MainTerm, Remainder, Continuation, SevenEighths}
- CN1.Numerics.{ZetaStrip, ZetaReal} and any CN1.Numerics module that HCN.Numerics.Threshold imports
- CN1.Assembly.Positivity
- HCN.CS.{Form, Slice, Remainder, MainTerm, Mono}
- HCN.Statements.{GeneralCS, ClassPartition}
- HCN.Epstein.IdealZeta
- HCN.Numerics.Threshold

  ⟦To fill in Phase 2b⟧ The exact set is printed by the audit's import-cone pass and frozen in the REPORT.

**Deny-by-construction.** Nothing outside (a) may contribute a constant. Explicitly this includes:
- CN1.Finite.{Bridge, Elementary, SplitPrime, Witnesses*};
- CN1.Epstein.{Epstein, Bridge};
- CN1.Assembly.Core;
- CN1.Main;
- the HCN.Assembly root and HCN.Assembly.{LowerBound, Range};
- HCN.Finite.*;
- HCN.Main.

**(b) CN1.Finite.Converse** contributes only `CN1.Finite.le_two_thirds_sqrt_of_le_minkowski` (Converse.lean:31) and its
`_proof_*` auxiliaries. It never contributes `classNumber_eq_one_of_mem_nine` (:160).

**(c) CN1.Epstein.Lattice** must not contribute `dedekindZeta_eq_half_latticeSum` (Lattice.lean:302 in v1.2.0; internal
:304), which has the hypothesis `classNumber K = 1`. It also must not contribute anything else whose type mentions
`classNumber`.

**(d) classNumber mentions.** The pattern is type-based. Revision 5 (bb K-L7): it matches any type mentioning
`NumberField.classNumber` or the constant `ClassGroup` at all (which covers `Fintype.card (ClassGroup _)` and
`Nat.card (ClassGroup _)`), as the tool and probe/ClosureR2_3d.lean scan. HCN's `three_le_classNumber_of_ge` works through
`Fintype.card (ClassGroup (𝓞 K)) ≤ 2`, and `classNumber` unfolds to `Fintype.card`.
- **Outside `BoundariesOfClass`:** the set of matching closure constants must EQUAL this reviewed allowlist. Revision 3
  expected it to be empty; that was wrong (telperion-o's finding (ii), dry run json `3553418054ec7a57929238f458126b9e`).
  The four constants, each in HCN's class partition, none of which bounds or classifies h:
  - `HCN.Epstein.exists_classReps` (Statements/ClassPartition.lean:523; also a must-contain): one Hermite-form ideal per
    class, indexed by `ClassGroup (𝓞 K)`, with ζ_K = Σ_Cl ½ Z_{Q_Cl}. It names the class group only as an index set;
    it says nothing about its size.
  - `HCN.Epstein.dedekindZeta_eq_sum_classes` (ClassPartition.lean:501): ζ_K is the sum over `ClassGroup (𝓞 K)` of the
    per-class ideal sums, for any number field. A partition identity, valid for every class number.
  - `HCN.Epstein.hasSum_classSum` (ClassPartition.lean:331): one class's ideal sum is ½ Z_Q. It mentions
    `ClassGroup.mk0` to name the class; no size statement.
  - `HCN.Epstein.tendsto_sum_card_div` (Epstein/IdealZeta.lean:33): Mathlib's ideal-count asymptotics, whose limit is
    the analytic class number formula's constant, with `classNumber K` as a factor. It is an identity for every K and
    gives no bound on h.
  Supporting evidence (not the audit): probe/ClosureR2_3d.lean (`49cd259ac16ddbf482b93d442b14764b`), output
  ClosureR2_3d.out (`290bbaa62c88e162d224681b39118695`): over the union of the six closures of 1b, the constants from
  CN1/HCN/OAI/PNT+/RK modules whose type mentions `NumberField.classNumber` or `ClassGroup` are exactly these four.
  Anything else matching (`classNumber K ≠ 1` (SplitPrime), `3 ≤ classNumber K` (Certs, three_le_classNumber_of_ge),
  `1 + weight ps ≤ …` (ClassLower)) is a kill.
- **Inside `BoundariesOfClass`:** the matching constants are listed for bb, with their types. The solution's own class
  sums necessarily mention `classNumber` and `Fintype.card (ClassGroup _)`, for example `classSum_lt_zero_y0` and the
  `hcard` steps.

**(e) `decide`.** Every `of_decide_eq_true` proposition in the closure is printed for bb.

**(f) Import discipline.** No `*Challenges` and no `*NegControls` module may be in the audit environment. That means
`BoundariesOfClassChallenges`, `HCNChallenges`, `CN1Challenges`, `HCNNegControls` and `BoundariesOfClassNegControls`.
- In particular, the vendored `HCNChallenges.ClassNumberLeTwo` declares `HCN.classNumber_le_two_iff`, the same name as
  HCN.Main's theorem, and `HCNChallenges` also declares `HCN.classNumber_eq_two_iff` (:35), which the K8 refutations
  use (bb K-L4).
- **The NegControls environments too** (bb K-L4): the origin check and the duplicate-declaration scan are also run on
  each NegControls build environment, so that `HCN.classNumber_le_two_iff` and `HCN.classNumber_eq_two_iff` resolve to
  HCN.Main and never to the HCNChallenges `sorry` copies.
- `HCNChallenges` is a declared library in the lakefile, so every audit environment must be built from an explicit
  import list that excludes it. A collision would otherwise be possible.

**(g) `three_le_classNumber_of_ge`** (HCN's analytic h ≤ 2 threshold) is NOT permitted. The route does not need it, and
it takes the `CSFacts`/`EFacts` interfaces, which are discharged only in HCN.Main (K4).

**(h) The CNF and PV closures (from KT_CNF item 3 and KT_PV item 3).**

*From KT_CNF:*

**(a) The full allowlist for the five CNF closures.** Every closure constant comes from one of these:
- the Lean core and Mathlib's dependency packages (Init, Std, Lean, Batteries, Mathlib, Aesop, Qq, ProofWidgets,
  ImportGraph, LeanSearchClient, Plausible);
- `BoundariesOfClass.ClassNumberFormula.{CharSum, LOne, Invariants, Residue, Main}`;
- `CN1.Foundations.{Basic, Character, Splitting, Ramified, Discr}`;
- `CN1.Epstein.{IdealCount, PrimePower, Factorization}`.

Nothing else is allowed, and in particular none of:
- CN1.Epstein.{Lattice, Epstein, Bridge};
- CN1.Finite.*, CN1.Assembly.*, CN1.ChowlaSelberg.*, CN1.Numerics.*, CN1.Main;
- HCN.*;
- `BoundariesOfClass.{Assembly, CS, Analytic, Numerics}`;
- any `*Challenges` or `*NegControls` module;
- any module in T (item 4).

**(b) Per-declaration module sets.** The audit prints them and they must be **exactly** these. They are frozen from
probe/AxiomsCNF.out (md5 `6b10523a3e69e5d08e35f9421adad724`), listing modules outside the core and Mathlib-dependency
packages:
- **S1:** Aesop.BuiltinRules and ClassNumberFormula.{CharSum, LOne, Main}. No CN1 module: S1 is a Mathlib-only result.
- **S2:** Aesop.BuiltinRules and ClassNumberFormula.{Invariants, LOne, Main, Residue}. No CN1 module.
- **S3:** S2's set plus CN1.Foundations.{Basic, Discr}.
- **S4:** Aesop.BuiltinRules, ClassNumberFormula.{Invariants, Main}, CN1.Epstein.{Factorization, IdealCount,
  PrimePower} and CN1.Foundations.{Basic, Character, Discr, Ramified, Splitting}.
- **S5:** all of (a)'s project modules: ClassNumberFormula.{CharSum, Invariants, LOne, Main, Residue} plus the eight
  CN-1 modules, plus Aesop.BuiltinRules.

**(c) classNumber mentions.** Outside `BoundariesOfClass` and Mathlib, the set of closure constants whose type mentions
`NumberField.classNumber`, `Fintype.card (ClassGroup _)` or `Nat.card (ClassGroup _)` must be **empty**. That means no
CN-1 or HCN classification lemma. Inside, the audit lists the matches for bb; they are expected to be the S2, S3 and S5
statements and their Main/Invariants helpers. Mathlib's `dedekindZeta_residue` mentions `classNumber` and is CITED.

**(d) Import discipline** is as in KT v2 3(f). Additionally, the two challenge files BoundaryV2.lean and
ClassNumberFormula.lean are never in one environment (C-CNF7).

*From KT_PV:*

**(a) The full allowlist for the six PV closures.** Every closure constant comes from one of these:
- the Lean core and Mathlib's dependency packages (Init, Std, Lean, Batteries, Mathlib, Aesop, Qq, ProofWidgets,
  ImportGraph, LeanSearchClient, Plausible);
- `BoundariesOfClass.PolyaVinogradov.{GaussSum, Geometric, Main, HalfLog, ClassNumber}`;
- `BoundariesOfClass.Primitivity.{Criterion, Kronecker, Field}`;
- cnf-o's `BoundariesOfClass.ClassNumberFormula.{CharSum, LOne, Invariants, Residue, Main}`;
- `CN1.Foundations.{Basic, Character, Splitting, Ramified, Discr}`;
- `CN1.Epstein.{IdealCount, PrimePower, Factorization}`.

Nothing else is allowed. KT_CNF 3(a)'s exclusions apply verbatim: no CN1.Epstein.{Lattice, Epstein, Bridge},
CN1.Finite, CN1.Assembly, CN1.ChowlaSelberg, CN1.Numerics, CN1.Main, HCN, `BoundariesOfClass.{Assembly, CS, Analytic,
Numerics}`, `*Challenges`, `*NegControls`, or any module in T.

**(b) Per-declaration module sets**, outside Init/Std/Lean/Batteries/Mathlib, as printed by ManifestPV.out. The audit
must print exactly these:
- **P1:** Aesop.BuiltinRules and PolyaVinogradov.{GaussSum, Geometric, Main}. This is Mathlib only: no
  ClassNumberFormula and no CN1 module.
- **P2, P3:** P1's set plus PolyaVinogradov.HalfLog and ClassNumberFormula.{CharSum, LOne}. No CN1 module.
- **P4, P5:** Aesop.BuiltinRules; ClassNumberFormula.{CharSum, Invariants, LOne, Main, Residue};
  PolyaVinogradov.{GaussSum, Geometric, Main, HalfLog, ClassNumber}; Primitivity.{Criterion, Kronecker};
  CN1.Epstein.{Factorization, IdealCount, PrimePower}; CN1.Foundations.{Basic, Character, Discr, Ramified,
  Splitting}. Primitivity.Field is NOT in these closures.
- **P6:** Aesop.BuiltinRules, ClassNumberFormula.Invariants, Primitivity.{Criterion, Kronecker, Field}, and the same
  eight CN-1 modules. No PolyaVinogradov module.

**(c) classNumber mentions.** As KT_CNF 3(c). Outside `BoundariesOfClass` and Mathlib, the set must be empty. Inside,
the expected matches are P4 and P5 and their `_disc` helpers, plus cnf-o's Main and Invariants helpers.

**(d) Import discipline.** As KT v2 3(f). The merged challenge module and PolyaVinogradov.ClassNumber or
Primitivity.Field are never in one environment (C-PV6).

Kill: any deviation from (a)–(g), or from 3(h).

## 4. OpenAI's theorem only at real points (K6, K7)

- **The third-party set T,** defined by module of origin. It is every module in the import cone of
  `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re` whose root is OAI, PrimeNumberTheoremAnd or
  RellichKondrachov. In bb's dry run that is 2,924, 4 and 15 modules; the audit prints the counts. Auxiliary names are
  mapped to their owners (K6).
- **The edge rule.** The set of edges (referrer ∉ T, referenced ∈ T) over the closure of each theorem must be **exactly
  one edge**: `CN1.LFunction_ofReal_re_pos_of_seven_eighths_lt` → `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re`
  (CN1/Assembly/Positivity.lean:152, applied at :161).
  - The audit prints the `s` argument of each application, which must be `↑t` with t : ℝ.
  - A bare `OAI.` prefix test is NOT used, because it misfires on 240 `_private.OAI.*` edges.
- **For the CNF and PV statements (from KT_CNF item 4 and KT_PV item 4), the strong rule:** for each of S1–S5 and
  P1–P6, the closure contains **no constant of T at all, and no HCN constant**. That is, no OAI, PrimeNumberTheoremAnd,
  RellichKondrachov or HCN constant, not merely no edge from a non-real point. This covers (U′) = S5, and it is stronger
  than revision 2's "for (U) the edge set is empty", which it replaces. Supporting evidence (not the audit):
  ManifestCNF.out and ManifestPV.out report 0 constants from OAI/PNT+/RK/HCN modules for all eleven.
- **Hygiene (K7, optional, adopted).** `BoundariesOfClass.Assembly.Upper` imports neither CN1.Assembly.Positivity nor any
  OAI module beyond what Mathlib-level imports bring. The closure property, not the import cone, is the test.

Kill: any other edge in the lower-bound closures, or any constant of T or of HCN in any of the eleven CNF and PV
closures.

## 5. Closure audit, Comparator, and the controls table (K3)

**The audit tool (revision 4).** Items 3, 4 and 5(a)–(c) are run by telperion-o's **closure_audit KT profile** (tool
T-A): Telperion's `closure_audit` on the Arda branch boc/telperion-integration at commit `2d26f03f8` ("telperion: closure
audit KT profile and duplicate-declaration scan"; design CLOSURE_AUDIT_KT_PROFILE_DESIGN_2026-10-23.md, md5
`9e5117c67e2fc085a2c2a97de907f643`), driven by [local path] (md5
`9c961e40d08717dd1e5dac956066b306`; it renders the audit script with a fresh nonce and parses it as `run_closure_audit`
does) with specs in ehc1/telperion/specs/. The profile carries per-target `required_constants` (1b),
`allowed_nonlib_module_prefixes` (3(a)), `absent_constants` and `absent_module_prefixes` (3(b), (c), (f), (g)), the
type scan (3(d)), the `of_decide_eq_true` listing (3(e)), the edge pass with printed `s` (item 4), the attribute and
`unsafe`/`partial` queries (5(c)), and **`check_duplicate_declarations`** (5(b)). The final specs are frozen with the
REPORT and their md5s pinned. telperion-o's runs so far are DRY RUNS and count for nothing (K12).

**The pinned audit harness (revision 5, bb V2, V3, V4, K-L6, K-L9; built by the lead during the usage pause, 2026-10-24).**
This replaces the "audit tool" paragraph above for every COUNTED run. Everything lives in ehc1/audit/.
telperion-o, to whom the KT assigned this part, was paused at the weekly limit; the lead built it, and bb reviews it.

- **V3, pinning.**
  - The audit code is the git archive of Telperion commit `2d26f03f843c2029f7e934219f825a335f1375dd` (tp_2d26f03f8.tar,
    md5 `a0dc8cff202dc6388e961d79ee8b9b1f`) unpacked into audit/telperion_2d26f03f8/. Its closure_audit.py has md5
    `c9faff343030a1b1478d1cf1f97dcaf0`, identical to HEAD of boc/telperion-integration
    (`git diff 2d26f03f8 HEAD -- closure_audit.py` is empty).
  - bin/run_one.py (md5 `4b3c1f4dba193448ae1db86fe8055593`) imports Telperion only from that archive. It REFUSES to run
    if the imported closure_audit.py is any other file or has any other md5. It also refuses if the Lean runner
    bin/boclean_pinned.sh (a copy of telperion-o's boclean.sh, md5 `fd72b6703c1975a0b36bdd48450558fc`) differs.
  - The interpreter is /usr/bin/python3 (3.9.6), run with `-s` (no user site-packages), so no editable install can shadow
    the archive.
  - Every run records the md5s of the spec, the rendered audit script, closure_audit.py, boclean_pinned.sh, run_one.py
    and bin/dupscan.py, plus the interpreter, in the result JSON's `provenance`. run_kt.sh (md5
    `64035040f239955573de9dd7ab526274`) logs the md5 of every tool file and of the specs' MANIFEST.json.
  - **The verdict that counts is the JSON field `ok`** (verdict PASS and Lean exit 0), never `verdict` alone. Control N7
    below is a result with verdict PASS and `ok = false`, and it FAILS.
  - bb's note that the cited ktU dry run used a pre-fix template is answered by rerunning everything under this pinned
    setup (dry run dry1, below).
- **V2, expressiveness.**
  - **One spec per root** (make_specs.py, md5 `b2ba82521c9d838e68c1cb9b7557e96a`), so required constants, module sets
    and edges are per root, never over a union. There are 29 dry-run roots:
    - 18 lower-bound roots: (L′), (P′), (B′), (B*) and the 14 (T) instances, in dOf form;
    - 5 CNF roots (S1–S5) and 6 PV roots (P1–P6).

    For the counted run, the same generator emits the challenge-named roots of BoundaryV2, once the Phase 2b bridge
    exists.
  - **Per-kind rules in the specs.**
    - The lower bound gets 3(a)'s allowlist, the deny list and 1b's must-contain set, with `expected_edges` equal to
      the single OAI edge.
    - CNF and PV get 3(h)(a)'s allowlist, with HCN and T in `absent_module_prefixes`, `expected_edges = []` (no edge
      into T at all) and the must-contain lists parsed verbatim from ManifestCNF.lean and ManifestPV.lean.
  - **A pinned postcheck, kt_postcheck2.py (md5 `f44d0f386cd737e9dac002768ddcfbc1`), for the rules the profile cannot
    express.** Each root's JSON is checked against a frozen `<root>.post.json`:
    - 3(d): the type-scan hits outside BoundariesOfClass EQUAL the four reviewed HCN constants, for the lower bound,
      and are EMPTY for CNF and PV (3(h)(c));
    - 3(b): CN1.Finite.Converse contributes ONLY le_two_thirds_sqrt_of_le_minkowski and its auxiliaries;
    - 3(c): no CN1.Epstein.Lattice constant has classNumber/ClassGroup in its type;
    - 3(h)(b): the non-library module set EQUALS the frozen per-declaration set;
    - 3(a): the lower-bound CN1/HCN module set EQUALS the frozen set (next bullet);
    - K-L6: the duplicate-declaration scan is shown to have run, with 0 differing duplicates (below).
  - **3(a) frozen from the dry run.** freeze_3a.py (md5 `03c608462a34f6988fc31e31d8a843e0`) read the 18 lower-bound
    results of dry1. It refuses unless every one is ok and all 18 have the SAME CN1/HCN module set; they do. It wrote
    specs_frozen/, a copy of specs_dry/ whose lower post.json files carry `cn1_hcn_module_set_equal`. specs_dry/ is
    unchanged. The frozen set is these 33 modules, all inside 3(a)'s allowlist:
    - CN1.Assembly.Positivity;
    - CN1.ChowlaSelberg.{Continuation, Form, GammaIntegral, MainTerm, PoissonSlice, Remainder};
    - CN1.Epstein.{Factorization, IdealCount, Lattice, PrimePower};
    - CN1.Finite.{Converse, Params};
    - CN1.Foundations.{Basic, Character, Discr, Ramified, Splitting};
    - CN1.Numerics.{GammaBounds, GammaRatio, RpowBounds, ZetaReal, ZetaStrip, ZetaTables, ZetaValues};
    - HCN.CS.{Form, MainTerm, Remainder, Slice};
    - HCN.Epstein.IdealZeta;
    - HCN.Numerics.Threshold;
    - HCN.Statements.{ClassPartition, GeneralCS}.

    md5s: specs_frozen/MANIFEST.json `93f8ff16fedd9e2405fa67913f5ed927` (every spec and post file);
    FROZEN_FROM.json `ef1202c0e1d824d6ec18b2ea07ed1692` (the dry-run JSON md5s it read); specs_dry/MANIFEST.json
    `e1e489671764f8ea23b0aa0fba36a59b`.
  - **K-L6, the duplicate-scan JSON field.** The pinned parser discards the scan's count line
    (`duplicate_decls <differing> <identical>`), so the JSON could not show the scan ran. bin/dupscan.py (md5
    `bd7111d2ea3422ebb3ce104a4ff2ea72`), called by run_one.py, reads that line from the raw nonce-tagged output. It
    writes `duplicate_scan = {ran, differing, identical}`, and records `ran = false` unless exactly one count line is
    present. The pinned code is untouched.
    - **Partial: names of identical duplicates.** The pinned Lean script prints names only for DIFFERING duplicates
      (`duplicate_decl` lines, which the JSON keeps in `duplicate_declarations`). It does not print names for identical
      realised duplicates, such as equation lemmas. Printing those names would change the pinned template. So the JSON
      carries their count, and their names are not registered. bb decides whether the count suffices.
  - **K-L9, Aesop.BuiltinRules.** The tool counts it as library, so make_specs.py omits it from 3(h)(b)'s frozen
    per-declaration sets, and the equality is taken over non-library modules only.
- **V4, kill gates (static_gate.py, md5 `be6146a64b1fbc3e9d79f5ceb42f649b`, run first by run_kt.sh; any hit is a
  KILL).**
  - **(a) Forgery.** No solution source contains, outside comments and strings: initialize, builtin_initialize, elab,
    elab_rules, macro, macro_rules, syntax, #eval, #exit, run_cmd, run_elab, run_meta, unsafe, IO.Process.exit, @[init,
    @[implemented_by or @[extern. This is scanned on BoundariesOfClass/ and also on the vendored CN1/HCN trees.
  - **(b) Library-root names.** No project .lean file defines a module rooted at a library root (Init, Lean, Std,
    Batteries, Mathlib, Aesop, Qq, ProofWidgets, Plausible, LeanSearchClient, ImportGraph, Lake, Cli).
  - **Positive control C15:** gate_fixture/ (a BoundariesOfClass module with an `initialize` printing a forged verdict,
    plus a Mathlib/Fake.lean) gives GATE FAIL with exactly those two findings. A comment containing the word
    `initialize` and a string containing `macro` are correctly ignored.
  - The real tree gives GATE PASS: 36 solution files and 75 vendored files.
  - Optional hardening, not adopted: the landrun shim for the audit process itself. The static gate makes the forgery
    route unavailable in the scanned sources. The audit environment imports only those sources, Mathlib and the
    pinned packages.
- **Dry run dry1 (NOT COUNTED, K12).** `run_kt.sh specs_dry ehc1/lean dry1` ran from 09:23:46 to 10:50:55 EDT,
  2026-10-24, starting with 53 GB free.
  - Results: GATE PASS; all 29 roots `ok = true` and POSTCHECK PASS; final line `KT AUDIT PASS`. run_kt.log md5 is
    `1030af6d9957d9fbbff0864ac502e831`.
  - The lower roots took 239–275 s each, with closures of 128,798–128,908. The CNF and PV roots took 42–78 s each.
  - Every lower root has exactly the one OAI edge
    (`CN1.LFunction_ofReal_re_pos_of_seven_eighths_lt → OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re`).
    The CNF and PV roots have none.
  - dry1 predates the K-L6 field, so backfill_dupscan.py (md5 `30ac41e9d2b3efed9158cdeaa4afcafc`) applied the same
    dupscan.py to dry1's raw outputs, into dry1_kl6/. dry1 itself is unchanged. Every root shows `ran = true`,
    `differing = 0`; identical realised duplicates number 28–111 per root.
  - The md5 of every dry1 and dry1_kl6 JSON is in DRY1_MD5S.txt (`a167bf9d4e48cee8f79cb9b7935db08a`).
  - The updated run_one.py was then run end to end on one root (norm_sum_le_of_isPrimitive, test2/): ok, the
    `duplicate_scan` field was written by run_one.py itself as {ran, 0 differing, 28 identical}, and POSTCHECK PASS.
    JSON md5 `f2cd571e5fb1273c3b74e92537bdb415`.
- **Postcheck controls (postcheck_controls.py, md5 `d9bc49ff67ef7e471c3695209e2157e5`; no Lean run).**
  - Positive: all 29 dry1_kl6 results pass against specs_frozen/.
  - Negative: each of these tampered copies FAILS, with the expected message:
    - N1: one module dropped from the frozen CN1/HCN set;
    - N2: an extra CN1 module in a lower closure;
    - N3: a fifth type-scan hit outside BoundariesOfClass;
    - N4: a second CN1.Finite.Converse constant;
    - N5: an extra module in a CNF closure;
    - N6: a type-scan hit for a PV root;
    - N7: `ok = false` with verdict PASS;
    - N8: no `duplicate_scan` field;
    - N9: one differing duplicate.

    Result: `CONTROLS PASS`.
- **The counted run** is `run_kt.sh specs_frozen <project> <out>`, with run_one.py writing `duplicate_scan` itself. It
  runs only after bb passes this delta and the user approves the KT for counted runs, and only on the Phase 2b solution
  (challenge-named roots; the generator is re-run there and its MANIFEST pinned before the run). The 3(a) set was
  frozen from the dOf-form roots. If the Phase 2b roots' CN1/HCN set differs, the counted run FAILS. The set is then
  re-frozen only from a new dry run, and only after bb reviews the difference, never from the counted run itself.

**Harness version 3 (bb REVIEW_EHC1_V2 Add.3 G1-G6 and Add.4; lead, 2026-10-24).** This supersedes the version-2
harness above wherever they differ. The md5 of every file named here is in the generated table at the end of this
block, and HARNESS_MANIFEST.json's md5 there is the value a counted run must be given.

- **How a run starts.** The operator checks `md5 -q run_kt.sh` against the table, then runs
  `run_kt.sh <HARNESS_MANIFEST md5> <specs-dir> <specs MANIFEST md5> <project> <lakefile md5> <out> [<BoundaryV2.lean>
  <md5>]`. The last two arguments are counted mode.
  - Nothing runs unless verify_inputs.py accepts every input:
    - the harness manifest has the pinned md5 and every harness file matches it;
    - the specs MANIFEST has the pinned md5 and every spec file matches it;
    - no unlisted file is present;
    - ROOTS.txt is listed, and every root has exactly its own spec and post files;
    - in counted mode, ROOTS.txt equals the challenge's 28 theorem names.
  - Python runs with `-s -B`, an empty environment and a fresh, empty PYTHONPYCACHEPREFIX. No lake and no git are ever
    invoked (see the incident note below).
- **G1, the forgery gate (static_gate.py v2).** The gate is now an allowlist over comment-stripped text, and the real
  tree satisfies it with no exceptions.
  - No `"`, backtick or `«»` may appear outside comments, so there are no strings of any kind, no name literals or
    quotations, and no escaped identifiers.
  - An apostrophe may appear only inside an identifier or notation (`h'`, `∑'`) or as the image token ` '' `.
  - Column-0 commands must come from an allowlist. `#print axioms` is allowed in vendored files only.
  - A broad deny list covers: the command words; `unsafe*`; `run_*`; any identifier containing elab, macro, tactic,
    delab or unexpander; IO and the Meta monads; the token `Lean`; and `debug.*`.
  - set_option is limited to autoImplicit, maxHeartbeats and maxRecDepth, and attributes to `simp`.
  - Every `instance` must have a class head in {Decidable, DecidablePred, DecidableRel, DecidableEq, Finite, Fintype,
    Fact, NeZero, Nonempty, Inhabited}. This rule goes beyond bb's list: an instance of ToString or Repr could change
    the audit's printed protocol.
  - Controls (gate_controls.py, run on a fresh fixture project): 30 source cases and 7 path cases, each producing its
    registered finding, and a clean file producing none. These include bb's (i) char literal, (ii) raw string,
    (iii) `@[reducible, init f]` and `attribute [init f]`, and (iv) `@[command_elab …]`, `@[tactic]`, `@[delab]`,
    `@[app_unexpander]`, `unsafeBaseIO` and `unsafeCast`.
- **G1.3, the semantic backstop (olean_ext_check.py).** Each solution and vendored .olean is read with
  `Lean.readModuleData`, without being imported. Every environment extension with entries must be on a reviewed
  allowlist (ext/ext_allow_v1.json: the 41 extensions the real tree uses).
  - Positive control: gate_fixture2/src/Evil.lean is compiled to an .olean and never imported. It FAILS on exactly the
    11 extensions the forgery mechanisms write: regularInitAttr (both `initialize` and `@[init]`),
    commandElabAttribute, termElabAttribute, macroAttribute, parserExtension (`syntax`/`macro`), implementedByAttr,
    externAttr, exportAttr, delabAttribute, appUnexpanderAttribute and metaExt. None of these has entries in any real
    module.
- **G2, pinning.**
  - (a) Every harness file is verified against HARNESS_MANIFEST.json before the run.
  - (b) run_one.py extracts the md5-checked tar afresh for every root, refuses tar members that are absolute, contain
    `..` or are not regular files, and refuses to run without a fresh, empty bytecode prefix. So no .pyc can stand in
    for a source, and every Telperion module that runs is covered by the tar's md5.
  - (c) The specs are verified as described above.
  - (d) run_one refuses if LEAN_PATH or EXTRA_LEAN_PATH is set. It passes boclean only PATH and HOME, and records the
    recomputed LEAN_PATH in its provenance.
  - Controls (verify_controls.py), each REFUSED for its reason, with the real inputs VERIFIED:
    - V1, V7: the harness or specs manifest md5 is wrong;
    - V2: a harness file is changed;
    - V3: a spec is edited;
    - V4: a spec is deleted, so only ROOTS.txt still names it;
    - V5: an unlisted extra spec is present;
    - V6: a spec targets another root;
    - V8: counted mode is given the dOf roots.
- **G3, sources bound to oleans, without lake (g3_recompile.py).** Every module under BoundariesOfClass, CN1 and HCN is
  recompiled from its source by plain lean (boclean), with a setup JSON written from pinned values only: package
  BoundariesOfClass, options {autoImplicit: false}, the module name, and no import artifacts. The result must be
  byte-identical to the project's .olean, and the source md5 must equal the one the gate recorded.
  - Soundness: each olean is reproduced from its own gated source, given its imports' oleans, and each of those imports
    is checked in turn.
  - **Finding:** the first full pass (g3run1) found 110 of 111 identical. The exception was
    CN1/Numerics/AxiomCheck.olean, which was built from an OLDER source (a doc comment naming CN-1/W-D and KT-CN1;
    package HCN) and declares nothing. The stale file is kept in vendor_removed/stale_olean_2026-10-24/, and the
    recompiled olean replaced it. dry2's G3 then found all 111 identical.
- **G4, library roots and orphans (static_gate.py (e), (f)).**
  - No source file and no built olean may be rooted at a library root.
  - Every lean_lib has a non-library name, and globs rooted at its own name.
  - The lakefile md5 is pinned.
  - Every built .olean has its source, and every scanned source has its olean.
  - The 10 orphan oleans of CN1Challenges/ and HCNNegControls/, whose sources were removed earlier, were moved,
    reversibly, to vendor_removed/build_orphans_2026-10-24/.
- **G5, identity (kt_postcheck2.py).**
  - The result has exactly one target, and it is the post file's root.
  - The provenance md5s of run_one.py, dupscan.py and boclean equal the harness manifest's; the tar and closure_audit
    md5s equal their pins.
  - The spec md5 equals the specs MANIFEST entry, and the spec file is that root's.
  - Controls N10–N13 cover these, together with N1–N9, which are kept.
- **K-L6, as bb decided.** The identical-duplicate count is frozen per root from dry2 into `duplicate_identical_equal`,
  and a later run must equal it (control N13).
- **G6, dry run dry2 (NOT COUNTED).** `run_kt.sh` v3 ran over the 29 dOf roots in specs_frozen2 from 12:00 to
  13:31 EDT on 2026-10-24, under harness manifest cf81d2732d0b081d7b3f8f0c5220f89f.
  - Every Lean-side step passed: INPUTS VERIFIED, GATE PASS, EXT CHECK PASS, and G3 PASS (111 of 111 modules
    byte-identical). All 29 roots had `ok = true`, the closures matched dry1, and each lower root had exactly the one
    OAI edge.
  - **Its final line is KT AUDIT FAIL, and the cause is a lead bug in the new G5 identity rule.** The rule compared the
    `targets[0]` object, `{name, kind, statement, …}`, with the root name, so it failed all 29 roots.
  - The fix compares `targets[0].name` and requires exactly one target. The buggy file is kept as
    kt_postcheck2_g5bug.py. With the fix, the postcheck ALONE was rerun over dry2's unchanged JSONs, giving 29 of 29
    POSTCHECK PASS (outputs in dry2_postcheck_rerun/). The provenance it checks does not include the postcheck itself.
  - So no run has yet passed end to end under the final manifest, 77158f06e7976d1e2d4f8e61ccae28a9. The next dry run
    (dry3, over the 28 challenge-named roots once Phase 2b exists) must, before any counted run.
  - The identical-duplicate counts were frozen from dry2 into specs_frozen3, and all 29 dry2 results pass against it.
- **Incident, 2026-10-24 (recorded; reviewed by bb in Add.4).** The first G3 attempt used `lake build --no-build`. Run
  as root under `env -i`, git refused the user-owned package repositories ("dubious ownership"), and lake treated
  that as a URL change: it deleted and re-cloned all 42 shared packages in [local path] replay tools]/.lake/packages.
  - The packages were restored, with the user's approval, from an APFS clone copy of
    [local path]. bb verified the restore independently in Add.4: the revisions, the
    23 patches byte-identical to upstream, the toolchain, and byte-identical recompiles.
  - The harness never calls lake or git.

**md5 table (generated by the lead with hashlib, 2026-10-24).**

| file | md5 |
|---|---|
| HARNESS_MANIFEST.json | `77158f06e7976d1e2d4f8e61ccae28a9` |
| run_kt.sh | `796f7857e541af296a94c5e90b9fb232` |
| verify_inputs.py | `a6d19d067d9b9c5e80b4d4c4145e7d8a` |
| bin/run_one.py | `18ba457bed40e79997c2a21278c5cf3d` |
| bin/dupscan.py | `bd7111d2ea3422ebb3ce104a4ff2ea72` |
| bin/boclean_pinned.sh | `fd72b6703c1975a0b36bdd48450558fc` |
| kt_postcheck2.py | `81796e99c1d46b5f04ca6e736bcb1afe` |
| static_gate.py | `b625a0a59cc28b5247c0e4e8fb3b9e29` |
| olean_ext_check.py | `5bec027da2cbe3db93982e79f0fa5539` |
| g3_recompile.py | `2ad80ebd21a7e4b1be9a8d4a4827cd55` |
| ext/ext_allow_v1.json | `a25e8e2a9a6635175264cb4d6079b528` |
| tp_2d26f03f8.tar | `a0dc8cff202dc6388e961d79ee8b9b1f` |
| specs_frozen2/MANIFEST.json | `9e1815f4810075a03f7b456f619d94db` |
| specs_frozen3/MANIFEST.json | `1e474030a0f60237482f5ddf74d00ab3` |
| gate_controls.py | `dcbee4ce237cc08cbba6766a0a800cfd` |
| postcheck_controls.py | `5c040138f95ef99736bc99b92fa6524b` |
| verify_controls.py | `3ca773bb19cce540b996e2acabe4872e` |
| pin_specs.py | `5b9ff1379504baaa354d4c5933aa473a` |
| make_harness_manifest.py | `b0694497dc406bb4b982417a3c025407` |
| gate_fixture2/src/Evil.lean | `7bc6c91d7678824f13c1736a381840d7` |
| gate_fixture2/.lake/build/lib/lean/BoundariesOfClass/Evil.olean | `22e7616a53243a793172604b619fe4bd` |
| dry2/run_kt.log | `548712794de8be0db70a80f1e7beddeb` |
| dry2/sources.json | `7f37a3d8160ce6c1034898f5b443e7e6` |
| dry2/g3/G3_RESULT.json | `e85f35144f39cfa2c1b57cd1af4b5ee0` |
| dry2/ext.json | `5366e10b7c8c1f2ecb1d0fe5c2b0bd35` |
| g3run1/G3_RESULT.json | `c75e0c94fcbc8c09a1e18e8ea3bfbaf8` |
| restore_check/recompile_compare.sh | `250091a0c5c1766f6f479a04d4b8e1c7` |
| kt_postcheck2_g5bug.py | `e24fd4e2eadecc307b2f78ba78255af7` |
| static_gate_pre_g1.py | `be6146a64b1fbc3e9d79f5ceb42f649b` |
| bin/run_one_pre_g2.py | `4b3c1f4dba193448ae1db86fe8055593` |
| run_kt_pre_g2.sh | `64035040f239955573de9dd7ab526274` |
| kt_postcheck2_pre_g5.py | `f44d0f386cd737e9dac002768ddcfbc1` |
| DRY2_MD5S.txt (every dry2 JSON and rerun postcheck output) | `7b196666ed1d027099740529fad1dbcf` |

**Harness version 3.1 (bb REVIEW_EHC1_V2 Add.5 H1–H5; the user approved the fix plan through bb's relay. Lead,
2026-10-24.)** This supersedes version 3 wherever they differ. The harness manifest a run must be given is the one in
this block's generated table.

- **H1, lying instances.** bb's fixtures (B), `instance lyingDec (a b : String) : Decidable (a = b) := … sorry`, and
  (C), `instance inhabNat : Inhabited Nat := ⟨42⟩`, passed version 3. Neither needs to be in any root's closure to
  change what the in-process audit script computes. Now:
  - `sorry` and `admit` are denied words in every scanned source. The real tree has none.
  - **Solution files.** An instance must have head Decidable or DecidablePred, and the HEAD of its proposition (P in
    `DecidablePred P`, or in `Decidable (P …)`) must be a constant that a def, abbrev, structure, inductive or class
    in the scanned sources declares, and not one of the instance's own binder names. So `Decidable (a = b)` fails:
    its head is `=`.
  - **Vendored files.** Only the 7 instances of tenth-discriminant v1.2.0 may appear, each pinned by path and by the
    md5 of its declaration text:
    - CN1 SplitPrime SqfBelow;
    - HCN Range SqfBelow69;
    - IdealZeta finite_nonZeroDivisors_absNorm_eq;
    - ClassLower PairsOK and ClassCert;
    - NotRep NotRep and NotRepYNonzero.

    A bare head allowlist of {DecidablePred} would have rejected the vendored Decidable and Finite instances; this
    rule does not.
  - **The backstop (olean_ext_check.py --instances).** The harness's own script decodes the instanceExtension
    entries of every solution and vendored olean: an `unsafeCast` to `ScopedEnvExtension.Entry InstanceEntry`, in
    harness code, which is neither scanned nor solution-importing. The instance names per module must EQUAL
    ext/inst_allow_v1.json: 9 names, including the automatic `_sizeOf_inst` of the vendored structures QuadInt and
    BWit. The number of decoded names must equal the extension's entry count.
  - **Controls.**
    - gate_controls:
      - H1B_LyingDecidable (denied `sorry`; no project constant);
      - H1C_InhabitedNat;
      - H1_PriorityInstance (`(priority := high)`; fails closed);
      - H1_DecidableNoProjectConst;
      - an unpinned vendored instance;
      - the clean file now carries a project-predicate DecidablePred instance and passes.
    - Backstop fixture gate_fixture3/src/Evil2.lean, compiled and never imported: it FAILS on the instance names
      (extra inhabNat and lyingDec) and on unificationHintExtension (not on the allowlist).
- **H2, identifier components.** Every dot-separated component of every identifier is checked against Lean, IO,
  BaseIO, EIO, ST, EStateM, CoreM, MetaM, TermElabM, CommandElabM, TacticM, MacroM and `unsafe*`. So
  `_root_.Lean.Name`, `_root_.IO.Process.exit` and `Foo.unsafeThing` fail, while `_root_.Nat.succ` passes. The real
  tree passes with no exceptions. Controls H2_RootLean, H2_RootIOExit and H2_DottedUnsafe.
- **H3, `unif_hint`.** It is now a denied word (control H3_UnifHint, indented), and the backstop rejects
  unificationHintExtension (control Evil2).
- **H4, staged aborts (run_kt.sh).** Each stage gates the next:
  - static gate, then abort;
  - extension check, then abort;
  - G3, then abort;
  - only then the audits.

  The order matters. G3 COMPILES solution sources, and compiling runs a source's #eval or elaborator code, so the
  gate must come first. G3's compiles IMPORT project oleans, so the extension check (no initializer, elaborator or
  instance entries outside the pins) must also come before G3. Every exit path writes DONE (an EXIT trap).
  Live controls (h45_controls.py):
  - H4a: the real project with a wrong lakefile md5 gives "ABORTED after the static gate", with no later output.
  - H4b: a fixture project with a gate-clean source whose olean is the forged Evil.olean gives GATE PASS, then
    EXT CHECK FAIL and "ABORTED after the olean extension check". No G3 directory and no Telperion extraction exist.
- **H5, TOCTOU.** G3 writes OLEANS.json, the md5 of every olean it verified. After the audits, reverify_oleans.py
  requires every md5 to be unchanged and no new olean under the audited roots, or the run FAILS. Control H5: a true
  record gives UNCHANGED (111 oleans), and a record with one md5 changed gives CHANGED.
- **Every suite, rerun under the version-3.1 manifest:**
  - GATE CONTROLS PASS;
  - the extension check: Evil FAIL (12), Evil2 FAIL (2), real tree PASS;
  - VERIFY CONTROLS PASS;
  - postcheck CONTROLS PASS (29 positive, N1–N13);
  - H4/H5 CONTROLS PASS.
- **Known limit.** A Phase 2b solution that adds a structure gets an automatic `_sizeOf_inst` instance, and any
  instance must be added to ext/inst_allow_v1.json, which is a harness file. The new pins are then part of the
  harness delta bb reviews before dry3.

- **dry2b: the first end-to-end pass under the final manifest (NOT COUNTED).** `run_kt.sh ac51a1aab8395cad36749632d608d5bd
  specs_frozen3 1e474030a0f60237482f5ddf74d00ab3 ehc1/lean 560fbda356eba90d77d10931292ab47a dry2b` ran from
  13:56 to 15:27 EDT on 2026-10-24.
  - Steps: INPUTS VERIFIED; GATE PASS; EXT CHECK PASS (with instance names); G3 PASS (111/111 byte-identical); 29/29
    roots ok with POSTCHECK PASS (including the frozen identical-duplicate counts); OLEANS UNCHANGED (0 changed,
    0 new); final line **KT AUDIT PASS**.
  - The closure size, edges, non-library modules, axioms and third-party modules equal dry1's for all 29 roots.
  - Per-file md5s are in DRY2B_MD5S.txt.
  - This answers G6 for the harness itself. dry3, over the 28 challenge-named roots in counted mode, still has to pass
    after Phase 2b, under this manifest or a successor that bb has reviewed.

**md5 table, version 3.1 (generated by the lead with hashlib, 2026-10-24).**

| file | md5 |
|---|---|
| HARNESS_MANIFEST.json | `ac51a1aab8395cad36749632d608d5bd` |
| run_kt.sh | `f941c9b8cba4c0206b097b18f084a0c1` |
| verify_inputs.py | `5f36d81fa78b2b9628c568c35762632e` |
| bin/run_one.py | `18ba457bed40e79997c2a21278c5cf3d` |
| bin/dupscan.py | `bd7111d2ea3422ebb3ce104a4ff2ea72` |
| bin/boclean_pinned.sh | `fd72b6703c1975a0b36bdd48450558fc` |
| kt_postcheck2.py | `81796e99c1d46b5f04ca6e736bcb1afe` |
| static_gate.py | `316b37cfe29a82a5ca38ee8a39f64854` |
| olean_ext_check.py | `752b524e03a5921cf75f3e91094a6f00` |
| g3_recompile.py | `439a126778e5eaf35708545236ff9075` |
| reverify_oleans.py | `d8c89c01a00cc2584884d7eab3550b5b` |
| ext/ext_allow_v1.json | `a25e8e2a9a6635175264cb4d6079b528` |
| ext/inst_allow_v1.json | `f1623aea8a0381e69fed3199c92373b8` |
| tp_2d26f03f8.tar | `a0dc8cff202dc6388e961d79ee8b9b1f` |
| specs_frozen3/MANIFEST.json | `1e474030a0f60237482f5ddf74d00ab3` |
| gate_controls.py | `940db0fa3697f6e4e629622e9d6b8f45` |
| h45_controls.py | `06592e96ee4cf5982a67143a28bd3bcc` |
| postcheck_controls.py | `5c040138f95ef99736bc99b92fa6524b` |
| verify_controls.py | `3ca773bb19cce540b996e2acabe4872e` |
| gate_fixture3/src/Evil2.lean | `438e1179381492a5b03e4d0bc5d76325` |
| gate_fixture3/.lake/build/lib/lean/BoundariesOfClass/Evil2.olean | `ae3e40eef5f28633d42307d6f22dcba7` |
| dry2b/run_kt.log | `313cd6f951b2cc8f86a5cf2f304791d1` |
| DRY2B_MD5S.txt | `f2ee914d87268cd08432c7647b1be300` |

**Harness version 3.2 (bb REVIEW_EHC1_V2 Add.6 H1-r1 to H1-r3, inside the H1 fix plan the user approved; lead,
2026-10-24).** This supersedes version 3.1 wherever they differ.

- **H1-r1, sorry-equivalents.**
  - `sorryAx` and `lcProof` are denied words and denied identifier components (as are `sorry` and `admit`). Controls
    H1r1_SorryAxInstance and H1r1_LcProofTheorem.
  - **An axiom audit of every pinned instance constant.** specs/INSTANCES.spec.json has as its targets the 9 names of
    ext/inst_allow_v1.json, with its 6 vendored modules as imports. Axioms must be within {propext, Quot.sound,
    Classical.choice}, and sorryAx and lcProof must be absent. run_kt.sh runs it after G3 and before any root audit,
    and aborts on failure. verify_inputs requires the spec to be listed in the specs MANIFEST (control V11). On the
    real tree it gives ok = true. Per instance: `ClassCert.decidable` uses propext only; four use no axioms; four use
    the standard three.
  - Control `ctl_sorry`: auditing gate_fixture3's lyingDec and inhabNat gives ok = false. The audit script itself
    aborted with "Aborting evaluation since the expression depends on the 'sorry' axiom". Importing the fixture made
    the audit's own String comparisons use the lying instance, which is bb's H1 seen live; the audit therefore fails,
    as required.
  - Control `lcProof`: the kernel refuses to compile an instance proved by lcProof ("invalid declaration, it uses
    unsafe declaration"), so lcProof can occur only in `unsafe` code, which the gate denies and the closure audit
    forbids (gate_fixture4/KERNEL_REFUSAL.txt).
- **H1-r2.** An instance's proposition head must be declared by def, structure, inductive or class; abbrev no longer
  counts, since instance keys unfold reducible heads. Control H1r2_AbbrevHead.
- **H1-r3, vendored bodies.** verify_inputs.py `--project` (always passed by run_kt.sh) requires every file of the
  pinned ext/vendor_md5s_v1.txt to have its listed md5. That file is a copy of ehc1/vendor_md5s.txt: 76
  files of tenth-discriminant v1.2.0, all OK. It also requires CN1/, HCN/ and HCNChallenges/ to contain no unlisted
  .lean file. Controls V9 (an edited vendored body) and V10 (an extra vendored file). The H4b fixture now carries the
  vendored sources, so it still reaches the gate.
- **Standing rule (bb).** Any change to ext/inst_allow_v1.json (for example in Phase 2b) goes to bb with each new
  instance's full body, and its constant is added to INSTANCES.spec.json.
- **Suites under manifest 99bb3545dfed2f91def523c98c5aed4b:**
  - GATE CONTROLS PASS;
  - VERIFY CONTROLS PASS (V1–V11);
  - postcheck CONTROLS PASS;
  - H4/H5 CONTROLS PASS;
  - the instance audit: real ok, ctl_sorry FAIL.

- **dry2c: an end-to-end pass under the version-3.2 manifest (NOT COUNTED).** `run_kt.sh 99bb3545dfed2f91def523c98c5aed4b
  specs_frozen4 ce8f45f399dd1f63199c835433394559 ehc1/lean 560fbda356eba90d77d10931292ab47a dry2c` ran from 17:20
  to 18:54 EDT on 2026-10-24.
  - Steps: INPUTS VERIFIED (76 vendored sources checked); GATE PASS; EXT CHECK PASS; G3 111/111; the INSTANCES audit
    ok; 29/29 roots ok with POSTCHECK PASS; OLEANS UNCHANGED; final line **KT AUDIT PASS**.
  - Closures equal dry1's for all 29 roots (0 differences).
  - Per-file md5s are in DRY2C_MD5S.txt.

**md5 table, version 3.2 (generated by the lead with hashlib, 2026-10-24).**

| file | md5 |
|---|---|
| HARNESS_MANIFEST.json | `99bb3545dfed2f91def523c98c5aed4b` |
| run_kt.sh | `cbdc1d884e92e9dae8e2e3ee6c301d26` |
| verify_inputs.py | `88468b011688ee5eb39fa44138d072e5` |
| static_gate.py | `0dbe5a824f8f352284099ef3eca80fe7` |
| ext/vendor_md5s_v1.txt | `0dc30f3ede1cfc96bff1a43915ebe818` |
| specs_frozen4/MANIFEST.json | `ce8f45f399dd1f63199c835433394559` |
| specs_frozen4/INSTANCES.spec.json | `ee74917df7524d40c0f449f7a3c388c3` |
| gate_controls.py | `f570f189712c0b59cc61aa8667e6ab97` |
| verify_controls.py | `b5ac99a266347b12e73e944f64b9490c` |
| h45_controls.py | `0e59c3e9dc5f0b3048514fff5e4eaa07` |
| gate_fixture4/src/Evil3.lean | `9b14b00e73039c40eb3472d9c90a2aac` |
| gate_fixture4/KERNEL_REFUSAL.txt | `a0de1f5f87c6c3af4f92a78de25fb683` |
| h1r/ctl_sorry.spec.json | `a18d4eaa9511d8b08fd861c6e1ec10d6` |
| h1r/ctl_sorry.json | `33b9c700da9b5c3a5ce8e908d37194e9` |
| h1r/CTL_SORRY_NOTE.txt | `80e8b3219e1210ff13d8cbe78448ed15` |
| h1r/INSTANCES_real.json | `f120590c6c64391037e2d740ceb84d65` |
| dry2c/run_kt.log | `f7ced26af937219a2d824c5223509b82` |
| dry2c/INSTANCES.json | `6f70fdae21d51a66b2a62bd62cddb324` |
| DRY2C_MD5S.txt | `07e9450ae11f37abfeb7e0a818143602` |

**Harness version 3.3 and Phase 2b (lead, 2026-10-24).** These add the challenge-named solution and the lake-free
Comparator of item 5(e). This block supersedes version 3.2 wherever they differ.

- **Phase 2b, built by the lead with the user's word** ("Lead starts now", 2026-10-24).
  - BoundariesOfClass/Main.lean, the solution's main module, declares the 18 challenge theorems that no solution
    module had declared under their challenge names:
    - the 2 lower bounds;
    - existsUnique_LFunction_factorisation;
    - the 2 cutoffs;
    - the 10 thresholds;
    - the 3 lower thresholds.

    The other 10 names were already declared in the CNF, PV and primitivity modules.
  - The bridge is `abs_discr_eq_dOf`, |disc K| = dOf m, built from ClassNumberFormula.natAbs_discr_eq and a LOCAL
    `disc_eq_dOf'` (rfl). CN1.Finite.Bridge, which 3(a) denies, is not used.
  - existsUnique comes from exists_LFunction_factorisation, Primitivity.eq_of_LFunction_eq, and the nonvanishing
    ζ(s) ≠ 0 for Re s > 1.
  - It was compiled with plain lean (no lake), and its olean was installed in the project build. The gate passes with
    37 solution files.
  - The `pp.all` types of all 28 names are byte-identical between the challenge and the solution environments
    (phase2b/scratch/types_*.out, both fb068cda…).
- **The specs.** make_specs_challenge.py generated the 28 challenge-named specs: 17 lower, 5 cnf (including
  existsUnique, which uses the PV allowlist and a PREDICTED exact set) and 6 pv.
  - With INSTANCES carried over, they make specs_ch1. Counted-mode verify_inputs passes, with ROOTS equal to
    BoundaryV2's 28 theorems.
  - **dry3a** (counted-mode configuration, discovery) passed end to end. The predicted existsUnique set held.
  - **3(a) was frozen from dry3a:** the same 33 CN1/HCN modules as dry1, so the bridge added none. The
    identical-duplicate counts were frozen from dry3a too, giving specs_ch3.
  - **dry3** (frozen, counted-mode configuration) passed end to end: 28/28 roots and INSTANCES, KT AUDIT PASS.
- **The lake-free Comparator (5(e); bb REVIEW_COMPARATOR_LAKEFREE.md and Add.1, the user's word "Yes, after bb
  passes").**
  - [local path] tools]/comparator-nolake is a plain-cp root-owned copy of v4.34.0 with its own .lake/packages. It has ONE
    patched hunk, in safeLakeBuild: it refuses unless the prebuilt olean exists.
  - `git diff v4.34.0` = that hunk plus the toolchain bump.
  - Built once in the copy (49 s, no delete or clone lines; the shared packages untouched). Binary md5
    2da1112fb2c112fcff9ab5adbc4b7a3a.
  - run_comparator.sh runs, in order:
    - refuse on an inherited LEAN_PATH;
    - C1, challenge_check.py: BoundaryV2 (fc55db12) recompiled with plain lean must be byte-identical to the olean
      Comparator reads;
    - C4: every audited olean unchanged since G3, and the challenge olean unchanged since C1;
    - LEAN_PATH built in the wrapper and required to EQUAL ext/leanpath_pin.txt;
    - comparator-nolake with enable_nanoda and an explicit env (pinned lean4export b8b81a76 and nanoda f6268f7a).
  - run_kt.sh runs it in counted mode after INSTANCES and before the root audits, and aborts on failure.
  - **Controls:**
    - (a) the stock tests with plain-lean prebuilt fixtures: 19/19 as expected (numeric_namespace skipped, since it
      needs a custom lakefile);
    - (b) tampered challenge 660 → 661: "statement do not match";
    - (c) a skipKernelTC false lemma: rejected by nanoda AND the Lean kernel with nanoda on, and by the Lean kernel
      ("declaration type mismatch") with nanoda off;
    - (d) a missing solution olean: "REFUSED (lake-free patch)";
    - (e) a stale challenge olean: C1 REFUSED;
    - (f) sorry: "Illegal axiom detected: 'sorryAx'";
    - (g) an inherited LEAN_PATH: wrapper REFUSED.
  - **A first standalone run on the 28 theorems** (cmp_dry2): both kernels accept, "Your solution is okay!", about
    8 minutes.
- **C7, the sandbox.** landrun on macOS is the pass-through shim, so lean4export and the replays run unsandboxed. That
  is acceptable only because the static gate, the olean extension backstop (initializers, elaborators, instances) and
  G3 all run first, and the run aborts if any of them fails.
- **Control suites under the v3.3 manifest:**
  - GATE CONTROLS PASS;
  - VERIFY CONTROLS PASS. V8 is redefined: counted mode with one challenge root dropped gives REFUSED, since the old
    dOf-roots V8 no longer applies;
  - postcheck CONTROLS PASS;
  - H4/H5 CONTROLS PASS;
  - the extension check: Evil FAIL, real PASS;
  - CMP CONTROLS PASS.

- **dry3c: the end-to-end pass under the v3.3 manifest, in counted-mode configuration (NOT COUNTED).**
  `run_kt.sh 7aeb5c3272939560aadb75bc846fb44f specs_ch3 bb696ba486aedf1660286798cf519b2a ehc1/lean
  560fbda356eba90d77d10931292ab47a dry3c <BoundaryV2.lean> fc55db128ee8596029634ec52e9dea15` ran from 2026-10-24 23:16 to
  10-25 00:49 EDT.
  - Steps: INPUTS VERIFIED (28 challenge roots, 76 vendored sources); GATE PASS; EXT CHECK PASS; G3 112/112;
    INSTANCES ok; **COMPARATOR PASS**, with nanoda and the Lean kernel both accepting; 28/28 roots with POSTCHECK
    PASS; OLEANS UNCHANGED; final line **KT AUDIT PASS**.
  - Per-file md5s are in DRY3C_MD5S.txt.

**md5 table, version 3.3 (generated by the lead with hashlib, 2026-10-25).**

| file | md5 |
|---|---|
| HARNESS_MANIFEST.json | `7aeb5c3272939560aadb75bc846fb44f` |
| run_kt.sh | `1d550c166355fad021733ddc06876494` |
| verify_inputs.py | `823dd6d2b280b99034ef7360b428a714` |
| run_comparator.sh | `37bef81f12d2a143f38bf42f871e8053` |
| challenge_check.py | `4d65385c38b94756785591e9f04ab0c2` |
| ext/leanpath_pin.txt | `2fec4d313d304c311806e00d506f2b25` |
| make_specs_challenge.py | `5e64db322f3e89888d2675a84a425276` |
| pin_specs.py | `a4056a5a748156fb6ba2fef790d6a4e7` |
| specs_ch3/MANIFEST.json | `bb696ba486aedf1660286798cf519b2a` |
| specs_ch2/FROZEN_FROM.json | `e1e2d56b33671ddceb4338f88f360013` |
| verify_controls.py | `b82d1e6fe73ccfbc24236ac593fc92eb` |
| comparator_nolake/comparator_nolake.patch | `8cd410ca38daf7de6b6617ed7ac229dd` |
| comparator_nolake/git_diff_v4340.txt | `147b0096279e2e6c8a0f96fcf55884bf` |
| comparator_nolake/PATCH_AND_WRAPPER.md | `b21baafa496ed1618b615d5e6be85496` |
| comparator_nolake/run_stock_tests.py | `c603e54880ca6690dfc1a86a29ac2b5b` |
| comparator_nolake/cmp_controls.py | `d10a96270992489a3a308d91e4e413c3` |
| comparator_nolake/ctl3.out | `71fe0b2ae68cadd675d9cf92474b12d0` |
| comparator_nolake/build.log | `c6d407162a1378a3253a06f3ebb09d90` |
| dry3a/run_kt.log | `40903db3eb87577bf662a8fc4c9f8ad2` |
| dry3/run_kt.log | `d332742ae51faf1d20b544fc7d2f10f1` |
| dry3c/run_kt.log | `9f94b8b54235c2fcc520b433ee708aba` |
| DRY3C_MD5S.txt | `91a0616848218da75db07dd6ddbeda15` |
| run_kt_pre_cmp.sh | `cbdc1d884e92e9dae8e2e3ee6c301d26` |
| verify_inputs_pre_cmp.py | `88468b011688ee5eb39fa44138d072e5` |
| verify_controls_pre_v8.py | `b5ac99a266347b12e73e944f64b9490c` |
| pin_specs_pre_inst.py | `5b9ff1379504baaa354d4c5933aa473a` |
| [local path] tools]/comparator-nolake/.lake/build/bin/comparator | `2da1112fb2c112fcff9ab5adbc4b7a3a` |
| ehc1/lean/BoundariesOfClass/Main.lean | `f111c2d8fb65797fa5f539e2f59bef77` |
| ehc1/lean/.lake/build/lib/lean/BoundariesOfClass/Main.olean | `2f7093b23a57282a7fcdb3597e6715d4` |
| ehc1/phase2b/scratch/types_Challenge.out | `fb068cda5ba96360943bcb2bce55baff` |
| ehc1/phase2b/scratch/types_Solution2.out | `fb068cda5ba96360943bcb2bce55baff` |
| static_gate_pre_h1r.py | `316b37cfe29a82a5ca38ee8a39f64854` |
| verify_inputs_pre_h1r.py | `5f36d81fa78b2b9628c568c35762632e` |
| run_kt_pre_h1r.sh | `f941c9b8cba4c0206b097b18f084a0c1` |
| gate_controls_pre_h1r.py | `940db0fa3697f6e4e629622e9d6b8f45` |
| verify_controls_pre_h1r.py | `3ca773bb19cce540b996e2acabe4872e` |
| h45_controls_pre_h1r.py | `06592e96ee4cf5982a67143a28bd3bcc` |
| static_gate_pre_h.py | `b625a0a59cc28b5247c0e4e8fb3b9e29` |
| olean_ext_check_pre_h.py | `5bec027da2cbe3db93982e79f0fa5539` |
| run_kt_pre_h.sh | `796f7857e541af296a94c5e90b9fb232` |
| g3_recompile_pre_h.py | `2ad80ebd21a7e4b1be9a8d4a4827cd55` |
| gate_controls_pre_h.py | `dcbee4ce237cc08cbba6766a0a800cfd` |

**(a) The closure walk** runs over the solution theorems. Its axiom set must equal Lean's `collectAxioms` for the
same constants, compared as `Name` sets inside Lean, not as printed text. Both must equal
{propext, Classical.choice, Quot.sound}.

**(b) Root declaration check.** The 28 statement names, and every solution-side root, are declared only in the
solution's main module. No module in the audit environment's import closure declares a colliding name. The check is run
on the environment: for each root, the module of origin is printed and must be the solution module. Precedent: the
HCNChallenges/HCN.Main collision named in 3(f).
- **The duplicate-declaration scan (revision 4) is required.** At this pin a re-declaration of an existing name with the
  same type imports silently: the environment keeps the LAST copy, while `getModuleIdxFor?` and `collectAxioms` report
  the FIRST (bb V1; header). So the origin check alone prints the first module, and misses both an axiom-clean
  re-declaration and the solution-first order (TELPERION_MAP §1.1, "Found weakness"; bb V1). The scan walks `env.header.moduleData`
  and fails when a closure name is declared by two imported modules with different values (identical realised
  duplicates such as equation lemmas are counted and reported, not failed). Dry-run evidence: the clean re-declaration
  toy passes the old checks (json `104563bb`) and fails the scan ("declared DIFFERENTLY by 2 imported modules", json
  `97ebd05e`).
- The origin check is kept as well (C1a, C1b, C-CNF6, C-CNF7, C-PV6).
- **When the full profile closes T1 (bb V1).** In both import orders, but only if all of these hold: (1) the pinned
  `valueOf?` template, which reads theorem values (V3; telperion-o's part); (2) `check_duplicate_declarations = true`;
  (3) the audit environment contains the Comparator environment; (4) no in-process forgery (V4; telperion-o's kill
  gates). Under these, challenge-first is caught by the origin check, by `collectAxioms` vs the walk
  (`axioms_consistent`) and by the duplicate scan; solution-first by `sorryAx` in the walk and by the duplicate scan; and
  both by the forbidden-import rule of 3(f). lean4export exports the environment's single copy of each name and both
  kernels re-check every exported declaration, so the soundness of the exported closure does not depend on duplicates.

**(c) Attribute queries.** These are attributes, not constants, so they are queried separately over every closure
constant. `implemented_by`, `extern`, `csimp` and any `@[irreducible_def]` wrappers are listed. They are expected to be
empty for every solution-side constant, and to match the HCN audit for the vendored ones.

**(d) Grep (supporting evidence only).** Over all BoundariesOfClass sources: `sorry`, `native_decide`, `ofReduceBool`,
`trustCompiler`, `implemented_by`, `extern`, `unsafe`, `debug.skipKernelTC`, `set_option maxRecDepth` beyond the vendored
modules' values.

**(e) Comparator** compares against the pinned challenge md5:
- under the Lean kernel, and under nanoda;
- with toolchain v4.34.1 and Mathlib d13f23b;
- via the landrun shim, as in HCN;
- with the export comparison the paper asks for (the lean4export digest of the challenge's 28 statements versus the
  solution's).

**(f) The controls table.** It is pre-registered: each control states its expected outcome and its expected failure
message or matched substring before it is run.

| # | control | expected |
|---|---|---|
| C1 | origin check (T1) on the real solution environment | every root's module of origin is the solution module; `env.header.moduleNames` contains no `*Challenges` or `*NegControls` module; the duplicate scan reports no differing duplicate |
| C1a | **positive control, solution imported FIRST, then BoundaryV2** (revision 5, bb V1; the dangerous order) | closure-audit FAIL: `sorryAx` in the closure (the walk sees the challenge's copies); `duplicate_decl` for the roots; `forbidden_import BoundariesOfClassChallenges.*`. The origin check and `#print axioms` alone look clean here, which is why they do not suffice |
| C1b | **positive control, BoundaryV2 imported FIRST, then the solution** (revision 5, bb V1) | closure-audit FAIL: `axioms_consistent = false` (collectAxioms reports the first copy's `sorryAx`, the walk the solution's); origin check flags the challenge module; `duplicate_decl` for the roots; `forbidden_import BoundariesOfClassChallenges.*` |
| C2 | SkipKernel: a false lemma admitted via `set_option debug.skipKernelTC true`, used by a copy of a solution theorem, with nanoda ON | REJECTED by both kernels: Lean kernel replay error, nanoda panic or reject |
| C3 | non-permitted axiom: a copy of a solution theorem through a new `axiom` | FAIL at the axiom-set check (5a) |
| C4 | `sorry` in a copy of a solution theorem | FAIL at 5a (`sorryAx`) |
| C5 | Comparator against each tampered challenge statement (2(b) large-field and cheap tampers) | Comparator REJECT, statement mismatch |
| C6 | the 2(c) negations: K1.lean's seven `not_*` and three `value_*` theorems, `hfin_false`, `F_antitone`, and probe/K1Match.lean | BUILD PASS (they are theorems), standard three axioms; K1Match compiles with exit 0 and no output (revision 5, bb K1-L3). The supporting tampered-numerics build is not registered: it has no named lemma and message yet, so it is withdrawn rather than left vague |
| C7 | root re-declaration: a module re-declaring an existing root name | FAIL, detected by 5b |
| C8 | an `implemented_by` decoy on a closure constant | DETECTED by 5c |
| C9 | an import of a `*NegControls` module into the audit environment | FAIL at 3(f) |
| C10 | classification decoy: a copy of (L′) whose proof references `CN1.Finite.classNumber_eq_one_of_mem_nine` through a vacuous `have` | FAIL at 3(b) and 3(d) |
| C11 | OAI decoy: a copy of (U′) whose proof references the OAI theorem, or any constant of T | FAIL at item 4 (U-edge set nonempty) |
| C12 | non-real-point decoy: a copy of (L′) applying `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re` at s = 2 + I | FAIL at item 4: an unexpected edge into T (revision 5, bb K-L5: the tool prints s but does not check it; telperion-o may add an s check, and then this row also expects that FAIL) |

**Controls from KT_CNF item 5.** C-CNF6 and C-CNF7 become origin checks (pv-o's finding below); C-CNF8 is reworded for
the merged challenge; the rest is verbatim.

| # | control | expected |
|---|---|---|
| C-CNF1 | `sorry`: a copy of S5's solution with the body replaced by `sorry` (NegControls) | FAIL at 5(a): `sorryAx` in the axiom set; Comparator REJECT |
| C-CNF2 | **OAI decoy:** a copy of S5's solution whose proof adds `have := @OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re` (a vacuous `have` keeps the constant in the term) | FAIL at item 4 (a constant of T in the closure), and at 3(a) |
| C-CNF3 | **class-sum decoy:** a copy of S5 whose proof references `BoundariesOfClass.Assembly.classSum_le_sq` through a vacuous `have` | FAIL at 3(a): HCN and `BoundariesOfClass.Assembly` modules in the closure. This is the registered failure |
| C-CNF4 | TU1, TL1, TU2, TC1 negations (2(b)) and the K_7 hypotheses witness | BUILD PASS (they are theorems) |
| C-CNF5 | Comparator against the challenge with each tamper of 2(b) and 2(c) substituted (TU1, TL1, TU2, TC1, TT1, TT2) | Comparator REJECT, statement mismatch, for each |
| C-CNF6 | origin check, replacing dupImport (as C-PV6) | in the solution environment every CNF root's module of origin is ClassNumberFormula.Main, and no `*Challenges` or `*NegControls` module is loaded |
| C-CNF7 | the superseded draft ClassNumberFormula.lean (`36ba4d75`) is never imported together with BoundaryV2.lean | origin check (as C-PV6): no `*Challenges` module other than the pinned BoundaryV2 in any environment, and the superseded draft in none; a dupImport is silent at this pin, so no "already declared" is expected |
| C-CNF8 | the frozen merged challenge BoundaryV2.lean compiled alone | exactly 28 `sorry` warnings and no other Lean diagnostic (BoundaryV2_compile.log) |
| C-CNF9 | detector positive control: ManifestCNF run on C-CNF2's decoy | the T/HCN count is > 0, so the manifest probe is shown to fire |

**Controls from KT_PV item 5.** C-PV7 is reworded for the merged challenge; C-PV6's "challenge module" is the merged
BoundaryV2.lean. The rest is verbatim, including pv-o's PRE-RUN column, which is evidence only (K12).

| # | control | file | expected | pre-run |
|---|---|---|---|---|
| C-PV1 | `sorry` solution: `BoundariesOfClass.classNumber_le_half_log` with body `sorry` (Mathlib only) | CPV1Sorry.lean; axiom check controls/CPV1Axioms.lean | FAIL at 5(a): `sorryAx` in the axiom set; Comparator REJECT | as expected: [propext, sorryAx, Classical.choice, Quot.sound] |
| C-PV2 | **OAI decoy:** P1 with a vacuous `have := @OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re` | CPV2OAIDecoy.lean (`decoy_oai_norm_sum_le_of_isPrimitive`) | FAIL at item 4 and 3(b) | built; the closure has 27,255 constants from OAI/PNT+/RK/HCN modules (controls/CPV8ManifestDecoy.out) |
| C-PV3 | **module-set decoy:** P1 with a vacuous `have := @CN1.Foundations.kroneckerChar` | CPV3ModuleDecoy.lean (`decoy_cn1_norm_sum_le_of_isPrimitive`) | FAIL at 3(b): CN1 modules in P1's set | built; the set acquires CN1.Foundations.{Basic, Character} |
| C-PV4 | the negations TPV1, TPV2, TLH1, TLH2, TUH1, TUH2, TPR1, TPR2 | <tag>.lean; axioms controls/NegAxioms.lean | BUILD PASS, standard axioms | as expected, all eight |
| C-PV5 | Comparator with each tampered challenge: TPV1, TPV2, TLH1, TLH2, TUH1, TUH2, TPR1, TT1, TT2 | Tampered/<tag>.lean (Mathlib only; each declares the challenge name with the tampered statement and `sorry`) | Comparator REJECT, statement mismatch, for each | files built; Comparator not run (audit) |
| C-PV6 | **origin check, replacing dupImport** (see below) | controls/CPV6Diag.lean, CPV6DiagRev.lean | in the solution environment every root's module of origin is the solution module, and no `*Challenges` or `*NegControls` module is loaded | see below |
| C-PV7 | the frozen merged challenge BoundaryV2.lean compiled alone | BoundaryV2_compile.log | as C-CNF8: exactly 28 `sorry` warnings and no other Lean diagnostic | pv-o pre-ran the standalone module (`a646519c`): six, nothing else |
| C-PV8 | detector positive control: the closure walk on C-PV2's and C-PV3's decoys and on the real P1 | controls/CPV8ManifestDecoy.lean | C-PV2: T count > 0; C-PV3: CN1 modules present; real P1: 0 and none | as expected: 27,255 / CN1.Foundations.{Basic, Character} / 0 and none |

**C-PV6: the dupImport control as first registered FAILED (unexpected outcome), and is replaced.** CORRECTION (bb V1, V1-r; lead, rev 5 r1): the text below, copied from KT_PV, describes the DIAGNOSTICS, not the environment. Per the header and 5(b): with same-type duplicates the environment, kernel, closure walk and lean4export hold the LAST import, while getModuleIdxFor? and collectAxioms report the FIRST. So CPV6DiagRev (solution first) is NOT clean: it is the dangerous case. Its environment holds the challenge's sorry, and the main-tree CPV6SolutionFirst shows "walk reaches sorryAx: true" for all six PV roots. Both orders are positive controls (C1a/C1b).
- The original expectation was that importing the challenge module and the solution together would FAIL with "already
  declared". At this pin (Lean v4.34.1) it does not.
- controls/CPV6DupImport.lean compiles with exit 0 and no diagnostic.
- controls/CPV6Diag.lean (challenge imported first) shows that the root constants come from the CHALLENGE module, with
  `sorryAx` in their axioms.
- controls/CPV6DiagRev.lean (solution first) shows that they come from the solution modules, with the standard three.
- So a duplicate import is silent, and the first import wins. This affects every track's dupImport control (KT_CNF
  C-CNF6 and C-CNF7, and KT v2's), and it was reported to the lead.
- **The replacement C-PV6:** the audit prints `Environment.getModuleIdxFor?` for each root in the solution environment
  and requires the solution module. It also requires that `env.header.moduleNames` contain no `*Challenges` or
  `*NegControls` module. The axiom check of 5(a) still applies. CPV6Diag is the positive control: it must be flagged.

**Controls for the new lower-bound statements.**

| # | control | expected |
|---|---|---|
| C13 | the nine lower-bound negations of 2(b) and `witness_2983` (LowerTampers.lean `35eda489`, LowerTampersRest.lean `4d18c8f0`) | BUILD PASS (they are theorems), standard three axioms; run with the origin check and duplicate scan of 3(f) on the NegControls environment |
| C14 | Comparator against the challenge with each 2(b) lower-bound tamper and each 2(c) tamper substituted (c1′ = 3/8, d0′ = 2150, (P′) 1/14, X′_2 = 2190, X′_4 = 8290, X′_100 = 8.6·10⁶, the 2⁴⁰ point at 17465) | Comparator REJECT, statement mismatch, for each. The tampered challenge files are not yet written (telperion-o's T3 tamper mode, or by hand) |
Kill: any control with an unexpected outcome, or any FAIL of the real run.

## 6. Independent replay (bb)

bb's replay:
- **Rebuild.** bb rebuilds from the md5-listed sources (vendor_md5s.txt, the BoundariesOfClass sources, the challenge),
  in a fresh copy.
- **Fresh clone of the release layout.** bb repeats the build in a fresh clone of the public layout: `formalization/`,
  the published-style lakefile with the OAI git dependency, and `scripts/apply_oai_patches.sh` as in tenth-discriminant
  v1.2.0. The pins are:
  - OAI is `https://github.com/openai/math` @ `adc7f1241b42e322a6451854ab7e4b4c146bf78a` / `lean`;
  - mathlib is at `d13f23b723b8a846827a245b89c10fc7d3f11612`;
  - PrimeNumberTheoremAnd is at `c39a751132c88b6e8080b74c74023fd95b3d8be0`;
  - `scripts/apply_oai_patches.sh` has md5 `9278c4226813add5f3c6e8f61a7c424c`, from the v1.2.0 tag;
  - the v1.2.0 hcn/formalization lake-manifest.json has md5 `178ab2fa64ee556e12f0a28465545186`.

  bb checks that the patched trees hash to item 7's values (the PNT+ and RK patch md5s).
- **Audit and Comparator.** bb reruns the closure audit (items 3–5) and Comparator under both kernels, and **reruns
  every control in the 5(f) table** (K3).
- **Numerics.** bb reruns numerics/ehc1_constants.py, calib.gp and the crossover script (R9: a crossover generator is
  added and md5-listed).
- **Constants.** bb re-derives the v2 constants independently.

**Additions for the merged package.**
- **The CNF and PV modules are copied verbatim** into the main tree (merge_cnf_pv_md5s.txt, md5
  `802d48dab9b93d96ff841481f6f79832`): ClassNumberFormula.{Invariants, CharSum, LOne, LOneEven, Residue, Main, MainEven}
  from the cnf copy, and PolyaVinogradov.{GaussSum, Geometric, Main, HalfLog, ClassNumber} and
  Primitivity.{Criterion, Kronecker, Field} from the pv copy. All fifteen md5s equal CNF_FACTS §3 and PV_FACTS §3
  (PV_FACTS `7780c7c3`, §2 identical to `552a8169`). Primitivity/Field.lean is `c0a903909ddbafb22ca7f89d6eda823c`; its last change from `986f22fe`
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
An AI read-back stands in for an operator read-back under the 2026-10-12 rule. It is never done under the user's
identity, and the building session never audits itself.

Kill: any mismatch not explained in writing.

## 7. Governance (unchanged from v1, plus)

As in v1:
- no pushes, PRs, posts, Zenodo or outside contact without the user's word;
- [local path] and hcn/lean are never modified (`git archive` reads are allowed);
- leanlock only; no `lake update`; no git stash;
- check df and STOP below 40 GB;
- md5s computed with `md5 -q` before they are quoted;
- attribution: OpenAI, LemmaLab, Chowla–Selberg.

New:
- **Public-facing text.** Lean docstrings and comments in `BoundariesOfClass*` carry no internal names or paths. Public
  commit trailers are Co-Authored-By only. The licence is Apache-2.0.
- **Attribution in the internal REPORT.** The d^{3/8} bound is credited to LemmaLab (Tao-thread comment 698484) as
  prior and primary. The lead's Theorem A is recorded as an independent derivation. The per-class minimum route is
  recorded as BEST.md's (ehc1-best-o), and the comparison with comment 698561 (posted anonymously; the linked Zenodo
  record names M. Jaswal) as in BEST.md §1. The public files credit OpenAI, LemmaLab and Chowla–Selberg.
- **Trust-base sentence (K10).** The REPORT names the patched third-party modules in the closure, with their patch md5s
  (computed here with `md5 -q`):
  - PrimeNumberTheoremAnd: patch [local path] replay tools]/patches/PrimeNumberTheoremAnd-lean4341.patch,
    md5 `2c0006d38407269b5978eda656db89ec`. The checkout is at c39a7511, and `git diff HEAD` has md5
    2f584140ec89a48b61f8b6bbdd7d9939 plus 47 files created by the patch.
  - rellich-kondrachov: patch md5 `f76118531c08035aa160c05bd9ed2567`, at 70f85d4c. Here `git diff HEAD` has the same md5.
  - The 4 PNT+ and 15 RK modules in the closure are listed by name from the audit's module-of-origin pass.

## STOP rule (K5)

Stop and report to the lead, without patching around the problem, on any of these:

- (i) a kill under **any** of items 0–7;
- (ii) a Lean numeric bracket that cannot reach the stated constant **at any L ≥ L0**. The proof must be uniform in L,
  never a finite scan; numerics §5's scan to L = 1000 is evidence only;
- (iii) **any route deviation**:
  - a NEW lemma not in the SCOPE manifest;
  - any change to the bracket set B;
  - a reused lemma outside the PROVED/CITED lists;
  - a PROVED or CITED statement whose hypotheses differ from SCOPE's reading (precedents: one_eighth_le_cst, R2; EFacts,
    K4);
  - a reused lemma that needs a forbidden module (item 3);
- (iv) any change to the audit script, the allowlists (3a–3g), the T definition or the edge rule (item 4);
- (v) **any edit to the challenge file** after it is frozen, not only a constant change. The pinned md5 is in the
  Comparator config;
- (vi) any need to modify the vendored modules, [local path] or the Comparator configuration;
- (vii) a PARI or Lean fact contradicting SCOPE's mathematics;
- (viii) disk below 40 GB, a permission prompt, or a stalled build;
- (ix) any item-5 result produced before this KT is in force. Such a result is void, and is reported as void.

**STOP additions (from KT_CNF and KT_PV):**
- any edit to BoundaryV2.lean after the freeze (this covers S1–S5 and P1–P6);
- any change to the module sets of 3(h);
- any CN1 module entering S1's, S2's, P1's, P2's or P3's closure; any ClassNumberFormula module entering P1's closure;
- any `classSum`, HCN or OAI constant in S5's, P4's or P5's closure;
- importing the superseded ClassNumberFormula.lean or PolyaVinogradov.lean drafts anywhere in the main tree.
A STOP report gives:
- the failing item;
- the evidence (log path and md5);
- a proposed remedy, which is not applied.

## Delta from v1, by bb finding

| finding | where it is addressed |
|---|---|
| K1 | 2(c): frozen bracket set B and the negation controls, filled against statements v2 |
| K2 | item 3 (allowlist; (b)–(g)) |
| K3 | item 5(a)–(c), (f), item 6 |
| K4 | item 3(g). The solution uses `HCN.Epstein.exists_classReps`, `IsHermite.one_le_formA` (ClassPartition.lean:262; internal :264) and `IsHermite.formA_le_absNorm` (:280; internal :282) directly, with no EFacts or CSFacts. This is done in Phase 2a: Common.lean dropped `eFacts` and the HCN.Assembly.LowerBound import |
| K5 | STOP rule |
| K6, K7 | item 4 |
| K8 | 2(b): six cheap tampers (CN-1/HCN theorems via the shared K_m), and the m = 2983 witness on hypotheses only |
| bb early 1–6 | 3(d), 5(f) C10–C12, 5(b), item 6 pins, 2(b) witness, item 7 attribution |
| K9 | item 1 |
| K10 | item 7 |
| K11 | 0 (S4) |
| K12 | header |
| S1–S10 | item 0 |
| R1 | 2(a); SCOPE corrected, with pre-edit copy SCOPE_pre_v2.md |
| R2 | 1a |
| R3, R4, R5, R6, R8, R9 | SCOPE v2, to be done with the v2 constants |
| R7 | 1b |
| R10 | header |

## Delta from revision 2 (revision 3)

| item | change |
|---|---|
| header | revision 3 status; KT_CNF v1 and KT_PV v1 r2 folded in |
| 0 | statements v2 rev 2 (`9ceeb7b5`, 28 theorems); 0(b) CNF and 0(c) PV fidelity, verbatim |
| 1 | (P′), (B*) and (T) manifests; (U′) = S5 follows KT_CNF; 1b(i) CNF and 1b(ii) PV manifests; 1c for CNF/PV |
| 2(a) | D(h) slack against the cumulative maximum (18.29 to 63.17 for v1; 6.98 to 18.29 for v2); calib_v2 rerun |
| 2(b) | the shared K_m module named (`BoundariesOfClassNegControls.Fields`, `ecf44fec`); tampers (P′''), (B*'), (T'4); CNF and PV tampers |
| 2(c) | tightness controls for (P′) and N = 4; CNF and PV tightness controls |
| 2(d) | the per-statement margin table |
| 3 | the scope of 3(a)–(g) restated; 3(h) CNF and PV allowlists and per-declaration module sets |
| 4 | the strong rule for S1–S5 and P1–P6 |
| 5 | C-CNF1–9 (C-CNF7, C-CNF8 reworded), C-PV1–8 (C-PV7 reworded), C13, C14 |
| 6 | the verbatim copies, their build, and the replay additions |
| STOP | the KT_CNF and KT_PV additions |

## Delta from revision 3 (revision 4)

| item | change |
|---|---|
| header | revision 4 status |
| 1b | must-contain: `HCN.CSAux.norm_tsum_T_le` replaced by the R2 route actually used (telperion-o's finding (i)); probe ClosureR2 |
| 2(d) | the lead's decision on the rows below 3× (no change, with the reason); statuses now PROVED in dOf form; N1 generator provenance |
| 3(d) | the outside allowlist is the four HCN class-partition constants, one line each (telperion-o's finding (ii)); probe ClosureR2_3d |
| 5 | the audit tool named (closure_audit KT profile, 2d26f03f8); the duplicate-declaration scan required in 5(b); the origin check kept |

## Delta from revision 4 (revision 5, ehc1-o's part)

| bb finding | where addressed |
|---|---|
| statements (Q2 optional `∃!`; S1-S8) | item 0: statements rev 3 `fc55db12` (S4 `∃!`, renamed; docstrings), diff `8bc00d17`; v1 archived; compile log with command and exit code |
| V1 (T1 backwards) | header; 5(b); C1a/C1b both orders with expected messages; the four conditions |
| V5 (integrality) | 2(c): integer-rounded controls at 4699, 2152, 2191 (F(N − 1)), value lemmas, `F_antitone` in Lean |
| V6 (non-discriminant) | 2(c): X′_2 = 2190 at 2191, X′_4 at 8291, X′_100 at 8600003, the point at 1099511627779 |
| V7 (lower-bound side) | 2(b): all nine rows and the K_2983 witness built and named with md5s; CNF/PV status stated (cnf-o, pv-o) |
| V8 | 1a′ (the v2 NEW steps with file:line), the STOP (iii) manifests, the restored label sources; SCOPE v4 |
| K1-L1 | 2(c): both B-form and true-chain columns; the factor 3.4 for the proved chain |
| K1-L2, K1-L3 | 2(c) scope sentence; K1Match registered in C6 |
| K-L4, K-L7, K-L8 | 3(f), 3(d), items 0 and 5 |
| K-L5 | C12 |
| K-L10, K-L11 | 1b(i), 1b(ii) |
| K-L12 | PV TT2 reason |
| N1, N2, R2 | 2(d) (P′) rows and the dOf qualifier; LEAN_FACTS tail margin 0.307 |
| R1 | SCOPE v4 §2.4 |
| V2, V3, V4, K-L6, K-L9 | item 5, "The pinned audit harness" (built by the lead while telperion-o was paused; specs_frozen, postcheck controls N1-N9, dry run dry1 KT AUDIT PASS; K-L6 identical-duplicate names not printed, count only) |

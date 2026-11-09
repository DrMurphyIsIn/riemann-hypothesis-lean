# REVIEW_HCN_CEN: tracks C, E and N and the assembly HCN.Main (KT-HCN v1)

AI review by bb, NOT an operator read-back. Written 2026-10-22, after N's staging run (V) and before N's run of record.
conjecture1_proved = False. This is not RH work. Nothing has been pushed, posted or committed; hcn was read only.

**Verdict: PASS. No blocking or medium finding.** Tracks C, E and N and the assembly `HCN.Main` meet KT-HCN v1 items
(0), (0a) (freeze), (1a), (3), (4) and (5b) on the reviewed tree. Every finding is low or informational: two stale "sorry"
docstrings, one rounded margin in N/DONE, and four provenance points for the trust statement. **N may start its run of
record.** I recommend making the two comment-only docstring fixes (L2, T5) first, so that the frozen tree does not describe
proved files as `sorry` files. They change no Lean term.

Still open after this review: KT-HCN (1) and (2) of record (V's run of record), bb's two-kernel replay of the frozen
artefact (KT-HCN (5), after that run), CI (1b), and the user's read-back (6).

## 0. Inputs (md5 -q, computed for this review)

| file (under hcn/) | md5 |
|---|---|
| lean/HCN/Main.lean | `c4fa6fb00c7a75f8621bfb57fe3bfcd6` |
| lean/HCN/Assembly.lean | `9c0d15549614f378862fdf15f596d090` |
| lean/HCN/Assembly/LowerBound.lean | `e27d2bcca4cedf882b4c046797fa04eb` |
| lean/HCN/Assembly/Range.lean | `2401148afe5cef09f50d49c447b943e8` |
| lean/HCN/Numerics/Threshold.lean | `823164bfa05020c74a50040ec0e1b26d` |
| lean/HCN/Statements/GeneralCS.lean | `c180e33de0a9a4ff517351756b2c0757` |
| lean/HCN/Statements/ClassPartition.lean | `16f66a752a1f90f5fd3fab26603340c5` |
| lean/HCNChallenges/ClassNumberLeTwo.lean | `e0166de7111fd6b59764111e1b248f94` |
| lean/lakefile.lean | `826eb2a6d03f6535af8ad5a59dac775e` |
| lean/.lake/build/lib/lean/HCN/Main.olean (10:16, V's staging build) | `cacb2862445996451c9592d114e07570` |
| C/DONE | `232f79e3d8d10654c2fb5724cde577ee` |
| E/DONE | `eaf118baffebc0b8511f5f2f5cb97d52` |
| N/DONE | `945ada4fa91555dd9dfff41accf471c5` |
| V/source_manifest.txt (staging) | `9b675221716391eaab5923a1a47e5a67` |
| plan of record cn1/next/HCN_SCOPE.md (KT-HCN v1, section 6) | `fa36b0bedac30ccf101e9a8f88bcf2dd` |

**Method.** Four read-only sub-review lanes (bb workflow [workflow run]) covered C/E, N, the assembly and a trust sweep. Lean
ran only under `ARDA_LEAN_SLOTS=1 leanlock` with `lake env lean`. There were no builds and no writes outside
[auditor's tree]/review_cn1/hcn_final/. No file imported `HCNChallenges.ClassNumberLeTwo` together with `HCN.Main` (T1 rule).

The source md5 listing of all 76 HCN/CN1/HCNChallenges .lean files was identical before and after every lane (listing
1bb50c69). `HCN/Main.olean` was unchanged throughout (cacb2862).

I then re-checked by hand the items below that are marked "bb". Evidence is in [auditor's tree]/review_cn1/hcn_final/{assembly,
ce,n,trust}/.

## 1. KT-HCN item by item

### (0) Statements: PASS (also F0, REVIEW_HCN_H0 9c4d0772)

`HCN/Main.lean` declares `HCN.classNumber_le_two_iff` and `HCN.classNumber_eq_two_iff`. Their text matches the challenge's
exactly, except for `:= by sorry` versus `:=`. After normalising that, both statement blocks have md5 34b4c79f.

Gate.lean (2fe693fe; log 93607ee2, EXIT 0) imports only `HCN.Main` and re-types both challenge statements outside namespace
HCN:
- both are closed by the two theorems;
- `type_of% @….{0} = … := rfl` passes;
- `Expr ==` against the stored types is true.

**Cross-environment check (bb).** Two files dump the stored types with binder names erased and instances explicit: one in a
challenge-only environment, one in an HCN.Main-only environment. The dumps are byte-identical: dump_c.txt = dump_s.txt =
`170e24a9e399a2744228d65d68856f49`, recomputed by bb. So there is no instance-path drift, which matters because Comparator
compares with `Expr ==` (reference_comparator_instance_path).

The statement types use 51 and 49 constants, all from Mathlib or Init. No HCN, CN1 or OAI constant appears in either
statement.

### (0a) Frozen interfaces of C and E: PASS

Tracks C and E proved the (A1) and (A2) statements in place. The C/E lane checked that nothing reviewed in F0 moved.

**Text level** (own parser, freeze_C.out 23f58a4f, freeze_E.out de14596d):
- GeneralCS: 28 of 28 declarations are identical in header, body, context, `include … in`, kind, attributes and docstring,
  in the same order. Only the 6 `sorry` lines were removed.
- ClassPartition: 17 of 17 are identical, including `IsHermite` with `A_least`. Only the 6 `sorry` lines and one 2-line
  docstring sentence were removed.

**Expr level** (expr_compare_norm.out a255db8f):
- the 28 C constants are raw-identical to the original, elaborated in its exact original import environment;
- the 22 E constants (the `IsHermite` inductive, its constructor and 4 projections included) are identical up to hygienic
  binder names and `Nat.AtLeastTwo` auxiliary proof constants.

**Additions.** C added 5 imports and 12 `HCN.CS.Glue` lemmas; E added 4 imports and 4 helpers. Neither added a def, structure
or variable in the scope of an interface declaration. No helper re-declares an interface name.

**One global instance was added:** `HCN.Epstein.finite_nonZeroDivisors_absNorm_eq` (Prop-valued, `Finite`). The Expr comparison
above shows it changed no interface elaboration.

### (1a) Closure-based axiom audit: PASS

**The #764 tool** (closure_audit.py 6f8db998; result closure_audit.json d26b51d6, summary 406c32ac):
- imports `HCN.Main` only, with both theorems as targets;
- verdict PASS, Lean exit 0;
- closure 135,433 constants;
- axioms in the closure: exactly Classical.choice, Quot.sound and propext, consistent with the per-target records;
- `sorryAx` is absent;
- no challenge, control or CN1Challenges module is in the audit environment.

**Independent walk (trust lane, axioms_walk.txt 19ea4bf3).** It goes over types, values (opaque included), constructors and
recursor rules, not over `collectAxioms`' cache: 134,398 constants for `le_two` and 134,404 for `eq_two`, with the same three
axioms and nothing unresolved.

**Reconciliation with V's staging audit (bb).** V's closure_main.txt has 135,435 lines. As name sets:
- V minus bb is exactly `Lean.Syntax.rec_1` and `Lean.Syntax.rec_2`, the auxiliary recursors of the nested inductive
  `Lean.Syntax`, which V's walk follows and the #764 tool does not;
- bb minus V is empty.

The ELEM replay shows the same two-constant convention gap (69,293 versus 69,295).

### (2) Controls: by V (staging 6/6) and by F (REVIEW_HCN_F 11166111)

This review does not re-run V's controls. The certificate controls (K2 at d = 15, forced; (2a) at d = 23 with the n = 6 and
ramified-23 corruptions; the forced m = 431 bridge) were reviewed in REVIEW_HCN_F: each fails as required, and the honest
d = 23 certificate passes. V's run of record should list each control's expected and observed line, as E6 did for ELEM.

### (3) Dependency audit: PASS

**The 7/8 theorem is proved inside the checked closure.** `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re`
(Nonvanishing.lean:19) is a theorem in the closure with its value present (35 constants, read with `allowOpaque := true`). So
are its proof `ProbeFinalAssemblyUnconditional.dirichlet_nonzero` and `detector_certified_bands` (33 and 277 constants).

A path over types and values runs from `HCN.classNumber_le_two_iff` through `HCN.Assembly.three_le_classNumber_of_ge` and
`CN1.LFunction_seven_eighths_nonneg_of_isQuadratic` (Positivity.lean:191) to `detector_certified_bands`, 9 steps. All 26,740
OAI closure constants are under `OAI.NumberTheory.DirichletL`. The CSFacts and EFacts hypotheses are discharged by the
theorems `HCN.csFacts` and `HCN.eFacts`, which are in the closure with values.

**No outside classification.** Outside HCN and CN1, the closure constants named like classNumber are:
- 80 in Mathlib: class-group finiteness, the `classNumber` definition, the PID criterion `classNumber_eq_one_iff`,
  `classNumber_pos` and the Minkowski bound;
- 2 in OAI, ray-class quotient cardinalities.

None is a classification. The extended scan words (class number two, classnumber_two, idoneal, genus) have 0 hits. The
3 constant scan hits are CN-1's own `nonHeegner190` list names. The one module hit, `Mathlib.NumberTheory.SiegelsLemma`, is
imported but contributes 0 closure constants. As agreed, `riemannZeta` is not denied.

### (4) Numerics about the real objects: PASS

**C.** The remainder bound is proved about the development's own `E_Q`, per form (Remainder.lean):
- the termwise bound uses (|y|−1)(|k|−1) ≥ 0;
- the majorant is 4e^{−c}/(1−e^{−c})²;
- `norm_tsum_T_le` times the `Eg` prefactor at 7/8 equals `Bg` exactly.

Mono.lean's `bg_core_mono` is derivative-free.

**N.** The constants are CN-1's proved enclosures of Mathlib's `riemannZeta` and `Real.Gamma`:
- ζ(7/4) ∈ [1.96232, 1.9623202];
- ζ(3/4) ∈ [−3.44129, −3.44128];
- the Gamma ratio ∈ [2.1753, 2.1755].

The N lane's own 60-digit mpmath run agrees with N:
- Pv(4778) = 0.981170297, Tv(4778) = −0.912414553, Pv + Tv = 0.068755744;
- F(4778) = +2.05e−5 and F(4777) = −1.35e−4;
- the root of Pv + Tv is at 4345.66.

Every rational bracket in N/DONE re-verifies in exact Fractions, independently of N's script.

**N-3, the y = 0 term (sound, and necessary).** Dropping the non-principal y = 0 term (the scope's A3 route) leaves
F(4778) = +2.05e−5. That cannot be certified with CN-1's proved bounds: −6.44e−5 from G = 2.1755 alone, and −1.30e−3 from the
full rational bracket chain. Keeping a^{−7/8} ζ(7/4) ≥ a_max^{−7/8} ζ(7/4) uses only C's `mainTermg_seven_eighths` as stated,
adds no assumption, and leaves the theorem exactly h ≤ 2 ⇒ dOf m ≤ 4777.

### (5b) The glue (K4): PASS

There is exactly one `lt_or_ge (dOf m) 4778`. The finite side is `mem_hcnGe3_of_range` (`decide +kernel`).
`sqfBelow69_of_squarefree` is proved. The converse goes through `CN1.classNumber_eq_one_iff` (the nine) and
`HCN.Finite.ClassTwo.classNumber_eq_two_of_mem` (the 18).

The N lane's independent Python agrees:
- the guarded set equals F's `hcnGe3` (1,429);
- 27 + 1,429 = 1,456 squarefree m with dOf m ≤ 4777.

**Not reproduced here.** The N lane's own Check.lean, Check2.lean and N-only closure audit stayed queued behind V's staging
Comparator and never ran (N-2). This leaves no gap: the assembly audit in (1a) walks the full closure of both headline
theorems, which contains every N theorem they use, and Gate.lean covers the statement re-typing that Check2 would have done.

## 2. Findings

| id | severity | finding | action |
|---|---|---|---|
| L2 / N-4 / T5 | low | Two stale docstrings still say the statement files are `sorry` files: HCN/Statements/GeneralCS.lean lines 11-12 ("The theorems marked `sorry` are the statements under review (track C proves them)"), and the lakefile's `lean_lib HCN` docstring (line 32: "statements under HCN/Statements are `sorry` statement files for review"). Both files have 0 `sorry` in code (bb re-read both). E updated its own sentence; C kept its diff to the six sorry lines on purpose (C/DONE deviation 2). | Fix before the run of record. Comment-only, like ELEM's F1: it changes md5s but no term. |
| N-1 | low | N/DONE lines 40 and 96 say that, from the Lean brackets alone, P ≥ 0.98051 and P + T ≥ 0.06743. N's own brackets_N.py prints 0.9805083836861178 and 0.06742832631149992 (bb re-ran it). The stated figures are those values rounded UP, so as written they are false as lower bounds, by 1.6e−6 and 1.7e−6. | Reword to P ≥ 0.98050 and P + T ≥ 0.06742 in DONE and in any write-up. No Lean consequence: `Pv_pos_and_add_Tv_pos` needs only > 0. |
| L1 | low | `one_eighth_le_cst` (Mono.lean:84) proves 1/8 ≤ π√D/(2a′). Its docstring's c′ ≥ 3π/4 is true but not what is formalised; `bg_core_mono` consumes only 1/8. | Write-ups: the formal side condition is c(a′) ≥ 1/8. |
| A6 / T2 | low | Two patched packages are in the closure: PrimeNumberTheoremAnd (375 constants: Wiener, Sobolev, SmoothExistence, Fourier) and rellich-kondrachov (191). Both enter through OAI's 7/8 development. In those packages, the set of changed files equals the patch file list exactly (55 = 55 and 15 = 15). The hunks in the 19 closure files add no sorry, axiom, native_decide, unsafe or extern; the PNT Wiener patch deletes 2,716 lines, two `by sorry` lemmas among them. | The trust statement names the patched packages, as for CN-1. The two-kernel replay of record re-checks their exported closure. |
| T1 | low | The vendored CN1 (45 files) is byte-equal to cn1/lean (H0/copy_md5s.txt), NOT md5-equal to public tenth-discriminant v1.0.0/v1.0.1. The public copies had internal labels removed from comments. With comments stripped (strings respected, indentation preserved), all 45 files are code-identical (cn1_vs_tenth_codeonly.txt 83df47bb). | Any write-up says "code-identical to tenth-discriminant v1.0.0 (comment-only differences)", never "md5-identical". |
| T3 | low | OAI comes from the unversioned local path [local path] replay tools]. Against [local path] (openai/math adc7f124, clean), `diff -rq` shows only four replay-only additions, none in a lean_lib. OAI's lakefile runs a config-time `run_cmd` and a `post_update` that git-apply the 23 patches into the shared packagesDir. That is build-system code, not proof trust base, and a no-op here because the patches are already applied. | A reproduction states this setup, or uses the public git pin plus scripts/apply_oai_patches.sh. |
| T6 | low | CN1/Assembly/Positivity.lean:40 declares `theorem _root_.MulChar.IsQuadratic.conj_apply` (bb re-read it; the same in the published CN-1). Mathlib d13f23b has no constant of that name, so nothing clashes now. A future Mathlib that adds it would merge it silently (same type) or fail on import (different type). | Recheck at every Mathlib bump. |
| T4 | info | The duplicate-name hazard is confirmed in Lean's own source (finalizeImport/subsumesInfo). The two target names are declared in HCN.Main, the challenge and the solution-side controls. | The README carries the T1 rule, as ELEM's REPORT section 7 does. |
| T7, T8, I1, I2, A7, N-5 | info | `CN1.CS.S` shadows PNT's root `S` only inside its namespace. The 9 global tree instances all have priority 1000, and the 7 `partial` flags are compiler `_unsafe_rec` auxiliaries outside the kernel closure. The added imports and instance change no interface Expr. `value?` needs `allowOpaque` for theorems on v4.34.1. The oleans were rebuilt by V's staging from unchanged sources. | none |

## 3. What this review did not do

- I did not run Comparator or nanoda on HCN. That is bb's replay of record (KT-HCN (5)), after V's run of record.
- I did not re-run V's six controls.
- The patch hunks were scanned for trust tokens, not reviewed semantically. The 21 patched packages outside the closure were
  checked only for applied state and manifest revisions.
- I did not compare Lake trace hashes of the oleans against their sources, and did not source-scan Mathlib for trust
  constructs; the kernel axiom walk covers soundness there.
- All machines here run as root. The workspace is local and unsandboxed. packagesDir is the shared [local path] replay tools] tree (the
  KT-5 caveat).

## 4. Evidence (md5 -q)

| file (under [auditor's tree]/review_cn1/hcn_final/) | md5 |
|---|---|
| assembly/closure_audit.json | `d26b51d616cb3dc508b4b68641b8fec7` |
| assembly/closure_audit_summary.txt | `406c32acddc4970b79be29ae5d518559` |
| assembly/Gate.lean | `2fe693fe289bc3dc08c9c639d0ed4e33` |
| assembly/Gate.log | `93607ee242ac0bdc9dfe3b65ec375bd2` |
| assembly/dump_c.txt = dump_s.txt | `170e24a9e399a2744228d65d68856f49` |
| ce/freeze_C.out | `23f58a4f09515dab616cb6d7b9ab94df` |
| ce/freeze_E.out | `de14596d57cd475abe0ba1a52ee16d6e` |
| ce/closure_ce.json | `9c65fa1f711743323c18099b21d2ed9e` |
| n/mp_check_out.txt | `3abfa749445b095a490aacfa4e4780e2` |
| n/brackets_bb_out.txt | `ec571dcb53d2c39fb67a1268e56baca7` |
| n/range_bb_out.txt | `84e1f90347ce51b334f4abeb8d82e0f0` |
| trust/out_A2/axioms_walk.txt | `19ea4bf329db370a8f83ba7fc3ca2608` |
| trust/grep_counts.txt | `a6a9ec9971e4ba708a76f8270c695fd6` |
| trust/cn1_vs_tenth_codeonly.txt | `83df47bbe1c8d74470918ac30d2f1520` |

n/brackets_bb_out.txt ends "SOME FAIL" on purpose. The two FAIL lines are the N-1 check that DONE's rounded figures are lower
bounds. Its label "N's figure is a truncation" is wrong: the figures are round-ups, as N-1 says.

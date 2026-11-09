# REVIEW_HCN_KT5_REPLAY: bb's two-kernel replay of the HCN run of record (KT-HCN v1 item (5))

AI review by bb, NOT an operator read-back. Written 2026-10-22, after V's run of record (chain 11:50:23 to 12:38:45 EDT).
conjecture1_proved = False. This is not RH work. Nothing has been pushed, posted or committed by bb. hcn,
[local path] replay tools] and cn1 were read only.

**Verdict: KT-HCN (5), the replay part: PASS.** In bb's own workspace, Comparator accepts the frozen artefact of record
(manifest 1c1156d3), and so does bb's own nanoda:
- challenge `HCNChallenges.ClassNumberLeTwo` (e0166de7), solution `HCN.Main` (c4fa6fb0);
- theorems `HCN.classNumber_le_two_iff` and `HCN.classNumber_eq_two_iff`;
- permitted axioms propext, Quot.sound and Classical.choice.

The verdicts were "nanoda kernel accepts the solution", "Lean default kernel accepts the solution" and "Your solution is
okay!", with EXIT 0.

The project .oleans are bb's own build from manifest-verified sources: 75 modules. bb's `HCN/Main.olean` is
byte-identical to V's (cacb2862). nanoda is bb's own build (0541475b), not the [local tools] binary V used (f6268f7a).

bb's closure audit passes and equals V's `closure_main.txt` exactly, up to the known walk convention (section 3). Five
bb-authored controls fail as required, the two-kernel SkipKernel control included (section 4).

With bb's earlier reviews, item (5) is now complete:
- the general Chowla-Selberg constant and remainder: REVIEW_HCN_CEN 3ad64678 (4);
- the norm-only certificate coverage, bb_cert.py: REVIEW_HCN 2eeae21e;
- the F certificate controls: REVIEW_HCN_F 11166111;
- the two-kernel replay: this review.

## 0. Inputs (md5 -q, computed before quoting)

| file (under hcn/V/) | md5 | as the lead stated |
|---|---|---|
| REPORT.txt | `7e94f9507e01c0038027bfcb19931e81` | yes |
| source_manifest.txt | `1c1156d391cfb840edb15b46826e5528` | yes |
| logs/chain.log | `f19f1156257638864ad6da3f7560ae0b` | yes |
| logs/chain.DONE | empty marker, 12:38 | yes |
| md5s_record.txt | `6b09e30f53950cd5048c94e9c5bb8028` | n/a |
| logs/comparator_real.log | `3a950de7ee18e5e16303b3fa33131e15` | REPORT section 7 |
| logs/closure_main.txt | `73330c0991bd3b61782877150de30520` | REPORT section 7 |
| logs/audit_main.log | `451d4dd2e64d60b2cd248cb9ec032ad3` | REPORT section 7 |
| logs/controls_table.txt | `efe23d668af70dc0240b13f86b4f9b63` | REPORT section 7 |
| real.comparator.json | `5d11bb067fd5e572fd9a88b506357c62` | REPORT section 7 |

**The frozen tree.**
- **Live tree:** all 89 file entries of the manifest match, with 0 mismatches. They are the .lean files under lean/CN1,
  CN1Challenges, HCN, HCNChallenges and HCNNegControls, plus lakefile.lean, lake-manifest.json and lean-toolchain. No .lean
  file in those directories is missing from the manifest, and none is extra.
- **Cross-check:** bb's extract of the manifest's 89 file lines has md5 `b999f69d24d167580419dd046966512e`, the same as
  V's source_manifest_after.txt. So V's before and after file lines are byte-identical.

**bb's folded-in items (L2/T5, N-1), checked.**
- **V/pre_L2/ copies.** They have the md5s bb reviewed: GeneralCS c180e33d and lakefile 826eb2a6.
- **The diffs are comment-only.**
  - GeneralCS: lines 11-12, inside the module docstring, now say the theorems "that were `sorry` at review are now proved
    in place by track C".
  - lakefile: only the `lean_lib HCN` docstring changed.
- **N/DONE (247c4bbe)** now says P ≥ 0.98050 and P + T ≥ 0.06742 (lines 40 and 96). It records the change at lines 229-232.
- **K4.** There is exactly one `rcases lt_or_ge (dOf m) 4778`, at HCN/Assembly.lean:44.

**Vendored CN1.** All 45 files under CN1/ and CN1Challenges/ are byte-equal (`cmp`) to cn1/lean, as T1 states.

## 1. The replay setup

- **Workspace.** [auditor's tree]/review_cn1/hcn_replay/ws/ is an `rsync -a --exclude .lake` copy of hcn/lean. It was
  re-verified file by file against the manifest (0 mismatches) before the build, after the real run, and at the end.
- **The lakefile is byte-identical** (b257b15c). bb's controls were added only after the real run, as new files under the
  existing `HCNNegControls.+` glob.
- **Own build.** `lake build HCN.Main HCNChallenges.ClassNumberLeTwo CN1.Main` ran under leanlock: EXIT 0, 234.7 s wall,
  logs/build.log `7fde8703bec7f6996399c5d212ebd474`.
  - **75 project modules were compiled from source:** all 34 HCN modules (the 15 certificate chunks and their
    `decide +kernel` checks included), 40 CN1 modules and the challenge. The one CN1 module not built is
    CN1.Numerics.AxiomCheck, which nothing on these targets imports.
  - CN1.Main, the CN-1 regression, built too.
  - **0 OAI or other package modules were rebuilt.**
  - **Determinism.** bb's `.lake/build/lib/lean/HCN/Main.olean` has md5 `cacb2862445996451c9592d114e07570`
    (logs/olean_md5.txt). That is byte-identical to V's olean of record and to the one bb reviewed.
- **Dependencies, unchanged from the lakefile.** OAI comes from the path [local path] replay tools], using its .oleans, and Mathlib
  d13f23b and the other packages come from the SHARED packagesDir [local path] replay tools]/.lake/packages. None was rebuilt.
  Comparator's export re-checks every exported closure constant with both kernels, OAI's 26,740 and Mathlib's included.
- **Tools.**

  | tool | md5 | V used |
  |---|---|---|
  | comparator ([local path] replay tools]) | `57b65af925cc7119b47a5622ff66fe3e` | the same bytes, from [local path] tools] |
  | lean4export ([local path] replay tools]) | `b8b81a76f7622ddc89d0c55ebe1382cc` | the same bytes |
  | nanoda_bin ([local path], commit 3a240721, clean worktree) | `0541475bc3f1fee820ca1ba0607db8cb` | `f6268f7a`: a DIFFERENT build |
  | landrun ([local path] pass-through shim) | `8dcbbe46ece465bf5461e715c4d4a666` | `e9a9f8e2` |

- **Chain.** run_replay.sh, `70d5b1d3e99c2f460e4b3996b955cd32`. Every Lean and Comparator step ran in one leanlock slot,
  with `/usr/bin/time -l` inside the slot. configs/real.json is byte-identical to V's real.comparator.json (5d11bb06).

## 2. Comparator with both kernels, real pair: ACCEPT

From logs/comparator_real.log (`a7eb3f5a54cfb29653efd69edfdf79af`):

```
Building HCNChallenges.ClassNumberLeTwo
Building HCN.Main
nanoda kernel accepts the solution
Lean default kernel accepts the solution
Your solution is okay!
      652.43 real       783.36 user        37.64 sys
         23962173440  maximum resident set size
EXIT 0
```

V's run took 660.2 s.

## 3. The closure audit on bb's build: PASS

The tool is the #764 closure audit, closure_audit.py 6f8db998, driven by run_audit_replay.py
`fac88aa3666170ea8987f3a0d861cd00`.
- **Environment:** imports ONLY `HCN.Main`, with both theorems as targets.
- **Deny-list:** none, as KT-HCN (3) intends.
- **Scan words:** KT-CN1's, plus classnumbertwo, classnumber_two, idoneal and genus.

The results are audit/audit_result.json `b13a8e00fb75c39a41e398928ddef8f3` and audit/audit_summary.txt
`9916a773a78bf89b502381058b82ff2f`, Lean exit 0:

- **Closure:** 135,433 constants.
  - Per root: Mathlib 92,533; OAI 26,740; Init 8,104; HCN 6,238; CN1 1,031; PrimeNumberTheoremAnd 375; Batteries 215;
    RellichKondrachov 191; Aesop 3; Std 2; Lean 1.
  - 34,575 non-library constants in 2,749 modules.
- **Axioms in the closure:** exactly Classical.choice, Quot.sound and propext, "consistent with the per-target records:
  True". `sorryAx` is absent.
- **No other trust names (bb grep).** No closure constant's name contains ofReduceBool, ofReduceNat, trustCompiler,
  `native_decide`, `_native.` or sorryAx.
- **The 7/8 theorem is in the closure as a theorem:** `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re`.
- **Name scan.**
  - The 3 constant hits are CN-1's own `CN1.Finite.nonHeegner190`, `mem_nonHeegner190` and `mem_nonHeegner190._proof_1_1`,
    the list of NON-Heegner radicands.
  - The 1 module hit is `Mathlib.NumberTheory.SiegelsLemma`. It is environment-only and contributes 0 closure constants.
  - The extended words (classnumbertwo, classnumber_two, idoneal, genus) have no hit.

**Equality with V's closure.** As name sets:
- V's `closure_main.txt` (135,435) minus bb's (135,433) is exactly {`Lean.Syntax.rec_1`, `Lean.Syntax.rec_2`}. V's walk
  follows these auxiliary recursors of the nested inductive `Lean.Syntax`; the #764 tool does not.
- bb minus V is empty.
- With those two names removed, the sorted listings are byte-identical (`5233d64fe814be35ce7c765b20fc740b` both).

bb's closure is also byte-identical, sorted, to the assembly lane's audit of V's build (REVIEW_HCN_CEN (1a)). So V's
build and bb's independent build give the same closure.

## 4. Controls: each must FAIL, and each does

V's 12 checks are not repeated here (REPORT section 3, controls_table efe23d66). bb wrote five new controls, generated
from the challenge and Main sources by text substitution, never retyped (bb_controls/). They were copied into
ws/HCNNegControls/BB/ only after the real run.

| control (bb) | what it tests | expected | observed (verbatim) | exit |
|---|---|---|---|---|
| No427, challenge side vs HCN.Main | 427 removed from the class-number-two set only (the 27-set unchanged) | statement mismatch | `uncaught exception: Challenge and solution theorem statement do not match: 'HCN.classNumber_eq_two_iff'` | 1 |
| SorrySol, solution side | both statements "proved" by `sorry` (the challenge text verbatim) | illegal axiom | `uncaught exception: Illegal axiom detected: 'sorryAx'` | 1 |
| NativeSol, solution side | HCN.Main's real proof, helpers renamed (does not import HCN.Main), with one `native_decide` fact carried in the term of `classNumber_le_two_iff` | illegal axiom | `uncaught exception: Illegal axiom detected: 'HCN.classNumber_le_two_iff._native.native_decide.ax_1_1'` | 1 |
| SkipKernel, nanoda ON | `HCNNegControls.BB.bogus : 4 = 5` added with `debug.skipKernelTC`; both theorems by `absurd` | kernel rejection | `Running nanoda kernel on solution` / `assertion failed: self.def_eq(u, v)` / `nanoda kernel rejected the solution` / `Lean default kernel rejects the solution` / `uncaught exception: nanoda exited with 101` | 1 |
| SkipKernel, nanoda OFF | the same, Lean kernel replay alone | kernel rejection | `Lean default kernel rejects the solution` / `uncaught exception: while replaying declaration 'HCNNegControls.BB.bogus': (kernel) declaration type mismatch, 'HCNNegControls.BB.bogus' has type @Eq Nat 4 4 but it is expected to have type @Eq Nat 4 5` | 1 |

**What the SkipKernel control shows.** While building SkipKernel, `#print axioms` reports
`[propext, Classical.choice, Quot.sound]` for both theorems (logs/build_controls.log). The false step is a type, not an
axiom, so only a kernel re-check of the exported closure catches it. Both kernels did:
- with nanoda ON, nanoda rejected `bogus` and so did the Lean kernel;
- with nanoda OFF, the Lean kernel's replay alone rejected it, naming the false type.

So the ACCEPT in section 2 is a re-check of the exported closure, the OAI and patched-package constants included, by bb's
nanoda and by the Lean kernel. It is not a reading of what the .oleans claim.

## 5. The tree did not change

| check | result |
|---|---|
| tree_before | `manifest mismatches=0` (logs/tree_before.txt) |
| tree_after_real | `manifest mismatches=0` (logs/tree_after_real.txt) |
| tree_final | `manifest mismatches=0`; the only EXTRA files are bb's four controls under lean/HCNNegControls/BB/ (logs/tree_final.txt) |

## 6. Caveats

1. **Local and unsandboxed.** landrun is a pass-through shim, and every session here runs as root.
2. **Shared binaries.** Comparator and lean4export are the same bytes V used, and the Lean kernel is the same toolchain
   (v4.34.1), so the "Lean default kernel" half of this replay is not independent of V's.
   - The independent kernel is nanoda: a separate implementation, and a separate build (0541475b vs f6268f7a).
   - The independent build covers the project .oleans.
3. **Shared dependencies.** OAI's .oleans ([local path] replay tools], an unversioned local path; T3) and the packages in the shared
   packagesDir were not rebuilt. That includes the two patched closure packages PrimeNumberTheoremAnd (c39a7511, patch
   2c0006d3) and rellich-kondrachov (70f85d4c, patch f7611853). Their exported constants are re-checked by both kernels
   through Comparator's export. The two-kernel control shows that a false type in an imported .olean would not pass. The
   patch CONTENT was scanned for trust tokens (REVIEW_HCN_CEN A6/T2) but not reviewed semantically.
4. **V's 12 controls and its audit controls (dupImport included) are V's;** bb did not re-run them. F's certificate
   controls stand as reviewed in REVIEW_HCN_F.
5. **T1 still holds.** bb never imported HCN.Main together with the challenge or any control. Every control ran through
   Comparator, which builds and exports challenge and solution separately.

## 7. Files of record (md5 -q)

| file (under [auditor's tree]/review_cn1/hcn_replay/) | md5 |
|---|---|
| run_replay.sh | `70d5b1d3e99c2f460e4b3996b955cd32` |
| run_audit_replay.py | `fac88aa3666170ea8987f3a0d861cd00` |
| manifest_files.txt (the manifest's 89 file lines) | `b999f69d24d167580419dd046966512e` |
| configs/real.json | `5d11bb067fd5e572fd9a88b506357c62` |
| configs/bb_no427.json | `5bb6bdf122d7d5e7396cb68873190dac` |
| configs/bb_sorry.json | `63b3bdcd5350c110a4e4af794d232cf5` |
| configs/bb_native.json | `a6c0cfc8537d341ae6a61674338d5219` |
| configs/bb_skipkernel.json | `e21eb9461ac63389de7ce2e9b8e52022` |
| configs/bb_skipkernel_lean.json | `5921b06a7000b36868aa6420c6e02d13` |
| bb_controls/No427.lean | `45951ed7d748d3c73e511dbf82444cfd` |
| bb_controls/SorrySol.lean | `40ea269c3574c0a4b19962a1e7cc443b` |
| bb_controls/NativeSol.lean | `483df3a20c95fe6e64436d31b8fc1310` |
| bb_controls/SkipKernel.lean | `0027dc950956da7f5528d691e0aebff1` |
| logs/build.log | `7fde8703bec7f6996399c5d212ebd474` |
| logs/olean_md5.txt | `577e06c08fb439560ff8b6c53ef24a56` |
| logs/comparator_real.log | `a7eb3f5a54cfb29653efd69edfdf79af` |
| logs/comparator_bb_no427.log | `3fad1610c1ed9860562de39a55c17e8b` |
| logs/comparator_bb_sorry.log | `a4c8d1f1964d902821294d49fc37a886` |
| logs/comparator_bb_native.log | `1c825ca384d3524ed59ca5785fd861ca` |
| logs/comparator_bb_skipkernel.log | `29630c598ec54c9e72f2309e1c4ba488` |
| logs/comparator_bb_skipkernel_lean.log | `8106d8322aaf6ad4c74d7b3db42a2973` |
| logs/build_controls.log | `790de6c6e0bcd08295948f6ba0759193` |
| logs/tree_before.txt | `fa0be6d683adc3790f4f04d10abf60d9` |
| logs/tree_after_real.txt | `592ab633b264ed3853004825ecb272d7` |
| logs/tree_final.txt | `15217ddb9aee28e70a18d01db7a28cc7` |
| logs/chain.log | `379ae4f8d2bbc35e9a72ba30fe1cf5fe` |
| audit/ClosureAudit.lean | `afe3196e97e1f2d3b6d1bf259d93bc84` |
| audit/audit_result.json | `b13a8e00fb75c39a41e398928ddef8f3` |
| audit/audit_summary.txt | `9916a773a78bf89b502381058b82ff2f` |
| audit/closure.tsv | `d143e029216767cfbe8c2beafcb3da2c` |

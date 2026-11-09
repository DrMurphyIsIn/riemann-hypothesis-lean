# REVIEW_ELEM_KT6_REPLAY: bb's two-kernel replay of the ELEM run of record (KT-ELEM v1 item (6))

AI review by bb, NOT an operator read-back. Written 2026-10-22, after E6's run of record (chain 10:59:52 to 11:24:56 EDT).
conjecture1_proved = False. This is not RH work. Nothing has been pushed, posted or committed. elem was read
only, and [local path] was read only (md5 and cmp).

**Verdict: KT-ELEM (6) PASS.** In bb's own workspace, Comparator accepts the frozen artefact of record (manifest 58b940c8),
and so does bb's own nanoda: challenge `CN1Challenges.ClassNumberOne`, solution `ELEM.Main`, theorem
`CN1.classNumber_eq_one_iff`, permitted axioms propext, Quot.sound and Classical.choice. The project .oleans are bb's own
build from the manifest-verified sources. nanoda is bb's own build (0541475b), not the [local tools] binary E6 used (f6268f7a).
Both kernels accept: "nanoda kernel accepts the solution", "Lean default kernel accepts the solution", "Your solution is
okay!", EXIT 0.

bb's closure audit (the #764 tool) passes, and its closure equals E6's `closure_main.txt` exactly, up to one walk convention
(section 3). Five bb-authored controls fail as required (section 4). One of them is a two-kernel control that only a real
kernel re-check can catch. On REPORT section 6, bb does not disagree with leaving the ten supporting declarations unmarked
(section 6).

## 0. Inputs (md5 -q, computed before quoting)

| file (under elem/E6/) | md5 | as the lead stated |
|---|---|---|
| REPORT.md | `f830a67e401683ff433af9c79afbab39` | yes |
| DONE | `ed268881d11633fbeea0110b226e8cea` | yes |
| logs/chain.DONE | `d41d8cd98f00b204e9800998ecf8427e` (empty marker) | n/a |
| source_manifest.txt | `58b940c8397239f98199bd32cdcb8dd2` | yes |
| source_manifest_after.txt | `bdfd9edcd549f6b2382bac8395654ee7` | REPORT section 2 |
| run_frozen_chain.sh | `788ca4628713c3d4b756179585a85fe7` | yes |
| run_comparator.sh | `b470a44e2c824e82c764bf219bd1301c` | REPORT section 9 |
| real.comparator.json | `bb5177e2ad885316a86a25922f6c3744` | REPORT section 9 |
| logs/closure_main.txt | `bc0f0b5404f1ba42823d59fa947ac7df` | yes |

**The frozen tree, before copying.** All 64 file entries of the manifest match the live tree, with 0 mismatches. They are
61 source .lean files under lean/CN1, lean/CN1Challenges, lean/ELEM and lean/ELEMNegControls, plus lakefile.lean,
lake-manifest.json and lean-toolchain. No .lean file in those directories is missing from the manifest.

A cross-check: bb's extract of the manifest's 64 file lines (manifest_files.txt) has md5 `bdfd9edc`, the same as E6's
source_manifest_after.txt. So E6's before and after file lines are byte-identical.

**F1 reconciliation.**
- The three pre-F1 copies in E6/pre_F1/ have exactly the md5s bb reviewed: Range 8304763f, Sieve/Defs d2f7f2eb, Glue
  66f3d043.
- The frozen files have the md5s E6 states: Range 99e0cd68, Sieve/Defs 7bef6fed, Glue c379ed3d.
- bb read the three diffs in full. Every changed line is inside a `/-! … -/` module docstring or a `/-- … -/`
  declaration docstring. The only added docstring is on `prime_of_mem_sievePrimes`, which had none.
- So F1 is comment-only, as stated, and no Lean term changed. This agrees with E6's byte-identical closure before and
  after F1, and with section 3 below.

**Vendored files.** The 15 CN1/ files and the challenge in the frozen tree are byte-identical (`cmp`) to
[local path].

## 1. The replay setup

- **Workspace.** [auditor's tree]/review_cn1/elem/replay/ws/ is an `rsync -a --exclude .lake` copy of elem/lean. It was
  re-verified file by file against the manifest (0 mismatches) before every phase: before the build, after the real run,
  and at the end (section 5).
- **The lakefile is byte-identical** (ad55e547). bb's controls were added only AFTER the real run, as new files under the
  existing `ELEMNegControls.+` glob, so no lakefile change was needed.
- **Own build.** `lake build ELEM.Main CN1Challenges.ClassNumberOne` under leanlock compiled **all 55 project modules from
  source**, EXIT 0, in 67 s (logs/build.log 71ca7086). They are:
  - 40 of the 42 ELEM modules, the 8 sieve chunks included (`decide +kernel`, kernel-checked again here). The two not
    built are the umbrella modules ELEM.Primes and ELEM.Divisibility, which ELEM.Main does not import.
  - 14 CN1 modules: all 15 vendored ones except CN1.Foundations.Ramified, which ELEM.Main does not import (as REPORT
    section 3 says);
  - the challenge.

  There were only deprecation and linter warnings. No E6 .olean was used.
- **Dependencies.** The lakefile's own `packagesDir` is the SHARED [local path] replay tools]/.lake/packages. So Mathlib d13f23b and the
  other 8 manifest packages are the same .oleans E6 and KT-5 used, not rebuilt. Comparator's export re-checks every
  exported constant of the closure with both kernels, Mathlib's included.
- **Tools.**

  | tool | md5 | E6 used |
  |---|---|---|
  | comparator ([local path] replay tools]) | `57b65af925cc7119b47a5622ff66fe3e` | the same bytes, from [local path] tools] |
  | lean4export ([local path] replay tools]) | `b8b81a76f7622ddc89d0c55ebe1382cc` | the same bytes, from [local path] tools] |
  | nanoda_bin ([local path], commit 3a240721, clean worktree) | `0541475bc3f1fee820ca1ba0607db8cb` | `f6268f7a` ([local path] tools]): a DIFFERENT build |
  | landrun ([local path] pass-through shim) | `8dcbbe46ece465bf5461e715c4d4a666` | `e9a9f8e2` ([local path] tools] shim) |

- **Chain.** run_replay.sh (`355fafe070dd043b56c947717357491c`). Every Lean and Comparator step ran inside
  `ARDA_LEAN_SLOTS=1 leanlock`, and `/usr/bin/time -l` ran inside the slot, as in E6's
  run_comparator.sh. bb's configs/real.json is byte-identical to E6's real.comparator.json (bb5177e2).

## 2. KT (1) and (6): Comparator with both kernels, real pair: ACCEPT

From logs/comparator_real.log (`6d6dc40c343ab76eb1a279f38b07bef0`):

```
Building CN1Challenges.ClassNumberOne
Exporting #[Quot, Quot.mk, Quot.lift, Quot.ind, CN1.classNumber_eq_one_iff, propext, Quot.sound, Classical.choice, …] from CN1Challenges.ClassNumberOne
Building ELEM.Main
Exporting #[…, CN1.classNumber_eq_one_iff, …] from ELEM.Main
Running nanoda kernel on solution
nanoda kernel accepts the solution
Running Lean default kernel on solution.
Lean default kernel accepts the solution
Your solution is okay!
      136.52 real       143.86 user        17.42 sys
          6298746880  maximum resident set size
EXIT 0
```

E6's run took 148.14 s, with 6,298,402,816 bytes max RSS.

**Statement, as text (bb).** From the docstring through the set literal, ELEM/Main.lean and the challenge differ in one
place only: the challenge's `:= by` (followed by `sorry`) against Main's `:=`. Comparator's own statement comparison is the
binding check, and it passed.

## 3. KT (1a), re-run: closure audit on bb's build: PASS

The #764 tool, from 168f5d464 (run_audit_replay.py `76918bb8d5b0c8e77e22dcd596404c48`). It imports ONLY `ELEM.Main`, with
target `CN1.classNumber_eq_one_iff`. Results are audit/audit_result.json `96b5082e56e51e134e59ebe5741189dc` and
audit/audit_summary.txt `98a35383596eb652816a1d0bde74980e`; Lean exit 0.

- **Closure:** 69,293 constants. Per root: Mathlib 60,927; Init 7,652; ELEM 413; Batteries 190; CN1 110; Aesop 1.
- **Axioms in the closure:** exactly Classical.choice, Quot.sound and propext, "consistent with the per-target records:
  True". `sorryAx` is absent.
- **Deny-list:** 0 closure constants from each of the 14 KT (3) prefixes.
- **Name scan:** 0 constant hits.
  - The 3 module-name hits are Mathlib.NumberTheory.LSeries.RiemannZeta, …RiemannZetaLogDeriv and
    Mathlib.NumberTheory.SiegelsLemma. All are environment-only, imported via the vendored files' `import Mathlib`, and
    contribute 0 closure constants. They are exactly E6's "environment-only matches".
- **No other trust names (bb grep):** no closure constant has a name containing ofReduceBool, ofReduceNat,
  trustCompiler, `native_decide`, `_native.` or sorryAx.

**Equality with E6's closure.** As name sets, E6's `closure_main.txt` (69,295) minus bb's (69,293) is exactly
{`Lean.Syntax.rec_1`, `Lean.Syntax.rec_2`}. Those are the auxiliary recursors of the nested inductive `Lean.Syntax`, which
E6's walk follows and the #764 tool does not. bb minus E6 is empty. Sorted listings, bb's against E6's with those two
names removed, are byte-identical (`1175a0607f3057d7c760dd8cc096d843` both). The same convention gap appears in HCN
(135,433 against 135,435).

It also reconciles bb's earlier 69,292 (REVIEW_ELEM_KT6_E3B_FINAL, nine targets: the glue and the eight track theorems).
The root `CN1.classNumber_eq_one_iff` itself is the one extra constant here; ELEM went from 412 to 413.

**Source-level checks (bb, frozen tree, lean/ELEM and lean/CN1):**
- 0 occurrences of `native_decide`, not even in comments;
- 0 `axiom` declarations;
- 0 `debug.skipKernelTC`, `unsafe`, `implemented_by` or `@[extern]`;
- all 8 `ELEM.Sieve.sieveOK_chunkN` are in the closure.

KT (4)'s decide gate is E6's (REPORT section 3); bb did not re-run it.

## 4. Controls: each must FAIL, and each does

E6's 12 controls are not repeated here; their logs are in E6/logs. bb wrote five new controls, in bb_controls/, copied into
ws/ELEMNegControls/BB/ only after the real run:

| control (bb) | what it tests | expected | observed (verbatim) | exit |
|---|---|---|---|---|
| No11, challenge side vs ELEM.Main | the statement with 11 removed from the set | statement mismatch | `uncaught exception: Challenge and solution theorem statement do not match: 'CN1.classNumber_eq_one_iff'` | 1 |
| SorrySol, solution side | the statement of record "proved" by `sorry` | illegal axiom | `uncaught exception: Illegal axiom detected: 'sorryAx'` | 1 |
| NativeSol, solution side | the real proof term with one `native_decide` fact carried in it (`(And.intro hbb (…)).2`); does not import ELEM.Main | illegal axiom | `uncaught exception: Illegal axiom detected: 'CN1.classNumber_eq_one_iff._native.native_decide.ax_1_1'` | 1 |
| SkipKernel, solution side, nanoda ON | `ELEMNegControls.BB.bogus : 4 = 5` added with `debug.skipKernelTC`; the theorem follows by `absurd` | kernel rejection | `Running nanoda kernel on solution` / `thread 'thread_2' panicked at src/tc.rs:955:71: assertion failed: self.def_eq(u, v)` / `nanoda kernel rejected the solution` / `Running Lean default kernel on solution.` / `Lean default kernel rejects the solution` / `uncaught exception: nanoda exited with 101` | 1 |
| SkipKernel, solution side, nanoda OFF (`enable_nanoda: false`) | the same, with the Lean kernel replay alone | kernel rejection | `Running Lean default kernel on solution.` / `Lean default kernel rejects the solution` / `uncaught exception: while replaying declaration 'ELEMNegControls.BB.bogus': (kernel) declaration type mismatch, 'ELEMNegControls.BB.bogus' has type @Eq Nat 4 4 but it is expected to have type @Eq Nat 4 5` | 1 |

**Why the SkipKernel control matters.** The elaborator accepts the module and the .olean stores `bogus`. While building it,
`#print axioms CN1.classNumber_eq_one_iff` reports `[propext, Classical.choice, Quot.sound]`
(logs/build_controls.log). The same happened in bb's probe: `bbProbeFalse : False` "does not depend on any axioms"
(probe/SkipProbe.out). Neither the cached axiom check nor an axiom walk can see the problem, because the bad step is a
false TYPE, not an axiom. Only a kernel RE-CHECK of the exported closure catches it. Here both kernels re-checked it, separately: with nanoda ON, nanoda rejected `bogus` and so did the Lean kernel; with nanoda OFF, the Lean kernel's replay alone rejected it, naming the false type. So the ACCEPT in section 2 is a real re-check of the exported closure by bb's nanoda and by the Lean kernel, not a reading of what the .olean claims. Note for tooling: nanoda reports this rejection by an assertion panic (exit 101), which Comparator treats as a rejection; a wrapper must never read a nanoda panic as "no result".

## 5. The tree did not change

| check | result |
|---|---|
| tree_before (ws vs manifest) | `manifest mismatches=0` |
| tree_after_real | `manifest mismatches=0` |
| tree_final | `manifest mismatches=0`; the only EXTRA files are bb's four controls under lean/ELEMNegControls/BB/, added after the real run (logs/tree_final.txt) |

## 6. The lead's question (REPORT section 6): the ten unmarked supporting declarations

**bb does not disagree with leaving them unmarked.** The table's eleven names (it counts `redHom_im` and `redHom_re` as
one) are `ELEM.B`, `ELEM.LemmaTwoB`, `ELEM.LemmaTwoTheta`, `ELEM.Primes.lemmaTwoB`, `ELEM.Primes.lemmaTwoTheta`,
`ELEM.Primes.sum_log_div_lt_log_add_of_subset`, `ELEM.Primes.summable_log_div_sq`,
`ELEM.Primes.tsum_log_div_sq_lt_two_thirds`, `ELEM.Endpoint.companion_comparison`, `ELEM.redHom_im` and `ELEM.redHom_re`.

bb checked each name against E6's closure_main.txt and against bb's own closure: each has 0 entries in both. The reasons:

1. **F1 was about misleading text, and none of these docstrings misleads.** F1 fixed docstrings that called unused
   declarations "the finite part" of the proof. bb read all eleven docstrings, and none claims a role in the final theorem.
   - `LemmaTwoTheta`, `LemmaTwoB` and their proofs say what they are: Lemma 2's θ and B parts. The companion states
     Lemma 2 in full; the glue uses only the A(m) part.
   - `companion_comparison` already says "(not used in the proof)".
   - `sum_log_div_lt_log_add_of_subset`, `summable_log_div_sq` and `tsum_log_div_sq_lt_two_thirds` describe their content
     only.
2. **Defs.lean and Hypotheses.lean are the md5-pinned E0 interface.** The E0 review and every track's build were checked
   against those pins. A docstring edit there would buy nothing and would break the pins.
3. **"Unused" would be wrong for two of them.** `redHom_re` and `redHom_im` are `@[simp]` lemmas proved by `rfl`.
   `simp` applies such lemmas by definitional rewriting, so a proof can USE them while elaborating and still leave no
   constant in the kernel term. bb tested this (s6/RedHomSimpUse.lean `1e872cb1852c87f1cc41d03830393045`, imports only ELEM.Frobenius; output s6/RedHomSimpUse.out `94047bb96c297c4e1b7eddbe4ae74161`). Copies of Frobenius' own proofs of `redHom_star` and `natCast_dvd_of_redHom_eq_zero` elaborate with the shipped simp set. With `attribute [-simp] redHom_re redHom_im` they FAIL: unsolved goals `((redHom c p) (star z)).re = …` (line 27), and `simpa` type mismatches `((redHom c p) w).re = 0` against `↑w.re = 0` (lines 31-32). So both lemmas are used during elaboration by in-closure proofs, and an "Unused" mark on them would be false. "Not in the closure" is true; "unused" is not.
4. **The surface listing already documents them** (REPORT section 6, surface.log).

**Recommendation (low, for the public tree).** Carry REPORT section 6's unused-surface table into the README or a
SURFACE.md, with one sentence: "Lemma 2's θ(x) and B parts are proved but not used by the final theorem; only the A(m) part
is." That tells a reader of Primes/LemmaTwo.lean why those files hold more than the closure needs.

## 7. Caveats

1. **Local and unsandboxed.** landrun is a pass-through shim (macOS has no landrun), and every session here runs as root.
2. **Shared binaries.** Comparator and lean4export are the same bytes E6 used. The Lean kernel is the same toolchain
   (v4.34.1), so the "Lean default kernel" half of this replay is not independent of E6's.
   - The independent kernel is nanoda, a separate implementation and a separate build (0541475b vs E6's f6268f7a).
   - The independent build covers the project .oleans: bb's build, from manifest-verified sources.
3. **Shared dependencies.** Mathlib d13f23b and the other manifest packages come from the shared [local path] replay tools] packagesDir,
   and were not rebuilt. Their exported constants are re-checked by both kernels through Comparator's export. E6 records
   all 9 manifest packages as clean at their pins; bb did not re-run `git status` on them here (KT-5 did, for the same
   tree).
4. **The decide gate (KT (4)) and the E5 kernel-rejection controls are E6's.** bb's source grep (section 3) agrees that
   `native_decide` appears nowhere.
5. **T1 still holds.** bb never imported ELEM.Main together with the challenge or any control. Every control ran through
   Comparator, which builds and exports challenge and solution separately.

## 8. Files of record (md5 -q)

| file (under [auditor's tree]/review_cn1/elem/replay/) | md5 |
|---|---|
| run_replay.sh | `355fafe070dd043b56c947717357491c` |
| run_audit_replay.py | `76918bb8d5b0c8e77e22dcd596404c48` |
| manifest_files.txt (the manifest's 64 file lines) | `bdfd9edcd549f6b2382bac8395654ee7` |
| configs/real.json | `bb5177e2ad885316a86a25922f6c3744` |
| configs/bb_no11.json | `78d8a0753d73b3773063785165e5d89c` |
| configs/bb_sorry.json | `3900a03519df12130e213bd4723242d9` |
| configs/bb_native.json | `3aec9275708b6ca3e0e3a62b7ff69b28` |
| configs/bb_skipkernel.json | `fbb937a213249abecf45f902cfdd67c5` |
| configs/bb_skipkernel_lean.json | `983b345cb69e1e7dffeee9474f9cb0d9` |
| bb_controls/No11.lean | `146088c44f43417f6ec854c195caa5c5` |
| bb_controls/SorrySol.lean | `bed99676465bd67cb4b85a6c0cd10347` |
| bb_controls/NativeSol.lean | `c72dd8491ceec5337b7067908ea19266` |
| bb_controls/SkipKernel.lean | `61a45f9902228cf93538a1894baa0d61` |
| probe/SkipProbe.lean | `690d9da18ec3e02ccba396fa65168531` |
| probe/SkipProbe.out | `f7dc70930c98afbc1a273d3944e248c6` |
| logs/build.log | `71ca70863c77a60a350090f75007136b` |
| logs/comparator_real.log | `6d6dc40c343ab76eb1a279f38b07bef0` |
| logs/comparator_bb_no11.log | `bfcbfe34d5b6d4ccbb741288e1a3841b` |
| logs/comparator_bb_sorry.log | `3a4c6a60a6c151eb61d02fd4a30ee929` |
| logs/comparator_bb_native.log | `49ce2abe1f25fb2cb417d3b751f4a50b` |
| logs/comparator_bb_skipkernel.log | `b9b5857e91eb597cf5f3aba5e3652352` |
| logs/comparator_bb_skipkernel_lean.log | `1922ac1a541eda38a04b12c70d2d2622` |
| logs/build_controls.log | `acf40fdc24a19fde79b2889260bc49e5` |
| logs/tree_final.txt | `2c1e9f265dd09848dd69bcc2385e712b` |
| logs/chain.log | `b43dc35fbd282abd49a2450b7cb01ca3` |
| s6/RedHomSimpUse.lean | `1e872cb1852c87f1cc41d03830393045` |
| s6/RedHomSimpUse.out | `94047bb96c297c4e1b7eddbe4ae74161` |
| logs/tree_before.txt | `a7f4fbe976bd74c7ab769ee92999d0a5` |
| logs/tree_after_real.txt | `d86c8b70fe0c424275be0fc3a5d0ed06` |
| audit/Audit.lean | `5572ea19ab8d6e398615ce06aac39097` |
| audit/audit_result.json | `96b5082e56e51e134e59ebe5741189dc` |
| audit/audit_summary.txt | `98a35383596eb652816a1d0bde74980e` |
| audit/closure.txt | `d64709abebf876a3cd3bf3ed1bfd1861` |

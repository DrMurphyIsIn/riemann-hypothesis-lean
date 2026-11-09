# REVIEW_KT5: bb's independent two-kernel Comparator replay of CN-1 (KT-CN1 v2 item 5), 2026-10-21

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back, and NOT the user's
read-back.
- **The pin.** The lead's request pinned this replay to source manifest v2, ddd4faeb.
- **The leanlock rule.** "Lean only through leanlock" was kept: every Lean and Comparator step ran inside
  `leanlock` with `ARDA_LEAN_SLOTS=1`.
- **Timing.** The chain (run_kt5.sh 6cb9d687) was queued from 20:55 behind P's fresh-clone build. It ran from 22:05 to 22:22 EDT.
- Nothing leaves the team without the user's word.

## Verdict: KT-5 PASS

- **The proof.** Comparator, with bb's own nanoda build, accepts `CN1.classNumber_eq_one_iff` under both kernels.
- **The two tampers.** bb wrote two new ones, and Comparator rejects both:
  - a statement with 163 dropped;
  - the real statement routed through a `native_decide` fact.
- **The closure.** bb's independent audit agrees exactly with the agent's, up to a difference that the walks' construction
  explains. It meets K1 as amended (PLAN 48e4e7d9) and K2.
- **The tree** was unchanged during the chain.

## 1. What was checked: the workspace ([auditor's tree]/review_cn1/KT5/ws)

**The sources.** Every file under `lean/` in source_manifest_v2.txt (ddd4faeb) was copied into bb's workspace from bb's reviewed
snapshots and checked against the manifest. After the chain, run_kt5.sh re-checked every `lean/` line of the manifest against
the workspace. `logs/tree_after.txt` is empty: nothing changed.

**The assembly modules.** As the lead asked, these are recorded here:

| module | md5 | when bb read it |
|---|---|---|
| CN1/Main.lean | 9fd6329d | 18:24 EDT, before the run of record ("the assembly is correct", sent to the lead); again in the workspace |
| CN1/Assembly/Core.lean | 6c584036 | 18:24 EDT, before the run of record; again in the workspace |

**bb's own files:**

| file | md5 | what it is |
|---|---|---|
| ws/CN1Challenges/BBTamper/No163.lean | e803b8b5 | NC1: the statement of record with 163 removed from the Finset (false: ℚ(√−163) has class number one) |
| ws/CN1NegControls/BBNative.lean | 7da2b2a7 | NC2: the real statement, proved through `(fun (_ : 2 + 2 = 4) => <the real proof>) CN1KT5.native_fact`, where `native_fact` is closed by `native_decide` |
| ws/bb_audit.lean | 46b7ff98 | bb's closure walk |
| configs/real.json | 2e31211a | content-identical to F6/real_frozen.comparator.json and to the public formalization/comparator/ClassNumberOne.json (parsed JSON equal) |
| configs/nc1_no163.json | 6c2b49f5 | same theorem name, the three permitted axioms, nanoda on |
| configs/nc2_native.json | 6ebc43b7 | same theorem name, the three permitted axioms, nanoda on |

## 2. Tooling and independence (the caveats, stated exactly)

- **Shared binaries.** The Comparator binary (57b65af9) and lean4export (b8b81a76) are the agent's binaries, byte-identical
  copies ([local path] replay tools]). So the export step is not independent of the agent's.
- **bb's nanoda.** nanoda is bb's own build ([local path], 0541475b; the agent's is f6268f7a). Its independence is of build, not
  of implementation.
- **Not sandboxed.** landrun is a pass-through shim on macOS, so the runs are local and NOT sandboxed.
- **Same machine** as the agent's runs.
- **Shared dependency tree.** The workspace is a path dependency on [local path] replay tools] and shares its `packagesDir`. So the Mathlib,
  OAI, PNT+ and RK `.olean` files and package trees are the ones the agent's runs used. bb verified that tree independently:
  - **OAI.** [local path] replay tools]/OAI equals openai/math adc7f124 `lean/OAI`: 121,734 files, tree hash 96ad5995 (manifest v2:58–61).
  - **The 23 patched packages.** bb rebuilt each one from scratch, as `git archive` at the pinned commit plus `git apply` of
    OpenAI's `*-lean4341.patch`, and diffed it against the installed tree. The records are kept in KT5/patch_check/.
    - **22 packages:** empty diffs.
    - **AINTLIB:** the diff's only output is 206 "No such file or directory" errors. They are diff following 206 git-tracked
      symlinks under `.agents/skills/`, which point into an upstream author's home directory and dangle on every machine.
    - **The AINTLIB symlinks:** all 206 targets equal their git blobs exactly, and `git status -- .agents` is clean (patch_check/
      aint_links.txt).
  - **The 19 unpatched packages** are clean at their pins (patch_check/pins.txt lists all 42).
- **CN-1's own modules were compiled fresh by bb.** `lake build CN1.Main CN1Challenges.ClassNumberOne
  CN1Challenges.BBTamper.No163 CN1NegControls.BBNative` gave "Build completed successfully (11912 jobs)", EXIT 0.
  - It built 43 CN1* modules into ws/.lake/build, including CN1.Main, CN1.Assembly.Core, CN1.Epstein.Bridge and
    CN1Challenges.ClassNumberOne.
  - Comparator's own build then replayed those outputs.
- **Why the shared `.olean`s don't touch the kernel verdict.** Comparator exports the solution's closure, and both kernels
  re-check every declaration in it. The statement comparison, however, uses the same Mathlib build on both sides.

## 3. Axioms (logs/pre.log)

**The main theorem.** `'CN1.classNumber_eq_one_iff' depends on axioms: [propext, Classical.choice, Quot.sound]`. The `#check`
output is the statement of record.

**NC2.** `#print axioms` on the BBNative theorem shows `[propext, Classical.choice, Quot.sound,
CN1KT5.native_fact._native.native_decide.ax_1_1]`.

**A correction to bb's own wording.** On Lean v4.34.1, `native_decide` shows up as an auxiliary axiom
`<decl>._native.native_decide.ax_<n>`, not as `Lean.ofReduceBool`. REVIEW_E's T3 note ("through `Lean.ofReduceBool`") and
survey rev 2's T3 should say "an auxiliary `native_decide` axiom". The conclusion does not change: the permitted-axiom list
catches it (§5).

## 4. The independent closure audit (bb_audit.lean 46b7ff98; logs/bb_closure.txt)

**How the walk differs from the agent's.** It is written independently of F6/audit.lean: a transitive walk using
`ConstantInfo.getUsedConstantsAsSet` (the type plus the value) for every constant.

**The census.** The closure of `CN1.classNumber_eq_one_iff` has **128,146** constants:

| root | constants |
|---|---|
| Mathlib | 91,687 |
| OAI | 26,691 |
| Init | 7,961 |
| CN1 | 1,027 |
| PrimeNumberTheoremAnd | 373 |
| Batteries | 210 |
| RellichKondrachov | 191 |
| Aesop | 3 |
| Std | 2 |
| Lean | 1 |

**Against the agent's audit** (F6/audit_closure.txt, 129,170):
- By name, bb's set is a strict subset of F6's. No constant is in bb's set and missing from F6's.
- All 1,024 constants that are only in F6's set are recursors (`*.rec`).
- F6's walk adds `ii.ctors ++ [<ind>.rec]` for every inductive it reaches, whether or not the recursor is used. `getUsedConstantsAsSet`
  adds only what a type or value mentions.
- So the two independent walks agree exactly, modulo that construction (129,170 − 128,146 = 1,024).

**The other checks:**
- **Axioms anywhere in the closure:** exactly `[Quot.sound, Classical.choice, propext]`. There is no `sorryAx` and no other axiom.
- **K2.** `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re` is in the closure as a `thmInfo` with a proof term.
- **The OAI modules.** All 2,656 are under `OAI.NumberTheory.DirichletL` (family 003); none is outside it.
- **The name scan.** bb ran the same case-insensitive term list as F6 on bb's closure and got the same 11 hits:
  - CN1's own names: the main theorem, `classNumber_eq_one_iff_of_epstein`, the converse lemmas and the `nonHeegner190` list;
  - Mathlib's `NumberField.classNumber_eq_one_iff`, the PID criterion.

  No module name matches.
- **The controls are absent.** There are no `CN1NegControls`, `BBTamper` or `CN1KT5` constants in the closure.
- **K1 as amended (PLAN 48e4e7d9): MET.** The non-Mathlib roots are only:
  - OAI (family 003);
  - PNT+ and RK, at openai/math's pins with OpenAI's patches (verified, §2);
  - CN1.

  Lean core (Init, Std, Lean), Batteries and Aesop count with Mathlib.

## 5. The Comparator runs (logs/comparator_*.log)

| run | config | verdict | time | log |
|---|---|---|---|---|
| real | 2e31211a | "nanoda kernel accepts the solution", "Lean default kernel accepts the solution", "**Your solution is okay!**", EXIT 0 | 516.09 s real, 9,168,519,168 bytes max RSS | d03f181f |
| NC1, no 163 | 6c2b49f5 | **REJECTED**: "Challenge and solution theorem statement do not match: 'CN1.classNumber_eq_one_iff'", EXIT 1 | 154.70 s | 7397f745 |
| NC2, `native_decide` | 6ebc43b7 | **REJECTED**: "Illegal axiom detected: 'CN1KT5.native_fact._native.native_decide.ax_1_1'", EXIT 1 | 121.94 s | 0654ffc9 |

Each log records the binaries (comparator 57b65af9, lean4export b8b81a76, nanoda 0541475b) and the config.

**What the controls add to the agent's.** NC1 is a third statement tamper (a removed element), distinct from the agent's
dropped `Squarefree m` and 163 → 167. NC2 is the first solution tamper outside the axiom/sorry pair: it shows that the
permitted-axiom check catches `native_decide` on this toolchain.

## 6. Scope: what KT-5 does and does not cover

**It covers** the verified tree (manifest v2), as pinned.

**The public tree** is P's comment-scrubbed variant:
- bb checked that its 45 modules equal the verified tree once comments are stripped, using bb's own stripper (REVIEW_V100).
- The agent's Comparator run on the public tree passed (P/logs 239bd59c).
- bb did not run Comparator on the public tree itself.

**The fresh-clone build** from the published lakefile is the agent's record, not bb's: P/logs/clean_build.log, "Build completed
successfully (11914 jobs)", 3610 s, EXIT 0; the axioms of the main theorem are standard (clean_axioms_main.log); the patch
re-check is "all 23 patches applied and verified" (clean_patch_recheck.log).

**Suggested wording for v1.0.1** (the release text says the replay is in progress; this replaces it):

> An independent replay by a separate AI review session (its own build of the CN-1 modules and its own nanoda build, against
> the same verified dependency tree, with the same Comparator and lean4export binaries, on the same machine; local and not
> sandboxed) accepted the proof under both kernels and rejected two further tampers: the statement with 163 removed, and a
> proof routed through `native_decide`. Its independent closure audit agrees with ours.

Note that v1.0.0's "with its own build" should become "its own build of the CN-1 modules", because the dependency `.olean`s
were shared.

## Record

- KT-5 PASS:
  - the real run is accepted by both kernels (d03f181f);
  - NC1 and NC2 are rejected (7397f745, 0654ffc9);
  - the main theorem's axioms are the standard three;
  - the independent closure (128,146) equals F6's minus 1,024 unused recursors;
  - K1 as amended and K2 are met;
  - the tree was unchanged.
- The caveats are in §2: the shared Comparator and lean4export binaries, the shared dependency `.olean`s (whose tree bb verified),
  the unsandboxed runs and the same machine.
- Main 9fd6329d and Core 6c584036 are recorded as read.

## Addendum 1 (2026-10-22, 00:25 EDT): two precision notes found while reviewing PR #764. The verdict does not change

**1. The walk description in §4 was loose.** `ConstantInfo.getUsedConstantsAsSet` (v4.34.1, Lean/Util/FoldConsts.lean:67–74) is
the type plus `value? (allowOpaque := true)`. When there is no value it takes the constructors of an inductive, the constructor
itself for a constructor, and `all` for a recursor. So it does add an inductive's constructors; it never adds the `.rec`. The
1,024-recursor difference from F6 stands as stated.

**2. What `#print axioms` rests on.** On v4.34.1, `#print axioms`, and so §3's main-theorem line, reads an imported declaration's
axioms from the `.olean`'s cached `exportedAxiomsExt` entry (Lean/Util/CollectAxioms.lean:149–154). It does not walk the term. bb
showed in REVIEW_PR764 A1 that a duplicate declaration can make the cache disagree with the term.
- KT-5's axiom conclusion does not depend on that cache. §4's "axioms in the closure: exactly [Quot.sound, Classical.choice,
  propext]" came from bb's closure walk over the values in the environment.
- Comparator's permitted-axiom check, on the exported closure, is the second independent check.
- bb_audit.lean imported only `CN1.Main`, so no duplicate was present: there are 0 `CN1KT5` constants in bb_closure.txt.

AI review by bb, NOT an operator read-back.

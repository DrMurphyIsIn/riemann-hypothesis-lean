# bb: verification of Telperion island replay #17, zeta-zeros-v2 (AxiomMath/ZetaZerosV2 @1d7edeb4)

*AI review by bb, NOT an operator read-back.* 2026-10-31. Read-only: bb ran nothing on the runner's machine.
- **Pre-audit:** PREAUDIT_ISLAND_ZZ2.md (80e01a75).
- **The run:** user-approved in bb's session and relayed as #17.

## Status: INSPECTED. PASS.

bb received the byte-exact bundle bb_bundle_zz2.tar.xz: b64 b4a185f7, xz 68ad4316 (10,784 B), 16 files. All of them match their
MD5SUMS, and bb read every file.

## 1. Setup (as pre-audited and relayed; the logs agree)

- **Island:** commit 1d7edeb4… (HEAD match). lakefile.toml 241b8c8a, manifest 9ddd8238.
- **Challenge/Basic.lean:** md5 fe4fcd4c, sha256 dc3cc10e…20b396fda0b7.
- **Our config,** comparator_zz2.json 4bc0dc46, equals Axiom's Comparator/comparator.json (6d8f8d14, equal to bb's own clone) as
  JSON: 12 `ZetaZeros.Challenge.*`, 3 axioms, enable_nanoda true.
- **Toolchain:** v4.34.0-rc2 (commit 6a10ac8c) is pristine. It matches lean-4.34.0-rc2-linux.zip on 17,750/17,750 files, with
  sha256 6556f597… equal to bb's GitHub-API digest.
- **Tools.** bb confirmed every tag→commit via the GitHub API.

  | Role | Tool | Commit | Binary md5 |
  |---|---|---|---|
  | comparator | v4.34.0-rc2 | 19e111e2 | 9c2cb128 |
  | COMPARATOR_LEAN4EXPORT | lean4export v4.34.0-rc2 | cacf989b | 131bc230 |
  | COMPARATOR_NANODA | nanoda_lib 37cb87b7 (NANODA_REV) | | a89bb943 |
  | COMPARATOR_LANDRUN | landrun-bwrap.sh 13a13e8b (1 `--cap-drop ALL`, 0 `--cap-add`) | | |

  The comparator's `buildLandrunArgs` is the same as v4.35.0's (relayed).
- **Project:** a fresh `git archive 1d7edeb4` directory (island2/zzrun), where the solution had never been compiled.
  - Deps and `cache get` ran in bwrap-capdrop, with network for that call only: 8,747 files from the official Mathlib cache.
  - Package revisions equal the manifest.
  - LEAN_PATH came from a sandboxed `lake env` (14 entries; file md5 6904794e). There was **no host lake call**.
- **Script run_zz2.sh** (ab7a4eb9), read in full: the rj_spec shape. The tamper has a unique-anchor guard (`grep -cxF` = 1) and a
  Python exact-line replace; the file is restored from the saved copy afterwards.

## 2. Results

- **zz2_main** (zz2_main.out 573d6ead, 274 lines), from 18:52:39 to 19:06:13 UTC:
  - the first line is the ISLAND-HEADER, with commit 1d7edeb4… and challenge_sha256 dc3cc10e… in full;
  - probe through the shim with Comparator's flag shape: CapEff 0; mounts denied; EROFS; write-inside OK; **net none**; no escape;
  - 5 shim calls: lake build Challenge, lean4export, lake build Solution, lean4export, nanoda_bin (`env=[]`). All drop all
    capabilities; `--cap-add` 0;
  - the challenge was built and exported **before** the solution build;
  - 188 Built lines: Challenge.Basic (with its 12 expected `sorry` warnings), 85 PrimeNumberTheoremAnd.* (the closure bb
    pre-audited: 85 modules), 92 ZetaZeros (91 submodules plus the root), 9 LeanArchitect (Architect, Architect.*) and
    Solution.Basic. Mathlib and Batteries came from the cache, and nothing was replayed;
  - **"nanoda kernel accepts the solution"; "Lean default kernel accepts the solution"; "Your solution is okay!"; EXIT 0.**
- **The solution export:** 585,000,653 B, md5 f7f2c7354a0f61e4c3384c645d45c0a7.
  - The kept nanoda config (e123cf46) has `unpermitted_axiom_hard_error: true` and the 3 axioms. So nanoda itself rejected any
    other axiom, and Comparator's axiom check passed too.
  - Relayed, from the runner's census of the export: 0 `sorryAx`; declared axioms exactly propext, Quot.sound and
    Classical.choice; thm 54,961, def 12,110, opaque 49, quot 4, axiom 3, inductive 1,053 blocks.
  - **The "possible sorryAx" did not materialise.** That agrees with bb's static pre-audit of the 85-module closure.
- **zz2_tamper** (39aed642; diff cc6ae417, exactly 2 changed lines):
  - thm_simple_numeric "0.6725 <" → "0.6724 <" on the full line, a weakening;
  - "uncaught exception: Challenge and solution theorem statement do not match: 'ZetaZeros.Challenge.thm_simple_numeric'", EXIT 1;
    4 shim calls; `--cap-add` 0;
  - the header carries the tampered sha256 (5c8b3940…). The file was restored afterwards (dc3cc10e…).
- **The fresh-dir check** (zz2_fresh_check.out c60b2505, script 092a08b3):
  - fresh `git archive 1d7edeb4`; an **empty cache dir freshly downloaded** from the official cache (8,747 files, 442 MB);
  - all lake calls sandboxed, and the builds ran with no network;
  - **Challenge artifacts 6/6 IDENTICAL** (list f51d9652 on both sides); **Mathlib oleans 8,381/8,381 IDENTICAL** (manifest
    aa2d1f04).

## 3. The disclosed gap, assessed

The runner's driver did not snapshot the run tree's challenge artifacts before the tamper rebuilt them. So the fresh check compares
two things:
- a **sandboxed, no-network rebuild** in the run tree from the restored source (sha256 dc3cc10e…, equal to the main run's header);
- the fresh-dir build.

It shows reproducibility, not byte-identity with the exact olean the main run used.

**bb's assessment: harmless to the result.**
- **Comparator's assumption 2** (the solution was not compiled before the challenge) holds *by the main run's own ordering*. The
  directory was fresh, the solution had never been compiled there, and Comparator built and exported the challenge before
  building the solution. The fresh check is supplementary evidence.
- **The two independent builds are byte-identical on all 6 artifacts,** so the challenge build is deterministic. The main run's
  challenge olean therefore equals these, barring nondeterminism that two builds did not show.
- **Recommendation for future island drivers:** snapshot the challenge artifacts after the main run, before the tamper, as
  riemann-jensen's run_island.sh did.

## 4. Verdict

**zeta-zeros-v2 @1d7edeb4 passes Comparator on the Telperion-spec route under cap-drop:**
- Comparator v4.34.0-rc2, lean4export v4.34.0-rc2 and nanoda at NANODA_REV 37cb87b7;
- the published v4.34.0-rc2 toolchain;
- our config, which equals Axiom's;
- standard 3 axioms, sorryAx 0.

The tamper is rejected. The challenge side matches a fresh rebuild against a freshly downloaded Mathlib.

**The paranoid kernel set was not run.** v4.34.0-rc2 has no built-in `lake comparator`, and the optional external_kernels run was
not authorised. So the kernels here are nanoda and Lean's.

For Telperion's `island record-replay`, the ingestible log is **zz2_main.out (573d6ead)**. Its ISLAND-HEADER is commit
1d7edeb4e67096f9da1b37cd4b763e8b73886655 and challenge_sha256
dc3cc10e3fb36af0c966a5de73e1ac37ff379825a627807f973920b396fda0b7. bb holds the byte-exact copy at
[auditor's tree]/review_cn1/p1p6/island_zz2/.

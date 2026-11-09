# bb: verification of Telperion island replay #16, riemann-jensen (AxiomMath/RiemannJensen @c1e023fa)

*AI review by bb, NOT an operator read-back.* 2026-10-31. Read-only: bb ran nothing on the runner's machine.

**Status.**
- **The primary run** (built-in `lake comparator --paranoid`) is **INSPECTED**. bb received the byte-exact bundle
  bb_bundle_rj.tar.xz: b64 034d2aba, xz e604b73d (13,912 B), 16 files, all matching its MD5SUMS and the reported md5s. bb read every
  file in full, including the four scripts (§6).
- **The Telperion-spec standalone run** (relayed with the user's approval in bb's session) is COMPLETE and **INSPECTED** (§7).
  bb received the byte-exact bundle bb_bundle_rjspec.tar.xz: b64 393196b7, xz a298764f (6,368 B), 6 files, all matching, all read.

## 1. Source and setup

All values are relayed except where marked as bb's own.
- **The clone:** AxiomMath/RiemannJensen HEAD = c1e023fa3ae7161219dde3dcb73f0c28ff972be2, equal to the assignment's
  commit. 163 tracked files.
- **The build files:**
  - lakefile.toml a40f4ccd, which is TOML, so no configuration code runs;
  - manifest bb96bbb6: 9 git packages, **no path packages**; mathlib is 56a00585 (inputRev v4.35.0);
  - lean-toolchain leanprover/lean4:v4.35.0.
- **Lake calls.** The dependency fetch and `cache get` ran inside bwrap-capdrop, because mathlib and proofwidgets carry a
  lakefile.lean. So did every build, export and kernel. The one exception is Comparator's own outer `lake comparator`
  orchestrator, which runs unsandboxed by design; §6 shows that only official Mathlib-ecosystem configuration code runs in it.
- **Static scan:**
  - no axiom, unsafe, extern, implemented_by, native_decide, ofReduceBool, #eval, IO or addDecl;
  - 4 `sorry`, all statement stubs in Challenge/Basic.lean;
  - one metaprogramming file, RiemannJensen/Dedekind/P2MUtil.lean. It touches only aliases, namespaces and scoped extensions, and
    elaborates inside the sandbox.
- **The trusted statement.** Challenge/Basic.lean imports Mathlib only. It defines continuedDedekindZeta (l. 109–110, via
  `Classical.epsilon (IsDedekindZetaContinuation K)`) and IsDedekindZetaContinuation. The theorems
  exists_isDedekindZetaContinuation and isDedekindZetaContinuation_unique pin it, and both are among the 4 checked.
  - md5 1144de25;
  - sha256 eeae0da96ab3d5784522a5745dc46353b1a804c3ea32972be4040cd4cd73354c.
- **Our config,** comparator_rj.json 1c619f6c:
  - permitted axioms: exactly propext, Quot.sound and Classical.choice;
  - `enable_nanoda` true;
  - theorems: the 4 `RiemannJensen.Challenge.*` (exists_isDedekindZetaContinuation, isDedekindZetaContinuation_unique,
    dedekind_thm_main, riemannJensen_main).
  - **Axiom's own Comparator/comparator.json** (4751fa22) is identical in content: 0 differences in normalised JSON.

## 2. The toolchain and tools

- **Lean v4.35.0** (commit eb6cafb7) is file-for-file the official lean-4.35.0-linux.zip: 17,938 of 17,938 identical, 0 extra.
  bb independently confirmed the release asset's digest through the GitHub API (sha256 c8531faa…b2c8, 925,899,528 B,
  2026-10-12) and the tag → commit eb6cafb7.
- **The bundled checkers used:**

  | Checker | md5 |
  |---|---|
  | leanchecker-paranoid | 634aff4c |
  | lean4lean | bccbc312 |
  | nanoda_bin | bed62baf |
  | con-leche | 1df7daf8 |
  | con-ron | 74b6e642 |
  | leanchecker | 4a628098 |
  | leanexport | 309134d7 |

- **Pinned tools,** recorded and used for the spec run:

  | Tool | Commit | Built binary md5 |
  |---|---|---|
  | standalone comparator v4.35.0 | e3dcf308 | 94409517 |
  | lean4export v4.35.0 | 5a9a355d | 7248a941 |
  | nanoda_lib (Telperion's NANODA_REV) | 37cb87b7e6cd6862ef2bd121faa9f4604f59fe96 | a89bb943 (`cargo build --release --locked`, rustc 1.97.0) |

## 3. Results

- **rj_paranoid** (log 63920a5b), from 16:34:45 to 17:04:01 UTC.
  - The first line is the ISLAND-HEADER, with the commit and challenge_sha256 in full.
  - Probe: CapEff 0; mount-bind and remount denied; EROFS outside; no escape.
  - Challenge.Basic was built and exported *before* Solution.Basic was built.
  - **Kernels:**

    | Kernel | Verdict | Count |
    |---|---|---|
    | nanoda (enable_nanoda) | accepts | |
    | Lean paranoid | accepts | |
    | lean4lean | accepts | 84,761 |
    | nanoda (paranoid set) | accepts | |
    | con-leche | accepts | 84,764 |
    | con-ron | accepts | 84,764 |
    | Lean default | accepts | |

  - "Your solution is okay!", EXIT 0. bwrap 13/13 with cap-drop; `--cap-add` 0.
- **sorryAx:** 0 occurrences in the solution export (d20cc0e2, 804,651,077 B). The 1 occurrence in the challenge export comes from
  its stubs, as expected.
- **rj_tamper** (log aaf6db54; diff 146d6ae2): riemannJensen_main "2 ≤ d" → "3 ≤ d".
  - Rejected at the statement check, "Challenge and solution theorem statement do not match:
    'RiemannJensen.Challenge.riemannJensen_main'", EXIT 1. bwrap 6/6; `--cap-add` 0.
  - Its header carries the tampered file's sha256 (c2bbb1cd…). Afterwards the file was restored (eeae0da9…; 0 modified tracked
    files).
  - The solution export is byte-identical to the paranoid run's (d20cc0e2), so the exporter is deterministic.
- **Pinned nanoda 37cb87b7** (a89bb943) on the same export d20cc0e2, in the sandbox (log e3d8aadf):
  - hard_error=false: EXIT 0; hard_error=true: EXIT 0;
  - negative control (Classical.choice not permitted): EXIT 1, "unpermitted axiom".
- **The fresh-directory check** (log 3239efd7), from `git archive c1e023fa`:
  - Mathlib came from a **fresh, empty cache dir downloaded from the official cache**, not the run's local cache;
  - every lake call was sandboxed, and the build ran with no network;
  - the 6 Challenge/Basic artifacts (olean, ilean, ir, ir.sig, private, server) are IDENTICAL to the run's pre-tamper build;
  - all 8,643 Mathlib oleans are IDENTICAL.
  - This is stronger than the earlier fresh checks, which re-decompressed the same local cache. The trust root is still the
    official Mathlib cache.

## 4. The declaration counts: the convention, explained

| Run | lean4lean | con-* (version) | Records excluding the 4 quot |
|---|---|---|---|
| CT / P2 / Ingham (rc3) | 206,507 / 208,773 / 207,691 | 206,506 / 208,772 / 207,690 (rc3) | |
| Λ_χ (rc3) | | 124,639 (rc3) | 124,639 (bb's own census) |
| riemann-jensen | 84,761 | 84,764 (v4.35.0) | 84,760 (the runner's census) |

One reading fits every case:
- **lean4lean** counts the records excluding quot, plus 1. That is, it counts the 4 `quot` records as one Quot declaration.
- **rc3 con-\*** count the records excluding quot.
- **v4.35.0 con-\*** count all records, including the 4 quot.

So in REVIEW_CT_RERUNS, "lean4lean = con-* + 1" holds for rc3 con-* only. The riemann-jensen difference of −3 comes from
con-* changing in v4.35.0, not from lean4lean. This is HEURISTIC: bb has not read either checker's counting code, and the
riemann-jensen census is the runner's. It is not load-bearing, since every checker accepted.

## 5. Verdict

**riemann-jensen @c1e023fa passes Comparator --paranoid under cap-drop** (6 kernels, all from the published v4.35.0 release), with
our config, which equals Axiom's. The tamper is rejected. Pinned nanoda (NANODA_REV 37cb87b7) accepts the same export and rejects
its control. The challenge side matches a fresh rebuild against a freshly downloaded Mathlib.

**The Telperion-spec standalone run also passes** (§7). Its solution export is byte-identical to the primary run's, so all eight
kernel verdicts (6 bundled, plus pinned nanoda twice) are about the same bytes.

**Nothing is open for #16.**

## 6. Inspection of the bundle (bb, 2026-10-31)

- **The configs.** bb diffed them itself: comparator_rj.json (1c619f6c) and comparator_axiom.json (4751fa22) are equal as
  normalised JSON.
- **tool_pins.out** (61f3bb3c) gives every tag→commit and binary md5 listed in §2.
  - Its own correction line notes that nanoda_lib has no v4.35.0 tag, and that 37cb87b7 carries no tag.
- **toolchain35_check.out** (c0252095):
  - the zip's sha256 c8531faa…, matching bb's GitHub-digest check;
  - 17,938 identical, 0 differ, 0 missing, 0 extra;
  - per-binary core lines for lake, lean, leanexport, leanchecker(-paranoid), lean4lean, nanoda_bin, con-leche, con-ron and the
    lib*_shared files.
- **rj_paranoid.out** (63920a5b, 238 lines), read in full:
  - **Built lines (149):** Challenge.Basic, 147 RiemannJensen.* modules (P2MUtil among them) and Solution.Basic. No Mathlib module
    was built locally, so all of Mathlib came from the cache. The only ⚠ line is Challenge.Basic, for its 4 `sorry` stubs.
  - The kernel lines, counts and exit are exactly as §3 gives them.
- **rj_tamper.out** (aaf6db54) and **rj_tamper.diff** (146d6ae2):
  - the change is a *weakening*, "2 ≤ d" → "3 ≤ d", which is implied by the original;
  - so the rejection shows that Comparator requires statement identity, not merely provability.
- **nanoda_pinned_replay.out** (e3d8aadf) and **rj_fresh_check.out** (3239efd7, with the script bdc88361): as in §3. The
  run-tree and fresh challenge md5 lists (0a4d8c28) are identical.
- **The scripts:**
  - **run_island.sh** (e8a69fbc): `lake comparator --config comparator_rj.json` with COMPARATOR_BWRAP = bwrap-capdrop.sh. The
    header, the md5 block, the probe, the call-log counts, the export hardlinks, and the anchored tamper `sed` with its unique-anchor
    guard and `git checkout` restore are all as logged.
  - **lakesb.sh** (49fe72d0) and **lakesb2.sh** (1ca778d0): bwrap-capdrop with `/` read-only; tmpfs over /home, /root, /run/user
    and /tmp; only the project dir and the Mathlib cache writable; --clearenv; --unshare-all; network shared only when needed.
    lakesb2 has NET=0 for the fresh build.
- **One scope note: the outer `lake comparator` process runs unsandboxed.** That is Comparator's design: the orchestrator is
  trusted, and every build, export and kernel runs through COMPARATOR_BWRAP. In "Resolving dependencies" it evaluates the
  workspace configuration:
  - the island's lakefile.toml, which is inert (bb fetched it at c1e023fa: a40f4ccd, matching);
  - the lakefile.lean of mathlib and ProofWidgets4, which do run code.

  bb fetched the manifest at c1e023fa (bb96bbb6, matching):
  - every package comes from leanprover-community, plus leanprover/lean4-cli;
  - mathlib 56a00585 is the mathlib4 tag v4.35.0 (GitHub API);
  - all 8 inherited packages are pinned at exactly the revisions in mathlib's own manifest at 56a00585.

  So the only code that runs outside the sandbox is the toolchain plus official Mathlib-ecosystem configuration, never the
  island's code. This is the same trust level as `lake exe cache get` in the CT runs.

## 7. The Telperion-spec standalone run: INSPECTED

**Logs:** rj_spec.out 76bc5e06 (16,669 B); rj_spec_tamper.out 026213b8; rj_spec_tamper.diff bfd5b3f3; run_spec.sh 728b3ae7.

**The tools are exactly the specification:**

| Role | Tool | Binary md5 |
|---|---|---|
| comparator | v4.35.0, e3dcf308 | 94409517 |
| COMPARATOR_LEAN4EXPORT | lean4export v4.35.0, 5a9a355d | 7248a941 |
| COMPARATOR_NANODA | nanoda_lib 37cb87b7 (not the bundled bed62baf) | a89bb943 |
| COMPARATOR_LANDRUN | landrun-bwrap.sh 13a13e8b (1 `--cap-drop ALL`, 0 `--cap-add`) | |

- **Config:** comparator_rj.json 1c619f6c, unchanged.
- **The first log line** is the ISLAND-HEADER, with commit c1e023fa and challenge_sha256 eeae0da9… in full.

**Comparator assumption 2.** The project was the fresh dir (`git archive c1e023fa`), where the solution had never been compiled.
- The challenge shows as "Replayed": it was built there earlier by the sandboxed fresh check.
- The solution was built from scratch: 148 Built lines, with a module set identical to the primary run's (names-only md5
  45b6396e on both sides).

**No lake call on the host.** The comparator ran directly, with a LEAN_PATH obtained from a sandboxed `lake env printenv
LEAN_PATH` (2229e5db). So, unlike the built-in route, no dependency lakefile.lean ran outside the sandbox.

**The sandbox:**
- the probe through the shim, with Comparator's own flag shape: CapEff 0; mounts denied; EROFS; write-inside OK; **net none**; no
  escape;
- 5 shim calls in rj_spec (lake build Challenge, lean4export, lake build Solution, lean4export, nanoda_bin with `env=[]`) and 4 in
  the tamper. Every one drops all capabilities.
- Lean's default kernel is Comparator's in-process replay of the export, outside the shim by design, as in Λ_χ.

**Verdicts:**
- "nanoda kernel accepts the solution" and "Lean default kernel accepts the solution"; "Your solution is okay!"; EXIT 0.
- No declaration counts are printed on the standalone path.
- The standalone comparator writes nanoda's config with `unpermitted_axiom_hard_error: true` (kept copy 5dca62ad). So nanoda also
  enforces the 3-axiom list itself.

**The solution export:** tmp.XX6fRzAY, 804,651,077 B, md5 **d20cc0e2**, cmp-identical to the built-in run's export. So
lean4export 5a9a355d and the bundled leanexport 309134d7 produce the same bytes.

**The tamper:** the same weakening (2 ≤ d → 3 ≤ d), rejected with "uncaught exception: Challenge and solution theorem statement
do not match: 'RiemannJensen.Challenge.riemannJensen_main'", EXIT 1. The file was restored afterwards (sha256 eeae0da9…).
- **Side effect:** the fresh dir's Challenge olean is now the tampered build, although the source is restored. That affects no
  recorded result, since the fresh-check md5s were taken before.

**What Telperion's `verified` rule needs:**
- a Comparator log with the ISLAND-HEADER line: rj_spec.out;
- nanoda at NANODA_REV 37cb87b7;
- all with the standard 3 axioms, under cap-drop.

All of it is met, and bb has inspected it.

**bb's inspection of bb_bundle_rjspec:**
- **rj_spec.out** (76bc5e06, 215 lines, unelided):
  - 148 Built lines: 147 RiemannJensen.* plus Solution.Basic;
  - their sorted-name md5 is 86ea1141, **identical to the primary run's solution-side set**;
  - the only ⚠ line is "Replayed Challenge.Basic" (the 4 stubs);
  - the header, tool md5s and kernel lines are exactly as above.
- **run_spec.sh** (728b3ae7), read in full:
  - the standalone comparator is run directly, with COMPARATOR_LANDRUN / LEAN4EXPORT / NANODA set as specified;
  - LEAN_PATH comes from spec_lean_path.txt (048420c8, 11 entries: the fresh dir's package builds plus the toolchain's
    lib/lean);
  - the probe uses Comparator's own landrun flag shape;
  - the tamper is a single-line `sed`; its diff (bfd5b3f3) has exactly 2 changed lines; the file is restored from the saved
    copy.
- **The kept nanoda config** (5dca62ad) has `unpermitted_axiom_hard_error: true` and the 3 axioms.
- **rj_spec_tamper.out** (026213b8): the tampered challenge was Built (sha256 c2bbb1cd…); "uncaught exception … do not match:
  'RiemannJensen.Challenge.riemannJensen_main'"; EXIT 1; 4 shim calls; restored to eeae0da9….

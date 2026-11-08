# REPLAY_X4.md: Comparator replay of the frozen DHZ-1 EP5 tree with BOTH kernels (KT-DHZ1 v2 item (1), U3 pins)

2026-11-03 (runs 21:06–21:17Z; written up 2026-11-04 by the DHZ-1 build agent from the X4 fork's logs). conjecture1_proved = False.
Not progress on RH. Nothing public. Every md5 by `md5 -q`.

## Recipe (lake-free; U2 honoured)
`X4/run_x4.sh <proj> config.json <tag>` (md5 76618efe35babadc034670e621e6f5c4): the lake-free Comparator binary
`[local path] tools]/comparator-nolake/.lake/build/bin/comparator` (bb's REVIEW_COMPARATOR_LAKEFREE option A, as used for EHC-1's h1000
audit; md5 2da1112fb2c112fcff9ab5adbc4b7a3a; source = comparator tag v4.34.0 d03acab with lean-toolchain v4.34.1; the one patch:
safeLakeBuild refuses unless the prebuilt olean exists) run under `env -i` with an EXPLICIT LEAN_PATH (project build dir first, then
[local path] replay tools] root + package builds = Mathlib d13f23b) and `ARDA_LEAN_SLOTS=1 leanlock.sh`. The script verifies every pin md5 and
nanoda's `.git/HEAD` before running, and refuses below 40 GB disk. **No lake command ran anywhere; no git command ran** (the
comparator only calls `which git` and `lean --print-prefix`).
- lean4export b8b81a76f7622ddc89d0c55ebe1382cc (manifest rev 076e8e5), format 3.1.0, Lean 4.34.1 githash 5045d005.
- nanoda PINNED at 37cb87b7 (`[local tools]/nanoda-37cb87b7`, `.git/HEAD` = 37cb87b7e6cd6862ef2bd121faa9f4604f59fe96 read as a file;
  binary md5 fe6d48cff124683888904b2cc35e29af). NOT HEAD (U3).
- Sandbox: `[local path] tools]/bin/landrun` is the pass-through shim (md5 e9a9f8e2aef39eba07cd02705570e48f). **macOS has no landrun/bwrap:
  the runs are NOT sandboxed**, exactly as the Q78 CT re-runs recorded; `--cap-drop ALL` is therefore moot here (no bwrap).
  Residual caveat recorded per reference_bwrap_root_cap_drop: a Linux re-run with the fixed shim would be the sandboxed form.
- Project dir X4/proj: the CHALLENGE `F0_STATEMENTS` (lean/F0_STATEMENTS.lean ded2981d53857946613e0b266c85764e, the 22 sorry stubs,
  bb F0 PASS) was compiled FIRST and fresh (33 s, 0 errors; olean 24a282606bc86737895fa38180683d7d) before any solution olean was
  present; then the 36 frozen oleans were copied from lean/.lake/build_frozen (36/36 md5-identical; X4/oleans_md5.txt
  0f722e2f0a0cd6351a830adddf4ff433). Solution module `DHZ1_Main` (99eca6bb274926afc4d71e13eec6df42).
- config.json 452c19185a5e5191dfd92ca20c233c6b: 22 `theorem_names` (targets.txt cd5b6f5c8cea619b75950d8194ff2473), `enable_nanoda: true`,
  permitted axioms = {propext, Quot.sound, Classical.choice}.

## Main run — ACCEPT by both kernels
X4/logs/comparator_main.log (23e50004737b77b7ee73759da2c5f6d9): statements of all 22 targets match the challenge (instance path:
the Comparator's Expr comparison), then
`nanoda kernel accepts the solution` / `Lean default kernel accepts the solution` / `Your solution is okay!`, EXIT 0;
106 s wall, 6.19 GB max RSS (2.2 GB peak footprint).

## Must-reject controls — all REJECTED (X4/run_controls.sh 1e9a15f50776ba5e9bdcd4c1277bea59; X4/logs/run_controls.out 03b837b899227c1c67f382245be4509c)
| control | what | result | log |
|---|---|---|---|
| ctl_skip | solution DHZ1_Main rebuilt with `DHZ1X4Ctl.bogus : 4 = 5` added under `debug.skipKernelTC` (elaborator accepts; `#print axioms` stays clean), the four zero/barrier theorems then by `absurd` (ctl_skip/DHZ1_Main.lean 85df0f387024fb67fb0f428eecacad14) | nanoda PANIC `assertion failed: self.def_eq(u, v)` (tc.rs:981) = REJECT (exit 101; "nanoda kernel rejected the solution"); `Lean default kernel rejects the solution`; EXIT 1 | comparator_ctl_skip.log fab4e071e040e6018851e19ff3b748fa |
| ctl_sorry | `barrier` proved by `sorry` (ctl_sorry/DHZ1_Main.lean 2cf7c910c6459f9bd70dc4bd19520080) | `Illegal axiom detected: 'sorryAx'`, EXIT 1 | comparator_ctl_sorry.log 59fde74b2d3f158a7277d21216409f00 |
| ctl_tamper | challenge F0_STATEMENTS with the box lower bound 9328 → 9428 (ctl_tamper/F0_STATEMENTS.lean 3c6f4f5e04ac29cc8c604e2bfe4dfde6) | `Challenge and solution theorem statement do not match: 'DHZ1.F_offline_zero'`, EXIT 1 | comparator_ctl_tamper.log 5f55114c0558b66ceacf51b7daa52f77 |

## Standalone exports (empty-export guard, memory reference_kernel_empty_export_vacuous) and direct pinned-nanoda run
- `lean4export DHZ1_Main -- <22 targets>` → X4/exports/solution.ndjson: 448,875,286 bytes, 8,346,714 lines (md5 6639b9a0f314aab9d9ee9ec47429a9bc);
  challenge export 361,542,247 bytes, 6,684,474 lines (b6e7777d71b0b125fe9949ba3a2bf230). All 22 target name components present in
  both (lean4export stores names as components, so the dotted names are checked component-wise). NOT empty, NOT vacuous.
- Direct nanoda 37cb87b7 on solution.ndjson with X4/nanoda_config.json (d7f9d3699512801000b0d7d7d2f4d146: permitted = the standard three,
  `unpermitted_axiom_hard_error: true`, nat/string extensions on): exit 0 (nanoda prints nothing on acceptance; a rejection is a
  panic / exit 101, as ctl_skip shows); 9.5 s, 1.73 GB RSS (logs/nanoda_direct.log 14827e91e513c0fbfda78cfaf5620516).

## Verdict
KT-DHZ1 v2 item (1): the frozen tree is ACCEPTED by the Lean kernel and by nanoda 37cb87b7 against the bb-reviewed challenge,
with a skipKernelTC control, a sorry control and a tampered-challenge control each REJECTED. Deviation from the KT text: no
sandbox on macOS (recorded above). bb's independent replay (KT (6)) is still owed.

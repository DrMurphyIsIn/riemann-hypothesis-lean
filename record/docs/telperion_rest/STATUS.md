# telperion_rest -- status of the remaining unbuilt Telperion emitters and tools

Agent telperion2-o (an AI; AI work, not an operator read-back). Started 2026-10-23 on the user's word
"build all unbuilt emitters too". Nothing pushed, no PR, nothing merged; opening a PR needs the user's
explicit word. conjecture1_proved = False throughout; none of this is RH progress, the RH-flavoured
emitters included.

- Worktree: [Arda checkout], branch `telperion/unbuilt-emitters` from origin/main af4fde897.
- Venv: venv (Python 3.12, `pip install -e telperion`, BLAS threads pinned
  to 1 by zz_blas_single_thread.pth).
- Lean packages: packages, an APFS reflink clone of
  [local path] (Mathlib v4.32.0 81a5d257, same revisions as every
  Telperion island manifest); each example's `.lake/packages` is a symlink to it. The clone keeps lake
  from ever writing into BG's tree.
- Lean only via `ARDA_LEAN_SLOTS=2 leanlock`; per-module builds, at most 2 lean
  processes.

Labels: COMPUTED (a run on record here), CERTIFIED (kernel-checked, axioms printed), CITED-READ,
FROM MEMORY.

| Item | Status | Commit | Tests |
|---|---|---|---|
| E0 SIE atoms inv/pi/log/cos + sharding | DONE (CERTIFIED: 7 single-file instances + a 413-node instance in 3 shards built on v4.32.0; 13 guard anchors print the standard three axioms) | 66ee26784 | test_emit_scaled_interval_atoms.py 48 passed (4 Lean-gated, all ran); related suites 309 passed / 128 skipped (other islands' Lean envs not built here) |
| T1 comment-equivalence | DONE: one lexer for lint + equivalence, `telperion lean-equiv`; reproduces the CN-1 scrub record 45/45 exactly; lint blanking unchanged on 29,673 files (COMPUTED) | 183e5a05e | test_lean_lexer.py 22 passed |
| T2 dependency-patch verification | DONE: `telperion verify-dep-patches`, read-only (--no-optional-locks); CN-1 verified tree + 23 OAI patches + 23 md5s of record -> OK, 42 packages, every .git/index unchanged (COMPUTED) | bb0d26b19 | test_dep_patches.py 12 passed |
| T3 Comparator tamper harness | ASKED the lead: telperion-o's TELPERION_MAP §5 item 8 lists it too | | |
| Regeneration audit (regenerate_and_diff) | DONE: `telperion regen-audit SPEC.toml`; tenth_discriminant spec ALL OK on a reflink copy of P (COMPUTED); finds gen_gamma_numbers.py fails on CPython >= 3.11; stray-literal scan catches a `/ 10 ^ 12` stale bracket the shell passes | 77aefbfe1 | test_regen_audit.py 10 passed |
| E2 Γ(p/q) point values | ASKED the lead: overlaps telperion-o's §5 item 7 (N2 single-value face) | | |
| E12 piecewise_affine_envelope | todo | | |
| E14 census_closure | todo | | |
| N4/N5 prelude lemmas | todo | | |
| E9 rayleigh_witness_negativity | todo | | |
| E10 gram_block_rosser_count | todo | | |
| E11 rs_main_sum_sign | todo (unblocked by E0) | | |
| E8 real_character_table_decide | todo (decide build vs written skip) | | |

## E0 notes

- Additive by design: the base `ScaledInterval` prelude is copied into scaled_interval_eval and
  zeta_zero_localization and pinned by a Mirrormere statement, and the emitted header hashes the emitter
  class source. So the atoms live in a new module `ScaledIntervalAtoms`, behind `atoms=True`, in a
  subclass `ScaledIntervalAtomsEmitter`; both old generators `--check` byte-identical (COMPUTED).
- pi is Mathlib's 20-digit bracket: absolute width 1e-20 at any scale (cos(100) is 1.8e-19 wide at
  scale 1e40, cos(1) 9e-39; COMPUTED). No sin, no arctan, no rpow inside SIE.
- Negative controls (all CERTIFIED rejected by the kernel, twins compile): one-ulp cos box (adapter);
  forged 10-term log series with a consistent but FALSE box (only logRemOK fails); forged cos
  reduction m = 0, k = 3 (cosSmallOK fails).
- Design doc: telperion/docs/EMITTER_SCALED_INTERVAL_ATOMS_DESIGN_2026-10-23.md.

## Tools notes

- T1: the merged lexer fixes four mis-lex hazards (COMPUTED against the old code): '"' char literal
  (old lint blanked a following `sorry`), «a--b» (CN-1 stripper called a value change EQUAL), raw
  strings, interpolated strings.
- T2: new over the shell script: unpatched packages must be clean; strict git-ignored scan with
  named exceptions (the one ignored file in the CN-1 tree is proofwidgets/widget/package-lock.json.hash).
- Regen audit: tenth-discriminant's gen_gamma_numbers.py prints len(str(A)) for a 34,977-digit
  integer; CPython >= 3.11 refuses (exit 1 under 3.12, exit 0 under /usr/bin/python3 3.9; COMPUTED).
  The public regenerate_and_diff.sh will fail on a modern Python. Reported to the lead; nothing
  changed in [local path].
- Design doc: telperion/docs/PIPELINE_TOOLS_T1_T2_T3_REGEN_DESIGN_2026-10-23.md.

## Lead note, 2026-10-23 ~21:45 ET
TABLED by the user until the usage reset (Wed 2026-10-28 16:00 ET). The agent was stopped with TaskStop: the stop message
never reached it mid-turn, and it kept working until 21:33. Branch HEAD at the stop: 8141625d9 (E12 committed).
Uncommitted changes at the stop are listed under `git status` in [Arda checkout]; nothing was pushed.
Ownership answers for the resume:
- T3 (comparator tamper mode) is telperion2-o's.
- E2 is built by telperion2-o as an N2 single-value face (two-sided Gamma(p/q) by Bohr-Mollerup). telperion-o drops item 7.
Release finding: tenth-discriminant certificates/gen_gamma_numbers.py fails on CPython >= 3.11 (int-to-str limit 4300
digits; 34,977-digit product). Fix: PYTHONINTMAXSTRDIGITS=0, or set sys.set_int_max_str_digits(0) in the script. The repo
fix is the user's call; it is not applied.

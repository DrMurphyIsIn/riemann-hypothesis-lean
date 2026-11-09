# REVIEW_OVERLAY_R1R2_FIX: bb's check of the R-1/R-2 fixes on step6-overlay (4d6d7bc + 7f7d3bd)

2026-11-07. **AI review by bb, NOT an operator read-back.** It covers a local branch only. Merge, rebase and push are the owner's word.

**Objects.**
- [local path], branch step6-overlay, clean tree.
- 4d6d7bc (code and docs) and 7f7d3bd (tests).
- The diff from 236dea6 is 4 files, +247/−15. bb read it in full (read-only git).

## Verdict: the code is PASS. The Lean-suite evidence needs the run log (E-1)

### R-1 (build order) ✓

- **The challenge only, before Comparator.**
  - replay_island's pre-Comparator build is now `lake build <challenge_module>` for both island kinds.
  - Comparator builds the solution after its challenge export.
  - This replaces the default-target `lake build` (pushed at c6f1e09 :1718) and the overlay's `<solution> <challenge>`.
- **The pre-build snapshot.**
  - It holds the sha256 of every file under the clone's `.lake/build/lib/lean` and each package's `.lake/build/lib/lean`, taken
    after the challenge build and before Comparator.
  - The in-memory dict is what gets compared, and the copy written to tools/…/prebuild.sha256 sits outside the clone. Its digest
    goes on a COMPARATOR_PREBUILD log line.
  - At the end, any changed or vanished entry is a run problem, so the replay FAILs. New files (the solution's) are allowed.
  - Tampering by solution compile-time code would persist to the end-snapshot, since no solution code runs after Comparator.
- **The tests discriminate.**
  - Call order: no step before Comparator names the solution, and the only pre-build is `lake build <challenge>`. This is
    parametrised over upstream and overlay islands.
  - A rewritten package olean (Stacks) gives FAIL with the named file, while a new Solution.olean does not.

### R-2 (temp dir) ✓

- **`copy_space_problem`** refuses before copying when the temp dir's filesystem cannot hold the closure plus a 1 GiB margin. Where it
  can, it names the filesystem type (from /proc/self/mounts). It is tested with a mocked disk_usage.
- **`--olean-dir`.** It is passed for each package the trusted env does not supply (_ENV_PACKAGES = Mathlib and its eight deps).
  - This is harmless for islands whose closure does not import those packages: the closure digest is over files actually read.
  - A package whose name collides with the trusted env's but whose rev differs fails to load, with an ERROR, not unsoundly.

### Nits (not blocking)

- **N-1 (docs).** Comparator's own export temp file (5–15 GB for weil) also goes to TMPDIR. ISLANDS.md's R-2 bullet covers only the
  replay copy. Add one line: point TMPDIR at disk for the Comparator step as well.
- **N-2.** When the copy FITS but the filesystem is tmpfs, it lands in RAM, next to a replay that may get `--memory-mb MemTotal − 4096`.
  Log a warning when `_fs_type` is tmpfs, even on success.
- **N-3 (cost).** The snapshot hashes every package build dir, including Mathlib (~6 GB) and, for weil, Stacks (~15 GB), twice.
  Correct, but say so in the docs.

### E-1 (evidence): reconcile the Lean count

- **The lead reports "Lean tests at 4d6d7bc: 589 passed, 0 failed".**
- **bb's collect-only** on `git archive 4d6d7bc`, with TELPERION_LEAN_ENV set, over the six Lean-touching files:
  - **649** tests (lean_replay 37, closure_audit_replay 43, statement_tie_lean 17, fingerprint 93, negation_probe 125, islands 334);
  - 651 at 7f7d3bd;
  - 597 at c6f1e09.
- **589 is below all three.** Please send the run log, with the command, the file set and the skips line, so the 60-test difference is
  explained before the merge, as for c6f1e09 (REVIEW_RC2 cb037705: "N passed, 0 skipped" checked against a collect-only count).
- **The non-Lean figure** (4649 passed, 316 skipped, 0 failed, against 4642/316 after c6f1e09) is consistent with the new tests ✓.

**After E-1:** merge step6-overlay into step6-islands, rebase over 4a82d3f/5d039c2, then bb's whole-branch review, as planned.

AI review by bb, NOT an operator read-back. Nothing is pushed or published without the user's word.

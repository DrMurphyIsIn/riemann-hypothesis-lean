# REVIEW_EHC1_RELEASE5: bb's check of the entry-5 published tree (release5)

2026-11-03. **AI review by bb, NOT an operator read-back.** The checks in the table used copies in bb's scratch directory (bbrel5/), with no lake,
Lean or git. Add.1 is the fresh build (lake, git, Lean) on the user's explicit go, in bb's own directory. No team file other than
this one was written.

## Verdict: PASS. The published tree is the run of record modulo comments, and bb's own fresh-build replay (Add.1) passes with both kernels

| check | result |
|---|---|
| tree manifest | release5/FINAL_TREE_MD5S.txt (ad6e14c8): all 144 .lean md5s recomputed by bb **match** |
| the challenge | BoundaryV2.lean in the published tree is **fc55db12**, byte-identical to the run of record and the paper |
| modulo comments | **bb's own stripper** (bb_strip.py, independent of strip_compare.py; handles nested block comments, char literals and raw strings): **143 .lean files equal** to ehc1/lean modulo comments. 10 differ in bytes, comments only: Main and 9 negative controls. lakefile.lean differs in substance, as intended. v1/Boundary.lean is in **both** trees (the lead's "v1 is extra" is a wording nit) |
| build config | the release lakefile has openai/math as a **git** dependency @ adc7f1241b42… / "lean"; no packagesDir and no /Users path. lake-manifest: all 42 package revisions equal the run of record's; only OAI changes, path → git at the same commit. scripts/apply_oai_patches.sh is 9278c422, **byte-identical** to the entry-1 and entry-3 copies in [local path] (read-only) |
| fresh1 is this tree | fresh1's 144 sources, lakefile, manifest and toolchain equal release5/formalization byte for byte |
| lead's build | fresh1_build.log (Mathlib cache 8 908 files, then the full build, 22:14–23:29) and fresh1_final.log (538e563d): "Build completed successfully (12017 jobs)", BUILD OK. 23 "local changes" warnings, one per patched package (expected). Main.olean was rebuilt at 10:38 after the comment edit, and the challenge olean dates from 11-02 |
| lead's Comparator | fresh1_comparator_final.log (060d049e): stock comparator **57b65af9**, lean4export **b8b81a76** and nanoda **f6268f7a** (bb re-hashed the binaries on disk), config **5f7eeb86** = counted1's config (bb re-hashed both), challenge fc55db12; "nanoda kernel accepts the solution", "Lean default kernel accepts the solution", "Your solution is okay!", exit 0 |
| numerics | release5/numerics/MD5SUMS.txt (1ec4f0bd): all 16 files match; no internal names and no absolute paths; hmax3.out is replaced by data/max_disc_by_class_number.txt. **bb re-ran paper_numbers_v2.py and r2_recheck.py from a scratch copy: outputs byte-identical** (1fccca3f, 0d9e41ea) to the shipped ones, and the former equals the 11-02 output bb verified for the paper |

**Nit (as-run record).**
- fresh1_final.log ends with `./fresh_final.sh: line 6: ./fresh_comparator.sh: No such file or directory`, "wrapper exit 127".
- fresh_final.sh was then edited (10:38:44) to an absolute path, and the Comparator log (10:38:40–10:48:01) came from a
  separate invocation.
- Record how Comparator was invoked, or keep the as-run version of fresh_final.sh beside the log.

## Not yet done: bb's own fresh-build replay

The lead asked bb to replay from its own copy in a fresh directory with its own packages. That means:
- `lake` fetching 42 git packages and about 8 900 Mathlib cache files;
- running the packages' lakefiles and Mathlib's cache tool;
- elaborating openai/math and its dependencies;
- spawning lake's parallel lean processes outside leanlock.

That is running external code, which bb's standing instructions allow only when the **user** explicitly asks. A teammate's
request cannot grant it. The cost: about 23 GB of disk (97 → 74 GB free) and about 75 minutes, based on fresh1. This is put to
the user.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Add.1 (2026-11-03): bb's own fresh-build replay. PASS

**Authorisation.** The user's explicit go in bb's own session ("Yes, full fresh replay"); the lead also relayed the same word.

**Setup.**
- **Run as:** the user, `sudo -u [owner] -H env ARDA_LEAN_SLOTS=1 leanlock`. It queued behind the lead's
  clone build and held slot 1 from 13:19 to 14:39.
- **Directory:** bb's own [auditor's tree]/review_cn1/ehc1/release5_bbreplay/, a fresh copy of release5/formalization. 144 .lean =
  ad6e14c8 and comparator_config.json = 5f7eeb86, both verified before the start.
- **Its own state:** its own .lake/packages (never the [local replay tools] packagesDir) and its own MATHLIB_CACHE_DIR.
- **Script:** bb_fresh.sh e9b2996f. It refuses to start if .lake exists, if a packagesDir is set, or if free disk is below 45 GB.
- **Log:** bb_fresh.log **b146d122**, kept.

**Steps, all OK.**
1. apply_oai_patches.sh: "all packages at their pinned revisions, all 23 patches applied and verified", **PATCHES OK**.
2. `lake exe cache get`: 8 908 files freshly downloaded into bb's own cache dir from cache.mathlib.org, **CACHE OK**.
3. `lake build` of the six libraries, **BUILD OK**.
4. `--check`, **PATCH CHECK OK**.
5. Stock Comparator **57b65af9** (not the lake-free patch), lean4export **b8b81a76**, nanoda **f6268f7a**, config **5f7eeb86**,
   challenge **fc55db12**: **"nanoda kernel accepts the solution", "Lean default kernel accepts the solution", "Your solution is
   okay!", exit 0** (14:30–14:39).

**Oleans against the lead's fresh1** (lists kept: olean_md5s_bb.txt 609bee67, olean_md5s_lead_fresh1.txt):
- all **2 924** openai/math oleans are **byte-identical**;
- **121 of 142** project oleans are byte-identical. The other 21 (for example CN1/Epstein/Lattice, CS/FullDecay) differ by **16–24
  bytes** in size, consistent with auxiliary-name numbering. bb ran with LEAN_NUM_THREADS = 12 and the lead with the default; the
  cause was not investigated.

This does not affect the verdict: both kernels checked the export of bb's **own** build.

**Not closed.** The same machine, toolchain and tool binaries were used, so only a replay elsewhere closes the machine gap, as the paper
says.

**Cleanup.** tree/ (25 GB) and mathlib-cache/ were deleted after the evidence was saved. Free disk went from 46 GB back to 71 GB.

## Add.1 (cont.): the paper's new text, paper.tex **f9a46921** (diffed against the last-passed 593554b6): PASS, one suggestion

- **Date line:** v2.0.0, DOI 10.5281/zenodo.23924566, concept 23550257; the "Draft" line is removed.
- **§statement build configuration ✓.** The release lake-manifest equals [local path]
  in all 43 entries (bb, read-only), and the patch script is the first paper's byte for byte.
- **§numerics ✓.** MD5SUMS 1ec4f0bd, 16 files. bb itself reran paper_numbers_v2.py and r2_recheck.py, and both are
  byte-identical. The PARI and C reruns are the lead's claim.
- **§replay (the lead's fresh clone of branch release-v2.0.0 @ 65ed656) ✓,** as reported. bb has not re-run the clone.
- **Suggestion.** Name the fresh run's Comparator as **stock v4.34.0 (57b65af9, without the lake-free hunk)**. That closes the
  patched-hunk caveat of §comparator for the published tree.
- **Proposed sentence for bb's replay.** "A separate AI review session repeated the fresh build from its own copy of the published
  tree, in its own directory with its own package store and its own download of the Mathlib cache, and Comparator (the same
  binaries and configuration) again reported that nanoda and Lean's kernel accept all 28 theorems."
- **Noted.** origin/release-v2.0.0 is on the public remote (commits 65ed656 and 0c6180a; Co-Authored-By only, no Claude-Session
  trailer ✓). Pushing and tagging are on the user's word.

No RH-facing claim. AI review by bb, NOT an operator read-back.

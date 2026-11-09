# bb: diff-only check of the release repository, e676c49..d0c164d

*AI review by bb, NOT an operator read-back.* Fri 2026-10-30. Read-only on the repo: nothing was edited, built or pushed.

## Inputs

- d0c164d "Apply bb's release-repo review R1-R10". It touches 6 files (+72 / −48):
  - README.md, .zenodo.json, CITATION.cff, NOTICE.md, challenge/README.md and provenance/OAI_ENV.md;
  - logs/ is unchanged.
- **Method.** A word-level diff of all six files, read in full, plus a read of README l. 155–197 as it now stands.
- **Hygiene.** The manifests re-verify at HEAD:

  | Manifest | Files | Mismatches |
  |---|---|---|
  | lean/MD5SUMS.txt | 55 | 0 |
  | logs/MD5SUMS.txt | 57 | 0 |
  | challenge/MD5SUMS.txt | 8 | 0 |
  | challenge/preflight/MD5SUMS.txt | 22 | 0 |

  - challenge/README.md is outside bb's manifests, as it says.
  - There are no `/Users/`, scratch directory or claude.ai paths in tracked files.
  - All 7 commits carry Co-Authored-By only, with no Claude-Session trailer.

## Verdict

**R1–R10 are applied faithfully, and the writer's additions are accurate.** There are three small wording fixes (X1 is bb's own
error), two optional ones, and one hold (X6). Before the logs go into the repo, they need path normalization.

## The additions beyond bb's text

All of these are correct:
- **The R2 caveat list** (uid 0; lean4lean; logs relayed). It matches the paper's §5.6 caveat paragraph and its limitation 2.
- **FGMPS is defined at first mention** (README l. 23, "(FGMPS, arXiv:2610.27343, …)"), before the R8 sentence uses it.
- **The layout line** "placeholder until the sandboxed Comparator run's logs are archived here". It is right until the archive
  lands.
- **NOTICE.md:** the lineage fix, "separate", the Comparator sentence, and "uid 0 … relayed … reproduced the solution export".
- **challenge/README.md, "The sandboxed run":** the date, Linux, v4.34.0 for toolchain v4.34.1, uid 0 with caps dropped and no
  network, the two kernel sets, lean4lean N/A, both tamper messages, and the pointer to REVIEW_COMPARATOR. "separate auditor
  session" is fine.
- **provenance/OAI_ENV.md:** the past tense, and the added sentence "byte-identical … closes this gap for the closure of the
  main theorem, relative to Mathlib's official cache". It is scoped exactly as in REVIEW_PAPER_v2_13_delta. "re-created
  OpenAI's environment independently" means independent of the local tree, which is accurate.
- **.zenodo.json / CITATION.cff:** exactly bb's §3 text.

## Fixes

**X1 (bb's own error in R10; README l. 162–163).** "only Mathlib, Lean's core library and the two definitions above". In the
trust-base list, the "Our definitions" bullet comes *below* this one, so "above" misleads. New:
> …and the statement uses no constant from a patched package: only Mathlib, Lean's core library and our two definitions,
> `DBN.Gen.Hchi` and `DBN.Gen.parityK`.

Optional, and now backed by the run: the challenge that states the theorem builds against Mathlib alone. fresh_check.out
builds ChallengeDefs and Challenge with a Mathlib-only lakefile and manifest (aeeb3ead, 7da383c2). If wanted, append:
> (the challenge that states the theorem builds against Mathlib alone, `challenge/`).

**X2 (README l. 188).** "Comparator's assumption that the checker is not a privileged user". New, matching paper l. 591 and
REVIEW_COMPARATOR §6:
> Comparator's assumption that it is not run by a privileged user

**X3 (README l. 177, a doubled phrase).** "**The sandboxed Comparator run.** The sandboxed Comparator run
(`logs/comparator_sandboxed/`) rebuilt…" New:
> **The sandboxed Comparator run** (`logs/comparator_sandboxed/`) rebuilt…

**X4 (optional; README l. 190).** "lean4lean could not take part." New, matching the paper:
> lean4lean could not take part: its bundled build cannot read v4.34.1 exports.

**X5 (optional; pre-existing, README l. 167).** "These are the only non-Mathlib constants in the statement." New:
> These are the only constants in the statement from outside Mathlib and Lean's core library.

That matches R4.

**X6 (HOLD; "relayed" / "did not see the logs").** These phrases are accurate today and should not change piecemeal:
- README l. 184 and caveat 3;
- NOTICE.md;
- challenge/README.md, in two places;
- paper l. 495, 594 and 625.

The status of the logs:
- bb has now decoded all six logs, md5-matched them (xz and raw) and read them in full. That includes main.out, received
  after this review was first written.
- One question to the runner is open: main.out *replays* the challenge and the 27 chain modules that don't import OpenAI, so
  they were compiled before the run, in the same `.lake`. bb has asked where, and whether inside the sandbox.

When that is answered, bb will issue an addendum to REVIEW_COMPARATOR_LAMBDA_CHI upgrading the record to INSPECTED, with
replacement text for all of these places at once.

## The lead's questions

1. **"relayed to bb" vs "not inspected".** Both stay until the open question in X6 is answered. Then all of them change
   together, to "inspected".
2. **"lean4lean N/A".** It is accurate. The rc3-bundled lean4lean fails on v4.34.1 exports (`Decidable.intro`). X4 states this
   in the README.
3. **Archive REVIEW_COMPARATOR_LAMBDA_CHI.md?** Yes, byte-identical (603fa0db) at `provenance/REVIEW_COMPARATOR_LAMBDA_CHI.md`,
   and later its INSPECTED addendum beside it.
   - It contains no local paths.
   - Its §7 label still says "independently written". REVIEW_PAPER_v2_13_delta F1 corrects this to "separately written".
     Archive it unchanged (its md5 is on record), and the addendum will restate the correction.

## The log archive: normalize the runner's paths first

Five of the six relayed logs embed the runner's scratch directory path,
`[scratch directory] UUID>/scratch directory`:

| Log | Occurrences | On lines |
|---|---|---|
| tamperA | 20 | 14 |
| tamperB | 20 | 14 |
| paranoid | 21 | 15 |
| post | 8 | 6 |
| main | 21 | 15 |
| fresh_check | 0 | 0 |

The UUID is a session identifier. It is the same kind of exposure the user chose to keep out of public history (the
Claude-Session trailer rule), and the hygiene check of §1 of REVIEW_RELEASE_REPO_v1 would fail on it.

**Recommendation.** Use the `logs/numerics/bb_gauss_numeric.out` precedent:
- archive copies with that prefix replaced by the literal string `$SCRATCH`;
- in `logs/README.md`, give both md5s and the one-line substitution.

The paper cites the raw md5s, so the mapping is needed.

bb made the copies (`[auditor's tree]/review_cn1/p1p6/lcc_logs/normalized/`). The only changed lines are the substitutions, and no
trace of the UUID remains:

| Log | Raw md5 (paper, REVIEW_COMPARATOR) | Normalized md5 |
|---|---|---|
| tamperA.out | 78a706f654a5f150347d74e945927731 | ebe6a1050ccc3e1edc71791d994bc08e |
| tamperB.out | d1f16445e6cfa2126163a00b8cb02cb3 | 43d6f357498db7d5e6b9c0190035f760 |
| paranoid.out | fb16467579fd81ea4bbdbeb2de98578f | 0c511e13101f9340ed0266c959e4e241 |
| post.out | 27620fb974d7a7c73c46c6206d2f2356 | 6ecd62eb836213a4992a9b19462248ba |
| fresh_check.out | b2cb533c8a499b8fa888e880021d8866 | (unchanged) |
| main.out | fc80db0aad9b392d954354ca10a9c970 | 27549b58ecb5ffd6936702dea01802fe |

The substitution is
`sed 's|[scratch directory]'`.

Whether to publish the raw path instead is the user's call. bb recommends the normalized copies.

## Not checked

- The scripts and the workflow; nothing was run. This is unchanged from v1 §5.

# bb: diff-only check of the release repository, d0c164d..cdaaa97

*AI review by bb, NOT an operator read-back.* Fri 2026-10-30. Read-only on the repo: nothing was edited, built or pushed.
e676c49..d0c164d is covered by REVIEW_RELEASE_REPO_v2_delta (69119d62).

## Inputs

- **91ffebd**, "README: apply bb's X1-X5". **cdaaa97**, "…INSPECTED: archive the seven normalized logs and bb's reviews; apply
  X6".
- **15 files.** The prose changes (README, NOTICE, challenge/README, logs/README, logs/comparator_sandboxed/README) were read
  word by word in full. For the data files, see below.

## Verdict: PASS

**The data files** are byte-identical to bb's own copies:

| File | md5 |
|---|---|
| main.out | 27549b58 |
| main_INTERRUPTED_restart.out | 6a445130 |
| paranoid.out | 0c511e13 |
| post.out | 6ecd62eb |
| tamperA.out | ebe6a105 |
| tamperB.out | 43d6f357 |
| fresh_check.out | b2cb533c |
| provenance/REVIEW_COMPARATOR_LAMBDA_CHI.md | 603fa0db |
| provenance/…_ADDENDUM1.md | 29c20743 |

The seven logs are the normalized copies, against lcc_logs/normalized/MD5SUMS.txt (3d32b2cc).

**The manifests** re-verify at cdaaa97:

| Manifest | Files | Mismatches |
|---|---|---|
| lean/MD5SUMS.txt | 55 | 0 |
| logs/MD5SUMS.txt | 64 | 0 |
| challenge/MD5SUMS.txt | 8 | 0 |
| challenge/preflight/MD5SUMS.txt | 22 | 0 |

**Hygiene:**
- the runner's session UUID appears nowhere;
- the only `[scratch directory]` strings are the documented `<session UUID>` placeholder, in the sandboxed README and in Addendum 1
  §6;
- there are no `/Users/` paths;
- both commits carry Co-Authored-By only.

**The prose:**
- **X1–X5:** applied, with the optional X1 clause and X4 and X5 included.
- **X6:** applied verbatim in README, NOTICE and challenge/README.
- **logs/README:**
  - the new comparator_sandboxed section is accurate, including "Six of the logs embed the runner's scratch path" (six of
    seven; fresh_check has none);
  - the lineage wording is fixed;
  - the preamble is split correctly.
- **logs/comparator_sandboxed/README** is accurate throughout. In particular, its caveat on 6888b248 against 5ca44ad5 is
  *more* precise than bb's own wording; see REVIEW_COMPARATOR_LAMBDA_CHI_ADDENDUM2 C1.

## Optional nits

- **N1, sandboxed README, last caveat.** "four primitive declarations" → "four declarations that Comparator exports as kernel
  primitives". String.mk._proof_1 is an auxiliary proof, not itself a primitive.
- **N2, challenge/README l. 91.** The second reference "(REVIEW_COMPARATOR_LAMBDA_CHI.md)" could carry its `provenance/`
  path, like the first one at l. 11.

## Archive Addendum 2

If the paper adopts ADDENDUM2's C1 text, archive REVIEW_COMPARATOR_LAMBDA_CHI_ADDENDUM2.md byte-identical at `provenance/`,
next to Addendum 1. It corrects the "exactly the one replayed" and "independently written" wording that is in the archived
REVIEW_COMPARATOR.

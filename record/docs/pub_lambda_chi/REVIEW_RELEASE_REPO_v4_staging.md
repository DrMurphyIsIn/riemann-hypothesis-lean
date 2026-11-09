# bb: check of the local, unpushed staging commits 25da752, 79d1f3c and f81f0c8 (release repo)

*AI review by bb, NOT an operator read-back.* 2026-10-31. Read-only on the repo. The negative tests ran on a `git archive` copy in
bb's scratch directory.

## Verdict: PASS. G2 of REVIEW_PAPER_v2_27_delta is satisfied by f81f0c8.

**State of the repo:**
- main is ahead of origin/main by 3; origin is still 098d09b, so nothing is pushed;
- the working tree is clean apart from the untracked paper/;
- all three commits carry Co-Authored-By only.

**25da752** fixes the two stale lines from REVIEW_PAPER_v2_22_delta:
- README: "paper/ the paper (added with the versioned release)";
- verify.yml: "a Comparator step … may be added later; the sandboxed run's logs are in logs/comparator_sandboxed/".

**79d1f3c and f81f0c8:**
- **All 17 records are byte-identical** to bb's sources (full md5). Each matches its manifest entry:
  - 13 new: 2095279e, 643cde35, dd096c05, 1167143a, 4b690f59, 2010d4f8, 60956a72, cade7fd1, c8f47e7d, 8479d278, 25fea5a6,
    e677cb6b, 3fc6b5d6;
  - 4 already archived: 603fa0db, 29c20743, 77e170df, ba18ea2f.
- **provenance/MD5SUMS.txt** has 19 entries: the 17 records plus ISLAND_SOURCE (9464495b) and OAI_ENV.md (8799fa75). Both of those
  are unchanged from the public 098d09b. So "each with its md5, in provenance/" (App. A) is now true.
- **scripts/verify_md5.sh**, read in full:
  - it checks lean/, logs/ and provenance/ for MISSING, MISMATCH and UNLISTED files, and checks the auditor's two challenge
    manifests;
  - verify.yml calls it with no arguments, so all manifests are checked.
  - **bb's run on the committed tree:** 55 / 64 / 19 / 8 / 22 entries, "all md5s match", rc 0.
  - **bb's negative tests on an archive copy:** a stray file in provenance/ gives UNLISTED and rc 1; one byte appended to
    REVIEW_CTQ.md gives MISMATCH and rc 1.
  - **Nit:** the UNLISTED test passes the filename to grep as a regular expression, so `.` matches any character. That is
    harmless for these names; `grep -qxF "$h  $rel"` would be exact.
- **The README provenance/ layout lines** describe the 17 records and the manifest accurately.

**Before any push:** the author's read of the 13 records, as planned. Seven of them contain home-relative paths (`[local path] replay tools]`,
`[auditor's tree]/…`, `…`) but no /Users/ paths, session IDs, emails or tokens. Whether those paths may be published is
the user's call.

## Addendum: bd0fc2d (local, unpushed; main ahead by 4), which fixes the UNLISTED nit. PASS.

- **The nit was a real hole.** As the lead found, a stray `provenance/ISLAND.SOURCE` passed the old regex test.
- **The fix.** `listed()` uses awk to compare `substr($0, 35)`, the path field after the 32-hex md5 and two spaces, *exactly*
  with the file path. It is used for both the directory manifests and the challenge manifests.
- **Its format assumption holds.** All five manifests (55 / 64 / 19 / 8 / 22 lines) match `^[0-9a-f]{32}  [^ ].*[^ ]$` on every
  line, with no CR.
- **bb's tests on a `git archive bd0fc2d` copy:**

  | Case | rc |
  |---|---|
  | clean | 0 |
  | stray provenance/ISLAND.SOURCE | 1 |
  | stray logs/five_checker/x.out | 1 |
  | stray challenge/Challenge.ou | 1 |
  | stray challenge/preflight/X.lean | 1 |
  | one byte appended to provenance/REVIEW_CTQ.md | 1 |

- **Real tree at bd0fc2d:** 55 / 64 / 19 / 8 / 22, "all md5s match", rc 0.
- Co-Authored-By only.

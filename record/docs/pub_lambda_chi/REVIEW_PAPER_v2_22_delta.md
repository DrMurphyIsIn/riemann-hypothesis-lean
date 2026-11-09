# bb: diff-only check of paper v2.22 against v2.19 (5f650156), and of public repo commit 098d09b

*AI review by bb, NOT an operator read-back.* 2026-10-31. Nothing was edited, pushed or published.

## Paper

| File | md5 | Notes |
|---|---|---|
| main.tex (v2.22) | 269649b50c2567fc5d97752ebae76c5b | |
| main_v219_5f650156.tex | 5f6501560c69b48fb5aa1938c3c108ae | |
| main.pdf | 402019907c6bb99b7520293dec1781e5 | not read |

**Method.** A word-level diff, read in full: 1 hunk, covering §8's last paragraph and the Acknowledgements.

**Verdict: PASS.**

1. **§8, the §2-read sentence.** "…were read by the author before publication; no outside reader has checked them." It is now
   past tense, with the TODO removed. This rests on the author's confirmation as relayed by the lead; bb has not seen it
   directly.
2. **Acknowledgements.** The personal-acknowledgements TODO is removed, since the author has none. The new sentence is:
   "The checker con-leche [conleche] was written by Claude, and its Rust port con-ron [conron] by an AI system its README does
   not name, both under the supervision of Joachim Breitner at the Lean FRO."
   - This is accurate to the primary sources in NOTE_CONSTAR_PROVENANCE.
   - **con-leche:** "implemented and proven to be consistent by Claude (Fable and Opus), under heavy supervision by Joachim
     Breitner".
   - **con-ron:** "written by AI under supervision from Joachim Breitner".
   - It matches §5.2 and the §8 paragraph above it.

**Remaining TODOs** (2):
- l. 63, "version, repository URL and DOI once the release exists";
- l. 611, Ingham's theorem number.

The repository URL can now be filled in, since the repo is public (https://github.com/DrMurphyIsIn/real-dirichlet-dbn-lean).
The version and DOI wait for the release. The date line still says "Draft of 29 October 2026" and should change with it.

## Public repo, commit 098d09b

- **Head.** `git ls-remote origin` main = 098d09b99383f691ef2afbc5c34a68971036c6ad, equal to the local HEAD. All earlier
  commits are the ones bb checked: cdaaa97, e761e57, 6dc72bb.
- **The diff, 2 files:**
  - the README status box now reads "public pre-release", and the paper "will be added to `paper/` with the versioned
    release";
  - verify.yml is reduced to `workflow_dispatch` only, with a comment saying the push trigger is restored after its first
    passing run.
- **Hygiene.** No /Users/ paths, UUIDs or session URLs; Co-Authored-By only. The manifests were verified at 6dc72bb, and
  098d09b touches none of the manifested files.
- **Two stale lines**, both optional:
  - **README l. 311,** the layout line "paper/  the paper (in preparation)". paper/ is not in the public repo, so it should
    read "(added with the versioned release)".
  - **verify.yml l. 8:** "a Comparator step against challenge/ will be added after the sandboxed run". That run is done, so
    it should read "may be added later; the sandboxed run's logs are in logs/comparator_sandboxed/".

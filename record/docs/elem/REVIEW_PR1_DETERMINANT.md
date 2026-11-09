# REVIEW_PR1_DETERMINANT: DrMurphyIsIn/tenth-discriminant PR #1 (determinant-route), the merge gate

AI review by bb, NOT an operator read-back. Written 2026-10-22, 13:48 EDT. conjecture1_proved = False. bb wrote nothing in
the repository, its worktree or [local path].

**Scope.** Branch determinant-route, base 5238145 (main = v1.0.1). There are seven commits:
- 6118c3f4 determinant/;
- 28c8397f CI;
- b03f08ce READMEs and metadata;
- f8b4b0d5 SURFACE.md;
- d9fcd33 and 413d3b14 the paper README;
- **6574ce59**, the final head: the final paper and four docs, no Lean.

The review covers 413d3b14 in full (items 1-6 of the request) and the delta 413d3b14..6574ce59, which bb read hunk by hunk.

**Verdict: CHANGES REQUESTED, a small set.** The mathematics and the Lean are sound. The published files compile to exactly
the checked declarations (bb confirmed this independently, section 1), and CI is green at both heads. But four things must
be fixed before the merge:
- **R1, the CI axiom guard.** A crafted axiom name passes it; bb reproduced this with real Lean output.
- **R2, one README sentence.** It overstates what the review session re-ran, the same wording that was fixed in the paper.
- **R3 and R4, the archival metadata.** .zenodo.json calls the proofs "independent", and CITATION.cff omits the paper's
  credits.

None of them touches a Lean module, so the equivalence of section 1 stands. After the fixes, bb will check the new head as a
small delta. The merge, the tag and the Zenodo deposit are the user's decisions.

**Method.**
- bb's own work:
  - the Lean equivalence check (section 1);
  - CI-1 reproduced in Lean, and the fix tested (section 2);
  - the 6574ce59 delta;
  - the CI runs, read-only via gh;
  - checking the medium findings at source.
- Six read-only sub-review lanes (bb workflow [workflow run]): equivalence text, build, scrub, CI, docs and metadata.
  Adversarial verifiers checked four of the six medium findings; bb checked the other two itself.
- Evidence is under [auditor's tree]/review_cn1/pr1/.

## 1. Equivalence (item 1): PASS, confirmed independently by bb

**bb's two builds** (run_equiv.sh `4445c5173ada6d035b6852cdb36b9ca0`, Lean only under leanlock):
- **The published files:** `git archive 413d3b14 determinant/formalization`, unmodified, with APFS copy-on-write clones of the
  nine pinned packages. Revs and URLs were first checked against the public manifest, and the shared package directory was
  never written.
  - `lake build ELEM CN1`: EXIT 0, all 57 ELEM and CN1 modules from source, no package rebuilt.
- **The checked tree:** bb's own build of the frozen tree, the ELEM KT-6 replay workspace (manifest 58b940c8). It is the same
  build that bb's nanoda and the Lean kernel accepted (REVIEW_ELEM_KT6_REPLAY 1908a87e).

In each: `lake env lean4export ELEM.Main -- CN1.classNumber_eq_one_iff` (lean4export b8b81a76) and the published
scripts/ConstHashes.lean.

| output | published files | checked tree | |
|---|---|---|---|
| lean4export, closure of `CN1.classNumber_eq_one_iff` | `5b1cacd123ee8724c9719f839196f514`, 528,419,066 bytes | `5b1cacd123ee8724c9719f839196f514`, 528,419,066 bytes | IDENTICAL |
| ConstHashes, 1,049 ELEM/CN1 constants | `9b91f26f5eb463ce3c50b27710fd2e5a`, 87,509 bytes | `9b91f26f5eb463ce3c50b27710fd2e5a` | IDENTICAL |

Both equal the values in VERIFICATION.md. So the published theorem's exported closure is, byte for byte, the closure that
bb's two kernels re-checked.

**Process note.** A sub-reviewer extracted the same commit into bb's scratch copy during that build. Afterwards bb's copy
still matched its pre-build file list and a fresh `git archive` of 413d3b14 exactly (logs/pub_files_md5.txt `175d9951`), so
the result is unaffected.

**The text level (equiv lane).** Of 60 published modules, 32 are byte-identical to the checked files: the challenge
c162eee6, the 15 CN1 modules, 14 ELEM modules and both Tamper files. The other 28 (20 ELEM modules and the 8 sieve chunks)
differ only inside comments. The lane's own lexer showed this four ways (tokens, collapsed, layout-preserving and exact text),
it read all 44 diff hunks, and the repository's strip script agrees.

Further:
- the statement and docstring of `CN1.classNumber_eq_one_iff` are byte-identical to the challenge's;
- FakeBound is not published, and nothing imports it;
- regenerate_and_diff.sh reproduces the 8 chunks, and the original generator reproduces the checked chunks and controls;
- lakefile and manifest differ only in `packagesDir`, and the toolchain is identical;
- the export's kind counts (53,241 thm, 12,722 def, 1,055 inductive, 1,162 ctor, 1,057 rec, 51 opaque, 4 quot, 3 axioms)
  equal E6's 69,295 kind by kind.

**The 6574ce59 delta** changes no .lean, .json, .yml, .sh or .py file (bb: `git diff --name-only`).

## 2. CI (item 4): CI-1 is real; fix before merge (R1)

**What the published guard does wrong.** determinant/formalization/scripts/check_axioms.sh (`c76c52132beb426c8a09c0506431b806`,
unchanged at 6574ce59) extracts the list with `sed -E 's/.*\[(.*)\]/\1/'`. That keeps only what follows the LAST `[`.

**Lean prints such names.** Lean v4.34.1 prints a name whose root starts with `#` or `?` without escaping it.

**bb reproduced the bypass in Lean** (ci1/Evil2.lean `d19e7ef0bae1d84d5ab99a485c529040`, core Lean only):

```
axiom «#evil[» : False
theorem CN1.classNumber_eq_one_iff : False ∧ (∀ p : Prop, p ∨ ¬p) := ⟨«#evil[», Classical.em⟩
#print axioms CN1.classNumber_eq_one_iff
-- 'CN1.classNumber_eq_one_iff' depends on axioms: [#evil[, propext, Classical.choice, Quot.sound]
```

The published script on that real output: `OK: CN1.classNumber_eq_one_iff depends only on: propext Classical.choice
Quot.sound`, exit 0 (ci1/Evil2.out `937fdba9d42818e87ae8d2622582c5ce`).

**Why it matters.** CI does not run Comparator, so this script is the repository's only automated axiom gate for future
pushes and PRs. Paper §7.8 (6574ce59) says the workflow accepts "only if the whole list, however Lean wraps it, consists
of these three axioms". As the script stands, that sentence is false, and VERIFICATION.md §3's "it fails on each" is
incomplete. The present content is not affected: CI's real output is the standard three, and Comparator plus bb's replay
cover it.

**R1 (required).** Replace the extraction with a whole-output match. bb's tested version is ci1/check_axioms_strict.sh
(`53df3cbb24e9319b218f4854a03babcd`):
- remove all whitespace;
- require the ENTIRE output to be one report `'CN1.classNumber_eq_one_iff' depends on axioms: [A(, A)*]`, with each A
  exactly propext, Classical.choice or Quot.sound;
- allow only an optional `info: <file>:<line>:<col>:` prefix;
- fail on a missing or empty file.

**bb ran it on all 28 lane fixtures plus the real-Lean attack (ci1/results.txt `f8b2aa03740270e45d6a95aabf857d68`):**
- It FAILs the cases the published script wrongly passes:
  - `#evil[` on one line and wrapped;
  - the real-Lean attack;
  - an unclosed list followed by a closed one;
  - an `error:` line beside a valid list.
- It FAILs every case that should fail: wrapped sorryAx, native_decide aux and Lean.ofReduceBool, the look-alikes, a
  duplicated or second header, no header, "does not depend", an empty list, an empty file and a missing file.
- It PASSes the real CI output, the wrapped standard list and the `info:`-prefixed form.
- It is deliberately stricter in one way: a log with another theorem's report beside it fails. That is right for CI's
  one-line AxiomCheck.lean.

The lane's header-anchored variant (ci/check_axioms_suggested.sh `3b6ff99b`) is also correct on all of them. Either is
acceptable.

**With R1, add the fixtures and a self-test step (CI-3, low).** Commit scripts/fixtures/ (the cases above, including a real
wrapped list and the `#evil[` regression) and scripts/test_checks.sh, and run it in CI before the build.

**CI status, read-only via gh.**

| head | push run | pull_request run |
|---|---|---|
| 413d3b14 | 39820561684 success (4 m 13 s) | 39820562159 success (3 m 05 s) |
| 6574ce59 | 39821762223 success | 39821768375 success |

Both 413d3b14 runs printed the standard three and `OK`, and the build had exactly one sorry warning, the challenge's at
CN1Challenges/ClassNumberOne.lean:32:8 (ci lane). The workflow is new; the base has no .github/. The T1 rule holds:
AxiomCheck.lean imports only ELEM.Main.

**Recommended, low (ci and build lanes):**
- **CI-2.** Count headers as well as closed lists (covered by R1).
- **CI-4.** Fail on `error:` lines (covered by R1). Make the README recipe `lake env lean AxiomCheck.lean > axioms.out 2>&1
  && scripts/check_axioms.sh axioms.out`.
- **CI-5, CI-6.** check_no_sorry.sh should require exactly one sorry warning, in CN1Challenges/ClassNumberOne.lean, and fail
  closed on a missing, empty or failed-build log.
- **CI-7, B1.** Build `lake build ELEM CN1 CN1Challenges`. CN1.Foundations.Ramified is published but compiled by neither CI
  nor the documented commands. Optionally add determinant/certificates/** to the path filter and run
  regenerate_and_diff.sh.
- **CI-8.** Add `permissions: contents: read`.
- **CI-9.** Pin elan-init.sh and the actions (SHA). Consider `runs-on: ubuntu-24.04`, since ubuntu-latest is migrating to
  26.
- **CI-10.** The header comment "nothing else is fetched" is loose.

## 3. Build configuration (item 2): PASS

- The public lakefile has no local path: Mathlib comes from git at d13f23b723b8, and `packagesDir` is removed.
- The manifest equals the checked tree's in every field but `packagesDir`, and its 8 dependency pins equal Mathlib
  d13f23b's own manifest.
- The toolchain is v4.34.1.
- The lib globs match the files present.
- The documented commands match the lakefile and the CI.

The fresh build's numbers come from the author's logs (8,908 cache files in 149.9 s; 8,980 jobs in 52.5 s, exit 0). bb did
not repeat the network download. The Linux build is CI.

**Low:**
- **B3.** .gitignore should cover AxiomCheck.lean, axioms.out, build.log and hashes.txt in determinant/formalization.
- **B6.** The build time is given as "about three and a half minutes" in two places and "3.4 minutes" in four; use one
  figure.
- **INFO-2.** VERIFICATION.md says "one line added" to the manifest; the line was changed.

## 4. Scrub (item 3): PASS

The diff is 89 files. The lane grepped every text file, the PDF's text and metadata, and all commit messages and trailers
for the internal list. Nothing internal is newly published.
- Every commit carries `Co-Authored-By: Claude Opus 5.5` only, with no session trailer or URL.
- The author identity (`dr.murphy.is.in@[Arda checkout].com`), the telperion/ tree and the DrMurphyIsIn/Arda link are those of the
  already-published first entry.
- No reviewer handle, track code, the internal tree or private path, session id, leanlock, Pant or BG material appears.
- bb's own scan of the 6574ce59 delta added lines and PDF found nothing internal either. The PDF's one "PENDING" hit is the
  word "depending".

**Low or optional:**
- **scrub-1.** The internal label "CN-1" names the first proof in 8 new ELEM comments: Glue.lean:7, 11, 16, 18 and 76,
  Hypotheses.lean:26, Sieve/Range.lean:17 and Sieve/Defs.lean:65. It is already public in the hash-pinned challenge header,
  so this is not a leak. If changed, it is comment-only.
- **B2, scrub-3, DOCS-10.** VERIFICATION.md:23 names the unpublished control's file (`ELEMNegControls/FakeBound.lean`). The
  READMEs and the paper describe it without the name. Drop the parenthetical, for uniformity.
- **scrub-4.** The machine model is disclosed; that is the user's choice.

## 5. READMEs, SURFACE.md and the paper (item 5): R2 required, the rest low

The numbers in the READMEs match E6's REPORT, bb's replay review and the paper; the lane checked all 79 relative links and
they resolve. The framing rules are kept: the proof is never called elementary, and FakeBound is not shipped, for the same
reason in every document. The credits match the paper's acknowledgments.

**SURFACE.md matches REPORT §6 and surface.log entry by entry.** That covers the 7 F1-marked and the 11 other unused
declarations, Lemma 2's A(m) as the only part used, and `redHom_re`/`redHom_im` as USED during elaboration.

**The paper copy.** paper.tex and paper.pdf at 6574ce59 equal the record versions (d1eab954, a888c114). appendix_siegel.tex
(922e77ce) equals the live file, and line 8 reads "This appendix was checked only by a separate AI review session, not by a
referee." The PDF has 28 pages and no PENDING marker.

**R2 (required; DOCS-1, which the verifier rated low, but it is the paper's P1 again, on the front page).** README.md:163
(6574ce59) says the review session "replayed those checks". The antecedent includes E6's twelve recorded checks, which bb did
not re-run. Use the paper's wording:

> A separate AI review session then re-ran Comparator and the closure audit with its own build of the project's modules and
> of nanoda, and ran five controls of its own: both kernels accepted the theorem again, its closure audit agreed, and all
> five controls failed as required.

With it, fix DOCS-3, the determinant-route clauses at README.md:301 and determinant/README.md:216 ("replayed the final
checks with its own build of the project and of nanoda"). Write "re-ran Comparator and the closure audit with its own
build of the project and of nanoda, and ran five controls of its own". The first proof's lines 123 and 299 are unchanged
from v1.0.1 and are not part of this PR.

**Low:**
- **DOCS-4, META-6.** paper/README.md says "The three new ones". refs.bib has 11 entries not in the first paper.
- **DOCS-5.** No README credits Appendix A's sources or says how it was drafted. The paper does.
- **DOCS-6, B7.** "its compiled files are re-checked through the Comparator export" (paper §7.6 and paper/README.md:73)
  overstates. The fresh copy's cached files were not replayed. The Mathlib constants of the closure were re-checked in the
  run of record, against the shared package tree at the same revision. Say that, at the next revision.
- **DOCS-7.** The top README's determinant paragraph and the paper README should say that the Comparator runs were local
  and unsandboxed, as every other document does.
- **DOCS-8.** paper.tex:157 "will live" should be "live".
- **DOCS-9.** One sentence in the formalization README explaining that the name `ELEM` is historical, after companions/
  elementary, and not a claim.
- **DOCS-13.** Nits: "entry" for each proof; v1.1.0 undated and its DOI reserved in the top README; NOTICE.md omits
  lean4export.

**The delta 413d3b14..6574ce59.** bb read every hunk.
- The CI claims match gh: runs, conclusions and durations of about four and three minutes.
- The PENDING placeholders and the `\pending` macro are gone, with 0 left. A stale LaTeX comment line remains:
  "% Results that do not exist yet …" at paper.tex:72 (cosmetic).
- One sentence speaks for the author: "The author read back the final paper and the verification record on 22 October 2026
  and approved them" (README.md, determinant/README.md, paper/README.md and paper §7.7). The lead relayed it as the user's
  decision. bb cannot verify it, so the user should confirm the wording, since it is in their name (DOCS-2).
- As noted in section 2, §7.8's description of the axiom check is true only after R1.

## 6. CITATION.cff and .zenodo.json (item 6): R3 and R4 required, the rest low

The checks that pass:
- Both files parse.
- The CFF 1.2.0 keys are present.
- version 1.1.0 and date-released 2026-10-22 hold if the deposit is made today.
- The reserved DOI is 10.5281/zenodo.23563656, the concept DOI 23550257, v1.0.1 23550992 and v1.0.0 23550258.
- The author matches v1.0.x, with no AI listed as an author.
- The licences match LICENSING.md.
- The first proof is byte-unchanged since v1.0.1.

**R3 (required; META-1, which bb checked at source).** The .zenodo.json description says "The repository contains two
independent proofs of the same Lean statement, with the same trust base." They are not independent:
- the determinant route vendors the first proof's foundations and finite part (110 closure constants);
- its converse "is unchanged from the first proof" (paper §6);
- the finite side closes through the first proof's witness lemma.

Zenodo is the permanent record. Suggested text: "two proofs of the same Lean statement, with the same trust base, by
different routes; they share the statement, the foundational modules and the converse (the Minkowski-bound proof that the
nine fields have class number one)."

**R4 (required; META-2, which bb checked at source).** The CITATION.cff abstract credits the determinant argument to Green and
van Dijk only. The paper's §1.3 says the companion note (twinheterodox/tenth-discriminant, companions/elementary, commit
64694aae) "supplies the explicit constants, the choice of parameters and the overall assembly", and it also credits Silberman
and Pratt. The abstract should credit as the paper does, for example: "It formalizes the argument of the companion note …
(commit 64694aae), built on contributions of L. Silberman, K. Pratt, B. Green and R. van Dijk: Green's derivative
determinant, made nonzero modulo an auxiliary inert prime by van Dijk's finite-field argument and divisible by Frobenius at
the inert primes, rules out q ≥ 2^15 …".

**Low:**
- **META-3.** "no constant … from outside Mathlib" (.zenodo.json and README.md:162) is literally false: there are Lean core,
  Batteries, Aesop and project constants. Use determinant/README.md:147's precise form.
- **META-4.** Link van Dijk versioned (2610.00409v1), and add the companion note as a related identifier.
- **META-5.** "kernel-checked twice" in the title reads as "by two kernels".
- **META-6.** At tag time, drop "(reserved, not yet published)" from paper/README.md, so the archive does not say it forever.
- **META-7.** LICENSING.md should cover Markdown documents inside determinant/formalization/.
- **META-10.** Before creating a GitHub release, confirm the GitHub-Zenodo webhook is off, or it would mint a new DOI in
  place of the reserved one.

## 7. What is required before the merge, in one list

1. **R1.** Replace check_axioms.sh's extraction with the whole-output match (ci1/check_axioms_strict.sh, tested), and add the
   fixtures and a self-test step.
2. **R2.** README.md:163 and the two "replayed the final checks" determinant clauses (README.md:301,
   determinant/README.md:216): use the paper's wording.
3. **R3.** .zenodo.json: "independent" → "by different routes; they share the statement, the foundational modules and the
   converse".
4. **R4.** CITATION.cff abstract: credit the companion note, Silberman and Pratt, as the paper does.

Then CI must be green at the new head (the R1 change runs under the path filter). bb will check the new head as a delta. The
user should also confirm the author-approval sentence (DOCS-2). Everything else is low and can follow at any time. No Lean
module changes, so section 1 stands.

## 8. Evidence (md5 -q)

| file (under [auditor's tree]/review_cn1/pr1/) | md5 |
|---|---|
| run_equiv.sh | `4445c5173ada6d035b6852cdb36b9ca0` |
| logs/equiv_result.txt | `6bccbbab7a7260f6f4ab4f21ca248719` |
| logs/equiv_chain.log | `d9d7a8eb68ba0cf8c85ad986e6741105` |
| logs/build_pub.log | `f12bf61c901c1b66f19f074ae3538a34` |
| logs/build_R.log | `111ae0e1a2222f1df9da63547a528838` |
| logs/pub_files_md5.txt | `175d9951625d8bd0ecb5bdd96c2bdb5c` |
| equiv/hashes_pub.txt = equiv/hashes_R.txt | `9b91f26f5eb463ce3c50b27710fd2e5a` |
| equiv/export_pub.ndjson = equiv/export_R.ndjson | `5b1cacd123ee8724c9719f839196f514` |
| ci1/Evil.lean | `b1ffa8091fe4fb1c5d44c70545ba8e33` |
| ci1/Evil.out | `5c66108e0c9395c0303815ae7c396bce` |
| ci1/Evil2.lean | `d19e7ef0bae1d84d5ab99a485c529040` |
| ci1/Evil2.out | `937fdba9d42818e87ae8d2622582c5ce` |
| ci1/check_axioms_413d.sh (the published script) | `c76c52132beb426c8a09c0506431b806` |
| ci1/check_axioms_strict.sh (bb's tested fix) | `53df3cbb24e9319b218f4854a03babcd` |
| ci1/results.txt | `f8b2aa03740270e45d6a95aabf857d68` |
| ci/check_axioms_suggested.sh (the lane's variant) | `3b6ff99be265892d8323f696fac529c2` |
| delta/paper_6574.tex | `d1eab954d6d0d1fa11b866528b53e33f` |
| delta/paper_6574.pdf | `a888c114d88b1129c63a8b07e0c669eb` |

| file at 6574ce59 | md5 |
|---|---|
| .github/workflows/determinant.yml | `1b400c279854b968f1fb323cc76cd2a8` |
| determinant/formalization/scripts/check_axioms.sh | `c76c52132beb426c8a09c0506431b806` |
| CITATION.cff | `9b8fb14cb8477b3e8dcd4a91f4f3611d` |
| .zenodo.json | `2fe685c1e9c1f8bcae7d44a8a17b0d56` |
| README.md | `ccb55105e07e736e2666d70070099ae8` |

The two 528 MB export files will be deleted once the merge is done; their md5s are recorded above.

---

## Add.1 (2026-10-22, 14:22): delta 6574ce59..5e4b003, the R1-R4 fixes

AI review by bb, NOT an operator read-back.

**Scope.** Three commits, each with Co-Authored-By only and no session trailer:
- ac6b1d84 "Make the CI checks strict, with a self-test over fixtures";
- 80354fa2 "Describe the review's re-run accurately; correct the archival metadata", the pushed PR head;
- 5e4b003 "Retitle the v1.1.0 record", local and not yet pushed when this was written; it changes only the title line of
  CITATION.cff and .zenodo.json.

The range touches 64 files, 52 of them new fixtures, and **no .lean file**, so section 1's equivalence stands unchanged.

**Verdict: PASS. R1 to R4 are all fixed, and CI is green at 80354fa2.** For 5e4b003, see the last item below. bb's merge
gate is met. Merging, the tag and the Zenodo deposit are the user's decisions.

- **R1, fixed.** check_axioms.sh (`83d53a62368dd04ed4ad0e37268ea252`) is bb's tested whole-output script, code line for
  line. Only the header comment is longer.
  - On bb's 29 cases (the lane's 28 plus the real-Lean `#evil[` attack) its verdicts equal bb's strict script's in every
    case.
  - check_no_sorry.sh (`767aa37ba37c23953c9f3568f83ce31a`) now fails closed. It requires "Build completed successfully" and
    exactly one line mentioning sorry, which must be the challenge's warning, and it rejects sorryAx. bb's two adversarial
    logs, made from the real CI log (an extra ELEM sorry, and the challenge warning moved to ELEM), are both rejected.
  - test_checks.sh (`27d5fe95eeea84cc2d3bbd164eb8a1d3`) and 52 fixtures:
    - bb ran it on a `git archive` of 5e4b003: **ALL 54 CASES OK** (test_checks.out `c5c51d0c`);
    - the committed fixtures include the real-Lean `«#evil[»` attack;
    - run against the 6574ce59 scripts, the same self-test reports **16 OF 54 CASES WRONG**, the `#evil[` cases among them
      (test_checks_oldscripts.out `a49c41fd`). That confirms VERIFICATION.md's new claim.
  - regenerate_and_diff.sh, run by bb: ALL OK.
  - No absolute path of any kind appears in the 52 fixtures.
- **The workflow** (`966ed8fc786f8cb84cdf94e7de5ac0df`). These lows from the main review are now done:
  - CI-3: the self-test runs before the build;
  - CI-7: `lake build ELEM CN1 CN1Challenges`, plus the sieve regeneration, with `determinant/certificates/**` added to the
    path filter;
  - CI-8: `permissions: contents: read`;
  - CI-4: `lean`'s exit status is no longer hidden behind a pipe;
  - CI-9: elan v4.2.4 from its release tarball, checksum-pinned, and the actions pinned to SHAs.
  - bb verified the pins: checkout `34e11487…` is v4.3.1, upload-artifact `ea165f8d…` is v4.6.2 (gh api), and elan
    v4.2.4's linux tarball sha256 is `42b94d42…` (downloaded, recomputed). All three MATCH.
- **CI at 80354fa2** (gh, read-only).

  | run | trigger | result |
  |---|---|---|
  | 39827301611 | push | success |
  | 39827310062 | pull_request | success |

  Both logs show:
  - "ALL 54 CASES OK" (the self-test on Linux with GNU tools);
  - the sieve "ALL OK";
  - "Build completed successfully (8984 jobs)";
  - "OK: the only sorry is the challenge statement's";
  - `'CN1.classNumber_eq_one_iff' depends on axioms: [propext, Classical.choice, Quot.sound]` and the strict check's OK.
- **R2, fixed.** README.md now says the review session "re-ran Comparator and the closure audit with its own build of the
  project's modules and of nanoda, and ran five controls of its own". So do both AI-use sections (DOCS-3), and the
  formalization README's "Independent replay" line.
- **R3, fixed.** .zenodo.json says "two proofs … by different routes; they share the statement, the foundational modules and
  the converse". The README says "they are not independent of each other".
- **R4, fixed.** The CITATION.cff abstract credits the companion note (commit 64694aae) for the constants, parameters and
  assembly, and Silberman, Pratt, Green and van Dijk, as the paper does.
- **Other lows from the main review, now fixed:**
  - DOCS-7: the unsandboxed caveat is in the README;
  - META-3: "beyond Mathlib and its dependencies";
  - META-4: van Dijk linked as v1;
  - META-5: the title is "Two kernel-checked Lean 4 proofs …" (5e4b003);
  - B6: "3.4 minutes (202 s)";
  - INFO-2: the manifest line is described as "changed";
  - B2/DOCS-10: the FakeBound file name is dropped;
  - B3: .gitignore covers the recipe outputs;
  - NOTICE.md names lean4export.
- **Scrub of the delta.** Every changed file was grepped for the internal list. The only hits are names the first entry
  already published (Telperion, the Arda PR links) and the machine model (scrub-4, the user's choice).
- **Still open (low, at any time or at tag time):**
  - **P2, paper §7.8.** The sentence "which the workflow accepts only if the whole list, however Lean wraps it, consists of
    these three axioms" is true of the workflow as merged. But the runs it cites (39820561684 and 39820562159, at 413d3b14)
    ran the old script.
    - Before the Zenodo deposit, cite the new head's green runs (39827301611 and 39827310062, which run the strict check and
      the self-test), and say "every entry is one of these three", since a subset passes.
    - **The user agreed to this edit in this session ("Agreed", 2026-10-22).**
  - **DOCS-6.** Paper §7.6 and paper/README.md:73 still say the fresh copy's Mathlib files are "re-checked through the
    Comparator export".
  - **DOCS-8.** paper.tex:156 still says "will live".
  - **DOCS-4.** paper/README.md:17 still says "The three new ones".
  - **META-6.** At tag time, drop "(reserved, not yet published)" (paper/README.md:11).
  - **META-10.** Confirm the GitHub-Zenodo webhook is off before any GitHub release.
  - **The rest:** DOCS-5, DOCS-9, META-7, scrub-1, CI-12, and optionally a `git grep warn.sorry` guard.
- **About 5e4b003.** If it is pushed, it changes only the two title lines. It falls outside the workflow's path filter, so no
  CI run is triggered, and the last CI run covering the formalization stays the green one at 80354fa2. bb has read it, and it
  is covered by this PASS.

**Evidence** (under [auditor's tree]/review_cn1/pr1/delta2/, md5 -q):

| file | md5 |
|---|---|
| test_checks.out | `c5c51d0cffd6dcf3ce4fb7041f1f6a42` |
| test_checks_oldscripts.out | `a49c41fddafa1ce9f24f1063871feeb2` |
| regen.out | `2837a945ae0cf9c6931fd6f759963ba3` |
| sorry_extra_elem.log | `27fafe6b4c2db5a0c209eb402575b2a6` |
| sorry_moved_to_elem.log | `17fe631c057517563c1e701f63f80da6` |
| scrub_hits.txt | `a0c9ac83c310be61066c0323d4143d4b` |

| file at 5e4b003 | md5 |
|---|---|
| CITATION.cff | `4a14569b217b4f1f0ea1c6d9773b16a1` |
| .zenodo.json | `b9f06d7c0134bd777fc33c07a7d5b017` |
| README.md | `c74be0bd434b812775a0b9af26649cd2` |
| determinant/README.md | `2f83500db0b4191eb5d6408ac9345736` |
| determinant/formalization/VERIFICATION.md | `0c1119290c50122049f759aa1ca10dee` |

The pre-addendum review is kept as REVIEW_PR1_DETERMINANT_pre_add1_691179db.md.

---

## Add.2 (2026-10-22, 14:27): delta 5e4b003..0152ae6, docs and paper only

AI review by bb, NOT an operator read-back.

**Scope.** Three commits, each with Co-Authored-By only:
- 0b533d8 cites the strict-check CI runs;
- 9a30601 is the final paper, with the subset wording;
- 0152ae6 is the release commit (META-6).

They touch 6 files: three READMEs, VERIFICATION.md, paper.tex and paper.pdf. **No .lean, .sh, .py, .yml, .json or .cff file
and no fixture changed**, so Add.1's checks and the equivalence stand.

**PASS.** Every changed sentence is accurate.

- **Paper §7.8, P2 done as the user agreed** (paper.tex at 0152ae6, `03711091474571631d123269641c1163`).
  - It now cites the green runs at 80354fa2 (39827301611 and 39827310062), with the steps in their real order: the
    self-test, the sieve regeneration, `lake build ELEM CN1 CN1Challenges` with 8,984 jobs, one sorry, and the axiom check.
  - The check is described as "a single axiom list for the theorem, every entry of which is one of propext, Classical.choice
    and Quot.sound".
  - bb confirmed each step against the run logs in Add.1. The same wording is in the formalization README and in
    VERIFICATION.md.
- **The formalization README's expected OK line** now equals the CI log's line byte for byte: `OK: CN1.classNumber_eq_one_iff
  depends only on standard axioms: propext,Classical.choice,Quot.sound`.
- **Fixed:**
  - DOCS-6: §7.6 and paper/README.md now say that the fresh copy's cached Mathlib files "were not replayed through a kernel
    in this fresh copy", and that the closure's Mathlib constants were re-checked by both kernels in the run of record;
  - DOCS-8: "will live" is gone;
  - DOCS-4: refs.bib is described as "Each new entry was checked at its source";
  - META-6: "(reserved, not yet published)" is dropped;
  - the "outside Mathlib" wording in the comparison table and the closure paragraph is now "no library beyond Mathlib, Lean
    core, Batteries and Aesop";
  - the stale LaTeX comment is removed.
- **The PDF** (`b6016974ece2e2a4cf49d11dbfe32c15`, 28 pages) agrees with the source:
  - pdftotext finds both run ids and "every entry of which";
  - "ALL 54 CASES OK" is there, broken across a line;
  - "will live", "re-checked through the Comparator export" and "PENDING" are absent.
- **Scrub:** the added lines and the PDF text are clean of the internal list.
- **Info:**
  - The lead reports META-10 checked (no webhooks); bb did not query the repository settings.
  - 0152ae6's commit message, "the paper's DOI is published", anticipates the Zenodo Publish, which the user does.
- **CI at 0152ae6:** runs 39831293800 (push) and 39831297122 (pull_request) were in progress when this was written. Merge on
  green, as planned.

Merging, the tag, the GitHub release and the Zenodo Publish are the user's decisions.

| evidence (under [auditor's tree]/review_cn1/pr1/delta3/) | md5 |
|---|---|
| paper.tex (0152ae6) | `03711091474571631d123269641c1163` |
| paper.pdf (0152ae6) | `b6016974ece2e2a4cf49d11dbfe32c15` |
| paper.txt (pdftotext) | `2976afce8bee36d6ba79e4dff21d66bf` |

The pre-addendum review is kept as REVIEW_PR1_DETERMINANT_pre_add2_1b245f28.md.

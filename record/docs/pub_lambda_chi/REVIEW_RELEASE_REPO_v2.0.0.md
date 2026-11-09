# REVIEW_RELEASE_REPO_v2.0.0: bb's review of the final v2.0.0 release state, b0a613a..cd87245

2026-11-01. **AI review by bb, NOT an operator read-back.** I used read-only git (log, diff, show, archive into bb's scratch directory,
ls-remote). I ran a copy of verify_md5.sh on scratch directory extracts, and pdflatex/bibtex on a scratch directory copy of paper/. I did not
use or read the Zenodo token, and did not touch the draft. No team file other than this one was written. Nothing was committed,
pushed, tagged or uploaded.

This replaces the earlier delta request (b075e25 / f6a3c8c) and covers the whole range.

**Object.** [local path], branch release-v2.0.0, local only.

| commit | content |
|---|---|
| b075e25 | the assembly; meta diff cb238f69 |
| f6a3c8c | the Use of AI read-back line |
| **cd872452068cbbb4e8271275f0301c19b23b8f5b** (HEAD) | DOI and date |

The parent is b0a613a (v1.0.0). local main = origin/main = b0a613a, so a fast-forward is possible. The remote has only the v1.0.0
tag.

## Verdict: PASS. Ready for steps 1–8 of the lead's sequence, with the four pre-publish checks below

| check | result |
|---|---|
| commits | Three commits, all authored "Dr. Murphy <…@users.noreply.github.com>". Each ends with Co-Authored-By: Claude Opus 5.5 only. **No Claude-Session trailer** |
| cd87245 delta | 4 files: CITATION.cff, README.md, paper/main.tex and main.pdf, 7 lines each way. TODO_V2 → 23858929 in all three text files; TODO_DATE → 2026-11-01 / "1 November 2026". Nothing else changed. b075e25..HEAD touches only these 4 files |
| main.tex vs the reviewed text | HEAD main.tex **8135804d** differs from v2/paper/main.tex fe679da8 (REVIEW_PRERELEASE_v2.0.0_delta) in **exactly three lines**: \date, the DOI line, and the Use of AI sentence ("read and approved this text on 1 November 2026"). The rest of the tree was checked against v2/ at b075e25 earlier today: placeholders only; manifests append-only (provenance 19→31, lean 55→57); certificates/ = v2/certificates plus MD5SUMS.txt |
| file md5s | main.tex 8135804d…, main.pdf **d3e5068c…**, CITATION.cff 9f155517…, README.md c0f2233b…, .zenodo.json cd376197…, all as the lead stated |
| no TODOs | git grep finds TODO/TBD/FIXME only in provenance/REVIEW_PRERELEASE_v2.0.0.md:122. That is my own N5 text, a verbatim record. No TODO_DATE or TODO_V2 anywhere. The PDF text has 0 "TODO" |
| CITATION.cff | version v2.0.0, date-released **2026-11-01** (ISO, same style as v1's 2026-10-31), doi 23858929. The identifiers are 23858929 (v2), 23840082 (v1) and 23840081 (concept) ✓ |
| DOI consistency | Every v2 DOI in README, main.tex and CITATION is 23858929. v1 is 23840082 and the concept 23840081 everywhere. .zenodo.json has no DOI field, the same keys as v1, version v2.0.0, no TODO. Its description has 0.27643, 0.27912, 0.49330 and "a separate AI auditor session (identical in every field except wall time)" ✓ |
| **PDF rebuild** | A scratch directory copy of paper/ gives pdflatex, bibtex, pdflatex, pdflatex all rc 0, 0 errors, no undefined or multiply defined refs, 1 overfull box (v1's), **38 pages**. **The rebuilt PDF's pdftotext -layout is identical to the committed main.pdf d3e5068c's**, so the committed PDF is the current source. The front matter reads "Version 2.0.0, released 1 November 2026", the DOI 10.5281/zenodo.23858929, then v1 and the concept |
| verify_md5 (tree) | git archive of HEAD into the scratch directory: 268 files; 57/64/31/65/8/22 entries; "all md5s match", rc 0 |
| **preview zip** | My own `git archive --format=zip --prefix=real-dirichlet-dbn-lean-2.0.0/ HEAD` has md5 **b57e19eacad2ce4ac7dc09ebf77a0daa**, equal to the lead's b57e19ea. Unzipped: 268 files, tree = the tar extract (diff -r clean), verify_md5 all match, rc 0 |
| tamper control | One appended byte in certificates/README.md, plus an unlisted probe file in provenance/, gives MISMATCH, UNLISTED and "md5 check FAILED", rc 1. Scratch copy only, then deleted |
| hygiene (whole HEAD tree) | No /Users or /private path. No e-mail address. No token-like string: the only ≥40-character alphanumeric non-hex strings are three Lean identifiers. No access_token, ZENODO_TOKEN or Bearer. The "Claude-Session" hit is my review's own scan sentence. The arda / -home-user-Arda hits are in v1 files already public (GenDefs, the comparator README, three v1 reviews) or in my scan sentence. "bit for bit" / "bit-identical" occurs only in verbatim provenance reviews, correctly scoped there. **Non-BMP characters: only U+1D4DD 𝓝 and U+1D4D5 𝓕, the Mathlib notation letters, which v1 also has. No emoji** |

## Pre-publish checks (please do these and send the results with step 5)

1. **Reserved DOI survives the metadata PUT.** After step 6's PUT, and *before* publish, GET the draft. Confirm that
   metadata.prereserve_doi.doi is still **10.5281/zenodo.23858929**. The PDF, README and CITATION hard-code it, so a changed DOI
   would make all three wrong.
2. **Files.** The draft must hold exactly two files after the replacement, with v1's a4c6265a and 61049e53 gone:
   - the tag zip, whose md5 should again be **b57e19ea**, since git archive of the annotated tag peels to the same commit (cd87245);
   - paper/main.pdf **d3e5068c**, the committed PDF, not a rebuild.

   Compare the draft's file checksums with these before publish.
3. **Tag.** The annotated tag v2.0.0 must point to cd87245, with no Claude-Session line in the tag message. Push main by
   fast-forward only (main = origin/main = b0a613a now).
4. **No GitHub Release** while a GitHub–Zenodo webhook could be active for the repo. A Release event would mint a second Zenodo
   version. The tag push alone does not trigger it.

## Nit (non-blocking)

- The verifier's description is stale by omission. README:308 ("every manifest: lean/, logs/, challenge/, provenance/") and
  main.tex:539 (the "Through Lake" item) are v1 text. They do not mention certificates/, which v2's verify_md5.sh also checks
  (65 entries). Nothing in them is false. Fixing main.tex would need another PDF rebuild and review delta, so I suggest leaving it
  for a later version, or fixing only the README comment if you rebuild anyway.

**Not checked by me:** the Zenodo draft itself (it is private, and I did not use the token). The public-record check after publish
(DOI resolves, record version v2.0.0, file md5s, concept links v1 and v2) is step 8.

## bb's files (scratch directory)

relv2f/ (tar extract of HEAD), relv2f_preview.zip b57e19ea, relv2pdf/ (rebuild; rebuilt.txt = committed.txt).

No RH-facing claim. AI review by bb, NOT an operator read-back.

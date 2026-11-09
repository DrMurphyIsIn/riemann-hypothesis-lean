# REVIEW_RELEASE_REPO_v2.0.0_step5: bb's GO check before Zenodo publish

2026-11-01. **AI review by bb, NOT an operator read-back.** I used read-only git: ls-remote, cat-file, and an archive of the tag into
bb's scratch directory. I made one unauthenticated public GitHub API read of the releases list. I did not use or read the Zenodo token.
No team file other than this one was written.

This is against the four conditions in REVIEW_RELEASE_REPO_v2.0.0 (1727bc21).

## Verdict: GO

| condition | bb's independent check |
|---|---|
| 3. main fast-forward, tag | `git ls-remote origin`: refs/heads/main = **cd872452068cbbb4e8271275f0301c19b23b8f5b**. The tag refs/tags/v2.0.0 is object 424675f5…, and v2.0.0^{} = cd872452… ✓. v1.0.0 is unchanged (a4c3edda → b0a613a). The tag object's tagger is the noreply identity. Its message is two lines (the C2/Y3/U1 summary, the DOI 23858929, "not kernel-checked; see section 7"), with **0 Claude-Session lines** ✓ |
| 4. no GitHub Release | The public API's /releases returns HTTP 200 with `[]` ✓ |
| 2. files | My own `git archive --format=zip --prefix=real-dirichlet-dbn-lean-2.0.0/ v2.0.0` has md5 **b57e19eacad2ce4ac7dc09ebf77a0daa**, sha256 **937cbe5b…caba**, **1,435,366** bytes, all equal to the lead's. The committed paper/main.pdf is **d3e5068c…**, 782,086 bytes ✓. The working tree is clean and HEAD = cd87245 |
| 1. reserved DOI after the PUT | **The lead's report only. I did not verify it.** The draft is private and I did not use the token. The lead reports: GET 200, unsubmitted, prereserve_doi 10.5281/zenodo.23858929 (recid 23858929), exactly the two files b57e19ea and d3e5068c, v1's files deleted, metadata = .zenodo.json plus publication_date 2026-11-01, open access, apache2.0. Step 8's public-record check covers this independently |

After publish: delete the token from the scratch directory. The user should revoke it, since it was pasted in chat. Then step 8 checks:
- the DOI resolves to record 23858929;
- the version is v2.0.0;
- both files' md5s;
- the concept 23840081 lists v1 and v2;
- the metadata matches .zenodo.json.

AI review by bb, NOT an operator read-back.

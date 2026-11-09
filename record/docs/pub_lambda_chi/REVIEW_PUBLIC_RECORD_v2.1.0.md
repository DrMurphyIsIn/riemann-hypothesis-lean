# REVIEW_PUBLIC_RECORD_v2.1.0: bb's public-record check of real-dirichlet-dbn-lean v2.1.0

2026-11-03. **AI review by bb, NOT an operator read-back.**
- **Access:** unauthenticated public reads only: the Zenodo REST API, the file downloads, doi.org and `git ls-remote`. No token
  was used.
- **Local git:** read-only `git archive` / `show` / `rev-parse` on [local path].
- **Writes:** the downloads went to bb's scratch directory (pubrec/). No team file other than this one was written.

## Verdict: PASS. The public record is exactly the reviewed release

| check | result |
|---|---|
| record | /api/records/23931764 returns HTTP 200: status published, state done, submitted true |
| DOI | 10.5281/zenodo.23931764: doi.org → 302 → **200 at zenodo.org/records/23931764** ✓ |
| concept | 23840081 (10.5281/zenodo.23840081) now resolves to **23931764** ✓ |
| versions | total **3**: 23931764 v2.1.0 (2026-11-03), 23858929 v2.0.0 (2026-11-01), 23840082 v1.0.0 (2026-10-31) |
| metadata | version **v2.1.0**, publication_date **2026-11-03**, open access, apache2.0, software; creator Murphy, Peter W.; 7 keywords; **8 related identifiers**. These are v2.0.0's, plus arXiv:2610.12803 and …/tree/v2.1.0 |
| files | exactly two: **real-dirichlet-dbn-lean-2.1.0.zip md5 ef468f7d…** (1,747,417 bytes) and **main.pdf md5 b3b0632a…** (821,217 bytes) |
| **downloads** | **Both fetched files match the API md5s.** The zip is **byte-identical to bb's own `git archive --prefix=real-dirichlet-dbn-lean-2.1.0/` of tag v2.1.0**, and main.pdf is byte-identical to the committed paper/main.pdf at the tag |
| v2.0.0 and v1 untouched | 23858929 still has zip b57e19ea and pdf d3e5068c, and 23840082 still has zip 61049e53 and pdf a4c6265a, as in REVIEW_PUBLIC_RECORD_v2.0.0 |
| GitHub | origin main = **41672de3**; tag v2.1.0 (annotated, 108ca838) peels to 41672de3; one release commit after cd87245 |
| tag = reviewed tree | `git archive v2.1.0` is **diff -r identical** to pub_lambda_chi/v210 apart from git-ignored files: no V210_REPORT.md, no main_pre_*, no build artefacts, provenance/REVIEW_W2B3.md e195ebaa |
| paper | The tag's main.tex (085c7b29), diffed against the author-approved read-back version 7bb6b2a9, has **exactly** the three verified hunks: the date and DOI line, the approval date, and Appendix B (P3). The text of each hunk is as bb verified at 01bd92b8; the md5 difference from 01bd92b8 is not visible in content. pdftotext of the published PDF shows the DOI, e195ebaa, 0.2807226 / 0.2808812, 3.07·10⁻³, the 3 November approval sentence, and no TODO |

AI review by bb, NOT an operator read-back.

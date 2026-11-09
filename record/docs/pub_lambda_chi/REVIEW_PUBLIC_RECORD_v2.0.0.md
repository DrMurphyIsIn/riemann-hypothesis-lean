# REVIEW_PUBLIC_RECORD_v2.0.0: bb's step-8 public-record check of Λ_χ v2.0.0

2026-11-01. **AI review by bb, NOT an operator read-back.** I made unauthenticated public reads only: the Zenodo REST API, the
file downloads, doi.org, and `git ls-remote`. I used no token. The downloads and an unzip went to bb's scratch directory (pub8/). No team
file other than this one was written.

## Verdict: PASS. The public record is exactly the reviewed release

| check | result |
|---|---|
| record | /api/records/23858929 returns HTTP 200: id/recid 23858929, status published, state done, submitted true |
| DOI | doi 10.5281/zenodo.23858929; doi.org → 302 → **200 at zenodo.org/records/23858929** ✓ |
| concept | conceptrecid 23840081, conceptdoi 10.5281/zenodo.23840081. The concept DOI and /records/23840081/latest both resolve to **23858929** ✓ |
| versions | /versions?allversions gives total **2**: 23858929 v2.0.0 (2026-11-01, is_last) and 23840082 v1.0.0 (2026-10-31, index 0) ✓ |
| metadata | version **v2.0.0**, publication_date **2026-11-01**, access open, license apache2.0, type software. The title, the creators (Murphy, Peter W.), the 7 keywords and the **7 related_identifiers** (same relations, same order) equal .zenodo.json. **The description equals .zenodo.json's** character for character (3,147 characters) after HTML-entity unescaping. Zenodo stores `<` and `>` as `&lt;` and `&gt;`, which display correctly |
| files | Exactly two files, as listed:<br>- real-dirichlet-dbn-lean-2.0.0.zip, md5 b57e19ea…, 1,435,366 bytes;<br>- main.pdf, md5 d3e5068c…, 782,086 bytes |
| **downloads** | Both files fetched from the public content links. **pub.zip is cmp-identical to bb's own `git archive` of the tag v2.0.0. pub.pdf is cmp-identical to the committed paper/main.pdf.** The published zip unzips to 268 files, and verify_md5 says "all md5s match" |
| v1 untouched | 23840082 is still v1.0.0, 2026-10-31, with main.pdf a4c6265a and the zip 61049e53, the concept unchanged |
| GitHub | origin main = cd872452; tag v2.0.0 (424675f5) peels to cd872452; no GitHub Release (step 5) |

**Remaining (user only):**
- [an internal security follow-up, omitted from this copy]
- Hexagon v2, through the user's account.

**Carried forward:** the README:308 / main.tex:539 nit (the verify_md5 scope omits certificates/) is for a later version.

AI review by bb, NOT an operator read-back.

# REVIEW_PUBLIC_RECORD_BOC_v2.0.0: bb's public-record check of boundaries-of-class v2.0.0 (entries 5 and 6)

2026-11-03. **AI review by bb, NOT an operator read-back.**
- **Access:** unauthenticated public reads only: the Zenodo REST API, the file downloads, doi.org and `git ls-remote`. No token
  was used.
- **Local git:** read-only `git archive` / `show` / `rev-parse` on [local path].
- **Writes:** the downloads, unpacked trees and the two compiles went to bb's scratch directory (pubrec/).

**bb's own error, disclosed.**
- bb's first `git -C [local path] archive -o bb_boc.zip v2.0.0` used a relative output path, so it wrote one untracked
  file, bb_boc.zip (9,735,984 bytes), **into [local path], which is read-only for bb.
- bb deleted it at once. `git status --porcelain` there is empty again, and nothing tracked was touched.
- The comparison was redone with an absolute path into the scratch directory.

## Verdict: PASS. The public record is exactly the reviewed entries 5 and 6. One nit (N1)

| check | result |
|---|---|
| record | /api/records/23924566 returns HTTP 200: status published, state done, submitted true. Version **v2.0.0**, publication_date 2026-11-03, open, apache2.0, software, creator Murphy, Peter W.; 12 related identifiers including …/tree/v2.0.0 |
| DOI and concept | 10.5281/zenodo.23924566 → 200 at records/23924566. The concept **23550257 resolves to 23924566** ✓ |
| versions | total **7**: v1.0.0 23550258, v1.0.1 23550992, v1.1.0 23563656, v1.2.0 23578359, v1.3.0 23665245, v1.4.0 23690870, v2.0.0 23924566. The earlier six still list their own files |
| files | four, all fetched and **md5-equal to the API**: boundaries-of-class-v2.0.0.zip **d5f8be74**; two-sided-bounds-paper.pdf **38b63fb6**; class-number-3500-paper.pdf **1e7d61b0**; imaginary_quadratic_fields_h_le_3500.txt.xz **4504507b** (142,984,540 bytes) |
| zip | **byte-identical to bb's own `git archive --prefix=boundaries-of-class-v2.0.0/` of tag v2.0.0** |
| PDFs | both byte-identical to the committed two-sided-bounds/paper/paper.pdf and class-number-3500/paper/paper.pdf at the tag |
| GitHub | origin main = **1c17607e**; tag v2.0.0 (1d55f452) peels to 1c17607e ("Merge pull request #7: v2.0.0, entries 5 and 6"). The release commits carry Co-Authored-By only, with **no Claude-Session trailer** ✓ |
| **entry 5 tree** | two-sided-bounds/formalization in the tag: **144 .lean = ad6e14c8** (the tree bb replayed in REVIEW_EHC1_RELEASE5 Add.1). comparator_config 5f7eeb86, lakefile 372d7c02, manifest a9016966 and the challenge **fc55db12** are equal to release5; numerics/ is **diff -r identical** to release5/numerics (MD5SUMS 1ec4f0bd) |
| entry 5 paper | The tag's paper.tex (61123e9a), diffed against the last-passed f9a46921, has exactly two changes: the stock Comparator named "v4.34.0 build (57b65af9, without the patched hunk)" (bb's suggestion), and bb's proposed replay sentence, verbatim |
| entry 6 paper | The tag's paper.tex (eb661aa0), diffed against the last-passed 63ccbaed, has exactly two changes: the DOI 10.5281/zenodo.23924566 in the date line and in the data paragraph |
| **the deposited list** | xz -dc gives sha256 **cedfb7c440bc0814beaff0e3882649e5cd188dcc71daa7adf9bdb5e7a502057b**, **equal to the R1CHECK digest**. It has **50,299,869** lines, maximum n **3,495,584,467** at **h = 3477**, and **0** lines with h > 3500 |
| shipped sources | range3/rsieve_v4.c is f4d9fafd: the pinned 1cdb7437 with two header comment lines reworded (diffed). **Compiled by bb with the README's command, it gives 69491dc0, byte-identical to the pinned binary.** range1.c compiles to **639cabde**, the pinned range-(1) binary. The README's "reproduces the pinned binary byte-for-byte" holds for both |
| public-clean | grep over two-sided-bounds/, class-number-3500/ and README.md: no internal names or paths. The two "bb" hits are a C variable in range1.c and rsieve_v4.c |

**N1 (nit, for a later version).** class-number-3500/README.md (§"A note on the released scripts", line ~249) says "see `REPORT.md` in
the parent directory for the full list of reruns and diffs". **No REPORT.md exists in the tag**, at the root or in the entry. Either
ship it, cleaned, or drop the reference.

AI review by bb, NOT an operator read-back.

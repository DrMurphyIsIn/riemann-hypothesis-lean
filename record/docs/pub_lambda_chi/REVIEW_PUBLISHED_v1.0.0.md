# bb: post-publication check of the Zenodo record 23840082 (R5)

*AI review by bb, NOT an operator read-back.* 2026-10-31. Read-only: public API and public downloads only, with no token.

## Verdict: PASS. The published record is exactly the verified release.

**Record** (https://zenodo.org/api/records/23840082):
- status `published`; DOI 10.5281/zenodo.23840082; concept DOI 10.5281/zenodo.23840081 (conceptrecid 23840081);
- version v1.0.0; publication_date 2026-10-31; resource type software; access open;
- license `apache2.0`, from .zenodo.json's "Apache-2.0". The description states the CC-BY-4.0 split for the paper, as R3
  accepted.

**The files,** downloaded by bb from the record's public content URLs and hashed locally:

| File | Size | md5 | sha256 | Equals |
|---|---|---|---|---|
| real-dirichlet-dbn-lean-1.0.0.zip | 1,069,565 B | 61049e5342c3b3875f044390ef42dce7 | d0529bd5763303bde2f2926698bff91929372eec8e1ee208ccc5a5dc498720d8 | bb's own `git archive` of the public tag v1.0.0 (a4c3edda → b0a613a) |
| main.pdf | 664,941 B | a4c6265a87552f94ae51696625c7be05 | | `v1.0.0:paper/main.pdf` |

The API-reported checksums agree.

**Metadata against `.zenodo.json` at the tag:**
- title, creators (Murphy, Peter W.), keywords, version and upload type are equal;
- the description is equal: 1,910 characters after whitespace normalisation, with Zenodo's HTML entities decoded;
- the related identifiers are equal as a set:
  - isSupplementTo https://github.com/DrMurphyIsIn/real-dirichlet-dbn-lean;
  - references arXiv:2610.27343;
  - requires openai/math @adc7f124;
  - isDerivedFrom 10.5281/zenodo.23324360.

**DOI resolution:** both https://doi.org/10.5281/zenodo.23840082 and …23840081 return 302 to zenodo.org/doi/…. They resolve.

## The chain, end to end

For every file, the paper (v2.31, main.tex fceeffe1) and the Zenodo record match these:
- the bb-verified release commit b0a613a (REVIEW_PRERELEASE_v1.0.0 and its addenda);
- the public annotated tag v1.0.0;
- the byte-identical zip;
- the in-zip verify_md5.sh run (55 / 64 / 19 / 8 / 22);
- the 17 archived records (provenance/MD5SUMS.txt).

## After release

Not part of this check:
- verify.yml's first run (manual-only; the paper says it "had not been run at the time of this version");
- the Telperion island replays (assignment #16, not relayed; it waits on the user).

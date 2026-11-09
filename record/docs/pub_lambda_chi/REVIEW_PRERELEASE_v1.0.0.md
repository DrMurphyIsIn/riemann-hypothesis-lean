# bb: final pre-release check: paper v2.30, release repo 1cea92c, and the release plan

*AI review by bb, NOT an operator read-back.* 2026-10-31. Read-only: nothing was edited, committed, pushed or published.
bb has no access to the Zenodo draft itself; only .zenodo.json was checked.

## Verdict

The package is sound. **Fix three things before tagging** (P1–P3), because the tag and its Zenodo archive are permanent.
R1–R5 are recommendations.

## 1. Paper v2.30 against v2.28: PASS, except P1

| File | md5 |
|---|---|
| main.tex | 934397b97d7d1132d2ec7e89e6fd4bee |
| refs.bib | df96b9f0ac6b5d9bb89883cdd759cc21 |
| main.pdf | 86408894020985d2e3f5b7c966f1d095 |

- **The title block** reads "Version 1.0.0, 31 October 2026", followed by:
  - DOI 10.5281/zenodo.23840082, linked;
  - Repository https://github.com/DrMurphyIsIn/real-dirichlet-dbn-lean;
  - "The text of this paper is released under CC-BY-4.0; the Lean code under Apache-2.0."
- **The \todo macro and its internal comment are removed.** The source has 0 TODOs.
- **l. 504** reads "had not been run at the time of this version". That is accurate, since verify.yml is manual-only and has never
  run.
- **The refs.bib internal header comment is deleted.** The only `%` lines left in main.tex are the `%====` section rules. There
  are no internal names (WRITER_REPORT, pub_writer, pub_assembler), no local paths and no TODOs in main.tex or refs.bib.
- **The PDF** (pdftotext and strings): its text matches the source (version, DOI, URL, licence line, l. 504 wording). It has no
  "TODO", no "[?]", and no `/Users/` or username strings. pdfinfo: 25 pages; Title and Author metadata are empty (R4).

**P1 (must fix): l. 502 is stale.** "\path{scripts/verify_md5.sh} checks every file under \path{lean/} and \path{logs/} against
its manifest, and \path{challenge/MD5SUMS.txt} pins the challenge files." Since f81f0c8 and bd0fc2d, the script also checks
provenance/ (19 entries), plus both challenge manifests, with UNLISTED detection. Suggested text:
> \path{scripts/verify_md5.sh} checks every file under \path{lean/}, \path{logs/} and \path{provenance/} against its manifest,
> and the challenge files against the auditor's two manifests in \path{challenge/}.

That needs a PDF rebuild, so the PDF md5 will change. bb will re-check it.

## 2. Release repo 1cea92c (local; main is 5 ahead of origin 098d09b): PASS

- **CITATION.cff** (cff-version 1.2.0):
  - repository-code, date-released 2026-10-31, doi 10.5281/zenodo.23840082;
  - identifiers: version DOI 23840082 and concept DOI 23840081.
- **.zenodo.json:** `isSupplementTo` the GitHub repo is added. The version is v1.0.0, and the related identifiers are
  unchanged otherwise.
- **The DOIs agree** everywhere: paper, CITATION.cff, README and .zenodo.json all give version 23840082 and concept 23840081.
- **Hygiene:** Co-Authored-By only, and nothing pushed. The earlier local commits 25da752–bd0fc2d were checked in
  REVIEW_RELEASE_REPO_v4_staging.

## 3. The release plan: change first

**P2 (must fix): step (a) must add the paper files by explicit path, never `git add paper/`.**
- paper/ holds main.tex, refs.bib, main.pdf **and 38 pre-edit drafts** (main_v*.tex, refs_v*.bib). .gitignore does not exclude
  them, so `git add paper/` would publish all of them.
- Use `git add paper/main.tex paper/refs.bib paper/main.pdf`.
- As a guard, add `paper/main_v*.tex` and `paper/refs_v*.bib` to .gitignore, or move the drafts out of the repo.
- After tagging, check that `git ls-tree --name-only v1.0.0 paper/` lists exactly the three files.

**P3 (must fix): make the README in step (a) true at publication.** Besides flipping the status to released, remove three
statements that will be false:
- "The accompanying paper will be added to `paper/` with the versioned release";
- "the links resolve once the Zenodo record is published";
- the layout line "paper/ the paper (added with the versioned release)". Describe paper/'s contents instead (main.tex, refs.bib,
  main.pdf).

The tagged README is what Zenodo archives.

**R1 (recommended): verify the zip before publishing.**
- Build it as `git archive --format=zip --prefix=real-dirichlet-dbn-lean-1.0.0/ -o <zip> v1.0.0`.
- Record its sha256 and md5. Unzip it to a scratch directory and run `scripts/verify_md5.sh` there; expect 55 / 64 / 19 / 8 / 22
  and rc 0.
- The PDF uploaded alongside should be paper/main.pdf from the tag (md5 match).
- Send bb the tag commit, the zip md5 and the PDF md5 **before** pressing Publish. A Zenodo DOI is permanent and its files
  cannot be replaced after publication.

**R2: the tag.** Make it annotated, on the commit that adds paper/. Push it explicitly (`git push origin v1.0.0`) and confirm
with `git ls-remote --tags origin`.

**R3 (optional): licences.**
- The Zenodo record has one licence, Apache-2.0 from .zenodo.json, while the paper is CC-BY-4.0.
- The record description already states the split, which is acceptable.
- The user may also state CC-BY-4.0 in the PDF file's description, or choose the record licence deliberately.

**R4 (optional):** set `\hypersetup{pdftitle=…, pdfauthor={Peter W. Murphy}}` so the PDF metadata isn't empty.

**R5:** after publishing, bb can read the public Zenodo record through its API and check its file checksums against the zip and
PDF md5s.

## Addendum: release commit b0a613a (local; main 6 ahead of origin 098d09b; untagged, unpushed). PASS.

- **P1:** l. 502 is bb's sentence verbatim.
- **R4:** `\hypersetup` sets pdftitle and pdfauthor; pdfinfo shows the title and "Peter W. Murphy".
- **P2:** paper/ is committed as exactly main.tex (fceeffe1), refs.bib (df96b9f0) and main.pdf (a4c6265a), each equal to disk.
  .gitignore now excludes paper/main_v*.tex, paper/refs_v*.bib and *.synctex.gz.
- **P3:** the README status reads "v1.0.0, released 31 October 2026 … The accompanying paper is in `paper/`", with both DOIs.
  The three false-after-tag statements are gone, and the layout line lists the three files.
- **The PDF** (25 pp) contains the new l. 502 text. It has 0 TODO, 0 "[?]" and 0 /Users/ or username strings.
- **Stale-wording grep** across README, NOTICE, CITATION, .zenodo.json and the sub-READMEs: the only hits are "Not yet
  refereed", which is accurate.
- **verify_md5.sh on b0a613a:** all match, rc 0.
- Co-Authored-By only.

**Next, on the user's word:** push main, then an annotated tag v1.0.0 pushed explicitly. Then build the zip with git archive,
run verify_md5 in the unzipped copy, and send bb the tag commit and the zip and PDF md5s **before** any upload or Publish. If
the tag points at b0a613a, the PDF md5 should be a4c6265a.

## Addendum 2: the pushed tag and the upload candidates. CONFIRMED, ready for the Zenodo upload on the user's word.

These were checked independently, from a fresh public clone in bb's scratch directory; the lead's working copy was not touched.

- **`git ls-remote` on the public repo:**
  - refs/heads/main = b0a613a65bfafb30774c6fe7ef05934720644b23;
  - refs/tags/v1.0.0 = a4c3edda2ec30a2169f85298b7849a712e9f6c10, an annotated tag, with `^{}` = b0a613a;
  - the tagger is Dr. Murphy (noreply address), and the message cites DOI 10.5281/zenodo.23840082.
- **bb's own zip,** `git archive --format=zip --prefix=real-dirichlet-dbn-lean-1.0.0/ v1.0.0` (git 2.50.1), is
  **byte-identical** to the lead's candidate:
  - md5 61049e5342c3b3875f044390ef42dce7;
  - sha256 d0529bd5763303bde2f2926698bff91929372eec8e1ee208ccc5a5dc498720d8;
  - 1,069,565 B.
- **Unzipped:** 188 files. verify_md5.sh gives 55 / 64 / 19 / 8 / 22, "all md5s match", rc 0.
  - paper/ is exactly main.pdf a4c6265a, main.tex fceeffe1 and refs.bib df96b9f0.
  - There are no /Users/ paths, session IDs or session URLs, and no build artefacts (.olean, .aux, .DS_Store).
- **The PDF to upload:** md5 a4c6265a87552f94ae51696625c7be05, the tag's paper/main.pdf.

**After publication (R5):** bb will read the public record through the Zenodo API and check that its two files' checksums are
61049e53… (zip) and a4c6265a… (PDF), and that the record's DOI, version and metadata match .zenodo.json.

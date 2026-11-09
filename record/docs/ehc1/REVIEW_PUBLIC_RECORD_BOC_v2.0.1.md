# REVIEW_PUBLIC_RECORD_BOC_v2.0.1: bb's public-record check of boundaries-of-class v2.0.1 (reference corrections)

2026-11-03. **AI review by bb, NOT an operator read-back.**
- **Access:** unauthenticated public reads only: Zenodo REST, the downloads, doi.org, the Crossref REST API, Numdam item pages and
  `git ls-remote`.
- **Local git:** read-only `git archive` / `show` / `diff` on [local path], with **absolute** output paths into the scratch directory
  (pubrec201/). `git status --porcelain` is empty afterwards.
- **Writes:** no team file other than this one was written.

## Verdict: PASS. v2.0.1 is v2.0.0 plus reference corrections only, and the public record is exactly the tag

| check | result |
|---|---|
| record | /api/records/23932214 returns 200: published, done, submitted. Version **v2.0.1**, 2026-11-03, open, apache2.0, 12 related identifiers including …/tree/v2.0.1 |
| DOI and concept | 10.5281/zenodo.23932214 → 200 at records/23932214; the concept **23550257 → 23932214**. Versions total **8**; v2.0.0 (23924566) still has d5f8be74 / 38b63fb6 / 1e7d61b0 / 4504507b |
| files | zip **13488d09**, two-sided-bounds-paper.pdf **926cea3e** (fetched, md5-equal to the API). class-number-3500-paper.pdf **1e7d61b0** and the list xz **4504507b** are the same md5s as v2.0.0, so the list stays verified (sha256 cedfb7c4…02057b; REVIEW_PUBLIC_RECORD_BOC_v2.0.0) |
| zip and pdf | the zip is **byte-identical to bb's own `git archive --prefix=boundaries-of-class-v2.0.1/` of tag v2.0.1**; the pdf equals the committed two-sided-bounds/paper/paper.pdf |
| GitHub | origin main = **4d638e50**; tag v2.0.1 (c7e174e8) peels to 4d638e50 |
| what changed | `git diff --stat v2.0.0 v2.0.1` lists exactly 6 files: .zenodo.json and CITATION.cff (version and DOI), class-number-3500/README.md and MD5SUMS.txt, two-sided-bounds/paper/refs.bib, and two-sided-bounds/paper/paper.pdf (rebuilt). **No .lean, .tex, data or code file changed** |
| README (entry 6) | The MJ16 link is now `10.1090/mcom3050`. **Crossref: Mosunov, Jacobson, "Unconditional class group tabulation … to \|Δ\| < 2⁴⁰", Math. Comp. 85, 1983–2009** ✓. The slashed form 10.1090/mcom/3050 is 404 at both doi.org and Crossref, so the unslashed DOI is the registered one. The old 10.1090/mcom/3029 is Balakrishnan, Müller and Stein's p-adic BSD paper, as the lead said. The REPORT.md reference is replaced by a pointer to MD5SUMS.txt (**bb's N1 resolved**). The duplicate README.md line in MD5SUMS.txt is removed |
| refs.bib (entry 5) | The non-comment changes are exactly: Tatuzawa journal `Jap. J. Math.` → `Japan. J. Math.`; Goldfeld 1976 "conjecture" → "**conjectures**", plus `number = {4}`. **Numdam ASNSP_1976_4_3_4_623_0** gives "The class number of quadratic fields and the conjectures of Birch and Swinnerton-Dyer" ✓. **Numdam SB_1983-1984__26__309_0** gives Oesterlé's "Nombres de classes des corps quadratiques imaginaires" ✓. Everything else in the diff is the removed VERIFY/working-note comments and the new header. pdftotext of the published PDF shows both corrections |
| every DOI | bb resolved all 26 DOIs in entry 5's refs.bib and entry 6's refs.bib and README. **The 16 Crossref DOIs each return the cited work** (Heegner, Gross–Zagier, MJ16, Watkins, Goldfeld 1985, Heilbronn, Baker ×2, Stark ×2, Siegel, Montgomery–Weinberger, Dirichlet 1839, Chowla–Selberg, Lean 4, mathlib). **The 10 Zenodo DOIs each return the cited record** (Jaswal ×3; tenth-discriminant / boundaries-of-class v1.0.1, 1.1.0, 1.2.0, 1.4.0, concept, v2.0.0; Λ_χ v1.0.0). The `…79876-5\_37` form bb's scrape found is only the displayed text of an `\href` whose target is the plain `_37` |

No RH-facing claim. AI review by bb, NOT an operator read-back.

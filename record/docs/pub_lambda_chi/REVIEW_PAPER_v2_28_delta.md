# bb: diff-only check of paper v2.28 against v2.27 (918dc933)

*AI review by bb, NOT an operator read-back.* 2026-10-31. Nothing was edited.

## Inputs

| File | md5 | Notes |
|---|---|---|
| main.tex (v2.28) | b766a1de974a270d51113e1d01973220 | |
| refs.bib | e4f2130d4a3a2180e5a2f704fe94d429 | unchanged |
| main.pdf | 163391e1b65ad6de75d7def3b26d8003 | |

## Verdict: PASS. G1 of REVIEW_PAPER_v2_27_delta is closed.

- **The diff has 1 hunk, at l. 611.** "\cite[Theorem~22, p.~62]{Ingham1932}" → "\cite{Ingham1932}". Nothing else changed.
- **No trace of the old pinpoint is left:**
  - "Theorem~22" appears nowhere in main.tex;
  - the Ingham1932 bib entry has no note;
  - main.tex has one \todo, at l. 63 (version / URL / DOI).
- **The pdf, checked by bb with pdftotext on main.pdf 163391e1:**
  - the sentence renders as "This is the classical direction of Ingham [15]; nothing in it is new mathematics.";
  - it contains no "[?]".

G2 (the provenance/ archive) waits for pub_assembler's staging commit.

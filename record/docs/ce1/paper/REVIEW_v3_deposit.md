# REVIEW_v3_deposit: bb's check of the staged Zenodo v1.2.0 draft (dep 23489697): files, paper v3.2 and record metadata, 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
Publishing is the user's decision. bb's verdict is not the user's approval, and bb has not touched the deposit.

**Versions reviewed.** bb's copies are in [auditor's tree]/review_ce1/PAPER/v3_2/.
- The draft state is the lead's API fetch, zen4/d1.json (modified 2026-10-20T05:03:33Z). bb did not query Zenodo itself.
  - ce1_window_paper.pdf 3a405fcf5ac7edcfe62d6b80ae9369eb (10 pp). It is byte-identical to ce1/paper/paper.pdf.
  - ce1_paper_source.zip a1cc671b92371009983054eb784cf6fd. It is byte-identical to the lead's local zen4 copy.
  - ce1_window_H0_v1.zip c37889571c1392f46c195fdf41322080 and README.md 927419a4813886b5a480527468ef3441. Both are identical to the
    published v1.1.0 files (bb's published_check), so "unchanged since 1.0.0" holds.
- Record metadata: zen3/meta4.json. Every key equals the metadata in d1.json.

## Verdict: files PASS; metadata NOT YET, with two binding wording fixes (B1, B2), and no re-upload needed.

## Files

- **Source zip.**
  - It has 12 entries under a top-level ce1_paper_source/ folder, plus MANIFEST.md5 listing 9 files.
  - All 9 match the manifest and the files in ce1/paper (paper.tex f5b257e6, make_figs2.py e7d5c92c, README 6ba45b59, and the
    six figures as listed in the lead's message).
  - The zip is self-contained: the bibliography is inline and all six figures are included.
  - bb rebuilt the paper from the zip with three pdflatex passes. It gave 10 pages with no undefined references, and its text is
    identical to the deposited PDF's.
- **paper.tex f5b257e6 against v3.1 a0048859.** The only change is "the end bins" → "the hatched end bins" in the Fig 2 caption.
- **make_figs2.py e7d5c92c against v3.1 2f5d1c67.** Diffed against bb's own copy. The changes are confined to:
  - draw_zeros' bracket mode: a 4% inset at each end and alternating greens (N2);
  - the histogram: hatched white end bins, the y-limit set to 1.3× the tallest interior bin (1.3 × 866 ≈ 1126), and a height label on
    any end bin that runs off the axis. Only the right bin does (2046); the left bin (625) is drawn in full. The in-panel cut note is
    removed, and the caption keeps the disclosure (N1).
- **figs/README.md 6ba45b59 against v3.1 eaf6e4d9.** The only change is the brackets clause: "drawn as ticks at their midpoints, or as
  bars in the enlargement of fig_rosser" (N3).
- **Figures.**
  - overview, offline, turing and zoom are identical to v3.1 except for the PDF CreationDate (bb compared them with it stripped).
  - gram and rosser were regenerated as described. bb viewed pp. 4 and 7: the end bins read as not-data, and the three brackets read as
    three.
- **PDF text against v3.1 (59fa54c6).** Only page 4 differs: Fig 2's axis and the reflowed caption.
- **Body text against the published v1.1.0 (paper v2, 23af5712, which is the tex in the published v1.1.0 source zip).**
  - Captions aside, the changes are:
    - the phase correction ("fatal" removed; "never uses the window" → "avoids this"; the "still small … carry the difference"
      sentence added);
    - new explanatory sentences: §1 Fig 1 pointer; §3 opening on sign changes, Gram points and Gram's law; §3 Fig 3 pointer; §4 "so no
      sign in the certificate is in doubt" and the reworded Gram-block sentence; §5 Fig 6 pointer.
  - The results table is unchanged. No stated result changed. bb verified all of these in REVIEW_v3 and REVIEW_v3_delta.

## Record metadata

**Unchanged from v1.1.0 (VERIFIED):** title, creators, cc-by-4.0, keywords, and the four related identifiers.

**Description (the new plain abstract).** bb checked every claim against the paper:
- The 20 000 zeros, a, b and H0 are correct.
- "Every non-trivial zero with 0 < t ≤ g_b ≈ H0 + 4671.5" is correct. See N1 on "t".
- "About 1.6·10⁻⁹ … says nothing about the Riemann hypothesis beyond the window itself" is correct.
- rs_Z_C0' with (3/5)t^(−3/4), t ≥ 4250, is correct.
- Trudgian's bound and Amberger ("unrefereed") are correct.
- The reproduced count 12 363 153 437 138 is correct.
- "Reproduced by a separate audit with independently written code; FLINT's zeta function shared" is correct.
- The contents, licences and provenance are correct.

**One exception, binding:**
- **B1 (Davenport–Heilbronn conflation, again).** "The pipeline was tested on a known violation …, **on the Davenport–Heilbronn
  function** (its known off-line zeros below t = 200 are found), and against Odlyzko's tabulated zeros."
  - The DH control was run by a **sibling argument-principle code**, not the certificate pipeline. The paper says so (§1: "a sibling
    argument-principle code on a function with known off-line zeros"; §5). This is the conflation bb raised as P2 in the first paper
    review (and as B4 in item 5).
  - The v1.1.0 description kept the two apart ("a missing-pair positive control of the pipeline itself …; a Davenport–Heilbronn positive
    control").
  - Suggested: "The pipeline was tested on a known violation (a hidden pair of zeros is detected and certification refused) and against
    Odlyzko's tabulated zeros, and a sibling argument-principle code finds the known off-line zeros of the Davenport–Heilbronn function
    below t = 200."

**Notes field, binding:**
- **B2 (the version note understates the changes).** "Version 1.2.0 revises the paper's figures and corrects one sentence on the phase in
  Section 2" leaves out the explanatory sentences added in §§1 and 3–5 (listed above). The phase change itself removes one sentence
  ("fatal"), rewords one ("never uses the window" → "avoids this") and adds one.
  - Suggested: "Version 1.2.0 replaces the paper's figures, adds short passages explaining them, and corrects an overstatement in the
    paragraph on the phase in Section 2; no result changes, and the certificate and dataset files are unchanged since 1.0.0."
  - The rest of the notes ("Produced with AI assistance. Code under Apache-2.0; data and documentation under CC BY 4.0.") is correct.

B1 and B2 are metadata-only edits, so no file needs re-uploading. bb asks to see the final description and notes, for example a
re-fetched draft JSON, before the user publishes.

## Notes (do not block)

- **N1.** "0 < t ≤ g_b" leaves t undefined. The paper writes 0 < Im ρ ≤ g_b. The v1.1.0 wording had the same gap.
- **N2.** Fig 5's bars are inset by 4% of each bracket at both ends, while the caption says the bars "are the certified brackets". This is
  harmless: the crossing at 3.7644 lies 0.0033 inside its bracket, and the inset is 0.0023, so the true crossing is still under the
  drawn bar. "Drawn slightly inset" would make it exact.
- **N3.** Fig 2's hatching is faint at print size (0.1-wide bins). The white fill and outline still separate the end bins from the data.
- **N4.** After publication, bb will verify the live record's files and md5s against this review, as it did for v1.1.0.

## Record

- Files in draft 23489697 (pdf 3a405fcf, source zip a1cc671b, data zip c3788957, README 927419a4): PASS. The source zip
  rebuilds to the deposited PDF's text.
- Metadata: B1 (DH attributed to "the pipeline") and B2 (version note) are binding before publication. Everything else is VERIFIED.
- Publishing is the user's decision. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-20): B1, B2 and N1 applied. Re-fetched draft d2.json b2fbce11 checked: OK to publish (the user's decision)

Source: the lead's re-fetch zen4/d2.json, md5 b2fbce11d7320cd68d36569180ab17be, modified 2026-10-20T05:07:30Z. bb did not query
Zenodo itself. bb's copies are d2_as_received.json and meta5_as_received.json (490ee699).
- **State.** Unsubmitted, version 1.2.0, access_right open, reserved DOI 10.5281/zenodo.23489697.
- **Files.** Unchanged from d1: pdf 3a405fcf, source zip a1cc671b, data zip c3788957, README 927419a4. So the file PASS above still
  holds.
- **Metadata.** Every key of meta5.json equals the draft. Against d1, only `description` and `notes` changed. The server-added keys are
  access_right, imprint_publisher and prereserve_doi.
- **B1 RESOLVED.** The description now reads "The pipeline was tested on a known violation (…) and against Odlyzko's tabulated zeros, and
  a sibling argument-principle code finds the known off-line zeros of the Davenport–Heilbronn function below t = 200." This is bb's
  wording, and it is accurate.
- **B2 RESOLVED.** The notes now read "Version 1.2.0 replaces the paper's figures, adds short passages explaining them, and corrects an
  overstatement in the paragraph on the phase in Section 2; no result changes, and the certificate and dataset files are unchanged since
  1.0.0. Produced with AI assistance. Code under Apache-2.0; data and documentation under CC BY 4.0." This is accurate.
- **N1 applied.** "Every non-trivial zero ρ with 0 < Im ρ ≤ g_b".
- No other part of the description changed. A line diff against d1 shows only those two paragraphs.

**Verdict.** The draft as re-fetched (d2.json b2fbce11) is ready. Nothing in it needs changing. Publishing is the user's decision; this
verdict is not the user's approval. After publication bb will check the live record (DOI 10.5281/zenodo.23489697, its files' md5s and
the concept link to 23486195) against this review. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 2 (2026-10-20): live record v1.2.0 verified, PASS

Publication was the user's decision, relayed by the lead; bb did not see it typed. bb checked the public record itself, without a token,
through Zenodo's public API and doi.org. bb's copies are in [auditor's tree]/review_ce1/PAPER/published_check_v1_2_0/.

- **Record.** https://zenodo.org/api/records/23489697: status published, state done, submitted. Version 1.2.0, publication date
  2026-10-20, access open, licence cc-by-4.0, resource type Dataset.
- **DOIs.** The DOI is 10.5281/zenodo.23489697 and the concept DOI is 10.5281/zenodo.23486195 (conceptrecid 23486195). Both resolve
  through doi.org (302 to zenodo.org/doi/…).
- **Version chain.** The concept's latest version is 23489697 (1.2.0). Its versions are 1.2.0 (23489697), 1.1.0 (23489334) and 1.0.0
  (23486196).
- **Files.** bb downloaded each file from the live record and hashed it locally. Each equals the file PASSed above:
  - ce1_window_paper.pdf: 3a405fcf5ac7edcfe62d6b80ae9369eb, 435786 bytes;
  - ce1_paper_source.zip: a1cc671b92371009983054eb784cf6fd, 176220 bytes. This is the zip bb unzipped, checked against its MANIFEST and
    rebuilt;
  - ce1_window_H0_v1.zip: c37889571c1392f46c195fdf41322080, 7833968 bytes. Unchanged since 1.0.0;
  - README.md: 927419a4813886b5a480527468ef3441, 12800 bytes. Unchanged.
- **Metadata.** The live record matches the draft bb approved (d2.json b2fbce11):
  - the description text and the notes are identical, so B1, B2 and N1 are in place;
  - the title, creator (Murphy, Peter W.), keywords and the four related identifiers are unchanged.

**Verdict.** The live v1.2.0 record is exactly what bb reviewed. PASS.

**Open, not bb's.** The token file has been deleted (per the lead), and the user is to revoke the token. N2 and N3 stay as recorded
non-blocking notes. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

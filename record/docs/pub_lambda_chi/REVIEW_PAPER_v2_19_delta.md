# bb: diff-only check of paper v2.19 against v2.18 (ccdf6154)

*AI review by bb, NOT an operator read-back.* 2026-10-31. Nothing was edited.

## Inputs

| File | md5 | Notes |
|---|---|---|
| main.tex (v2.19) | 5f6501560c69b48fb5aa1938c3c108ae | |
| main_v218_ccdf6154.tex | ccdf6154440280273d4965b70f49379c | |
| main.pdf | 9f7e3bab0dd717dced34eaf7a4968a35 | not read |

**Method.** A word-level diff, read in full: 2 hunks.

## Verdict: PASS

1. **§6 "Status of the checks" (l. 617).**
   - From "All three Comparator runs below" to the end of the paragraph, the text is REVIEW_CT_RERUNS §7 verbatim. This was
     checked programmatically: 2,143 characters, identical after whitespace normalisation.
   - The preceding sentences (hypothesis form, REVIEW_CTFREE_KERNELS, REVIEW_INGHAM, "The auditor did not run their code") are
     unchanged.
   - Removed: the old CT-main paragraph (c3709899), the P2/Ingham no-cap-drop caveats (e37fd726, d5d093d1) and both re-run
     placeholders.
2. **App. A.** The REVIEW_CT_RERUNS.md entry is correct.

**The stale-wording grep** (bb's own):
- There are no remaining hits for "without (a) capability drop", "queued", c3709899, e37fd726 or d5d093d1.
- The "sandbox" hits at l. 76, 485, 493, 495, 578–594 and 625 all concern the Λ_χ run and are correct as they stand.

## Status

- **TODOs:** 1 (version/DOI), 10 (Ingham's theorem number, unsourced), the author's §2 read, 15 (acknowledgements).
- **Release repo:** archive REVIEW_CT_RERUNS.md (ba18ea2f) byte-identical at `provenance/`, next to the Λ_χ reviews. It
  contains no local paths.

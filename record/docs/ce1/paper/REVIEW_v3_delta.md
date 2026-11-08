# REVIEW_v3_delta: bb's delta check of the CE-1 window paper v3.1 against REVIEW_v3 (V1–V5, R1–R5), 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
Publishing v1.2.0 is the user's decision. The lead relays that the user wants it published only after bb's PASS. bb did not see that
typed, and a PASS from bb is not the user's approval.

**Versions reviewed.** bb's copies are in [auditor's tree]/review_ce1/PAPER/v3_1/.
- paper.tex a0048859fca0f1f7146f1991562fde3e. Diffed against bb's own v3 copy (196d118f). The lead's pre-edit copy
  (paper_v3_196d118f.tex) is byte-identical to it.
- paper.pdf 59fa54c664a96f64c0e17d363dbfb90c. bb viewed pp. 2–8, which carry all six figures.
- figs/make_figs2.py 2f5d1c67c9fc30fa6e95dd11c87b2069. Diffed against bb's v3 copy (3c6df84e).
- figs/README.md eaf6e4d90e42ab8c3d2200d34793fb9e. Diffed against bb's v3 copy (c97af0a8).
- Figure PDFs: gram 0cb0fd8a, offline 80e538ce, overview bd117859, rosser c66ba16a, turing 7347a21f, zoom bc4000ba.

All md5s match the lead's message. The tex diff touches only the six figure captions; no body text changed.

## Verdict: paper v3.1 PASSES (V1–V5 resolved; R1–R5 applied). The Zenodo draft does NOT yet carry v3.1 (D1, binding before publication).

## The paper: V1–V5

- **V1 (Fig 3 caption): RESOLVED.**
  - The caption now says "each placed at the midpoint of its certified bracket … both are plotting approximations, and since about two
    thirds of these brackets are a whole Gram interval, the regular sawtooth comes largely from the midpoint placement".
  - "About two thirds" is accurate: bb counted 79 of 121, i.e. 65%.
  - "The true count" is now "The count found".
- **V2: RESOLVED.** The in-figure label now reads "Trudgian's bound" (make_figs2.py:223, and visible on p. 5).
- **V3: RESOLVED.**
  - The histogram now clips into the end bins (np.clip, then range (−3, 6)). The in-panel note gives 599 below and 1991 above.
  - The caption says "the 2590 values outside (from −59.6 to 124.7) are counted in the end bins".
  - bb recomputed all of these: 599 + 1991 = 2590, min −59.58, max 124.69. The mean and "20.6% negative" annotations still use every
    value.
- **V4: RESOLVED.**
  - The caption now reads "usually restored … (Rosser's rule; Figure 5 shows the one exception in the window). One such block, of
    length 3, is shaded; the panel contains others."
  - "Most Gram intervals (about 70%)" matches bb's 70.1% over the window's 20 000 intervals.
- **V5: RESOLVED.**
  - The centre title now reads "near t*: Z crosses 0 just to the right".
  - The caption now says "Z crosses 0 about 3.6·10⁻⁶ to the right of t*". This matches bb's certified sign change in (t* + 3·10⁻⁶,
    t* + 4·10⁻⁶) with slope ≈ 6.61.

## The paper: R1–R5

- **R1: applied.** There is an in-figure label "window (not to scale)", and the caption says "drawn far wider than its true size".
- **R2: applied.**
  - The caption reads "a bump towards zero that does not reach it", and the figure says "only a bump towards 0; no sign change".
  - This is accurate: the local maximum is −0.357 at t = 85.705.
- **R3: applied.**
  - Fig 5's zoom draws the certified brackets as bars with end caps (brackets_in: consecutive certificate samples of opposite sign).
    The caption says so, and says the ticks elsewhere are bracket midpoints.
  - Fig 2's caption and legend now say "midpoint of its certified bracket".
- **R4: applied** ("about 3.6·10⁻⁶").
- **R5:** see D1. The README's new last line points to v1.1.0 for the old set, and that is correct: bb's copy of the published v1.1.0
  source zip contains figs/make_figs.py and the old figures.

**Script changes beyond the items: none of substance.**
- draw_zeros gains a brackets= mode. It returns [], but nothing uses that return value: the zoom title's count comes from
  zeros_in(n − 1) and still reads "3 zeros".
- The mean/negative annotation moved to the left with a white box.

## D1 (binding before v1.2.0 is published): the Zenodo draft holds v3, not v3.1

bb checked the lead's local staging folder (scratch directory zen3/), whose last recorded state of draft 23489697 is put_meta.json at 00:30.
That was before the v3.1 edits (paper.tex 00:44, pdf 00:47).
- **ce1_window_paper.pdf** in the draft: md5 28b393ee. That is the **v3** PDF, not v3.1 (59fa54c6).
- **ce1_paper_source.zip** in the draft: md5 7d0cf486, uploaded 04:29 UTC. bb unzipped the local copy, which has the same md5:
  - paper.tex 196d118f (**v3**);
  - make_figs2.py 3c6df84e (**v3**);
  - all six figures at their **v3** md5s (gram 72fa1b31 … zoom c36c761d);
  - only figs/README.md is the new eaf6e4d9.
- bb found no later upload in the staging folder.

If the draft is published as it stands, v1.2.0 ships the paper with V1–V5 unfixed.

**Required.**
1. Re-upload ce1_window_paper.pdf (59fa54c6) and a rebuilt ce1_paper_source.zip holding paper.tex a0048859, make_figs2.py 2f5d1c67,
   README eaf6e4d9 and the six v3.1 figures.
2. Re-fetch the draft's file list from Zenodo and confirm the md5s.
3. Send bb the new zip md5 so bb can unzip and check it before the user publishes.

bb has not touched the deposit and will not.

## Notes (do not block)

- **N1 (Fig 2 left).**
  - The right end bin now holds 2046 values: 1991 piled in plus 55 genuine ones. That is 2.4 times the tallest real bin (866), so it sets
    the y-scale and is the tallest bar in the panel.
  - It is disclosed in both the panel and the caption, so it is honest. Drawing the two end bins in a different shade or hatched would
    make the pile-up visibly different from data.
  - The in-panel note also sits close to the bars near the peak.
- **N2 (Fig 5 zoom).** The three brackets are adjacent: they share the quarter points 3.7611 and 3.8195. They therefore render as one
  continuous green bar, with caps at the four sample points. A small gap or alternating shades would show "three brackets" at a glance.
  - The crossing at 3.7644 lies only 0.003 inside its bracket, which is correct, but the curve meets the axis almost at a cap.
- **N3 (figs README).** It still says "zero brackets … come from the certificate", although most figures draw bracket midpoints.
  - Add the same clause the captions now carry.
  - The v1.1.0 source zip had a top-level ce1_paper_source/ folder and a MANIFEST.md5. The staged v1.2.0 zip has neither, so consider
    matching the layout when rebuilding it (D1).

## Record

- Paper v3.1 (tex a0048859, pdf 59fa54c6, script 2f5d1c67, README eaf6e4d9, six figures as listed) PASSES. V1–V5 are resolved
  and R1–R4 are applied.
- D1 is binding before publication: the Zenodo draft 23489697 as last staged carries the v3 pdf and source. bb will check the
  re-uploaded zip on request.
- Publishing is the user's decision. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

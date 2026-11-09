# bb: diff-only check of paper v2.27 against v2.23 (main.tex 5d9c4cb4, refs.bib 0bb9ffa5)

*AI review by bb, NOT an operator read-back.* 2026-10-31. Nothing was edited, pushed or published.

## Inputs

| File | md5 | Notes |
|---|---|---|
| main.tex (v2.27) | 918dc933cd6dc1e52467ebd67117d412 | |
| refs.bib | e4f2130d4a3a2180e5a2f704fe94d429 | |
| main.pdf | 56e1f9b7f856e9058b3de3bfa50d9f19 | not read |
| main_v223_5d9c4cb4.tex | | pre-edit copy |
| refs_v223_0bb9ffa5.bib | | pre-edit copy |

**Method.** Word-level diffs, read in full: main.tex has 2 hunks, refs.bib has 11.

## Verdict: two findings (G1, G2) before release; the rest PASS

### G1. The Ingham pinpoint "\cite[Theorem~22, p.~62]{Ingham1932}" (l. 611) is probably the wrong theorem for this statement

**What the paper says.** The statement is: zero-free on Re s > a (½ ≤ a < 1) ⇒ ∀ε ∃C ∀x ≥ 2, |ψ(x) − x| ≤ C x^{a+ε}. The paper
calls it "the classical direction of Ingham [Theorem 22, p. 62]". The lead says the theorem and page were supplied by the author,
and that nobody on the team read the tract.

**What the secondary sources say** (bb has not read the tract either):
- **arXiv 2411.13791** quotes Ingham's tract as follows: "Ingham proved [13, Theorem 22]: if ζ has no zeros with β > 1 − η(|t|)
  (natural conditions on η), then Δ(x) ≪_ε exp(−(½ − ε) ω(x)), with ω(x) = min_{t≥1} {η(t) log x + log t}". Here Δ is the
  relative error (ψ(x) − x)/x. Pintz (1980) improved ½ to 1.
- **For a half-plane** take η ≡ 1 − a. Then ω(x) = (1 − a) log x, and Theorem 22 gives only
  |ψ(x) − x| ≪ x^{(1+a)/2 + ε}. That is weaker than the paper's x^{a+ε} for every a < 1.
- **The half-plane form**, ψ(x) = x + O(x^Θ log² x) when Θ is the supremum of the real parts of the zeros, is Ingham's
  Chapter IV result. Wikipedia's Riemann hypothesis article cites "Ingham 1932, p. 82" for the corresponding π(x) − li(x)
  statement. bb could not confirm the theorem number from a primary source.
- **So, as far as the secondary sources go,** Theorem 22 on p. 62 is the general zero-free-region theorem. It does not give the
  statement the paper attributes to it.

**Recommendation.** The author should check against the tract itself.
- **If Theorem 22 is as quoted above:** cite the Chapter IV theorem that states the half-plane form, with its number and
  page, after reading it. Or drop the pinpoint and cite "\cite{Ingham1932}" alone.
- **If the author has read Theorem 22 and it does state the half-plane form:** keep it, and tell the lead it was checked
  in the tract.
- **In either case,** the printed pinpoint should rest on someone having read it.

### G2. Appendix A and the bbrecords note say every record is archived in provenance/; at the public head, 13 of 17 are not

**What the paper says.** App. A (l. 664, unchanged since before v2.19, so bb missed it in earlier passes): "They are archived,
each with its md5, in the \path{provenance/} directory of the release repository". The bbrecords note (new in v2.26):
"Archived in \path{provenance/} of the release repository".

**What the public head (098d09b) holds.** provenance/ has only REVIEW_COMPARATOR_LAMBDA_CHI.md, its ADDENDUM1 and ADDENDUM2, and
REVIEW_CT_RERUNS.md. There is no md5 manifest for provenance/, so "each with its md5" is also not yet true.

**The 13 that are not archived.** bb pre-scanned them (read-only). Each exists in a single version on this machine. None
contains a /Users/ path, a session ID or URL, an email address or a token.

| Record | md5 |
|---|---|
| REVIEW_GEN_D1_D2a.md | 2095279e |
| REVIEW_D2b_BRIDGE.md | 643cde35 |
| REVIEW_D2c_STRIP.md | dd096c05 |
| REVIEW_D2bp_CHI4.md | 1167143a |
| NOTE_D2_GAUSS_SIGN.md | 4b690f59 |
| REPORT_OAI_PORT.md | 2010d4f8 |
| REVIEW_GAUSS_SIGN_AND_OAI.md | 60956a72 |
| REVIEW_GAUSS_BRIDGE_ADD1.md | cade7fd1 |
| REVIEW_P1P6_BUNDLE.md | c8f47e7d |
| REVIEW_CTQ.md | 8479d278 |
| REVIEW_INGHAM.md | 25fea5a6 |
| REVIEW_CTFREE_KERNELS.md | e677cb6b |
| COMPARATOR_RUN_SPEC.md | 3fc6b5d6 |

Notes on the scan:
- "Arda" appears in REVIEW_INGHAM and REVIEW_CTFREE_KERNELS as the name of Lean modules (the "Arda bricks"). The name is already
  public in the repo, in lean/gen/GenDefs.lean.
- REVIEW_CTQ says "cloud scratch directory" as prose, not as a path.
- These are md5-only previews. Before publication, someone should do a full read for anything the user would not want public.

The four already archived: 603fa0db, 29c20743, 77e170df, ba18ea2f.

**Two ways to fix it:**
- **(a) Archive the 13** in provenance/, with provenance/MD5SUMS.txt listing all 17. Ideally do this in the versioned release
  that adds paper/, so that the paper's sentence is true when the paper is published. Adding files to the public repo is the
  user's call.
- **(b) Reword App. A and the note** to what is true, for example: "Four of them (…) are archived in \path{provenance/} of the
  release repository; the others are the auditor's working records, available on request." This also needs the "each with its
  md5" clause dropped, or the md5s printed in App. A.

bb recommends (a).

## The rest: PASS

- **Gauss, §3.2 (l. 335).** "We have not checked these dates against the originals; for the history of the theorem see Berndt,
  Evans and Williams [BEW]". The "Ch. 1" pinpoint is dropped, rightly, since BEW was not read. The BEW note "Cited for the
  history of Gauss's sign theorem; not consulted directly" is consistent. Nothing here overclaims.
- **Gauss1811 note deleted.** The main-text caveat covers the dates. The remaining bib fields (journal, volume 1, 1811) came
  from bb's review and are standard, but have not been checked against the original. Optional: say so, or leave them.
- **deBruijn note deleted.** This is covered by l. 363: "…both of which attribute it to \cite[Theorem 13]{deBruijn1950}; we have
  not consulted de Bruijn's paper directly". The l. 76 and l. 95 statements of de Bruijn's theorem are the standard ones.
- **The FGMPS-only entries** (four of them, "Cited via [FGMPS]") are correct. MontgomeryVaughan, "(Theorems 9.13, 9.16 and 10.8
  there)", is consistent with the main text's "as cited in \cite[Lemma 2.9]{FGMPS2026}".
- **The Ingham bib note** ("Theorem number to be checked") is deleted. That depends on G1.
- **Not checked:** the compiled bibliography. The `\cite{FGMPS2026}` calls inside the bib notes need a second bibtex/LaTeX
  pass. Please confirm that no "[?]" appears in the pdf.

## Status

- **Main-text TODOs:** only l. 63 (version / URL / DOI). But G1 and G2 should be settled before the paper is released.

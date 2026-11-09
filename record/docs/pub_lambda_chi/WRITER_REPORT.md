# Writer report: the Λ_χ ≤ 9/32 paper (pub_writer, 2026-10-29)

AI-drafted (pub_writer), NOT reviewed yet. Nothing was published or sent anywhere.

## Files

- `[local path]`, md5 0be6c9c414c69c50e2d81be28ccb3334
- `[local path]`, md5 2d9c4704136862f91f6d72af5171b99d
- `[local path]`, md5 c520c0765449d48a6b71864123df5b47 (21 pages)

The PDF was compiled locally with pdflatex and bibtex (amsplain), run 3 times. There are no errors and no undefined
references. Three small overfull boxes remain (40pt, 12pt and 6pt). The intermediate files were deleted. Nothing else in
the repository was touched: the paper/ directory was empty when I started, and the repository had been created by
another agent.

## Outline

0. Abstract. It states the theorem and credits each source (de Bruijn; FGMPS Rem. 3.1/3.4; OpenAI; Gauss; Mathlib). The
   contribution is the end-to-end kernel proof. The OpenAI manuscript is unrefereed. This is not GRH. The companion
   section is mentioned.
1. Introduction.
   - 1.1 The constant for ζ: de Bruijn, Newman, Rodgers–Tao, KKL, Polymath15 0.22, Platt–Trudgian 0.2.
   - 1.2 The Dirichlet analogue: FGMPS's normalisation, Dobner's Λ_χ ≥ 0, de Bruijn's 1/2, FGMPS's 953/3200 for
     N ≤ 400. Remarks 3.1 and 3.4 are quoted verbatim.
   - 1.3 OpenAI's half-plane: the Lean statement is quoted verbatim from DirichletSevenEighths.lean at adc7f124.
   - 1.4 What this paper does: Theorem 1.1 (parts a and b), a credit table, the three reusable components, and what the
     paper does NOT do. On "does not do": for 136 of the 242 characters with N ≤ 400, FGMPS's unconditional bounds already
     beat 9/32, and χ₋₄ ≤ 0.26.
2. The statement.
   - The four definitions, verbatim from ChallengeDefs (= GenTheta / GenThetaFE).
   - The theorem, verbatim from BbOaiMeaning.lean, with a line-by-line reading guide.
   - Mathlib's completedLFunction against the classical Λ.
   - The relation to FGMPS's normalisation: H^L_t = 8·Hchi, done by hand.
   - The sInf-free remark.
3. The mathematics, self-contained.
   - Decay; the Mellin transform; the bridge; the theta functional equation.
   - Gauss's sign theorem, with the S1–S3 route.
   - A remark: the sign is needed only for evenness. bb's ε² = 1 alternative is noted as unformalized.
   - De Bruijn: the Kernel definition, Thm 3.x, the four-step proof (cosh^N, step lemma, Hadamard, Hurwitz), Fourier
     injectivity in place of Φ > 0 (Chowla), and the DecayKernel rescaling.
   - 7/8 ⇒ D = 3/4 (Prop + proof).
   - The χ₋₄ example, with bb's mpmath table.
   - What the proof does not use.
4. The formalization.
   - The layer table: island 7 files / 2,193 lines; Gen 13 / 2,788; Gauss 6 / 1,419; GaussBridge 36; 2 composition files.
   - The md5 prefixes.
   - The real_primitive_real_zeros and composition listings.
   - The two environments and the empty port diff.
   - The trust base (5 items).
   - How to read and check it.
5. Verification.
   - Axioms and the closure walk.
   - The five-checker table, the skipKernelTC control, and the vacuous-export guard history.
   - The tamper table (genuine vs proof-reach).
   - pp.all statement identity with and without OAI.
   - bb's numerics.
   - **5.6 The Comparator run is a PLACEHOLDER.** It holds the challenge md5s and the plan only, and no results.
6. Optional companion for ζ.
   - CT 31/32: the Lean repo at 09afbb4, with v1 of the report at 1 − 1/6000.
   - 225/512.
   - Ingham.ingham, verbatim.
   - The check status, with the pending items marked.
7. Limitations (7 items).
8. Use of AI: contrarian, bb, the lead, the writer. The author's-role paragraph carries a TODO.
- Acknowledgements; references; Appendix A, the list of bb's records.

## Every \todo in main.tex (16)

1. l.63: version, repository URL and DOI.
2. l.329: the 1805 date (from bb's NOTE_D2) and the bibliographic details of Gauss 1811 (from my memory).
3. l.354: de Bruijn 1950, Thm 13, NOT read directly. It is cited through Polymath15 Thm 3.2 and FGMPS Thm 2.6; the
   projecteuclid fetch returned nothing.
4. l.493: the reproduction commands and repo paths. These must come from pub_assembler's README.
5–7. ll.517, 518, 525: the citations and provenance of con-leche and con-ron, and whether they are independent of
   Lean's kernel or nanoda. Until this is settled, the text does NOT call them independent implementations.
8. l.586: the owner decides whether the companion section stays.
9. l.588: whether a revised Cureton–Thorner report states 31/32. v1 says 1 − 1/6000; 31/32 is the Lean repo at 09afbb4.
10. l.597: the theorem number in Ingham's tract.
11. l.603: the log md5 of the CT `main` Comparator run (relayed by the contrarian, not reproduced by bb).
12. l.603: the pending --paranoid Comparator runs for P2 and InghamCT.
13. l.629: **the author must confirm or correct the description of the author's role.**
14. l.633: the outside human read (recommended, not done).
15. l.639: personal acknowledgements.
16. l.647: the release path for bb's records (e.g. provenance/).

The bib notes also flag the Gauss1811 and Ingham1932 details as "to be checked".

## Judgement calls bb should check

- I said FGMPS "credit the existence of Λ_χ to Newman". Their abstract says "By the work of Newman [20]".
- I wrote "five kernel checkers" in the abstract. In §5.2 I say only nanoda is a known independent implementation, the
  two leancheckers are Lean's kernel, and con-* provenance is unknown.
- H^L_t = 8·Hchi for t ≠ 0 is stated as a by-hand unfolding, not a Lean theorem.
- The OpenAI env module count (13,708) is attributed to the χ₋₄ stage, which is where REPORT_OAI_PORT recorded it.
- The line counts (island 2,193, Gen 2,788) were computed by me with wc on bb's copies. The Gen and Gauss md5s match
  bb's records. The island-file md5s were not compared with bb's port copies.
- The AI-use paragraph uses no pronoun for the author ("the author decided ..."); the author can change that wording.

## Sources read

- **Binding:**
  - PUBLICATION_PLAN.md (md5 996c5d01, verified);
  - TAO_SURVEY_2026-10-29.md;
  - COMPARATOR_RUN_SPEC.md;
  - challenge/ (Challenge.lean 73c1bf94, ChallengeDefs 67e538bc, config d563faf7, TamperA d6ef5198, TamperB 31163137).
- **bb records** (contrarian/synthesis_1029/bb/):
  - REVIEW_GEN_D1_D2a, REVIEW_D2b_BRIDGE, REVIEW_D2c_STRIP, REVIEW_D2bp_CHI4;
  - REVIEW_GAUSS_SIGN_AND_OAI, REVIEW_GAUSS_BRIDGE_ADD1, REPORT_OAI_PORT;
  - REVIEW_P1P6_BUNDLE, REVIEW_INGHAM, REVIEW_CTFREE_KERNELS;
  - NOTE_D2_GAUSS_SIGN, REVIEW_P5_P3_SCOPE;
  - papers/2610.00200/ctq/REVIEW_CTQ.md (head).
- **Lean:**
  - GaussBridge.lean, BbOaiMeaning.lean, BbOaiMeaningCheck.lean/.out, meaning_progress.txt, gauss_oai/build.sh and
    progress.txt;
  - bb's gen/out copies of GenDefs (head), GenM1Parametric, GenM1Approx (head), GenHeatApprox (head and tail),
    GenFourier, GenScale, GenStrip, GenTheta (head and thetaDecayKernel), GenThetaFE (head and l.200–301), GenBridge
    (head and bridge), GaussSign (head and l.230–297), GaussQuad (head and gaussG_eq), GenChi4 (tail);
  - island DBNStep.lean (header);
  - OAI DirichletSevenEighths.lean (4870cf09) at adc7f124;
  - the OAI Sep 30 paper.tex (Theorem 1.1) and both preprint READMEs.
- **Papers:**
  - arXiv 2610.27343v1 via alphaXiv: abstract, §§1.2–1.4, Lemma 2.5, Thm 2.6, Thm 2.8, Lemma 2.9, (2.9)–(2.11),
    Remarks 3.1–3.4, §§7.5–7.7, Tables 1, 8, 10, Thm 8.1, AI disclosure, bibliography;
  - arXiv 1904.12438 (Polymath15) via alphaXiv: intro, Thm 3.2 citing de Bruijn Thm 13;
  - Cureton–Thorner hexagon:2610.00200 paper.txt (abstract) and papers/2610.00200/REVIEW.md.
- **Style:** [local path] (preamble, intro, verification, acknowledgements, appendix).

## v2 changes (pub_writer, 2026-10-29, after bb's REVIEW_PAPER_v1.md 633070a7)

- **New files:**
  - main.tex 65494109250339305579207e9c148057
  - refs.bib 1e80b90a447bcc22b5e744d4ded8c5ee
  - main.pdf c55b8e7057b4b58dc03d194bc9080278 (22 pages)
- **Pre-edit copies:** main_v1_0be6c9c4.tex and refs_v1_2d9c4704.bib, in paper/.
- **Build:** clean (pdflatex + bibtex, run 3 times). No errors and no undefined references. One 12pt overfull box remains
  (Limitations, Mathlib item).

| Corr. | Where in v2 | What changed |
|---|---|---|
| C1 | abstract; §1.4 "What this paper does not do"; §3.5 χ₋₄ end | bb's inserted text. The abstract adds 136/242 and "kernel-checked theorem for every conductor". The χ₋₄ example says 9/32 follows on paper from FGMPS Rem. 3.4 + OpenAI. |
| C2 | §2.2, after the reading guide | 43 constants (29 Mathlib / 13 Init / Hchi) for (a); 59 constants (37 / 20 / Hchi, parityK) for the conjunction. |
| C3 | §2.1 intro + listing | "excerpted verbatim … only namespace/open lines and the docstring of Hchi omitted". Restored the two `variable` lines (ChallengeDefs l.40, 42) and both `open scoped Classical in` lines. The second variable line `variable {χ} {c …} {k …}` is also kept, to stay verbatim. |
| C4 | §3.4, after the proof | Primitivity enters in three places. |
| C5 | §1.3; §4.3 trust item 2 | The 5 Oct preprint is the 11/12 companion (D = 5/6 per FGMPS Rem. 3.1). The manuscript sentence is split. "The manuscripts" became "Neither manuscript". |
| C6 | §5.3 tamper table row 1, + a sentence before "Sources" | proof-reach. The note says bb's records used "genuine" loosely. |
| C7 | Acknowledgements; refs `nanoda` | Chris Bailey. |
| C8 | Acknowledgements; refs `Comparator` (Böving, Lean FRO) | Also `lean4export`: authors Breitner, Morrison, Böving et al. |
| C9 | §1.4 after Thm 1.1; §4.3 trust item 4 | bb's text: outer shape + Fourier uniqueness. |
| C10 | abstract | Local, unsandboxed; three lineages named; Comparator pending. |
| C11 | §5.2 title, table, paragraph; §4.3 item 1 | con-leche/con-ron text from bb. "Three implementation lineages". A residual TODO asks for their authors and citation. |
| C12 | §4.2 | All 27 files byte-identical to the rc3-audited versions; the two port lines are relative to afd94c7. |
| C13 | §4.2 end; §4.3 item 3; §7 new item | The .lake/packages checkouts were not hashed (provenance/OAI_ENV.md). |
| C14 | §3.2 Remark | The FE with χ⁻¹ = χ sends s to 1 − s whatever ε is. |
| C15 | §6 Ingham | bb's text: 1/(s−1) is split off exactly, and the rest is holomorphic at s = 1. |
| C16 | §6 first paragraph; refs `CuretonThornerLean` | 284348a4 (5999/6000) → 201bc40 (13 Oct, 31/32) → 09afbb4 (Hecke corollary). The date was dropped from 09afbb4. |
| C17a | Thm 1.1(b); §3.1 first line | "entire function equal to Γℝ(s+k)L(s,χ) away from the poles". |
| C17b | Cor. 3.5 | "Let Y ≥ 0." |
| C17c | Remark 2.1 | upset is for abstract kernels; it transfers via the rescaling. |
| C17d | §4.1 first paragraph | The composition layer imports OAI Nonvanishing. |
| C17e | §3.3 step 1 | The (1+su²/N)^N remark is attributed to the island's design notes, "not formalized". The §3 preamble now says two remarks are unformalized. |
| C17f | §3.6 | "Apart from OpenAI's theorem, whose internals we do not describe, …" |
| C17g | §8 auditor bullet | Rebuilt the chain (OAI as built 10-07, Nonvanishing re-elaborated). Also wrote the Comparator challenge files. |
| C17h | §4.1 md5 paragraph | Island md5s (with module names), plus BbOaiRealPrim 4c569252 and BbOaiMeaning 23ea25e9. |
| C17i | §6 | "far weaker than Platt–Trudgian's 0.2 and Polymath15's 0.22". |
| §5 extra | §7 new item | "The audits were done by AI sessions …" |
| §6 note | refs `MurphyNewman` | Now cites the concept DOI 10.5281/zenodo.23287832. |

**Also fixed.** The cleveref labels for Remark, Corollary and Proposition printed as "Theorem", because the environments
share a counter. They now use explicit Remark[local path]. The 40pt overfull path in §1.3 was reflowed.

**TODOs resolved (v1 numbering):**

| # | Resolution |
|---|---|
| 2 | Gauss: the 1805 Olbers letter, presented 1808, printed 1811, Werke II 9–45. Cites Berndt–Evans–Williams Ch. 1 (new bib entry). The bib notes say "from the auditor's review; not checked against the original / not read". |
| 3 | De Bruijn: reworded, "we have not consulted de Bruijn's paper directly, and the formal proof does not depend on it". |
| 5–7 | Resolved by C11. A residual TODO remains for the con-* authors and citation. |
| 9 | Resolved by C16: no revised report seen; the 31/32 rests on the Lean repo. |
| 11 | The CT `main` Comparator log is c3709899, with its pre-build unsandboxed. bb's acceptance is REVIEW_CTQ Add. 1. |
| 16 | The records are archived in provenance/. |

**TODOs still open (9 markers):**
- 1, version/URL/DOI (l.63);
- 4, reproduction (l.499);
- the con-* authors (l.531);
- 8, owner keeps §6? (l.592);
- 10, Ingham theorem number (l.603);
- 12, the P2/Ingham --paranoid runs: interim only, nothing reported (l.609);
- 13, the author's role (l.637);
- 14, the outside human read (l.641);
- 15, personal acknowledgements (l.647).

The sandboxed Comparator section (§5.6) is still a PLACEHOLDER.

## v2.1 (TODO 12 wording, from the lead / bb)

- **Files:** main.tex d1f3a70f61f099252896d51276cc8ccf, main.pdf 622b41296c91f1af2e9de1d2631e54b6. The pre-edit copy is
  main_v2_65494109.tex.
- **Where:** §6, "Status of the checks", last sentences.
- **P2:** the relayed Comparator PASS (--paranoid, bwrap, 6/6 kernels incl. lean4lean, standard 3 axioms; log e37fd726)
  is now in. New TODO: the DBNDefs md5 and the tamper run, still pending.
- **Ingham:** marked interim, no result reported (the TODO is kept).
- **§5.6:** the main Λ_χ Comparator section is still a PLACEHOLDER.
- **Open TODO markers:** 10.

## v2.2 (TODO 12, bb's exact wording)

- **Files:** main.tex 324fbc4bf2076faf23e3601d4fed144f, main.pdf 456ecfba29dda9dad4ec9d13ca7b7c36. The pre-edit copy is
  main_v21_d1f3a70f.tex.
- **§6, "Status of the checks":** it now contains verbatim "P2: Comparator PASS (--paranoid, sandboxed, 6 kernels), relayed.
  Ingham: Comparator PASS (default mode, Lean kernel), relayed."
- **Ingham:** it is not described as paranoid or multi-kernel anywhere, and the interim/TODO marker for Ingham was removed.
- **P2:** the section adds log e37fd726 and DBNDefs acfa852d (matches). The only remaining TODO there is the P2 tamper
  re-run, in progress.
- **§5.6:** the main Λ_χ section is still a PLACEHOLDER.
- **Open TODO markers:** 8.

## v2.3 (TODO 12: P2 final, Ingham pending; 2026-10-30)

- **Files:** main.tex 1d6d2f6acce89f7e5c1c0b69cbc625ae, main.pdf 9ceed967e67a25325dcc33910aa40bf8. The pre-edit copy is main_v22_324fbc4b.tex.
- **§6, P2:** bb's final text, verbatim: PASS (--paranoid, sandboxed, 6 kernels), relayed (log e37fd726); the tamper
  224/512 was rejected (exit 1, log 73b1d4c4); DBNDefs acfa852d matches. The P2 tamper TODO was removed.
- **§6, Ingham:** bb's interim text, verbatim (logs f6182fd2 and ca04d097; the --paranoid run is in progress). It is followed by
  a visible bracketed placeholder for the --paranoid verdict and a TODO.
- **§5.6:** the main Λ_χ section is still a PLACEHOLDER.
- **Open TODO markers:** 8.

## v2.4 (TODO 12: Ingham final; 2026-10-30)

- **Files:** main.tex 274a881ee4ec9343804d5350b19f2c35, main.pdf cca910117f248fd8b8f073273ecfdc1d. The pre-edit copy is main_v23_1d6d2f6a.tex.
- **§6, Ingham:** the interim default-mode wording, the placeholder and the TODO were replaced with the lead's final text,
  verbatim: PASS (--paranoid, sandboxed, 6 kernels), relayed (log d5d093d1); tamper 15/16 rejected (log ca04d097); the result
  rests on CT `main` at 09afbb4.
- **§6, P2:** unchanged.
- **§5.6:** the main Λ_χ Comparator section is still a visible PLACEHOLDER.
- **Open TODO markers:** 7.

## v2.5 (HOLD: the sandbox defect; 2026-10-30)

- **Files:** main.tex f7f5d7392a56afc9fb09fbb920061df7, main.pdf 969ab2e4838ac4d91d034ec38f706efd. The pre-edit copy is
  main_v24_274a881e.tex.
- **§6, P2 and Ingham:** "sandboxed" was removed. Both use the lead's interim wording ("Comparator PASS (--paranoid,
  6 kernels), relayed; tamper rejected; run under bwrap without a capability drop, so the sandbox was not escape-proof; a
  re-run with capabilities dropped is pending"), with their log md5s kept.
  - Each has a visible bracketed placeholder for the re-run.
  - One sentence says the kernel verdicts stand and only the sandbox guarantee is affected.
  - A TODO: "finalise this paragraph after the auditor's ruling". The section is NOT final.
- **§6, the CT `main` run on 09afbb4** (also a contrarian bwrap run): it is still described as "in a bwrap sandbox". I added
  a TODO asking whether it had the same defect; I did not assert that it did.
- **§5.6 plan:** the Λ_χ run is now described as "bwrap with all capabilities dropped (--cap-drop ALL)", per the restarted
  queue. It is still a PLACEHOLDER with no results.
- **Open TODO markers:** 9.

## v2.6 (bb's ruling on the sandbox; 2026-10-30)

- **Files:** main.tex 2bd116527737407d582e1b80f56781a9, main.pdf 1acc04aff4d0bda31f8c7eb0ccda11bd. The pre-edit copy is
  main_v25_f7f5d739.tex.
- **§6, P2 and Ingham:** each keeps its verdict line and log md5s. Each now carries bb's caveat verbatim: "bwrap sandbox as
  uid 0 without capability drop, so not robust against an adversarial solution; solution sources md5-pinned before the run;
  kernel verdicts unaffected." Each also has the visible placeholder "[A re-run with --cap-drop ALL is pending the author's
  decision.]". The hold TODO is replaced by "the author decides whether the two runs are repeated".
- **§5.6, the Λ_χ placeholder:** a new paragraph, "Caveat that the result will carry", holds bb's text verbatim (uid 0,
  --cap-drop ALL, an ephemeral single-tenant container, Comparator's assumption met in spirit, not in letter). The results are
  still a placeholder.
- **PERMANENT:** these caveats must not be dropped in later edits.
- **Still open:** the TODO on whether the CT `main` 09afbb4 run had the same defect.
- **Open TODO markers:** 9.

## v2.7 (re-runs approved; CT run under review; 2026-10-30)

- **Files:** main.tex dd66cb42cc2bac0df5eeb26d832887d5, main.pdf de013effd4a4bf2e0fda32502ef8f83d. The pre-edit copy is main_v26_2bd11652.tex.
- **§6, both placeholders:** now "[A re-run with --cap-drop ALL is queued; result pending.]". bb's caveat text is unchanged
  (2 occurrences, verified).
- **§6, the author-decision TODO:** replaced by "record the results of the two --cap-drop ALL re-runs (approved by the
  author; queued after the Λ_χ run)".
- **§6, the CT main 09afbb4 run:** now "in a bwrap sandbox (configuration under review)". The same-defect TODO is kept,
  pending bb.
- **Open TODO markers:** 9.

## v2.8 (bb's delta review D1–D6, REVIEW_PAPER_v2_delta.md 645fcaa1; 2026-10-30)

- **Files:** main.tex 056f3fe12736dc9bd64c37995a126dab, refs.bib 8a137c2d650a6612eff1c2de85201a46, main.pdf abb3b893e6381d0704d4e88859bdb355. The pre-edit copies are main_v27_dd66cb42.tex and refs_v2_1e80b90a.bib.
  (The lead's last message called this note "v2.7"; v2.7 was already used, so it is v2.8.)

| Item | Where | What changed |
|---|---|---|
| D1 | §4.2 end; §4.3 trust item 3 | bb's text: Mathlib from its official build cache at d13f23b; PNT+/rellich-kondrachov cloned at their pins and patched. |
| D2 | §6, P2 and Ingham placeholders | Both now "[A re-run with --cap-drop ALL has been approved and is queued after the main run of §5.6.]". The re-run TODO is deleted. |
| D3 | §6, CT main run | "(configuration under review)" and its TODO are removed. The run now carries "used the same toolchain-provided sandbox … so the same caveat applies". One added sentence says no separate re-run is planned, because main's proof closure is inside the P2/Ingham exports (from bb's D3 reasoning). The clause was moved after the log sentence for grammar. |
| D4 | refs.bib lean4export | Morrison, S. → Morrison, K. |
| D5 | §5.6 caveat paragraph | bb's two sentences appended: the Mathlib cache, and the post-run fresh-rebuild olean comparison. |
| D6 | §3.5 χ₋₄ | bb's sentence verbatim. |

- **Permanent caveats:** bb's sandbox caveat is intact (2 occurrences). The §5.6 caveat paragraph is intact and extended by
  D5. §5.6 results are still a PLACEHOLDER.
- **Remaining TODO markers: 8.** They are 1 (l.63), 4 (l.501), the con-* authors (l.533), 8 (l.597), 10 (l.608), 13 (l.642),
  14 (l.646) and 15 (l.652). bb's text says "7 markers", but its own list, like the lead's, has these same 8 items.
- **Correction to my earlier notes:** the v2.5–v2.7 counts ("9 open") were off by one. grep counted 10 \todo markers there,
  and the macro definition is not one of them.

## v2.9 (D3 wording from the lead / bb, interim until the contrarian confirms; 2026-10-30)

- **Files:** main.tex f1bc507bb6d5481a2cc13963214b3821, main.pdf e4fadb1c0bfdbd34e72d631c33716e03. The pre-edit copy is main_v28_056f3fe1.tex. refs.bib is unchanged.
- **§6, the CT main run:** it now reads "bwrap as uid 0 without capability drop (same configuration as P2/Ingham)", followed by
  the P2/Ingham caveat text, plus the sentence "CT main's proof closure lies inside the P2 and Ingham solution exports, so
  the queued re-runs kernel-replay those proofs under the fixed sandbox".
- **What it replaces:** my v2.8 wording, including "No separate re-run of it is planned". bb's D3 replacement text did not
  contain the closure sentence, so the lead's version was used.
- **Caveat check:** the caveat text now appears 3 times (P2, Ingham, CT main).
- **Open TODO markers:** 8, unchanged.

## v2.10 (author decisions of 2026-10-30, plus bb's final CT text)

- **Files:** main.tex 59d7fee3b650aa0309c0c949b4b061d1, main.pdf dc65a71d2ab9834ecdeefabb2580a0d9. The pre-edit copy is
  main_v29_f1bc507b.tex. refs.bib is unchanged (8a137c2d).
- **Numbering:** the lead asked for a "v2.7" note; v2.7 to v2.9 were already used, so this is v2.10. D1–D6 were applied
  in v2.8.

| Item | Where | What changed |
|---|---|---|
| CT main run (D3, confirmed) | §6 | bb's text, verbatim. It replaces the v2.9 interim wording, including the copied caveat and the proof-closure sentence. The REVIEW_CTQ Add. 1 citation is kept at the end of bb's paragraph. |
| TODO 8 | §6 head | Removed. §6 stays; the "independent … may be omitted" sentence is kept. |
| TODO 13 | §8 | Removed; the paragraph is confirmed by the author. |
| TODO 14 | §8 end | bb's sentence: "read by the author before publication; no outside reader has checked them". It is followed by \todo{author: confirm the §2 read is done}. The read is NOT claimed as done. |
| TODO 4 | §4.4 | Drafted from the release README, challenge/MD5SUMS.txt and the scripts. Two routes: (1) the auditor's plain-lean build, which is the route behind every result in §5; (2) Lake via verify_md5.sh and materialize.sh. The paper states that the Lake route and CI had not been run. No build times or disk figures are given. |
| con-* authors | §5.2 | Searched read-only (toolchain src/, binary strings; nothing executed). Found only that Lake's `comparator --paranoid` invokes both (Lake/CLI/Check.lean), and that neither the sources nor the binaries name authors. That fact was added; the TODO is kept. |
| TODO 10 | §6 | Ingham's tract is not available here, so the theorem number could not be verified. The TODO is kept. |

- **Remaining TODO markers: 5.**
  - 1, version/URL/DOI (l.63; author, at release);
  - the con-* authors (l.538);
  - 10, Ingham's theorem number (l.613);
  - the §2 read confirmation (l.651; author);
  - 15, personal acknowledgements (l.657; author).
- **Permanent caveats:** bb's sandbox caveat is intact in the P2 and Ingham paragraphs, and the §5.6 caveat paragraph is
  intact. §5.6 is still a PLACEHOLDER.
- **Possible inconsistency, for the assembler:** provenance/OAI_ENV.md still says the sandboxed run "rebuilds" OpenAI's
  environment. bb's D1 says Mathlib comes from the official cache. The paper follows D1.

## v2.10 check (lead's cautions of 2026-10-30): no edit needed

- **CT main run:** the paragraph has been bb's D3 text since v2.10, and it contains no "md5-pinned" clause. The 2 remaining
  occurrences of "solution sources md5-pinned before the run" are in the P2 and Ingham caveats, which are bb's ruling
  text, and they stay.
- **Ingham:** the paper has \cite{Ingham1932} with no theorem number or chapter, and the TODO is kept.
- **The con-* authors:** no name is given, and the TODO is kept. The only added fact is sourced from the toolchain's own
  Lake/CLI/Check.lean, read in this task.
- **Files unchanged:** main.tex 59d7fee3b650aa0309c0c949b4b061d1, main.pdf dc65a71d2ab9834ecdeefabb2580a0d9.
- **Status:** holding for bb's delta check.

## v2.11 (bb's delta E1–E4, REVIEW_PAPER_v2_10_delta.md beac01b7; 2026-10-30)

- **Files:** main.tex ba76e6349191b1a33a1f6e65ff124a96, main.pdf f6f023f6ff9506c2ae27ba350d6ea3aa. The pre-edit copy is main_v210_59d7fee3.tex. refs.bib is unchanged (8a137c2d).
- **E1, §4.4 route 1:** the manifest guard was added (lean/lake-manifest.json, md5 8c3ec864), verbatim.
- **E2, §4.4 route 1, last sentence:** now "This mirrors how the Lean results of §5 were obtained; the auditor used
  OpenAI's tree as built in the 7 October replay rather than a fresh clone."
- **E3, §4.4 route 2:** the autoImplicit parenthesis was added, verbatim. bb asks that the assembler be told before the CI
  run.
- **E4, §8:** the §2-read sentence is now future tense, "are to be read by the author before publication", with the TODO
  "confirm the §2 read is done, then change this to the past tense".
- **bb's minor note** ("read and approved the final text" in the author-role paragraph holds only at publication): no change.
  That text is the author's confirmed wording.
- **TODO markers (5, unchanged set):**
  - 1 (l.63);
  - the con-* authors;
  - 10, Ingham;
  - the §2 read;
  - 15, acknowledgements.
- **Permanent caveats:** intact. §5.6 is still a PLACEHOLDER.

## v2.12 (E3 correction from the assembler, release commit e676c49; 2026-10-30)

- **Files:** main.tex 0b58259694e8c33381b39319b6a9cac1, main.pdf 6ec905cae1ce04f68428b593ec2e9783. The pre-edit copy is main_v211_ba76e634.tex. refs.bib is unchanged.
- **§4.4, route 2:** the E3 parenthetical was replaced, verbatim, with the lead's text. OpenAI's package sets autoImplicit
  off; the stanza sets it back on for each of the five chain libraries; the override is untested; a mismatch could only
  fail loudly, as an unknown identifier. I confirmed read-only that lean/lakefile-stanza.lean sets autoImplicit.
- **TODO markers:** 5, unchanged.

## v2.13 (Λ_χ Comparator VERIFIED PASS; bb's REVIEW_COMPARATOR_LAMBDA_CHI.md 603fa0db; 2026-10-30)

- **Files:** main.tex 6ff31211c96ea52a6cb4c0e74631ea1d, main.pdf 20add0994c56a8b1f7373900eff5b4cb. The pre-edit copy is
  main_v212_0b582596.tex. refs.bib is unchanged.

| Where | Change |
|---|---|
| §5.6 | The PLACEHOLDER box and the "Results" placeholder are removed. "Results" is bb's §8 text verbatim, plus \cite[REVIEW_COMPARATOR_LAMBDA_CHI §§2–5]. "What is planned" → "What was run"; "has written" → "wrote". The run sentence is past tense ("once with Comparator's default kernels and once with the paranoid kernel set"; I avoided claiming the CLI flag --paranoid, since bb's record names config_paranoid.json). The caveat paragraph is now past tense, "Caveat that the result carries", with its content unchanged. |
| Abstract | "a sandboxed Comparator run is pending" → "and a sandboxed Comparator run against an independently written challenge accepts it". |
| §4.2 | "re-creates" → "re-created". Added: the solution export is byte-identical to the auditor's local one, which closes the unhashed-tree gap for the main theorem's closure (bb §4). |
| §4.3, trust item 3 | Mathlib's definitions are "as compiled in Mathlib's official build cache at d13f23b, from which the sandboxed run took them; the local tree gives a byte-identical export". |
| §4.3, trust item 5 | The local replays were unsandboxed. The Comparator run was uid 0 with all capabilities dropped, and its logs were relayed, not inspected. |
| §4.4, route 1 (E1 nit) | Names scripts/check_manifest.sh lean/lake-manifest.json. Read-only: the script takes a manifest path and compares it with manifest_md5 in lean/OAI_PIN. |
| §7, limitation 2 | The Comparator run "closes this gap only in part": uid 0 with all capabilities dropped, Mathlib from the cache, lean4lean N/A, logs relayed; the export was reproduced byte for byte, but not the verdicts. |
| §7, unhashed-dependencies item | Added: for the main closure, the gap is closed by the byte-identical export. |
| §8, auditor bullet | "will verify that run's logs" → "verified the relayed results … reproducing its solution export independently". |
| Appendix A | Added REVIEW_COMPARATOR_LAMBDA_CHI.md; the spec is now "the specification of the sandboxed run". |
| §6 | Unchanged. The 2 re-run placeholders ("approved and queued") and bb's caveats (2×) are intact. |

- **Grep after editing:** no "pending", "placeholder", "to be completed" or "will verify" wording remains about the Λ_χ run.
- **Remaining TODO markers (5):**
  - 1 (l.63);
  - the con-* authors (l.538);
  - 10, Ingham (l.611);
  - the §2 read (l.649);
  - 15 (l.655).
- **Visible §6 placeholders:** the 2 re-run placeholders remain.

## v2.14 (bb's delta F1–F4, REVIEW_PAPER_v2_13_delta.md 0ff36cea; 2026-10-30)

- **Files:** main.tex 0549fd6624ac7edb2cddb2dece005a9d, main.pdf 913b84ad3da70238e28b230803d53b4b. The pre-edit copy is main_v213_6ff31211.tex. refs.bib is unchanged.
- **F1, abstract:** "independently written challenge" → "separately written challenge", plus bb's optional parenthetical
  (another agent session; the export was reproduced byte for byte). A grep found no other place where "independent" describes
  the challenge. §5.6 already said "separately written".
- **F2, §5.6:** bb's parenthetical reconciling 6888b248/124,635 with 5ca44ad5/124,639, verbatim.
- **F3, §4.4 route 1:** now \path{<release>/scripts/check_manifest.sh}~\path{<clone>/lean/lake-manifest.json}. It is split into two
  \path{} because one \path swallowed the space.
- **F4, §7, dependency limitation:** "relative to Mathlib's official build cache at d13f23b" inserted.
- **TODO markers:** 5, unchanged. The §6 re-run placeholders and the caveats are unchanged.

## v2.15 (the con-* provenance, bb's NOTE_CONSTAR_PROVENANCE.md 28c0783c; 2026-10-30)

- **Files:** main.tex a7faf53db7b721b9a8448d79ce2dc982, refs.bib 0bb9ffa5b08e7cd08f7507748f606b40, main.pdf
  182f444cb155d7eba5542b105fbb8caf.
- **Pre-edit copies:** main_v214_0549fd66.tex and refs_v214_8a137c2d.bib.
- **§5.2:** the con-* TODO and the now-outdated clause "neither the toolchain's sources nor the binaries name their authors,
  and we have not seen their own sources" are replaced by bb's proposed text, verbatim (conleche, conron, deMoura2026 cites).
  The sentences about the bundled help text, the Lake/CLI/Check.lean fact and the three lineages are kept.
- **refs.bib:** bb's three entries, verbatim.
- **§8 (AI use, after "No proof … on the word of an AI session"):** one neutral, sourced sentence: "According to their
  READMEs, two of the checkers used in §5, con-leche and con-ron, were themselves written by Claude under human supervision
  (Joachim Breitner, Lean FRO)".
- **TODO 10 (Ingham):** kept. bb found no source giving the number either.
- **Remaining TODO markers (4):**
  - 1 (l.63);
  - 10 (l.611);
  - the §2 read (l.649);
  - 15 (l.655).

  The two §6 re-run placeholders also remain.

## v2.16 (bb's G1, REVIEW_PAPER_v2_15_delta.md f260af1a; 2026-10-30)

- **Files:** main.tex b04ebb53c08c8f8f6d831583d5f1a7af, main.pdf 5042138a1bbc3e961339d07a4b089a68. The pre-edit copy is main_v215_a7faf53d.tex. refs.bib is unchanged (0bb9ffa5).
- **§8, G1:** bb's sentence, verbatim. con-leche, including its consistency proof, was written by Claude; con-ron by "an AI
  system the README does not name". This fixes my overstatement that both were "written by Claude".
- **§8, optional clause:** bb's text, verbatim: "the five acceptances … also include Lean's own kernel and nanoda, which do
  not share their code".
- **TODO markers:** 4, unchanged (1, 10, the §2 read, 15). The two §6 re-run placeholders remain.

## v2.17 (Λ_χ Comparator now INSPECTED; bb's ADDENDUM1 29c20743; 2026-10-30)

- **Files:** main.tex 4ff4c1e31148ff03f12cd9d6f002fa34, main.pdf fa3f407fbf197663055b83495182ca93. The pre-edit copy is
  main_v216_b04ebb53.tex. refs.bib is unchanged.
- **Addendum §5 texts applied verbatim:**
  - l.495, trust item 5: read all of its logs, did not repeat its kernel runs;
  - l.588: "read the run's logs in full and verified them";
  - l.594, §5.6 Results: "The auditor read all of the run's logs (\cite[…Addendum 1])…", plus the inserted paragraph on
    compiling inside the sandbox (144a7c6b), the wipe and fresh cache, and the replay-only unsandboxed step;
  - l.625, limitation 2: made by another agent session; logs read; export reproduced; kernel runs not repeated.
- **Citations:**
  - l.588 cite → "REVIEW_COMPARATOR_LAMBDA_CHI and its Addendum 1";
  - the end-of-§5.6 cite → "§§2–5 and Addendum 1";
  - Appendix A lists ADDENDUM1 beside the review.
- **Addendum §4 ("independently" → "separately written"):** no occurrence remained. The paper never cites REVIEW_COMPARATOR
  §7, and F1 had already fixed the abstract.
- **Remaining "relayed" / "did not see" wording after the edit:**
  - l.617 (2×): P2 and Ingham "relayed". These are other runs and were deliberately left unchanged.
  - **l.643, §8 auditor bullet:** "verified the relayed results of that run, reproducing its solution export
    independently". This is about the Λ_χ run and NOT in bb's §5 list, so it was left unchanged pending the lead or bb.
    Suggested: "read that run's logs in full and verified them, reproducing its solution export independently".
- **TODO markers:** 4, unchanged. The §6 re-run placeholders remain.
- **v2.17b:** the l.643 §8 auditor bullet now reads "…and read that run's seven logs in full, matched their md5s, and
  reproduced its solution export byte for byte", per the lead. It avoids "verified", since the kernel runs were not
  repeated.
  - Files: main.tex ee78320f5d2e133b3f43ef41733077b0, main.pdf bf14536922e02a6e72f43372d00c6bc3. The pre-edit copy is main_v217_4ff4c1e3.tex.
  - No "relayed" wording about the Λ_χ run remains; P2/Ingham at l.617 are unchanged.
  - 4 TODO markers.

## v2.18 (bb's ADDENDUM2 77e170df C1 + optional O1 from REVIEW_PAPER_v2_17b_delta 267f6916; 2026-10-30)

- **Files:** main.tex ccdf6154440280273d4965b70f49379c, main.pdf 8500428ca60c5485416fb19807c97b7d. The pre-edit copy is
  main_v217b_ee78320f.tex. refs.bib is unchanged.
- **§5.6 Results:** the span from "so the environment … exactly the one replayed in §5." through "(… kernel primitives.)" is
  replaced by bb's ADDENDUM2 text, verbatim, plus \cite[REVIEW_COMPARATOR_LAMBDA_CHI, Addendum 2] at its end.
- **O1:** "(these preparatory steps are from the runner's record; the logs are consistent with them)" appended to "…it
  compiled nothing".
- **Citations:** the end-of-§5.6 cite is now "§§2–5 and Addenda 1–2"; Appendix A lists ADDENDUM2 ("two precision
  corrections").
- **Grep:** no "exactly the one" (except an unrelated "exactly as reliable", l.624), "same environment", "replayed in" or
  "bit-for-bit" wording remains.
- **Other byte-identical claims,** all about 5ca44ad5 against the local tree and so consistent with C1: l.485 §4.2,
  l.493 trust item 3, l.625 limitation 2, l.630 the dependency limitation, l.643 §8, and the abstract.
- **TODO markers:** 4, unchanged.

## v2.19 (cap-drop re-runs final; bb's REVIEW_CT_RERUNS.md ba18ea2f; 2026-10-31)

- **Files:** main.tex 5f6501560c69b48fb5aa1938c3c108ae, main.pdf 9f7e3bab0dd717dced34eaf7a4968a35. The pre-edit copy is
  main_v218_ccdf6154.tex. refs.bib is unchanged.
- **§6, "Status of the checks":** everything from "A Comparator run of \lean{main} at \lean{09afbb4} …" to the end of the
  paragraph is replaced by bb's §7 text, verbatim. This removes:
  - the old CT-main paragraph, including "Our results do not rely on this run:";
  - the old P2/Ingham no-cap-drop caveats;
  - both "[A re-run … queued …]" placeholders.

  The preceding sentence "The auditor did not run their code." is kept, since it is still true.
- **Appendix A:** "REVIEW_CT_RERUNS.md: the capability-dropped Comparator re-runs of P2, Ingham and CT main".
- **Stale-wording grep** for "without (a) capability drop", "cap-drop", "queued", "pending", "relayed", "did not see",
  "not escape", "not robust" and "uid 0":

| Line | Hit | Status |
|---|---|---|
| 495 | trust item 5, Λ_χ run "uid 0 with all capabilities dropped" | correct, about the Λ_χ run; unchanged |
| 591 | §5.6 caveat, "--cap-drop ALL"; "the queued runs share one build directory" | about the Λ_χ queue; correct; unchanged |
| 594 | §5.6 Results, "uid 0, all capabilities dropped"; "queued runs share one build directory" | Λ_χ; correct; unchanged |
| 611 | "depending" (false match for "pending") | n/a |
| 617 | the new §6 text: "relayed configuration …", "did not see the logs", "uid 0 with all capabilities dropped" | bb's new text; intended |
| 625 | limitation 2, Λ_χ "uid 0 with all capabilities dropped" | correct; unchanged |

- **Stale wording:** none remains for P2, Ingham or CT (no "without capability drop", "not robust", or "re-run queued"). The
  abstract makes no sandbox claim about the companion results.
- **Remaining TODO markers (4):**
  - 1 (l.63);
  - 10, Ingham's theorem number (l.611);
  - the §2 read (l.649);
  - 15 (l.655).

  No §6 placeholders remain.

## v2.20 (the author confirmed the §2 read; 2026-10-31)

- **Files:** main.tex b58ce1b9f49c2cc6d44ed0dc16f94122, main.pdf b433adb18015ab2141198e2b6087bc59. The pre-edit copy is
  main_v219_5f650156.tex. refs.bib is unchanged.
- **§8 end:** "The definitions and the statement (§2) were read by the author before publication; no outside reader has
  checked them." The TODO is removed.
- **Author-role paragraph:** unchanged, as instructed. Two phrases now read ahead of the facts:
  - (a) "read and approved the final text". The confirmed read is §2 of v2.19, not the final text, so this is true only once
    the author approves the version that is released.
  - (b) "approved … the publication of this result". The publication gates (GitHub, Zenodo, Hexagon) are still the author's
    word at each step.

  Both are fine if the final release follows the author's approval of the final text.
- **Remaining TODO markers (3):** 1 (l.63), 10 (l.611), 15 (l.655).

## v2.21 (no personal acknowledgements; 2026-10-31)

- **Files:** main.tex ab6f72a1e3f52ec0cd20b5927ff629ac, main.pdf fbd6103bc08a04484281d77b9aa5effe. The pre-edit copy is
  main_v220_b58ce1b9.tex. refs.bib is unchanged.
- **Acknowledgements:** TODO 15 is removed. The section holds only the credits paragraph, which is kept unchanged: FGMPS, de
  Bruijn, OpenAI, Gauss, Mathlib, nanoda (Bailey), lean4export/Comparator (Lean FRO, Böving), and Cureton–Thorner.
  - con-leche/con-ron are not named there. They are credited, with citations, in §5.2 and §8. Adding them is optional.
- **Remaining TODO markers (2):** 1 (l.63, version/URL/DOI) and 10 (l.611, Ingham's theorem number).

## v2.22 (con-* in the credits; 2026-10-31)

- **Files:** main.tex 269649b50c2567fc5d97752ebae76c5b, main.pdf 402019907c6bb99b7520293dec1781e5. The pre-edit copy is main_v221_ab6f72a1.tex. refs.bib is unchanged.
- **Acknowledgements:** one sentence was added after the lean4export/Comparator credit: "The checker con-leche
  \cite{conleche} was written by Claude, and its Rust port con-ron \cite{conron} by an AI system its README does not name,
  both under the supervision of Joachim Breitner at the Lean FRO." Nothing else changed.
- **TODO markers:** 2 (1 and 10). Ingham is held for the author.

## v2.23 (repository URL; 2026-10-31)

- **Files:** main.tex 5d9c4cb4120b5b5e3d015633cfd4e1c6, main.pdf aef492c84ea97c4ca10beea053cbfe26. The pre-edit copy is main_v222_269649b5.tex. refs.bib is unchanged.
- **Title block:** a new line "Repository \url{https://github.com/DrMurphyIsIn/real-dirichlet-dbn-lean}".
- **TODO 1:** now "version and DOI once the release exists". The "Draft of 29 October 2026" line is left as it is.
- **TODO markers:** 2 (1 and 10).

## v2.24 (Ingham reference; 2026-10-31)

- **Files:** main.tex a41d19cecd27a7b878aec08fcfea7d01, refs.bib b416c6ef2bee2bb7cfbd8518ba652d72, main.pdf 236b71f4e2cfc6e58415827181cc8ebc.
- **Pre-edit copies:** main_v223_5d9c4cb4.tex and refs_v223_0bb9ffa5.bib.
- **§6:** "\cite{Ingham1932} \todo{theorem number…}" → "\cite[Theorem~22, p.~62]{Ingham1932}". TODO 10 is removed.
- **Provenance:** the theorem and page number (Theorem 22, p. 62) were SUPPLIED BY THE AUTHOR (Dr. Murphy, 2026-10-31).
  They were NOT read in the source by the team; neither pub_writer nor bb has seen Ingham's tract.
- **refs.bib, Ingham1932:** the stale note "Theorem number to be checked" now reads "Theorem 22, p. 62, as supplied by the
  author", so that the bib does not contradict the text.
- **TODO markers:** 1 (l.63, version/DOI).

## v2.25 (remove the printed Ingham note; 2026-10-31)

- **Files:** main.tex a41d19cecd27a7b878aec08fcfea7d01 (unchanged), refs.bib 7d061ce4d44be776a109ba64e71ce66c, main.pdf
  5aa14a449e59ed0366beca4427499c25.
- **Pre-edit copy:** refs_v224_b416c6ef.bib.
- **Change:** the note line is deleted from Ingham1932. The PDF bibliography no longer prints "supplied by the author" (grep
  count 0). The location stays in the in-text \cite[Theorem~22, p.~62], and the provenance stays recorded under v2.24 above.
- **Other bib notes that print internal wording.** These are proposals only, NOT applied:

| Entry | Current note | Proposal |
|---|---|---|
| deBruijn1950 | "Cited via FGMPS and P15; the original was not read for this draft" | delete. §3.3 already says "we have not consulted de Bruijn's paper directly". |
| Stopple2014, AndradeChangMiller2014, NewmanWu2020 | "Cited via FGMPS" | delete. §1.2 already says "we have not read these papers and cite them only through FGMPS". |
| Platt2016 | "Cited via FGMPS" | delete. It is cited only as FGMPS's input. |
| MontgomeryVaughan2006 | "Cited via FGMPS (Theorems 9.13, 9.16 and 10.8 there)" | delete. §3.2 gives the theorems "as cited in FGMPS Lemma 2.9". |
| Gauss1811 | "Presented 1808. Reprinted in \emph{Werke} II, 9--45. Details from the auditor's review; not checked against the original" | → "Presented 1808. Reprinted in \emph{Werke} II, 9--45." The provenance clause moves here. Or delete the note entirely if nobody verifies the Werke reference. |
| BEW1998 | "Cited on the auditor's recommendation; not read for this draft" | delete. |
| bbrecords | "Labelled ``AI review, NOT an operator read-back''. To be archived with the release" | → "Labelled ``AI review, NOT an operator read-back''. Archived in \path{provenance/} of the release repository." This matches Appendix A, which now says the records ARE archived there. |

- **Reader-facing, keep as is:** RodgersTao2020/Polymath2019 (arXiv ids), FGMPS2026/deMoura2026 (dates), OAI7over8/OAIqrh
  (date + URL), OAIlean, CuretonThorner2026/CuretonThornerLean (versions, commits), Murphy932/MurphyNewman (DOIs),
  Mathlib2020 (revisions), lean4export, Comparator, and conleche/conron ("(README)" attribution).
- **TODO markers:** 1 (version/DOI).

## v2.26 (the lead's rulings on bib notes; 2026-10-31)

- **Files:** main.tex 2507ede4b7911cacf71f662136006d4e, refs.bib e4f2130d4a3a2180e5a2f704fe94d429, main.pdf
  a399e136690390651ec70d130f691799.
- **Pre-edit copies:** main_v225_a41d19ce.tex and refs_v225_7d061ce4.bib.

| Entry / place | Change |
|---|---|
| Stopple2014, AndradeChangMiller2014, NewmanWu2020, Platt2016 | note → "Cited via \cite{FGMPS2026}." (renders "Cited via [13].") |
| MontgomeryVaughan2006 | note → "Cited via \cite{FGMPS2026} (Theorems 9.13, 9.16 and 10.8 there)." FGMPS cites [19, Thms 9.13, 9.16] in Lemma 2.9 and [19, Thm 10.8] in Thm 2.8, all read in the paper by me. |
| deBruijn1950 | note deleted. §3.3 still says "we have not consulted de Bruijn's paper directly, and the formal proof does not depend on it" (checked: 1 hit). |
| Gauss1811 | the whole note is deleted (Werke reprint and dates). |
| BEW1998 | note → "Cited for the history of Gauss's sign theorem; not consulted directly." |
| bbrecords | note → "… Archived in \path{provenance/} of the release repository". |
| main.tex §3.2, the Gauss sentence | It keeps the 1805/1808/1811 dates, now followed by: "These dates are as reported in the secondary literature, and we have not checked them against the originals; for the history see Berndt, Evans and Williams \cite[Ch.~1]{BEW1998}." |

- **Deliberate deviation from the lead's example wording.** I did NOT write "(dates as given by BEW)", because nobody on the
  team has read BEW. The dates come from bb's recollection, which named BEW as the place to check. Attributing them to BEW
  would claim something unverified.
- **BibTeX:** "missing pages in Gauss1811" is a harmless warning, as before.
- **TODO markers:** 1 (version/DOI).

## v2.27 (Gauss sentence tightened; 2026-10-31)

- **Files:** main.tex 918dc933cd6dc1e52467ebd67117d412, main.pdf 56e1f9b7f856e9058b3de3bfa50d9f19. The pre-edit copy is main_v226_2507ede4.tex. refs.bib is unchanged (e4f2130d).
- **§3.2:** the sentence now reads "We have not checked these dates against the originals; for the history of the theorem
  see Berndt, Evans and Williams \cite{BEW1998}." It drops "as reported in the secondary literature" and the unverified
  "Ch.~1" (no "Ch.~1" remains anywhere in main.tex).
- **TODO markers:** 1 (version/DOI).

## v2.28 (Ingham citation reverted to the plain tract; author-approved 2026-10-31)

- **Files:** main.tex b766a1de974a270d51113e1d01973220, main.pdf eb97559a919a33e37d188ee550dade1e. The pre-edit copy is main_v227_918dc933.tex. refs.bib is unchanged (e4f2130d4a3a2180e5a2f704fe94d429).
- **§6:** "\cite[Theorem~22, p.~62]{Ingham1932}" → "\cite{Ingham1932}". No TODO was added back; the plain citation of the
  tract is the final form. No "Theorem 22" remains in main.tex.
- **WITHDRAWN:** the author-supplied "Theorem 22, p. 62" (v2.24) is withdrawn. It came from a search-engine summary. The
  MathOverflow question it drew on (452930) says Theorem 22 is Ingham's CURVED zero-free-region theorem
  (Re s > 1 − η(|Im s|), bounding π(x) − Li(x)), not the half-plane statement ψ(x) = x + O(x^{a+ε}) the paper cites. That
  source also gives no page number. The v2.24 entry above is superseded.
- **Ingham1932 bib entry:** confirmed to have no note field (removed in v2.25).
- **TODO markers:** 1 (version/DOI).
- **v2.28 add-on (the [?] check):** rebuilt with pdflatex → bibtex → pdflatex → pdflatex, the same sequence every version
  has used.
  - `pdftotext main.pdf - | grep -n '\[?\]'` finds nothing (grep rc 1), and main.log has 0 undefined citations. The
    \cite{FGMPS2026} inside the bib notes resolves.
  - main.tex is unchanged (b766a1de). main.pdf is now 163391e1b65ad6de75d7def3b26d8003; only the rebuild timestamp
    differs from eb97559a.
  - Appendix A's "archived … each with its md5" sentence is untouched, pending the author.

## v2.29 (version and DOI filled; 2026-10-31)

- **Files:** main.tex 0883bf38ed540674185aef06319a6fbc, main.pdf 6f82abde2485ea5841d5d48e8cb2b0a7 (25 pages). The pre-edit
  copy is main_v228_b766a1de.tex. refs.bib is unchanged (e4f2130d).
- **Title block:** "Version 1.0.0, 31 October 2026" / "DOI 10.5281/zenodo.23840082" (\href to
  https://doi.org/10.5281/zenodo.23840082) / the repository URL / the licence line.
- **TODO 1 removed:** 0 \todo remain.
- **The \todo macro:**
  - \todo was a local \newcommand (no todonotes package). I removed it and its comment, which referred to the internal
    WRITER_REPORT.md.
  - So any stray \todo would now be a compile error. The -halt-on-error first pass ran with rc 0.
  - No "TODO" or "[?]" is in the PDF text (grep rc 1), and main.log has 0 "undefined".
- **Build:** pdflatex → bibtex → pdflatex → pdflatex.
- **Flags for the lead (not changed):**
  - (a) §4.4, route 2, l.504: "…had not been run when this draft was written." The paper is now "Version 1.0.0". If the Lake
    route or the CI has since run, update this; if not, maybe "…had not been run at the time of this version".
  - (b) refs.bib line 3 is a source-only comment ("… marked "via FGMPS" or "via P15". See WRITER_REPORT.md."). It does not
    print, but it is stale and names an internal file. Suggest deleting the header comment before release.
  - (c) Appendix A's archive sentence is untouched, pending the author.

## v2.30 (wording at l.504; source-comment scan; 2026-10-31)

- **Files:** main.tex 934397b97d7d1132d2ec7e89e6fd4bee, refs.bib df96b9f0ac6b5d9bb89883cdd759cc21, main.pdf
  86408894020985d2e3f5b7c966f1d095.
- **Pre-edit copies:** main_v229_0883bf38.tex and refs_v229_e4f2130d.bib.
- **(a), l.504:** "had not been run when this draft was written" → "had not been run at the time of this version". This is
  the only visible change.
- **(b):** the 3-line header comment at the top of refs.bib is deleted, with its blank line. The file now starts at
  @article{deBruijn1950.
- **(c), comment scan.** Every unescaped `%` in both files:

| File | Lines | Comment | Action |
|---|---|---|---|
| main.tex | 83/85, 173/175, 279/281, 433/435, 508/510, 596/598, 619/621, 635/637, 651/653 | `%====…====` rule lines around the 9 section headings (Introduction, Statement, Mathematics, Formalization, Verification, Companion, Limitations, Use of AI, Acknowledgements) | KEEP: structural markers |
| refs.bib | 1–3 (v2.29) | "refs.bib for …"; "Every entry below was read … by the drafting agent …"; "… marked via FGMPS or via P15. See WRITER_REPORT.md." | DELETED: internal working note |

  The earlier internal comment in main.tex ("Unresolved points … WRITER_REPORT.md lists every one") was already removed
  in v2.29.
- **Extra grep of both files** (comments and text) for /Users/, the internal tree, the auditor's tree, WRITER_REPORT, FIXME, TODO and
  ledger: no hits.
  - "bb" and "lead" occur only in the visible text of §8 (the AI-use statement) and in the bbrecords bib entry. That is
    deliberate attribution, not comments.
- **Build:** -halt-on-error first pass rc 0 → bibtex → pdflatex ×2. 0 undefined; no "[?]" or "TODO" in the PDF.

## v2.31 (bb's pre-release P1 + R4, REVIEW_PRERELEASE_v1.0.0.md; 2026-10-31)

- **Files:** main.tex fceeffe195e3cd8ff3dc776a94fde774, main.pdf a4c6265a87552f94ae51696625c7be05 (25 pages). The pre-edit
  copy is main_v230_934397b9.tex. refs.bib is unchanged (df96b9f0).
- **P1, §4.4 route 2:** the verify_md5.sh sentence is replaced with bb's text, verbatim. It now names lean/, logs/,
  provenance/ and the auditor's two challenge manifests.
- **R4:** a second \hypersetup sets pdftitle to the \title text, as plain text (with an en dash in "de Bruijn–Newman"), and
  pdfauthor = Peter W. Murphy. pdfinfo confirms both the Title and the Author.
- **Build and checks:** -halt-on-error rc 0, then bibtex, then pdflatex ×2. 0 undefined; no "[?]" and no "TODO" in the PDF.

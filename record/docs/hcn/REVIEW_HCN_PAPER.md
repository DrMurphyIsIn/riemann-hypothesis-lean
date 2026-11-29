# REVIEW_HCN_PAPER: the HCN paper draft, rev 4 (paper.tex 7269919e)

AI review by bb, NOT an operator read-back. Written 2026-10-22, 16:10 EDT. conjecture1_proved = False. This is not RH work.
bb wrote nothing in the internal tree. The draft was read from frozen copies in [auditor's tree]/review_cn1/hcn_paper/src/:

| file | md5 |
|---|---|
| paper.tex | `7269919e1142e62934cc1c1b7b4a526c` |
| refs.bib | `4a82e4780aef830b7e95f7e440bf1889` |
| paper.pdf (24 pp) | `0751d029e3be0075290f21416c6203cb` |

The lead's request named rev 3 (0638ef47 / 82e92cd7). The lead then confirmed rev 4, which these copies are.

**Verdict: NOT YET READY. Seven required fixes, each a sentence or two; none touches the Lean or the theorem.**

**What already holds:**
- **The statements.** Both displayed theorems equal the challenge (e0166de7) character for character, apart from docstrings,
  with the 27- and 18-sets in the challenge's order. The Assembly, Main and OpenAI listings match their sources.
- **The numbers.** 98 of the 103 sourced numerical claims match the record. The other 5 are R4, R6 and the lows L1 (twice)
  and L2. Every lower bound is rounded down.
- **The Lean names.** All 137 project `\lean{}` names resolve.
- **The record items.** The closure, controls and replay figures and the trust points (L1, T1, A6/T2, T3, T6) are as the
  record has them.
- **The PENDING slots** are the five allowed ones.

The defects are in framing, attribution and two descriptions of the record.

**Method.**
- Six read-only lanes (bb workflow [workflow run]): numbers, mathematics, verification and trust, credits and citations,
  comparison, and hygiene. Four adversarial verifiers covered the first four medium findings, and all four held.
- bb checked the remaining blocking and medium findings itself at source:
  - the closure, from bb's own replay listing;
  - Kimura's abstract page;
  - Stark 1975's Crossref record, by a read-only query;
  - bb's own mpmath output;
  - the checked lakefile.
- Lane evidence is in [auditor's tree]/review_cn1/hcn_paper/{numbers,math,trust,credits,compare,hygiene,verify_*}/.

## Required before publication

**R1. "The proof uses no modular functions" is false over the closure** (paper.tex:134; hygiene HYG-1, trust B1). The paper
itself says every such claim "is phrased over the closure" (line 136). bb counted in its own replay closure
([auditor's tree]/review_cn1/hcn_replay/audit/closure.tsv):
- **Mathlib's modular forms:** 109 constants from Mathlib.NumberTheory.ModularForms.* (JacobiTheta.TwoVariable 69,
  JacobiTheta.Bounds 35, EisensteinSeries.Summable 5), plus `ModularGroup.S`/`T` and SL₂(ℤ) generators.
- **OpenAI's Eisenstein machinery:** 4,569 constants in 90 modules with "Eisenstein" in the name, 4,527 of them in OpenAI's
  7/8 development. Among them are `OAI.CubicEisenstein.hyperbolicEisenstein`, a non-holomorphic Eisenstein series on
  hyperbolic space, and its automorphy lemmas `hyperbolicEisenstein_automorphy` and
  `hyperbolicEisenstein_rational_automorphy`.
- **What is absent:** no j-invariant, singular modulus or Heegner-point construction. The only "Heegner" names are CN-1's own
  list `nonHeegner190`.

Suggested text:

> The proof does not use Heegner's method (no j-invariant or singular moduli occur in the closure), linear forms in
> logarithms, or the Gross–Zagier formula.

Then extend the next sentence: "… the Jacobi theta function and its modular transformation, and, through OpenAI's proof of
the 7/8 theorem, non-holomorphic Eisenstein series with their automorphy."

**R2. Kimura's input is misattributed** (paper.tex:101; credits CR-1, hygiene HYG-2, numbers L3). The paper puts Kimura's
work "after OpenAI's announcement of a zero-free half-plane for Dirichlet L-functions \cite{OAImath,OAIqrh}". Kimura's
abstract (saved page cn1/refs/kimura_arxiv_2610.21511_abs_2026-10-22T0428Z.html, md5 a55272471, read by bb) says he
makes explicit "a recent argument, released by OpenAI and not refereed, that excludes Landau-Siegel zeros". That is OpenAI's
Siegel-zero preprint, not the 7/8 theorem. Suggested text:

> In October 2026 Kimura determined unconditionally all imaginary quadratic fields of class number at most 2000
> \cite{Kimura2026}, making explicit OpenAI's argument excluding Landau–Siegel zeros \cite{OAIsiegel}.

Copy the `OAIsiegel` entry from the determinant paper's refs.bib. Keep the rest of the sentence about the Lean steps.

**R3. "Solved in 1971 by Baker and by Stark" overstates the 1971 papers** (paper.tex:97, also :705 and :721; credits CR-2).
bb read the Crossref record of Stark 1975, which the paper itself cites (doi:10.1090/S0025-5718-1975-0369313-X). Its abstract
says: "In a previous paper the author has effectively shown how to find all d with h(d) = 2. In this paper, it is proved that,
if h(d) = 2, then |d| ⩽ 427." So the 1971 papers made the problem effective, and the list of eighteen was completed later.
zbMATH's review of Watkins 2004 (quoted by the credits lane) speaks of "old methods due to H. Stark and
Montgomery–Weinberger used for solving the cases N=1 and 2 in the 1970's". Suggested text for line 97:

> Baker and Stark showed in 1971, by transcendence methods in the line of Baker's linear forms in logarithms, that the class
> number two problem is effectively solvable \cite{Baker1971,Stark1971}; the list of eighteen fields was completed by
> Montgomery and Weinberger \cite{MontgomeryWeinberger1974} and by Stark \cite{Stark1975}.

Adjust lines 705 and 721 to say "classical \cite{Baker1971,Stark1971,MontgomeryWeinberger1974,Stark1975}" or similar.

**R4. The two y = 0 worst cases are presented as two computations of one quantity** (paper.tex:410; math MATH-1, numbers M1;
both adversarially verified). The paper says the Gamma enclosure "alone moves the worst case … to about −6.4·10⁻⁵ by one
independent computation and about −6.7·10⁻⁵ by another". They are two different cases, as bb's own mpmath run shows
(hcn_final/n/mp_check_out.txt, 3abfa749):

| case | F(4778) |
|---|---|
| G = 2.1755 with exact zetas | −6.437·10⁻⁵ |
| G = 2.1755 plus ζ(7/4) ≥ 1.96232 and ζ(3/4) ≥ −3.44129 (N's threshold_N.py lines 31-35) | −6.697·10⁻⁵ |
| the full chain of rational brackets | −1.30·10⁻³ |

The confusion starts in the record: N/DONE:33-34 and the HCN/Numerics/Threshold.lean docstring (line 25) credit −6.7·10⁻⁵ to
the Gamma enclosure alone. The author's DONE item 2 then recorded it as "two computations". Suggested text:

> The proved enclosure 2.1753 ≤ Γ(3/8)/Γ(7/8) ≤ 2.1755 alone, with every other constant exact, moves the worst case at
> d = 4778 below zero, to about −6.4·10⁻⁵. With the first paper's zeta enclosures as well (ζ(7/4) ≥ 1.96232,
> ζ(3/4) ≥ −3.44129) it is about −6.7·10⁻⁵, and with the full chain of rational brackets about −1.3·10⁻³.

The docstring is comment-only and can be corrected at publication.

**R5. "Sharp remainder bound" overclaims** (paper.tex:86 abstract, :128, :283 the proposition title, :290; math MATH-2,
verified). B(a, D) inherits the first paper's kernel bound with its halved exponent: the true kernel decays like
e^{−2√(AB)}. Only the double-sum split is sharper. The paper itself says (line 711) that 4777 "comes from the first paper's
kernel bound with its halved exponent". REVIEW_HCN (line 157) records that a full-exponent bound would bring the threshold
to 4177. "Sharp" is the record's internal label for the majorant split.
- Use "an explicit remainder bound" at lines 86 and 128.
- Title the proposition "the remainder bound" at line 283.
- Write "the new bound" at line 290, adding one sentence that the kernel bound halves the true exponent and only the split is
  sharper.

**R6. "The independent review re-ran these controls"** (paper.tex:489; numbers M2, verified; hygiene HYG-3, credits CR-3). The
paragraph names five certificate controls, including the false claim at d = 8. bb's REVIEW_HCN_F re-ran the honest d = 23
certificate, its ramified-23 and n = 6 corruptions, the forced d = 15 claim and the forced m = 431 bridge. It did not re-run
d = 8. Suggested text: "The independent review re-ran all of these controls except the one at d = 8, and saw each behave as
required."

**R7. §7.8 says the published files differ "in comments only … and nothing else"** (paper.tex:685; trust M1, hygiene HYG-4).
That cannot be true of the build configuration. The checked lakefile.lean, itself a Lean file, has
`packagesDir := "[local replay tools]/.lake/packages"` and `require OAI from "[local replay tools]"`, and
lake-manifest.json records OAI as a path package. Line 687 itself requires a public configuration that builds openai/math from
source. The trust lane also reports that, as currently staged, the published CN1 copies and the control set differ from the
checked tree.

Write it as the determinant paper's VERIFICATION.md does:
- "Comments and docstrings of the Lean source files change, and nothing else in them."
- "The build configuration is replaced by a public one (openai/math from git at adc7f124, with its patches applied by the
  first project's script)."
- Say which controls and vendored files are published.

Keep the claim of a byte-identical export tied to `\pending{published-files equivalence}`, and make the heading neutral or
conditional.

## Low (any time before publication; from the lanes, with their suggested fixes in the lane outputs)

- **Mathematics.**
  - MATH-4: "(2/3)√d is the Minkowski bound" is loose (line 506).
  - MATH-5: the k = 0 term in the proof of thm:cs is missing its prefactor (line 271).
  - MATH-6: "the denominator only grows" is in the wrong direction (line 297).
  - MATH-7 and compare-9: "a remainder of about 10⁻¹⁷" is the first paper's remainder BOUND (line 290).
  - MATH-8 and I1: the e^{−3π/4} source omits the π bound (line 396).
  - MATH-11: the sign convention for "discriminant" is mixed.
  - MATH-12: the first paper's inputs are listed incompletely (line 432).
  - L1: "near/about 4346" should be 4345 under the paper's own convention (lines 410, 711).
  - MATH-9 and compare-8: the 4164 → 4777 gap is attributed differently at lines 114 and 699.
- **Statements and numbers.**
  - L2: "the vendored files begin with import Mathlib" holds for 11 of 41 files (line 136).
  - L4: "five independent class-number computations" counts one code twice (line 171).
  - I3: "explicit ideal witnesses" for the eighteen; 11 of the 18 certificates have none (line 86).
- **The comparison table and its prose.**
  - compare-1: the closure row mixes walk conventions, and the HCN closure contains CN-1's.
  - compare-2: "q < 2^15" uses a letter the paper uses for primes.
  - compare-3: the finite-range row mixes units.
  - compare-4: the determinant "deep input" cell paraphrases its source.
  - compare-5, compare-6, L8: say what the published hcn/ copies of CN1 will be, and which tree "the files verified for the
    first paper" means.
  - compare-7: the reason for not using the determinant route is loosely worded.
  - compare-11, L4: openai/math is called "a local checkout … at adc7f124". The checked tree uses an unversioned path copy
    (T3).
  - compare-12, L3: the replay's SiegelsLemma flag cannot be understood from the word list as given.
- **Credits.**
  - CR-4: the 4164 reproduction was the review's computation, reconstructing LemmaLab's bound because their code was
    unavailable.
  - CR-5, HYG-16, compare-10: Nielsen's comment attributes the Lean proof to Codex. The first paper kept this; this draft
    drops it.
  - CR-6, I4: LemmaLab's d ≥ 5 hypothesis is dropped.
  - CR-7: F(D) is the plan's form, not LemmaLab's.
  - CR-9: the credited commenters' own AI-use statements are not recorded, unlike in the determinant paper.
  - CR-11: michaelmross has no comment id.
- **Verification text.**
  - Trust L1: the duplicate-import hazard is stated unconditionally; Lean merges only declarations that subsume each other.
  - Trust L2: the list of modules declaring the target names omits the three tampered challenges.
  - Trust L5: openai/math's .oleans are its local copy's own build products, not the shared package directory's.
  - Trust L7: "every check in this section was made on one frozen tree" is too broad for §7.
  - CR-8, HYG-8: the abstract and the disclosure say the review "rebuilt the project" and "replayed the run of record". Say
    that it re-ran Comparator and the closure audit with its own build of the project's modules and its own nanoda, and ran
    five controls of its own; the dependencies were not rebuilt.
  - HYG-7: the duplicate-declaration hazard was found in the determinant review, not here (line 699).
- **Hygiene.**
  - HYG-5: "the bounds that are actually proved" can read as a jab at LemmaLab (line 115).
  - HYG-6: internal process nouns ("the plan", "a report", "an earlier rehearsal") are never defined.
  - HYG-9: draft-only text outside the five slots ("October 2026 (draft)", "at the time of writing").
  - HYG-10: refs.bib comments name "the lead".
  - HYG-11: a grammar slip in the fresh-build paragraph.
  - HYG-12: "in its repository" is stale now that hcn/ is the third entry.
  - HYG-13: the controls' publication status is not stated.
  - HYG-14: the title leaves "Lean 4" alone on the third line.
  - The internal-string scan of the tex, the PDF text and refs.bib found no the internal tree path, session id, reviewer handle or
    track code in the text.

**For the staging review (info, HYG-15).** The verified Lean tree carries many internal strings in comments: track names,
REVIEW ids and internal paths. The staged public copy must scrub them comment-only, as for the determinant route. The
staged lakefile's docstring calls it "the Heegner-free proof", and per R1 that phrasing should be checked against the
closure, as in the first paper.

## Evidence (md5 -q)

| file (under [auditor's tree]/review_cn1/hcn_paper/) | md5 |
|---|---|
| numbers/numbers_table.tsv (103 claims sourced) | `55424a278513018b58a44bcfdc58e9ab` |
| numbers/numerics_check.out | `19a108f3bff76bcc407b464a3d68c68e` |
| numbers/certs_check.out | `3361dd8ac60dcf428bdc6190e8d67949` |
| numbers/classno.out | `4f709514c69d67d57a38fc446ce74885` |
| numbers/check_names.out | `94a007afdda61cd62f050dfc15b71b6e` |
| math/recompute_math_out.txt | `6a16d904ffaf0c48c2c1e1fd30e67690` |
| math/threshold_decomp_out.txt | `0e221781519ecb12120baeb17f21cc3d` |
| math/finite_counts_out.txt | `ca153ad3fcf8323c63548f2546a7f84f` |
| verify_M1/recompute.out | `69ffa6eab914ce002df05811f976dbca` |
| verify_MATH-1/recompute_out.txt | `9375c761a4d40e921b583a811c746b0f` |
| hygiene/scan_tex.txt | `606b92c1be64fb7648be4aeb37a37efd` |
| hygiene/scan_pdf.txt | `794ce17b7b34e4ef6fed308ee483f1d9` |
| hygiene/scan_bib.txt | `593b08cba39ffc33cac4ad59de5d6e57` |

bb's own checks used:
- [auditor's tree]/review_cn1/hcn_replay/audit/closure.tsv (d143e029) for R1;
- cn1/refs/kimura_arxiv_2610.21511_abs_2026-10-22T0428Z.html (a5527247) for R2;
- Crossref's record of 10.1090/S0025-5718-1975-0369313-X for R3;
- [auditor's tree]/review_cn1/hcn_final/n/mp_check_out.txt (3abfa749) for R4.

---

## Add.1 (2026-10-22, 16:35): delta to rev 5 (paper.tex 7212f23a)

AI review by bb, NOT an operator read-back.

**Scope.** The rev-5 files, frozen in [auditor's tree]/review_cn1/hcn_paper/rev5/:

| file | md5 |
|---|---|
| paper.tex | `7212f23a202e14d8c4c123cafe51484f` |
| refs.bib | `e0a9a077f2eac9a568a010da638f74fb` |
| paper.pdf (25 pp) | `18d2681922eb29e3e649690437489ec6` |
| DONE | `32e5380602d8125e9d023ba7fa0178ae` |

The diff from rev 4 is 56 hunks in paper.tex and 2 in refs.bib. bb checked R1-R7 in the rev-5 text itself. Two read-only lanes
(bb workflow [workflow run]) covered the rest:
- **coverage:** all 91 rev-4 items;
- **fresh:** every changed hunk sourced, plus whole-document checks.

Neither lane found a blocking or medium finding, so nothing needed adversarial verification.

**Verdict: PASS for rev 5 as the draft to stage.** R1-R6 are applied as suggested. R7 is applied as far as it can be: the rule is
stated, the build-configuration change is described, and the export claim is tied to its PENDING slot; the lists of
published controls and vendored files wait for the hcn/ staging, as the lead says.

Two low items are worth fixing now (A1, A2): each is one sentence, and one corrects the mathematics.

**What bb checked itself:**
- `\pending` appears exactly at the five allowed slots, and the PDF shows five PENDING markers. There is no other
  placeholder.
- paper.log has 0 undefined references, 0 overfull boxes and no Rerun request. The PDF has 25 pages.
- R1-R7 read as suggested (l.134, l.101, l.97/705/721, l.410, l.86/128/283/290, l.489, l.685).
- The new OAIsiegel bib entry is byte-identical to the determinant paper's (fresh lane).

**Worth fixing now (low):**
- **A1 (l.128).** "and an independent re-run of the checks (\cref{sec:verification})". This is the replay overclaim again,
  newly introduced. The paper's own l.648 says the review "did not re-run the twelve checks". Write: "and an independent
  re-run of Comparator and the closure audit, with five controls of its own (\cref{sec:replay})".
- **A2 (l.191).** "A zero-free half-plane bounds every class sum, which is what h <= 2 needs." By the paper's own argument
  (l.118-122), the half-plane gives L(7/8, chi) >= 0, so the SUM of the class sums, zeta_K(7/8), is <= 0. Each class sum is
  bounded BELOW by the Chowla-Selberg formula with a_C <= (2/3) sqrt d. Write: "With a zero-free half-plane, the sum of the
  class sums at s = 7/8 is non-positive for every field, while the Chowla-Selberg formula bounds each class sum from below;
  that is what h <= 2 needs."

**Other lows (any time; fixes in the lane outputs):**
- **F-L5 (l.114).** The 4177 K-Bessel figure is framed as the plan's computation. It is the review's (REVIEW_HCN.md:152, 157),
  which also reconstructed LemmaLab's 4164, since their code was unavailable.
- **F-L4 (l.644).** The SiegelsLemma flag comes from the replay's longer word list (watkins, siegel). Its module-scan scope
  is not the cause.
- **F-L6 (l.574).** The §7.1 scope sentence still covers two review findings quoted in §7.3 (the nine-step path and the 80
  classNumber-named constants), which were made outside the chain.
- **F-L1 (l.136).** "eleven of the vendored files": it is 11 of the 41 CN1 modules, or 15 of the 45 vendored files.
- **F-L2 (l.171).** "four independent programs": the reduced-form count and the Dirichlet formula are one C program.
- **F8 (l.655).** Point (ii) still says "the tree verified for the first paper". Use l.187's new wording.
- **F-L7 (refs.bib:1).** "(draft)".
- **F6, a decision for the lead.** The §7.8 rule (l.685) allows comment changes "to remove internal references". It would
  therefore not cover the R4 correction of the Threshold.lean docstring (line 25, "worst case -6.7e-5"). Either widen the
  rule ("… and to correct one docstring figure in \lean{HCN.Numerics.Threshold}") or leave the docstring as it is. The
  same applies to N/DONE, which is not published.
- **Info:**
  - F-I1: the subsumption condition also needs equal level params.
  - F-I3: l.721 "Montgomery and Weinberger and Stark" reads as one author list.
  - F-I5: LemmaLab's two AI disclosures are merged.
  - F-I6: the title-block DOI line break; re-check it when the DOI is filled in.
  - F10/F-I2: DONE's citation notes are stale. They should cite Stark 1975's Crossref abstract and zbMATH's Watkins review
    as the sources for R3.

**Evidence** (under [auditor's tree]/review_cn1/hcn_paper/):
- rev5/ holds the frozen rev-5 files;
- rev5_coverage/ holds evidence_coverage.txt, rev4_findings.txt and linediff.txt;
- rev5_fresh/ holds the fresh lane's evidence.

The pre-addendum review is kept as REVIEW_HCN_PAPER_pre_add1_a609af65.md.

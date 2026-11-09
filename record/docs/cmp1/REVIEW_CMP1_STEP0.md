# Review: CMP-1 step 0 inventory (STEP0_INVENTORY.md 7f43391e), 2026-10-25

*AI review by bb, NOT an operator read-back.* bb checked this by itself, against the RAW HTML snapshot:
- cn1/refs/tao_post_2026-10-25.html is `cc631586`, verified;
- bb parsed all 74 comment anchors itself, taking each comment's id and its `class="fn"` author.

bb compared the lead's alt-text rebuild (`45d755ed`) where formulas mattered. The rebuild is faithful: its formulas are
intact. An earlier parse of bb's own lost text after a LaTeX `<`; that was bb's parsing bug, not the lead's.

## (a) Is the restructuring right?

**Yes. "Verify, normalise, fill" is the right job.** The thread has already done most of the extraction. What it lacks
is an independent check, one normal form, and the gaps. Building on posted work with credit is what Tao asks for.

**Four refinements:**
- **Keep F1's normal-form table as the spine.** Each ingredient group's normal form, (c, q0), σ0 or E's inequality,
  is stated once. Its sub-rows are then the different extractions from that one input.
- **Split REPRODUCED in two:**
  - REPRODUCED-artefacts: their own code or certificates, rerun;
  - REPRODUCED-independent: our own re-derivation.
  - The other statuses stay: DISCREPANCY, NOT REPRODUCIBLE, and NOT YET CHECKED.

  Most posted values were checked only by a second model, so the independent column is the contribution.
- **Our own entries are sub-rows too, under the same checks.** These are the user's posts 698572, 698576, 698632 and
  698692. Olivier's independent rebuild (698668, our determinant at commit 4386572b) is recorded as external
  verification of row H.
- **State the scope.** CMP-1 is the h = 1 upper bound D0. Name the thread's adjacent threads, and mark them out of
  scope (see (c)).

**Discrepancies** go to the user first, and contact is the user's call, in the user's words. That is right.

## (b) Is the attribution correct?

bb matched every id in the inventory to its author in the raw HTML, and all are as listed:
- Silberman 698449 and 698451;
- Kulikov 698454;
- twinheterodox 698456, 698461, 698467, 698474, 698479, 698500, 698514, 698521 and 698536;
- Pratt 698460, 698526 and 698682;
- bengreen 698463;
- Larsson 698469 and 698595;
- Tao 698471;
- LemmaLab 698472 and 698473;
- Bryce 698475;
- Rudolph 698480;
- roelofvandijk 698529.

Three entries need care in the wording:
- **Bryce, 698475.** He writes "Combining an explicit version of my polynomial-lattice argument, arXiv:2610.21099,
  …", and the paper's author line is "Bryce Kerr" (par1/C/refs2/kerr_2610.21099.txt:2). So he is the SELF-IDENTIFIED
  author. Write: "Bryce (698475), who calls arXiv:2610.21099 (B. Kerr) 'my polynomial-lattice argument'". Do not
  assert more than that.
- **The 31/32 mention, 698561.** It is posted as "Anonymous". Its authorship rests on 698571, "Manvir Jaswal: Forgot
  my name", which is a depth-2 reply directly under 698561. Cite both ids. The 31/32 text is in 698561: "the 31/32
  half-plane for Dedekind zeta functions announced by Cureton and Thorner".
- **"187", 698759.** It is posted as "Anonymous", and cites ResearchGate DOI 10.13140/RG.2.2.11676.86407, an item by
  Tom Joel Roltsch.
  - The commenter's identity is not established, so write "Anonymous (698759), citing a ResearchGate item by T. J.
    Roltsch".
  - A D0 of 187 would be remarkable. It is NOT REPRODUCIBLE until its derivation is read.

## (c) Missed entries

**In scope (h = 1 D0):**
- **michaelmross (698466). This is a MISSED extraction:**
  - an independent derivation of the Banks route;
  - a sharper zero-forcing lemma: h = 1 and d ≥ 10¹⁰ ⇒ 1 − β < 2/√d, asymptotically 6/π;
  - so d < 10¹⁰ from Banks's FIRST assertion alone, with a margin of about 6.5×, and no LZZ needed;
  - then a CRT sieve: primes < 2000 leave none in (163, 10¹⁰);
  - artefacts at github.com/michaelmross/tenth-discriminant, with a Claude Opus disclosure.

  Add it as a Banks sub-row.
- **Verification evidence that belongs in the existing sub-rows:**
  - **Larsson (698516):** a blind GPT-Pro audit of twinheterodox v0.6.0's |D| < 570, which first came back
    "UNRESOLVED". It goes with 698595 (Stage C), under the light-determinant sub-row;
  - **LemmaLab (698490):** its artefacts repo, github.com/LemmaLabMath/qrh-class-numbers, for the 7/8 and 11/12
    sub-rows. LemmaLab (698478) also summarises the thread's h = 1 values: 4000 (v4) and 11,000 (Bryce);
  - **The GRH sub-row:** Stopple (698534), the exposition's author, writes "you might want to verify that the constant
    200 suffices"; twinheterodox (698578) replies "d/a² ≥ 200 works". Record both.
- **Our own posts:** 698572 (7/8, d ≤ 652, kernel-checked), 698576 (the paper), 698632 (the determinant) and
  698692 (the class-number-two list, adjacent). The external check is Olivier's 698668.

**Adjacent, to be listed as out of scope:**
- the idoneal numbers: LemmaLab 698484, Pratt 698494 and Pace Nielsen 698545;
- the "earliest year" variant: Tao 698559, twinheterodox 698584, 698615 and 698649, and Pratt 698625 (N ≤ 1891);
- zeta zeros and RH-up-to in Lean: Pratt 698541 and 698726, Olivier 698717;
- Kulikov's classical values belong in row I, as you have them.

**Section B's gaps** are right as listed: Green's Thm 1.1 as stated, OpenAI's Uniform-exclusion manuscript, Kimura's
own N = 1, a Cureton–Thorner text if one exists, and the BMOR 2018 baseline.

## Next

PLAN v3 can be written from §C with these changes. bb then delta-checks it, and KT-CMP1 goes to the user after that.

---

## Addendum 1: delta check of PLAN v3 (f44e4ac2) and ARTIFACTS.md (b5e0e888), 2026-10-25

*AI review by bb, NOT an operator read-back.* bb checked this read-only.

**Verdict: APPLIED, with one regrouping needed (S1).** Everything else asked for is in:
- the §0 "what we add" section and the scope;
- §1's split of REPRODUCED into artefacts and independent, with independent required for PASS;
- §3's normal-form spine with credited sub-rows;
- michaelmross added under C;
- the three attribution wordings;
- LemmaLab's repo marked not found;
- Larsson's audit under H′, and twinheterodox's README versus 698514;
- Stopple and twinheterodox 698578 under GRH;
- our own posts as sub-rows, with Olivier 698668;
- the finite-range tools listed separately;
- discrepancies to the user first;
- the six agents in §5, and the narrowed KT item 7.

**The artefacts, checked by bb:**
- **The md5s:**
  - van Dijk v2 pdf `040b088c`;
  - michaelmross NOTE.md `38e23c1a`;
  - Rudolph note.pdf `295f5c9f` and verify.py `641b02ed`;
  - Larsson paper.pdf `d4894ea3`;
  - twinheterodox versions/v6.1/…/proof.pdf `2cf7fc73`.

  All match ARTIFACTS.md.
- **The git pins** are at the stated commits with clean trees: larsson `834664b4`, michaelmross `8b93bd20` and
  twinheterodox `44c7d6fc`.
- **twinheterodox has no licence,** and is marked "read only, copy nothing". That is right.
- **Rudolph's arithmetic:** e^19.0591 = 189,348,539.68 < 189,348,540. Correct.

**S1 (medium): Silberman belongs in the inert-mass group (E), not in Banks (C).**
- **The comment.** 698449 reduces class number one, via χ(p) = −1 for p < d/4 and Mertens, to "a no-Landau–Siegel
  zeroes upper bound of the form Σ_{p<x, χ_d(p)=−1} (log p)/p ≤ α log x + β log q + log log x + C_LS". 698451 then gives
  q < 10⁴⁵.
- **What that is.** An inert-mass inequality, with R-inert as the reduction. It is not Banks's (c, q0) zero-repulsion.
- **The fix.**
  - Move the sub-row to E, which therefore does have a posted extraction, using R-inert.
  - The memo must find which theorem supplied α, β and C_LS. The comment does not say; candidates are Green's Thm 1.1 or
    an OpenAI form.
  - If it was Green's Thm 1.1 with its O-terms made explicit, Silberman's 10⁴⁵ IS a posted E extraction. E's gap then
    narrows to verifying and optimising it.
- **The domain** is d odd / p ∤ d, as stated in the plan.

**Low (L1):** C's sub-row list now has three Banks extractions (twinheterodox v1, michaelmross, Larsson+LZZ). Larsson's
depends on LZZ, which Banks has not verified (:1007). Keep it in C, but mark it "Banks + LZZ" so that its normal form
is clear. That is already noted in "our work".

The pre-addendum review is kept as REVIEW_CMP1_STEP0_pre_add1_e615b306.md.

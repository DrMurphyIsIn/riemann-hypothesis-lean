# bb: review of the Λ_χ ≤ 9/32 paper draft, v1

*AI review by bb, NOT an operator read-back.* Thu 2026-10-29. Nothing was sent anywhere, and the paper files were not edited.

## Inputs (md5-verified before reading)

| File | md5 | Size |
|---|---|---|
| [local path] | 0be6c9c414c69c50e2d81be28ccb3334 | 662 lines, read in full |
| refs.bib | 2d9c4704136862f91f6d72af5171b99d | read in full |
| main.pdf | c520c0765449d48a6b71864123df5b47 | not read; review is against the .tex |
| WRITER_REPORT.md | f3eb9db21b9649df3b8dc7c5bb5396ca | |
| PUBLICATION_PLAN.md | 996c5d0125db234e3d36a90e9c61a45e | the accuracy rules |

**Sources checked against.** For every check, bb re-read the primary source in this session:
- FGMPS arXiv:2610.27343v1, full text via alphaXiv: §§1.2–1.4, (1.2), (1.3), (2.6), Lemma 2.9, §3, §§7.1–7.7, Tables 1, 8 and
  10, and the bibliography.
- OpenAI's two QRH preprints in [local path], read-only: README files, plus paper2.tex Theorem 1.1.
- The OAI challenge file DirichletSevenEighths.lean (4870cf09) and Nonvanishing.lean at adc7f124.
- The 29 solution sources (MANIFEST fe0c4957) and ChallengeDefs (67e538bc).
- Mathlib source at 0493595e and d13f23b.
- The toolchain binaries' own `--help` text.
- nanoda's and lean4export's git logs.
- bb's records: REVIEW_* and REPORT_*, plus memory notes for the Cureton–Thorner commits and Zenodo DOIs.

## 0. The FGMPS discrepancy is SETTLED at source. The writer is right, and so was bb's record; the lead's paraphrase dropped half of it.

From FGMPS §7.5, §7.7 and Table 8 (quoted from the text):

| Regime | What FGMPS prove | Count among the 242 real primitive χ with 3 ≤ m ≤ 400 |
|---|---|---|
| **Unconditional** (D = 1: "the classical critical strip", plus Platt's GRH verification and Arb) | an individual bound for every χ, all < 1/2; uniform Λ ≤ 953/3200 = 0.2978125 | **136 below 9/32**, 106 above ("Among these 242 reference pairs, 136 give a bound below 9/32; the other 106 give a bound above it") |
| **Conditional** on the global strip D = 3/4 (which OpenAI's 7/8 would give, by their Rem. 3.1) | a separate D = 3/4 search | **149 improvements** on 9/32; for the other 93 "the search keeps the strip bound" 9/32 |

- **χ₋₄ is unconditional at 0.26.** §7.5 says: "The six pairs provide unconditional improvements on 1/2 at D = 1 … Λ_{−4} ≤ 0.26".
  All six characters with m ≤ 8 come out unconditionally below 9/32; the largest is 0.28097 (d = −7).
- **bb's REVIEW_P1P6_BUNDLE §6** already stated both facts: "at D = 3/4, 149 of 242 characters improve on 9/32 (§7.7); at D = 1,
  unconditionally, 136 of 242 reference pairs are below 9/32". The "149, conditionally" in the lead's message is half of that
  sentence.
- **Consequence for the paper.** The draft's "What this paper does not do" paragraph (l. 167) and the χ₋₄ example (l. 419) are
  correct as written. One addition sharpens the framing (correction C1 below): once OpenAI's half-plane is granted, FGMPS's
  own paper gives 9/32 or better for every conductor.
  - So **no bound in this paper is better than FGMPS + OpenAI on paper.**
  - What is new is that the 9/32 bound for every conductor is a kernel-checked theorem.

## 1. Verdict

**The mathematics is CORRECT.** bb re-derived each of these by hand:
- the decay bound and its inequality n²x ≥ (n² + x)/2;
- the Mellin computation and the substitution x = e^{4u}, s = ½ + iz/2;
- the bridge's domain Im z < −1 and its continuation;
- the theta FE ⇒ Φ(−u) = εΦ(u);
- Φ_L = 4Φ_χ and H^L_t = 8H^χ_t, against FGMPS (1.2), (1.3) and (2.6), which defines ξ_L as the classical Λ;
- the FE-twice argument for ε² = 1;
- the DecayKernel inequality (|2a−9|+π/2)²/(4b), and the rescaling H^Φ_t(z) = 2H^{Φ(2·)}_{4t}(2z);
- the shift-average identity cos((z+iδ)u) + cos((z−iδ)u) = 2cos(zu)cosh(δu);
- the strip proof 1/8 ≤ Re s ≤ 7/8 ⇒ |Im z| ≤ 3/4, and 9/32 = 2(3/8)²;
- the χ₋₄ Gauss sum 2i and ε = 1;
- 225/512 = 2(15/32)².

**Fidelity is HIGH, with a few exact-text errors** (C2–C4 below). Checked byte-for-byte:
- every Lean listing: the main theorem; the composition; `real_primitive_real_zeros`; `rootNumber_eq_one_of_real_primitive`;
  `bb_chiM4_real_zeros_oai`; OpenAI's theorem against the challenge file 4870cf09; `Ingham.ingham` against REVIEW_INGHAM;
- all 38 Lean names cited in brackets: all exist, and the statements bb opened match the prose;
- the three Mathlib names, at both revisions;
- the line counts, independently recomputed: 2,193 / 2,788 / 1,419 / 36 / 89 / 56;
- all 20 md5 prefixes;
- every checker number;
- the bridge-numerics table, against REVIEW_D2b_BRIDGE.

**The credits and the novelty framing comply with the accuracy rules.** Two factual errors in attributions (C7, C8) and one
mis-description of OpenAI's 5 October preprint (C5) need fixing.

**The trust base and limitations section is accurate but incomplete.** It omits the unhashed dependency checkouts that the
assembler recorded in provenance/OAI_ENV.md (C13).

## 2. Corrections, most important first (old → new; line numbers refer to main.tex 0be6c9c4)

**C1 (framing; l. 167, after "…whose manuscript is unrefereed.").** Insert:
> Granting OpenAI's half-plane, FGMPS's own $D = 3/4$ search improves on $9/32$ for $149$ of the $242$ characters
> \cite[Table~8]{FGMPS2026}, and their Remark~3.4 gives $9/32$ for the rest and for every larger conductor. So no bound in this
> paper is better than what FGMPS's paper gives once OpenAI's theorem is granted; what is new is that the bound $9/32$, for
> every conductor, is a kernel-checked theorem.

Optionally, add to the abstract after "a complete formal proof of that composition.":
> For conductors up to $400$, FGMPS's unconditional bounds are stronger for $136$ of the $242$ characters.

**C2 (fidelity; l. 247): the constant count is wrong.** Part (b) does not use "the same set plus parityK". From bb's checks:
- ADD1 §3, BbOaiMeaningCheck.out 27869d87: the conjunction's statement has 59 constants: 37 Mathlib, 20 Init, and 2 from
  GenThetaFE.
- B.3: part (a) alone has 43.

Old: `The statement uses $43$ constants in part (a) and the same set plus \lean{DBN.Gen.parityK} in part (b).`
New:
> Part (a) alone uses $43$ constants ($29$ from Mathlib, $13$ from \lean{Init}, and \lean{Hchi}); the whole conjunction uses
> $59$ ($37$ from Mathlib, $20$ from \lean{Init}, and \lean{Hchi} and \lean{parityK} from \lean{GenThetaFE}).

**C3 (fidelity; ll. 177–196): the listing is called "verbatim" but is not.** It omits:
- the two `open scoped Classical in` lines, which are what makes `if χ.Even` decidable, so a careful reader will look for them;
- the `variable {N : ℕ} [NeZero N] …` line, so `N` appears unbound.

Old: `Here they are verbatim, as copied into the challenge file \lean{ChallengeDefs.lean} from the audited sources`
New:
> Here they are, excerpted verbatim from the challenge file \lean{ChallengeDefs.lean} (md5 \lean{67e538bc}; only its
> \lean{namespace} and \lean{open} lines and the docstring of \lean{Hchi} are omitted), which copies them from the audited sources

In the listing, insert `variable {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N)` before `parityK`, and
`open scoped Classical in` immediately before each of `/-- The parity weight` and `noncomputable def Hchi`. These are the
exact lines of ChallengeDefs.lean 41, 45 and 49.

**C4 (correctness; l. 393).** Old: `Primitivity is used here, and only here, through \eqref{eq:FE}.` That is false: `theta_fe`
(hprim) and Gauss's theorem (hprim) also use it.

New:
> Primitivity enters in three places: here, through \eqref{eq:FE}; in the theta functional equation \eqref{eq:thetaFE}; and in
> Gauss's theorem.

**C5 (credit; l. 114, and l. 484).** OpenAI's 5 October preprint is NOT "a revised account" of the 7/8 theorem.
- Its Theorem 1.1 (paper2.tex l. 74) proves the WEAKER half-plane Re s > 11/12, for Hecke L-functions over Q(√−3) and hence
  every Dirichlet L-function.
- Its own words: "a natural intermediate step toward the stronger zero-free region Re s > 7/8 established in [the 30 September
  preprint]".
- FGMPS Remark 3.1 cites it as giving D = 5/6.

Old: `A revised account followed on 5 October \cite{OAIqrh}.`
New:
> A companion preprint of 5 October, ``written with human assistance'', isolates the weaker half-plane $\re s > 11/12$ as an
> intermediate step and proves it separately \cite{OAIqrh}; FGMPS note that it would give $D = 5/6$ \cite[Remark~3.1]{FGMPS2026}.

At l. 484, old: `Its mathematical manuscript \cite{OAI7over8,OAIqrh} is unrefereed.`
New:
> Its mathematical manuscript \cite{OAI7over8} is unrefereed, as is the companion $11/12$ preprint \cite{OAIqrh}.

**C6 (classification; l. 536).** "half-plane 7/8 → 3/4 … genuine" contradicts the paper's own definition (l. 529). The changed
hypothesis "L(s,χ) ≠ 0 for Re s > 3/4" is implied by GRH; it is not false. It is rejected only because OpenAI's theorem does
not reach 3/4.
- Change the Kind to `proof-reach (OpenAI's theorem does not reach $3/4$)`.
- **This corrects bb's own records too.** REPORT_OAI_PORT and REVIEW_GAUSS_SIGN_AND_OAI §B.5 used "genuine" loosely here,
  meaning "the rejection is at OpenAI's interface". Under the paper's definition it is proof-reach. The other seven rows are
  classified correctly.

**C7 (attribution; l. 639 and refs.bib `nanoda`): nanoda is by Chris Bailey (GitHub ammkrn), not "Chris Kernan".**
- Sources: the nanoda_lib git log ("Chris Bailey <…ammkrn@…>") and its README, which links his book *Type Checking in Lean 4*.
- In main.tex: `Chris Kernan's` → `Chris Bailey's`.
- In refs.bib: `author = {Kernan, C.}` → `author = {Bailey, C.}`.

**C8 (attribution; l. 639 and refs.bib `Comparator`): Comparator is the Lean FRO's, not "the Lean FRO and OpenAI".**
- Its source header reads "Copyright (c) 2025 Lean FRO, LLC … Authors: Henrik Böving". OpenAI *uses* it (openai/ten-proofs).
- lean4export is leanprover/lean4export: Breitner, Morrison, Böving et al.
- New: `\lean{lean4export} and Comparator are from the Lean FRO (Comparator by Henrik Böving).`
- refs.bib: `author = {Böving, H.}`, `note = {Lean FRO; tag \texttt{v4.34.0}}`.

**C9 (overclaim; l. 139).** Old: `Part (b) is there so that a reader need not trust our definition of $H^\chi_t$. It proves that the function appearing in (a) is, at $t = 0$, the completed $L$-function of $\chi$, as Mathlib defines it.`

Part (b) pins only t = 0. The reader still has to see that the same F is used for every t. New:
> Part (b) is there so that a reader need check only the outer shape of our definition: that
> $H^\chi_t(z) = \int_0^\infty e^{tu^2}F(u)\cos(zu)\,du$ for one function $F$, independent of $t$ and $z$. Part (b) proves that at
> $t = 0$ this is $\tfrac18$ of the completed $L$-function of $\chi$, as Mathlib defines it. Since the identity holds for all
> $z \in \C$ (at $z = iy$ with $y < -1$ it forces $F\cosh(yu)$ to be integrable) and the cosine transform determines $F$, $F$ is
> the classical $\Phi_\chi$, whatever the formula in the definition says.

Make the matching edit at l. 486, trust-base item 4. Old: `Part (b) of \cref{thm:main} is the check that \lean{Hchi} means what we say.` New:
> Part (b) of \cref{thm:main}, with Fourier uniqueness, is the check that \lean{Hchi} means what we say; what remains to be read
> is its outer heat-integral shape.

**C10 (the abstract's checker sentence; l. 76).** Old: `Five kernel checkers accept it, and all five reject a deliberately unsound control.` New:
> In local, unsandboxed replays five checkers accept it (Lean's kernel, run twice, nanoda, and the con-leche/con-ron pair), and
> all five reject a deliberately unsound control; a sandboxed Comparator run is pending.

Update this once the run has finished.

**C11 (§5.2, ll. 517–525, con-* provenance): replace the TODO with what is now known.** This comes from the binaries' own
`--help` text and symbol names, and settles three of the writer's TODOs (5–7):
> \lean{con-leche} is a separate kernel implementation written in Lean, with its own term datatypes (\lean{ConLeche.Expr},
> \lean{ConLeche.Level}, \lean{ConLeche.Name}); its help text states a soundness theorem for its default \lean{--verified}
> mode, ``\lean{ConLeche.no\_proof\_of\_False}'' (if the declaration fold accepts, no constant of type \lean{False} is in the
> environment). \lean{con-ron} describes itself as a Rust port of \lean{con-leche}. Both are bundled with the Lean
> \lean{v4.35.0-rc3} toolchain; we have not seen their sources or authors. They are independent of Lean's C++ kernel, but not
> of each other. The five acceptances therefore come from three implementation lineages: Lean's kernel, \lean{nanoda}, and the
> \lean{con-leche}/\lean{con-ron} pair.

- Keep a TODO for a citation and the authors.
- Also tone down trust-base item 1 (l. 483), old: `plus the independent checkers that replayed the proof`. New:
  > plus the further checkers that replayed the export (\cref{sec:verification}), from three implementation lineages

**C12 (fidelity; l. 477, port diff).** Old: `with an empty port diff: the island files carry two previously audited port lines, and every \lean{Gen}, \lean{Gauss} and \lean{GaussBridge} file is byte-identical to its audited version.`

The diff is empty for all 27 files, island included, against the versions audited at rc3. The two port lines are relative
to the island's release afd94c7. New:
> with an empty port diff: all $27$ chain files, island included, are byte-identical to the versions audited at
> \lean{v4.35.0-rc3} (the island files differ from the island's release \lean{afd94c7} by two previously audited port lines).

**C13 (trust base and limitations): add the dependency-tree gap that the assembler recorded in provenance/OAI_ENV.md.**
- At l. 477, after "re-elaborates from source": insert
  > The dependency checkouts of that local tree (\path{.lake/packages}, Mathlib among them) were not hashed against the
  > pinned commits; the sandboxed Comparator run rebuilds them from the public pins (\cref{sec:comparator}).
- At trust-base item 3, append:
  > as they stood in the local build tree, until the sandboxed run (which rebuilds Mathlib from its pin) is complete.
- In Limitations, add an item:
  > \emph{The local build tree's dependencies were not hashed.} See provenance/OAI\_ENV.md. The kernel replays check every
  > proof, but the definitions the statement uses were taken as they stood in that tree.

**C14 (wording; l. 338).** Old: `because $|\varepsilon| = 1$ already gives the symmetry $\rho \mapsto 1 - \bar\rho$ of the zeros.`
What the strip proof uses is only the FE with χ⁻¹ = χ. New:
> because \eqref{eq:FE}, with $\chi^{-1} = \chi$, sends a zero at $s$ to a zero at $1 - s$ whatever the value of $\varepsilon$.

**C15 (wording; ll. 596–597, Ingham): "never crosses the pole" is misleading as written.** The contour does pass s = 1. What
avoids a residue is that 1/(s−1) is split off and evaluated exactly (REVIEW_INGHAM (c)). New:
> The proof uses a Perron formula with the weight $1/(s(s+1))$. The main term comes from writing
> $-\zeta'/\zeta = 1/(s-1) - \zeta_1'/\zeta_1$ with $\zeta_1 = (s-1)\zeta$ and evaluating the $1/(s-1)$ piece exactly. The rest
> of the integrand, $(\zeta_1'/\zeta_1)(s)\,x^s/(s(s+1))$, is holomorphic on $\re s > a$, $s = 1$ included, so the shift from
> $\re s = 2$ to a line $\re s = \sigma_0$ with $a < \sigma_0 < 1$ needs no residue theorem. A Borel--Carath\'eodory bound
> controls $\zeta_1'/\zeta_1$.

**C16 (citation; ll. 588 and refs `CuretonThornerLean`): the commit history is now settled** (bb's 10-29 source read).
- 284348a4 (the first public commit, matching report v1) states 5999/6000.
- **201bc40 (13 Oct 2026)** strengthens `main` to 31/32 for every K.
- 09afbb4 (origin HEAD) adds the Hecke-L corollary, also at 31/32.

New text after "states $\re s > 1 - 1/6000$.":
> as does their repository at its first public commit \lean{284348a4}. Commit \lean{201bc40} (13 October 2026) strengthens
> the theorem \lean{main} to $\re s > 31/32$ for every number field; we use the repository at \lean{09afbb4}, which also adds a
> Hecke-$L$ corollary at $31/32$.

- In refs.bib, change the note's "Commit 09afbb4ce657 (13 October 2026)": bb has 13 October for 201bc40, not a date for
  09afbb4. Either verify the date of 09afbb4 or drop it.
- TODO 9 (a revised report): bb has seen none. The 31/32 rests on the Lean repository, so say that.

**C17 (minor precision).**
- (a) Thm 1.1(b), l. 134, and l. 279: "$\Lc_{\mathrm M}(s,\chi) = \GR(s+k)L(s,\chi)$" holds only away from the poles of
  $\GR(s+k)$. Write "Mathlib's \lean{completedLFunction}, the entire function equal to $\GR(s+k)L(s,\chi)$ away from the poles
  of $\GR(s+k)$".
- (b) Cor. 3.x, l. 376: add the hypothesis $Y \ge 0$. `real_zeros_of_strip` has `hY : 0 ≤ Y`.
- (c) Rem. 2.x, l. 268: `dbn_real_zeros_upset` is for abstract kernels. Add "; it transfers to $H^\chi_t$ through the rescaling
  of \cref{sec:debruijn}".
- (d) l. 431: "Each imports only Mathlib and the layers above it". Add "; the composition layer also imports OpenAI's
  \path{OAI.NumberTheory.DirichletL.Nonvanishing}".
- (e) l. 361: the "(1 + su²/N)^N preserves a zero strip but does not shrink it" remark is not formalized. It comes from the
  island's design notes ("memo section 2.3", DBNStep.lean l. 12, GenHeatApprox.lean l. 12). Attribute it: "The island's design
  notes record that …; it is not used."
- (f) l. 423: prefix "Apart from OpenAI's theorem, whose internals we do not describe," to "The proof uses no numerical
  verification of GRH …".
- (g) l. 627, AI use. Old: `It read every file, rebuilt everything from source`. New:
  > It read the new sources in full and rebuilt the whole chain from source (OpenAI's library was used as built in the
  > 7 October replay, with \path{Nonvanishing.lean} re-elaborated)

  Also add: "It also wrote the Comparator challenge files of \cref{sec:comparator} and will verify that run's logs."
- (h) l. 449: list the island md5s too, for completeness (all match MANIFEST fe0c4957): e76f64ba, 1ca47174, 8069c2da,
  da8f08cd, f6e28cd1, b4d07462, 46c3b886. Also add BbOaiRealPrim 4c569252 and BbOaiMeaning 23ea25e9.
- (i) l. 601: Platt–Trudgian's Λ ≤ 0.2 is the strongest bound for ζ; say "far weaker than Platt–Trudgian's 0.2 and
  Polymath15's 0.22".

## 3. The writer's judgement calls

| Call | bb's finding |
|---|---|
| FGMPS "credit the existence of Λ_χ to Newman" | **Correct.** FGMPS abstract: "By the work of Newman [20], there exists a finite constant Λ_L … such that all the zeros of H^L_t are real if and only if t ≥ Λ_L." |
| "five kernel checkers" in the abstract | Keep the number, but say "local, unsandboxed" and name the three lineages (C10, C11). |
| H^L_t = 8·Hchi for t ≠ 0 by hand | **Correct, and correctly labelled.** bb re-derived it from FGMPS (1.2) and (1.3): Φ_L = 4Φ_χ, plus evenness. |
| 13,708 modules attributed to the χ₋₄ stage | **Correct** (REPORT_OAI_PORT). |
| Line counts and island md5s | bb recomputed the line counts: all exact. The island md5s match MANIFEST fe0c4957, and the paper should list them (C17h). |
| AI paragraph without a pronoun for the author | Fine. |
| "Before October 2026, the trivial bound 1/2 was the only known upper bound" (l. 102) | **Correct.** FGMPS §1.4: "only the trivial bound Λ_L ≤ 1/2 from de Bruijn's argument was known. Theorem 1.1 gives the first non-trivial upper bounds". |
| Remarks 3.1 and 3.4, and Thm 2.6 "essentially contained in Theorem 13 of [9]" | **Verbatim** (bb's REVIEW_P1P6 §6, re-read). |
| MV Theorems 9.13 and 9.16 via FGMPS Lemma 2.9 | **Correct.** Lemma 2.9 cites [19, Theorem 9.13] and [19, Theorem 9.16], and [19] is Montgomery–Vaughan. |

## 4. The 16 TODOs

| # | Item | Status |
|---|---|---|
| 1 | version, URL, DOI | Open: assembler and user. |
| 2 | 1805 / Gauss 1811 | **Partly resolved** (bb's knowledge, not checked against a primary source this session). Gauss found the sign in 1805: his letter to Olbers of 3 Sept 1805 is the usual reference. *Summatio quarumdam serierum singularium* was presented in 1808 and printed in Comment. Soc. Reg. Sci. Gotting. Recent. 1 (1811); reprinted in *Werke* II, 9–45. Secondary source: Berndt–Evans–Williams, *Gauss and Jacobi Sums* (Wiley 1998), Ch. 1. Check against BEW before removing the TODO. |
| 3 | de Bruijn 1950 Thm 13 not read | **Resolve by rewording** (bb cannot read it either). Write "the form stated in [P15, Thm 3.2] and [FGMPS, Thm 2.6], both of which attribute it to [dB, Thm 13]; we have not consulted de Bruijn's paper directly, and the formal proof does not depend on it." |
| 4 | reproduction commands | Open: assembler. |
| 5–7 | con-leche / con-ron | **Resolved as far as the binaries allow** (C11). The authors and a citation are still open. |
| 8 | companion section stays? | Owner. |
| 9 | CT revised report | **Partly resolved** (C16): no revised report has been seen; the 31/32 is the Lean repo's, from 201bc40. |
| 10 | Ingham's theorem number | Open. bb does not recall it reliably, so leave the TODO or cite the tract without a number. |
| 11 | CT `main` Comparator log md5 | **Resolved.** The contrarian's `--paranoid` run on 09afbb4 printed "Your solution is okay!"; log md5 **c3709899** (in the contrarian's cloud). bb's acceptance is REVIEW_CTQ Add.1 **8479d278**: Comparator's CLI code shows "okay" implies compareAt + checkAxioms + all checkers passed. Caveat to state: the pre-build was unsandboxed. |
| 12 | P2 / Ingham `--paranoid` runs | **Interim only, do not report.** For P2, leanchecker-paranoid, lean4lean and nanoda accept; con-leche and con-ron are pending; Ingham is not started. |
| 13 | the author's role | Author. |
| 14 | outside human read | Open, and strongly recommended. |
| 15 | personal acknowledgements | Author. |
| 16 | release path for bb's records | The assembler's repo already has provenance/. Archive the md5-pinned review files there. |

## 5. Trust base (§4.3) and limitations (§7)

**Items 1–5 and the "Not trusted" line are accurate.** C9–C11 and C13 make them precise:
- independence by lineage;
- part (b) plus Fourier uniqueness, instead of "need not trust";
- the unhashed local dependency tree.

**Limitations 1–7 are accurate.** Add the dependency-tree item (C13). Consider one more:
> \emph{The audits were done by AI sessions.} No human has read the Lean proofs; the kernel checks them, and a human should read
> the statement and \lean{ChallengeDefs} (\cref{sec:statement}).

## 6. What bb did not check

- The PDF rendering. bb reviewed the .tex only. Look at the listings' `literate` mapping for `∑'`, `Ioi` and `⁻¹`, and at the
  three overfull boxes.
- The bibliographic details that bb could not verify this session:
  - de Bruijn's page range and DOI, Dobner's volume and pages, Stopple, Andrade–Chang–Miller, and Newman–Wu. They are
    plausible from memory but were not checked.
  - FGMPS's submission date ("19 October 2026").
  - The date of 09afbb4.
- MurphyNewman's DOI 23292885 is the v1.1.0 *version* DOI, which is correct for v1.1.0. The release practice is to cite the
  concept DOI, **10.5281/zenodo.23287832**. Murphy932's 23269134 is the concept DOI already.
- The sandboxed Comparator results (§5.6): pending. bb will verify the logs when they arrive.

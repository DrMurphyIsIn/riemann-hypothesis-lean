# bb: diff-only check of paper v2.10 against v2.6 (2bd11652)

*AI review by bb, NOT an operator read-back.* Fri 2026-10-30. Nothing was edited.

## Inputs

| File | md5 | Notes |
|---|---|---|
| main.tex (v2.10) | 59d7fee3b650aa0309c0c949b4b061d1 | |
| main_v26_2bd11652.tex | 2bd116527737407d582e1b80f56781a9 | the version the 645fcaa1 delta covered |
| refs.bib | 8a137c2d650a6612eff1c2de85201a46 | |
| main.pdf | dc65a71d2ab9834ecdeefabb2580a0d9 | not read |

**Method.** A word-level diff from v2.6 to v2.10, read in full: 8 hunks.

## Verdict: CORRECT as applied, with four small fixes (E1–E4)

**Applied exactly:**
- D1 (l. 485, l. 493); D2, both P2 and Ingham, with its TODO removed; D3 (bb's CT text, verbatim); D4 (`Morrison, K.`); D5
  (§5.6 caveat); D6.
- The author decisions: TODO 8 removed and §6 kept; TODO 13 removed; TODO 14 is now the author's §2 read.
- TODO 10 and the con-* authors are left open. **Good, nothing was invented.**
- The new con-* sentence ("neither the toolchain's sources nor the binaries name their authors") is **TRUE**. In the rc3
  toolchain's Lake source, `Lake/CLI/Check.lean` (l. 578–579) and `Help.lean` name con-leche and con-ron only as executables,
  with no authors. The claim that `lake comparator --paranoid` runs them alongside leanchecker-paranoid, lean4lean and nanoda
  matches Check.lean, which bb read on 10-29.

## Fixes

**E1 (reproduction, route 1; l. 503 ff.): add a manifest guard.** `lake update` is indeed OpenAI's documented procedure.
patches/README.md says "Run `lake update` from `lean/` to fetch dependencies and apply the patches", and the patches are
applied by code in OpenAI's lakefile. But `lake update` can rewrite `lake-manifest.json`, which would silently un-pin the
reproduction.
- After "…applies their dependency patches." insert:
  > Afterwards, check that \path{lean/lake-manifest.json} is unchanged (md5 \lean{8c3ec864}); otherwise the dependencies are no
  > longer those pinned by OpenAI.

**E2 (route 1, last sentence).** Old: `This is the route by which every result of \cref{sec:verification} was obtained.`
This overstates it. The auditor did not clone and `lake update`. It used OpenAI's tree as built in the 7 October replay
(§4.2), and the numerics are not Lean. New:
> This mirrors how the Lean results of \cref{sec:verification} were obtained; the auditor used OpenAI's tree as built in the
> 7 October replay (\cref{sec:formal}) rather than a fresh clone.

**E3 (route 2, l. 503 ff.): a note for when it is first run.** `materialize.sh` puts the chain inside OpenAI's package as five
`lean_lib` targets. OpenAI's package sets `autoImplicit := false` for every library in it, but the chain was compiled with
Lean's default. Building under `false` either succeeds with identical terms or fails loudly; it cannot silently change a
statement. Still, route 2 might fail for this reason.
- Optionally add, after "…had not been run when this draft was written.":
  > (OpenAI's package compiles every library in it with \lean{autoImplicit} off; the chain was compiled with Lean's default.)
- Tell the assembler before the CI run.

**E4 (l. 651, the §2 read).** Old: `The definitions and the statement (\cref{sec:statement}) were read by the author before publication; no outside reader has checked them. \todo{author: confirm the \S2 read is done}`

The sentence asserts in the past tense something that is not yet confirmed. If the TODO marker were ever dropped by mistake,
an unconfirmed claim would remain. New, until the author confirms:
> The definitions and the statement (\cref{sec:statement}) are to be read by the author before publication \todo{author:
> confirm the \S2 read is done, then change this to the past tense}; no outside reader has checked them.

**Minor note.** The author-role paragraph (l. 647) says the author "read and approved the final text". That is true only at
publication. It is fine as long as the final text really is approved before release.

## TODOs after v2.10

| TODO | Owner |
|---|---|
| 1 (version, URL, DOI) | author / assembler |
| con-* citation and authors | open |
| 10 (Ingham's theorem number) | open |
| the §2 read | author |
| 15 (acknowledgements) | author |

The list matches the lead's. §5.6 is still a placeholder, pending the Λ_χ Comparator results.

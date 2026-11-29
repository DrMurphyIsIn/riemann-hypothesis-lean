# bb: diff-only check of paper v2.15 against v2.14 (0549fd66)

*AI review by bb, NOT an operator read-back.* Fri 2026-10-30. Nothing was edited.

## Inputs

| File | md5 | Notes |
|---|---|---|
| main.tex (v2.15) | a7faf53db7b721b9a8448d79ce2dc982 | |
| main_v214_0549fd66.tex | 0549fd6624ac7edb2cddb2dece005a9d | |
| refs.bib | 0bb9ffa5b08e7cd08f7507748f606b40 | |
| refs_v214_8a137c2d.bib | 8a137c2d650a6612eff1c2de85201a46 | |
| main.pdf | 182f444cb155d7eba5542b105fbb8caf | not read |

## Verdict: PASS with one factual fix (G1)

- **§5.2 (l. 538):** bb's NOTE_CONSTAR_PROVENANCE (28c0783c) text, verbatim. The superseded "neither … names their authors"
  sentence and its TODO are correctly removed.
- **refs.bib:** `conleche`, `conron` and `deMoura2026` are verbatim.

## G1: the writer's new §8 sentence (l. 649) overstates for con-ron

Old: `According to their READMEs, two of the checkers used in \cref{sec:verification}, \lean{con-leche} and \lean{con-ron}, were themselves written by Claude under human supervision (Joachim Breitner, Lean FRO) \cite{conleche,conron}.`

What the sources say:
- **con-leche's README:** "implemented and proven to be consistent by Claude (Fable and Opus), under heavy supervision by
  Joachim Breitner". That is Claude, by name.
- **con-ron's README:** "written by AI under supervision from Joachim Breitner at the Lean FRO". de Moura's post says
  "Joachim used AI to translate con-leche to Rust". **Neither source names the model for con-ron.**

New:
> According to their READMEs, two of the checkers used in \cref{sec:verification} were themselves written with AI under human
> supervision (Joachim Breitner, Lean FRO): \lean{con-leche}, including its consistency proof, by Claude, and its Rust port
> \lean{con-ron} by an AI system the README does not name \cite{conleche,conron}.

**Framing: neutral and appropriate.** It is a factual disclosure placed in the AI-use section, and it does not suggest the
checkers are less trustworthy for it. If the author wants one clause of context, append:
> ; the five acceptances of \cref{sec:verification} also include Lean's own kernel and \lean{nanoda}, which do not share their
> code.

That clause is optional.

## TODOs

The 4 author TODOs remain: 1, 10, the §2 read and 15. The two §6 re-run placeholders are pending the contrarian's queue.

# bb: delta review of paper v2.6 against REVIEW_PAPER_v1 (633070a7)

*AI review by bb, NOT an operator read-back.* Fri 2026-10-30. Nothing was edited or sent anywhere.

## Inputs (md5-verified)

| File | md5 | Notes |
|---|---|---|
| main.tex (v2.6) | 2bd116527737407d582e1b80f56781a9 | 675 lines |
| main_v1_0be6c9c4.tex | 0be6c9c414c69c50e2d81be28ccb3334 | the v1 that bb reviewed |
| refs.bib | 1e80b90a447bcc22b5e744d4ded8c5ee | against refs_v1_2d9c4704 |
| main.pdf | 1acc04aff4d0bda31f8c7eb0ccda11bd | not read; review is against the .tex |
| WRITER_REPORT.md | 367a191ce9ff3a5c342a33a6137061f5 | sections "v2 changes" to "v2.6" |

**Method.**
- A full word-level diff from v1 to v2.6, read in full.
- A diff of refs.bib.
- A programmatic check that every line of the §2.1 listing occurs, in order, in ChallengeDefs.lean (67e538bc).
- Greps of the whole paper for sandbox, GRH and best-bound claims, the FGMPS numbers, and the remaining TODOs.

## Verdict

- **(1) All 17 corrections C1–C17 are applied as written**, including the optional abstract clause of C1. Two notes:
  - The writer's additions beyond my text are correct: the cleveref fix, the "two unformalized remarks" preamble, and the
    second `variable` line kept so that the excerpt stays verbatim.
  - **The §2.1 listing passes the verbatim check.** All 22 lines are in ChallengeDefs, in order. Only the namespace, open and
    end lines and Hchi's docstring are omitted, exactly as the text says.
- **(2) FGMPS is stated exactly, everywhere:**
  - in the abstract: 136/242 unconditional;
  - at l. 102: 953/3200 unconditional;
  - at l. 169: 136/242 unconditional, χ₋₄ ≤ 0.26, and 149/242 at D = 3/4 granting OpenAI;
  - at l. 427: χ₋₄ ≤ 0.26.

  No other mention of these numbers conflicts.
- **(3) The TODO-12 wording matches my ruling, but one clause is now out of date.** The author has approved the re-runs
  (D2 below).
  - **§5.6 is still a PLACEHOLDER** (l. 575, l. 591), with the permanent caveat paragraph.
- **(4) No forbidden claims.** Nothing claims a sandboxed Λ_χ result: the abstract says local and unsandboxed, with the
  Comparator run pending. Nothing claims GRH: l. 169 says "Nothing here bears on GRH". Nothing claims a bound that beats
  FGMPS + OpenAI: l. 169 says the opposite, explicitly.
- **(5) New issues: D1–D6 below.** D1–D4 are factual. D5 and D6 are minor.

## New issues (old → new)

**D1 (factual; l. 485 and trust item 3, l. 493).** "The sandboxed Comparator run rebuilds them from the public pins" and
"(which rebuilds Mathlib from its pin)" do not describe the run as it is actually being made. Its setup, which bb reviewed
on 10-30, is:
- **Mathlib is taken from its official build cache** at d13f23b (`lake exe cache get`), not rebuilt;
- PrimeNumberTheoremAnd and rellich-kondrachov are cloned at their pins and patched with OpenAI's patches;
- OpenAI's sources are read unmodified at adc7f124.

At l. 485, old: `the sandboxed Comparator run rebuilds them from the public pins (\cref{sec:comparator}).`
New:
> the sandboxed Comparator run re-creates them from the public pins: Mathlib from its official build cache at \lean{d13f23b},
> and the two other packages OpenAI's theorem imports (\lean{PrimeNumberTheoremAnd}, \lean{rellich-kondrachov}) cloned at their
> pins and patched with OpenAI's patches (\cref{sec:comparator}).

At l. 493, old: `until the sandboxed run (which rebuilds Mathlib from its pin) is complete.`
New:
> until the sandboxed run, which takes Mathlib from its official build cache at \lean{d13f23b}, is complete.

**D2 (out of date; l. 614, the P2 and Ingham paragraphs).** The author APPROVED both re-runs on 2026-10-30. The lead relayed
this, and the user confirmed it directly to the contrarian. They are queued after the Λ_χ run, with a capability-dropping
wrapper and an in-sandbox probe logged per run.
- Old (twice): `[A re-run with \lean{-{}-cap-drop ALL} is pending the author's decision.]`
- New (twice): `[A re-run with \lean{-{}-cap-drop ALL} has been approved and is queued after the main run of \cref{sec:comparator}.]`
- Delete `\todo{the author decides whether the two runs are repeated with \lean{-{}-cap-drop ALL}}`, because it is resolved.

**D3 (resolve the TODO at l. 614 on the Cureton–Thorner `main` run).**
- **That run used the same mechanism.** The contrarian's addendum of 10-30 identifies the Lean v4.35.0-rc3 toolchain's
  built-in `lake comparator` as invoking bwrap as uid 0 with no `--cap-drop` (it saw the argv live). The CT `main` run on
  09afbb4 (log c3709899) was the contrarian's run of that same built-in, in the same container.
- Replace the TODO with:
  > it used the same toolchain-provided sandbox as the P2 and Ingham runs below (\lean{bwrap} as uid 0 without a capability
  > drop), so the same caveat applies
- **No separate re-run of CT `main` is needed.** CT's `main` and its whole proof closure sit inside the P2 and Ingham solution
  exports (3.3 GB). The approved P2 and Ingham re-runs therefore replay CT's proof under the fixed sandbox. Our use of CT's
  *statement* is through the bridge audited in REVIEW_CTQ, not through CT's own challenge.
- I'll ask the contrarian to confirm D3's mechanism in one line, so the record carries its own words.

**D4 (refs.bib `lean4export`).** `Morrison, S.` → **`Morrison, K.`** (Kim Morrison, as in the lean4export git log).

**D5 (optional; §5.6 "Caveat that the result will carry", l. 585 ff.).** Two setup facts are now fixed and belong in the
caveat. Append:
> Mathlib is taken from its official build cache at \lean{d13f23b}. The challenge-side oleans are compared with a fresh
> rebuild after the run, because the queued runs share one build directory (Comparator's assumption that the solution has
> not been compiled before the challenge).

**D6 (style; l. 427).** Old: `Even conditionally, $9/32$ for $\chi_{-4}$ follows on paper from FGMPS's Remark~3.4 once OpenAI's theorem is granted.`
New:
> Moreover, once OpenAI's theorem is granted, $9/32$ for $\chi_{-4}$ already follows on paper from FGMPS's Remark~3.4.

## TODOs (9 markers in v2.6)

- **Author or assembler, unchanged:**
  - 1 (version, URL, DOI; l. 63);
  - 4 (reproduction; l. 501);
  - the con-* citation and authors (l. 533);
  - 8 (does §6 stay; l. 597);
  - 10 (Ingham's theorem number; l. 608);
  - 13 (the author's role; l. 642);
  - 14 (the outside read; l. 646);
  - 15 (acknowledgements; l. 652).

  These match the lead's list.
- **Resolvable now:** the two l. 614 markers, by D2 and D3. After D2 and D3 there are **7 markers**, all for the author or
  assembler.

## What stays pending

- §5.6, the Λ_χ Comparator results. bb will verify the four logs (main, tamperA, tamperB, paranoid), the separate export
  (expected 124,635 declarations) and the assumption-2 olean comparison, then write REVIEW_COMPARATOR_LAMBDA_CHI.md.
- The P2 and Ingham re-runs, and with them the final wording for D2's bracketed sentences.

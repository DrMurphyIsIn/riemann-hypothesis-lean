# bb: diff-only check of paper v2.14 against v2.13 (6ff31211)

*AI review by bb, NOT an operator read-back.* Fri 2026-10-30. Nothing was edited.

## Inputs

| File | md5 | Notes |
|---|---|---|
| main.tex (v2.14) | 0549fd6624ac7edb2cddb2dece005a9d | |
| main_v213_6ff31211.tex | 6ff31211c96ea52a6cb4c0e74631ea1d | |
| main.pdf | 913b84ad3da70238e28b230803d53b4b | not read |
| refs.bib | 8a137c2d650a6612eff1c2de85201a46 | unchanged |

**Method.** A word-level diff, read in full: 4 hunks.

## Verdict: PASS. F1–F4 are applied as written.

- **F1, abstract:** "separately written challenge", plus the optional parenthetical "(made by another agent session; the
  auditor reproduced its solution export byte for byte)".
  - A grep of all 7 uses of "independen*" in main.tex (l. 141, 410, 538 ×2, 594, 615, 655) shows none describes the challenge
    as coming from an independent party.
  - All 7 are accurate: F independent of t and z; the χ₋₄ facts proved independently of the general Gauss theorem; the
    implementation independence of nanoda and con-*; the auditor's separate export; the OpenAI-free environment; nanoda as an
    independent checker.
- **F2, §5.6:** the reconciliation of 6888b248/124,635 with 5ca44ad5/124,639, verbatim.
- **F3, route 1:** `\path{<release>/scripts/check_manifest.sh}~\path{<clone>/lean/lake-manifest.json}`. Splitting it into two
  `\path` macros with a tie is fine.
- **F4, the dependency limitation:** "relative to Mathlib's official build cache at d13f23b", inserted.
- **No other changes.**

## Status

- TODO markers: 5 (1, the con-* authors, 10, the §2 read, 15).
- §6's P2 and Ingham re-run placeholders and the CT sentence wait for the cap-drop re-run queue, which is running.

# bb: diff-only check of paper v2.13 against v2.12 (0b582596)

*AI review by bb, NOT an operator read-back.* Fri 2026-10-30. Nothing was edited.

## Inputs

| File | md5 | Notes |
|---|---|---|
| main.tex (v2.13) | 6ff31211c96ea52a6cb4c0e74631ea1d | |
| main_v212_0b582596.tex | 0b58259694e8c33381b39319b6a9cac1 | |
| main.pdf | 20add0994c56a8b1f7373900eff5b4cb | not read |

**Method.** A word-level diff, read in full: 12 hunks.

## The lead's question: does the byte-identical export close the unhashed-tree gap? YES, for the main theorem's closure, relative to Mathlib's official build cache.

**Why.**
- A lean4export export holds the complete type and value of every constant reachable from its targets: Mathlib's definitions
  such as `completedLFunction`, PrimeNumberTheoremAnd's and rellich-kondrachov's, OpenAI's proof, and our chain.
- bb's 34-target export from the local `[local path] replay tools]` tree (whose `.lake/packages` were never hashed) is byte-identical to the
  runner's export from the fresh-pin build (5ca44ad5). So every constant in the main theorem's closure has identical content in
  both. Whatever the unhashed local checkouts contained, the part that matters equals the fresh-pin build.
- **It covers what the local checkers saw.** bb's earlier five-checker export (6888b248, 8 targets) comes from the same local
  environment, and its 124,635 records are a strict subset (+4 / −0 by name) of the 124,639. So everything the local checkers
  replayed is covered.

**The qualification.**
- The fresh build took Mathlib's oleans from the official cache at d13f23b, not from a from-source build. So the gap is closed
  relative to that cache. Trust in the cache remains a separate, stated item.
- **The writer has it right:** §4.2 names the cache in the same sentence, and trust item 3 now names the cache as the source
  of Mathlib's definitions.
- The claim is scoped to "the closure of the main theorem", which is correct. Nothing outside that closure enters the result.

**Verdict: §4.2, trust items 3 and 5, limitation 2 and the dependency item are accurate. No overclaim.** Limitation 2 is
appropriately candid: "closes this gap only in part … who reproduced the solution export byte for byte but not the kernel
verdicts".

## Hunk by hunk

All of the following are correct as written:
- §5.6 "What was run": past tense, the two kernel sets, and "verified the relayed results".
- The caveat, now in the past tense.
- **The §5.6 Results paragraph is bb's §8 text verbatim,** plus the citation to REVIEW_COMPARATOR_LAMBDA_CHI §§2–5.
- Trust item 5: "logs … relayed to the auditor, not inspected by it".
- Limitation 2.
- The §8 auditor bullet: "verified the relayed results … reproducing its solution export independently".
- Appendix A: the REVIEW_COMPARATOR_LAMBDA_CHI entry.
- E1 now names the script.

## Fixes

**F1 (abstract; bb's own wording, self-correction).** Old: `a sandboxed Comparator run against an independently written challenge accepts it.`

The challenge was written by another session of the same programme. That is *separate* from the solution's authors, not an
independent third party. This was bb's phrasing, in its message to the lead and in REVIEW_COMPARATOR_LAMBDA_CHI §7. New:
> a sandboxed Comparator run against a separately written challenge accepts it.

§5.6 already says "a separately written challenge". **Read §7's label in REVIEW_COMPARATOR_LAMBDA_CHI as "separately written"
too.**

Optional, since the abstract does not say who ran it: append "(made by another agent session; the auditor reproduced its
solution export byte for byte)".

**F2 (two export md5s and two counts, unexplained; §5.2 against §5.6).** §5.2 reports export 6888b248 with con-* "accepted
124635 declarations". §5.6 reports 5ca44ad5 with 124,639. A careful reader will see two different exports. Add to §5.6, after
"…is exactly the one replayed in \cref{sec:verification}.":
> (The replay of \cref{sec:verification} used an export of the same environment with fewer targets, md5 \lean{6888b248}; its
> $124{,}635$ declaration records are a subset of these $124{,}639$, the extra four being \lean{Nat.lor}, \lean{Nat.xor},
> \lean{String.mk} and an auxiliary proof, which Comparator exports as kernel primitives.)

**F3 (route 1, the check_manifest example; l. 503).** `scripts/check_manifest.sh lean/lake-manifest.json` mixes two
repositories. The script is in the release repository, but `lean/lake-manifest.json` is in the openai/math clone. New:
> for example with \path{<release>/scripts/check_manifest.sh <clone>/lean/lake-manifest.json}

The script takes the manifest path as its optional first argument, so this form works.

**F4 (dependency limitation, l. 630).** Old: `For the main theorem's closure this gap is closed by the byte-identical export of \cref{sec:comparator}.` New:
> For the main theorem's closure this gap is closed, relative to Mathlib's official build cache at \lean{d13f23b}, by the
> byte-identical export of \cref{sec:comparator}.

## Status

- After F1–F4 the text is consistent with REVIEW_COMPARATOR_LAMBDA_CHI (603fa0db).
- TODOs are unchanged: 1, the con-* authors, 10, the §2 read, 15.
- §6 is unchanged. Its P2 and Ingham sentences ("re-run … approved and queued") stay until the cap-drop re-runs report.

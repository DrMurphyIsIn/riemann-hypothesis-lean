# ELEM: a kernel-checked class number one theorem with no L-function, zeta function or zero-free theorem in its closure

Common brief, written by the lead on 2026-10-22. The user approved building under KT-ELEM v1 on 2026-10-22.

**Plan of record.** cn1/next/ELEM_SCOPE.md (md5 050cf878). §5 is KT-ELEM v1, the definition of done. §2 maps every
step to Lean. §3 is the finite sieve. §6 gives the tracks.

**Reviews.** cn1/next/REVIEW_ELEM.md (bb, with Add.1: PASS). Read ELEM_SCOPE §§0–6 and REVIEW_ELEM to EOF before
writing any Lean.

**Source.** The argument comes from twinheterodox/tenth-discriminant, file companions/elementary/proof.tex at commit
64694aae. Dated copies are in cn1/refs/elem_2026-10-22/. Two cited results are also there: Green v2 (Lemma 5.1)
and van Dijk v1.

**Licence.** The source repo has NO LICENSE. Formalize the ARGUMENT in our own words and code. Never copy its TeX, its
Python, or its sentences into any file. Credit at the point of use, per ELEM_SCOPE §4.5. The user has decided that the
companion is cited by repository, path and commit only; the handle is not named as an author.

**Status.** conjecture1_proved = False. This is not RH work.

## The project
- **Location.** elem/lean/, a Lake project.
- **Pins.** Lean v4.34.1, and Mathlib commit d13f23b723b8a846827a245b89c10fc7d3f11612 required DIRECTLY, never through openai/math.
- **Reuse the built packages.** Set packagesDir to the already-built package tree at [local replay tools]/.lake/packages,
  which has Mathlib d13f23b and its dependencies built. Never fetch or rebuild Mathlib.
- **Vendored modules.** CN1/Foundations/* and CN1/Finite/* are copied verbatim from
  [local path] (the public, reviewed tree). Keep their module names.
- **The statement.** CN1Challenges/ClassNumberOne.lean is copied unchanged from
  [local path] (md5 c162eee6).
- **New code** goes under ELEM/ with one module per step of ELEM_SCOPE §2.
- **Forbidden content.** No module under a K-b deny-list prefix may ever be imported: the LSeries, EulerProduct, ZetaAsymp,
  ZetaValues, DedekindZeta and ModularForms families, and ArithmeticFunction.LFunction. No `OAI` import. No CN1.Epstein,
  CN1.ChowlaSelberg, CN1.Numerics or CN1.Assembly.Positivity.

## Binding rules
- **Lean.** Every Lean or lake command runs ONLY through `ARDA_LEAN_SLOTS=1 leanlock <cmd>`. There is one slot,
  and other work shares it. Prefer `lake env lean <file>` on single modules for iteration.
- **Disk.** Run `df -g /` before builds. Stop if free space would go below 40 GB.
- **Waiting.** Poll your own DONE files, never with `while pgrep -f`. If you go idle waiting on a background job, say which file
  you are waiting for.
- **No shortcuts.** No sorry, admit or native_decide, and no new axiom, in anything you report as done. Never weaken a statement
  to make it compile. If a constant from the source fails under formalization, STOP and report: that is KILL clause (8). Never
  patch a constant silently.
- **Verify before claiming.** Every theorem you report as done must have its `#print axioms` output (standard three only) in
  your progress file. Remember that `#print axioms` reads a cache; the final audit will be closure-based.
- **Hygiene.** No emoji. Run `chown -R [owner]:staff` on everything you write. Compute every md5 with `md5 -q` in its own
  step before quoting it.
- **Nothing public.** Nothing is pushed, posted or committed to any public repository. All work stays in elem/.

## Reporting
Each track writes elem/<TRACK>/progress.md as it goes, and elem/<TRACK>/DONE at the end. DONE lists:
- the modules, with md5s;
- the main theorem names, with their exact statements;
- the axioms output;
- any deviation from ELEM_SCOPE, with its reason.

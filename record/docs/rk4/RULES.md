# Rules for every rk4 track (read first; they bind)

Context: round RK-4 (2026-11-07), started on the user's request for another honest attempt on RH. Read
rk4/PLAN.md first. CORE.md v18.4 (closure rule (i)–(v); the (Sign source over Z) line with its SQ-1 and SQ-2 sentences)
and KT_INDEX.md v.16 govern. The record's closed obstructions you must check against before proposing anything: NIP-1 Theorem N1
(state/covariance sign sources = window positivity), the canonical-height mirror (SQ-2: product formula cancels the prime side),
sq1 Lemma W (R has infinite rank) and Lemma H (Hecke algebras), KT1/KT39 (collapse, equivalence), KT73 (KT-SYN), (Precision),
(Phase), (Reach), AH. Grep the internal tree (KT_INDEX.md, CORE.md, synthesis/, the round memos) before every proposal. Nothing is progress
on RH unless a kill test is passed; conjecture1_proved = False. Positive mindset: attempt a way around every obstruction, with
rigour unchanged.

Labels: PROVED (argument written here, unaudited); CITED-READ (read at source this session, location given); CITED-RECORD
(file:line in the internal tree or [local engine dir]); COMPUTED (floating/mpmath, uncertified); CERTIFIED (python-flint Arb balls, both
sides of every inequality); KERNEL-CHECKED (Lean kernel + nanoda, standard axioms only); FROM MEMORY (never load-bearing).

Pre-registration: before any computation that decides something, write PREREG.md in your directory with the predictions and
what would falsify them; give its md5 in your report. Never change it afterwards (add PREREG_AMEND.md if needed).

Write ONLY in your own directory rk4/<track>/ . Read anything.
No git commits in other repos, no pushes, no public posts, never `git stash`. Do not edit CORE.md, KT_INDEX.md or any memo
outside your directory: propose edits as a file in your directory.

Compute: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1; at most 4 worker processes; python-flint venv:
[local Python] (flint 0.9.0). Long runs: background with a DONE file; never `pgrep -f` waiters.
Lean: only as `ARDA_LEAN_SLOTS=1 leanlock <lake/lean command>`; never run lake on a shared packagesDir --
use a project with its own .lake (an APFS clone `cp -cR` of an already-built project such as
rec1/kr_build is fine; do not modify kr_build itself). `lake` commands are not read-only. An empty export passes a kernel
vacuously: check export size and run a must-reject control for every kernel claim. `#print axioms` output must be a subset of
[propext, Classical.choice, Quot.sound]; `native_decide` is forbidden.
Telperion: research code at [Telperion checkout] (PYTHONPATH=src), emitters src/telperion/emit_*.py. Do not modify it
(no track in this round modifies Telperion).

Do not dispatch subagents. Report ONCE when done, <= 15 lines: memo path + md5, verdict, what was certified/kernel-checked, what
failed or is open, cost used. The memo itself carries all detail. If blocked, report the blocker once and stop.

ORTH-1 lessons (bind here):
- Your lead file PREREG_LEAD.md states the class and a first test that a SUCCESSFUL source would PASS and a failed one would
  FAIL; a question that every candidate answers the same way decides nothing (ORTH-1's convex gate G-C was vacuous).
- PREREG.md (with the hypotheses of any sub-class you intend to close) must be written BEFORE any reasoning you report as the
  result and before any deciding computation; the lead checks file mtimes. Hypotheses written afterwards close nothing.
- Keep a pre-edit copy (NAME_<md5>.md) of any memo before editing it after a report.
- Score against KT-RK4 (PLAN.md §4) only. CORE v18.4 adds (Derived sign lost): say which of its (i)/(ii) you avoid and why.
- Kill any interactive process you start (gp, python REPL) before reporting.

## Added 2026-11-07 (after bb found the I_s sinh/cosh error in m0_lib.py:105–108)
- **Closed forms in code need a quadrature regression test.** Every closed-form transform, integral or kernel used in a
  certificate (for example ∫φe^{sx}, φ̂, autocorrelations or pole terms) must have a test that compares it with direct numerical
  integration of the DEFINING expression. The test covers at least 3 parameter points, including small L where the terms do not
  cancel. Keep the test file next to the library, and quote it in the memo. A certificate whose closed forms have no such test is
  not CERTIFIED.
- **Shared libraries.** Any track that imports another track's library must re-run that library's regression tests and quote the
  result.

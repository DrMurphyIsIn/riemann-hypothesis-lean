# Rules for every sq1 track (read first; they bind)

Context: round SQ-1 (2026-11-05), started at the user's request (2026-11-05): build a construction supplying what CORE v18.1's (Sign source over Z)
line says would still escape, plus the preconditions of next1104/he Theorem T. Read sq1/PLAN.md first (it holds the
targets (α)(β)(γ), (W1)–(W4) and the draft kill test KT-SQ1 v1). CORE.md (v18.1; closure rule now incl. (iii) Weng control, (iv)
within-family counterfeits, (v) lift blindness) and KT_INDEX.md govern. Nothing is progress on RH unless a kill test is passed;
conjecture1_proved = False. Positive mindset: attempt a way around every obstruction, with rigour unchanged.

Labels: PROVED (argument written here, unaudited); CITED-READ (read at source this session, location given); CITED-RECORD
(file:line in the internal tree or [local engine dir]); COMPUTED (floating/mpmath, uncertified); CERTIFIED (python-flint Arb balls, both
sides of every inequality); KERNEL-CHECKED (Lean kernel + nanoda, standard axioms only); FROM MEMORY (never load-bearing).

Pre-registration: before any computation that decides something, write PREREG.md in your directory with the predictions and
what would falsify them; give its md5 in your report. Never change it afterwards (add PREREG_AMEND.md if needed).

Write ONLY in your own directory sq1/<track>/ (track telp: also its own new Telperion worktree). Read anything.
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
(track modp works in its own worktree).

Do not dispatch subagents. Report ONCE when done, <= 15 lines: memo path + md5, verdict, what was certified/kernel-checked, what
failed or is open, cost used. The memo itself carries all detail. If blocked, report the blocker once and stop.

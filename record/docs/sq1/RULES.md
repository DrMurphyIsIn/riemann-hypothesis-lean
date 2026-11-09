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
what would falsify them. Never change it afterwards (add PREREG_AMEND.md if needed).

[internal operating detail omitted from this copy]
Kernel claims: An empty export passes a kernel
vacuously: check export size and run a must-reject control for every kernel claim. `#print axioms` output must be a subset of
[propext, Classical.choice, Quot.sound]; `native_decide` is forbidden.
[internal operating detail omitted from this copy]

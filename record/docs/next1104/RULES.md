# Rules for every next1104 track (read first; they bind)

Context: the RH programme's 4 Nov review (inputs
review_1104/{AUDIT,SCOUT,DYSON,EXOTIC}.md). The user approved all eight ranked next steps.
CORE.md (the internal tree, latest version) and KT_INDEX.md are the governing documents; the closure rule is CORE.md:40-44.
Nothing is progress on RH unless it passes a kill test; conjecture1_proved = False. Positive mindset: attempt a way around every
obstruction, with rigour unchanged.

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

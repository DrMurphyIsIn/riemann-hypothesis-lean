# Rules for every sq2 track (read first; they bind)

Context: round SQ-2 (2026-11-05), started at the user's request (2026-11-05): BUILD the target SQ-1 made precise (CORE v18.2, (Sign source
over Z), SQ-1 sentence; gate sq1/GATE_SQ1.md f8b35849): a pairing defined from the primes, of finite rank at each level, converging
pointwise to −R, with an archimedean part fixed by the geometry and the right sign. Read sq2/PLAN.md first. KT81
(KT-SQ1 v2.1, sq1/PLAN.md §3) applies by reference, with the SQ-2 items in PLAN §3. CORE.md v18.2 (closure rule incl. (iii)–(v))
and KT_INDEX.md v.15 govern. Nothing is progress on RH unless a kill test is passed; conjecture1_proved = False. Positive mindset:
attempt a way around every obstruction, with rigour unchanged. Track telp's kernel-checked witness (sq1/telp/out/t3_instance.json)
and SQ-1's memos (sq1/{growth,tower,habiro,rr}/MEMO.md) are inputs.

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

# Rules for every orth2 track (read first; they bind)

Context: round ORTH-2 (2026-11-05), started on the user's word (asking, a second time, for another creative orthogonal assault at the wall). Read
orth2/PLAN.md first. CORE.md v18.4 (closure rule (i)–(v); the (Sign source over Z) line with its SQ-1 and SQ-2 sentences)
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

[internal operating detail omitted from this copy]
Kernel claims: an empty export passes a kernel
vacuously: check export size and run a must-reject control for every kernel claim. `#print axioms` output must be a subset of
[propext, Classical.choice, Quot.sound]; `native_decide` is forbidden.
Telperion: no track in this round modifies it.

[internal operating detail omitted from this copy]

ORTH-1 lessons (bind here):
- Your lead file PREREG_LEAD.md states the class and a first test that a SUCCESSFUL source would PASS and a failed one would
  FAIL; a question that every candidate answers the same way decides nothing (ORTH-1's convex gate G-C was vacuous).
- PREREG.md (with the hypotheses of any sub-class you intend to close) must be written BEFORE any reasoning you report as the
  result and before any deciding computation; the lead checks file mtimes. Hypotheses written afterwards close nothing.
- Keep a pre-edit copy (NAME_<md5>.md) of any memo before editing it after a report.
- Score against KT-ORTH2 (PLAN.md §3) only. CORE v18.4 adds (Derived sign lost): say which of its (i)/(ii) you avoid and why.
- [internal operating detail omitted from this copy]

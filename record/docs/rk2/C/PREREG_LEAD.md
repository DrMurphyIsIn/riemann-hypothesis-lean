# RK-2 track C: the kernel-checked package (lead, 2026-11-06; PLAN §1 C; KT-RK2 IN FORCE).

Goal. Extend RK-1's Telperion/Lean phase (rk1/lean/: Assembly_K{20,23,3,4}_L1.lean, controls, nanoda; bb REVIEW_RK1 5c85672a
PASS) from L = 1.0 to EVERY certified cell of rk1/MEMO.md's table (19 cells), as a release candidate.
Per cell: Gram block KERNEL (interval_gram_inertia / psd_form) on outward-rounded rational boxes from certificate.json; scalar
margins via enclosure/bracket emitters where a shape exists, else named hypotheses matching the ARB values (as rk1's hD/hC);
axioms ⊆ {propext, Classical.choice, Quot.sound}; no native_decide; Lean kernel + nanoda 37cb87b7; planted-digit must-reject
(absent digit in a literal occurring ONCE; fails at def_eq) and forged-certificate control per FIELD; export size non-trivial.
Output: rk2/C/package/ (Lean sources, MANIFEST with md5s, a per-cell trust-class table KERNEL/TPSD/ARB/named-hypothesis, README
draft); a list of which named hypotheses could be discharged by an existing emitter and which need a new emitter shape.
Build only in a copy of an already-built project. Do not modify [Telperion checkout].
PREREG.md first (predicted pass/fail per cell; which hyps stay named), md5 to the lead before the first build.

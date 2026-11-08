# RK-2 track B: the minimal-pair calibration instrument (lead, 2026-11-06; PLAN §1 B; KT-RK2 IN FORCE). Do not edit.

Goal. Turn RK-1's cleanest calibration into a reusable instrument: pairs (ζ_K, E_Q) with the SAME Γ-factor, conductor, pole and
normalisation, differing only in the prime side (E_Q = Epstein zeta of a single form class Q of discriminant D, no Euler product
when h(D) ≥ 2), one RH-true (believed; GRH for ζ_K) and one with a CERTIFIED off-line zero.
Base pair: (ζ_{ℚ(√−5)}, EP5 = Epstein of m² + 5n²) (rk1/MEMO.md E1/E2; next1104/cal). Add pairs from next1104/cal and the
literature where an Epstein zeta of a single class has an Arb-certified off-line zero (h(D) = 2, 3: D = −20, −24, −40, −23, …);
certify any new off-line zero yourself (Arb, isolated by argument principle / sign change of a real function on the line pair).
Deliverables.
(1) pairs.json: each pair's data (forms, D, h, the certified off-line zero with its enclosure and source).
(2) minimal_pair.py: given a mechanism callable that returns PASS/FAIL + the failing step for an L-function datum, runs it on
every pair and reports per pair; ships with two reference mechanisms: RK-1's window certificate (must PASS ζ_K and REFUSE E_Q at
or below E_Q's crossing, through the margin) and a NULL mechanism that always passes (must be flagged "blind: passes both").
(3) A proposed closure-rule clause (vi) text for CORE, for the user's word: "(vi) [minimal pair] run on each minimal pair it passes
ζ_K and fails E_Q, and its failing step is attributable to the prime side (Euler product), not to Γ, conductor or pole".
Failing control (KT 6′(b)): the NULL mechanism must be flagged blind; RK-1's certificate run on E_Q ABOVE its crossing must be
REFUSED (soundness). Arb for every number; labels; PREREG.md first, md5 to the lead before the first deciding run.

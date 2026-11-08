# RK-2 track A1 (numerics): the lead's pre-registered goals (2026-11-06; PLAN 7dba0289 §1 A1; KT-RK2 IN FORCE). Do not edit.
# A0 is final and bb-CONFIRMED (A/MEMO.md 8195263e; REVIEW_RK2_A0 da87f008). Your own PREREG_A1.md first, md5 to the lead BEFORE any run.

Goal. Certified per-field windows across the conductor family, measured against A0's laws.
Family (cost rule; report anything skipped as NOT-RUN): the 9 class-number-1 fields; the h ≤ 3 fields with |D| ≤ 10⁴; a log-spaced
sample of fundamental D up to |D| ≈ 10⁸ that INCLUDES the least-split-prime record holders from rk2/lsp/lsp_out.txt (exact,
|D| ≤ 10⁹: split records e.g. D = −656755 (p = 79), −35230603 (83), −80149435 (89), −154962808 (97), −269497867 (107)) and, for
contrast, fields of similar |D| whose least split prime is 2 or 3.
Per field: the largest certified window L_K (bisection on L with RK-1's rk_fz pipeline, ONE joint Schur bound on P^K, Arb), and
c_K(L) at fixed L ∈ {1.0, 1.5, 2.0}.
Registered tests (failable by success; each has a failing control):
(T1) Theorem C sits BELOW every certified cell: L_K ≥ L_cert^C(D) wherever Theorem C applies (ℓ > its vacuity threshold). A cell
     with L_K < L_cert^C(D) means a bug in Theorem C or in the pipeline: STOP and report. Control: EP5 / the F_t counterfeit must
     NOT certify above their crossings.
(T2) Corollary O′ link (lead's prediction): fields whose least split prime p_s(D) is large sit near the class ceiling
     L_K ≈ L_ceil(ℓ); fields with a small split prime certify further. Register the predicted relation (e.g. L_K vs ½ log p_s(D)) and
     its falsifier BEFORE running.
(T3) STOP rule (A0 memo §7 / plan A2): if any certified L_K reaches Theorem D's L_det(D, η) for some η in the regime registered
     beforehand, STOP and report to the lead immediately, claiming nothing. Such a hit is a PER-FIELD numerical statement (it fails
     KT-RK2 item 2, uniformity) and goes to the user first.
Fit: c_K(L) against (ℓ = log|D|, L); state the fitted law with uncertainty, labelled COMPUTED; the certified cells are CERTIFIED.

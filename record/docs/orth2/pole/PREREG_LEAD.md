# pole: the lead's pre-registered class and first tests (2026-11-05; PLAN.md §1). Do not edit; your own PREREG.md adds predictions.

Background (CITED-RECORD): CORE v18.4 (Derived sign lost) (ii); bb REVIEW_SYN2_WITNESSES a35bc2de addendum (W-2). Suzuki's K_θ
(1907.07302 (1.10)–(1.13)) has Euler-product coefficients λ_θ(n) ≥ 0, and g_θ(x)e^{x/2} = L^{−1}[π^θ e^{−θψ(s/2+1)} e^{−2θ/(s−1)}].
The Γ(s/2+1)-part alone is positive at 3/5, 13/20 and 1 (bb CERTIFIED); K_2 < 0 before log 2 comes from the pole factor.

The lead's starting observations. Both are HEURISTIC; the track proves or refutes them, and neither may be assumed.
- (h1) ψ(s/2+1) − ψ(1) is a Bernstein function on (0,∞), so exp(−θ(ψ(s/2+1) − ψ(1))) is completely monotone and the Γ-part
  kernel g^Γ_θ is a positive measure on [0,∞), for every θ > 0.
- (h2) Removing the pole on the Dirichlet side subtracts the mean density (Λ(n) minus the continuous density 1, i.e. ψ(x) − x),
  so the coefficients become signed: a possible "conservation of sign" between the pole and the coefficients.

Class P (under test): kernels built from exp(−c·F′/F) with F = ξ or a K1-fixed modification, with the pole factor treated in a
K1-fixed way:
- (P1) drop the pole factor: Γ-part only, with or without the Euler-product shifts;
- (P2) keep it, but as a finite-rank (pole-plane) correction of a positive kernel;
- (P3) remove the pole from ζ ((s−1)ζ(s), the eta function (1 − 2^{1−s})ζ(s), or another K1-fixed choice), so the coefficients
  change.

First test T-P1 (failable by success). Exhibit a K1-fixed kernel 𝒦 in class P with all three of:
- (a) a positivity of 𝒦, PROVED or CERTIFIED (entrywise, or as an operator in a stated sense);
- (b) a PROVED implication "that positivity, for every t or every window ⇒ a statement constraining ζ's zeros beyond the verified
  height AND beyond the classical zero-free region (RH, or a strictly better region)";
- (c) failure on DH at a named step.

A successful source passes all three. A positive but zero-blind kernel fails (b), and the memo must say exactly why, e.g. Perron
positivity sees only the real leading eigenvalue, or the zeros sit in a different kernel.

Second test T-P2 (the conservation test, can fail either way). For each K1-fixed pole removal in P3, PROVE or REFUTE that the
coefficient sequence of the resulting exp(−c·(log F)′) is sign-changing. CERTIFY the first negative coefficient where one exists,
and say which choice (if any) keeps non-negative coefficients.

Calibration: closure rule (i)–(v): DH, EP5, W, W_T (say where the λ ≥ 0 step and the pole enter for each, or why it is undefined,
F6). Say which of (Derived sign lost) (i)/(ii) the construction avoids, BY PROOF (KT-ORTH2 item 4′).

# PREREG_AMEND (2026-11-05, written before scripts/qab_run.py was run; PREREG.md e8881b36 unchanged)

A1. P1(c), Euler factor: the correct closed form (to be PROVED in the memo by the CRT/Ramanujan-sum derivation) is
    ℓ_n(χ) = −φ(n)^{−1} Re[ τ(χ_0) · L(1, χ̄_0) · Π_{p | n, p ∤ f} (1 − χ_0(p)) ],
    i.e. (1 − χ_0(p)), not (1 − χ̄_0(p)), beside L(1, χ̄_0). The content of P1(c) (a linear combination of the special values L(1,χ)
    with posited coefficients μ̂) is unchanged; the script checks the corrected form numerically (CERTIFIED balls overlap) at
    (f, n) = (5,5), (5,10), (5,25), (5,50), (12,12), (7,7), (7,21), (9,9).

A2. P2(b), the Haar kernel: for every level e the all-ones vector is in the kernel of the design (Σ_a 2 log|Φ_d(ζ_e^a)| = log|N(Φ_d(ζ_e))|
    = 0 on non-pp rows, exact). The per-level unknowns are therefore the mean-zero part of μ_e (one column dropped); this is an exact
    reparametrisation, not a relaxation. Consequently the levels e ∈ {1,2,3,4,6} (φ(e) ≤ 2: unit group finite) are entirely Z-rows
    (exact zeros for every S), which P2(a) did not list; the Z-floor prediction (≥ 0.05) is unchanged.

A3. P2, exactness checks added (no change to predictions): Res(Φ_d, Φ_e) computed exactly (fmpz_poly.resultant) on the window to confirm
    |Res| = 1 exactly on non-pp rows and = p^{φ(min)} on pp rows (Apostol 1970, FROM MEMORY; the window instance is then PROVED).

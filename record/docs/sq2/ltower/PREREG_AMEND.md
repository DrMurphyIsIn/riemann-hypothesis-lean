# PREREG amendment 1 (2026-11-05, written before the floor computation; PREREG.md unchanged)

Reason: PLAN v2.1 T3 asks which form the construction is compared with (full idele-class form, or the norm-only restriction R_K),
and S4 asks for the EP5 target on ℤ[√−5] (End(E) only, principal form m² + 5n²), whose prime side is norm-indexed (EP5 has no
ideal structure: its comb is b(n) from −Z'/Z, Z(s) = Σ_{(m,k)≠0} (m² + 5k²)^{−s}, Z5 §5.1 definition of R_F). PREREG P2/P6 use the
ideal-indexed comb; this amendment adds the NORM-INDEXED comb as a second target so that EP5 and ζ_K are tested in the same way.

A1 (norm-indexed targets). T^norm(α, β) := b(N(β)/N(α)) · (N(β)/N(α))^{−1/2} when N(α) | N(β) (or the reverse), where b(n) are the
   log-derivative coefficients: for ζ_K, b(p^m) = 2 log p (p split), 2 log p·[m even] (p inert), log p (p ramified), 0 off prime
   powers; for EP5, b(n) from a(n) log n = Σ_{d|n} b(d) a(n/d) with a(n) = r(n)/2, r(n) = #{(m,k) ∈ ℤ² : m² + 5k² = n} (exact,
   rational combinations of log p). Entries used: α = 1, β = ±s with s ∈ {2, 3, 4, 5, 6} (norms y = s² = 4, 9, 16, 25, 36; these real
   elements exist in ℤ[i], ℤ[ω], ℤ[√−5]).
A2 (prediction, divisor towers (A)–(E) with divisor classes, every level, every parameter choice). The symmetrised entries
   (G_N(1, s) + G_N(1, −s))/2 equal the pole-plane value P(y) = a/s + b(s + 1/s) + c s, a space of dimension 2 on these entries
   (span{1/s, s}); with 5 norms there is a rational annihilator w (Σ w_y/s_y = Σ w_y s_y = 0, exact) and the floor
   max|G_N − T^norm| ≥ |Σ_y w_y T^norm_y| / Σ_y |w_y| > 0, CERTIFIED (Arb ball for the right side; exact rationals for w).
   Predicted: floor > 0 for ζ_{ℚ(i)}, ζ_{ℚ(√−3)}, ζ_{ℚ(√−5)} (norm-indexed) AND for EP5. So on ℚ(√−5) the End(E)-only construction
   FAILS at step (iii) (convergence) on the EP5 target, and fails at the same step on ζ_{ℚ(√−5)}: no separation (calibration fact).
   Falsified if any of the four floors is 0 (then the norm-indexed comb would lie in the pole plane on that window).
A3 (what is NOT claimed). For the codimension-k graph tower the norm-indexed floor is not certified (its model is not killed by
   symmetrisation); only the ideal-indexed floor (PREREG P2, (log 5)/12, uniform in k) is claimed for it, and S2 already fails there.
A4 (COMPUTED only, illustration). A Chebyshev (min–max) best fit of the full 4-parameter model on all β with N(β) ≤ 50 in ℤ[i],
   both targets, via scipy linprog; no certification, not load-bearing.

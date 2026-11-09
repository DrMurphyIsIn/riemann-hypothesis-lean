# Gate 0, P3: flow-averaged Weil positivity (2026-10-11)

`conjecture1_proved = False`. Labels: **[alg]** algebra, not proved; **[cit]** cited; **[num]** float64/mpmath check, not Arb, not Lean.

## Verdict: NO-GO. (A) and (B) both survive the refutation attempt; (A) holds in a sharper form.

- **(A) sharpened [alg].** For an off-line pair and any kernel k ≥ 0 on [0, ε], the averaged term equals, to leading order in the support L, the term at the barycentre time t̄ = ∫tk/∫k. It goes negative for some g exactly when 2δ² > t̄. Averaging is therefore no better than one time slice. Positivity for all g forces 2δ² ≤ t̄ ≤ ε for every off-line zero, which is Λ ≤ ε in pair form: the Rodgers–Tao-hard direction.
- **(B) [alg + cit].** No exact representation of H_t with t ≠ 0 has a prime-indexed side. For t < 0 the weights are non-multiplicative, the log-derivative coefficients are nonzero off prime powers (n = 6), and each n gets its own shifted gamma factor. For t > 0, H_t is a Gaussian average of ξ along horizontal lines through the critical strip, and every termwise expansion diverges.

## 0. Conventions

- **Zero side.** ĝ(z) = ∫ g e^{izu}, h(z) = ĝ(z)·conj ĝ(conj z), W = Σ_ρ h(t_ρ), ρ = 1/2 + i t_ρ (horizon.md §0).
- **Quadruple.** 1/2 ± δ ± iγ gives Off = 2(|C₊|² − |S₊|²) + 2(|C₋|² − |S₋|²), with C± = ∫ g e^{±iγu} cosh(δu) and S± = ∫ g e^{±iγu} sinh(δu). This follows from ĝ(γ ∓ iδ) = C₊ ± S₊ **[alg]**.
- **Flow.** z = 2t_ρ. The factor (z − 2γ)² + 4δ² − 2t solves ∂_t H = −∂_z²H **[alg]**, so δ(t)² = δ² − t/2 and collision is at t_c = 2δ², the project's converter.

## 1. Explicit formula for t < 0

- **Gaussian convolution [cit].** With c = −t, H_{−c}(z) = (4πc)^{−1/2} ∫ e^{−ω²/4c} H₀(z+ω) dω is kernel-checked as `DBNGaussConv.H_neg_eq_gauss` (examples/dbn/lean/DBNGaussConv.lean:128).
- **Termwise [alg].** Let s = 1/2 + iz/2 and G = ½s(s−1)π^{−s/2}Γ(s/2). For Re s > 1, completing the square and shifting the contour (no poles crossed) gives

      8 H_{−c}(z) = Σ_n e^{−c log²n/4} n^{−s} G̃_c(s + (c/2) log n),   G̃_c = Gaussian average of G.

  The weight is Dobner's **[cit, arXiv:2005.05142 per brief, not re-read]**. The gamma factor sits at an n-dependent point; via Stirling this is the height-dependent shift of Rodgers–Tao and Polymath15 **[cit]**.
- **What replaces Λ(n) [alg + num].** Take a_n = e^{−c log²n/4}. Then a_{mn} = a_m a_n e^{−(c/2) log m log n}, which is not multiplicative even for coprime m, n. Define Λ_c by Λ_c ∗ a = a·log. Then Λ_c(p) = a_p log p, but

      Λ_c(6) = log 6 · a₂a₃ (e^{−(c/2) log 2 log 3} − 1) < 0.

  At c = 0.1 this matches the recursion to 30 digits **[num]**. Λ_c(10) and Λ_c(12) are also nonzero. The support is not the prime powers, and even this ignores the n-dependent gamma shift.

## 2. Check of (A)

**Through collision [alg].** With q = δ(t)², the pair term P_g(q) = h(γ + i√q) + h(γ − i√q) = 2 Σ (−1)ⁿ h^{(2n)}(γ) qⁿ/(2n)! is real-entire in q. It is indefinite for q > 0 and equals |ĝ(γ+η)|² + |ĝ(γ−η)|² ≥ 0 at q = −η². Collision is not a singularity.

**Test functions [alg].** Take g = e^{−iγu}φ with φ real and odd. Then C₊ ≡ 0 and P = −2σ_φ(q), where σ_φ = (∫ φ sinh(√q u))² = q m₁²(1 + O(qL²)) and m₁ = ∫ uφ. S₊ does not depend on γ, and the −γ partner is O((γL)^{−N}). So for γL ≫ 1, which covers all γ > 3·10¹² that verified RH still allows:

1. **k ≥ 0 and 2δ² ≥ ε.** σ_φ > 0 throughout, so ∫k·Off < 0 for every k ≢ 0. This holds for every L.
2. **k ≥ 0, small L.** The averaged term is m₁²·∫k·(t̄ − 2δ²)·(1 + O(L²)). It is negative exactly when 2δ² > t̄.
3. **k ≤ 0.** Take φ even and positive, so S₊ ≡ 0 and the averaged term is 2∫k C₊² < 0.
4. **Signed k (sketch).** Even φ force ∫k ≥ 0 and odd φ force ∫k(t − 2δ²) ≥ 0. If ∫k = 0, higher orders kill the t-moments of k, so k = 0.

**Answer to task (2).** No kernel on [0, ε] makes the averaged quadruple term nonnegative for all γ and all δ with 2δ² > ε.

**Numerics [num].** Setup: L = 1/2, ε = 0.1, uniform k (t̄ = 0.05), φ = u(1 − 4u²)³, full quadruple.

| δ | 2δ² | γ = 14.13 | γ = 1000 |
|---|---|---|---|
| 0.05 | 0.005 | +7.7e−6 | +7.3e−6 |
| 0.10 | 0.020 | +5.3e−6 | +4.8e−6 |
| 0.20 | 0.080 | −4.4e−6 | −4.8e−6 |
| 0.30 | 0.180 | −2.1e−5 | −2.1e−5 |

The δ = 0.2 pair collides inside the window yet stays negative, so t̄ decides, not t_c. The δ-ratios match t̄ − 2δ² to within 8%. Even φ with k = −1 gives −0.42 in every case.

## 3. Check of (B), t > 0

- **Exact identity [alg + num].** H_t(z) = (4πt)^{−1/2} ∫ e^{−ω²/4t} H₀(z + iω) dω. Proof: ∫ e^{−ω²/4t − ωu} dω = √(4πt) e^{tu²}, with Fubini justified by Φ's doubly-exponential decay. The two sides agree to 22 digits at z = 10, t = 0.2 **[num]**. In s this averages ξ over s − ω/2 for all real ω.
- **No prime side [alg].**
  - The average crosses −η < Re s < 1 + η, where neither ζ's Dirichlet series nor its reflection converges.
  - Termwise, e^{−t∂_z²} sends n^{−s} to e^{(t/4) log²n} n^{−s}, and that series diverges for every s.
  - Polymath15's b_n^t = exp((t/4) log²n) appears only in a truncated approximate functional equation, N ≈ √(x/4π) **[cit]**.
  - The theta series for Φ gives the non-multiplicative weight e^{t((1/2) log n + (1/4) log π)²}, coupled to the integration variable.
  - Root cause: Λ comes from the log of a product, and log does not distribute over a superposition of ξ's.
- **Continuing F_c to c < 0 [alg].** This gives only the rotated average ∫ e^{−ω²/4|c|} ζ(s + ω/2) dω. It is defined up to a pole residue and has no series.
- **Gonek–Hughes–Keating [cit + alg].** e^{−t∂²}(P_X Z_X) ≠ P_X e^{−t∂²} Z_X **[cit, Duke 2007]**. Leibniz cross terms mix prime sums with zero derivatives, so a prime side appears only perturbatively, on top of the GHK error term.

## 4. What remains

**Zero dynamics [alg].** ż_j = 2 Σ_{k≠j} 1/(z_j − z_k) gives

    dW/dt at t = 0 = (1/4) Σ_{j≠k} (h′(t_j) − h′(t_k))/(t_j − t_k).

This is a pair-correlation functional with no sign. Its prime side needs Hardy–Littlewood input, which is unavailable unconditionally. P3 is closed; any gain must come at t = 0 through P1 or P2.

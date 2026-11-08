# V2 PREREG amendment 1 (written after PREREG eedff720 and its md5 report, BEFORE any deciding run; no run has been made)

Reason: while preparing D1, I found an at-source construction that turns PLAN_II P-3's quantifier order ("∃ one admissible
companion configuration cancelling EVERY detector in the class") into a checkable barrier for V2's class (R2). Nothing in PREREG
is changed; this adds one deciding run and one prediction.

- **Source (CITED-READ).** Andersson thesis, Proposition 2 and its Lemma (wall3/P/refs/andersson_thesis.txt :1435–1500, printed
  pp. 43–44): for 0 < a ≤ b < 2π there is C = C(a, b) > 0 with
  |Σ_{k=−n}^{n} (1 + ik/n)^{−nx}| ≪ e^{−Cn} for every x ∈ [a, b].
  This is a pure power sum (b_k = 1, |z_0| = 1 = max|z_k|) that is exponentially small on a whole proportional range of exponents.
- **Mapping to companions (to be PROVED in the memo).**
  - With A := κ + η₀ and s₀ = 1 + κ + iγ₀, the zeros ρ_k := s₀ − A(1 + ik/n), k = −n…n, give z_k = 1/(s₀ − ρ_k) = A^{−1}(1 + ik/n)^{−1}.
  - These are the target (k = 0) plus 2n companions at the SAME real part β₀ = 1 − η₀, on a vertical segment of length 2A with
    spacing A/n: a vertical progression ("bow" segment), with FE quartets added by symmetry.
  - Then Σ_k z_k^ν = A^{−ν} Σ_k (1 + ik/n)^{−ν}: exponentially small for every ν ∈ [an, bn].
  - So for every (R2) detector with Turán range [m + 1, m + n′] ⊂ [an, bn] (that is, μ = m/n′ with [μ, μ + 1] ⊂ (0, 2π) after
    rescaling), this ONE configuration cancels the near-sum signal to e^{−Cn}·A^{−ν}.
- **Admissibility (KT 0b).** The spacing A/n must respect the proved local count n(r, 1 + it) ≤ r(2 log T − 1) + 4 (Bellotti
  2405.12545 Lemma 2.1) and N(T + 1) − N(T) bounds. So n ≤ c·A·log T, giving e^{−Cn} = T^{−c′(1−σ)}: the cost is two-sided.
- **D3 (new deciding run, CERTIFIED: finite sums in Arb).**
  - Compute M_n(μ) := max_{ν ∈ [⌈μn⌉+1, ⌈(μ+1)n⌉]} |Σ_{k=−n}^{n} (1 + ik/n)^{−ν}| for n ∈ {10, 20, 40, 80, 160} and
    μ ∈ {0.5, 1, 2, 3, 4}.
  - Report C_emp(μ) := −log M_n(μ)/n at the largest n, and the admissible n(T) at T ∈ {10²⁰, 10¹⁰⁰, 10¹⁰⁰⁰} with η₀ = c/log log T.
- **Prediction D3.**
  - M_n(μ) decays exponentially in n for every μ with μ + 1 < 2π, with C_emp(μ) ∈ [0.05, 3]. P = 0.75.
  - For μ + 1 ≥ 2π the decay may fail: it is not predicted, and is reported as found.
  - Turán's guaranteed factor F = 1.007(n′/(4e(m + n′)))^{n′} with n′ = 2n + 1 lies below M_n(μ) at every computed point (a
    consistency check with Turán's theorem). FAIL if violated (a transcription error).
- **Consequence registered.** If D3 holds, the T^{c(1−σ)} cost of (R2) at σ = 1 − c/log log T is a BARRIER (an admissible
  configuration attains it up to the constant). It is not merely a loss in Turán's theorem.
- Budget unchanged (≤ 1 CPU-h).

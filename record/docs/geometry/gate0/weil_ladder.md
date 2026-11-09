# Gate 0: Weil-positivity ladder (P1), 2026-10-11

`conjecture1_proved = False`. Every number below is **numerical, not proved**. Nothing is Arb-certified end to end and nothing is kernel-checked. A restricted-class minimum is an **upper bound** on the true infimum, so positivity in a finite class proves nothing.

**VERDICT: FLOOR (a zero-sum floor, not a prime-step floor). DH diagnostic: Davenport-Heilbronn passes every rung up to L ≈ 1.86 and fails only through a test at frequency ≈ 85.7, its first off-line zero.**

- **No archimedean mechanism.** At the minimiser the arch-plus-pole part is positive and grows from 1.2e-3 (L = 0.36) to 0.17 (L = 2). The p = 2 term, helped by p = 3, cancels it almost exactly. The residual is the zero sum Σ|ĝ(γ)|²: the first 300 zeros recover 88–98% of λ_min at every L.
- **No collapse at prime entries.** A new prime contributes exactly 0 at entry, since f_e vanishes at the edge of supp f, and stays tiny. The decay rate of λ_min is continuous through log 2/2, log 3/2 and log 5/2.
- **The margin goes to 0 super-exponentially but stays positive.** λ_min ≈ exp(−(60–80)L²) on the converged range L ≤ 1: 4.3e-20 at L = 0.85, 6.3e-30 at L = 1, below float64 resolution from L ≈ 0.70. For L ≥ 1.2 the class minimum keeps falling with N, reaching < 1e-69 at L = 2. No rung has a margin bounded below by a computable constant.
- **DH cannot be told apart at low rungs.** DH's restricted λ_min is also positive and super-exponentially small on the whole grid; at L = 1 it is 3.4e-5, larger than zeta's. DH first goes negative at L* = 1.860–1.888 (by polynomial degree K) with the test modulated at 85.70. Unmodulated, it needs Legendre degree N ≈ 160 ≈ γ₁·L*. Rungs below L ≈ 1.86 carry no Euler-product signature.

## 1. Setup

- **Convention.** Half-width L, supp g ⊂ [−L, L], f = autocorr g, normalised by ‖g‖² = f(0). This is horizon.md §0 and `RHDefs.lean` `WeilExplicit.weilForm ∘ autocorr`.
- **Archimedean integral.** Done in u-space, not in r: (1/2π)∫h Re ψ(1/4 + ir/2) dr = ψ(1/4) f(0) + ∫₀^∞ (f(0) − f_e(u)) K(u) du, with K(u) = 2e^{−u/2}/(1 − e^{−2u}). Poles are ∫ f(u) 2cosh(u/2) du. The prime side is a finite exact sum over all prime powers n < e^{2L}, including 4, 8, 9, …, 49 at L = 2.
- **Exact algebra.** Basis polynomials have rational monomial coefficients, and m_ab(s) = ∫_{s−1}^{1} t^a (t − s)^b dt is an exact rational polynomial. So every term is a moment functional. Only the arch and pole moments need quadrature, by composite Gauss-Legendre in arb.
- **Precision.** python-flint arb at 768 bits (zeta), 512 (DH grid; 1280 at L = 2.5, 3.0, where 512 could not isolate the clustered tiny eigenvalues), 256 (DH scans). Eigenvalues are rigorous `acb_mat.eig` enclosures of the assembled matrix. The quadrature truncation is not enclosed; doubling panels and nodes left λ_min unchanged to 12 digits. **Precision doubling was run at every L** (N = 64 and 96, both bases): zeta 768→1536 bits, DH 512→1024 (1280→2560 at L ≥ 2.5), DH crossing brackets 256→512. Every value agreed to all float64 digits, with no sign changes, so no value is UNDETERMINED. Each value stabilised at the lower precision of its pair. At 128 bits the ball radii blow up, so too little precision fails visibly.
- **Bases.** `leg` is Legendre degree < N, the horizon.md class. `bump2` is (1 − t²)² × Gegenbauer C^{(9/2)}, smooth and vanishing to second order at ±L. DH also uses e^{−iγu} × Legendre degree < K. A separate float64 engine (`weil_f64.py`) covers N up to 400.
- **Validation.**
  - Reproduces horizon.md exactly: 7.5724e-3 and 7.5719e-3 (L = 0.3, N = 30/40), 9.4120e-7 and 9.3766e-7 (L = 0.5).
  - The float64 and arb engines agree to 1e-14.
  - Against explicit zero sums for single tests up to γ = 110: zeta agrees to 2e-13. DH agrees to 1e-8–1e-11, using 146 on-line zeros below 230 plus 4 off-line quadruples.

## 2. Measurement 1: λ_min(L) for zeta

λ_min/‖g‖² at N = 96. "Conv." means the N = 80→96 change is under about 20%.

| L | primes in | leg N=96 | bump2 N=96 | N 80→96 | status |
|---|---|---|---|---|---|
| 0.10 | none | 4.5708e-1 | 4.5759e-1 | 1e-6 rel | conv. |
| 0.30 | none | 7.5715e-3 | 7.6332e-3 | 4e-6 | conv. |
| 0.34 | none | 1.6091e-3 | 1.6226e-3 | 4e-6 | conv. |
| 0.36 | 2 | 8.4958e-4 | 8.5772e-4 | 4e-5 | conv. |
| 0.40 | 2 | 1.8134e-4 | 1.8362e-4 | 1e-4 | conv. |
| 0.50 | 2 | 9.3423e-7 | 9.5235e-7 | 4e-4 | conv. |
| 0.55 | 2,3 | 5.3116e-8 | 5.4483e-8 | 6e-4 | conv. |
| 0.60 | 2,3 | 1.6078e-9 | 1.6606e-9 | 1e-3 | conv. |
| 0.80 | 2,3 | 1.6560e-17 | 1.7601e-17 | 1.4% | conv. |
| 0.85 | 2,3,5 | 4.2856e-20 | 4.5931e-20 | 0.3% | conv. |
| 1.00 | to 7 | 6.2828e-30 | 6.9932e-30 | 20% | ~conv. |
| 1.20 | to 11 | 1.78e-43 | 1.51e-43 | ×2500 | **upper bound** |
| 1.50 | to 19 | 8.34e-56 | 3.51e-57 | ×1e7 | **upper bound** |
| 2.00 | to 53 | 2.03e-69 | 6.95e-72 | ×1e8 | **upper bound** |

- **Basis independence.** The two bases agree to 0.2–10% wherever both have converged.
- **Zero-sum cross-check.** At the N = 96 minimiser, 2Σ_{k≤300}|ĝ(γ_k)|² in arb, with zeros to 38 digits, equals 0.88–0.98 × λ_min at every L. That includes 1.8e-69 against 2.0e-69 at L = 2. It never exceeds λ_min, so the tiny values are genuine zero sums, not round-off.
- **Where the margin lives.** For L ≥ 0.8 the first 10 zeros carry under 1e-11 of it; the low-frequency minimiser nulls them.

Curves: `gate0/weil_ladder/lambda_min_vs_L.png` and `decomposition_at_minimiser.png`.

## 3. Measurement 2: decomposition at the minimiser (Legendre, N = 96)

| L | arch + poles | p = 2 | p = 3 | p = 5 | p = 7 | margin |
|---|---|---|---|---|---|---|
| 0.36 | +1.175e-3 | −3.25e-4 | | | | 8.50e-4 |
| 0.50 | +1.2514e-2 | −1.2513e-2 | | | | 9.34e-7 |
| 0.60 | +2.2747e-2 | −2.2745e-2 | −1.6e-6 | | | 1.61e-9 |
| 0.85 | +4.2592e-2 | −4.247e-2 | −1.25e-4 | −4.4e-14 | | 4.3e-20 |
| 1.00 | +5.0939e-2 | −5.067e-2 | −2.72e-4 | −5.5e-11 | −2.6e-23 | 6.3e-30 |
| 2.00 | +1.684e-1 | −1.573e-1 | −1.105e-2 | −3.0e-5 | −1.0e-7 | 2.0e-69 (bound) |

- **Every prime term is negative at the minimiser.** Each enters at exactly 0 and grows like a power of (2L − log p). At L = 2 the terms for 11 to 53 lie between −3e-12 and −2e-62.
- **The cancellation is arch-plus-poles against p = 2, with p = 3 second.** The residual is 1e-70 relative at L = 2. No floor is attributable to the archimedean term.
- **Decay rate through the thresholds.** −d ln λ/dL (fine scan, N = 48) is 36.8 just before 2 enters and 29.9 just after. Around 3 it is 66.5, 69.4, 66.1; around 5 it is 109, 120, 117. The dip at 2 happens because the p = 2 term rescues the arch-only form, which turns negative at L ≈ 0.37. There is no step at 3 or 5, so no vertex at a prime, unlike the 7/8 architecture.

## 4. Measurement 3: Davenport-Heilbronn control

- **Construction.** f = ((1 − iκ)/2)L(s,χ) + ((1 + iκ)/2)L(s,χ̄), χ mod 5, χ(2) = i, κ = 0.2840790438. The coefficients a(n) = Re[(1 − iκ)χ(n)] = (1, κ, −κ, −1, 0) by n mod 5 are real. So f(s̄) = conj f(s), f is self-dual, and b(n) is real but supported on all n. The general term b(n)f(log n) + conj(b(n)) f(−log n) therefore reduces to b(n)(f(log n) + f(−log n)). b(n) is the Dirichlet inverse of a(n) log n. The archimedean factor (5/π)^{s/2}Γ((s+1)/2) gives K₃(u) = 2e^{−3u/2}/(1 − e^{−2u}) and the constant ψ(3/4) + log(5/π). There are no pole terms.
- **Checks.**
  - Λ(s) = Λ(1 − s) to 30 digits.
  - Off-line zeros refined to |f| < 1e-29: 0.8085172 + 85.6993485i, 0.6508301 + 114.1633427i, 0.5743561 + 166.4793059i, 0.7242577 + 176.7024612i. They were seeded from literature values recalled from memory (Spira 1968 and Bombieri-Ghosh 2011 for the first two, Balanzario and Sánchez-Ortiz 2007 for the last two), not re-checked against the papers. Each is confirmed here as a zero.
  - Zero count to height 230: 146 on-line plus 8 off-line, against a smooth count of 154.2.

**Unmodulated, N ≤ 96, both bases.** DH is positive at every grid point up to L = 3, with a margin that also decays super-exponentially:

| L | 0.1 | 0.5 | 0.85 | 1.0 | 1.2 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|---|
| λ_min (leg N=96) | 1.78 | 0.299 | 2.07e-3 | 3.44e-5 | 7.38e-9 | 3.0e-18 | 2.2e-39 (bound) |

**First negative L, modulated class.**

| γ (modulation) | K = 4 | 8 | 16 | 24 | 32 | 48 |
|---|---|---|---|---|---|---|
| 85.70 (ρ₁) | 1.888 | 1.868 | 1.867 | 1.865 | 1.861 | **1.860** |
| 114.16 (ρ₂) | 2.529 | 2.167 | 2.154 | 2.152 | 2.151 | 2.143 |

- **Depth.** At L* + 0.02 the minimum is about −0.1, flat over γ ∈ [82.7, 88.7].
- **Against the detection horizon.** L_c = ½ log(qγ/2π) gives 2.11 and 2.26. The measured L* sits 12% and 5% below.
- **Unmodulated threshold in N.** At L = 2.0 the form is positive (noise level) for N ≤ 120 and −0.33 at N = 160, with |ĝ|² peaking at r = 86.5. At L = 2.5 and 3.0 it is O(1) negative by N = 200. The N = 160 values (−9e-10, −2e-7) are float64-only and not precision-checked, so treat them as UNDETERMINED. At L = 1.5 it stays positive to N = 400. So the failing test needs Legendre degree N_c ≈ γ₁L* ≈ 160, about 2γ₁L*/π ≈ 100 Fourier-equivalent modes, independent of L once L > L*.

**Diagnostic.** The failure is a single high-frequency test at the off-line zero's height. It needs both half-width L ≈ ½ log(qγ/2π) and resolution γ, as in horizon.md §2. At low frequency both functions are positive and super-exponentially small. DH's margin is larger because its first zero, 5.09, sits below zeta's 14.13. So rung L behaves like RH verified to height ≈ (2π/q)e^{2L}; this is a numerical heuristic, not a theorem. DH clears every rung crossing the primes 2 to 41.

## 5. Measurement 4: scaling

- **Fits.** On the prime-free range [0.05, 0.34], ln λ ≈ −46.8L² − 2.4L (max residual 0.22). Across 2, 3, 5 on [0.30, 0.85], ln λ ≈ −83.2L² + 25.0L − 5.3 (max residual 0.39).
- **Decay rate.** −d ln λ/dL rises roughly linearly: 15 (L = 0.1), 19 (0.2), 37 (0.3), 68 (0.55), 115 (0.8). It exceeds the prolate leakage rate 2γ₁ ≈ 28 because the minimiser also nulls zeros.
- **"Barely true", faster than quadratic.** The quadratic extrapolation predicts 1.7e-27 at L = 1 against a measured 6.3e-30. The margin tends to 0 faster than any exponential, with no plateau.
- **Certificate cost.** Each 0.05 step in L costs a factor of 11–17 near L = 0.45 and about 390 near L = 0.85. An arb certificate at L = 2 must resolve below 1e-70.

## 6. Implications for P1

- **Each rung is true but unusable as stated.** The closure argument for rung L needs a certified remainder below e^{−(60–80)L²}.
- **The rungs do not satisfy C1.** DH passes every rung below L ≈ 1.86, so none has a step that fails for DH. A rung acts like a finite-height zero verification: L ≈ 1.86 corresponds to height ≈ 86, and Platt's verification to 3e12 corresponds to L ≈ 13.
- **What the ladder would need.** Multiplicativity must enter from outside the λ_min(L) measurement.

## Reproduce

```
cd gate0/weil_ladder; PY=[local engine dir]/venv/bin/python
$PY t_validate.py 256; $PY t_explicit.py; $PY t_f64.py        # validation
$PY dh_zeros.py 230; $PY hp_zeros.py                          # DH zeros, zeta zeros to 38 digits
NZ=300 $PY run_zeta.py <L> 768                                # grid, per L (about 2 min)
$PY run_dh.py grid <L>; $PY run_dh.py scan <K> <gamma>; $PY run_dh.py big <L>
$PY run_fine.py 48 leg; $PY run_fine0.py; python3 analyze.py  # fine scans, fits, plots
```

No lake was run; nothing outside `gate0/` was modified.

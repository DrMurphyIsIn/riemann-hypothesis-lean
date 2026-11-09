# Gate 0: where DH's Weil negativity comes from (2026-10-11)

`conjecture1_proved = False`. Every number is **numerical, not proved**. Each was computed at 256 and 512 bits (python-flint arb); the two agree to every float64 digit, with no sign changes. Quadrature truncation is not enclosed, as in the ladder.

**VERDICT: MIXED/UNDETERMINED.** Locally the Euler defect carries the negativity. At DH's minimiser g* (L = 1.90, modulation γ₁ = 85.70) the Euler-consistent part of the form is +3.14 and the defect part is −3.35, total −0.21. Globally, the same defect terms keep DH *positive* at low frequency. Delete or reshape them and the form goes negative at L ≈ 0.75–0.95, a full unit of L before DH's own failure at L* = 1.86. Every coefficient is pinned to about 1%, zeta's too. So the negativity belongs to the whole coefficient sequence, that is, to the zero set, not to one class of n.

## Setup

The ladder engine `weil_arb.py` is copied unchanged. A wrapper, `diag.py`, builds H = H_arch + Σ c(n) P_n with one unit-coefficient matrix P_n per n < e^{2L}, where c = b(n) for DH and Λ(n) for zeta. Counterfactuals change only c. The class is Legendre degree < K modulated by e^{−iγu}, with K = 48 as in the ladder and K = 16, 32 as checks. The engine reproduces the ladder exactly: λ_min = −0.21254293 at L = 1.90 and L* = 1.8602.

## 1. Decomposition at each form's own minimiser (K = 48, γ₁)

| term | DH, L = 1.90 | DH, L = 2.00 | zeta, L = 1.90 | zeta, L = 2.00 |
|---|---|---|---|---|
| archimedean (+ poles, zeta) | +4.2082 | +4.2088 | +2.5568 | +2.5800 |
| (i) primes | −1.0995 | −1.1649 | −2.3245 | −2.2302 |
| (ii) proper prime powers | −0.9349 | −0.8895 | −0.2324 | −0.3498 |
| (iii) composites | −2.3864 | −2.8444 | 0 | 0 |
| **total = λ_min** | **−0.21254** | **−0.69001** | **5.4e-14** | **1.4e-15** |

- **Arch sides differ.** At frequency γ the arch term is about log(qγ/2π). Zeta's primes cancel its arch to 1e-14. DH's primes and prime powers cancel only half of DH's larger arch.
- **Largest DH terms at L = 1.90.** They are n = 14 (−0.570), 9 (−0.559), 6 (−0.527), 21 (−0.449), 19 (−0.404) and 4 (−0.372). The only sizeable positive term is n = 2 (+0.106).
- **Composite share.** Composites are 52% of the summed negative terms at L = 1.90 (−2.386 of −4.618) and 54% at L = 2.00.

## 3. Euler defect

The comparison is a degree-1 Euler product with DH's a(p): c(p^k) = a(p)^k log p, and 0 at composites. b(p) = a(p) log p exactly, so e(p) = 0. A degree-2 comparison is not unique and was not used.

| n | 4 | 9 | 16 | 49 | 6 | 14 | 21 | 26 | 34 | 36 | 39 | 46 | 51 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e(n) | −1.50 | −2.37 | +1.38 | −4.21 | +1.94 | −2.85 | +3.29 | +3.52 | −3.81 | −2.41 | −3.96 | +4.14 | +4.25 |

- **Size.** The defect is O(log n), as large as the prime coefficients.
- **Zeros.** It vanishes at multiples of 5, at 8, 27, 32, and at 22, 33, 38, 44. Among prime powers it is nonzero only at 4, 9, 16, 49.
- **Share at g\*.** The defect contributes −3.353 at L = 1.90 (composites −2.386, prime-power defect −0.966) and −3.764 at L = 2.00. That is 73% and 72% of the negative mass, and 16× and 5.5× |λ_min|. The Euler-consistent remainder is positive: +3.140 and +3.074.

## 2. Counterfactuals (full minimisation)

No modified set is the log-derivative of an L-function with DH's functional equation. The Euler-product set is the log-derivative of a genuine ∏(1 − a(p)p^{−s})^{−1}, but that has no functional equation with DH's gamma factor. None of these forms has a zero sum behind it.

The γ₁ column uses K = 48 with bisection to 3e-6. "Any γ" is the minimum over γ ∈ [0, 120] on an L grid of 0.025 (K = 16) or 0.05 (K = 32).

| coefficient set (DH arch) | L* at γ₁ | λ_min at γ₁, L = 1.90 / 2.00 | first negative L, any γ (K16 / K32) |
|---|---|---|---|
| DH, exact | 1.860 | −0.213 / −0.690 | 1.90 at γ = 84 (grid) |
| composites deleted | 2.630 | +1.522 / +1.395 | 0.95 / 0.95 |
| Euler product (composites deleted, p^k → a(p)^k log p) | none to L = 3 | +2.063 / +1.964 | 0.75 / 0.75 |
| p^k → a(p)^k log p, composites kept | 1.996 | +0.474 / −0.021 | 0.75 / 0.75 |
| all prime powers → sign(b)·Λ(n), composites kept | 1.771 | −0.553 / −1.022 | 0.55 / 0.55 |
| composites only | 2.230 | +1.344 / +0.912 | 0.85 / 0.85 |
| arch only | none to L = 3 | +2.556 / +2.604 | not scanned |

**Homotopies at γ₁ (K = 48).** Scaling the composites by t = 0, ¼, ½, ¾, 1 gives L* = 2.630, 2.722, 2.828, 1.999, 1.860, which is not monotone. The Euler product plus t × defect gives no crossing to L = 3 for t ≤ ½, then 2.076 at t = ¾ and 1.860 at t = 1.

**Fine-tuning controls** (minimum over γ):

| form | first negative L (K16 / K32) |
|---|---|
| zeta, exact | never negative to L = 2.0 (min ≥ 8e-18) |
| zeta, Λ(2) × 1.01 | 0.45 / 0.45 |
| zeta, proper prime powers deleted | 0.725 / 0.70 |
| DH, b(6) × 1.01 | 1.025 / 1.05 |
| DH, b(6) × 0.99 | 1.075 / 1.10 |

For reference, n = 2 enters at L = 0.347, n = 4 at 0.693 and n = 6 at 0.896. Each onset falls within 0.1 to 0.2 in L of its first modified coefficient entering.

**What the counterfactuals say.**

- **At γ₁ alone, it looks composite-driven.** Removing the defect, or halving it, removes the γ₁ negativity for L ≤ 3. Deleting composites delays it from 1.86 to 2.63. Composites alone reach negativity at 2.23. Giving the prime powers von Mangoldt shape makes it worse, at 1.77.
- **Over all frequencies, the picture reverses.** Every modified set fails at low frequency, between L = 0.55 and 0.95, long before DH. DH's low-frequency positivity reflects its zeros lying on the line up to height about 85. It requires the composite coefficients to be exactly what they are. Deleting b(6) breaks it at L = 0.95, and a 1% change breaks it near L = 1.05.
- **Zeta is equally rigid.** A 1% change in Λ(2) breaks it at L = 0.45.
- **The failures are generic.** A form with no zero set behind it need not be positive.

## 4. Verdict and the "step that fails for DH"

**MIXED/UNDETERMINED.** At the off-line-zero frequency the Euler defect carries 72–73% of the negative mass at g\*, 5–16× |λ_min|, and removing it removes that γ₁ failure. But the defect is equally load-bearing for DH's positivity at every other frequency, so no coefficient class can be removed while leaving a form whose positivity means anything. DH's off-line zero is a global fact. W_DH(g) = Σ_ρ h(γ_ρ) holds identically, so splitting the arithmetic side into parts is a choice of coordinates, not a cause.

The statement the diagnostic points to is this: *for L in the Selberg class, so with c(p^k) = a(p)^k log p and c = 0 off prime powers, and with archimedean factor X fixed by L's own functional equation, W_{c,X} ≥ 0 on even tests supported in [−L, L].* Over all L this is Weil's criterion for GRH(L), which is RH restated. At fixed L it is, by the ladder heuristic, RH verified to height about (2π/q)e^{2L}. The diagnostic adds that the two hypotheses cannot be separated inside the form. Euler shape with DH's archimedean factor fails at L = 0.75. The functional equation without Euler shape, DH itself, fails at 1.86. So the step that fails for DH does not appear as positivity on a restricted coefficient class. It must use the coupling between Euler-shaped c and the X that the functional equation pairs with it, and inside the explicit formula only the zero set carries that coupling. On this evidence the diagnostic does not isolate a C1 step distinct from RH.

## Reproduce

```
cd gate0/dh_diagnostic; PY=[local engine dir]/venv/bin/python
$PY run_decomp.py   # sections 1, 3
$PY run_cf.py 48; $PY run_cf.py 16
$PY run_onset.py 16
$PY run_onset_low.py 16 0.30 1.20 0.025; $PY run_onset_low.py 32 0.30 1.20 0.05
$PY run_gscan.py 16 2.0   # also 2.5, 3.0
```

No lake was run. Nothing outside `gate0/dh_diagnostic*` was written.

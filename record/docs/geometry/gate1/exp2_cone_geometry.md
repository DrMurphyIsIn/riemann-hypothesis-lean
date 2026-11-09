# Gate 1, experiment 2: geometry of the Weil-positivity set around Λ (2026-10-12)

`conjecture1_proved = False`. Every number below is **numerical, not proved**. Each value comes from a restricted test class, so every thickness reported is an **upper bound** on the true thickness.

**VERDICT: RIGIDITY, of a generic (non-arithmetic) kind. Not STRUCTURED.**

- **Collapse rate.** In every direction family tested, the admissible step collapses at the rate of λ_min(L). Fitted slopes of log(step) against log λ_min are 1.00 ± 0.05 on L ∈ [0.5, 2] for the ball, random, twist and global-Euler families.
- **What sets the direction dependence.** One smooth profile: the gradient g_n = −2 f*(log n), with f* the minimiser's autocorrelation. The step along unit d is λ_min/|⟨d, g⟩| to 0.1%.
- **No Euler signal.** The profile decays geometrically in n and ignores whether n is a prime, a prime power or a composite. The Euler-consistent direction at p and its "anti-Euler" sign flip give the same step to 3%.
- **Mismatch directions are not special.** Twist directions, where ζ's gamma factor is paired with L(s,χ)'s prime side, are no thinner than random directions.
- **The rigidity is soft.** Assuming RH, positivity at all L pins b inside Λ + ℓ¹ because the zero measure is singular (§5), not for any arithmetic reason. It is Weil's criterion again, with no new leverage.
- **HODGE-1 locations (§6).** Inside the window they are exactly the two walls of the b(2) interval. The even pole Schur step is the thinnest wall, and the cross-sector is the other wall.

## 1. Setup

- **Engine.** The gate-0 arb engine, copied unchanged, with unmodulated Legendre degree < 64 (48 as a check) and ζ's archimedean side fixed.
- **Coordinates and norm.** b(n) = c(n)/√n for 2 ≤ n < e^{2L}, with W_b = H_arch + Σ b(n) Q_n and v^T Q_n v = −2 f_e(log n), so |v^T Q_n v| ≤ 2‖g‖². The norm is **ℓ² in b**. The map's operator norm ‖T‖ lies in [1.81, 2.65] at L = 1 and [4.25, 7.78] at L = 2.
- **Exact steps.** C_L is convex, not a cone, since W is affine in b. With H = W_Λ positive definite, the step along d comes from the pencil (D, H), D = Σ d_n Q_n: t_+ = 1/max(0, −μ_min) and t_− = 1/max(0, μ_max). The report uses r(d) = min(t_+, t_−).
- **Checks.**
  - λ_min matches the ladder (9.35e-7 at L = 0.5); direct eigenvalues at 0.999t and 1.001t bracket the steps.
  - The exact nonlinear Euler family c(p^k) = (1 + η)^k log p agrees with the linear step to 6 digits (p = 2 at L = 0.5, 0.7, 1.0; p = 3 at L = 1.2).
  - Precision doubling (512→1024 bits at L = 0.5, 1.0; 1024→1536 at L = 2.0) changed no step, to all float64 digits.
- **Range.** There is no coefficient below L = 0.347, so the grid is 0.36 to 2.0. For L ≥ 1, λ_min at N = 64 is not converged, but step/λ_min is stable in N (§4).

## 2. Measurement 1: ball thickness ε(L)

The worst direction pairs with the bottom eigenvector v₀: g_n = v₀^T Q_n v₀ = ∂λ_min/∂b(n), so δ* = −ε g/‖g‖ and ε ≈ λ_min/‖g‖₂. The exact ε (alternating ascent over the pencil from e₀) converged in one step.

| L | #n | λ_min | ε_ball | ε/λ_min | first-order/exact | λ_min/‖T‖ (lower bd) | ‖g‖ |
|---|---|---|---|---|---|---|---|
| 0.36 | 1 | 8.50e-4 | 6.66e-1 | 783 | 1.93 | 8.50e-4 | 0.0007 |
| 0.50 | 1 | 9.35e-7 | 3.65e-5 | 39.0 | 1.005 | 9.35e-7 | 0.026 |
| 0.70 | 3 | 4.24e-13 | 6.58e-12 | 15.5 | 1.0002 | 2.31e-13 | 0.064 |
| 1.00 | 6 | 2.55e-28 | 2.40e-27 | 9.42 | 1.0000 | 9.62e-29 | 0.106 |
| 1.40 | 15 | 2.69e-40 | 1.35e-39 | 5.02 | 1.0007 | 6.32e-41 | 0.199 |
| 2.00 | 53 | 1.72e-52 | 3.74e-52 | 2.17 | 1.0000 | 2.21e-53 | 0.460 |

- **Rate.** log ε against log λ_min has slope **1.023** over L ≥ 0.5. ε/λ_min falls from 39 to 2.2 because ‖g‖ grows. Plot: `gate1/cone/thickness_vs_L_N64.png`.
- **Scale.** The Euler factor a = 1 + η at p = 2 admits η ≤ 7.4e-5 at L = 0.5 and 4.9e-27 at L = 1.

## 3. Measurement 2: directional thickness, r/λ_min

| family (unit ℓ² directions) | L = 0.7 | L = 1.0 | L = 1.4 | L = 2.0 | slope vs log λ |
|---|---|---|---|---|---|
| (a) b(2) | 15.5 | 9.42 | 5.03 | 2.18 | 0.76 (family median) |
| (b) Euler factor p = 2 (d ∝ k log p/√p^k) | 26.9 | 16.3 | 13.5 | 6.40 | |
| (b) anti-Euler p = 2 (signs (−1)^{k+1}) | 26.9 | 16.3 | 13.5 | 6.57 | 0.96 |
| (b) random weights on {2^k}, median | 16.9 | 10.2 | 9.1 | 7.2 | 0.96 |
| (b) Euler / anti-Euler p = 3 | | | 355 / 355 | 40.1 / 40.1 | |
| (c) twists, median of 16 real χ | 25.4 | 21.9 | 13.7 | 14.2 | 1.007 |
| (c) twists with χ(2) = +1 (D = −7, −15, 17) | 2.5e4 | 3.4e3–5.8e3 | 458–992 | 65–124 | |
| global Euler (ζ(s+σ), Re ζ(s+iτ), scale) | 26–63 | 22–110 | 12–99 | 8–65 | 1.013 |
| (d) random, all n, median | 37.7 | 35.3 | 25.7 | 22 | 1.004 |
| arch: log q → log q + ε | 1 | 1 | 1 | 1 | 1 (exact) |

- **First order is enough.** λ_min/|⟨d, g⟩| matches the exact step (median ratio 1.000, L ≥ 0.6), except for coefficients just entering the window (ratio 1.5–2).
- **(a) No class effect.** At L = 2, r(n)/λ_min rises smoothly about ×10 per unit n: 2.4e3 (5, prime), 2.2e4 (6, composite), 1.9e5 (7), 1.5e6 (8, prime power), 8e7 (10, composite).
- **(a) Fixed n collapses faster than λ_min.** For b(3), r/λ_min falls from 8.4e7 (L = 0.55) to 22 (L = 2).
- **(b) Euler consistency is invisible.** Euler beats single b(2) only by the norm-spreading factor √3 (g₄ ≈ 0). Anti-Euler matches it to 3%; random weights on the same support span the same range.
- **(c) Mismatch directions are not thinnest.** The twist step is set by χ(2): as thin as random if χ(2) ≠ +1, 10–10⁴ times thicker if χ(2) = +1. The full twist (t = 1) is far outside C_L: the admissible fraction is 1e-9 at L = 0.7, 5.5e-49 at L = 2.
- **Longest chord through Λ.** It is always the newest coefficient at the window edge, where f* vanishes (n = 7 at L = 1, n ≈ 35–40 at L = 2). Each collapses as L moves on: b(6) goes from 8e-2 at L = 0.9 to 3.8e-48 at L = 2.

## 4. Measurement 3: interpretation and decay rates

- **One profile explains everything.** For L ≥ 1.6, ln|g_n| is linear in n (slope −3.39, residual 0.11 at L = 1.6; −2.09, 0.52 at L = 2), so f*(u) ≈ exp(−κe^u), for every coefficient class.
- **Fits.** Every family's median step obeys log r ≈ s·log λ_min + const, with s = 1.004 (random), 1.007 (twist), 1.013 (global Euler), 1.023 (ball) and 0.96 (Euler-support families).
- **N stability.** N = 48 changes λ_min by up to 10¹⁰ at L = 2, but slopes move by under 0.06 and ε/λ_min by under 25%.

## 5. Why it is rigid, and the converse-theorem question

**A soft explanation (derivation sketch, not checked or formalised).** Positivity of W_b on autocorrelations of all compactly supported g makes the explicit-formula distribution D_b positive definite. By Bochner-Schwartz, its Fourier transform is then a positive tempered measure. Assume RH. Then FT(D_Λ) = Σ_γ m_γ δ_γ, a purely singular measure. If b = Λ + δ with δ ∈ ℓ¹, then FT(D_b) = Σ m_γ δ_γ − c·Σ δ_n cos(r log n) dr. The absolutely continuous part of a positive measure must be ≥ 0 almost everywhere. But Σ δ_n cos(r log n) is a Bohr almost-periodic function with mean zero, so it is negative on a set of positive measure unless δ = 0. Hence, given RH, ∩_L C_L ∩ (Λ + ℓ¹) = {Λ}.

The numerics are the finite-L shadow of this. The argument never uses the Euler product, which matches the generic direction dependence. Two questions stay open: whether b ∈ C_∞ alone forces RH, and what happens outside Λ + ℓ¹.

**Converse theorems.** Hamburger: Riemann's functional equation plus growth conditions forces c·ζ (Math. Z. 10 (1921) 240–254, DOI 10.1007/BF01485292). Weil: twisted functional equations force modularity (Math. Ann. 168 (1967) 149–156, DOI 10.1007/BF01361551). Kaczorowski-Perelli: degree-1 Selberg class is ζ(s) and L(s + iθ, χ) (Acta Math. 182 (1999) 207–241, DOI 10.1007/BF02392574); survey arXiv 1605.02354. These were checked against publisher or arXiv listings; Weil 1952 and Bombieri 2000 are cited from memory. "Hamburger plus positivity characterises ζ" is true but redundant: Hamburger already identifies ζ, positivity adds exactly RH, and the pinning works around any positive point with a discrete spectrum. A genuine converse route would need positivity to force an Euler product or functional equation, and the cone cannot even tell Euler directions from their sign flips. Cone geometry gives no new route to RH.

## 6. The two HODGE-1 locations as named families (added at the lead's request)

Sources: `cone/hodge_fam.py`, `cone/out/hodge_summary.txt`. HODGE-1/C anchors reproduce at L = 0.45: one-condition class 0.0023721 (C: 0.002369), K there −0.2009 (−0.200929), fakes 1.05·w2 and q = 2.1 at −5.9e-4 and −0.061, two-condition even class 0.066128 (C's converged 0.066074; Legendre is 0.08% high, as an upper bound should be).

**Inside the window, C_L is an interval in b(2), and HODGE's two locations are exactly its two walls.**

| L | upper wall t_+ (raise b(2)) | lower wall t_− (lower b(2)) | t_− on one-cond class | pole share of minimiser | λ(W\|H₂)/λ_min |
|---|---|---|---|---|---|
| 0.40 | 2.76e-2 | 1.07e-1 | 1.07e-1 | 0.73 | 1.2e3 |
| 0.45 | 1.00e-3 | 9.76e-3 | 9.77e-3 | 0.67 | 4.1e3 |
| 0.50 | 3.65e-5 | 5.93e-4 | 5.94e-4 | 0.62 | 1.3e4 |
| 0.549 | 1.55e-6 | 4.04e-5 | 4.04e-5 | 0.58 | 1.7e4 |

- **Upper wall, the thinnest.** It is the even pole Schur step (S). The binding test function is even, and 58–77% of its norm lies in the two-dimensional pole complement. On the two-condition pole-free class H₂, the same interval is 100 to 2,000 times wider (t_+ = 0.139 at L = 0.45). The gradient d λ_min/d b(2) is a cancellation between three parts: pole-free (−0.121), cross (+0.418) and pole-pole (−0.313), against a total of −0.0158 at L = 0.45.
- **Lower wall, the cross-sector.** It is an odd-sector wall with an odd pole component, at 10 to 26 times the distance of the upper wall. On the one-condition class the same wall appears unchanged to 3–4 digits. There its vector is cross-sector: ĝ_e and ĝ_o have equal pole components (0.095 each at 0.45), and the even fraction is 1.5%. HODGE's "p = 2 supplies positivity" is therefore the full form's odd-sector lower bound on b(2), seen on the smaller class.
- **Fakes.** On the one-condition class, q = 1.9 and 1.05·w2 pass while q = 2.1 and 0.95·w2 fail (L ≥ 0.40). On H₂, q = 2.1 fails only from L = 0.4775. All fakes fail on the full class.
- **Location of the prime.** Moving q off 2 obeys the same first-order law (exact vs linear interval within 1e-3 for L ≥ 0.45). In natural units it is the tighter handle: |Δ log q| ≤ 1.1e-4 at L = 0.45 against a relative weight change of 2.0e-3, a ratio falling from 64 (L = 0.36) to 4.3 (L = 2). In unit-free alignment ρ = r·‖D‖/λ_min (1 = thinnest possible): arch 1, b(2) 4–62, location 27–560, random b 10³–6·10³. So n = 2 is unusually well aligned with the floor; its location is not thinner than its weight.
- **Answer.** In the window, yes: the cone is thinnest exactly at the even pole Schur wall, and the cross-sector is its second wall. Beyond the window the ball wall's normal stays almost entirely on n = 2 (g₂/‖g‖ = 0.995 at L = 2). Whether that wall is still pole-dominated there is unmeasured, because float64 sector projection fails below λ_min ≈ 1e-13. This is no new arithmetic signal: it is the scale profile of §3 meeting the two-dimensional pole space.

**Follow-up design for the Riemann session's engines.**
1. Arb pole/H₂ decomposition for L ∈ [0.6, 2] in C's piecewise basis: does the Schur step stay the thinnest wall once n = 3, 4, 5 enter?
2. Temple lower bounds for both b(2) wall endpoints, giving a certified interval (width about 1e-3 at L = 0.45).
3. The two-parameter (location, weight) admissible region per class, to test whether the one-condition region is one-sided, as the fakes suggest.

## Reproduce

```
cd gate1/cone; PY=[local engine dir]/venv/bin/python
$PY run_L.py <L> 64 <prec>        # prec 512 (L<=1), 768 (1.1-1.6), 1024 (1.8, 2.0); about 2-16 min each
$PY run_L.py <L> 48 <prec>        # N check;  $PY run_L.py 2.0 64 1536  # precision doubling
$PY check_nonlinear.py 1.0 64 512 2   # exact (1+eta)^k Euler family vs linear
/usr/bin/python3 analyze.py 64    # tables, fits, thickness_vs_L_N64.png (the venv lacks matplotlib)
$PY hodge_fam.py <L> 64 <prec>   # section 6 (L <= 0.62 adds the sector/class analysis)
```

Outputs: `out/cone_L*_N*_p*.json`, `out/analysis_N64.txt`, `out/analysis_N48.txt`, `out/check_nonlinear.txt`. No lake was run. Nothing outside `gate1/cone/` and this report was written.

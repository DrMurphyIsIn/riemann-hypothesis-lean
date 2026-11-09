# Gate 1, exp. 1: function-field Weil floor (2026-10-12)

`conjecture1_proved = False`. RH for curves is Weil's theorem, so this is a control. Every number is **numerical, not proved** unless labelled an identity.

**VERDICT: MIXED.** For a genus-g curve over F_q, λ_min(L) is piecewise constant.
- **Steps at prime powers.** It drops exactly at L = k(log q)/2 and does not decay in between.
- **Margin, then exact zero.** It is positive for L < g log q and **exactly 0** beyond, with an explicit kernel.
- **ζ is different.** ζ decays as exp(−(60..80)L²) from L = 0, with no steps. That rules out SAME-DECAY, and the exact zero rules out a permanent MARGIN.
- **DH controls.** The function-field Davenport-Heilbronn (DH) controls fail exactly at the step theory predicts.

## 1. Setup and the exact identity

Notation: ℓ = log q, P(T) = ∏(1 − β_jT), z_j = β_j/√q = e^{iθ_j}, and the zeros are s = 1/2 + i(θ_j + 2πk)/ℓ.

- **Weil form.** f = g∗g̃, supp g ⊂ [−L, L]. Poisson summation over the periodic lifts gives an identity:
  `W(f) = Σ_{j,k} |ĝ(γ_j+2πk/ℓ)|² = (2g−2)ℓ f(0) + ℓΣ_{m∈Z}(q^{m/2}+q^{−m/2}) f(mℓ) − ℓΣ_{m≠0} N_{|m|} q^{−|m|/2} f(mℓ)`.
  - The terms are a genus term (no Γ integral), the poles at s = 0, 1 with all lifts, and the prime side with Λ_C(q^m) = ℓN_m.
  - Equivalently, W = ℓ[2g f(0) + Σ_{m≥1} c_m(f(mℓ)+f(−mℓ))], with c_m = Σ z_j^m.
  - For L < ℓ/2 only f(0) survives, so W = 2gℓ‖g‖².
- **Zak identity.** Σ_k|ĝ(γ+2πk/ℓ)|² = ℓ∫_0^ℓ|Σ_n g(x+nℓ)e^{inθ}|²dx. Fibres decouple, so the L² infimum is
  `λ_∞(L) = ℓ·λ_min(T_n)`, with T[a,b] = c_{b−a} and n = ⌈2L/ℓ⌉.
- **Kernel.** T_n has rank ≤ 2g, so λ_∞ = 0 for L > gℓ. The kernel is g = Σ_n p_n q^{−n/2} φ(·+nℓ), with ĝ = φ̂·P(q^{−1/2−ir}). This is P(Frob)·φ, the numerically trivial correspondence (Cayley-Hamilton on H¹).
- **Pole-free class.** The single condition ĝ(i/2) = 0 is codimension 1, so it leaves the L² infimum unchanged.

**Engine.** gate0 `weil_arb.py` moment algebra, imported read-only. The prime and pole side is exact point functionals with integer N_m.
- **Brackets.** Each λ has a rigorous bracket. The upper end is an arb Rayleigh quotient. The lower end is μ, where an arb Cholesky certifies H − μI positive definite.
- **Precision.** 512 and 1024 bits agree to all digits wherever λ > 1e-75. Below that, the 1024-bit value is used.

**Validation.**
- **Point counts.** Brute-force N_k match the P(T) predictions for k ≤ 3–4. Every P satisfies its functional equation, with ||β|/√q − 1| < 1e-15.
- **Explicit formula.** The engine's prime-side form equals the direct zero-and-lift sum to 6e-13 on 9 random tests, including the DH controls with complex γ.

## 2. Objects

| object | q | P(T) | note |
|---|---|---|---|
| E2_ss, E2_ord | 2 | 1+2T², 1+T+2T² | supersingular, a = −1 |
| E3_ss, E3_ord | 3 | 1+3T², 1+2T+3T² | |
| E5, E7_max | 5, 7 | 1+3T+5T², 1+5T+7T² | E7: \|a\|/2√q = 0.94 |
| E101, E101_ss, E101_max | 101 | a = −3, 0, −19 | −19 is the max \|a\| found |
| G2_F3, G2_F3b, G2_F5 | 3, 3, 5 | 1+9T⁴; 1−T+3T²−3T³+9T⁴; 1+2T+4T²+10T³+25T⁴ | G2_F3 has equispaced θ |

**DH controls.** Each is f = ((1−iκ)/2)L(T,χ) + ((1+iκ)/2)L(T,χ̄), with χ odd modulo an irreducible polynomial and κ = tan(arg ε_χ/2).
- **Checks.** Each f has real coefficients and an exact functional equation. Each L(T,χ) has all |β| = √q to 1e-13. Off-line zeros are refined to residual < 1e-60.
- **DH1.** q = 3, D = 6, κ = 1.03558. It has 2 zeros on the line and σ = 0.4666, 0.5334 at t = ±1.1026.
- **DH2.** q = 5, D = 4, κ = 1.06070. All 4 zeros are off: σ = 0.4495, 0.5505 at t = ±0.8080.
- **DH3.** q = 3, D = 3, κ = −0.40179. It has a real pair σ = 0.202, 0.798 at t = π/ℓ.

## 3. λ_min(L): class against exact

ℓλ_min(T_n) is an identity.

| object | L<ℓ/2 | (ℓ/2,ℓ) | (ℓ,3ℓ/2) | (3ℓ/2,2ℓ) | >g log q |
|---|---|---|---|---|---|
| E2_ss / E2_ord | 1.3863 | 1.3863 / 0.8962 | 0 | 0 | 0 |
| E3_ord / E5 / E7_max | 2.1972 / 3.2189 / 3.8918 | 0.9287 / 1.0596 / 0.2144 | 0 | 0 | 0 |
| E101 / _ss / _max | 9.2302 | 7.8526 / 9.2302 / 0.5050 | 0 | 0 | 0 |
| G2_F3 | 4.3944 | 4.3944 | 4.3944 | 4.3944 | 0 |
| G2_F3b | 4.3944 | 3.7602 | 2.1972 | 1.4972 | 0 |
| G2_F5 | 6.4378 | 4.9982 | 3.6588 | 1.9681 | 0 |

For genus 1 the second column is ℓ(2 − |a|/√q).

- **Class agrees.** Legendre at N = 96 matches the staircase to ≤ 3e-11 away from steps, and bump2 at N = 96 agrees. Just past a step it runs 1e-4 to 3e-2 high, because the maximal-fibre region is thin.
- **Beyond g log q, class values fall exponentially in N** toward the exact 0. This looks like ζ's non-converging rows at L ≥ 1.2:

| E5, L/ℓ | N=16 | 32 | 64 | 96 |
|---|---|---|---|---|
| 1.25 | 2.8e-2 | 6.2e-5 | 1.2e-10 | 3.8e-16 |
| 2.5 | 5.0e-9 | 1.8e-19 | 1.9e-37 | 6.2e-56 |
| 8.0 | 1.0e-17 | 3.8e-36 | 3.3e-73 | 2.0e-110 |

- **Supersingular and equispaced curves.** At integer L/ℓ ≥ 3 the class is already exactly 0 (below 1e-150) at N = 16.
- **Pole-free class.** It converges to the same floor (E5, L = 0.55ℓ: 1.05958827843 against 1.05958827821).
- **Modulation.** e^{−iγu} over a period lowers the N = 32 value by at most 0.6%. It never goes below the exact floor.

## 4. Dependence on L, g, q

- **L.** λ depends on L only through ⌈2L/ℓ⌉.
- **Prime-free window.** The value is 2g log q for every curve. ζ decays as exp(−47L²) there, because its test hides in the zero-free band |r| < 14.13. A curve has 2g zeros in every frequency interval of length 2π/ℓ.
- **Last positive step.** The value ℓλ_min(T_{2g}) is set by how the Frobenius angles are spaced. The table uses 95 hyperelliptic curves over F_3, F_5, F_7 and F_11 with g ≤ 10, from real point counts. T_{2g+1} is singular to 1e-59 in all 95.

| g (q=3) | 1 | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| median λ_min(T_{2g})/2g | 0.71 | 0.18 | 0.21 | 0.079 | 0.017 | 0.040 |
| worst of 4 | 0.42 | 0.051 | 0.018 | 0.0052 | 0.0011 | 0.00091 |

- **What theory predicts.** The zero set is finite modulo the period. So the floor is the minimum singular value of a Vandermonde matrix on the circle while 2L/ℓ ≤ 2g, and exactly 0 after. That is what was measured.

## 5. Matched-scale comparison with ζ

**Matching rule.** A half-width-L test has L/π degrees of freedom per unit frequency.
- **Curve.** The zero density is gℓ/π, so the test captures every zero iff L > gℓ.
- **ζ.** It captures only the 2N(T*) zeros below T* = 2πe^{2L}.

| ζ: L | captured 2N(T*) | ζ λ_min | curve with 2g = same | curve λ, last step (q=3) | after |
|---|---|---|---|---|---|
| 0.50 | 2 | 9.3e-7 | g = 1 | 0.21–9.2 (all curves) | 0 |
| 0.85 | 10 | 4.3e-20 | g = 5 | 0.15–3.4 | 0 |
| 1.00 | 16 | 6.3e-30 | g = 8 | 0.020–0.92 | 0 |
| 2.00 | 330 | < 2.0e-69 (bound) | g = 165 | not computed | 0 |

- **Gap.** At matched capture, ζ sits 20–30 orders of magnitude below the curve's last positive step. ζ never reaches an exact zero (`funcfield/ff_floor.png`).
- **Why.** ζ's smallness is leakage into aperiodic zero-free gaps. Periodicity leaves a curve nowhere to hide until Cayley-Hamilton makes the floor exactly 0.

## 6. DH controls

| control | exact failure | exact depth ℓλ | first negative L/ℓ at N = 8 / 32 / 64 / 96 | passes first |
|---|---|---|---|---|
| DH1 | L > 2ℓ = 2.197 | −0.0266 | 2.83 / 2.18 / 2.10 / 2.06 | degrees 1–3, last margin 0.573 |
| DH2 | L > ℓ = 1.609 | −0.0693 | 1.41 / 1.09 / 1.04 / 1.025 | degree 1 |
| DH3 | L > ℓ = 1.099 | −0.487 | 1.11 / 1.007 / 1.002 / 1.0008 | degree 1 |

- **Sign witness.** Each negative value has an arb Rayleigh quotient below 0.
- **Convergence.** The class threshold converges down to the exact step. Modulation at the off-line ordinate adds little once N ≥ 32.
- **Negative count.** It equals the number of off-line pairs.
- **A finite rung is complete here.** T_D, the Gram matrix of D exponentials, is positive semidefinite iff all |z_j| = 1. So the rung at L ≈ (D−1)ℓ/2 is a complete RH test, and that is where it catches DH (`funcfield/ff_dh.png`). For ζ, DH survives until L ≈ 1.86.

## 7. What a surface for Spec Z would have to supply

- **Not a margin.** Curves have no lasting margin. The Hodge index theorem supplies semidefiniteness, and the floor is honestly 0 beyond g log q.
- **What curves get from their geometry.** The form becomes a Toeplitz form of a finite positive measure at one scale. The prime side sits on the lattice ℓZ. H¹ is finite-dimensional, so the zeros are finite modulo a period. P(q^{−1/2−ir}) has exponential type gℓ, so a compactly supported annihilator exists (Paley-Wiener).
- **What ζ lacks.** The log p are linearly independent and the zero density grows like log T. Ξ has infinite exponential type, so no compactly supported test annihilates its zeros. λ_min(L) is therefore positive at every L but super-exponentially small.
- **The requirement.** A Spec Z surface would need positivity of an infinite-rank form. It would also need an algebraic account of ζ's near-kernel, that is, tests with ĝ ≈ Ξ·φ̂, the analogue of P(Frob)·φ. That smallness should be forced by a correspondence calculus, not measured.
- **Fingerprints a finite ladder cannot reproduce.** These are steps at every q^k, an exact algebraic kernel, and completeness at a finite rung. Spec Z has no finiteness to supply them.

## Reproduce

Run these with `[local engine dir]/venv/bin/python` in `gate1/funcfield`; plots use system `python3`.

```
curves.py; dh_search.py; dh_select.py; ff_theory.py; t_zerosum.py
run_grid.py <NAME>; run_dh_fail.py <DH>; run_dh_fail96.py <DH> 768
analyze.py; python3 plots.py
```

No Lean, no repo edits.

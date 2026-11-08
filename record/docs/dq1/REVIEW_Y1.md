# REVIEW_Y1: bb's review of wave-4 Y1 (the zero-free full-class Weil rung, L = 0.5 … 1.495)

2026-11-01. **AI review by bb, NOT an operator read-back.** No Lean or lake was run. Every run used copies in bb's scratch directory
(y1rep/, y1schur/) and wrote only there. No team file other than this one was written.

**Object.**
- dq1/Y1/memo.md **0438fab0a0844882442aad0c4691d2fe** (681 lines; it supersedes d9ee56a0, and only §6.2 changed).
- As-run code: y1_fz2 94276e2c, y1_lib 5c9279db, y1_chol abe0f3f7 (fixed) / acdaa223, y1_assemble 8863fc1b, and x1copy/x1_schur_iter
  5de59f8f (identical to X1's).
- Records: Z7s_L1.495 result.json eff82099 and certificate.json 7694b4a0; Z6s_L1.4d result.json 39039132; schur_roundup_Y1.json
  942af38c.

## Verdict

| # | Item (the lead's list) | Verdict |
|---|---|---|
| 1 | **§2: is the prime-side low band really zero-free?** | **YES. The chain C1–C9 is re-derived step by step and PROVED** (§1). It uses the explicit formula read from the prime side, the identity φ + ψ² ≡ 1 (so the pole terms recombine exactly), the Schur bound, monotone Ω, and Zhu (13) for the tail and coupling. No zero, RH-to-height or zero count enters the head, the operator bound or the tail. **1.15 vs X1's banking value** (detail below the table) |
| 2 | **Soundness checklist on y1_fz2 / y1_lib** | **PASS** (§2) |
| 3 | **VOID 1.4 runs** | **Correctly VOID, and both are fail-safe.** 1.4b's 2⁻²⁶⁰ tail radius and 1.4c's 2048-bit Bessel radius 1.6e−29 each made the ladder refuse; neither produced a certificate. **Z6s_L1.4d (result 39039132, 5.8947e−78) is the certificate of record ✓**, run with as-run y1_fz2 94276e2c at hiprec 3072. My independent β and η for 1.4d match |
| 4 | **Calibration** | **Confirmed against the files.** Gdiv at 0.555: ζ certified ≥ 2.4832e−8, the twin is refused in the even sector (float λ_min −0.0449) and passes in the odd sector at 1.1227. H at 1.15: both parities are refused, and H is **certified negative at −0.31011143366 ± 3.8e−12** on a fixed deg < 64 vector, with ζ +0.69699 on the same vector, using y1_geom, prime side only. EP5 at 1.495: ζ is certified (Z7s), and EP5 is W1-negative from 1.493945 (V_128, Arb), which carries to 1.495 by support monotonicity ✓. Refusal is automatic for a sound certificate. The informative half, **ζ passing with identical parameters**, holds in all three |
| 5 | **Class level at 1.75 on V_192** | **Consistent with REVIEW_Y4:** DH even ≤ −2.2132e−23 and odd ≤ −7.1717e−21 in Q-orthogonal parity sectors give κ_DH(1.75) ≥ 2, now reproduced by Y1's own zero-free code. ζ even ∈ [7.9431e−101, 8.0235e−101] (verified Cholesky / certified Rayleigh quotient) |
| 6 | **Lemma B and twist invariance** | **Both PROVED ✓ (re-derived; §3).** Nit: the Lean name `psd_compact_symbol_iff_nonneg` states only the ⇒ direction |
| R | **Independent rerun of Z7s_L1.495** | **REPRODUCED from copies** (§4). Every constant, the head blocks and λ_A in both parities are identical. The final c = [2.96488828090390e−96 ± 4.86e−111] overlaps Y1's ball and rounds to the same 2.9648e−96 |
| — | **Overall** | **PASS. The zero-free full-class rung to L = 1.495 is sound in the Arb trust class** (same-session code; checks as listed). Two nits (§2 N-1, N-2) and a Lean naming nit. Release and any outside use are the user's |

**Detail for item 1 (1.15 vs X1's banking value).** Y1's 1.4208e−43 sits above X1's 1.4125e−43, and **this is expected, not a flag**:
- X1's low band is a *truncated* zero sum of non-negative terms, so its value is ≤ the exact low band.
- Y1 evaluates that same low band *exactly* on the prime side.
- Both values are lower bounds on λ*(1.15). Both lie below X1 §17's certified upper bound 4.8118e−43.
- The order is not uniform: at L = 1.0, Y1's 3.9736e−30 is *below* X1's 4.2169e−30. That is the signature of different
  parameter slack, not of an error.

## 1. The §2 chain (re-derived)

- **(C1) The split.** ĥφ is the transform of h⋆φ̌, supported in [−2L′, 2L′]. ĥψ² = |ĝ₁|² with g₁ = g − g⋆χ̌ ∈ C_c^∞(−L′, L′), because
  χ̌ = (sin Tx/πx)·K̂₁ and K̂₁ is supported in [−ε/2, ε/2] (sinc^k has type ka = ε/2) ✓.
  - The prime functional is Σ_{log n ≤ 2L′}, because the test functions are supported in [−2L′, 2L′] ✓.
- **(C2) The Schur bound.** ⟨P_{L′}g₁, g₁⟩ ≤ λ‖g₁‖² = λ(1/2π)∫|ĝ|²ψ² ✓. The bound uses prime data only.
- **(C3) The poles.** φ + ψ² = 1 as entire functions, so the pole terms sum to ĥ(±i/2) exactly ✓.
  - Then W = Ω − φ·comb − ψ²λ with φ = χ(2 − χ) ∈ [0, 1] ✓.
- **(C4) The floor beyond T♯.** χ(t) = P(S ∈ [t − T, t + T]) ≤ tail(|t| − T) for S ~ K₁ ≥ 0 with unit mass, so φ ≤ 2χ ≤ 2 tail.
  - With φ ≥ 0 and A ≥ λ: φcomb + ψ²λ = λ + φ(comb − λ) ≤ λ + φ(A − λ).
  - Ω is even and increasing on t ≥ 0 ✓. So β = Ω(T♯) − λ − 2tail(T♯ − T)(A − λ) ✓.
- **(C5) The η term.** ψ ≤ tail(T − t) + tail(T + t) ≤ 2tail(T − T₁) ✓, and ψ²(comb − λ) ≥ −ψ²(A + λ) ✓.
- **(C6) Dropping the high band.** POLE + β‖g‖² + (1/2π)∫_{<T♯}|ĝ|²(W − β) ≥ R̃, with the η loss confined to |t| < T₁ ✓.
- **(C7) The Legendre basis.** The Legendre system is an orthonormal basis of L²[−L, L]. R̃ is a bounded form there (the pole
  functionals and the band-limited part are L²-continuous). So the infimum over C_c^∞ is ≥ λ_min of the infinite matrix ✓.
  - Parity decoupling: the cross term is odd in t and W₁ − β is even, which gives the pole signs ±2 ✓.
- **(C8) Tail and coupling (Zhu (13)).**
  - |j_m| ≤ 1 and |j_n(x)| ≤ xⁿ/(2n+1)!! give ∫₀^X xⁿ = X^{n+1}/(n+1) ✓.
  - The pole entry is bounded through i_n(z) ≤ zⁿe^{z²/2}/(2n+1)!!, from the series ✓.
  - ‖C_AD‖ ≤ √(max row · max col) (Schur), using √(2n+1)K_n decreasing for n > eX/2 (asserted) ✓.
- **(C9) Verified Cholesky.** A_true − cI − LmLmᵀ is enclosed by R, so λ_min ≥ c − ‖R‖_F ✓ (Weyl).

## 2. Code (y1_fz2 94276e2c, y1_lib 5c9279db)

- **R-round.**
  - λ strings: schur_roundup_Y1.json shows used > Arb sup at all 11 L′. **I re-ran X1's Schur code (copy, 5de59f8f) at L′ = 1.645,
    1.6, 1.55 and 1.5.** The Arb sups are reproduced exactly; at 1.645 the sup is [5.2138303988189264874… ± 1.6e−25] < 5.213830398818928.
    (This is a rerun of X1's code, whose method I reviewed in REVIEW_X1_S1517 §1.)
  - η, ω_max, ‖C_AD‖ and DD use `.upper()`; β, λ_A, λ_D and c use `.lower()` ✓.
- **Scalars, independent.** My own mpmath code reproduces Y1's A, Ω(T♯), tail(T♯ − T), ψ_top, β, η and Ω(0) to every printed digit,
  for both Z7s_L1.495 and Z6s_L1.4d:
  - β = 0.255467388739 and 0.250888872528;
  - η = 2.06425e−100 and 1.00300e−78;
  - A = 14.967020626830648347 and 14.323245461857008197.
- **R-box.**
  - The quadrature remainder (Trefethen 19.3) is applied per panel with the actual n. M = e^{2b}·sup|ω| on a rectangle containing
    the Bernstein ellipse ✓. The error is added entrywise as a radius (2/π)√((2m+1)(2n+1))·E_tot ✓.
  - The |Ω| rectangle bound covers **both** ψ(¼ + iz/2) and ψ(¼ − iz/2), by conjugation symmetry of the rectangle ✓. The pole assert
    (Re w > 0, or Im w > 0) is correct for both terms. The boundary is covered by Arb balls, and I checked that arb(ball, r) *adds*
    radii, so there is no coverage gap.
  - |χ(z)| ≤ (2/I_k)(k/(k−1))cosh(a|Im z|)^k re-derived, from |sinc w| ≤ cosh(Im w)·min(1, 1/|Re w|) ✓. Then |ψ| ≤ 1 + |χ| and
    |φ| ≤ |χ|(2 + |χ|) ✓.
  - Kernel tails: cumulative rigorous acb.integral, a far bound in [0, c_k a^{−k}X_f^{1−k}/(k−1)], and a Lipschitz radius c_k·rad ✓.
  - Bessel: upward recurrence at HIPREC with radii carried, switching to the rigorous ball [0 ± xⁿ/(2n+1)!!]. Its +1-bit margin
    absorbs the float log-tracking. **Failure is fail-safe:** wide radii make the ladder refuse, as in 1.4c.
- **The three optimisations.**
  - (a) Exact ψ² from T₁ = T* ("star"): this only moves the T₁ breakpoint, and any T₁ < T is sound ✓.
  - (b) Wide ellipses: sound, because M is taken on the wider ellipse and the pole assert guards Ω ✓.
  - (c) Adaptive Bessel precision: radii are carried, so this is a precision choice only ✓.
- **R-vac.** No Telperion `prove`. The Lean layer (§11) checks out:
  - floor_beyond_Tsharp, eta_step, chol_floor and shift_modulation are **true** (checked by hand);
  - zero_free_window_L14 is a pure implication, as Y1 says.
- **Nit N-1.** `dd *= 2` ("generous remainder allowance", inherited from X1's pilot) covers the DD terms beyond N + 400 without a
  bound. It is immaterial (DD ≈ 1.6e−209 against β ≈ 0.255), but replace it with the same ratio test used for tailsum.
- **Nit N-2.** Z7s's as-run Cholesky JSONs were truncated at an fmpz field, and λ_A was "recovered" from the truncated text. That
  provenance is acceptable, since the λ_A string precedes the break and the fix is in abe0f3f7. My in-process rerun (§4) is the
  independent check.

## 3. Lemma B and twist invariance

**Lemma B.**
- {ĝ|_I : g ∈ L²(−L, L)} is dense in L²(I). If f ⊥ all of them, then f̂ vanishes on (−L, L). f has compact support, so f̂ is entire,
  hence f̂ ≡ 0 and f = 0.
- F is L²(I)-continuous for bounded σ. So a set of positive measure where σ < 0 yields a negative value ✓.
- This kills every *separately* certified band. The coupled multi-band certificate remains open, as Y1 says.

**Twist invariance.** τ_s M_θ = e^{−iθs}M_θ τ_s. So M_θ* P M_θ = P_θ (twisted) is unitarily equivalent to P, and λ_max(P_θ) = λ_max(P)
✓. Together with the Ritz lower bound (compressed λ), this caps Schur-weight gains at about 0.4–1.6% ✓.

## 4. Independent rerun of Z7s_L1.495: REPRODUCED

**Setup.**
- Copies of y1_fz2 94276e2c and y1_lib 5c9279db, with Z7s's params unchanged except skip_chol = false (Cholesky in-process, so
  the split-job JSON path is not used).
- 4 workers. The Gauss rules at 4096 bits were **recomputed from scratch** (no cache copied).
- Cost: 2267 CPU-s, 1115 s wall, peak RSS 11.1 GB main and 12.0 GB children.

**Results.**

| quantity | bb rerun | Y1 (result.json eff82099 / certificate.json 7694b4a0) |
|---|---|---|
| A, η, β, ω_max, nodes, quad err, Bessel radius max, ε_C, DD, λ_D | identical | — |
| head_block (12 × 12 printed blocks, both parities) | **identical** | — |
| λ_A even | [2.96494518682776e−96 ± 3.50e−111] | [2.96494518682776e−96 ± 3.50e−111] (recovered) |
| λ_A odd | [6.88094171542273e−92 ± 2.73e−107] | [6.88094171542273e−92 ± 2.73e−107] (recovered) |
| ladder | f = 0.999 first rung, ‖R‖_F ≈ 9.86e−110 | the same |
| **full-class c** | **[2.96488828090390e−96 ± 4.86e−111]** | [2.96488828090386e−96 ± 3.51e−111] |

The two final balls overlap; they differ only in the last subtraction, done in-process versus by y1_assemble. Both round down to
**2.9648e−96**. Y1's recovered λ_A values are confirmed.

**What this does and does not establish.** This is a reproduction with the same code, so it checks determinism, the
recovered values and the as-run hashes. Independence comes from three other checks:
- my scalar recomputation (bb_scalars.py, mpmath);
- the code read in §2;
- Y1's own x1_geom cross-check of the head (V3), which bb did not re-run.

**Not done.** An independent evaluator for the full 3694-mode head. The rung remains same-code-reproduced, with independent
checks of every scalar and of the method.

## bb's files

| file | md5 |
|---|---|
| y1rep/bb_scalars.py (independent A, β, η) | 8de98b3e6abe583b3643a61c92c9d748 |
| y1schur/bb_schur.py / bb_schur.out (Schur at 1.645, 1.6, 1.55, 1.5) | f55de3dd4f268146b18ffdc39edfa202 / 752746865a25677ee3631fbd114caac6 |
| y1rep/out/Z7s/result.json (full rerun) | 7823a093333d4512f86fa397071ad8e3 |

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

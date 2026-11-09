# Gate 5: a weighted, trace-type genus on the window-restricted Weil form

Date 2026-10-12. Agent of session 23. AI work, not reviewed. conjecture1_proved = False. Nothing here is progress on RH.

* Revised after the e9 weighted-genus memo (`[auditor's tree]/weighted_genus/WEIGHTED_GENUS_2026-10-12.md`, also AI work and
  not reviewed). Its target G(T) = Σ_{|γ|≤T} 1/|ρ| = (1/2π) log²(T/2π) − 0.0345 is cited, not recomputed.
* Scripts and outputs are in `gate5/genus/`.
* Labels: PROVED (with citation), COMPUTED, CONJECTURED, SPECULATIVE.

## Verdict: PARTIAL

**The candidate.** There is a real-valued, trace-type dimension on the window-restricted Weil form that reproduces the
weighted genus. Let w(t) = 1/|t| on a ≤ |t| ≤ T, take K_w to be the Fourier multiplier w compressed to [−L, L], and
normalise by the window length:

  D(L, T) = tr(W_L ∘ K_w) / 2L.

This is a Murray-von Neumann-type dimension per unit of scaling length.

**What D gets right.**

* **ζ (COMPUTED).** D − G(T) is constant in T to 3e−4 (0.0149, 0.0151 and 0.0148 at T = 1e2, 1e3 and 1e4, L = 3). The
  archimedean part alone carries all the growth.
* **Curves (COMPUTED).** The same functional gives slope 2g (log q/π) in log T, to within 1.5%.
* **Exact identity.** D satisfies one exact identity, Weil's explicit formula: zero side = archimedean + poles − primes.

**Why it is only PARTIAL.**

* **Position- and sign-blind.** Moving DH's off-line zeros onto the line changes D by at most 1.1e−5. This is the same
  status as the Connes-Moscovici prolate count.
* **The window does not fix T.** T is a free parameter. The window's own resolution scale is T* = 2πe^{2L}, which gives
  D ≈ 2L²/π, 16 times the BS target L²/(8π) (the target corresponds to T = √x = e^{L/2}).
* **The identity is Lefschetz-shaped, not Riemann-Roch-shaped.**

The raw counts from the first pass (§5) remain a negative result.

## 1. The truncation height T for each candidate (scope note)

L = log x throughout, and the BS target is G(√x) = (1/8π)L² + O(L). Each candidate is calibrated against the following
T:

| candidate | T it is calibrated against | value at that T |
|---|---|---|
| weighted trace D(L, T) | T is free: any T ≫ 1/L, with D = G(T) + c(L) and c(L) = 0.03, 0.02, 0.015 at L = 1, 2, 3 | target if T = e^{L/2} is supplied |
| D at the window's resolution | T* = 2πe^{2L} (Landau band; the near-kernel matches zeros up to about 2πe^{2L+½}) | (1/2π)(2L)² = 2L²/π = 16 × target |
| D at T = x = e^L | (no intrinsic reason) | L²/(2π) = 4 × target |
| raw counts (§5) | T* | exponential in L |

The test function f = g ∗ g̃ reaches prime powers up to e^{2L} = x². If the scale is instead read as X = e^{2L} (the
largest prime power the form sees), then T* = 2πX and the window resolves zeros to height about X rather than √X. Either
way, **the window over-resolves.** To land on √x by Landau matching, a window must have half-width about L/4. Nothing in
the form selects that.

## 2. Number field: the weighted trace (`wtrace.py`, float64; the two sides of the explicit formula cross-check)

The test function is f(s) = (1 − |s|/2L)₊ κ(s), with κ(s) = (Ci(T|s|) − Ci(a|s|))/π and a = 1. Its transform is
f̂ = (1/2π) w ∗ 2L sinc²(L·), so D = W(f) = Σ_ρ f̂(γ).

**Validation.** The zero side (zeros up to 541) and the explicit side (the u-space terms of gate3's engine) agree to
within 7e−3 at every one of nine (L, T) pairs, L = 1, 2, 3 and T = 30, 100, 300 (COMPUTED).

| L | T | archimedean | poles − primes | D (explicit) | D (zeros) | G(T) (e9) |
|---|---|---|---|---|---|---|
| 1 | 100 | 0.604 | 0.623 | 1.227 | 1.222 | 1.184 |
| 2 | 300 | 1.798 | 0.568 | 2.366 | 2.363 | 2.344 |
| 3 | 1e4 | 8.080 | 0.551 | 8.631 | (beyond the zero list) | 8.616 |

Growth (COMPUTED, L = 3):

* The archimedean part equals G(T) − 0.5366, constant to 4 digits for T = 1e2 to 1e4.
* Poles minus primes is a bounded constant, about 0.55.
* So **all the log² growth is archimedean**. This confirms e9 on the window form itself.

Conductor (COMPUTED). The DH archimedean term minus ζ's equals (1/π) log 5 · log T + 0.0533, exact to 4 digits for
T = 1e2 to 1e4. This is e9's finite-place term, linear in log T.

## 3. Curve calibration (`wtrace_ff.py`, zero side over all periodic lifts, L = 2gℓ + 1)

| object | q, g | slope of D in log T (T = 50 to 200) | 2g log q/π |
|---|---|---|---|
| E2_ss / E2_ord | 2, 1 | 0.4420 / 0.4420 | 0.4413 |
| E3_ord | 3, 1 | 0.6893 | 0.6994 |
| two genus-3 curves over F₃ | 3, 3 | 2.1101 / 2.1123 | 2.0982 |
| DH1 (degree 6 over F₃, 2 off-line pairs) | 3, "3" | 2.1117 | 2.0982 |

So D ≈ 2g (log q/π) log T + O(1) (COMPUTED; the slope is PROVED by the constant zero density 2g log q/2π).

* The constant depends on where the lowest angles sit, an O(1) effect.
* Curves of equal degree get the same slope whether or not they satisfy RH.
* Moving DH1's off-line zeros onto the line changes D(200) from 12.241 to 12.221.

The earlier integer calibration still stands (PROVED; COMPUTED on 109 curves). n − dim ker T_n = d, the number of
distinct Frobenius eigenvalues, so the integer count fails for repeated eigenvalues (y² + y = x³ and x⁵ over F₄). The
weighted trace has no such defect, because it counts eigenvalues with multiplicity.

## 4. Riemann-Roch, positions, and where the sign must come from

**Identity.** D obeys Weil's explicit formula exactly: the H¹ side (zeros) equals the archimedean term plus the H⁰/H²
side (poles) minus the fixed points (primes). On curves this is the Grothendieck-Lefschetz trace formula, not
Riemann-Roch.

The weighted reading of Riemann-Roch is still informative:

* The "genus term" of D is the archimedean term, (1/2π) log²(T/2π) − 0.54.
* The finite places add only conductor terms.
* The van der Geer-Schoof defect sits on the finite-place side. In arb, h⁰(d) − h⁰(−d) = d to 4e−149 (`tate_rr.py`), so
  the defect is the constant ½ log|Δ_Q| = 0. In weighted terms it is the coefficient of the finite-place slope:
  (1/π) log f · log T has slope 0 for Q. Truncating theta to the window breaks the identity for |d| > L − 0.875 rather
  than filtering it.
* So vdG-S cannot produce the archimedean log² (COMPUTED, plus the identity above).

**Positions (COMPUTED).** D is position-blind:

* DH (ζ-side): moving the off-line zeros onto the line changes D by 3e−6 to 1.1e−5 for L = 1–3 and T = 100–200.
* Curve DH1: the change is 0.02, with the slope unchanged.

A linear functional of the zero measure can see only mass, weighted by about 1/|t|. Off-line zeros have the same mass.
Any operator whose counting function matches Riemann-von Mangoldt passes the same test. That covers the prolate operator
and also the Krein spectral shift between Q_∞ + poles and W_L, which is integer-valued and reduces to the archimedean
staircase of §5.

**Where the sign would have to come from (PROVED for the equivalences; SPECULATIVE beyond them).**

* **On a curve.** The Toeplitz form T_n is positive semidefinite for all n exactly when the Frobenius spectral measure
  on the circle is positive, i.e. when all |z_j| = 1 (Carathéodory-Toeplitz/Herglotz). The trace c₀ = 2g is the total
  mass of that measure. The sign is the positive-definiteness of the same measure along the Frobenius translations
  T[a,b] = c_{b−a}.
* **For ζ.** W(g ∗ g̃) ≥ 0 for all g is Weil's criterion: the distribution Σ_ρ e^{iγu} is positive definite in the
  scaling variable u (Bochner).
* So **D and the sign are the mass and the positive-definiteness of one measure, the spectral measure of the scaling
  flow on "H¹".** A trace sees the first and cannot see the second.
* A sign-carrying companion would be quadratic in the form, for instance the weighted negative part
  D⁻(L, T) = tr(K_w^{½} W_L⁻ K_w^{½})/2L. It vanishes for all L if and only if RH holds; for DH it is positive from
  L ≈ 1.71. It is not computed here (SPECULATIVE).
* A BS-type proof needs a reason for D⁻ = 0 that comes from the scaling direction itself: the analogue of Frobenius
  being unitary for a polarization (Rosati/Hodge index), acting on a space whose weighted dimension is D.

**What BS would still need (SPECULATIVE).**

* A weighted Riemann-Roch whose degree varies at a fixed scale. Here L fixes both, and T must be supplied by hand.
* A Frobenius vanishing lemma for x ↦ x^λ.
* Amplification inside a tower at fixed genus. With D(√x) ≈ L²/8π, the condition q > (g + 1)⁴ is satisfiable (template).

## 5. Raw counts from the first pass (negative result, kept short)

* **Archimedean negative index (COMPUTED; the rule is CONJECTURED).** n₋ = ⌊2Lr₀/π + c⌋ exactly for k ≤ 24 (`arch_jumps.py`).
  * The constants: c = 0.5090 for ζ, −0.3900 for ζ with the poles, 0.3482 for DH.
  * This is a Weyl law with a bounded Maslov-type constant (Landau-Widom 1980).
  * The curve analogue is P¹'s n − 1, so this is the degree, not g. It grows linearly in L, not as L².
* **Near-kernel count below 0.1.** It is about 2e^{2L}/q and depends on the threshold. The count transports the curve
  identity n − nullity = 2g to within 1.6: (Landau degrees of freedom in |r| < T*) − count = 2N(T*). That gives
  g = N(T*) ≈ x²(2 log x − 1), exponential in L (`nk_index.py`).
* **Integer counts on curves.** The negative index of the form equals the number of off-line pairs (the RH defect). The
  archimedean-plus-pole index is n − 1 for P¹ and 1 for g ≥ 1 (`ff_genus.py`).

## Citations

* e9 weighted-genus memo: cited for G(T), the conductor split and the prolate status (Connes-Moscovici
  arXiv:2112.05500, taken from that memo).
* Checked on arXiv listings: Connes-Consani 2205.01391, 1603.03191 and 1805.10501; van der Geer-Schoof math/9802121.
* Checked on Crossref: Landau-Widom, J. Math. Anal. Appl. 77 (1980) 469; Schoenfeld, Math. Comp. 30 (1976) 337.
* From memory: Littlewood 1914; Bombieri, Sém. Bourbaki 430; Weil's positivity criterion; Carathéodory-Toeplitz;
  semisimplicity of Frobenius.

## Reproduce

Run in `gate5/genus` with `[local engine dir]/venv/bin/python` (BLAS threads pinned to 1):

* `wtrace.py` (about 3 s)
* `wtrace_ff.py` (about 6 s)
* `tate_rr.py`
* `ff_genus.py`
* `arch_index.py`
* `arch_jumps.py` (about 15 min)
* `nk_index.py`

Outputs go to `out/`. No Lean, no repository edits, and [local path] auditor's tree is untouched.

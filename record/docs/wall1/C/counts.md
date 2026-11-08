# WALL-1 track C: how fast do the fakes' off-line zeros accumulate?

2026-10-14. Track C (numerics) of WALL-1. All AI work, same session, and **unverified** until bb or another session
re-runs it. conjecture1_proved = False. This is not progress on RH. It measures how three known fakes fail RH, so that
the density half of the lead's decomposition has numbers attached.

## What was measured

For each fake f we count

  N_off(σ0, T) = #{ρ : f(ρ) = 0, Re ρ > σ0, 0 < Im ρ ≤ T},

with multiplicity, at σ0 = 0.55, 0.6, 0.7 and 0.8. The cutoffs are strict: a zero exactly at σ0 would not count, and
none lies within 1.8·10⁻⁵ of any cutoff (see the knife-edge section). The three fakes are:

- **EP5** = ζ(s)L(s,χ₋₂₀) + L(s,χ₋₄)L(s,χ₅), the Epstein zeta of x² + 5y² up to a factor. Range: T ≤ 3000.
- **EPQ2** = ζ(s)L(s,χ₋₂₀) − L(s,χ₋₄)L(s,χ₅), the form 2m² + 2mn + 3n². Range: T ≤ 3000.
- **DH**, the Davenport–Heilbronn function. Its coefficients are periodic mod 5, namely (0, 1, κ, −κ, −1), with
  κ = (√(10−2√5) − 2)/(√5 − 1). Range: T ≤ 10000, since DH is cheap to evaluate and its off-line zeros are sparse.

**ζ for contrast.** ζ has no off-line zeros anywhere in these ranges. Platt and Trudgian (2021) verified RH up to height
3·10¹² (FROM MEMORY; not recomputed here). Track H's harness also recomputes ζ to T = 2000 and finds every zero on the
line (wall2/H/out/zeros_check.txt).

## Method (COMPUTED: scripts in wall1/C/)

1. **Evaluator** (`core.py`). Each fake is built from Dirichlet series with periodic coefficients. Each series is summed
   directly up to qN and then closed with a 12-term Euler–Maclaurin tail per residue class, i.e. the Hurwitz-zeta
   decomposition done in vectorised double precision. The cutoff is N ≈ 3(|t| + 27)/(2π) + 10. Against mpmath
   (dps 25), the worst relative error is 9·10⁻¹² at t ≈ 4000 and 3·10⁻¹² for t ≤ 2000 (`validate_core.py` →
   `out/validate_core.txt`).
2. **Right edge σ_max, where each function is provably zero-free.** We bound the sum of all non-leading terms against
   the leading term, using the explicit coefficients.
   - **EP5**: the leading coefficient is b(1) = 2, and Σ_{n≥2} |b(n)/2| n^{−σ} = 0.095 at σ = 2.5.
   - **DH**: a(1) = 1, and Σ_{n≥2} |a(n)| n^{−2} ≤ ζ(2) − 1 = 0.645.
   - **EPQ2: be careful here.** Its first coefficient is **b(1) = 0**: the form 2m² + 2mn + 3n² does not represent 1.
     The leading term is therefore 2·2^{−s}, and the bound becomes Σ_{n≥3} |b(n)/b(2)| (2/n)^{σ} = 1.42 at σ = 2,
     0.94 at σ = 2.5 and 0.69 at σ = 3. So σ_max = 2.5 is valid for EPQ2, but only just. A cruder "ζ(σ)² − 1" bound,
     which assumes b(1) is the leading term, would not apply to EPQ2.
   - **Direct check** (`strip_check.py` → `out/strip_check.txt`). The winding number around
     [σ_max − 0.3, 3.2] × [0.5, T_max] is 0 for all three functions, and no located zero has σ > σ_max − 0.3.
     The largest real parts found are 1.0110 (EP5), 2.1416 (EPQ2) and 0.8978 (DH).
3. **Argument principle** (`count.py`). The t-range is cut into blocks of height 10. For each block, and for each σ0,
   the winding number of f around [σ0, σ_max] × [T_k, T_k+1] is assembled from shared edge pieces. The argument is
   tracked by sampling every 0.02 and bisecting any step with |Δarg| > π/4. The strip |t| ≤ 0.5 is handled
   separately, with (s−1)f for EP5 and EPQ2 to remove the pole; there are no real zeros in (0.55, σ_max) for any of
   the three.
4. **Locating and refining zeros.** In every block with a zero, the rectangle is subdivided until each piece holds one
   zero. Newton's method is then run from the centre of the piece, and the zero must land inside that piece. The run
   enforces that the located zeros match the argument-principle count in every block and at every σ0; any mismatch
   would be flagged. **Every run finished with 0 flags.** The zero lists are `out/{EP5,EPQ2,DH}_zeros_all.csv`
   (σ, t, |f| at the zero ≤ 8·10⁻¹², flag), with 784, 622 and 531 zeros in σ > 0.55 and no duplicates (`merge.py`).
5. **Robustness rerun** with initial spacing 0.0125 instead of 0.02: EP5 and EPQ2 to T = 1000, DH to T = 3000. **0 of
   101 / 101 / 301 blocks differ** (`out/*_dz0.0125_blocks.csv`; compared in `tables.py`).
6. **Fits** (`fit.py` → `out/fits.txt`, `out/fits.json`, `out/N_off.png`). Three fits are run on the cumulative counts:
   N = cT through the origin, N = cT + b, and log N = θ log T + const. The fit range is T ≥ 100 for EP5/EPQ2 and
   T ≥ 500 for DH. The ± values come from a stratified block bootstrap: 100-wide t-bins are resampled within strata of
   5 consecutive bins, 2000 times.

Run log: the EP5 2120–3000 job crashed once, from a Newton divergence (a NaN) inside localisation; counting was not
affected. Newton now bails out and the piece is subdivided further. The range was re-run as 2120–2600 and 2600–3000.
For a few minutes 5 processes ran instead of 4 (the short strip check); swap stayed at 0.

## Validation

**Named zeros, all reproduced** (from `out/*_zeros_all.csv`):

| fake | expected | found |
|---|---|---|
| EP5 | 0.93766690670 + 29.98339523516i | 0.937666906700 + 29.983395235156i |
| EPQ2 | 0.86238551488 + 41.76697325913i | 0.862385514878 + 41.766973259126i |
| EPQ2 | 0.83666006753 + 56.18314506997i | 0.836660067531 + 56.183145069971i |
| DH | 0.8085 + 85.70i (approx.) | 0.808517182457 + 85.699348485378i |

**The earlier B1 list was incomplete.** The earlier B1 scan (bridge/B1/t3b) reported 18 EP5 zeros with
1/2 < σ ≤ 1.2, t < 200. The true number in σ > 0.55 is **35**. Track B found the same independently. The first
missing zero is 0.932969697485 + 15.668249531278i.

**Agreement with bb's independent cross-session counts:**

| EP5 range | σ0 = 0.6 / 0.7 / 0.8, bb | same, track C |
|---|---|---|
| 0 < t ≤ 200 | 31 / 22 / 15 | **31 / 22 / 15** |
| 5 < t ≤ 1000 | 191 / 119 / 66 | **191 / 119 / 66** (no zero has t ≤ 5) |

Track B's same-session argument-principle count on [σ0, 1.3] × [5, 200] also gives 31/22/15.

**Track H's full-zero harness** (wall2/H/out/zeros_check.txt) combines these off-line lists with its own
on-line and near-line (0.5 < σ ≤ 0.55) zeros. At T = 2000 the totals close exactly against N(T) from the argument
principle, with 0 blocks mismatched for EP5, EPQ2 and DH. The off-line inputs it used (487, 393, 80) are the
T = 2000 entries below.

**30-digit spot check** (`validate_zeros.py` → `out/validate_zeros.txt`). Five zeros per fake were checked, spread
over the whole t-range up to t = 2996 (EP5), 2998 (EPQ2) and 9992 (DH). Two independent routes were used:
- **Route A**: mpmath's Hurwitz-zeta-based `dirichlet` and `zeta` at dps 34, with findroot.
- **Route B**: separate Euler–Maclaurin code written in mpmath arithmetic (N = |t|/2 + 60, 34 Bernoulli terms), with
  findroot started from route A's root.

Results:
- Routes A and B agree to |ρ_A − ρ_B| ≤ 2.4·10⁻³⁸ for all 15 zeros.
- The double-precision CSV values are within 4·10⁻¹² of the 34-digit zeros.
- The functional equation Λ(s) = Λ(1−s), with Λ = (√5/π)^s Γ(s) Z for EP5/EPQ2 and Λ = (5/π)^{(s+1)/2} Γ((s+1)/2) f
  for DH, holds to a relative error ≤ 9·10⁻³².
- The mirror zero 1 − ρ̄ is confirmed in every case (|f| ≤ 7·10⁻²⁶).

**Knife edges.** These are distances |σ − σ0| for the zero nearest each cutoff, among all located zeros. The zeros
are accurate to about 10⁻¹², so none of these is ambiguous.
- EP5: **0.79977772317 + 61.14025571i lies 2.2·10⁻⁴ below 0.8, so it is *not* counted at σ0 = 0.8.** This is why the
  EP5 count at 0.8 is 15 at T = 200, not 16. The closest EP5 zeros overall are 1.9·10⁻⁴ (0.55), 4.2·10⁻⁴ (0.6),
  1.7·10⁻⁴ (0.7) and 1.8·10⁻⁴ (0.8; the zero is 0.80018293 + 1691.552i).
- EPQ2: 1.2·10⁻⁴, 3.0·10⁻⁴, 6.6·10⁻⁴ and 1.1·10⁻³.
- DH: 5.4·10⁻⁴, **1.8·10⁻⁵** (0.60001811 + 8116.171i, counted at 0.6), 2.0·10⁻⁴ and 3.6·10⁻³.

## N_off(σ0, T) at checkpoints (COMPUTED: count.py, tables.py → out/tables.md)

### EP5

| T | σ0=0.55 | σ0=0.6 | σ0=0.7 | σ0=0.8 |
|---|---|---|---|---|
| 100 | 13 | 12 | 10 | 8 |
| 200 | 35 | 31 | 22 | 15 |
| 500 | 105 | 86 | 60 | 36 |
| 1000 | 227 | 191 | 119 | 66 |
| 1500 | 359 | 296 | 186 | 97 |
| 2000 | 487 | 402 | 247 | 124 |
| 2500 | 640 | 523 | 315 | 155 |
| 3000 | 784 | 636 | 375 | 187 |

### EPQ2

| T | σ0=0.55 | σ0=0.6 | σ0=0.7 | σ0=0.8 |
|---|---|---|---|---|
| 100 | 12 | 11 | 11 | 11 |
| 200 | 27 | 23 | 19 | 18 |
| 500 | 86 | 72 | 54 | 50 |
| 1000 | 186 | 152 | 118 | 97 |
| 1500 | 284 | 227 | 173 | 144 |
| 2000 | 393 | 305 | 231 | 190 |
| 2500 | 513 | 389 | 293 | 236 |
| 3000 | 622 | 471 | 350 | 283 |

### DH

| T | σ0=0.55 | σ0=0.6 | σ0=0.7 | σ0=0.8 |
|---|---|---|---|---|
| 500 | 10 | 9 | 7 | 4 |
| 1000 | 27 | 24 | 17 | 7 |
| 2000 | 80 | 69 | 39 | 14 |
| 3000 | 127 | 111 | 66 | 19 |
| 4000 | 184 | 162 | 89 | 25 |
| 5000 | 241 | 207 | 110 | 32 |
| 6000 | 290 | 252 | 134 | 40 |
| 7000 | 343 | 299 | 162 | 45 |
| 8000 | 398 | 347 | 189 | 50 |
| 9000 | 463 | 396 | 212 | 55 |
| 10000 | 531 | 458 | 238 | 62 |

### Local density (zeros per unit height, by window)

| EP5 window | 0.55 | 0.6 | 0.7 | 0.8 |
|---|---|---|---|---|
| (0, 500] | 0.210 | 0.172 | 0.120 | 0.072 |
| (500, 1000] | 0.244 | 0.210 | 0.118 | 0.060 |
| (1000, 1500] | 0.264 | 0.210 | 0.134 | 0.062 |
| (1500, 2000] | 0.256 | 0.212 | 0.122 | 0.054 |
| (2000, 2500] | 0.306 | 0.242 | 0.136 | 0.062 |
| (2500, 3000] | 0.288 | 0.226 | 0.120 | 0.064 |

| EPQ2 window | 0.55 | 0.6 | 0.7 | 0.8 |
|---|---|---|---|---|
| (0, 500] | 0.172 | 0.144 | 0.108 | 0.100 |
| (500, 1000] | 0.200 | 0.160 | 0.128 | 0.094 |
| (1000, 1500] | 0.196 | 0.150 | 0.110 | 0.094 |
| (1500, 2000] | 0.218 | 0.156 | 0.116 | 0.092 |
| (2000, 2500] | 0.240 | 0.168 | 0.124 | 0.092 |
| (2500, 3000] | 0.218 | 0.164 | 0.114 | 0.094 |

| DH window | 0.55 | 0.6 | 0.7 | 0.8 |
|---|---|---|---|---|
| (0, 2000] | 0.040 | 0.035 | 0.019 | 0.007 |
| (2000, 4000] | 0.052 | 0.046 | 0.025 | 0.005 |
| (4000, 6000] | 0.053 | 0.045 | 0.022 | 0.007 |
| (6000, 8000] | 0.054 | 0.048 | 0.028 | 0.005 |
| (8000, 10000] | 0.067 | 0.056 | 0.025 | 0.006 |

### Where the zeros sit (count by real part, whole range)

| fake | (.55,.6] | (.6,.7] | (.7,.8] | (.8,.9] | (.9,1] | (1,1.5] | (1.5,2] | (2,2.5] |
|---|---|---|---|---|---|---|---|---|
| EP5 (T ≤ 3000) | 148 | 261 | 188 | 136 | 50 | 1 | 0 | 0 |
| EPQ2 (T ≤ 3000) | 151 | 121 | 67 | 33 | 26 | 63 | 88 | 73 |
| DH (T ≤ 10000) | 73 | 220 | 176 | 62 | 0 | 0 | 0 | 0 |

**EPQ2 is a different kind of fake at large σ.** Because b(1) = 0, the function behaves like 2·2^{−s}(1 + 2(2/3)^s + …)
in the half-plane of absolute convergence. It has a dominant-term zero set around σ ≈ 1.6–2.1: 224 of its 283 zeros
with σ > 0.8 have σ > 1. So the σ0 = 0.8 count for EPQ2 measures mostly that trivial mechanism, not zeros near the
critical line. EP5 has one zero with σ > 1 (1.0110 + 1193.95i). DH has none up to T = 10⁴: its largest real part is
0.898. The infinitely many DH zeros with σ > 1 (Davenport–Heilbronn, FROM MEMORY) must start higher.

## Fits (COMPUTED: fit.py → out/fits.txt; bootstrap ± 1 sd)

| fake | σ0 | c in N = cT | c in N = cT + b | b | θ in N ∝ T^θ |
|---|---|---|---|---|---|
| EP5 | 0.55 | 0.250 ± 0.006 | 0.267 ± 0.004 | −35 ± 8 | not reported: local density still rising (see Review applied) |
| EP5 | 0.6 | 0.205 ± 0.005 | 0.217 ± 0.005 | −24 ± 6 | not reported: local density still rising (see Review applied) |
| EP5 | 0.7 | 0.124 ± 0.004 | 0.128 ± 0.004 | −7 ± 4 | 1.06 ± 0.03 |
| EP5 | 0.8 | 0.062 ± 0.003 | 0.061 ± 0.003 | +4 ± 4 | 0.93 ± 0.06 |
| EPQ2 | 0.55 | 0.200 ± 0.006 | 0.213 ± 0.006 | −26 ± 7 | not reported: local density still rising (see Review applied) |
| EPQ2 | 0.6 | 0.154 ± 0.005 | 0.159 ± 0.006 | −9 ± 6 | not reported: local density still rising (see Review applied) |
| EPQ2 | 0.7 | 0.116 ± 0.006 | 0.119 ± 0.006 | −5 ± 6 | 1.05 ± 0.06 |
| EPQ2 | 0.8 | 0.095 ± 0.005 | 0.094 ± 0.005 | +2 ± 6 | 0.99 ± 0.06 |
| DH | 0.55 | 0.0497 ± 0.0014 | 0.0546 ± 0.0015 | −32 ± 5 | not reported: local density still rising (see Review applied) |
| DH | 0.6 | 0.0431 ± 0.0014 | 0.0471 ± 0.0015 | −27 ± 4 | not reported: local density still rising (see Review applied) |
| DH | 0.7 | 0.0232 ± 0.0010 | 0.0246 ± 0.0010 | −10 ± 3 | 1.15 ± 0.04 |
| DH | 0.8 | 0.0063 ± 0.0007 | 0.0061 ± 0.0007 | +1 ± 2 | 0.94 ± 0.09 |

Plot: **wall1/C/out/N_off.png**. It has three panels, step curves for each σ0, and the dashed line is the
least-squares cT.

### What the numbers say

- **σ0 = 0.7 and 0.8: linear growth, cleanly.** θ is within 1–2 sd of 1, the affine intercept is within about 2 sd of
  0, and the window densities are flat. EP5 sits at about 0.124 per unit height at 0.7 and 0.062 at 0.8. Track B's
  Jensen/Bagchi-model estimates (0.12 and 0.066 at T = 1000) agree. DH is at about 0.023 and 0.006; EPQ2 at about
  0.116 and 0.095, with the EPQ2 0.8 figure dominated by its σ > 1 dominant-term zeros.
- **σ0 = 0.55 and 0.6: local density still rising over this range.** No exponent θ is reported here (see Review
  applied below); the window densities climb. For example, EP5 at 0.55 goes from 0.21 to 0.29–0.31, and DH at 0.55 from 0.040 to 0.067. Two
  readings fit this, and these data cannot separate them.
  - (a) Pre-asymptotic growth toward an eventual cT. For linear combinations, the off-line zeros are expected to
    concentrate within about √(log log T)/log T of the line (Bombieri–Hejhal; FROM MEMORY, not read here). That
    scale is about 0.18 at T ~ 10³, so the cutoffs 0.55 and 0.6 still sit inside the band that is filling up.
  - (b) A genuinely slowly growing density at small fixed σ0.
  Either way, this is **at least linear** growth; nothing here looks like o(T). The data are consistent with the
  theoretical expectation N(σ1 < σ < σ2, T) ≍ T for fixed 1/2 < σ1 < σ2 (Davenport–Heilbronn 1936, Voronin, and
  Bombieri–Hejhal for the general shape: CITED FROM MEMORY, not read). No theorem is claimed.
- **ζ, by contrast,** has N_off(σ0, T) = 0 for all four σ0, far beyond these heights (Platt–Trudgian, FROM MEMORY; and
  track H's direct count to T = 2000). Bohr–Landau/Selberg give o(T) for ζ (FROM MEMORY). The fakes show slopes
  c(σ0) bounded away from 0 at every tested σ0, so the measured separation between ζ and the fakes is already a
  separation in density.

## Review applied (2026-10-14)

An independent review ([auditor's tree]/review_wall1_C/REVIEW_wall1_C_2026-10-14.md) confirmed every count with no
discrepancies. One change follows from it:
- **θ at σ0 = 0.55 and 0.6 is withdrawn.** Refit on T ≥ 1000, θ still comes out at 1.05–1.15, with large negative
  intercepts. The bootstrap ± understates how much θ depends on the fit range. These rows now just say "local density
  still rising over this range". θ at 0.7 and 0.8 stands.

The reviewer also confirmed:
- The EPQ2 right-edge ratio Σ_{n≥3} |b(n)/b(2)| (2/n)^σ is 0.938 at σ = 2.5 and reaches 1 at σ = 2.410, so
  σ_max = 2.5 is valid.
- The knife-edge zeros were refined at 32 digits.
- 24 CSV entries agree with the reviewer's values to 1.3·10⁻¹².

## Labels

- All counts, zero lists, fits, the plot and the validations are **COMPUTED** by the scripts named above in
  wall1/C/ (`core.py`, `count.py`, `merge.py`, `fit.py`, `tables.py`, `strip_check.py`,
  `validate_core.py`, `validate_zeros.py`), with outputs in `out/`.
- The bb cross-session match (EP5 31/22/15 and 191/119/66) is the only check from another session.
- Everything else here is same-session and **unverified** until re-run by bb or another session.
- Platt–Trudgian, Davenport–Heilbronn, Voronin, Bombieri–Hejhal and Bohr–Landau/Selberg: **FROM MEMORY**.
- conjecture1_proved = False.

## Reproduce

```
cd wall1/C            # BLAS threads pinned to 1 in core.py
python3 validate_core.py
python3 count.py EP5 2120; python3 count.py EP5 2600 10 0.02 2120; python3 count.py EP5 3000 10 0.02 2600
python3 count.py EPQ2 2120; python3 count.py EPQ2 3000 10 0.02 2120
python3 count.py DH 7070;  python3 count.py DH 10000 10 0.02 7070
python3 count.py EP5 1000 10 0.0125; python3 count.py EPQ2 1000 10 0.0125; python3 count.py DH 3000 10 0.0125
python3 merge.py; python3 fit.py; python3 tables.py; python3 strip_check.py EPQ2 EP5 DH; python3 validate_zeros.py
```

Wall-clock times: about 35 min per EP job (the four EP jobs ran in parallel), about 10 min for DH, about 12 min for
the reruns, and about 15 min for the 30-digit validation.

# REVIEW_X1_S1517: bb's review of X1 §15–§17 (R0, R1, F1–F3, the R2 certificate at L = 1.15 after the λ_max fix, the upper bounds)

2026-10-31. **AI review by bb, NOT an operator read-back.** No Lean or lake was run. I made one re-run: a copy of X1's as-run code in
bb's scratch directory, output to the scratch directory, 4 workers, BLAS = 1, 326 CPU-s. No X1 file was written.

**Object.**
- X1/memo.md **86d6801dae3a130b5ff9f4dc39013689** (1437 lines), §15 (:1091), §16 (:1217, VOID banner) and §17 (:1359).
- Code: out/asrun_L1.15/ (x1_pilot.py 33baaad5, x1_pilot_lib.py 83476f99, x1_geom.py cdec1e14), scripts/x1_schur_iter.py
  5de59f8f, scripts/x1_upper.py 51c9da9b, scripts/x1_zero_verify.py 235b5cba.
- Records:
  - R2 fixed: params 4d605019, result 5f3a64dd, upper_bound 9d1f8f9d;
  - R1 fixed: params cc9ea99f, result 971c9fb1;
  - R1 upper 3052d351;
  - roundup scan 25651fc9;
  - R0 17229bf2, F2_verify f6d4ff84, F2c 22c40c8f, F3 f2314b03 and b66b887c, H twin c0643d37.

## Verdict

| # | Item | Verdict |
|---|---|---|
| 1 | λ_max fix and the four regenerated strings | **PASS.** Two nextafter steps up, plus an assert against sup.upper(). Every string exceeds **both** X1's 25-digit Arb sup and bb's independent dps-50 value (table below) |
| 2 | **R2 fixed at L = 1.15** (lower bound) | **PASS, reproduced.** bb's re-run of the as-run code gives the identical certificate. The quadrature remainder is re-derived |
| 3 | Upper bounds (4.81176e−43 at 1.15; 7.52103e−35 at 17/16) | **R-a (required code fix): x1_geom's [0, δ] bound omits a boundary term.** Both numbers survive the fix (bounded below). N-r: the stated 7.521e−35 was already below its own certified value |
| 4 | H twin at 1.15 (refusal; −0.31110 certified) | **PASS.** The negativity is geometric, with an O(1) margin, and is independent of λ_max and of R-a |
| 5 | R1 fixed (17/16), R0 (0.8), F2/F3 controls | **PASS** (logic and records). R1 was not re-run by bb; its code path is the one reproduced in item 2. N-f on the wording of F2 |
| 6 | Rounding of stated bounds | **N-r (fix the text):** several lower bounds are rounded up, and one upper bound is rounded down |

**What this supports, subject to R-a and N-r.** The claim is: "a full-class certified window at L = 1.15: past Liu's 17/16, and past
H's indefiniteness (W1 certified H indefinite at 1.129493), with ζ certified positive and H certified negative at the same L". It is
banking, since it uses RH to 11 000 (kernel) and FLINT zero positions. "First" is relative to the literature read in §13.3. Release is
the user's call.

## 1. λ_max strings (PASS)

| L′ | used by | new string | X1 Arb sup (25 digits) | bb independent (dps 50, exact-double weights; REVIEW_X1_D13 §1 and REVIEW_X1_PILOT) |
|---|---|---|---|---|
| 1.2 | R0 | 2.745840688724518 | 2.745840688724517031391345 | 2.74584068872451695187 |
| 1.3 | pilot | 3.2339700800620386 | 3.233970080062037667637592 | 3.23397008006203748 |
| 1.35 | R1 (L′ = 1.3125) | 3.484777134975638 | 3.484777134975637135912722 | 3.48477713497563691208 |
| 1.45 | R2 | 4.007545974988206 | 4.007545974988204718250462 | 4.00754597498820477268 |

- All four are ≥ both values (Arb comparisons).
- The X1 sups match bb's REVIEW_X1_D13 re-runs of X1's iteration to every printed digit.
- **Correct §17's "Review scope" (:1430):** bb **did** check L′ = 1.2, 1.35 and 1.45 independently (REVIEW_X1_D13 §1, f739878a).
- At 1.45, bb's exact-double-weight sup is 5e−17 above X1's Arb sup (X1 uses arb(repr(w))). Both are valid Schur bounds, and both
  are below the new string.

## 2. R2 fixed (PASS, reproduced)

- **Re-run** (scratch directory x1R2/, as-run x1_pilot.py 33baaad5 plus lib and geom, params 4d605019, 4 workers):
  - even ≥ 1.4125375446227544e−43, odd ≥ 7.079457843841379e−40, full class ≥ 1.4125375446140461e−43;
  - **identical to 5f3a64dd**;
  - 66 of 68 non-timing fields are identical. The two that differ are the Lommel-against-quadrature diagnostic diffs (about 1e−233),
    which depend on how the panels are split across 4 against 8 workers;
  - result md5 7739efd8, 326 CPU-s.
- **The 80-point disk remainder** (w_quad).
  - Per panel of half-length h: 4h·e^{8h}·4^{−2·gl}/(3/4), with |j_n(z)|² ≤ e^{2|Im z|} on the disk of radius 4h (Poisson).
  - The Bernstein ellipse E₄ of the panel has semi-axes 2.125h and 1.875h, so it lies inside that disk.
  - Trefethen's Gauss bound gives h·(64/15)M·4^{−2n}/15 ≤ the coded 5.33h·M·4^{−2n}. So it is conservative ✓.
  - 811 unit panels give 5.52e−92 per diagonal entry, as recorded ✓.
- **Assembly.** lo = min(λ_A, λ_D) − ‖C‖. The full-class value sits 8.7e−55 below the even sector ✓.
- **N-l.** "λ_min(A_even) ∈ [1.41e−43, 1.50e−43)" (:1399): the upper end is a **midpoint-Cholesky failure**, which is COMPUTED and not
  a certificate. Label it so. The certified upper bound on λ* is the separate geometric 4.81e−43.

## 3. Upper bounds: R-a (required) and N-r

**R-a.**
- x1_geom.Q_geom bounds the ARCH integrand on [0, δ] by 2(1.5|h(0)| + ‖g‖‖g′‖)/1.9.
- But h(x) = ∫_{x−L}^{L} g(v)g(v − x)dv has a shrinking overlap. For g = polynomial·1_{[−L,L]}, that gives
  |h(0) − h(x)| ≤ x(‖g‖‖g′‖ + sup|g|²): the lost piece ∫_{−L}^{x−L}g² (equivalently h′ has the boundary term g(x−L)g(−L)).
- **The sup|g|² term is missing.**
- It is not small for these vectors: sup|g|² ≤ ‖g‖²Σ_{j even < 128}(2j+1)/(2L), which is 3534‖g‖² at 1.15 and 3825‖g‖² at 17/16.
  That is comparable to the coded ‖g′‖ term (5076).
- The old validation used (1 − (u/L)²)⁴, which vanishes at ±L, so it could not see this.
- **Fix:** bnd = 2(1.5|h(0)| + ‖g‖‖g′‖ + (Σ|d_j|)²/L)/1.9, or use the Legendre sup bound above.
- **Effect (bounded, so no re-run is needed for the stated digits):**
  - 1.15 (δ = 1e−52): the radius grows by ≤ 3.7e−49, so **λ*(1.15) ≤ 4.811768e−43 + 3.8e−49 ≤ 4.8118e−43** ✓;
  - 17/16 (δ = 1e−45): the radius grows by ≤ 4.0e−42, so **λ*(17/16) ≤ 7.521031e−35** ✓;
  - the H witnesses (−0.17, −0.311) are unaffected.
- Also, x1_upper.py records certified_upper as float(…upper()), which rounds to nearest. It is immaterial here, but it is the same
  pattern as the λ_max bug.

**N-r (fix the text). Lower bounds must be rounded down and upper bounds up.**

| line(s) | stated | certified | write |
|---|---|---|---|
| :42, :1139, :1326 | 3.756e−35 ≤ λ*(17/16) | 3.75583e−35 | 3.7558e−35 |
| :42, :1139, :1416 | λ*(17/16) ≤ 7.521e−35 | 7.521027e−35 (7.521031e−35 after R-a) | 7.5211e−35 |
| :1138 | 7.5210e−35 ± 4e−41 | 7.52103e−35 ± 4.04e−41 | 7.52103e−35 ± 4.1e−41 (± 4.5e−41 after R-a) |
| :50, :920, :922, :988 | 4.2170e−30 (pilot) | 4.216965e−30 | 4.2169e−30 |
| :50, :51, :941 | 4.217e−30 | 4.216965e−30 | 4.216e−30 |
| :923 | odd 1.0593e−26 | 1.0592537e−26 | 1.0592e−26 |
| :23, :1287 | odd 7.0795e−40 | 7.0794578e−40 | 7.0794e−40 |
| :1311 | 7.08e−40 | 7.0794578e−40 | 7.07e−40 |

1.4125e−43, 1.1220e−17, 3.7558e−35 (where it appears as such), 1.4125e−31 and 4.812e−43 are safe as written.

## 4. Controls and R0 (PASS; N-f)

- **R0.** It uses 2.7458406887245173, which is ≥ the Arb sup ✓. 1.1220184543e−17 lies inside Zhu's enclosure [8.9e−18, 2.27e−17]. X1
  CITED-READ those numbers; bb did not re-read them at source.
- **F2.**
  - x1_zero_verify accepts γ only if Z(γ − r)·Z(γ + r) < 0 is decided in Arb.
  - 221 of 221 genuine zeros were accepted (r = 1e−30, 256 bits), and 75 of 75 FF-row ordinates were refused, e.g. Z = −0.6696 on both
    sides of 1.184895 ✓.
- **F2(c).** Inserting the 41 fake ordinates "certifies" 1.68e−10 at L = 0.8, above Zhu's certified upper 2.27e−17. That shows the
  pipeline is unsound on corrupted input ✓.
- **N-f.** x1_pilot.py takes its zeros directly from FLINT's acb.zeta_zeros, so x1_zero_verify is **not a gate in the pipeline**.
  - What is load-bearing is **input integrity**: FLINT's rigorous indexed zeros, plus the kernel RH to 11 000. F2(c) demonstrates
    exactly that.
  - Reword "the verifier is load-bearing" (§15.3, §0 item 000) to say this, or wire the verifier into x1_pilot.py.
- **F3.** Zeros given to 18 digits give entry radii of 2.4e+21 and 1.3e+92, and no certificate at any shift (certificate = None) ✓.
- **N1 and N2 (my D13 notes)** are answered in §17. The FLINT isolation plus N(11 000) argument and the Suzuki §3.1 density argument
  are fine. bb did not re-read Suzuki at source.

## bb's files (scratch directory x1R2/; md5)

| file | md5 |
|---|---|
| run_R2fixed/pilot_result.json (re-run of as-run code, params 4d605019) | 7739efd8cf800054a565d046bdaf3bc8 |

conjecture1_proved = False. AI review by bb, NOT an operator read-back.

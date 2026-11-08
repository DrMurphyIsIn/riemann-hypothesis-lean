# WALL-7 / T: small-gap statistics of certified and float zeros (ζ, DH, EP5), what the kernel ladders certify about ordinates, and the RS5 1/64 refusal point

2026-10-15. Track T of WALL-7 (lead: session e4, "Riemann researcher"). One agent, one session, unaudited until bb reads it.
**conjecture1_proved = False. Nothing here is progress on RH.** Every proportion below is a FINITE-HEIGHT CALIBRATION
number: it says nothing about the asymptotic counting hypothesis of Conrey–Iwaniec (track W), for or against. The
Arda worktree `[Arda checkout]` (commit 2e897286c; `arb_fakes.py` at 0a67be246, no local diff) was used read-only.
No Lean was built, nothing was pushed.

Labels: **PROVED** (kernel-checked Lean artefact in the checkout, cited, not re-run); **ARB** (python-flint interval
arithmetic through `telperion.arb_fakes` / Q4's `q4lib`, NOT kernel); **FLINT** (Arb balls from `acb_dirichlet_zeta_zeros`;
rigour and completeness as documented by FLINT, not independently certified: the label bb set for Q3);
**COMPUTED** (double precision, script named); **CITED-READ** (read in the source); **FROM MEMORY**.

## 0. The point for the round, stated plainly

1. **Small gaps on the critical line are abundant for ζ AND for fakes with certified off-line zeros.** Proportion of
   consecutive on-line gaps below one half of the mean spacing (each object's own density, on-line mean 1; see §1):

   | object | gaps | P(δ < 0.5) | P(δ < 0.5155) | P(δ < 0.6) | off-line pairs in range | label |
   |---|---|---|---|---|---|---|
   | ζ, first 10^5 zeros (T ≤ 74921) | 99,999 | 0.0958 ± 0.0009 | 0.1048 | 0.1601 | 0 (RH verified far beyond, FROM MEMORY) | FLINT |
   | DH, T ≤ 20000 | 25,075 | 0.0808 ± 0.0017 | 0.0889 | 0.1413 | 1,268 (ARB) | float on-line list, ARB catalogue |
   | DH, T ≤ 2000 | 1,860 | 0.0715 (133 gaps) | 0.0790 (147) | 0.1220 (227) | 84 (ARB, Q4) | **ARB intervals** (§3.4) |
   | EP5, T ≤ 2000 | 2,918 | 0.2138 | 0.2258 | 0.2971 | 532 (float; 13 ARB to T = 100) | float; data only (§4) |
   | GUE (Gaudin) reference | — | 0.1131 | 0.1224 | 0.1800 | — | COMPUTED, validated (§1.3) |

   A fake with a certified off-line zero in every 10-unit stretch above T ≈ 2000 (DH: 1,268 pairs to 20000) has 2,027
   on-line gaps below half the mean spacing. The existence, and even a positive proportion, of small gaps on the line is
   therefore blind to the presence of off-line zeros. Only the specific coupling in Conrey–Iwaniec (conductor q against
   height T, with a counting density) turns small gaps into an exclusion, and that is track W's object.
2. **The small gaps of the fakes are not artefacts of the holes.** In DH the gaps within 3 levels of a hole carry
   FEWER small gaps than the rest (enrichment 0.83, §3.5); in EP5 the ratio is 0.96 (§4). Host gaps themselves are
   never small (DH: every host gap has δ ≥ 1.46).
3. **Placeholder Conrey–Iwaniec threshold 1/2 (track W gives the exact fraction and the counting quantifier).** The
   fraction of ζ's gaps below 1/2 is 0.0958 over the first 10^5 zeros, rising monotonically with height to 0.1077 in a
   block of 20,000 zeros at n ≈ 10^9 (GUE limit 0.1131). The 0.5155 threshold of the brief is Bui–Milinovich–Ng's bound
   (under RH, infinitely often), the record when the brief was written and kept here as a threshold column; the current
   record is Inoue's μ < 0.50895 (arXiv:2604.05733, April 2026, under RH, infinitely often; track W, bb). 10.5% of ζ's
   gaps to 10^5 lie below 0.5155 and 9.6% below 1/2. These are calibration numbers; a finite-height proportion is not a
   statement about CI's hypothesis, which is a counting one.
4. **What is certified and what is float.** ζ ordinates are FLINT balls (radius ≤ 7.3e-15); the kernel ladders in the
   checkout certify COUNTS and ~1-spacing brackets, never gaps at the 0.5 scale (§5): **certified gap proportions are the
   interval [0, 1]** at every threshold below 0.92. DH's on-line gaps to T = 2000 are
   ARB intervals of width ≤ 4.7e-6 in normalised units (§3.4); above 2000 they are float, complete against a float
   Backlund count. EP5 is float. Everything called "interval" has both ends computed; where the ends coincide to the
   printed digits, that is because the certified boxes are far smaller than the gaps, which the contrarian predicted.
5. **The RS5 1/64 template's refusal point (#748's open item, §6).** The lane-B5/H11K template refuses a pair of zeros
   when its normalised gap is below δ* ≈ 0.026 (median prefactor, pooled over t ≤ 7.5·10^4), with δ* = 0.053 for
   t < 10^4, 0.034 for 1–2·10^4, 0.027 for 2–4·10^4, 0.021 for 4–8·10^4, and a factor-2 scatter in the prefactor
   (10%–90%: 0.040–0.0175). Among the first 10^5 zeros it would refuse 3 pairs (n = 95248, 87761, 18859); it passes
   Lehmer's pair at 7005 by 5% (kernel certificate: ratio 1.052) and the pair at 5229.2 by 0.05% (ratio 1.0005, the
   tightest sample in the certified chunks). Refusal is a rejected band, never a false theorem. **The lever (T1, §6.1):**
   the refusal is a CONSTANT problem, not a mesh problem. The margin (13/5)t^{-3/4} is the Arda RS seam's C0 remainder
   bound (constant 13/5 from t ≥ 509, kernel-checked; the kernel lemma `rs_remainder_C0` has constant 2, proved for
   t ≥ 10000, with the design Prop `RSRemainder 2 200` extending it to t ≥ 200 on Gabcke's authority, not formalised),
   which the team's own ledger calls deliberately loose; Gabcke's bound for the same term is |R_0| < 0.127 t^{-3/4} for
   t ≥ 200 (literature value, CITED via the ledger and READ in Hiary 2015 eq. (11); not yet checked against the thesis).
   As emitted (seam glue 13/5 at every height) the template's margin binds up to t ≈ 5·10^4 and its 1/64 mesh above; the
   seam constant is 20.5× Gabcke's unformalised 0.127, and the kernel's own a-form constant (2/5)(2π)^{3/4} = 1.587, proved
   for t ≥ 10000 but not yet bridged to the template, is 12.5× it (Tier-0 addendum, §6.1). Since δ* scales like the square
   root of the constant, formalising Gabcke K = 0 divides δ* by √20.5 ≈ 4.5 against the seam (0.053 → 0.012 at 10^4;
   pooled 0.026 → 0.006, below every Lehmer-grade pair seen) and removes the refusals seen so far; K = 1 removes them for
   the foreseeable ladder; the 1/64 mesh then becomes binding and needs local refinement at close pairs. The constant is
   the lever.
6. **EP5's 0.21 is the superposition signature of a sum of two L-functions (T2):** the on-line zeros of ζ·L(χ₋₂₀) +
   L(χ₋₄)L(χ₅) interleave two independent zero sets, which is how "no Euler product" shows up in gap statistics. Data,
   not a law (bb).

## 1. Conventions and the GUE reference

### 1.1 Normalised gap (bb: each function's OWN counting function)
δ_n = (γ_{n+1} − γ_n)·ρ(γ_n), ρ = dN_smooth/dt from the object's own Γ-factor and conductor:
- ζ: ρ(t) = log(t/2π)/(2π), the brief's definition;
- DH (degree 1, conductor 5, Γ_R(s+1)): ρ(t) = log(5t/2π)/(2π); this is the derivative of Q4's conductor-5 unfolding
  (`q3lib.N_smooth`, harness Γ-factor), as the lead asked;
- EP5 (degree 2, conductor 20, A^s Γ(s), A = √20/2π): ρ(t) = log(√20·t/2π)/π.

Each closed form was checked against the numerical derivative of (1/π) Im log G(1/2+it) from the wall2/H Γ-factors
(`density_formula_vs_gamma_factor_derivative` in the JSONs): agreement to 1e-6 at t = 100, 1000 and T_max for all three.
Gaps with γ_n < 10 are dropped (EP5 has an on-line zero at t = 1.456 where no density is locally linear): 0 ζ, 2 DH,
4 EP5 zeros removed.

### 1.2 Two normalisations for the fakes
Off-line pairs remove two levels each from the on-line sequence, so the on-line sequence is thinner than N(T): the
mean of δ (full-N density) is 1.101 for DH (10% of DH's levels to 20000 are off-line) and 1.364 for EP5 (27%).
Every table therefore gives two columns: **full-N** (δ as defined; conservative, inflates all gaps) and **on-line mean 1**
(δ divided by its sliding mean over ±500 on-line levels, the convention of WALL-6 Q3's "on" view). For ζ the two
agree to 1e-4. Both are unit-mean conventions; neither is a claim about a spacing law.

### 1.3 GUE (Gaudin–Mehta) reference, COMPUTED and validated (`out/gaudin.py` → `gaudin_cdf.{json,txt}`)
E(s) = det(I − K_s), sine kernel on [0, s], Bornemann's Gauss–Legendre Nyström discretisation (m = 60 and 120 nodes,
differences ≤ 5e-15); P(spacing ≤ s) = 1 + E'(s) with E' from the Jacobi formula (analytic dK/ds), not finite differences.
Checks: mean spacing ∫(1 − F) = 1.00000000; variance 0.179990 (literature 0.1800); E(0; 1) = 0.170217; small-s series
(π²/9)s³ − (2π⁴/225)s⁵ + (π⁶/2205)s⁷ reproduced to O(s⁹) (0.0010880 vs 0.0010880 at s = 0.1); q3lib's finite-difference
version agrees to 1e-8; a CUE Monte Carlo (300 matrices of size 300, 90,000 spacings) gives 0.1127 ± 0.0011 at 0.5
and 0.1803 ± 0.0013 at 0.6.

| x | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.5155 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GUE P(s ≤ x) | 0.00109 | 0.00850 | 0.02760 | 0.06198 | 0.11306 | 0.12244 | 0.17999 | 0.25997 | 0.34884 | 0.44175 | 0.53390 |
| Poisson | 0.0952 | 0.1813 | 0.2592 | 0.3297 | 0.3935 | 0.4028 | 0.4512 | 0.5034 | 0.5507 | 0.5934 | 0.6321 |

Standard errors quoted below are binomial √(p(1−p)/n); gap correlations (negative under GUE) are ignored, so they are
rough.

## 2. ζ (`out/t_zeta_zeros.py`, `out/gap_stats.py zeta` → `gaps_zeta.{json,txt}`)

### 2.1 Provenance: FLINT, cross-checked; the ladders carry no ordinates
- Ordinates γ_1..γ_100000 (T ≤ 74920.83) from python-flint 0.9.0 `acb.zeta_zeros` (FLINT `acb_dirichlet_zeta_zeros`,
  Platt's method, Arb balls; max radius 7.3e-15; 458 s). Label FLINT.
- Cross-checks (COMPUTED): against `research/zeros2000.json` (mpmath) max |Δ| = 2.3e-13; against
  `research/weil_positivity/zeros20000.json` (mpmath.zetazero, dps 25) 3.6e-12; against
  `research/weil_positivity/prony/zeros_1e4.npy` (Riemann–Siegel, index-checked there) 9.1e-13.
- **The certified ladders do not carry ordinates.** AND_ladder_h8000_kernel (PROVED, granted, self-attested read-back)
  states that every zero with 0 < Im ≤ 8000 has Re = 1/2; its certificates are sign grids with one point per zero, so
  the ordinates are only bracketed to about one mean spacing (§5). AND_ladder_h11000_kernel is DRAFT (closure_clean =
  false, no grant). AND_ladder_h280000 is open and Arb-conditional; its 10,379 band files are not in this checkout (only
  90 `RHInBox_*` boxes to height 4000 are, and they take the on-line zeros as a HYPOTHESIS, no ordinates).
- Blocks of 20,000 zeros at n0 = 10^5 … 10^9: reused from WALL-6 Q3's `out/q3e_zeta_gaps.npz` (same FLINT routine;
  θ-unfolded, s = Δ(θ(γ)/π), which differs from δ_n by a relative O(1/(γ log γ)): on the first 20,000 zeros the two give
  identical proportions, 0.09015, and agree per gap to 3e-4 for n ≥ 1000; the only visible differences are at n ≤ 8
  where Δγ is comparable to γ).

### 2.2 Proportions against GUE (first 10^5 zeros; 99,999 gaps) — calibration

| threshold x | gaps < x | proportion ± SE | GUE | deficit vs GUE |
|---|---|---|---|---|
| 0.1 | 79 | 0.0008 ± 0.0001 | 0.0011 | −27% |
| 0.2 | 613 | 0.0061 ± 0.0002 | 0.0085 | −28% |
| 0.3 | 2,109 | 0.0211 ± 0.0005 | 0.0276 | −24% |
| 0.4 | 5,044 | 0.0504 ± 0.0007 | 0.0620 | −19% |
| **0.5** | **9,584** | **0.0958 ± 0.0009** | **0.1131** | −15% |
| **0.5155** | **10,477** | **0.1048 ± 0.0010** | **0.1224** | −14% |
| **0.6** | **16,007** | **0.1601 ± 0.0012** | **0.1800** | −11% |
| 0.7 | 24,045 | 0.2405 ± 0.0014 | 0.2600 | −7.5% |
| 0.8 | 33,370 | 0.3337 ± 0.0015 | 0.3488 | −4.3% |
| 0.9 | 43,442 | 0.4344 ± 0.0016 | 0.4418 | −1.7% |
| 1.0 | 53,402 | 0.5340 ± 0.0016 | 0.5339 | 0 |

Interval report (contrarian (i)): with the FLINT radii, the min/max normalised gaps compatible with the balls differ by
< 1e-13, and the count intervals at 0.5 / 0.5155 / 0.6 / 1.0 are [9584, 9584], [10477, 10477], [16007, 16007],
[53402, 53402]. At this precision the interval report is the point report, labelled FLINT.

### 2.3 Running proportion: converging to GUE from below (COMPUTED)
Cumulative over the first N zeros:

| N | 10^3 | 2·10^3 | 5·10^3 | 10^4 | 2·10^4 | 5·10^4 | 10^5 |
|---|---|---|---|---|---|---|---|
| T | 1,419 | 2,515 | 5,448 | 9,878 | 18,046 | 40,434 | 74,921 |
| P(δ < 0.5) | 0.0731 | 0.0800 | 0.0858 | 0.0878 | 0.0902 | 0.0937 | 0.0958 |
| P(δ < 0.5155) | 0.0841 | 0.0895 | 0.0944 | 0.0977 | 0.0997 | 0.1026 | 0.1048 |
| P(δ < 0.6) | 0.1401 | 0.1406 | 0.1494 | 0.1520 | 0.1568 | 0.1588 | 0.1601 |

Disjoint windows of 20,000 zeros (P(δ < 0.5); var δ): [1, 2·10^4] 0.0902 (0.1565); [2·10^4, 4·10^4] 0.0948 (0.1606);
[4·10^4, 6·10^4] 0.0989 (0.1614); [6·10^4, 8·10^4] 0.0970 (0.1622). Blocks of 20,000 zeros far up (Q3 data, FLINT):

| block start n0 | 1 | 10^3 | 10^4 | 10^5 | 10^6 | 10^7 | 10^8 | 10^9 | GUE |
|---|---|---|---|---|---|---|---|---|---|
| height t | 14 | 1.4e3 | 9.9e3 | 7.5e4 | 6.0e5 | 5.0e6 | 4.3e7 | 3.7e8 | — |
| P(δ < 0.5) | 0.0902 | 0.0912 | 0.0928 | 0.0996 | 0.1040 | 0.1054 | 0.1064 | 0.1077 | 0.1131 |
| P(δ < 0.5155) | 0.0997 | 0.1005 | 0.1015 | 0.1076 | 0.1120 | 0.1138 | 0.1156 | 0.1160 | 0.1224 |
| P(δ < 0.6) | 0.1568 | 0.1574 | 0.1593 | 0.1616 | 0.1674 | 0.1722 | 0.1729 | 0.1736 | 0.1800 |
| P(δ < 1) | 0.5363 | 0.5356 | 0.5347 | 0.5331 | 0.5327 | 0.5305 | 0.5296 | 0.5309 | 0.5339 |
| var δ | 0.1565 | 0.1573 | 0.1597 | 0.1628 | 0.1671 | 0.1692 | 0.1705 | 0.1728 | 0.1800 |
| smallest δ in block | 0.0421 | 0.0421 | 0.0445 | 0.0402 | 0.0350 | 0.0403 | 0.0277 | 0.0338 | — |

Reading: the small-gap proportion rises monotonically with height and is still 5% (relative) below the GUE value at
t ≈ 3.7·10^8 (0.1077 vs 0.1131; one 20,000-gap block has SE ≈ 0.0022, so the single-block gap is ~2.5σ and the trend across
blocks is the evidence). **The ζ-below-GUE deficit is the known finite-height repulsion effect** (ζ's low zeros repel
more strongly than the GUE limit; Bogomolny–Keating-type corrections, FROM MEMORY; Q3 saw the same in var δ), **not a
finding.** Convergence toward GUE from below is a calibration fact, nothing more.

### 2.4 The 20 smallest normalised gaps among the first 10^5 zeros (Lehmer pairs), FLINT
Interval widths from the FLINT radii are < 1e-13 (e.g. n = 95248: δ ∈ [0.021860464906926, 0.021860464906969]).

| rank | n | γ_n | γ_{n+1} | raw gap | δ_n |
|---|---|---|---|---|---|
| 1 | 95248 | 71732.901208 | 71732.915909 | 0.014701 | 0.0219 |
| 2 | 87761 | 66678.075857 | 66678.095342 | 0.019485 | 0.0287 |
| 3 | 82552 | 63137.211533 | 63137.232382 | 0.020850 | 0.0306 |
| 4 | 73997 | 57273.661932 | 57273.687771 | 0.025839 | 0.0375 |
| 5 | 44555 | 36510.166385 | 36510.195923 | 0.029538 | 0.0407 |
| **6** | **6709** | **7005.062866** | **7005.100565** | **0.037698** | **0.0421** (Lehmer's pair, confirmed) |
| 7 | 18859 | 17143.786536 | 17143.821844 | 0.035307 | 0.0445 |
| 8 | 4765 | 5229.198557 | 5229.241811 | 0.043254 | 0.0463 |
| 9 | 64901 | 50965.866871 | 50965.899782 | 0.032911 | 0.0471 |
| 10 | 39985 | 33179.365294 | 33179.401575 | 0.036281 | 0.0495 |
| 11 | 73088 | 56646.914296 | 56646.948648 | 0.034351 | 0.0498 |
| 12 | 96653 | 72677.227718 | 72677.262841 | 0.035123 | 0.0523 |
| 13 | 94015 | 70902.967573 | 70903.003565 | 0.035992 | 0.0535 |
| 14 | 52928 | 42525.795937 | 42525.835168 | 0.039231 | 0.0551 |
| 15 | 49527 | 40094.949036 | 40094.988908 | 0.039872 | 0.0556 |
| 16 | 66565 | 52126.185442 | 52126.224398 | 0.038956 | 0.0559 |
| 17 | 97353 | 73146.967053 | 73147.005733 | 0.038680 | 0.0576 |
| 18 | 25095 | 22016.007862 | 22016.052314 | 0.044452 | 0.0577 |
| 19 | 27925 | 24182.103127 | 24182.148235 | 0.045107 | 0.0593 |
| 20 | 72331 | 56124.437302 | 56124.480473 | 0.043171 | 0.0625 |

The classic pair 7005.0629 / 7005.1006 is n = 6709/6710, raw gap 0.0377, δ = 0.0421, rank 6 to 10^5 (rank 1 to
≈ 3.6·10^4). The near-Lehmer pair of the H11K read-back, 10898.87456 / 10898.95116 (n = 11204), has δ = 0.0909 and is
not in the top 20 (it is the smallest gap of the H11K band, which is only 3,541 zeros).

**What the kernel ladders say about Lehmer's pair (PROVED artefacts, parsed in §5).** Both the Arb4 h7000 segment and
the lane-B5 RS5 chunk T1000_C20 place a certified sign point INSIDE the gap: Arb4 at 7005.08203125 (= 7005 + 21/256),
RS5 at 7005.078125 (= 7005 + 5/64), with points of the opposite sign at 7004.451 and 7006.125 on either side. So the
kernel certifies two distinct zeros, one in (7004.451, 7005.082) and one in (7005.082, 7006.125), and bounds their gap
only by 0 < gap < 1.674 (δ < 1.87). The size 0.0421 is FLINT/float. bb's point (3) stands: the ladders certify that the
pair exists as two zeros, not how close it is.

## 3. DH (Davenport–Heilbronn), T ≤ 20000

### 3.1 Provenance (`out/dh_scan.py`, `dh_locate.py`, `dh_merge_unresolved.py`; logs `dh_scan.log`, `dh_blocks.json`)
- **On-line zeros, float.** Sign changes of the real function Z_DH(t) = Λ_DH(1/2+it)/|G(1/2+it)| from the wall2/H
  harness (double precision Euler–Maclaurin per residue class, 0.07–0.3 ms per point), grid step 0.05 on (0.5, 20000],
  refined by 22 bisections + 2 secant steps (|Z| ≤ 5e-12 at the zeros). To T = 2000 the list agrees with wall2/H's
  `DH_zeros_on.npy` to 4.5e-12 and its count (1,861) equals Q4's ARB-certified sign-change count S band by band.
  **25,078 on-line zeros to T = 20000** after completion.
- **Completeness, float (Backlund).** N(T) = (1/π) Im log G(1/2+iT) + (1/π) arg D(1/2+iT) + c0, with arg D continued
  from σ = 3 (|D − 1| ≤ ζ(3) − 1 there) along Im s = T, adaptively in σ. c0 pinned by Q4's ARB N(2000) = 2029: it came
  out 0.000000 (an integer, as it must). Checks: N(0.5) = 0.0000, N(299.5) = 213 (ARB: 214 zeros below 300, one of them
  between 299.5 and 300), and |N(T_k) − nearest integer| < 1e-4 at all 2,001 block boundaries. Per 10-unit block,
  deficit = N − S − 2R with R the certified catalogue count. 1,966 of 2,000 blocks had deficit 0 at once; 34 had
  deficit 2, resolved as follows: 30 by an off-line pair MISSING from the certified catalogue (found by a float winding
  of the right half-box, localised by t-bisection or by hole search, Newton-refined, then **ARB-certified** with
  `arb_fakes.certify_zero_box` at prec 96/144); 4 by a 25× finer on-line grid (8 on-line zeros in 4 close pairs below the
  0.05 step; the smallest DH gap below is one of them). After the second pass every block has deficit 0: the on-line
  list is complete relative to the float count, and the catalogue is complete relative to it too.
- **Off-line pairs, ARB catalogue (`dh_offline_certified.json`, 1,268 pairs, Re > 1/2, 0 < t ≤ 19982.67):** 84 from Q4's
  hole certificates to 2000 (`wall6/Q4/certs/holes_DH_2000.json`); 1,148 Berzai seeds above 2000 re-certified by
  our Arb layer (`external/berzai_dh/certs/arb_all_above2000.jsonl`); 6 extras from `arb_spotcheck.json` (the
  5 wall1/C zeros Berzai's census lacks and the memo specimen 0.50456 + 14453.648i); **30 new pairs found and
  ARB-certified here** (box widths 0.04 × 0.06, winding 1 at prec 96 and 144), all above t = 10111 and all absent from
  Berzai's CSV, σ from 0.582 to 0.891. Census accounting above 2000: our catalogue has 1,184 pairs there; Berzai's CSV has
  1,148 of them, so 36 are missing (3.0%, in line with the ~5% they self-report): 5 found by the earlier cross-check
  (wall1/C zeros), 1 the memo specimen 0.50456 + 14453.648i absent from their CSV, and 30 found this round by the
  deficit accounting (27 by the scan's hole search, 3 by t-bisection in the second pass, one of those three first by
  hand mid-run). The 30 carry two independent ARB certifications: ours (`certify_zero_box`, boxes 0.04 × 0.06, prec
  96 / recheck 144, `dh_offline_certified.json`) and bb's re-certification on wider boxes (σ ± 0.025 × t ± 0.035; winding 1,
  zeros_in_box 1, poles 0; prec 96 / recheck 144; `[auditor's tree]/review_wall7/T_recert/bb_dh_new30_recert.json`, 30/30).
  Coordinates are float; the boxes are ARB. **A certified subset, complete only relative to the float Backlund count;
  not a census in the kernel sense.**
  New pairs (σ, t): (0.6031, 10111.657), (0.7824, 10437.709), (0.7412, 11089.805), (0.6183, 11490.170), (0.7196,
  12387.591), (0.5975, 12513.488), (0.7496, 12730.845), (0.6526, 13165.873), (0.7079, 13972.755), (0.6186, 14218.194),
  (0.7583, 14418.217), (0.7243, 14600.076), (0.6020, 14680.568), (0.6749, 15161.275), (0.7389, 15487.399), (0.7488,
  15613.722), (0.6536, 15985.099), (0.6964, 16294.324), (0.6007, 16420.260), (0.8738, 17363.413), (0.6692, 18261.429),
  (0.7236, 18387.462), (0.6454, 19004.374), (0.7114, 19113.503), (0.8906, 19239.533), (0.6924, 19439.599), (0.6362,
  19565.691), (0.7321, 19685.114), (0.7235, 19765.819), (0.5823, 19811.030).
- **A hazard worth recording for the moiré tools.** Three of the 30 missing pairs (10111.657, 13972.755, 15613.722)
  sit within 0.03–0.05 of an on-line zero in t, so the hole-search of Q4's shape (boxes shrunk by gap/20 at both ends)
  misses them; t-bisection of the half-box winding (`dh_locate.py`) finds them. An off-line pair's height need not sit in
  the interior of its hole.

### 3.2 Proportions (25,075 gaps, γ_n ≥ 10) — calibration

| threshold x | on-line mean 1: count, prop ± SE | full-N: count, prop | GUE (orientation only) |
|---|---|---|---|
| 0.1 | 50, 0.0020 | 38, 0.0015 | 0.0011 |
| 0.2 | 190, 0.0076 | 153, 0.0061 | 0.0085 |
| 0.3 | 479, 0.0191 | 374, 0.0149 | 0.0276 |
| 0.4 | 1,068, 0.0426 | 809, 0.0323 | 0.0620 |
| **0.5** | **2,027, 0.0808 ± 0.0017** | **1,514, 0.0604** | 0.1131 |
| **0.5155** | **2,229, 0.0889 ± 0.0018** | **1,653, 0.0659** | 0.1224 |
| **0.6** | **3,543, 0.1413 ± 0.0022** | **2,628, 0.1048** | 0.1800 |
| 1.0 | 14,685, 0.5856 | 11,853, 0.4727 | 0.5339 |

(The 0.1–0.4 on-line-mean counts are read from `gaps_DH.json`; mean full-N δ = 1.101.) DH's on-line sequence has FEWER
small gaps than ζ at comparable N (0.0808 vs 0.0958) and than GUE; Q3 saw the same crystalline lean of DH's on-line zeros.
It still has 2,027 gaps below half the mean spacing.

Running proportion P(δ^on < 0.5), cumulative: N = 500: 0.0681; 10^3: 0.0731; 2·10^3: 0.0725; 5·10^3: 0.0758; 10^4: 0.0782;
2·10^4: 0.0798; all 25,076: 0.0808. Windows of 5,000 on-line zeros: 0.0758, 0.0806, 0.0804, 0.0822, 0.0858 (var δ^on
0.21–0.23, inflated by the holes). Rising with height, like ζ's.

### 3.3 The smallest DH on-line gaps (float; the first one ARB, §3.4)

| rank | n (on-line index) | γ_n | γ_{n+1} | raw gap | δ (full-N) | δ (on-line mean 1) |
|---|---|---|---|---|---|---|
| 1 | 1249 | 1400.532849 | 1400.543330 | 0.010481 | 0.0117 | 0.0106 |
| 2 | 9245 | 8173.264327 | 8173.277941 | 0.013615 | 0.0190 | 0.0171 |
| 3 | 3689 | 3630.848174 | 3630.865378 | 0.017204 | 0.0218 | 0.0197 |
| 4 | 14059 | 11892.038294 | 11892.062649 | 0.024355 | 0.0355 | 0.0321 |
| 5 | 21870 | 17685.561791 | 17685.585586 | 0.023795 | 0.0362 | 0.0329 |
| 6 | 5664 | 5307.693023 | 5307.724165 | 0.031142 | 0.0414 | 0.0380 |
| 7 | 3486 | 3449.395531 | 3449.430370 | 0.034839 | 0.0439 | 0.0398 |
| 8 | 3201 | 3200.015744 | 3200.050928 | 0.035184 | 0.0439 | 0.0401 |

DH's smallest gap (δ = 0.0117 at t = 1400.5) is below ζ's smallest to 10^5 (0.0219) and is a "Lehmer pair" of a fake
with 84 certified off-line pairs below it in height. Near-coincidences on the line are a property of GUE-like sequences,
with or without off-line zeros. (The 20-row lists are in `gaps_DH.json`.)

### 3.4 ARB intervals for every DH gap to T = 2000 (`out/dh_collars.py` → `dh_collars_2000.json`)
Q4's band certificates (`turing_deficit_DH_2000.json`: S = M = N_on in all 200 bands, ARB) say that each midpoint cell
between consecutive float on-line zeros holds exactly one simple on-line zero. We added, for all 1,861 on-line zeros
to 2000, certified opposite signs of Λ_DH(1/2+it) at γ_i ± 1e-6 (Q4's `line_sign`, prec 128; 1,861/1,861 succeeded, none
needed a wider collar). Hence every consecutive on-line gap lies in [Δ_i − 2e-6, Δ_i + 2e-6], and in normalised units the
interval width is ≤ 4.7e-6. **ARB-certified counts (given Q4's bands), identical at both interval ends:**

| threshold | on-line mean 1 (float normaliser) | full-N (closed-form density) |
|---|---|---|
| 0.5 | 133 of 1,860 = 0.0715 | 105 = 0.0565 |
| 0.5155 | 147 = 0.0790 | 114 = 0.0613 |
| 0.6 | 227 = 0.1220 | 181 = 0.0973 |
| 1.0 | 1,095 = 0.5887 | 882 = 0.4742 |

The smallest certified interval: δ ∈ [0.011702, 0.011706] (the pair at 1400.5328 / 1400.5433). So, in the only range
where everything is ARB (T ≤ 2000, 84 certified off-line pairs), DH has exactly 105 consecutive on-line gaps below half
of its mean spacing in the full-N convention, 133 in the on-line-mean convention. Not kernel.

### 3.5 Small gaps are not artefacts of the holes (COMPUTED; on-line mean 1; 1,249 host gaps for 1,268 pairs)
Distance in levels from each gap to the nearest host gap (a gap containing a certified off-line height):

| distance | gaps | gaps with δ < 0.5 | proportion | mean δ |
|---|---|---|---|---|
| 0 (host gap) | 1,249 | 0 | 0.000 | 2.49 |
| 1 | 2,434 | 164 | 0.067 | 1.013 |
| 2 | 2,289 | 153 | 0.067 | 0.958 |
| 3 | 2,198 | 172 | 0.078 | 0.913 |
| 4–5 | 3,887 | 305 | 0.079 | 0.888 |
| 6–10 | 6,597 | 522 | 0.079 | 0.911 |
| 11–20 | 4,887 | 517 | 0.106 | 0.908 |
| ≥ 21 | 1,534 | 194 | 0.127 | 0.912 |

Host gaps have δ ≥ 1.46 (median 2.47): a hole is never a small gap. The neighbours of holes carry fewer small gaps
than gaps far from any hole (0.067 at distance 1–2 against 0.111 beyond 10 levels; 24% of the small gaps lie within
3 levels of a hole against 29% of all non-host gaps, enrichment 0.83). The small gaps are therefore not produced by
the holes; if anything the defect neighbourhoods are more regular, as Q3 §2.2 found for the neighbour variance. In the
full-N convention the picture is the same (enrichment 0.81). Including the off-line heights twice in the sequence
would add exactly 1,268 coincidences (gap 0) and nothing else; we did not do that.

## 4. EP5 (data only; no spacing-law comparison, per bb)
- **Provenance.** The zoo data directory (`examples/quasicrystal/zoo_data/`) has NO EP5 zero list (only `dh_zeros.json`
  and `zoo_verdicts.json`), so the brief's EP5 item was done with the wall2/H harness lists: 2,923 on-line zeros and
  532 off-line pairs with 0 < Im ≤ 2000, complete block by block against the float argument-principle count N(2000) =
  3987 (wall2/H README); ARB only for Q4's 13 off-line pairs to T = 100 and the strip counts to t ≤ 1000. Float.
- **Caveat (bb).** EP5 = ζ·L(χ₋₂₀) + L(χ₋₄)L(χ₅) is a SUM of two Euler products of degree 2. No spacing law is expected
  for its on-line zeros, so the numbers below are reported as data; they are not compared with GUE or GUE2.
- **Numbers (2,918 gaps, γ_n ≥ 10; 27% of EP5's levels in this range are off-line; mean full-N δ = 1.364).**

| threshold | on-line mean 1: count, proportion | full-N: count, proportion |
|---|---|---|
| 0.5 | 624, 0.2138 | 357, 0.1223 |
| 0.5155 | 659, 0.2258 | 377, 0.1292 |
| 0.6 | 867, 0.2971 | 489, 0.1676 |
| 1.0 | 1,785, 0.6117 | 1,200, 0.4112 |

- Smallest gaps (n, γ_n, raw gap, δ full-N / on-line mean 1): (2796, 1929.4209, 0.01666, 0.0383 / 0.0286); (1201,
  944.3583, 0.02035, 0.0422 / 0.0309); (1554, 1180.5837, 0.01977, 0.0424 / 0.0307); (1481, 1125.7790, 0.03965, 0.0844 /
  0.0613); (1702, 1266.1606, 0.04058, 0.0879 / 0.0644).
- Near-hole check (478 host gaps): proportion of small gaps at distance 1 / 2 / 3 / 4–5 / 6–10 from a hole = 0.232 /
  0.246 / 0.274 / 0.276 / 0.288; 69% of the small gaps lie within 3 levels of a hole against 72% of all non-host gaps
  (enrichment 0.96). Host gaps have median δ 1.95 but minimum 0.30: in EP5 an off-line height can sit inside a SMALL
  on-line gap (two of the 478 host gaps have δ < 0.5), consistent with Q3's finding that EP5's holes are not all large.
- Reading: a fake with an off-line pair for every 5.5 on-line zeros has one gap in five below half its mean spacing.
  Data, not a law.
- **T2 (lead/contrarian).** EP5's 0.21 is the superposition signature of a sum of two L-functions: the on-line zeros of
  ζ·L(χ₋₂₀) + L(χ₋₄)L(χ₅) interleave two zero sets that do not repel each other, so close pairs are far more frequent than
  in a single GUE-like sequence (Q3 §1.3 saw the same intermediate GUE/GUE2 behaviour in the pair correlation). That is
  the mechanism by which "no Euler product" shows up in gap statistics; it is descriptive, not a spacing law.

## 5. What the kernel ladders in the checkout certify about ordinates (contrarian (ii); `out/ladder_brackets.py`)

Parsed read-only from `examples/zeta_reflection/lean/` (COMPUTED summary of PROVED artefacts; alternation of signs
within every band/chunk verified, 0 violations):
- **Arb4 segments h1000..h8000** (AND_ladder_h8000_kernel): 203 bands, 8,065 grid points `PtD` (t = num/2^10, sign bit),
  7,862 within-band brackets. Each band stores ONE point per sign run. Certified bracket of a zero = the interval
  between consecutive points: width in mean spacings min 0.25, p10 0.76, median 0.989, p90 1.23, max 1.46. Certified
  UPPER bound on a consecutive gap = (p_{i+2} − p_i)ρ: min 0.92, median 1.98. **Gaps certified below 0.5 / 0.5155 /
  0.6: 0 / 0 / 0; below 1.0: 2** (of 7,659 within-band gaps). No individual gap has a certified lower bound above 0.
- **RS5 chunks** (lane B5 / H11K; T510_C0, T1000_C0..C31, T8000Lo/Hi_C0, T10000_C0..C3; kernel-checked chunk modules per
  their headers, the h11000 NODE is draft): 39 chunks, 11,003 samples on the dyadic grid t = tn/64, 10,964 brackets;
  bracket widths median 0.997 (min 0.35, max 1.82); gap upper bounds min 0.94; **gaps certified below 0.5 / 0.6: 0 / 0;
  below 1.0: 1.** The 1/64 step is the SELECTION grid of the emitter (one sample per sign-constancy run, the point of
  largest |Z| in the run); the stored resolution is one point per zero.
- **The "ladder at height ~640k with box widths ≈ 0.03 of the mean spacing" (contrarian (2)).** What exists is the RS5
  band T1000, whose last chunk C31 ends at tn = 640000 on the 2^-6 grid, i.e. t = 10000, where one 1/64 step is 0.018
  of the mean spacing (0.03 of it would be reached near t ≈ 10^6). The certificates do not store the grid; they store
  one sample per zero. So **no ladder in this checkout carries ordinates at gap resolution**; all of them bracket each
  zero to about one mean spacing, and **certified gap proportions are the interval [0, 1]** at every threshold below 0.92. The h280000 node
  (432,474 zeros, Arb-conditional, status open) has no band files here; the 90 `RHInBox_*` boxes to height 4000 in the
  li island take the on-line zeros as a hypothesis, no ordinates.
- Lehmer's pair: see §2.4 (both ladders have a sign point inside the 0.0377 gap; the gap is certified < 1.87).
- The near-Lehmer pair 10898.87456 / 10898.95116: RS5 points 10898.28125, 10898.90625, 10899.625 (the middle one is the
  read-back's sample; kernel enclosure midpoint 0.010597, certified lower bound |Z|_lo = 0.010414 = midpoint − hw 1.84e-4,
  margin 0.002437, ratio 0.010414/0.002437 = 4.272); certified gap interval (0, 1.60).

## 6. The RS5 1/64 template's refusal point (#748's open item; `out/rs5_refusal.py` → `rs5_refusal.{json,txt}`)

**The template (CITED-READ: `research/h11k/emit5h.py`; the H11K read-back §6.3,
`governance/h11000/READBACK_AND_ladder_h11000_kernel_A1.md`).** On the grid t = k/64 the emitter keeps, per
sign-constancy run of Z, the grid point of largest |Z|; the kernel accepts the sample iff its RS4 enclosure clears the
margin m(t) = (13/5)·E/2^64 with E = ⌈2^64 t^{-3/4}⌉ + 1, i.e. iff |Z|_lo > (13/5) t^{-3/4}. A pair of zeros whose gap
contains no grid point with |Z|_lo above m(t) loses its sign change; the band count then falls short by 2 and the sharp
pins REJECT the band (no false theorem; the read-back's KT45 remark).

**Model (COMPUTED).** For every consecutive pair among the first 10^5 zeros with δ < 0.30 (2,109 pairs) we evaluate
Z at the 1/64 grid points inside the gap (python-flint `hardy_z`, Arb balls, 0.4 ms each), subtract a kernel enclosure
half-width hw, and divide by m(γ_n): ratio = (max_grid |Z| − hw)/m. The modelled hw = 2.1e-4 was read off as FLINT's
Z at the grid point (0.010621) minus the kernel's certified lower bound (0.010414), so it mixes a FLINT value with a
kernel bound; the kernel's own enclosure half-width at that sample is 1.84e-4 (midpoint 0.010597; §5 parse), and the
actual RS5 enclosures at tight samples run from 1.7e-4 to 5.7e-4. The sensitivity columns with hw = 0 and hw = 5.7e-4
cover that spread (bb, T-N2). The depth of a near-miss is |Z''|g²/8, so ratio ≈ c·δ² with c set by the local |Z''|.

**Validation against three kernel-certified samples (ARB-parsed from the chunk files):** 10898.90625 → model 4.27 (with
hw) vs certificate 4.272; 7005.078125 → model 1.06 vs certificate 1.052 (RS5_Band_T1000_C20); 5229.21875 → model 1.09 vs
certificate 1.0005 (the kernel's enclosure there is 5.7e-4 wide, the tightest pass in all 11,003 certified samples).

**Results.**
- Fitted law: log ratio = log c + s·log δ with s = 1.986 (free fit; the quadratic law holds). With s = 2 fixed:
  c = 1502 pooled, **δ* = c^{-1/2} = 0.0258** where the fitted ratio crosses 1; prefactor scatter sd 0.68 in log, so the
  10%/90% prefactors put δ* at 0.040 / 0.0175.
- Height dependence (the margin ∝ t^{-3/4} shrinks faster than |Z''| grows):

  | t range | pairs | median |Z''| | c | δ* |
  |---|---|---|---|---|
  | < 10^4 | 164 | 14.5 | 363 | **0.0525** |
  | 1–2·10^4 | 265 | 18.9 | 841 | **0.0345** |
  | 2–4·10^4 | 543 | 22.1 | 1,381 | **0.0269** |
  | 4–8·10^4 | 1,137 | 25.2 | 2,197 | **0.0213** |

  Closed form of the same thing: δ* ≈ ρ(t)·√(8·(13/5)·t^{-3/4}/|Z''|_typ).
- **Refusals among the first 10^5 zeros** (ratio < 1 with hw = 2.1e-4): n = 95248 (t = 71732.90, δ = 0.0219, 1 grid point,
  ratio 0.47; the TRUE maximum of |Z| in the gap is also below the margin, ratio 0.92: no mesh refinement helps, only a
  smaller remainder bound); n = 87761 (66678.08, δ = 0.0287, 2 points, ratio 0.44; true-max ratio 1.90: a 1/128 mesh
  would pass); n = 18859 (17143.79, δ = 0.0445, 2 points, 0.91; true-max 1.24: finer mesh passes). With hw = 0 only the
  first two are refused; with hw = 5.7e-4 Lehmer's pair (ratio 0.95) joins them. Near-refusals (1 ≤ ratio < 2): Lehmer
  7005 (1.06), 5229.20 (1.09; kernel 1.0005), 63137.21 (δ 0.0306, 1.61), 4292.73 (δ 0.094, 1.80, a shallow pair).
- By δ bin (hw = 2.1e-4): δ < 0.03: 2 pairs, both refused; 0.03–0.04: 2, min ratio 1.61; 0.04–0.05: 7, min 0.91, one
  refused; 0.05–0.06: 8, min 2.63; 0.06–0.08: 11, min 2.64; 0.08–0.10: 49, min 1.80; ≥ 0.10: no ratio below 2.1.
- **Mesh limit vs margin limit.** A run needs a grid point inside the gap: δ > ρ(t)/64 = 0.0126 (t = 10^3), 0.0183 (10^4),
  0.0241 (10^5), 0.0298 (10^6), 0.0412 (10^8). The margin limit δ*(t) (median prefactor) falls through the floor near
  t ≈ 5·10^4 as emitted (crossing 5.1·10^4 in the Tier-0 re-run of §6.1; the first version of this memo said "near 10^5",
  comparing the 4–8·10^4 bin's δ* with the floor at 10^5): below that height the margin binds (as in the H11K band),
  above it the 1/64 mesh itself binds, and a refusal there is cured by mesh refinement alone.
- **Per-band refusal probability at the H11K height.** With δ* ≈ 0.04 (upper decile of the prefactor at t ≈ 10^4) and
  GUE's P(δ < x) ≈ (π²/9)x³, a band of 3,541 zeros meets a refusable pair with probability ≈ 1 − exp(−3541·7.0e-5) ≈ 0.22,
  the read-back's "one band in four". That is a sharp-threshold estimate; integrating the fitted law with its prefactor
  scatter (Tier-0 addendum, §6.1) gives ≈ 0.5 per band at this height as emitted, with the model calibrated at 2.9
  predicted against 3 observed refusals over the first 10^5 zeros. [2026-10-15, bb T1-3, Tier-1 review addendum in §6.1:
  the 2.9 is a per-pair sum over the actual close pairs; the GUE-density method behind the ≈ 0.5 predicts 5.5 on the same
  zeros, so the ≈ 0.5 is not validated by it and likely over-predicts by ≈ 1.9×; with ζ's empirical small-gap density
  ≈ 0.36.] The H11K band's own smallest gap (0.0909) sits at ratio 4.27, in the easy tail.

**Statement for #748.** The RS5 1/64 template with the (13/5)t^{-3/4} margin certifies every consecutive pair whose
normalised gap exceeds about 0.05 at t ~ 10^4 (0.035 at 2·10^4, 0.027 at 3·10^4, 0.021 at 6·10^4), refuses below
≈ 0.6 of those values (the lower decile of the Z'' scatter), and in between depends on where the grid lands; the kernel
record contains a pass at 0.05% margin (5229.22) and Lehmer's pair at 5%. The refusal point is a property of our
remainder bound, not of ζ: it falls in normalised units like t^{-3/8} toward the mesh floor ρ/64, which it meets near
t ≈ 5·10^4 as emitted (seam glue; §6.1 Tier-0 addendum: ≈ 4·10^4 with the kernel's bridged constant 2, ≈ 3·10^4 with
its a-form constant 1.587, the two estimation methods differing by 10–15%).

### 6.1 The lever: the remainder constant (T1; engineering conclusion, not RH)

**(a) What sets the refusal point: the provable C0 constant, not ζ and not the mesh (CITED-READ in the checkout).** The
RS5 margin (13/5)·t^{-3/4} is the Arda Riemann–Siegel seam's C0 remainder bound: `RSSeam.rs_Z_C0_seam`, "remainder
(13/5) t^(-3/4)", holds from t ≥ 509 (`RS5_Eval.lean` header, `RS5_Z.lean` l. 2, `RS5_Band_Joint.lean` l. 10); `MarginOK` is
the integer inequality E/2^P ≥ t^{-3/4} and `PosOK`/`NegOK` compare the certified box against (13/5)E/2^P (`RS5_Eval.lean`);
the emitter writes the same 13/5 (`research/h11k/emit5h.py`). The kernel lemma `RSInt.rs_remainder_C0` (`RS_B3Bound.lean`,
glued as `rs_Z_C0` in `RS_Bridge.lean` / `RS4_Z.lean`) has constant 2, proved for t ≥ 10000, used as a fixed ±2/1000 margin;
the registered design Prop `RSRemainder 2 200` carries c = 2 from t ≥ 200 but "is justified by Gabcke's published
theorem. It is not formalized" (`docs/ANDURIL_ARB_DISCHARGE_2026-09-23.md` l. 548). Both facts the lead asked me to
confirm (constant 13/5; valid from t ≥ 509) are confirmed from the source. The team's own ledger calls the constant
deliberately loose: "The constant 2 is deliberately loose. An independent mpmath check over 40 heights in [10000, 11450]
measured the worst C0-corrected remainder at 0.104·t^(−3/4), a margin of about 20×. Gabcke's 0.127 is not claimed"
(`docs/ANDURIL_RIEMANN_SIEGEL_2026-09-24.md` l. 19; the B3 headline is l. 15); "Gabcke's 0.127 t^(-3/4) is NOT claimed;
our constant 2 is ~100x the true size (numerics: the C0-corrected remainder is ~0.02 t^(-3/4) on t in [200, 20000])"
(ibid. l. 117); "The registered Prop should say c = 2. Gabcke's 0.127 implies it with 15.7x slack"
(`ANDURIL_ARB_DISCHARGE_2026-09-23.md` l. 337). **Corrected (Tier-0 addendum below):** the n = 95248 refusal is beyond
mesh refinement only under the seam constant as emitted (true-max ratio 0.92); under the kernel's provable a-form
constant 1.587 its true-max ratio is 1.51, so it is mesh-fixable in principle, and the local-refinement test says: at
1/128 the best grid point gives |Z|_lo = 0.000491, ratio 1.36 before the enclosure half-width, which passes only if that
half-width is below 1.3·10^{-4} (1.8·10^{-4} at 1/512); at the 1.84·10^{-4} width recorded at the 10898 sample it does not
pass. The as-emitted refusals and the per-band refusal rate at the H11K height are the measured price of the loose
GLUE (seam constant applied at every height), not of the kernel's provable constant.

**Gabcke's bounds (literature values: CITED via the ledger, `ANDURIL_ARB_DISCHARGE_2026-09-23.md` l. 313–315, and READ in
the two secondary sources below; the ledger's own caveat, l. 546–547, is that nobody has checked these constants against
Gabcke's thesis, and the thesis was not read here either).**
- Hiary, "An explicit van der Corput estimate for ζ(1/2+it)", arXiv:1507.01261v4, eq. (11) and the sentence after it:
  applying the triangle inequality to the Riemann–Siegel formula "in [5, page 9]" (Gabcke 1979, Göttingen thesis),
  |ζ(1/2+it)| ≤ 2 Σ_{n≤n₁} cos(t log n − θ(t))/√n + β(2π/t)^{1/4} + |R₀(t)|, "where n₁ = ⌊√(t/2π)⌋, **|R₀(t)| < 0.127 t^{−3/4}
  for t ≥ 200**", with β = max|Ψ| = cos(π/8) < 0.93 (the C0 term kept). So the K = 0 constant is 0.127 with exponent −3/4.
- Bober–Hiary, "New computations of the Riemann zeta function on the critical line", arXiv:1607.00709v1, §2: "Gabcke
  derived in his thesis [10] explicit bounds for R_m(t) when m ≤ 10. For example, **if t ≥ 200, then |R₁(t)| < .053 t^{−5/4}**,
  |R₄(t)| < 0.017 t^{−11/4}, and |R₁₀(t)| < 25966 t^{−23/4}."
- Correction to the recollections in the brief: 0.053 is the K = 1 constant and goes with the exponent −5/4, not −3/4
  (the ledger flags the charter's "0.053 t^{−3/4}" as exactly this K = 1-constant / K = 0-exponent mix-up, l. 315).
  c₀ = 0.127, c₁ = 0.053 are as the lead recalled; Pugh's thesis and Arias de Reyna 2011 were not fetched (the arXiv id
  guessed for the latter, 1003.5041, is an unrelated paper; its arXiv listing was not found by the author search). The
  ledger's caveat stands: "The RS constants (0.127, 0.053, 5.95) were taken from the cited secondary sources. Nobody
  checked them against Gabcke's thesis" (l. 546–547).

**(b) What the constant does to the refusal point (COMPUTED from §6's law).** ratio ∝ δ²/margin: max|Z| ≈ |Z''|δ²/(8ρ²)
against c·t^{-3/4}, so δ* ∝ √c. The seam margin 13/5 is 20.5× Gabcke's 0.127. Hence:
- K = 0 at Gabcke's level, 13/5 → 0.127: every ratio grows by 20.5, δ* falls by √20.5 = 4.52: 0.053 → 0.012 (t < 10^4),
  0.034 → 0.0076 (1–2·10^4), 0.021 → 0.0047 (4–8·10^4), pooled 0.026 → 0.006, below every Lehmer-grade pair seen (smallest
  δ to 10^5: 0.0219). The three refusals among the first 10^5 zeros (ratios 0.44, 0.47, 0.91) become 9.0, 9.6, 18.6; the
  true-max ratio of n = 95248 becomes 18.8; Lehmer's pair goes from 1.05 to 21.5. The smallest normalised gap expected
  among N GUE-like gaps is about (9/(π²N))^{1/3} = 0.0097 at N = 10^6 and 0.0045 at N = 10^7, while δ*(t) at this constant
  is 0.012·(t/10^4)^{−3/8}, so a margin refusal would not recur before n ~ 10^7, and in practice never, because of the
  next point.
- The Gabcke-level δ* is BELOW the 1/64 mesh floor ρ(t)/64 = 0.0183 at t = 10^4 and 0.0241 at 10^5 (`rs5_refusal.json`,
  `mesh_limit`), at every height above t ≈ 3·10^3. So once the constant is lifted the mesh binds, and local refinement is
  the remaining lever: a mesh refusal (raw gap below 1/64, no grid point in the gap; n = 95248 has raw gap 0.0147 and
  was lucky to catch one point) is expected about once per 10^5 zeros and is cured by refining the grid locally, which is
  what Q4 did by hand at 7005 (mesh 1/4 → 1/40; `certs/lehmer_pair_7005.json`).
- K = 1 (0.053 t^{−5/4} against 0.127 t^{−3/4}) is worth a further factor 0.127/(0.053·10^{−2}) ≈ 240 in the margin at
  t = 10^4, i.e. another ≈ 15.5× in δ* (growing like t^{1/4}); it removes margin refusals for the foreseeable ladder and
  leaves the mesh as the only limit.

**(c) Conclusion (engineering, not RH; corrected by the Tier-0 addendum).** As emitted, the template is capped by the seam
glue: the constant 13/5 is applied at every height ≥ 509, its margin binds the refusal point up to t ≈ 5·10^4 and the
1/64 mesh binds above. With the provable per-height constant (13/5 below 10^4; above 10^4 the kernel lemma's 2, bridged
today, or its a-form 1.587, which needs a one-line bridge) the template is mesh-bound above ≈ 4·10^4 (constant 2;
3.7–4.1·10^4 by the two methods of the addendum) or ≈ 3·10^4 (constant 1.587; 2.9–3.4·10^4). The seam constant is 20.5×
Gabcke's unformalised 0.127, the a-form constant 12.5× it;
formalising Gabcke K = 0 removes the refusals seen so far, K = 1 removes them for the foreseeable ladder; the 1/64 mesh
then becomes binding and needs local refinement at close pairs. The lever is a kernel-checked Gabcke K = 0 constant, then
K = 1, with the repo's caveat that the constants are literature values not yet checked against the thesis. Nothing was
built here; the measured slack (the ledger's 0.02–0.104·t^{−3/4} numerics against 13/5) says even Gabcke's 0.127 leaves a
factor 1.2–6 unused.

[2026-10-15, lead, on bb's recommendation: every per-band refusal probability in this addendum is a GUE-model, margin-mode
estimate, uncertain by about ×2 either way and not validated by the data; the robust facts that replace them, including the
enclosure-width conditions, are in the WALL-7 gate's dated correction (gate md5 c256b671) and [auditor's tree]/review_wall7/REVIEW_T.md.
In particular the enclosure-width caveat is live for 3/5 too, and under ANY constant n = 95248 needs hw < 4.6e−4 at 1/64.]
**Tier-0 addendum (2026-10-15, lead + bb; `out/tier0_check.py` → `tier0_check.{json,txt}`; pre-edit copy
`out/gaps_pre_tier0.md`). The per-height PROVABLE margin instead of the seam glue.**
- *Sources (CITED-READ, `examples/zeta_reflection/lean/`).* `RS_B3Bound.lean`: `rs_remainder_C0_alpha` (l. 727, t ≥ 10000)
  ends at `2/5 · a^(−3/2)` (l. 782), a = √(t/2π); `rsAlpha_rpow_neg_three_halves` (l. 792): a^{−3/2} = (2π)^{3/4} t^{−3/4};
  `two_pi_rpow_three_quarters_le` (l. 800): (2π)^{3/4} ≤ 4; the headline `rs_remainder_C0` (l. 813, t ≥ 10000) proves the
  t-form 2·t^{−3/4} by `≤ 2/5·((2π)^{3/4} t^{−3/4})` (l. 822) then `≤ 2 t^{−3/4}` (l. 824, nlinarith). So the literal
  constants are (2/5)·a^{−3/2} in a-form, i.e. (2/5)(2π)^{3/4} = 0.4 × 3.9686 = **1.587** t^{−3/4}, rounded to **2** t^{−3/4}
  in t-form (the "2" is the rounding (2π)^{3/4} ≤ 4). `RS_Bridge.lean` `rs_Z_C0` (l. 46, t ≥ 10000) carries the t-form 2
  (l. 53); there is no a-form bridge. `RSSeam_B3Bound.lean` header l. 9/11: the seam gives (13/20) a^{−3/2} in a-form and
  (13/5) t^{−3/4} in t-form for t ≥ 509 (again the ≤ 4 rounding: (13/20)·4 = 13/5); `RSSeam_Bridge.lean` l. 41
  `rs_Z_C0_seam` is what the RS5 lane is glued to, and `emit5h.py` applies 13/5 at every height. **So §6's refusal figures
  describe the template AS EMITTED, not the constant the kernel already proves above 10^4.** Gabcke's 0.127 is 20.5× below
  the seam constant and **12.5×** below the a-form constant (1.587/0.127), not 20×.
- *Re-run with margin_k(t) = (13/5)t^{−3/4} for t < 10^4 and k·t^{−3/4} for t ≥ 10^4, k ∈ {13/5 as emitted, 2, 1.587}.*
  Everything scales from §6: ratios × 2.6/k above 10^4, δ* × √(k/2.6). δ* (median prefactor, slope-2 fit per height bin)
  against the 1/64 mesh floor ρ(t)/64 at the bin centre:

  | t range | floor | as emitted 13/5 | kernel 2 (bridged) | kernel a-form 1.587 |
  |---|---|---|---|---|
  | < 10^4 (seam only) | 0.0155 | 0.0525 | 0.0525 | 0.0525 |
  | 1–2·10^4 | 0.0192 | 0.0345 | 0.0302 | 0.0269 |
  | 2–4·10^4 | 0.0209 | 0.0269 | 0.0236 | 0.0210 (= floor) |
  | 4–8·10^4 | 0.0226 | 0.0213 (< floor) | 0.0187 (< floor) | 0.0167 (< floor) |

  Closed form δ* = ρ√(8k t^{−3/4}/|Z''|_typ) at exact heights (floor in brackets): t = 10^4 (0.0183): 0.0389 / 0.0341 /
  0.0304; 2·10^4 (0.0201): 0.0303 / 0.0266 / 0.0237; 4·10^4 (0.0218): 0.0238 / 0.0209 / 0.0186; 8·10^4 (0.0235): 0.0198 /
  0.0174 / 0.0155; 10^5 (0.0241): 0.0186 / 0.0163 / 0.0146. **Crossing of the median refusal point with the mesh floor
  (the margin stops binding above): 5.1·10^4 as emitted, ≈ 4·10^4 with constant 2, ≈ 3·10^4 with constant 1.587.** Two
  methods: the smooth law δ*(t) ∝ t^{−3/8}·|Z''|^{−1/2} (|Z''| trend fitted across bins) gives 5.1 / 4.1 / 3.4·10^4;
  log-linear interpolation of the exact-height rows above gives 5.1 / 3.7 / 2.9·10^4; they agree as emitted and differ by
  10–15% for the two provable constants (bb, T-T0-N1), so quote 3.7–4.1·10^4 and 2.9–3.4·10^4. The first version of §6
  put the as-emitted crossing "near 10^5"; 5·10^4 is the number.
- *The three 1/64 refusals among the first 10^5 zeros (grid ratio with hw = 2.1·10^{-4} / true-max ratio).* As emitted:
  n = 87761 refused (0.44 / 1.90), n = 95248 refused (0.47 / 0.92), n = 18859 refused (0.91 / 1.24). Constant 2 above
  10^4: 87761 refused (0.58 / 2.46), 95248 refused (0.62 / 1.20), **18859 passes (1.18 / 1.61)**. Constant 1.587: 87761
  refused (0.73 / 3.11), 95248 refused (0.78 / **1.51**, bb's 0.92 → 1.51 confirmed), 18859 passes (1.48 / 2.03). So two
  refusals survive at 1/64 under either provable constant, both at t ≈ 7·10^4, and both are mesh-fixable in principle
  (true-max ratio > 1). Near-refusals unchanged below 10^4 (Lehmer 7005: 1.06; 5229: 1.09).
- *n = 95248 under local refinement (python-flint Z balls, |Z|_lo = |mid| − rad; raw gap 0.01470 < 1/64 = 0.01562).* Best
  grid point inside the gap: 1/64 and 1/128: |Z|_lo = 0.000491 (the 1/128 point added is worse); 1/256: 0.000520; 1/512 and
  1/1024: 0.000544 (true max 0.000546). Margins at t = 71733: 0.000593 (13/5), 0.000456 (2), 0.000362 (1.587). Ratios,
  with the enclosure half-width hw = 0 / 1.84·10^{-4} / 2.1·10^{-4}:

  | mesh | 13/5 | 2 | 1.587 | hw_max for a pass at 1.587 |
  |---|---|---|---|---|
  | 1/64, 1/128 | 0.83 / 0.52 / 0.47 | 1.08 / 0.67 / 0.62 | 1.36 / 0.85 / 0.78 | 1.3·10^{-4} |
  | 1/256 | 0.88 / 0.57 / 0.52 | 1.14 / 0.74 / 0.68 | 1.44 / 0.93 / 0.86 | 1.6·10^{-4} |
  | 1/512, 1/1024 | 0.92 / 0.61 / 0.56 | 1.19 / 0.79 / 0.73 | 1.50 / 0.99 / 0.92 | 1.8·10^{-4} |

  **Verdict on bb's prediction:** under the a-form constant the pair is mesh-fixable at 1/128 with hw = 0 (ratio 1.36) but
  NOT at the kernel enclosure width recorded at the 10898 sample (1.84·10^{-4}: ratio 0.85); it needs hw < 1.3·10^{-4} at
  1/128, or 1/512 refinement plus hw < 1.8·10^{-4}. Under constant 2 it needs hw < 3.5·10^{-5} (1/128) to 8.8·10^{-5}
  (1/512), unrealistic; as emitted no mesh helps (hw_max < 0). The kernel's enclosure width at t ≈ 7·10^4 is not measured
  (the certified chunks end at 11004, where it is 1.7–5.7·10^{-4}), so the pair is "fixable with 1/128 refinement" only
  conditionally on that width. Under the RSC0 Tier-1 target constant 3/5 (margin 0.6·t^{−3/4} = 1.37·10^{-4} at
  t = 71733) the pair passes at the 1/64 mesh itself: ratio 2.25 with the recorded hw 1.84·10^{-4} (2.06 at hw 2.1·10^{-4},
  3.59 at hw 0; true max minus the recorded hw gives 2.6, the contrarian's arithmetic, 4.0 at hw 0), so the enclosure-width
  caveat is live only for the 1.587 tier (and for constant 2), not for 3/5. [2026-10-15, bb T1-4: true only at the
  recorded hw. Under 3/5 the 1/64 pass needs hw < 3.54·10^{-4} (95248) and < 3.43·10^{-4} (87761); the measured RS5 spread
  reaches 5.7·10^{-4}, where both are refused at 1/64 and 95248 at every mesh (hw_max 4.07·10^{-4} at 1/512). The caveat is
  live for 3/5 too; see the Tier-1 review addendum.] n = 87761 by contrast is a pure mesh refusal
  under every constant then considered (13/5, 2, 1.587: 1/64 ratios 0.44 → 0.58 → 0.73 at hw = 2.1·10^{-4}): at 1/128 the
  best point gives |Z|_lo = 0.001187 ≈ true max, ratios 1.56 (13/5), 2.03 (2), 2.55 (1.587) at hw = 2.1·10^{-4}; under
  3/5 its 1/64 ratio is already 1.9 (2.1 at hw 1.84·10^{-4}; true-max ratio 8.2), so it passes without refinement
  [bb T1-4: for hw < 3.43·10^{-4}; above that it needs 1/128, which passes up to hw 1.04·10^{-3}].
- *Per-band refusal probability at the H11K height (3,541 gaps; 67% of the band lies below 10^4, where only the seam
  constant is provable).* Integrating the fitted law with its lognormal prefactor scatter (σ = 0.68) over GUE's small-gap
  density gives, as emitted, E = 0.72 refusals per band, P(≥ 1) = 0.51; with the per-height provable constant 0.50
  (k = 2) and 0.49 (k = 1.587), because two thirds of this band keep the seam; if the sharper constant held at every height
  of the band, 0.39 (k = 2) and 0.29 (k = 1.587). Calibration: the same model predicts 2.9 refusals among the first 10^5
  zeros (observed 3 with hw = 2.1·10^{-4}, 2 with hw = 0); the sharp-threshold estimate in §6 (0.22) ignores the scatter.
  [2026-10-15, bb T1-3: that 2.9 is a per-pair sum over the actual 2,109 close pairs, not the GUE-density method used for
  0.51 / 0.50 / 0.49 / 0.39 / 0.29, which predicts 5.5 on the same zeros; these per-band figures are NOT validated by the
  calibration and likely over-predict by ≈ 1.9×. With ζ's empirical small-gap density: 0.36 as emitted, 0.33 at
  k = 1.587 per height (± ≈ 45% in E); Tier-1 review addendum.]
  The H11K band itself has no refusable pair under any constant (smallest gap 0.0909: ratio 4.27 / 5.55 / 7.0).
- *Statement.* The refusal point is set by the C0 remainder constant actually applied, not by ζ and not by the mesh. The
  constant the template applies is the seam glue (13/5 everywhere); the constant the kernel proves above 10^4 is 2 in
  t-form and 1.587 in a-form. Lifting the glue to the provable per-height constant passes one of the three observed
  refusals (18859) at the 1/64 mesh, makes the other two mesh-fixable in principle (one of them, 95248, only at an
  enclosure width below 1.3–1.8·10^{-4}), and moves the mesh-bound regime down from ≈ 5·10^4 to ≈ 4·10^4 (constant 2;
  3.7–4.1·10^4) or ≈ 3·10^4 (constant 1.587; 2.9–3.4·10^4); Gabcke's 0.127 would move it below every height where the
  kernel lemma applies. All COMPUTED; nothing built.

[2026-10-15, lead, on bb's recommendation: every per-band refusal probability in this addendum is a GUE-model, margin-mode
estimate, uncertain by about ×2 either way and not validated by the data; the robust facts that replace them, including the
enclosure-width conditions, are in the WALL-7 gate's dated correction (gate md5 c256b671) and [auditor's tree]/review_wall7/REVIEW_T.md.
In particular the enclosure-width caveat is live for 3/5 too, and under ANY constant n = 95248 needs hw < 4.6e−4 at 1/64.]
**Tier-1 addendum (2026-10-15, bb R2 on the RSC0 ledger; `out/tier1_check.py` → `tier1_check.{json,txt}`; pre-edit copy
`out/gaps_pre_tier1.md`). The scatter-calibrated law at the Tier-1 target constants: (21/25)·t^{−3/4} in the seam region
t < 10^4 and (3/5)·t^{−3/4} for t ≥ 10^4, per height as in the Tier-0 addendum.** Same law (ratio ≈ c(t)δ², prefactor
log-scatter σ = 0.68, c scaled by 2.6/k in each height range), plus the mesh-refusal mode counted separately: a gap of raw
length g < 1/64 contains a grid point with probability 64g, so E_mesh = N·(π²/36)·(ρ/64)³ per band of N gaps.
- *δ*(t) (median prefactor) against the mesh floor ρ(t)/64.* By bin: t < 10^4: 0.0299 (floor 0.0155 at the bin centre,
  0.0178–0.0183 at 8·10^3–10^4), so the margin still binds below 10^4 with 21/25; 1–2·10^4: 0.0166 vs 0.0192; 2–4·10^4:
  0.0129 vs 0.0209; 4–8·10^4: 0.0102 vs 0.0226, all below the floor. Closed form at exact heights (floor in brackets):
  t = 9.99·10^3 (0.0183): 0.0253; **10^4 (0.0183): 0.0187**; 1.2·10^4 (0.0188): 0.0179; **2·10^4 (0.0201): 0.0146**;
  **5·10^4 (0.0223): 0.0108**; 10^5 (0.0241): 0.0090. For comparison, as emitted / Tier 0 at 10^4: 0.0389 / 0.0304; at
  2·10^4: 0.0303 / 0.0237; at 5·10^4: 0.0224 / 0.0175.
- *Crossing where the margin stops binding.* It sits at the constant's own switch: just below 10^4 the 21/25 margin
  binds (δ* 0.0253 > floor 0.0183); at 10^4 the 3/5 margin is at the floor (0.0187 vs 0.0183) and below it from
  ≈ 1.05·10^4 (log-linear interpolation of the exact rows: 1.05·10^4; the smooth law anchored on the 4–8·10^4 bin:
  1.5·10^4; the two methods bracket it, 1.0–1.5·10^4). Under Tier 1 the template is mesh-bound at every height ≥ ≈ 10^4
  and margin-bound only in the seam region below 10^4. [2026-10-15, bb T1-2: over-claimed. This crossing holds for the
  MEDIAN refusal point δ* only; through the lognormal tail the margin-refusal mode still leads the mesh mode up to
  ≈ 4·10^4 (per band: 0.030 vs 0.006 at 1.2·10^4, 0.0141 vs 0.0078 at 2·10^4). See the Tier-1 review addendum.]
- *Per-band refusal probability (3,541 gaps), margin mode / mesh mode / either; the sharp-threshold figure in brackets.*
  H11K band [7962.75, 11004], 67% below 10^4 with 21/25: **0.119 / 0.006 / 0.124** (sharp threshold at 3/5: 0.017; the
  RSC0 ledger's ≈ 0.07 is a sharp-threshold figure of the same kind), against 0.514 / 0.006 / 0.517 as emitted and 0.491 /
  0.006 / 0.494 at Tier 0; the residual 0.12 comes almost entirely from the two thirds of the band below 10^4, where only
  21/25 applies. A band at 1.2·10^4 (entirely above 10^4, 3/5): **0.029 / 0.006 / 0.035** (sharp 0.017; as emitted 0.235 /
  0.006 / 0.240; Tier 0 0.120 / 0.006 / 0.126). A band at 5·10^4: **0.007 / 0.011 / 0.018** (sharp 0.004; as emitted 0.061 /
  0.011 / 0.072; Tier 0 0.030 / 0.011 / 0.040): here mesh refusals already outnumber margin refusals, and a mesh refusal is
  cured by local refinement alone. Calibration as in the Tier-0 addendum (the same law predicts 2.9 refusals among the
  first 10^5 zeros as emitted, 3 observed); the lognormal tail is the main model uncertainty, and the sharp-threshold
  figures are its lower edge. [2026-10-15, bb review of this addendum, corrections in the Tier-1 review addendum below.
  T1-1: the H11K sharp-threshold figures were evaluated at c(1.05·10^4) only; weighted over the band like the margin
  figure they are 0.072 (Tier 1; so the RSC0 ledger's ≈ 0.07 was right for this band), 0.349 (as emitted), 0.331
  (Tier 0), not 0.017 / 0.147 / 0.073. T1-7: "either" double-counted gaps below ρ/64; corrected 0.119 (H11K), 0.030
  (1.2·10^4), 0.014 (5·10^4). T1-3: the 2.9 is a per-pair sum over the actual close pairs, while these per-band figures
  use GUE's small-gap density, which predicts 5.5 on the same zeros; the calibration does NOT validate the per-band
  probabilities, which likely over-predict by ≈ 1.9×.]
- *The seven pairs that were refused or near-refused as emitted, under Tier 1 at the 1/64 mesh (hw = 2.1·10^{-4} /
  true max):* 87761: 1.92 / 8.2; 95248: 2.06 / 4.0; Lehmer 7005 (21/25): 3.28 / 3.6; 5229 (21/25): 3.39 / 3.6; 18859:
  3.92 / 5.4; 4292.7 (21/25): 5.58 / 5.8; 63137: 6.98 / 9.3. **No refusal among the first 10^5 zeros under Tier 1**, and
  none of these needs mesh refinement. [2026-10-15, bb T1-4: only for an enclosure half-width hw < 3.43·10^{-4}
  (87761; 95248: < 3.54·10^{-4}) at the 1/64 mesh. At the measured RS5 spread's upper end, 5.7·10^{-4}, both are refused;
  87761 passes at 1/128, 95248 at no mesh up to 1/1024. See the Tier-1 review addendum.]
- *Statement.* At the Tier-1 constants the margin-refusal mode is gone above 10^4 at these heights: the template becomes
  mesh-bound from ≈ 10^4 upward (≈ 1–2% of bands of 3,541 zeros see a sub-1/64 gap, curable by local refinement), while
  the seam region below 10^4 keeps a ≈ 12% per-band margin-refusal probability with 21/25 at the H11K band's height, so the
  seam constant is the one that still costs. All COMPUTED; nothing built. [2026-10-15: SUPERSEDED by the statement of the
  Tier-1 review addendum below (bb T1-2 mesh-bound only for the median δ*; T1-3 per-band figures not validated; T1-4
  conditional on hw; T1-5 0.6–1.1%; T1-6 ≈ 9% with the law's height dependence).]

**Tier-1 review addendum (2026-10-15; bb's binding review of the Tier-1 addendum, `[auditor's tree]/review_wall7/REVIEW_T.md`,
findings T1-1 to T1-7). Script `out/tier1_check.py` revised and re-run → `tier1_check.{json,txt}`; the pre-review script and
outputs are kept as `out/tier1_check_pre_t1review.{py,json,txt}`; pre-edit copy of this memo `out/gaps_pre_t1review.md`
(md5 8bee0d56fe24690a2058963bacd6ffad).** Each finding was checked against the scripts and the data before writing, and all
seven are accepted; I disagree with none. The Tier-1 addendum above is kept verbatim, with a bracketed pointer at each
sentence corrected here. COMPUTED throughout.
- *T1-1, the sharp-threshold bracket (binding).* The pre-review script evaluated the H11K band's sharp-threshold figure
  at c(1.05·10^4) only (pre-review `tier1_check.py` l. 101), i.e. on the third of the band above 10^4, while the margin
  figure beside it uses the 67%/33% mix of c(9·10^3) and c(1.05·10^4). Weighted the same way, the sharp-threshold
  probability for the H11K band is **0.072 under Tier 1, 0.349 as emitted, 0.331 under Tier 0** (bb's 0.330 is the same
  0.3309 rounded down), replacing 0.017 / 0.147 / 0.073. So the RSC0 ledger's "≈ 0.07" was the right sharp-threshold
  figure for this band, and the addendum's comparison sentence was wrong. The bands at 1.2·10^4 and 5·10^4 each sit in
  one height bin and keep their sharp figures (0.017 and 0.004 under Tier 1).
- *T1-2, where the margin mode stops leading (binding).* The crossing at 1.0–1.5·10^4 is where the MEDIAN refusal point
  δ* falls below the mesh floor ρ/64. It is not where margin refusals stop outnumbering mesh refusals, because the
  lognormal tail of the prefactor keeps refusing pairs well above δ*. Expected refusals per band of 3,541 gaps under
  Tier 1, margin mode against mesh mode (bin c; height-resolved c of T1-6 in brackets):

  | t | 1.2·10^4 | 2·10^4 | 3·10^4 | 3.5·10^4 | 4·10^4 | 5·10^4 | 6·10^4 |
  |---|---|---|---|---|---|---|---|
  | margin | 0.030 (0.038) | 0.0141 (0.0215) | 0.0141 (0.0140) | 0.0141 (0.0119) | 0.0070 (0.0106) | 0.0070 (0.0083) | 0.0070 (0.0068) |
  | mesh | 0.0064 | 0.0078 | 0.0091 | 0.0096 | 0.0100 | 0.0108 | 0.0115 |

  The margin mode leads up to ≈ 4·10^4 (at the 4·10^4 bin edge with bin c; between 4 and 5·10^4 with height-resolved c)
  and the mesh mode leads above. Corrected sentence: under Tier 1 the median refusal point is below the mesh floor from
  ≈ 10^4 upward, but the template is mesh-bound in the sense that matters (most refusals are sub-1/64 gaps) only above
  ≈ 4·10^4; between 10^4 and 4·10^4 margin refusals still lead.
- *T1-3, the calibration does not validate the per-band probabilities (binding).* The "2.9 predicted against 3
  observed" is a per-pair sum, Σ Φ((−ln c(γ_n) − 2 ln δ_n)/σ) over the 2,109 actual close pairs among the first 10^5
  zeros (recomputed: 2.922). The per-band figures come from a different method: GUE's small-gap density (π²/3)δ² times the
  same lognormal scatter. That method, applied to the same first 10^5 zeros as emitted, predicts **5.52 refusals**,
  1.89× the per-pair sum, against 3 observed (Poisson P(≤ 3 | 5.52) = 0.20, so not a firm rejection). The cause is that ζ
  has fewer small gaps than GUE at these heights, the finite-height repulsion of §2.3:

  | δ below | 0.03 | 0.04 | 0.05 | 0.06 | 0.08 | 0.10 |
  |---|---|---|---|---|---|---|
  | ζ, first 10^5 zeros | 2 | 4 | 11 | 19 | 30 | 79 |
  | GUE, (π²/9)x³ per gap | 3.0 | 7.0 | 13.7 | 23.7 | 56.1 | 109.7 |

  **So the calibration validates the per-pair law, not the per-band probabilities. The GUE-density per-band figures
  (0.51 and 0.49 in §6 and the Tier-0 addendum; 0.124, 0.035 and 0.018 in the Tier-1 addendum, which T1-7 corrects to
  0.119, 0.030 and 0.014) likely over-predict by ≈ 1.9× at these heights.** A further limit, which bb did not raise: c
  was fitted per height bin on the same 2,109 pairs, so even the per-pair 2.9 against 3 is an in-sample consistency
  check, not an out-of-sample test. Per-band estimates with ζ's EMPIRICAL small-gap density instead of GUE's
  (COMPUTED): the gaps of the first 10^5 zeros in the window [t_b/2, 2t_b] around the band's centre t_b, each weighted
  by its refusal probability at the band's own c and mesh floor (margin and mesh modes combined without double
  counting, as in T1-7), rescaled to 3,541 gaps. P(≥ 1 refusal per band), with E ± its sampling error in brackets:

  | band | as emitted | Tier 0 | Tier 1 | window gaps (of them δ < 0.05) |
  |---|---|---|---|---|
  | H11K [7962.75, 11004] | 0.357 (0.44 ± 0.20) | 0.334 (0.41 ± 0.18) | **0.053** (0.055 ± 0.032) | 16,675 (3) |
  | at 1.2·10^4 | 0.097 (0.10 ± 0.06) | 0.029 (0.030 ± 0.019) | **0.001** (0.0008 ± 0.0006) | 22,088 (2) |
  | at 5·10^4 | 0.046 (0.047 ± 0.027) | 0.017 (0.017 ± 0.012) | **0.002** (0.0018 ± 0.0017) | 70,997 (8) |

  These rest on two to eight gaps below 0.05 per window, so their errors run from 45% to 100%. They are lower than the
  GUE figures by factors from 1.4 (H11K as emitted) to ≈ 35 (1.2·10^4 under Tier 1), largely because the windows hold
  no gap near Tier 1's δ* above 10^4 (0.010–0.017; the smallest gap among the first 10^5 zeros is 0.0219). They
  describe ζ at these heights. The GUE figures are the model for heights where ζ's small-gap deficit has closed; that
  deficit is the known finite-height effect and shrinks with height.
- *T1-4, the Tier-1 pass is conditional on the enclosure half-width (binding).* I recomputed python-flint Z on the 1/64
  grid for all 2,109 close pairs (δ < 0.30) among the first 10^5 zeros; the result reproduces `rs5_refusal.json`'s stored
  values exactly. For each pair, hw_max = best |Z|_lo − margin is the largest kernel enclosure half-width at which the
  pair still passes. Under Tier 1 at 1/64 the lowest are n = 87761: 3.43·10^{-4}; n = 95248: 3.54·10^{-4}; then 82552
  (63137): 1.11·10^{-3}; 18859: 1.38·10^{-3}; 73997 (57274): 1.77·10^{-3}; every other pair is above 2.1·10^{-3} (Lehmer
  7005 under 21/25: 2.7·10^{-3}). So **"no refusal among the first 10^5 zeros under Tier 1" holds at the 1/64 mesh if and
  only if the enclosure half-width at those two samples is below ≈ 3.4·10^{-4}**. That is true at the recorded
  1.84·10^{-4} and at the modelled 2.1·10^{-4}. It fails in the upper part of the measured RS5 spread at tight samples,
  1.7–5.7·10^{-4} (§6), above 3.43·10^{-4}: at hw = 4·10^{-4} and at 5.7·10^{-4} both pairs are refused at 1/64, and no
  other pair is. Under local refinement with Tier 1, hw_max is:

  | pair | 1/64 | 1/128 | 1/256 | 1/512 | 1/1024 |
  |---|---|---|---|---|---|
  | 87761 (t = 66678.08) | 3.43·10^{-4} | 1.04·10^{-3} | 1.04·10^{-3} | 1.04·10^{-3} | 1.04·10^{-3} |
  | 95248 (t = 71732.90) | 3.54·10^{-4} | 3.54·10^{-4} | 3.83·10^{-4} | 4.07·10^{-4} | 4.07·10^{-4} |

  So 87761 passes with 1/128 refinement anywhere in the measured spread. 95248 cannot pass at any mesh once hw exceeds
  4.07·10^{-4}; at hw = 5.7·10^{-4} only a tighter enclosure passes it [2026-10-15: "or a smaller constant" deleted, bb: false, since 95248's true max |Z| is 5.456e−4]. The b70037ee sentence "the
  enclosure-width caveat is live only for the 1.587 tier (and constant 2), not for 3/5" therefore holds only at the
  recorded hw; the caveat is live for 3/5 too, with threshold ≈ 3.4·10^{-4} at 1/64 and 4.07·10^{-4} at any mesh for
  95248. The addendum's "none of these needs mesh refinement" holds for hw < 3.43·10^{-4}. The kernel's enclosure width at
  t ≈ 7·10^4 is unmeasured; the certified chunks end at 11004. That width is the input that decides these statements.
- *T1-5, the mesh share (nit).* The mesh-refusal share is 0.6–1.1% of bands at the tabulated heights (P_mesh 0.006 at
  1.0–1.2·10^4, 0.011 at 5·10^4). It reaches 2% only near 4·10^5.
- *T1-6, bin c at exact heights (nit).* The per-band figures apply each bin's fitted c at the band's exact height. The
  < 10^4 bin's close pairs have median height 6.0·10^3 (bb: ≈ 5.5·10^3), and the law c ∝ t^{3/4}|Z''|/ρ², with the fitted
  |Z''| ∝ t^{0.19}, makes c larger at 9·10^3 than the bin value. Re-running with c resolved in height inside each bin,
  integrated over the band, the H11K margin-refusal probability under Tier 1 is **0.088, ≈ 9% rather than ≈ 12%**. In the
  same variant, as emitted it is 0.426 rather than 0.514, and under Tier 0 0.385 rather than 0.491. The band at 1.2·10^4
  moves the other way, 0.037 rather than 0.029 under Tier 1, because the 1–2·10^4 bin's pairs sit at a median of
  1.5·10^4. At 5·10^4 "either" is 0.015 rather than 0.014. This is model sensitivity, and the conclusions stand.
- *T1-7, "either" double-counted (nit).* The pre-review "either" added the two modes as independent, which counts twice
  the gaps below ρ/64 that the margin integral also covers. The corrected combination counts a gap once: it is refused
  if it holds no grid point, or if it holds one and fails the margin. Corrected "either" values: Tier 1 0.119 (H11K),
  0.030 (1.2·10^4), 0.014 (5·10^4); as emitted 0.514 / 0.235 / 0.063; Tier 0 0.491 / 0.120 / 0.033. At 5·10^4 under Tier 1
  the margin refusals at gaps that hold a grid point have probability 0.004, against 0.011 for mesh refusals, so "mesh
  outnumbers margin" there is strengthened.
- *Corrected Tier-1 table (GUE density; margin / mesh / either, with the band-weighted sharp-threshold figure in
  brackets; all per-band probabilities subject to T1-3).*

  | band | as emitted | Tier 0 | Tier 1 |
  |---|---|---|---|
  | H11K [7962.75, 11004] | 0.514 / 0.006 / 0.514 (0.349) | 0.491 / 0.006 / 0.491 (0.331) | 0.119 / 0.006 / 0.119 (0.072) |
  | at 1.2·10^4 | 0.235 / 0.006 / 0.235 (0.147) | 0.120 / 0.006 / 0.120 (0.073) | 0.029 / 0.006 / 0.030 (0.017) |
  | at 5·10^4 | 0.061 / 0.011 / 0.063 (0.037) | 0.030 / 0.011 / 0.033 (0.018) | 0.007 / 0.011 / 0.014 (0.004) |

- *Statement (replaces the Tier-1 addendum's statement).* At the Tier-1 constants the median refusal point falls below
  the 1/64 mesh floor from ≈ 1.0–1.5·10^4 upward. The margin-refusal mode, through the prefactor's tail, still leads the
  mesh mode up to ≈ 4·10^4. Only above that are most refusals sub-1/64 gaps curable by local refinement, at 0.6–1.1% of
  bands of 3,541 zeros between 10^4 and 5·10^4. The seam region below 10^4 carries the largest per-band margin-refusal
  probability at the H11K band's height: ≈ 9–12% with 21/25 by the GUE-density model (height-resolved c and bin c), and
  0.072 by the sharp threshold, which is the RSC0 ledger's ≈ 0.07. Every GUE-density per-band probability likely
  over-predicts by ≈ 1.9× at these heights: the same method predicts 5.5 refusals among the first 10^5 zeros as emitted,
  against 3 observed. With ζ's empirical small-gap density the H11K figure under Tier 1 is 0.05 ± 0.03. The statement
  "no refusal among the first 10^5 zeros under Tier 1" holds at the 1/64 mesh for an enclosure half-width below
  ≈ 3.4·10^{-4}. Across the measured spread up to 5.7·10^{-4}, 87761 needs 1/128 refinement, and 95248 is refused at every
  mesh once hw exceeds 4.07·10^{-4}. The kernel's enclosure width at t ≈ 7·10^4 is the unmeasured input. All COMPUTED;
  nothing built.

## 7. Caveats and limits (read before quoting any number)
1. Calibration only. Every proportion is a finite-height statistic of a specific zero list. Nothing here is evidence for
   or against Conrey–Iwaniec's counting hypothesis, which is asymptotic in T and involves a conductor; track W owns it.
2. Labels. ζ ordinates FLINT (Arb balls, not kernel, completeness as documented by FLINT). DH on-line ordinates float;
   DH completeness float (Backlund, pinned to one ARB count); DH off-line boxes ARB; DH gaps to 2000 ARB intervals given
   Q4's bands. EP5 float. Kernel-level content of this memo: §5's brackets only, parsed, not rebuilt.
3. Normalisation. Two unit-mean conventions for the fakes; neither is a spacing-law claim. EP5 has no expected law. The
   on-line-mean normaliser is a float sliding mean, so "133 gaps below 0.5" for DH ≤ 2000 is certified only in the
   full-N convention (105); the on-line-mean count is certified given that normaliser.
4. Standard errors are binomial and ignore gap correlations.
5. The RS5 model uses a constant enclosure half-width; real enclosures at tight samples vary by a factor 3. Three kernel
   samples are reproduced to 1–8%; the refusal list depends on hw at the 0.9–1.1 margin (one pair moves).
6. The catalogue of DH off-line pairs is complete only relative to a FLOAT N(T); a near-line pair with β − 1/2 < 5e-4
   or an on-line double zero would show as an unresolved deficit; none did.
7. Gaps with γ_n < 10 were dropped (6 zeros in total). Far ζ blocks are θ-unfolded (Q3's data), equivalent to the brief's
   normalisation to 3e-4 per gap for n ≥ 1000.

## Change log
- 2026-10-15 (T1/T2, lead's request after the contrarian's final pass): §6.1 added (the remainder constant as the lever,
  Arda constants confirmed from source, Gabcke's bounds verified CITED-READ via Hiary 2015 and Bober–Hiary 2016, the
  0.053/−3/4 pairing corrected); §0 items 4–6 and §5 carry "certified gap proportions are the interval [0, 1]" verbatim;
  §2.3 labels the ζ-below-GUE deficit the known finite-height repulsion effect, not a finding; §4 carries the EP5
  superposition line. Pre-edit copy `out/gaps_pre_t1.md`.
- 2026-10-15 (bb's PASS on md5 b8cb4301… with nits, folded into the same edit; same pre-edit copy): T-N1 §5 the 10898
  sample's 0.010597 is the kernel midpoint, |Z|_lo = 0.010414 gives 4.272; T-N2 §6 the modelled hw mixes a FLINT value
  with a kernel bound (kernel hw 1.84e-4), covered by the sensitivity columns; T-N4 §0 the 0.5155 is Bui–Milinovich–Ng,
  the record is Inoue's 0.50895; T-N5 §6.1 rewritten to (a)/(b)/(c) with the ledger line numbers (313–315, 337, 546–548;
  RS doc 15/19/117) and the honest statement on the constants; §3.1 census accounting (1,184 above 2000, 36 missing:
  5 + 1 + 30) with bb's independent re-certification of the 30 new pairs on wider boxes (30/30).
- 2026-10-15 (Tier-0 check, lead + bb; pre-edit copy `out/gaps_pre_tier0.md`, md5 06256a7435956c1f6a558d7f3ee91042): the
  kernel's provable constants above 10^4 (2 in t-form, 1.587 in a-form, `RS_B3Bound.lean` l. 727/782/792/800/813/822/824)
  against the seam glue 13/5 the template applies everywhere; §6.1 addendum with the per-height re-run (δ* by bin, mesh
  crossings 5.1·10^4 / 4.1·10^4 / 3.4·10^4, per-band probabilities, surviving refusals, the n = 95248 refinement table);
  two sentences corrected in §6.1 ((a): 95248 is beyond mesh refinement only under the seam constant; (c): capped AS
  EMITTED, mesh-bound above ≈ 4·10^4 with the provable constant); "near 10^5" corrected to ≈ 5·10^4 in §6 and §0.5;
  Gabcke's 0.127 is 12.5× below the a-form constant, 20.5× below the seam. Scripts `out/tier0_check.py` →
  `tier0_check.{json,txt}`; numbers also in `rsc0/T_tier0_check.md`.
- 2026-10-15 (bb's non-blocking nits on the Tier-0 delta 7979da8b; pre-edit copy `out/gaps_pre_t0nits.md`): T-T0-N1 the
  mesh-floor crossings for the two provable constants are quoted as ranges (3.7–4.1·10^4 and 2.9–3.4·10^4: smooth law vs
  log-linear interpolation of the exact-height rows, 10–15% apart; as emitted both give 5.1·10^4) in §6, §6.1(c) and the
  addendum; T-T0-N2 `tier0_check.py` relabelled the a-form constant 1.585 → 1.587 (it always computed 1.5874) and now
  reports both crossing methods; outputs regenerated.
- 2026-10-15 (lead's wording clarification; pre-edit copy `out/gaps_pre_87761.md`): in the addendum, "87761 is a pure mesh
  refusal, fixable under every constant" → "under every constant then considered (13/5, 2, 1.587)", with the RSC0 Tier-1
  constant 3/5 added for both pairs (87761: 1/64 ratio 1.9, passes without refinement; 95248: 1/64 ratio 2.25 at the
  recorded hw 1.84·10^{-4}, true-max-minus-hw 2.6, so the enclosure-width caveat is live only for the 1.587 tier and
  constant 2). Numbers from `tier0_check.json` (best |Z|_lo per mesh) with margin 0.6·t^{−3/4}.
- 2026-10-15 (Tier-1 check, bb R2; pre-edit copy `out/gaps_pre_tier1.md`, md5 b70037ee7d68ba93d00463cd4928799c): second
  addendum to §6.1 with the scatter-calibrated law at 21/25 (t < 10^4) and 3/5 (t ≥ 10^4): δ* vs mesh floor at 10^4 /
  2·10^4 / 5·10^4, the crossing at the constant's switch (1.0–1.5·10^4), per-band refusal probabilities at the H11K band
  (0.124), at 1.2·10^4 (0.035) and at 5·10^4 (0.018) with margin and mesh modes separated, no refusals among the first 10^5
  zeros. Script `out/tier1_check.py` → `tier1_check.{json,txt}`; "Tier 1" section added to `rsc0/T_tier0_check.md`.
- 2026-10-15 (bb's binding review of the Tier-1 addendum, REVIEW_T.md T1-1 to T1-7; pre-edit copy `out/gaps_pre_t1review.md`,
  md5 8bee0d56fe24690a2058963bacd6ffad): a third addendum to §6.1, the "Tier-1 review addendum", holds the corrections, the
  derivations and a replacement statement. The superseded sentences are kept verbatim, each with a dated bracketed
  pointer: in §6 (per-band ≈ 0.5, T1-3), in the Tier-0 addendum (3/5 enclosure caveat and 87761 "without refinement",
  T1-4; per-band 0.51 / 0.49, T1-3) and in the Tier-1 addendum (crossing sentence T1-2; per-band paragraph T1-1 / T1-3 /
  T1-7; "no refusal" T1-4; statement superseded). Figures changed: H11K sharp threshold 0.017 / 0.147 / 0.073 →
  0.072 / 0.349 / 0.331; "either" 0.124 / 0.035 / 0.018 → 0.119 / 0.030 / 0.014; seam-region ≈ 12% → ≈ 9–12%; mesh share
  1–2% → 0.6–1.1%. Added: per-pair 2.92 against per-band GUE 5.52 on the first 10^5 zeros, ζ-vs-GUE small-gap counts,
  per-band estimates with ζ's empirical density, hw thresholds over all 2,109 close pairs, refined-mesh hw_max for 87761
  and 95248. `out/tier1_check.py` revised (pre-review copy `out/tier1_check_pre_t1review.py`, md5 19e96696…, with its
  outputs `tier1_check_pre_t1review.{json,txt}`) and re-run. All seven findings accepted; none disputed.

## 8. Files (all under `wall7/T/out/`)
- `t_zeta_zeros.py` → `zeta_zeros_100000.npy`, `zeta_zeros_100000_rad.npy`, `t_zeta_zeros_1e5.log` (FLINT).
- `gaudin.py` → `gaudin_cdf.json`, `gaudin_cdf.txt` (GUE/GUE2/Poisson CDF, validation).
- `gap_stats.py zeta|DH|EP5|all` → `gaps_{zeta,DH,EP5}.json`, `.txt`; `gap_stats_all.stdout`.
- `dh_scan.py` (on-line scan + Backlund accounting + deficit repair) → `dh_online_zeros.npy`, `dh_offline_certified.json`,
  `dh_blocks.json`, `dh_scan.log`, `dh_scan_20000.stdout`; `dh_locate.py`, `dh_merge_unresolved.py` (second pass).
- `dh_collars.py` → `dh_collars_2000.json` (ARB collars and gap intervals to 2000).
- `ladder_brackets.py` → `ladder_brackets.json` (kernel ladders parsed: brackets, upper bounds, tightest RS5 samples).
- `rs5_refusal.py` → `rs5_refusal.json`, `rs5_refusal.txt` (refusal calibration).
- `tier0_check.py` → `tier0_check.json`, `tier0_check.txt` (per-height provable margin re-run; §6.1 addendum).
- `tier1_check.py` → `tier1_check.json`, `tier1_check.txt` (Tier-1 constants 21/25 and 3/5; §6.1 second addendum; revised
  for the third, the Tier-1 review addendum: band-weighted sharp threshold, non-double-counted "either", margin-vs-mesh
  scan, height-resolved c, calibration with ζ's empirical density, Z on the 1/64 grid for all 2,109 close pairs and hw
  thresholds; runs in ≈ 11 s with python-flint 0.9.0, numpy 2.5.4). `tier1_check_pre_t1review.{py,json,txt}`: the
  version before bb's review.
- `gaps_pre_tier1.md`, `gaps_pre_t1review.md`: pre-edit copies before the Tier-1 addendum and before its review corrections.
- `gaps_pre_tn4.md`, `gaps_pre_tier0.md`: pre-edit copies before the T-N4 fix and before the Tier-0 addendum.
- `gaps_pre_t1.md`: the memo as first delivered (md5 b8cb430176b92667c9fafbc4abf887dd), before the T1/T2 additions
  requested by the lead (§0 items 4–6, §2.3 wording, §4 T2 line, §5 wording, §6.1).
- Sources fetched for §6.1 (scratch directory, not kept): arXiv:1507.01261v4 (Hiary) and arXiv:1607.00709v1 (Bober–Hiary).
- Inputs read only: `wall2/H/` (harness and lists), `wall6/Q3/out/q3e_zeta_gaps.npz`,
  `wall6/Q4/{q4lib.py,certs/}`, `external/berzai_dh/certs/`, the Arda worktree as cited.
- Run time: ζ zeros 458 s; DH scan 681 s + 90 s second pass; collars a few minutes (not timed); the rest under a minute each.

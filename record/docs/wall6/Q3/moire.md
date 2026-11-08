# WALL-6 / Q3: moiré, the correlation fringes of zeros and primes

2026-10-15. Track Q3 of WALL-6 (lead: session e4). All AI work by one agent in one session.
- **Reviewed** by bb (AI review): `[auditor's tree]/review_wall6_Q3/REVIEW_wall6_Q3_2026-10-15.md`.
- All of bb's corrections are applied; see "Review applied (bb)" at the end. The verdict NO stands.
- One claim was WRONG and is withdrawn (§3.3). The factorisation reading of task (a) is withdrawn (§1.3).
- **This is not progress on RH.** conjecture1_proved = False.

Labels follow wall3/PLAN.md §Rules: PROVED (argued here, elementary, same-session and so unverified), COMPUTED (script
path; float unless stated), CITED-READ (read in the source, saved in `Q3/refs/`), CITED-ABS (abstract or listing only),
FROM MEMORY, CONJECTURED, SPECULATIVE. Second-hand citations name whose text was read.

## 0. Verdict: NO, plus one small OPEN item

The user's picture was "the moiré patterns of the quasicrystal", and the expectation going in was that correlation
statistics are averages and so are blind to density-zero defects (KT19's territory). That expectation survives, and it
can now be stated more sharply. It splits into three statements, each checked on the four objects in the harness
(ζ, DH, EP5, EPQ2) up to height 2000.

1. **Height statistics are β-blind (PROVED, trivial; checked).**
   - Pair correlation, nearest-neighbour spacings, the form factor, number variance and the n-level correlations
     with real test functions are all functions of the multiset of heights {γ}.
   - Every off-line pair ρ, 1 − ρ̄ has one height, whatever its β.
   - So these statistics cannot tell "a zero at β" from "a zero at 1/2". They see an off-line pair in only two ways:
     as a coincidence (a spacing of exactly 0), if both members are kept, or as a hole in the on-line sequence, if
     only on-line zeros are kept and they are unfolded with the object's true N(T).
   - Both signals are **local**, and detecting either one is the same as finding the zero. The hole, *counted*
     against N(T), is Turing's method; the size ranking of §2.1 is a heuristic, not Turing (§2.5.1). The
     coincidence presupposes that you already have ρ.
   - The hole is perfectly visible at this height (§2): DH's 5 off-line pairs below 300 are exactly its 5 largest
     on-line gaps, and to 2000 its 84 off-line pairs are exactly its 84 largest gaps.
   - But the hole size does not depend on β (Spearman ρ = −0.04, p = 0.7 for DH), and the test is verification at a
     finite height, not an argument.
2. **Averages need about √N defects (COMPUTED, with an elementary scaling argument).**
   - One defect moves a global statistic by O(1/N), while its bootstrap error is O(N^{−1/2}).
   - On ζ's 1512 unfolded zeros, synthetic defects (an adjacent pair merged into a coincident off-line pair) move
     var(s) by 3 SE at k = 10, R2 on [0, 0.5] at k = 30, and K(τ) on [0.1, 0.4] at k = 300 (§2.3).
   - The threshold scales like √N. On CUE, k* ≈ (0.6–0.85)·√N for var(s) (bb's fine-grid rerun, N = 500–8000; §2.3).
   - A finite or o(√N) set of off-line zeros is invisible to every fixed-resolution *empirical* average. To see a
     single coincidence the bin has to shrink to ε ≈ 0.02 mean spacings, and then it is a local search, not an
     average.
   - For *theorems* the scale is the error term, not √N. An asymptotic with error ε(T) cannot see fewer than about
     N·ε(T) defects. Montgomery/BGST have o(1) error, so they are blind to any o(N) set.
3. **The β-weighted (Hermitian) form factor sees one zero, but only in the off-diagonal / Hardy–Littlewood range.
   A uniform averaged bound there implies RH for the proxy F_c (PROVED, elementary), and RH implies it (Goldston;
   PROVED-elementary threshold; COMPUTED; CITED-READ:
   BGST arXiv:2306.04799 Thm 1, Goldston math/0412313).**
   - The weights the explicit formula really attaches to zeros are x^{ρ−1/2}, not x^{iγ}. In Montgomery's
     normalisation x = T^α, one off-line zero adds about T^{α(2β−1)}/N(T) to the form factor.
   - That is negligible for every α ≤ 1, Montgomery's proven ("prime diagonal") range: there T^{α(2β−1)} < T^{2β−1} ≪
     N(T). It dominates only for α > α*(β,T) = log N(T)/((2β−1) log T), which tends to 1/(2β−1) > 1.
   - This is a published theorem, not only my elementary observation. **BGST** (Baluyot–Goldston–Suriajaya–
     Turnage-Butterbaugh, arXiv:2306.04799, Thm 1, CITED-READ) prove F(α) = T^{−2α}(log T + O(1)) + α +
     O(1/√log T), uniformly for 0 ≤ α ≤ 1, **without RH**. My F_c is a simplified proxy for their (1.2).
   - Arithmetic consistency check (not a calibration):
     - For DH at T = 300 the deepest zero (β = 0.8695) gives the per-zero threshold 1.27.
     - The collective crossing criterion F_c > 2·max(F_r, 1) is first met at α = 1.20. There the five per-zero
       diagonals sum to about 1.2 (bb).
   - For β → 1/2 the threshold goes to infinity: you need prime correlations at scale x = T^{1/(2β−1)}, far beyond T.
   - So the form factor's |α| ≤ 1 side is provably blind, in the L² sense, to each individual off-line zero (BGST).
     The |α| > 1 side is where a zero would show.
   - The *averaged* bound ∫_B^{B+1} F_c ≪ 1 for all B, read in two directions:
     - RH ⇒ the bound: Goldston's Lemma 1, CITED-READ.
     - the bound ⇒ RH: PROVED (elementary, for the proxy F_c as defined here only).
     - It is not a known theorem about Montgomery's F (§3.3).
   - A pointwise O(1) bound for all α is RH plus pair-correlation-type information, not an equivalent of RH. My
     earlier "⇔ RH" was WRONG and is withdrawn.

**Overlay (3)**, ζ against its vertical translate, **is (W)**, and its fringes are literally the off-line zero set
(§4). On F1's disc around EP5's zero 0.9377 + 29.983i, the Rouché recurrence set for τ ∈ [−29.9, 1000] has 8
components (COMPUTED). F1's four Arb-certified shifts all lie inside them. Every component contains a zero of EP5 in
D + iτ (8/8), and meas E = 0.308 ≤ 2r·#zeros = 1.84, which is Lemma 1. Nothing here is new beyond KT19.

**What the fringes DO see** (all at finite height, all non-RH):
- DH looks like one GUE (robust in every view, §1.3).
- EP5's and EPQ2's on-line zeros are intermediate between GUE and GUE2 (λ_on/λ_dedup sit 35–55% of the way). This
  is consistent with the conjectured local-dominance picture, but not a test of it at this height. The "all heights"
  λ cannot tell GUE from GUE2 (§1.3, withdrawn reading).
- At this height, the large off-line fraction of the polygon fakes: 27% of EP5's heights belong to off-line pairs.
- DH defect neighbourhoods are more regular than plain deletions (§2.2). That is descriptive; the mechanism is not
  separated from regional selection.
- a crystalline lean of DH's on-line zeros (§1.4).

None of these says anything about whether a density-zero set of off-line zeros exists.

**OPEN (small; SPECULATIVE; reviewed by bb: sound in outline, known in spirit; §3.4).**
- Montgomery's explicit formula holds unconditionally with complex γ (Goldston, CITED-READ; BGST).
- Restricted to the zeros' neighbourhoods, it bounds *locally dominant* off-line zeros at density-hypothesis strength.
- This is the analogue of type-I zero detection (bb). Zeros shadowed by a higher-β neighbour, or cancelled by
  comparable ones, are not counted.
- It is an UPPER bound on N(σ,T), so by WALL-2 it cannot reach "empty". It is not a route to RH.

**Second pass (§2.5, at the lead's request; verdict still NO).**
- The hole is a counting deficit, and the COUNT version of local detection is Turing's method. A deficit allows an
  off-line pair OR an on-line multiple zero.
- The SIZE version fails asymptotically: ζ's natural gaps ≥ 2.8 approach the GUE rate of about 2e−4 per zero
  (4 against 3.94 expected at n ≈ 10⁹).
- DH is exactly a(Z_χ − Z_χ̄) on the line, with a fitted to residual 1.6e−13.
- A parity lemma holds, but as a localiser it is near-tautological. Its 20× enrichment is the DH hole again; the
  layer-only content is about 2×.
- The "phase slip" picture is not supported.
- Hole size does not shrink for near-line zeros; in EP5 and EPQ2 deep zeros leave the smaller holes.
- A layer taxonomy (sums / superposed crystals / shifted copies) is checked on G. G's apparent enrichment is the
  Landau zeros-against-primes moiré (bug caught).
- The Euler product as "no interacting layers" is the known uncalibrated core (Q1's P\*).

## 1. Task (a): zeros against themselves

### 1.1 Setup (COMPUTED: `q3lib.py`, `q3a_stats.py` → `out/q3a_stats.txt`, `fig_q3a_correlations.png`)

- **Data.** The zero lists come from wall2/H (README read; completeness by block-wise argument principle to T = 2000;
  float, Arb-certified only where track T ran).
  - ζ: 1517 zeros.
  - DH: 1861 on-line zeros and 84 off-line pairs (4 of them with σ ≤ 0.55).
  - EP5: 2923 on-line zeros and 532 off-line pairs.
  - EPQ2: 2667 on-line zeros and 439 off-line pairs.
  - DH below 300 matches the re-issued PR #740 inventory (`zoo_data/dh_zeros.json` at 793bf53a7, read only): 204
    on-line and 5 off-line, including the 5th zero 0.86953 + 240.40467i.
  - The harness's β for the 166.48 and 176.70 zeros (0.5744 and 0.7243) differs from the json's seeds (0.6 and
    0.7417). The json values are box seeds; the boxes are certified. That difference does not matter here.
- **Unfolding.**
  - x = N_smooth(γ) = (1/π) Im log G(1/2 + iγ) − γ log(n₀)/π + c, using each object's own gamma factor, conductor and
    degree. n₀ = 2 for EPQ2 (wall2/H README: a(1) = 0).
  - The constant c is fitted so that mean S(t) = 0. Fitted c: ζ 1.000, DH 0.000, EP5 1.000, EPQ2 1.001, matching the
    pole terms of each xi.
  - "all" = every height with multiplicity (an off-line pair counts twice). "on" = on-line zeros only, unfolded by
    their own fitted staircase.
- **References.** GUE uses the sine-kernel gap probability (Bornemann quadrature; checked: variance of spacings
  0.1800). GUE2 is the superposition of two independent GUE at density 1/2 each: R2 = 1 − ½ sinc²(u/2),
  K = min(2|τ|, 1), E₂(s) = E(s/2)². Poisson is also shown. **Finite-sample references** are 200 CUE and CUE2 samples
  with matched N, pushed through the identical pipeline.
- **Error bars.** Block bootstrap: 300 resamples, blocks of 100 levels.

### 1.2 What theory predicts (CITED-READ unless stated)

- **Rudnick–Sarnak** (Duke 81 (1996), `refs/rudnick_sarnak_duke1996.txt`):
  - Thm 1.1: n-level correlations of a primitive GL(m) L-function are GUE for test functions with
    Σ|ξ_j| < 2/m. The sums (1.4) "make sense even if we do not assume RH", and Thm 1.1 is stated without RH.
  - Remark 2: for L = L(π₁)L(π₂) with π₁ ≠ π₂, "the zeros of distinct primitive L-functions are uncorrelated" and
    "the natural conjecture here is that the zeros … will follow the distribution of the superposition of two GUE's".
- **Linear combinations** (Bombieri–Hejhal, Duke 80 (1995): paywalled, NOT read).
  - What is here is as stated by Lamzouri–Lee, arXiv:2010.10490 §1 (`refs/2010.10490.txt`; CITED-READ
    second-hand):
    - Bombieri–Hejhal prove that 100% of the zeros of a linear combination of primitive L-functions with a common
      FE lie on the line, under GRH, a zero-spacing hypothesis and A1–A3 + A5 (Selberg orthogonality);
    - they conjecture that the off-line count is ≍ T log T/√(log log T);
    - Hejhal's near-line asymptotic is proved by Lamzouri–Lee (Thm 1.1).
  - Mechanism, A5 (read): the log L_j behave as independent Gaussians of variance ξ_j log log T near the line.
  - **Local-dominance heuristic (CONJECTURED here; not found stated as a theorem).** Near a typical height one term of
    the combination dominates by a factor e^{O(√(log log T))}, so the zeros locally follow the dominant term's zeros.
    That predicts:
    - DH (L(χ), L(χ̄), both primitive of degree 1): **one GUE** at DH's own density;
    - EP5 and EPQ2 (ζ·L(χ₋₂₀) ± L(χ₋₄)L(χ₅), each term a product of two primitive L-functions): **GUE2**.
  - The dominance margin grows only like √(log log T) ≈ 1.4 at T = 2000, so heavy mixing is expected at this height.
- **Finite height** (Bogomolny–Bohigas–Leboeuf–Monastra, arXiv:math/0602270, abstract and eq. (19) read): ζ's spacing
  deviations at height E match CUE of effective size N_eff = log(E/2π)/√(12Λ), Λ = 1.57314. That is about 1.2 at
  E = 1000, a very small effective matrix. So deviations of ζ itself from the asymptotic GUE are expected here.
  - BBLM is a leading-order correction expansion, and N_eff ≈ 1 is outside its regime (bb). Only *qualitative*
    consistency (small-N CUE is more rigid) can be claimed.
  - For long-range rigidity (Σ² saturation, §1.4) the reference is Berry, Proc. R. Soc. A 400 (1985) 229 (FROM
    MEMORY; via bb).

### 1.3 Results (COMPUTED; z = (value − ref mean)/√(ref sd² + boot se²))

S1 = ⟨K⟩ on τ ∈ [0.1, 0.4]; S2 = ⟨R2⟩ on u ∈ [0, 0.5]; S3 = P(s < 0.5); S4 = var(s); S5 = λ, the least-squares GUE2
fraction in K on τ ∈ [0.05, 1] (0 = GUE, 1 = GUE2).

| set | N | S1 | S2 | S3 | S4 | S5 = λ | nearest model |
|---|---|---|---|---|---|---|---|
| asymptotic GUE | | 0.250 | 0.226 | 0.113 | 0.180 | 0 | |
| asymptotic GUE2 | | 0.500 | 0.533 | 0.261 | 0.424 | 1 | |
| ζ | 1512 | 0.197 ± 0.019 | 0.156 ± 0.009 | 0.078 ± 0.004 | 0.147 ± 0.002 | −0.25 ± 0.07 | GUE, more rigid (z ≈ −4.5 on S2–S4) |
| DH all | 2024 | 0.173 ± 0.014 | 0.187 ± 0.005 | 0.093 ± 0.003 | 0.160 ± 0.004 | 0.01 ± 0.09 | GUE (z vs CUE ≈ −3; vs CUE2 ≈ −20) |
| DH on | 1850 | 0.206 ± 0.016 | 0.148 ± 0.013 | 0.075 ± 0.006 | 0.205 ± 0.006 | −0.32 ± 0.06 | GUE |
| EP5 all | 3982 | 0.596 ± 0.034 | 0.595 ± 0.011 | 0.259 ± 0.004 | 0.473 ± 0.005 | 1.35 ± 0.10 | not identifiable: single GUE + 27% coincidences gives the same λ (bb) |
| EP5 on | 2923 | 0.418 ± 0.026 | 0.435 ± 0.011 | 0.214 ± 0.005 | 0.458 ± 0.013 | 0.36 ± 0.08 | between GUE and GUE2 |
| EPQ2 all | 3540 | 0.558 ± 0.032 | 0.579 ± 0.015 | 0.254 ± 0.006 | 0.439 ± 0.008 | 1.42 ± 0.11 | not identifiable (as EP5 all) |
| EPQ2 on | 2656 | 0.408 ± 0.030 | 0.455 ± 0.013 | 0.228 ± 0.006 | 0.488 ± 0.016 | 0.28 ± 0.07 | intermediate |
| **ζ_K = ζ·L(χ₋₂₀)** (GRH object) | 3982 | 0.471 ± 0.023 | 0.484 ± 0.007 | 0.240 ± 0.004 | 0.370 ± 0.005 | 1.07 ± 0.09 | GUE2 |
| **L(χ₋₄)L(χ₅)** (GRH object) | 3981 | 0.389 ± 0.025 | 0.499 ± 0.010 | 0.248 ± 0.004 | 0.395 ± 0.006 | 0.76 ± 0.09 | GUE2 |

The full table with CUE and CUE2 references is in `out/q3a_stats.txt`; the last two rows are from `q3_dedekind.py` →
`out/q3_dedekind.txt`. The L(χ) zeros were found by Hardy sign changes, and their counts were checked against the
gamma-factor count: max |S| ≤ 1.28, mean |S| ≤ 0.001, so no missed pairs.

Reading (corrected after bb's review; the first-pass reading is withdrawn):
- **What λ is.** λ is a one-parameter, unconstrained least-squares projection of K(τ) onto the segment from GUE to
  GUE2. Any Poisson-like offset (from coincident heights) or any thinning projects onto it. So λ is **not
  identifiable** against the defect fraction.
- **bb's injection control** (`[auditor's tree]/review_wall6_Q3/rerun_identifiability.out`). Q3's own defect model was
  injected at p = 27% of heights, 30 replicates:

  | base | λ "all" | λ dedup | λ "on" |
  |---|---|---|---|
  | ζ, single GUE | +1.25 ± 0.15 | −0.11 | −0.20 |
  | CUE | +1.11 ± 0.09 | +0.01 | −0.01 |
  | CUE2 | +1.58 ± 0.14 | +0.79 | +0.91 |
  | **observed EP5** | 1.35 | 0.39 | 0.36 |
  | **observed EPQ2** | 1.42 | 0.57 | 0.28 |
  | **observed DH** (p = 8%) | 0.01 | −0.24 | −0.32 |

  - The "all" view therefore carries no GUE-versus-GUE2 information.
  - In the "on" view, S2/S3 are also explained by single GUE plus holes. CUE with 27% deleted gives S2 = 0.427 and
    S3 = 0.212, against EP5-on's 0.435 and 0.214.
- **WITHDRAWN:** "EP5 and EPQ2 sit with the GUE2 product objects" and "the fringes see the factorisation".
- **What survives:**
  - **DH is one GUE**, in every view (on −0.32, dedup −0.24, matching ζ's −0.25).
  - **EP5/EPQ2's on-line zeros are intermediate.** λ_on/λ_dedup sits 35–55% of the way from the ζ baseline (−0.2)
    to the CUE2 baseline (0.9). That is about 5σ above "single GUE plus random defects", and well below ζ_K (1.07).
  - This is consistent with the conjectured local-dominance picture at a dominance margin of about 1.4, but it is
    not a test of it. Any mechanism that tracks either factored term would give GUE2-like structure.
- **Multiple testing.** 5 statistics × 9 sets × 2 references, with no correction. Individual z ≈ ±2–3 (for example
  L_ψ's λ = 0.76 ± 0.09 against 1) should not be read on their own.
- Off-line fractions at this height are not small (§2.4). Asymptotically they are conjectured to be
  ≍ (log log T)^{−1/2} → 0 (Bombieri–Hejhal conjecture, as stated by Lamzouri–Lee).
- **ζ is more rigid than CUE at matched N** (z ≈ −4.5). That is the known low-height effect, only *qualitatively*
  consistent with BBLM (whose expansion does not reach N_eff ≈ 1). This is not a finding.

### 1.4 A side observation: DH's on-line zeros lean crystalline (COMPUTED: `q3_rigidity.py` → `out/q3_rigidity.txt`)

DH's R2(u) oscillates with period about 1 (panel "DH (all) R2" in the figure). The rms of R2 − 1 on u ∈ [0.8, 3], by
height third:

| set | lower third | middle third | upper third |
|---|---|---|---|
| DH | 0.252 | 0.234 | 0.193 |
| ζ | 0.12 | 0.09 | 0.17 |
| L(χ₋₂₀) | 0.11 | 0.13 | 0.14 |
| L(χ₅) | 0.10 | 0.12 | 0.09 |
| CUE (noise level) | 0.09 | 0.14 | 0.14 |

Number variance does not separate DH from ζ much: DH's Σ² ≈ 0.25–0.31 and ζ's ≈ 0.28–0.36 for L = 1–20. Both
saturate (Berry), while CUE grows as (1/π²)(log 2πL + 1.58).

- Mechanism (SPECULATIVE): on the line DH is the real part of a rotated (c·Λ_χ). Its zeros then sit where arg Λ_χ
  crosses a fixed lattice, i.e. "Gram-like" points, which lean towards a picket fence. That lean should melt as the
  variance of arg L, ∝ log log T, grows.
- This is a quasicrystal-flavoured feature of DH's *on-line* zeros. It says nothing about the off-line ones, and it is
  not RH-relevant.

## 2. Task (b): can the fringes find the off-line zeros?

(COMPUTED: `q3b_detect.py` → `out/q3b_detect.txt`, `fig_q3b_gaps.png`; `q3_extra.py`; `q3b_scaling.py`.)

### 2.1 View V1: on-line zeros with the true N(T). A defect is a hole.

- **DH, T ≤ 300.** The 5 off-line pairs host gaps of 3.24, 3.12, 2.81, 3.05 and 2.78 mean spacings. These are ranks
  1, 2, 4, 3 and 5 of all 203 gaps. GUE tails run from 8.5e−6 to 2.2e−4. Threshold g ≥ 2: TPR 1, FPR 0.
- **DH, T ≤ 2000.** The 84 largest gaps are exactly the 84 hosts (threshold 2.0: TPR 1.000, FPR 0.0017). The four
  near-line zeros, with β − 1/2 = 0.016 to 0.045, host gaps of 2.4 to 3.0.
- **Now ARB-certified by Q4** (`wall6/Q4/turing_moire.md` §B.3, `certs/`). For DH, T ≤ 2000, each of the 84
  off-line pairs is certified as the ONLY zero content of its hole, with certified on-line zeros on both sides. The
  hosts are ranks 1–84 of 1860; ranks 85–89, the largest non-host gaps (2.023 down), are certified empty. Below 300
  the hosts are ranks 1–5 of 203 and rank 6 (1.929) is certified empty.
- **What remains float is only the RANKING.** The unfolded gap sizes come from float zeros and the float smooth count,
  so the order "hosts = the 84 largest" is COMPUTED. The zero content of every hole is ARB.
- **EP5, T ≤ 2000** (478 distinct host gaps): threshold 2.5 gives TPR 0.58, FPR 0.018; precision at k = #hosts is
  342/478. EP5's on-line sequence is GUE2-like, so it has fat-tailed natural gaps. EPQ2 is similar (278/369).
- **β-blindness of the hole** (`q3_extra.py`):
  - DH: hole size against β − 1/2 has Spearman −0.04 (p = 0.70).
  - EP5/EPQ2: the correlation is negative (−0.55 and −0.76). Deep zeros leave *smaller* holes (median 2.5 for
    β > 0.55, 2.9–3.2 for β ≤ 0.55). The deep EP5 zeros are not "pairs that just left the line".
  - In no case does the hole grow with β, so the hole measures the count, not the displacement.
- **What this is.** The hole is N(T) minus the on-line count. *Counted*, that is Turing's method / the argument
  principle, done locally; *ranked by size* as above, it is only a heuristic (§2.5.1). A deficit also allows an on-line
  multiple zero.
  It needs the FE (for N(T)) and a computed zero list. Run on ζ it is RH verification to a height (no holes to 2000
  here; to about 3·10¹² by Platt–Trudgian, FROM MEMORY), not an argument. **Number variance** in this view grows
  linearly (DH on, full-N: Σ²(20) = 2.2 against about 0.3 for ζ): a global trace whose slope is the defect density,
  so it vanishes for density-zero defects.

### 2.2 View V2: all heights. A defect is a coincidence. Is there anything else?

The coincidence is a perfect local signal: GUE gives P(s < ε) ≈ (π²/9)ε³. But it presupposes the zero. The real
question is whether the *neighbourhood* of a defect differs from a plain deletion.

- **Null model.** In each object's own on-line list, at height-matched positions (±150 levels, ≥ 14 levels from any
  defect for DH, ≥ 5 for EP5/EPQ2), delete two consecutive on-line zeros.
- **Comparison.** For real defects and for the deletion controls, compare the hole size and the 10 spacings on each
  side (with every host gap excluded).
  - DH (84 defects, 383 controls): hole 2.81 against 3.02; neighbour variance 0.083 against 0.137; neighbour mean
    1.014 against 0.999.
  - **p-values corrected after bb.** My pooled Mann–Whitney (hole p = 1e−5, variance p = 2e−25, mean p = 4e−6)
    treated the controls as independent. They are not: there are about 4× reused positions (1302 draws, 310
    distinct), overlapping windows, and clustered defects.
  - bb's **paired** rerun (per-defect difference against its own mean control, Wilcoxon signed-rank over 76 defects;
    `[auditor's tree]/review_wall6_Q3/rerun_screening_paired.out`) gives hole median −0.175 with **p = 1e−4**, and
    neighbour variance median −0.053 with **p = 1e−13**.
  - The EP5/EPQ2 p-values below are pooled in the same way and should be read as inflated.
  - EP5: hole 2.67 against 3.05 (p = 5e−19); neighbour variance 0.294 against 0.314 (p = 2e−4).
  - EPQ2: hole 2.90 against 3.07 (p = 2e−5); neighbour variance 0.284 against 0.303 (p = 6e−6).
- **Reading (descriptive only).** Around a real defect the hole is smaller and the neighbours are more regular than
  around a plain deletion.
  - I no longer claim a mechanism. "Relaxation into the hole" is NOT separated from regional selection: defect
    windows lie in defect-dense stretches, while controls lie in defect-free ones by construction. Defects may
    simply occur where on-line zeros are more regular, which §1.4's crystalline lean would predict.
  - The null is the same as V3's injection model in the on-only view, so V3's synthetic defects are also slightly
    mis-calibrated against real ones (minor; bb).
- **Bug hunt.**
  - An earlier version showed the same "rigidity" against unmatched windows. That turned out to be a height
    confound (DH's defects are rarer at low height). A second version was confounded by defect clustering (other
    hosts in the window). Both were fixed before the numbers above were taken; the deletion null is the fair
    comparison.
  - The signal survives, but it is local, about 10 levels around each defect. Its global footprint is
    (#defects × 20)/N, the same density-zero scaling as everything else.

### 2.3 View V3: global averages, and the sensitivity at this height

Inject k synthetic defects into ζ's 1512 unfolded zeros (an adjacent pair is merged to a coincident pair at its
midpoint, the generic way a pair leaves the line), with 20 injections per k. The mean shift is measured in bootstrap
SEs.

| statistic | heights view: k* (3 SE) | on-only view: k* |
|---|---|---|
| S1 ⟨K⟩ on [0.1, 0.4] | 300 | 100 |
| S2 ⟨R2⟩ on [0, 0.5] | 30 | 300 |
| S3 P(s < 0.5) | 30 | 100 |
| S4 var(s) | 10 | 10 |
| S5 λ | 100 | > 300 |

- **Finest bin.** In the GUE background for N = 1512, a single coincidence is a > 3σ excess only for ε ≤ 0.02, where
  the background is 0.013. That bin is a local search.
- **Scaling (CUE stand-in, `q3b_scaling.py` → `out/q3b_scaling.txt`; null spread = SD over 60 CUE sequences).**

  | N | 250 | 500 | 1000 | 2000 | 4000 |
  |---|---|---|---|---|---|
  | k* for var(s) | 12 | 18 | 27 | 40 | 40 |
  | k* for P(s < 0.5) | 18 | 40 | 60 | 90 | 90 |
  | √N | 15.8 | 22.4 | 31.6 | 44.7 | 63.2 |

  - My coarse-grid run suggested k* ≈ 0.9√N. **Corrected after bb.** bb's fine-grid rerun
    (`rerun_on_s2s3_scaling.out` §B) gives the following, with a log-log slope of about 0.58: √N scaling holds, with
    a constant of about 0.6–0.85.

    | N | 500 | 1000 | 2000 | 4000 | 8000 |
    |---|---|---|---|---|---|
    | k* | 15 | 19 | 27 | 50 | 75 |
    | k*/√N | 0.67 | 0.60 | 0.60 | 0.79 | 0.84 |

  - My explanation of the flat N = 4000 point (coarse grid) was wrong. A coarse grid would push k* *up*, so staying
    at 40 means 3 SE was reached early: noise.
  - ζ's own k* = 10 at N = 1512 is smaller because ζ's zeros are more rigid than CUE, so its bootstrap SE is smaller.
  - The argument (PROVED, elementary): one defect changes a mean over N levels by O(1/N), and the sampling SE is
    ≍ N^{−1/2}, so k* ≍ √N.
- **Consequence.** Empirical averages see a defect set only if it is ≳ √N ≍ √(T log T). ζ's hypothetical off-line set,
  if not empty, could be finite.
- **For proofs the scale is the error term (bb).** An asymptotic with error ε(T) cannot see fewer than about N·ε(T)
  defects. Montgomery/BGST have o(1) error, so they are blind to any o(N) defect set, a stronger blindness than
  o(√N).

### 2.4 How big the fakes' defects are here (`q3_extra.py`)

Fraction of heights in off-line pairs, by window of 250:
- DH: 0.058 rising to 0.117.
- EP5: 0.25–0.28.
- EPQ2: 0.22–0.29.

For comparison, 1/√(log log T) is 0.70–0.77. At this height the polygon fakes' defects are anything but density
zero, which is why they show in every average in §1. Conjecturally, the fraction tends to 0.

## 2.5 Deepening (b), at the lead's request: holes, Turing, dislocations, layers

(2026-10-15, second pass. COMPUTED unless labelled. Scripts: `q3e_zeta_gaps.py`, `q3f_bilayer.py`, `q3f_parity.py`,
`q3g_holes.py`, `q3g_landau.py`. Figure: `fig_q3e_bilayer.png`.)

### 2.5.1 The hole is a counting deficit, and the COUNT version of local detection is numerical RH verification

**Statement (PROVED, elementary).**
- Let N(T) be the smooth plus S(T) count from the argument principle, and N₀(T) the number of on-line sign changes of
  the real Hardy function. Then N(T) − N₀(T) = 2·#{off-line pairs with γ ≤ T, with multiplicity} +
  Σ_on-line (m − (m mod 2)). A double on-line zero also costs 2, and so does a triple (bb).
- **Exact in one direction only.**
  - A zero deficit on (0, T] holds iff every zero up to T is on the line AND simple. That is exactly what
    Turing/Platt verification certifies: RH ∧ simplicity up to T.
  - A nonzero deficit allows an off-line pair OR an on-line multiple zero (or, in practice, an unresolved close pair
    of sign changes). So a hole does not certify an off-line zero without a second step, such as a box/Rouché
    certificate (Q4, F1).
  - Placing the deficit at a particular gap needs certified counts at intermediate heights (good Gram blocks).
- Unfold the on-line zeros with N(T). Each off-line pair then makes the on-line staircase fall 2 units behind the
  smooth count near γ0. That is the hole: about 2 missing mean spacings plus the natural gap, measured at
  2.81 ± 0.08 for DH.
- Checking N₀(T) = N(T) height by height is exactly Gram/Turing zero verification: count sign changes, and bound S
  by Turing's ∫S argument (Turing, Lehmer, Odlyzko, Platt; FROM MEMORY).
- So **the COUNT version of local moiré detection at finite height is the principle behind numerical RH
  verification.** It certifies RH ∧ simplicity up to the height computed and no further.
- **The §2.1 size ranking ("hosts = the largest gaps") is NOT Turing.** It is a size heuristic, killed asymptotically
  below.
- Q4 (`turing_moire.md`) has now run exactly this pipeline as the instrument. It certified DH's 84 holes to T = 2000,
  and certified deficit 0 in ζ's largest gaps below 2000. Only the ranking of the gaps is float (§2.1).

**Why the SIZE of a hole cannot certify anything asymptotically (COMPUTED, `out/q3e_zeta_gaps.txt`).** Natural gaps of
any fixed size keep occurring:
- The GUE tail is P(s > g) = 1.8e−2, 1.3e−3, 2.0e−4, 4.9e−5, 1.0e−6 at g = 2, 2.5, 2.8, 3, 3.5. Asymptotically
  log P ≈ −π²g²/8 (Dyson / des Cloizeaux–Mehta; FROM MEMORY).
- So one natural gap ≥ 2.8 (the typical DH hole) is expected among about 5·10³ GUE levels, and one ≥ 3.5 among about
  10⁶.
- ζ's own zeros, in blocks of 20000 consecutive zeros. Source: python-flint 0.9.0 `acb.zeta_zeros`, i.e. FLINT
  `acb_dirichlet_zeta_zeros` (Platt's method). Label: **COMPUTED (FLINT/Arb balls; rigour and completeness as
  documented by FLINT; not independently certified)**. Radii are about 6e−8 at n = 10⁹, irrelevant at gap scale.
  The routine returns zeros of Z(t), so being on the line is presupposed.

  | block start n0 | height t | max gap | # gaps ≥ 2.5 | # gaps ≥ 2.8 | # gaps ≥ 3.0 | var(s) |
  |---|---|---|---|---|---|---|
  | 1 | 14 | 2.677 | 6 | 0 | 0 | 0.157 |
  | 10⁴ | 9.9e3 | 2.677 | 10 | 0 | 0 | 0.160 |
  | 10⁵ | 7.5e4 | 2.831 | 12 | 1 | 0 | 0.163 |
  | 10⁶ | 6.0e5 | 2.881 | 17 | 3 | 0 | 0.167 |
  | 10⁷ | 5.0e6 | 3.052 | 12 | 1 | 1 | 0.169 |
  | 10⁸ | 4.3e7 | 2.860 | 17 | 2 | 0 | 0.171 |
  | 10⁹ | 3.7e8 | 2.949 | 24 | 4 | 0 | 0.173 |
  | GUE expectation per 20000 | | | 25.8 | 3.94 | 0.99 | 0.180 |

  The first three blocks overlap: the n0 = 1, 10³ and 10⁴ blocks share the 2.677 gap.
- **Reading.**
  - At low height ζ is more rigid than GUE: no gaps ≥ 2.8 below n ≈ 10⁵, which is why DH's holes look perfect at
    T ≤ 2000.
  - By n = 10⁹ ζ's tail is *approaching* the GUE value: 4 gaps ≥ 2.8 per 20000 against 3.94 expected (Poisson
    sd ≈ 2).
    - The ≥ 2.5 column (6 → 24 against 25.8) and var(s) (0.157 → 0.173 against 0.180) show approach, not arrival.
    - BBLM's N_eff is about 4 at t = 3.7·10⁸.
    - The first three blocks overlap and are not independent.
  - **The false-positive floor** is N(T)·P_GUE(s ≥ g). For one hole of size about 2.8 among N(T) zeros, that is about
    2·10⁻⁴·N(T) natural gaps of the same size: 1 at N ≈ 5·10³, 2·10⁵ at N = 10⁹.
  - To keep it below 1 the threshold must grow like g(N) ≈ √(8 log N)/π, while a hole stays about 3. A size test
    therefore loses all precision once N ≳ 10⁴ to 10⁵.
- **What still works is the COUNT, not the size.** Turing's method is exact at every finite T, but it is a finite
  computation at each T. "No hole at any T" is RH. So local detection is real and is Turing's method; asymptotic
  certification is RH.

### 2.5.2 DH as a bilayer: interlacing, a parity lemma, and why "phase slip" is the wrong picture

**The layer decomposition (COMPUTED, `q3f_bilayer.py`).**
- Take χ mod 5 odd with χ(2) = i.
  - On the line, Λ_χ(1/2+it) = W·Z_χ(t) with a constant phase W. The phase spread is 2e−12, so the FE makes Z_χ real.
  - Λ_χ̄ works the same way, with Z_χ̄(t) = ±Z_χ(−t).
- Then **Λ_DH(1/2+it)/|γ-factor| = a(Z_χ(t) − Z_χ̄(t))**, with a = 0.519783826016. The two coefficients are equal and
  opposite (fitted b = −a); max relative residual 1.6e−13.
- So DH on the line is a difference of two real Hardy functions: layer A (L(χ)'s zeros at +t) and layer B (L(χ)'s
  zeros at −t).
- Both layers are complete to 2000 (2028 and 2029 zeros; N_count − N_smooth has mean −0.09 / +0.09 and range ±1.3).
  The DH smooth count is 2028.5.

**"Beat / phase slip" is not supported.**
- Because each layer is a REAL function on the line, there is no continuous relative phase between the layers to
  slip. The FE fixes each layer's phase.
- The natural surrogate is Φ = arg(aZ_χ + i·bZ_χ̄). It has no steady beat: net winding −38π over [0.5, 300], against
  214 DH zeros there.
- Φ has 46 backward runs (drop > π/4) on [0.5, 300] against 5 off-line pairs. Each off-line pair has a backward run
  within 1, but so does much of the axis (bottom panel of `fig_q3e_bilayer.png`). Negative.

**The right bilayer statement: a parity lemma (PROVED, intermediate value theorem; checked).**
- **Lemma.** On an interval between consecutive zeros of one layer, #DH sign changes ≡ #sign changes of the other
  layer (mod 2), because DH(a_i) = −a·Z_χ̄(a_i) at a zero a_i of Z_χ.
  - This counts sign changes (odd-multiplicity zeros), not zeros with multiplicity. It assumes no zero of the other
    layer at a_i (bb).
- **Check.** It holds on all 2027 A-intervals and all 2028 B-intervals: 0 violations, which also validates the zero
  lists.
- **Consequence.** A DH hole can only sit where the combs fail to interlace in the parity sense. That means an
  A-interval with an even number of B zeros and no DH zero, and the same with A and B swapped. In
  Hermite–Kakeya–Obreschkoff terms (FROM MEMORY: af + bg is real-rooted for all a, b iff the zeros of f and g
  interlace), off-line zeros of a two-layer sum live at interlacing failures.
- **Data** (`out/q3f_parity.txt`):
  - 71/84 off-line pairs sit in an even-and-empty A-interval; 73/84 in an even-and-empty B-interval; 64/84 in both.
  - The jointly allowed set is 3.9% of the height axis: about 20× enrichment.
  - But only 71 of 531 even-and-empty A-intervals host a pair (precision 0.13). The other 460 are compensated by
    intervals with 2 DH zeros elsewhere.
  - The same-layer adjacency fraction is 0.237, against 0.238 ± 0.006 for two independent CUE layers. The layers
    interlace no better than independent GUE.
- **Correction after bb: the localiser is near-tautological.**
  - "Even and empty" reduces to "empty". By the lemma, an A-interval with no DH sign change automatically has an even
    number of B zeros. The data confirm it: 71/84 even = 71/84 empty, and 531 even-and-empty = 531 empty.
  - So the 20× enrichment and 0.13 precision belong to "an interval containing no DH zero". That is the DH hole
    again, at the resolution of the layer spacing, and must NOT be credited to the bilayer structure.
  - **The layer-only content** (A and B zeros without DH's) is "#B even in the host A-interval": 71/84 = 0.85
    against a base rate of 886/2027 = 0.44. That is about **2× enrichment: weak**.
- **Reading.** The parity lemma is correct and nearly trivial. As a localiser it adds essentially nothing beyond the
  hole. The plain hole test against N(T) remains the working tool (precision 1.00, against 0.11 ± 0.03 for uniformly
  random heights).
- So DH's off-line zeros are "dislocations" only in a weak sense: interlacing defects of two layers that do not
  interlace anyway (same-layer adjacency equals the independent-CUE value). They are found by counting, not by phase
  or parity.
- **Contrast with ζ.** ζ is a single real layer, Z(t). An off-line pair would be a missing pair of sign changes of one
  function: a Lehmer-type near-miss that went over the edge. (Lehmer pairs and Λ_dBN ≥ 0 say ζ sits at that edge;
  FROM MEMORY / project memory, Newman Λ ≥ 0.) There is no second layer, hence no interlacing structure to fail.
- **Literature.**
  - E. P. Balanzario and J. Sánchez-Ortiz, "Zeros of the Davenport–Heilbronn counterexample", Math. Comp. 76 (2007),
    no. 260, 2045–2049, DOI 10.1090/S0025-5718-07-01999-0: **CITED-ABS**. The AMS PDF returns 403 to me and to bb,
    so it was NOT read. The listing abstract says they compute DH's off-line zeros by deforming a Dirichlet series
    with known zeros into DH.
  - Earlier: R. Spira, "Some zeros of the Titchmarsh counterexample", Math. Comp. 63 (1994) 747–748 (FROM MEMORY,
    via bb; not fetched).
  - Bombieri–Hejhal: paywalled, read only via Lamzouri–Lee (§1.2).
  - Neither was read for a bilayer or interlacing statement.

### 2.5.3 A layer taxonomy for the fakes

| class | objects | how the off-line zeros arise | what the on-line fringes show | checked |
|---|---|---|---|---|
| (a) interacting layers (sums) | DH (2 layers), EP5 and EPQ2 (2 products, 4 layers) | interlacing failures of layers added together; the off-line count tracks the local balance of layers (Bombieri–Hejhal / Lamzouri–Lee) | localised holes; regular defect neighbourhoods (descriptive, §2.2) | yes (§2.1–2.2, 2.5.2) |
| (b) superposed crystal layer (products with a periodic factor) | G = ζ·Z_fake(3^{−s}); ZP, ZP5, H (ζ times a polynomial in q^{−s}) | a separate periodic lattice of zeros (rows 3^s = α, Re 0.8748 and 0.1252), independent of the ζ layer | no holes: the ζ layer IS ζ, and under the full N_G it shows a uniform density offset (mean gap 1.916), not local holes | G yes (below); ZP, ZP5, H by the same structure (PROVED: their on-line zeros are ζ's) |
| (c) shifted copies | TW, SYM (ζ plus isolated ρ0 / poles); SH (two translates of L(χ₋₄)'s spectrum) | added or removed points, no FE count to compare against (TW, SYM); or the whole spectrum is shifted (SH) | TW / SYM: no N(T), so a hole is undefined; the height multiset is ζ's ∪ {γ0}, one extra point, invisible (KT48 at its purest). SH: no on-line layer at all | by structure (PROVED); not computed |

**G check (COMPUTED, `q3g_holes.py`, `q3g_landau.py`).**
- 1517 ζ zeros and 1398 row zeros to 2000. The fitted N_G slope is 0.69937, against the expected 4·log 3/2π = 0.69940.
- The host gaps of the off-line rows look enriched against uniformly random heights: median 2.127 against
  2.054 ± 0.027.
- **Bug hunt.** That enrichment is not interaction. It is overlay (2), ζ's zeros feeling the prime lattice. Landau's
  formula Σ_{γ≤T} 3^{iγ} = −(T/2π)·log 3/√3 (FROM MEMORY) is confirmed: −201.69 + 0.93i against −201.90 predicted.
- ζ's mean unfolded gap swings from 1.40 at phase t·log 3 ≈ 0 to 0.85 at phase π. G's rows sit at fixed phases 1.30
  and 4.98.
- Against a **phase-matched** null, the host-gap median is 1.110 against 1.110 ± 0.019: no residual signal.
- **Loose end (bb).** The precision@k metric (0.585 against 0.431 ± 0.016) is untested. I attribute it to the rows'
  regular spacing, but a regular-spacing, phase-matched null was not run. This is minor and does not affect the
  conclusion.
- So in class (b) the fringes show only the classical zeros-against-primes moiré (Landau / Gonek). They show no hole.

### 2.5.4 Hole size against β − 1/2 (`q3g_holes.py`; OLS, 2000 bootstrap resamples, singly-hosted pairs)

| object | n | intercept | slope in (β − 1/2) | Spearman | median hole: near-line (β − 1/2 < 0.05) / deepest bin |
|---|---|---|---|---|---|
| DH | 84 | 2.815 ± 0.077 | −0.12 ± 0.32 | −0.04 (p = 0.70) | 2.68 (n = 4) / 2.85 (n = 14, [0.3, 0.6)) |
| EP5 | 426 | 3.259 ± 0.059 | −3.54 ± 0.25 | −0.55 (p = 4e−35) | 2.94 (n = 29) / 1.84 (n = 116, [0.3, 0.6)) |
| EPQ2 | 310 | 3.199 ± 0.042 | −1.20 ± 0.06 | −0.76 (p = 2e−60) | 3.22 (n = 42) / 1.73 (n = 105, [0.6, 2)) |

- **Near-line zeros do NOT leave smaller holes.**
  - In DH hole size does not depend on β.
  - In EP5 and EPQ2 the dependence is the other way round: near-line pairs leave full holes of about 3, while deep
    zeros (β − 1/2 ≳ 0.3, out to σ > 1 in EPQ2) leave smaller ones of about 1.8.
- **Reading (SPECULATIVE).** A near-line pair is a fresh, local collision, which leaves a sharp hole. A deep zero is
  born from the Euler-product imbalance of the two summands, far from the line, and its 2-unit count deficit is spread
  over the neighbourhood, so the dislocation core is wide.
- Either way, the hole measures the COUNT, not the displacement.
- **Robustness (bb rerun, `rerun_hole_beta.out`).**
  - A height-block bootstrap gives se 0.24 / 0.32 / 0.08.
  - Crowding and height controls leave the β coefficient unchanged (EP5 −3.56, EPQ2 −1.19). Within crowding strata
    Spearman is −0.52 / −0.52 (EP5) and −0.67 / −0.77 (EPQ2), all p < 1e−13.
- **Caveats.**
  - Only singly-hosted pairs are used. That is a possibly β-dependent selection.
  - For deep zeros the off-line height γ0 need not be where the sign changes go missing, so "host gap" may
    misattribute the deficit. That is an alternative to the wide-core reading.

### 2.5.5 Where this lands relative to (W) and KT19

- **Local detection by COUNT is real, and it is Turing's method.** It works at every finite height by counting
  against the FE's N(T); for DH to T = 2000 Q4 certifies all 84 holes. A deficit means an off-line pair or a
  multiple zero.
- **The size version dies asymptotically.** The false-positive floor is about 2·10⁻⁴·N(T) natural gaps ≥ 2.8, and ζ's
  tail is approaching GUE by n ≈ 10⁹.
- **The count version is a finite certificate at each T.** "No hole at any T" is RH.
- **The Euler product's role in this picture.** An Euler product means a single, non-interacting layer, so ζ has no
  class-(a) mechanism. But classes (b) and (c) show that an Euler product does not exclude off-line zeros:
  - G is an Euler product over ℚ, has a Γ-FE and positive integer weights, and has off-line zeros through a
    superposed crystal layer;
  - TW gets them through shifted copies.
- **So "no interacting layers" is the known uncalibrated core again.** It is WALL-3 gate0's integer coefficients /
  Γ-FE / Euler product, Q1's P\*: G refutes it only after dropping single pole + Ramanujan (+ ϑ < 1/2). It is not a
  new ingredient.
- **For a hypothetical ζ defect,** the moiré offers the hole: a Lehmer-type missing pair of sign changes. Ruling it
  out at all heights is the empty step. Via F1's Lemma 1 it is the same as (W)'s conditional count, and KT19 applies
  unchanged.
- **Verdict for item (b) after the deepening: still NO.**
  - It adds the parity lemma for two-layer sums: correct and nearly trivial. As a localiser it is near-tautological;
    the layer-only content is about 2× (corrected after bb).
  - It adds one bug caught: G's apparent enrichment is the Landau / Gonek zeros-against-primes moiré.

## 3. Task (c): the |u| < 1 / |u| > 1 split and the fakes' "prime side"

(COMPUTED: `q3c_formfactor.py` → `out/q3c_formfactor.txt`, `fig_q3c_formfactor.png`.)

### 3.1 ζ (CITED-READ: Goldston arXiv:math/0412313 §§3–4, Thm 1 and Prop 1)

- Montgomery's theorem (on RH): F(α) = α + o(1) + (1 + o(1))T^{−2α} log T for 0 ≤ α ≤ 1.
- The |α| < 1 side is the **prime diagonal**: the Montgomery–Vaughan mean value of Σ Λ(n)a_n(x)n^{−it} gives
  Σ Λ(n)²/n ~ ½ log²x (Goldston (4.7)).
- The |α| > 1 side is the **off-diagonal**: Λ(n)Λ(n + h), i.e. Hardy–Littlewood. Goldston §8 relates it to prime
  pair conjectures (not re-derived here). Bogomolny–Keating's derivation of the full GUE form factor from HL is FROM
  MEMORY and was not read.
- Goldston, p. 7, on Prop 1 (CITED-READ): "Proposition 1 holds unconditionally" with γ complex, but "the size of the
  terms in our sums over zeros become important and the RH is often needed".

### 3.2 The fakes: what replaces the primes

The fakes have −F'/F = Σ Λ_F(n)n^{−s} with Λ_F = (a·log) ⋆ a⁻¹. For n ≤ 10⁵:

| | ζ | DH | EP5 |
|---|---|---|---|
| share of D(x) = Σ|Λ_F|²/n on prime powers (x = 10⁵) | 1.000 | 0.115 | 0.014 |
| D(10⁵) (½ log²x = 66.3) | 64.7 | 310.6 | 4998 |
| growth exponent of max |Λ_F| per dyadic block | ≈ 0 (log n) | 0.59 | 0.77 |

- So for the fakes **there is no prime diagonal.**
  - The "von Mangoldt" coefficients live mostly off the prime powers.
  - They grow like a power, and the diagonal sum grows like a power rather than ½ log²x.
  - The power growth is the prime-side image of the off-line zeros themselves. Λ_F's partial sums are −Σ_ρ x^ρ/ρ + …
    (the explicit formula; PROVED-standard), with |x^ρ| = x^β.
- EPQ2 is omitted: a(1) = 0, so −F'/F is not an integer Dirichlet series.
- There is therefore no convergent explicit-formula prediction of the fakes' form factor from a prime side. The only
  prediction available is the local-dominance one of §1.2 (DH → GUE, EP5 → GUE2).
  - DH matches it.
  - EP5/EPQ2 are intermediate on the identifiable views: consistent with it, but not a test of it (§1.3, after
    bb).

### 3.3 The β-weighted form factor: the one fringe that sees a single zero

Define the Hermitian, β-weighted form factor and its height-only version:
- F_c(α;T) = N(T)⁻¹ Σ_{ρ,ρ'} a_ρ ā_{ρ'} w(γ − γ'), with a_ρ = T^{α(ρ−1/2)} and w = 4/(4 + u²);
- F_r: the same with β set to 1/2.

Under RH, F_c = F_r = Montgomery's F, up to the normalisation log(T/2πe)/log T.

**The literature object (CITED-READ, `refs/bgst_2306.04799.txt`).** BGST, arXiv:2306.04799 (2023), (1.2)–(1.3) and
Thm 1:
- They define F(x,T) = Σ_{0<γ,γ'≤T} x^{ρ−ρ'} w(ρ − ρ') with w(u) = 4/(4 − u²), which agrees with Montgomery's sum
  under RH (as printed in the arXiv text).
- Theorem 1: F(α) is real, even and nonnegative, and F(α) = T^{−2α}(log T + O(1)) + α + O(1/√log T), uniformly for
  0 ≤ α ≤ 1, **unconditionally**.
- Their remark: the method "neither requires nor provides any information" on whether zeros are on the line.
- My F_c uses w(γ − γ') in place of their β-dependent kernel, which changes the diagonal by an O(1) factor (bb). It is
  a simplified **proxy** for BGST's F, not the same object. The α-threshold is unaffected.

Results:

| object, T | per-zero α* (deepest zero) | first α with F_c > 2·max(F_r, 1) (collective) | F_c / F_r at α = 2 |
|---|---|---|---|
| ζ, 2000 | — | never (F_c ≡ F_r) | 1 |
| DH, 300 (β_max 0.8695) | 1.27 | 1.20 | 28 / 1.05 |
| DH, 2000 | 1.36 | 1.00 (many zeros collectively) | 246 / 1.05 |
| EP5, 300 | 1.16 | 0.75 | 411 / 1.29 |
| EP5, 1000 | 1.15 | 0.65 | 2400 / 1.27 |

- **Threshold (PROVED, elementary).** A single zero contributes about T^{α(2β−1)}/N(T) (the diagonal term w(0) = 1;
  the partner 1 − ρ̄ is negligible). Against N(T) ≍ T log T it dominates iff α > α*(β,T) = log N(T)/((2β−1) log T),
  and α* tends to 1/(2β−1) > 1.
- **The DH row is an arithmetic consistency check, not a calibration (bb).**
  - 1.27 is the per-zero finite-T threshold for the deepest zero (β = 0.86953 at 240.40); its asymptotic value is
    1/(2β−1) = 1.353.
  - 1.20 is a collective crossing on a 0.05 grid. There the five per-zero diagonals are 0.74, 0.32, 0.10, 0.04 and
    0.01, summing to 1.20 (bb, `rerun_lambda.out` §4).
  - The early crossings (DH at T = 2000: 1.00; EP5: 0.65–0.75) show that a positive-density off-line set is visible
    collectively below α = 1. That is the density / √N point again.
- **The location of the wall in the form factor.**
  - Every α ≤ 1 is blind, in the L² / form-factor sense, to each individual off-line zero. This is BGST Thm 1,
    unconditional with error O(1/√log T), so no off-line configuration moves F there by more than that.
  - Seeing one needs α > 1/(2β−1): prime correlations at scale T^{1/(2β−1)}, the HL range, where nothing is proved.
  - **Withdrawn (WRONG, bb):** my statement that "F_c(α) = O(1) for all α" is RH-equivalent via a ψ mean square.
  - **Correct statement: two directions of different status.**
    - **⇒ (RH ⇒ ∫_B^{B+1} F ≤ 3 for all B):** Goldston's Lemma 1 / (6.12). CITED-READ, `refs/math_0412313.txt`.
      Under RH, F_c = F.
    - **⇐ (a uniform bound ∫_B^{B+1} F_c ≪ 1 for all B ⇒ no off-line zero):** PROVED (elementary, **for F_c as
      defined here only**). An off-line zero makes the β-weighted proxy F_c grow like T^{α(2β−1)} in α.
    - This is NOT a literature equivalence for Montgomery's F, whose normalisation presupposes the critical-line
      form. No reader should take the ⇔ as a known theorem about Montgomery's F.
  - Pointwise F = O(1) for α > 1 is part of the pair-correlation conjecture, so it is RH plus PCC-type information.
  - The ψ link was also imprecise. F for all α corresponds to the Goldston–Montgomery short-interval variance, not
    the long-interval mean square.
  - The category-(ii) conclusion (no new handle) survives.
- **Pointwise uses are different (bb).** The same explicit formula with x ≤ T, used pointwise (zero detection, large
  values), DOES see individual zeros at α ≤ 1. It is a bump x^{β−1/2} against an O(log T) background. §3.4 is such
  an argument. Those arguments are killed by WALL-2 (upper bounds only), not by the α-threshold.
- **The holomorphic sums are a different thing.** Rudnick–Sarnak's sums use f(L(γ_i − γ_j)/2π) with complex γ. They
  are unconditional and have no positivity, so they can be true whether or not RH holds. That makes them the
  "blind" class.

### 3.4 OPEN, SPECULATIVE (reviewed by bb: sound in outline, GAP in "isolated", known in spirit): a density remark

- **The argument.**
  - Goldston's Prop 1 is unconditional with complex γ.
  - Its prime side is a Dirichlet polynomial of length about x with coefficients Λ(n)·min((n/x)^{1/2}, (x/n)^{3/2}).
  - An off-line zero is a bump of height x^{β−1/2} on the zero side. On-line zeros contribute at most O(log T)
    pointwise, since Σ_γ 1/(1 + (t−γ)²) ≪ log t.
  - The MV large-values bound, R ≪ (T + x)G/V² (FROM MEMORY), then gives #{locally dominant off-line zeros with
    β ≥ σ} ≪ T^{2−2σ} log^{O(1)} T at x ≈ T. Equivalently: take α = 1 in BGST's L(x,T) ≍ T log T, and restrict the
    integral to |t − γ0| ≤ c (bb).
  - **Analogue (bb).** This is the type-I (Dirichlet-polynomial) zero count R ≪ (T + Y)Y^{1−2σ} at Y = T in classical
    zero detection (Ingham/Montgomery; Iwaniec–Kowalski ch. 10; FROM MEMORY via bb), which also has
    density-hypothesis strength with the other zeros blocking the full DH. Known in spirit; not found stated in this
    form.
- **What "isolated" must mean (corrected after bb): LOCALLY DOMINANT.**
  - *Background.* The on-line background is O(log T) pointwise, so the zero needs T^{β0−1/2} ≫ log T, i.e.
    β0 − 1/2 ≫ log log T/log T.
  - *Shadowing (missing from my first version).* A zero with δ' = β' − 1/2 > δ0 at distance d contributes about
    T^{δ'}/d². It swamps ρ0 out to d ≈ T^{(δ'−δ0)/2}, a polynomially large neighbourhood. Shadowed zeros are not
    counted.
  - *Cancellation among comparable zeros* (δ' ≤ δ0). At fixed x it can occur at separations up to O(1), not
    1/log T. Only after **averaging over x ∈ [T^{1−ε}, T]** does it shrink to ≲ 1/log T. My first version omitted
    that averaging step.
  - So the count covers only zeros that dominate their neighbourhood, with comparable zeros ≳ 1/log T away after
    x-averaging. The statement is plausible but weak.
- **Status.** Reviewed by bb: sound in outline, with a GAP in the definition (now fixed as "locally dominant"), and
  known in spirit (type-I zero detection). BGST go the other way: they *assume* a density hypothesis to get simple-zero
  proportions. Ford–Zaharescu (Compositio 151 (2015), arXiv:1305.2520; via bb, not read) control off-line zeros by
  existing density estimates; they do not produce new ones.
- **Relevance.** Regardless of the outcome, it is an *upper* bound on N(σ,T), and WALL-2 shows upper bounds cannot
  reach "empty" (gate0: the frontal side needs a LOWER bound). It does not reopen anything.

## 4. Task (d): overlay (3), ζ against its vertical translate

(COMPUTED: `q3d_tau.py` → `out/q3d_tau.txt`, `fig_q3d_tau.png`.)

F1's disc: D = {|s − ρ0| ≤ 0.04}, ρ0 = 0.937666906700 + 29.983395235156i (an EP5 zero), 64 points on the circle,
τ ∈ [−29.9, 1000], step 0.01, refined 10× where R < 1.5.

| F | min_∂D |F| | winding | meas{R < 1} | components | components with a zero of F in D + iτ | zeros in the band |β − β0| ≤ r | Lemma 1 bound 2r·count |
|---|---|---|---|---|---|---|---|
| EP5 | 0.1277 | 1 | 0.308 | 8 | 8/8 | 23 | 1.84 |
| DH | 0.771 | 0 | 801.7 (78%) | 240 | 0 | 0 | — (zero-free disc) |
| ζ | 0.601 | 0 | 279.7 (27%) | 223 | 0 | 0 | — (zero-free disc) |

- **EP5.** The components are [−14.326, −14.310], [−0.035, 0.033], [140.128, 140.164], [340.252, 340.287],
  [371.405, 371.432], [652.052, 652.075], [666.362, 666.415] and [932.703, 932.745]. F1's four Arb-certified shifts
  (−14317/1000, 70073/500, 34027/100, 371419/1000; `wall2/F1/out/f1_arb_rouche.txt`) lie in the 1st, 3rd, 4th and 5th.
  Every component contains a translated zero, which is Lemma 1 in action. Only 8 of the 23 band zeros produce a
  recurrence: Lemma 1 is one-way.
- **ζ and DH.** The disc is zero-free (no zeros of either in that band to 2000). R < 1 is then the trivial,
  zero-free-target recurrence: Voronin/Bagchi positive density for non-vanishing targets. It is not (W).
- **The exact relation to (W)** (PROVED from F1's Lemma 1, effective.md §2).
  - The τ-fringe {R_F(τ) < 1} on a disc around a zero is contained in the union of the intervals
    {τ : |ρ − ρ0 − iτ| < r} over zeros ρ of F in the band |β − β0| < r.
  - So the moiré of F with its own translate *is* the off-line zero set, translated, and meas E(T) ≤ 2r·N(β0 − r,
    β0 + r; T).
  - (W) asks meas E(T) ≥ T^{θ*+δ}. Through Lemma 1 that is a lower bound on the band's zero count given one zero:
    a conditional zero-density LOWER bound.
  - For ζ the band is empty as far as computed. There is no ζ-disc to run (W) on, by construction.
  - The fringe-density map (bottom panel of the figure) shows EP5's band density: 0.06 zeros per unit height at
    σ0 = 0.6, falling to 0.009 at σ0 = 0.96. For ζ it is blank.
- **Conclusion.** Overlay (3) adds nothing beyond KT19: it is (W) drawn as a picture.

## 5. Kill tests

Numbers were assigned by the lead on 2026-10-15:
- KT48 β-blindness, KT49 √N averaging, KT50 α-threshold;
- from the second pass, KT51 hole-size floor and KT52 layer test.

The others are taken: Q2 has KT38–42, Q1 KT43 and Q4 KT44–47.

- **KT48 (β-blindness / height-multiset test).**
  - *Test.* Does the argument use any datum about the zeros beyond the multiset of heights {γ} (or the on-line
    heights alone)?
  - *Kill (corrected after bb).* Every such statistic takes the same value on a configuration and on its
    "β-collapsed" twin, which has a double on-line zero at the same height. It sees off-line zeros only as
    coincidences (repeated heights) or holes. A height-only argument can therefore yield RH only through one of the
    escapes below, and it cannot get there through density-type statements.
  - *Calibration (COMPUTED; holes ARB-certified by Q4).* DH's 84 off-line pairs are its 84 largest on-line holes.
    Hole size is uncorrelated with β (Spearman −0.04).
  - *Escape 1.* Prove that the height multiset has **no repeats**. That gives RH ∧ simple zeros, which is strictly
    stronger than RH (bb).
  - *Escape 2.* Bring in N(T) from the FE and prove no holes at every height. That is RH ∧ simplicity again, i.e.
    Turing's count at all T.
- **KT49 (√N averaging test).**
  - *Test.* Is the statistic a fixed-resolution average over N ≍ T log T zeros, i.e. fixed test-function support in
    unfolded units, as in Montgomery |α| ≤ 1 or Rudnick–Sarnak restricted support?
  - *Kill (empirical).* It moves by O(k/N) under k defects against SE ≍ N^{−1/2}, so it cannot see o(√N) defects.
    On ζ to 2000, k* = 10–300 depending on the statistic. On CUE, k* ≈ (0.6–0.85)√N (§2.3).
  - *Kill (proofs; restated after bb).* An asymptotic with error ε(T) cannot see fewer than about N·ε(T) defects.
    Montgomery/BGST (o(1) error) are blind to any o(N) set.
  - *Note.* ζ's unconditional theorems of this type (RS Thm 1.1 is stated without RH) are therefore true under ¬RH
    with any density-zero off-line set. They cannot imply RH.
- **KT50 (α-threshold test, the form-factor version of KT19; restricted after bb).**
  - *Scope.* Only **L² / correlation statements**: mean squares or pair correlations over [0, T] at fixed α, such as
    Montgomery's F(α) and BGST.
  - *Test.* Within this scope, an individual off-line zero is visible only at α > 1/(2β−1).
  - *Kill.* An L²/correlation argument confined to α ≤ 1 is killed. BGST Thm 1 holds unconditionally there with
    error O(1/√log T).
  - *Not in scope.* Pointwise / zero-detection / large-values uses of the same explicit formula. They do see single
    zeros at α ≤ 1 (§3.4), and are killed instead by WALL-2 (upper bounds only).
  - *Escape.* A uniform averaged bound ∫_B^{B+1} F_c ≪ 1 for all B.
    - RH ⇒ the bound: Goldston's Lemma 1, CITED-READ.
    - the bound ⇒ RH: PROVED (elementary, for F_c as defined here only); not a literature equivalence for
      Montgomery's F.
    - The earlier "pointwise bound ⇔ RH" is withdrawn.
  - *Consistency check (COMPUTED; arithmetic, not a calibration).* DH at T = 300: per-zero 1.27, collective crossing
    1.20.
- *(Not a new test.)* Overlay (3) reduces exactly to KT19 (§4).
- **KT51 (hole-size floor; an addendum to KT48).**
  - *Test.* Does the argument detect off-line zeros by the SIZE of a gap or other local anomaly in the on-line
    sequence?
  - *Kill.* If so, it is killed asymptotically. Natural gaps of any fixed size recur, about N·P_GUE(s ≥ g), and ζ
    approaches the GUE tail by n ≈ 10⁹ (§2.5.1).
  - *Escape.* Count against N(T), i.e. Turing's method, which is finite at each T. Its all-T version is RH.
- **KT52 (layer test; a calibration of "Euler product = single layer", rather than a kill test).**
  - *Note (bb).* G's and TW's "Euler products" are formal: G's local factor at 3 is not of Ramanujan / Selberg-class
    type. The test says so (G fails single pole + Ramanujan + ϑ < 1/2). bb did not re-verify G or TW.
  - *Test.* Does the argument use the Euler product only to exclude interacting layers, i.e. sums of L-functions?
  - *Kill.* G (superposed crystal layer) and TW (shifted copies) have Euler products and off-line zeros. The escape
    must name single pole / Ramanujan / ϑ < 1/2 or another clause that G fails. That is Q1's P\* / gate0's
    uncalibrated core, so this is not a new route.

## 6. Files

- Scripts in `wall6/Q3/`:
  - `q3lib.py`: loading, unfolding, RMT references and statistics;
  - `q3a_stats.py`: task (a);
  - `q3b_detect.py`: task (b), views V1–V3;
  - `q3b_scaling.py`: k* against N;
  - `q3c_formfactor.py`: task (c);
  - `q3d_tau.py`: task (d);
  - `q3_dedekind.py`: zeros of L(χ₋₂₀), L(χ₋₄) and L(χ₅) to 2000 (cached in `out/L_*_zeros.npy`), and the ζ_K and
    L_ψ statistics;
  - `q3_rigidity.py`: number variance and R2 oscillation;
  - `q3_extra.py`: hole against β, off-line fractions, spacing references;
  - `q3_plots.py`: figures; run with /usr/bin/python3, because the T venv has no matplotlib.
  - Second pass:
    - `q3e_zeta_gaps.py`: ζ gap floor to n = 10⁹ via python-flint;
    - `q3f_bilayer.py`: DH = a(Z_χ − Z_χ̄), layers cached in `out/q3f_layers.npz`;
    - `q3f_parity.py`: the parity lemma test;
    - `q3g_holes.py`: hole size against β, the G check and the length-bias null;
    - `q3g_landau.py`: ζ gaps against the log 3 phase, and the phase-matched null.
  - Second-pass figure: `fig_q3e_bilayer.png`.
- Outputs: `out/*.txt` and `out/*.npz`. Figures: `fig_q3a_correlations.png`, `fig_q3b_gaps.png`,
  `fig_q3c_formfactor.png` and `fig_q3d_tau.png`.
- Refs in `refs/`:
  - Rudnick–Sarnak, Duke 1996 (mirror PDF);
  - Lamzouri–Lee, arXiv:2010.10490;
  - arXiv:1506.05716 (density of zeros of linear combinations in σ > 1; downloaded, not used);
  - Bogomolny et al., arXiv:math/0602270;
  - Goldston, arXiv:math/0412313.
  - Bombieri–Hejhal (Duke 1995) is paywalled and was not read.
- Machine: BLAS pinned to 1 thread, at most 2 heavy processes, swap stayed at 0.25 MB. No Lean, no git writes. The
  telperion json was read with `git show`, read-only.

## Review applied (bb)

Review: `[auditor's tree]/review_wall6_Q3/REVIEW_wall6_Q3_2026-10-15.md` (AI review by bb), judged on
moire.md MD5 9bc0e7c4…. The pre-review copy is saved as `out/moire_pre_bb_review.md`. The verdict NO stands.

| # | bb verdict | change made |
|---|---|---|
| 1a | α-threshold SOUND | kept; BGST arXiv:2306.04799 Thm 1 cited (CITED-READ, `refs/bgst_2306.04799.txt`); F_c labelled a proxy for their (1.2) (§0, §3.3) |
| 1b | DH 1.27 vs 1.20 OVERSTATED | relabelled an arithmetic consistency check (per-zero against collective), not a calibration (§0, §3.3, KT50) |
| 1c | "bounding F_c for all α ⇔ RH" WRONG | withdrawn; replaced by the averaged statement ∫_B^{B+1}F_c ≪ 1, with ⇒ from Goldston Lemma 1 (CITED-READ) and ⇐ PROVED for the proxy F_c only (see close-out row); pointwise O(1) is RH + PCC-type; ψ link corrected (§0, §3.3) |
| 1d | KT50 OVERSTATED | restricted to L² / correlation statements; pointwise / zero-detection uses explicitly out of scope (killed by WALL-2) (§3.3, KT50) |
| 2 | λ-fit GAP | "sit with GUE2 products" and "fringes see the factorisation" WITHDRAWN; bb's injection controls and λ_on/λ_dedup reported; EP5/EPQ2 on-line zeros intermediate (35–55%); multiple-testing caveat (§0, §1.3, §3.2) |
| 2' | "DH is one GUE" SOUND | kept, with the view-by-view numbers |
| 3b | √N constant OVERSTATED | 0.9 → 0.6–0.85 (bb fine grid); the N = 4000 explanation withdrawn; for theorems the error term sets the scale (§0, §2.3, KT49) |
| 4 | screening p-values inflated; mechanism unseparated | paired Wilcoxon p = 1e−4 (hole), 1e−13 (variance) reported; pooled values flagged as invalid; "screening/relaxation" dropped as a mechanism claim; regional-selection confound stated (§0, §2.2, §2.5.3 table) |
| 5 | OPEN: GAP in "isolated" | redefined as LOCALLY DOMINANT (shadowing to distance T^{(δ'−δ0)/2}; background condition); x-averaging step added for the 1/log T scale; type-I zero-detection analogue cited; upper bound only (§0, §3.4) |
| 6 | KT48 GAP | escape "prove all heights distinct (RH ∧ simple zeros)" added; kill clause corrected (KT48) |
| 7 | BBLM OVERSTATED | N_eff ≈ 1.2 is outside BBLM's regime: "qualitatively consistent" only; Berry 1985 added for Σ² saturation (§1.2, §1.3) |
| §2.5(a) | Turing slogan OVERSTATED | "COUNT version"; exact accounting with multiple zeros; zero deficit ⇔ RH ∧ simplicity to T; nonzero deficit = off-line pair OR multiple zero; §2.1 size ranking is NOT Turing (§0, §2.5.1, §2.5.5) |
| §2.5(b) | FLINT zeros mislabelled; "reached GUE" overstated | relabelled COMPUTED (FLINT/Arb balls; rigour and completeness as documented by FLINT; not independently certified); "approaching GUE" (4 vs 3.94, Poisson sd ≈ 2; N_eff ≈ 4) (§2.5.1, §2.5.5, KT51) |
| §2.5(c) | parity localiser NEAR-TAUTOLOGICAL | 20× credited to the DH hole, not to parity; layer-only content ≈ 2× (71/84 against base rate 0.44); lemma counts sign changes (§0, §2.5.2, §2.5.5) |
| §2.5(d) | G / Landau SOUND; one loose end | precision@k loose end stated, not discarded (§2.5.3) |
| §2.5(e) | hole vs β SOUND | bb's robustness numbers and the two caveats added (§2.5.4) |
| §2.5(f) | Balanzario–Sánchez-Ortiz | full citation with DOI, CITED-ABS; Spira 1994 FROM MEMORY via bb (§2.5.2) |
| KT52 | a calibration, not a kill test | relabelled; formal-Euler-product caveat added |
| close-out (bb, via lead) | "∫F_c ≪ 1 ⇔ RH" mixed two directions of different status | split everywhere it occurs (§0 item 3, §3.3, KT50): ⇒ is Goldston Lemma 1 (CITED-READ); ⇐ is PROVED (elementary, for the proxy F_c as defined here only), not a literature equivalence for Montgomery's F. Pre-fix copy: `out/moire_pre_label_fix.md`. Q3 CLOSED by bb. |

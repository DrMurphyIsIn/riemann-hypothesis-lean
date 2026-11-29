# Track T, Tier-0 check for the RSC0 agent: the RS5 1/64 template's refusal point under the PROVABLE per-height margin

2026-10-15, WALL-7 track T (agent wall7-T-gaps), at the lead's and bb's request. COMPUTED (double precision; python-flint
Arb balls for Z); nothing built, nothing pushed, the Arda worktree `[Arda checkout]` read-only. Full write-up: the
Tier-0 addendum to §6.1 of `wall7/T/gaps.md`; script and data `wall7/T/out/tier0_check.{py,json,txt}`,
built on `rs5_refusal.{py,json}` (2,109 close pairs among the first 10^5 zeta zeros, Z on the 1/64 grid and the true
maximum in each gap). conjecture1_proved = False; this is engineering calibration of our own template.

## 1. The constants, literally (CITED-READ, `examples/zeta_reflection/lean/`)

| lemma | file:line | hypothesis | bound |
|---|---|---|---|
| `rs_remainder_C0_alpha` | `RS_B3Bound.lean` 727, final step 782 | t ≥ 10000 | (2/5)·a^{−3/2}, a = √(t/2π) |
| `rsAlpha_rpow_neg_three_halves` | 792 | t > 0 | a^{−3/2} = (2π)^{3/4} t^{−3/4} |
| `two_pi_rpow_three_quarters_le` | 800 | — | (2π)^{3/4} ≤ 4 |
| `rs_remainder_C0` | 813; calc 822 → 824 | t ≥ 10000 | 2·t^{−3/4} (= (2/5)·4; the exact a-form value is (2/5)(2π)^{3/4} = 1.587) |
| `rs_Z_C0` | `RS_Bridge.lean` 46, bound at 53 | t ≥ 10000 | 2·t^{−3/4} (t-form only; no a-form bridge) |
| `rs_remainder_C0_alpha_seam` / `rs_remainder_C0_seam` | `RSSeam_B3Bound.lean` header 9 / 11 | t ≥ 509 | (13/20) a^{−3/2} / (13/5) t^{−3/4} |
| `rs_Z_C0_seam` | `RSSeam_Bridge.lean` 41 | t ≥ 509 | what the RS5 lane is glued to |
| emitter margin | `research/h11k/emit5h.py` (`margin_E`, acceptance `13·E·2^64 < 5·lo`) | every sample | (13/5) t^{−3/4} |

(2π)^{3/4} = 3.9686; a-form constant (2/5)(2π)^{3/4} = 1.5874. Gabcke's K = 0 bound 0.127 t^{−3/4} (t ≥ 200; ledger
`docs/ANDURIL_ARB_DISCHARGE_2026-09-23.md` l. 313, Hiary arXiv:1507.01261 eq. (11), read) is 20.5× below the seam constant and
12.5× below the a-form constant; the ledger's caveat (l. 546–547) that nobody checked the constants against Gabcke's
thesis stands. So the refusal figures of gaps.md §6 describe the template AS EMITTED (seam glue 13/5 at every height ≥ 509),
not the constant the kernel already proves above 10^4.

## 2. Re-run with margin_k(t) = (13/5)·t^{−3/4} for t < 10^4 and k·t^{−3/4} for t ≥ 10^4

Refusal law (gaps.md §6): ratio = max_grid |Z|_lo / margin ≈ c(t)·δ², δ* = c^{−1/2} the median-prefactor refusal point;
prefactor log-scatter σ = 0.68. Above 10^4, ratios scale by 2.6/k and δ* by √(k/2.6).

δ* by height bin against the 1/64 mesh floor ρ(t)/64 (ρ = log(t/2π)/2π) at the bin centre:

| t range | floor | k = 13/5 (as emitted) | k = 2 (bridged today) | k = 1.587 (a-form, needs a one-line bridge) |
|---|---|---|---|---|
| < 10^4 (seam only) | 0.0155 | 0.0525 | 0.0525 | 0.0525 |
| 1–2·10^4 | 0.0192 | 0.0345 | 0.0302 | 0.0269 |
| 2–4·10^4 | 0.0209 | 0.0269 | 0.0236 | 0.0210 |
| 4–8·10^4 | 0.0226 | 0.0213 | 0.0187 | 0.0167 |

Closed form δ* = ρ√(8k t^{−3/4}/|Z''|_typ) at exact heights, floor in brackets: 10^4 (0.0183): 0.0389 / 0.0341 / 0.0304;
2·10^4 (0.0201): 0.0303 / 0.0266 / 0.0237; 4·10^4 (0.0218): 0.0238 / 0.0209 / 0.0186; 8·10^4 (0.0235): 0.0198 / 0.0174 /
0.0155; 10^5 (0.0241): 0.0186 / 0.0163 / 0.0146.

**Mesh-floor crossing (above it the 1/64 mesh, not the margin, binds): 5.1·10^4 as emitted; ≈ 4·10^4 with k = 2;
≈ 3·10^4 with k = 1.587.** Two methods: the smooth law δ*(t) ∝ t^{−3/8}|Z''|^{−1/2} gives 5.1 / 4.1 / 3.4·10^4; log-linear
interpolation of the exact-height rows gives 5.1 / 3.7 / 2.9·10^4 (10–15% apart for the provable constants; bb T-T0-N1), so
quote 3.7–4.1·10^4 and 2.9–3.4·10^4. (gaps.md's first version said "near 10^5" for the as-emitted case; 5·10^4 is the number.)

## 3. The three 1/64 refusals among the first 10^5 zeros (grid ratio with hw = 2.1e-4 / true-max ratio)

| pair | t | δ | as emitted | k = 2 | k = 1.587 |
|---|---|---|---|---|---|
| n = 87761 | 66678.1 | 0.0287 | 0.44 / 1.90 refused | 0.58 / 2.46 refused | 0.73 / 3.11 refused |
| n = 95248 | 71732.9 | 0.0219 | 0.47 / 0.92 refused, no mesh helps | 0.62 / 1.20 refused | 0.78 / 1.51 refused |
| n = 18859 | 17143.8 | 0.0445 | 0.91 / 1.24 refused | 1.18 / 1.61 **passes** | 1.48 / 2.03 **passes** |

Two refusals survive at the 1/64 mesh under either provable constant, both at t ≈ 7·10^4 and both mesh-fixable in
principle (true-max ratio > 1). Near-refusals below 10^4 are untouched (Lehmer 7005: 1.06; 5229.2: 1.09; the seam is the
only provable constant there).

## 4. n = 95248 under local refinement (raw gap 0.01470 < 1/64 = 0.01562; true max |Z| = 0.000546)

Best grid point inside the gap: 1/64 and 1/128: |Z|_lo = 0.000491; 1/256: 0.000520; 1/512 and 1/1024: 0.000544. Margins
at t = 71733: 0.000593 (13/5), 0.000456 (2), 0.000362 (1.587). Ratios with enclosure half-width hw = 0 / 1.84e-4 / 2.1e-4:

| mesh | 13/5 | 2 | 1.587 | hw_max for a pass at 1.587 |
|---|---|---|---|---|
| 1/64, 1/128 | 0.83 / 0.52 / 0.47 | 1.08 / 0.67 / 0.62 | 1.36 / 0.85 / 0.78 | 1.3e-4 |
| 1/256 | 0.88 / 0.57 / 0.52 | 1.14 / 0.74 / 0.68 | 1.44 / 0.93 / 0.86 | 1.6e-4 |
| 1/512, 1/1024 | 0.92 / 0.61 / 0.56 | 1.19 / 0.79 / 0.73 | 1.50 / 0.99 / 0.92 | 1.8e-4 |

Verdict on bb's prediction ("mesh-fixable with local 1/128 refinement under 1.585"): true with hw = 0 (ratio 1.36), false
at the kernel enclosure width recorded at the 10898 sample (1.84e-4: ratio 0.85). It needs hw < 1.3e-4 at 1/128, or 1/512
plus hw < 1.8e-4. Under k = 2 it needs hw < 3.5e-5 (1/128) to 8.8e-5 (1/512). As emitted no mesh helps. The kernel's
enclosure width at t ≈ 7·10^4 is unmeasured (certified chunks end at 11004, where tight samples have hw 1.7–5.7e-4).
Under the RSC0 Tier-1 target constant 3/5 (margin 0.6·t^{−3/4} = 1.37e-4 at t = 71733) n = 95248 passes at the 1/64 mesh
itself: ratio 2.25 at the recorded hw 1.84e-4 (2.06 at hw 2.1e-4, 3.59 at hw 0; true max minus the recorded hw 2.6), so the
enclosure-width caveat is live only for the 1.587 tier (and constant 2). [2026-10-15, bb T1-4, §8: true only at the recorded
hw; under 3/5 the 1/64 pass needs hw < 3.54e-4 (95248) and < 3.43e-4 (87761), and at the measured upper end 5.7e-4 both are
refused, 95248 at every mesh (hw_max 4.07e-4 at 1/512). The caveat is live for 3/5 too.]
n = 87761 is a pure mesh refusal under every constant considered above (13/5, 2, 1.587: 1/64 ratios 0.44 / 0.58 / 0.73 at
hw = 2.1e-4): 1/128 gives |Z|_lo = 0.001187 ≈ true max, ratios 1.56 / 2.03 / 2.55 at hw = 2.1e-4; under 3/5 its 1/64 ratio is
already 1.9 (2.1 at hw 1.84e-4; true-max ratio 8.2), so it passes without refinement [bb T1-4: for hw < 3.43e-4; above
that it needs 1/128, which passes up to hw 1.04e-3].

## 5. Per-band refusal probability at the H11K height (3,541 gaps; 67% of the band below 10^4 keeps the seam)

Law + lognormal scatter integrated over GUE's small-gap density (π²/3)δ²: as emitted E = 0.72, P(≥ 1) = 0.51; per-height
provable 0.50 (k = 2), 0.49 (k = 1.587); if the sharper constant held at every height of the band 0.39 / 0.29.
Calibration: the same model predicts 2.9 refusals among the first 10^5 zeros against 3 observed (hw = 2.1e-4; 2 at hw = 0).
[2026-10-15, bb T1-3, §8: the 2.9 is a per-pair sum over the actual close pairs; the GUE-density method behind 0.51 / 0.50 /
0.49 / 0.39 / 0.29 predicts 5.5 on the same zeros, so these figures are NOT validated by it and likely over-predict ≈ 1.9×.]
The sharp-threshold figure in gaps.md §6 (0.22) ignored the scatter. The H11K band itself has no refusable pair under any
constant (smallest gap 0.0909: ratio 4.27 / 5.55 / 7.0).

## 6. Statement

The refusal point is set by the C0 remainder constant actually APPLIED, not by ζ and not by the mesh. Applied: the seam
glue 13/5 at every height. Provable above 10^4: 2 (bridged) and 1.587 (a-form, one-line bridge missing). Lifting the glue
to the provable per-height constant passes 18859 at 1/64, makes 87761 and 95248 mesh-fixable in principle (95248 only at
an enclosure width below 1.3–1.8e-4), and moves the mesh-bound regime down from ≈ 5·10^4 to ≈ 4·10^4 (k = 2; 3.7–4.1·10^4)
or ≈ 3·10^4 (k = 1.587; 2.9–3.4·10^4). Gabcke K = 0 (0.127, 12.5× below the a-form constant) would put the margin-refusal point below the mesh
floor at every height the kernel lemma covers; K = 1 for the foreseeable ladder; then local mesh refinement is the only
remaining lever.

## 7. Tier 1 (bb R2): the scatter-calibrated law at 21/25 (t < 10^4, seam region) and 3/5 (t ≥ 10^4)

Script `wall7/T/out/tier1_check.py` → `tier1_check.{json,txt}`; same law as above (ratio ≈ c(t)δ², log-scatter
σ = 0.68, c scaled by 2.6/k per height range), with the mesh-refusal mode counted separately (a gap of raw length g < 1/64
holds a grid point with probability 64g, so E_mesh = N(π²/36)(ρ/64)³ per band of N gaps). COMPUTED.

δ* (median prefactor) against the mesh floor ρ/64, closed form at exact heights:

| t | floor | as emitted 13/5 | Tier 0 (1.587 above 10^4) | Tier 1 (21/25 below, 3/5 above) |
|---|---|---|---|---|
| 9.99·10^3 | 0.0183 | 0.0445 | 0.0445 | 0.0253 |
| 10^4 | 0.0183 | 0.0389 | 0.0304 | 0.0187 |
| 1.2·10^4 | 0.0188 | 0.0372 | 0.0291 | 0.0179 |
| 2·10^4 | 0.0201 | 0.0303 | 0.0237 | 0.0146 |
| 5·10^4 | 0.0223 | 0.0224 | 0.0175 | 0.0108 |

By bin, Tier 1: t < 10^4: 0.0299; 1–2·10^4: 0.0166 (< floor 0.0192); 2–4·10^4: 0.0129; 4–8·10^4: 0.0102. **Crossing where the
margin stops binding: at the constant's switch, 1.0–1.5·10^4** (interpolated exact rows 1.05·10^4; smooth law 1.5·10^4);
below 10^4 the 21/25 margin still binds, from ≈ 10^4 upward the 1/64 mesh binds.

Per-band refusal probability (3,541 gaps): margin mode / mesh mode / either (sharp-threshold figure in brackets):

| band | as emitted | Tier 0 | **Tier 1** |
|---|---|---|---|
| H11K [7962.75, 11004], 67% below 10^4 | 0.514 / 0.006 / 0.517 (0.147) | 0.491 / 0.006 / 0.494 (0.073) | **0.119 / 0.006 / 0.124** (0.017) |
| band at 1.2·10^4 | 0.235 / 0.006 / 0.240 (0.147) | 0.120 / 0.006 / 0.126 (0.073) | **0.029 / 0.006 / 0.035** (0.017) |
| band at 5·10^4 | 0.061 / 0.011 / 0.072 (0.037) | 0.030 / 0.011 / 0.040 (0.018) | **0.007 / 0.011 / 0.018** (0.004) |

[2026-10-15: this table is SUPERSEDED by the corrected table in §8. bb T1-1: the H11K bracketed figures were evaluated at
c(1.05·10^4) only; band-weighted they are 0.349 / 0.331 / 0.072. bb T1-7: "either" double-counted; corrected 0.514 / 0.235 /
0.063, 0.491 / 0.120 / 0.033, 0.119 / 0.030 / 0.014. bb T1-3: all of these use GUE's small-gap density and likely
over-predict ≈ 1.9×.]

[bb T1-1: the next sentence compared against the wrong sharp figure; band-weighted, the H11K sharp threshold under Tier 1 is
0.072, so the ledger's ≈ 0.07 was right for this band.] The ledger's "≈ 0.07 per band at the H11K height with 3/5" is a
sharp-threshold figure; with the prefactor scatter the H11K
band keeps ≈ 0.12, almost all of it from the two thirds of the band below 10^4 where only 21/25 applies. Above 10^4 the
margin mode is 3% at 1.2·10^4 and below the mesh mode by 5·10^4, where refusals are sub-1/64 gaps cured by local
refinement. Calibration: the same law predicts 2.9 refusals among the first 10^5 zeros as emitted (3 observed); the
lognormal tail is the main uncertainty and the sharp-threshold figures are its lower edge.

The seven pairs refused or near-refused as emitted, under Tier 1 at the 1/64 mesh (hw = 2.1e-4 / true max): 87761 1.92 /
8.2; 95248 2.06 / 4.0; Lehmer 7005 (21/25) 3.28 / 3.6; 5229 (21/25) 3.39 / 3.6; 18859 3.92 / 5.4; 4292.7 (21/25) 5.58 / 5.8;
63137 6.98 / 9.3. **No refusal among the first 10^5 zeros under Tier 1; none needs mesh refinement.** Statement: at the
Tier-1 constants the template is mesh-bound from ≈ 10^4 upward (1–2% of bands see a sub-1/64 gap, curable locally) and
margin-bound only in the seam region below 10^4, where 21/25 still costs ≈ 12% per band at the H11K height.
[2026-10-15: the "no refusal" sentence and the statement are SUPERSEDED by §8 (bb T1-2, T1-4, T1-5, T1-6).]

## 8. Tier-1 review corrections (2026-10-15; bb's binding review, `[auditor's tree]/review_wall7/REVIEW_T.md` T1-1 to T1-7)

Pre-edit copy of this file: `rsc0/out/T_tier0_check_pre_t1review.md` (md5 9cd960236d3c9d4de5c038cb04e9c732).
Script `wall7/T/out/tier1_check.py` revised and re-run → `tier1_check.{json,txt}`; the pre-review version is kept as
`tier1_check_pre_t1review.{py,json,txt}`. Full derivations: the Tier-1 review addendum in §6.1 of `wall7/T/gaps.md`.
All seven findings were checked against the scripts and the data and are accepted; none is disputed. COMPUTED.

Corrected per-band table (GUE density; margin / mesh / either; band-weighted sharp threshold in brackets):

| band | as emitted | Tier 0 | **Tier 1** |
|---|---|---|---|
| H11K [7962.75, 11004], 67% below 10^4 | 0.514 / 0.006 / 0.514 (0.349) | 0.491 / 0.006 / 0.491 (0.331) | **0.119 / 0.006 / 0.119** (0.072) |
| band at 1.2·10^4 | 0.235 / 0.006 / 0.235 (0.147) | 0.120 / 0.006 / 0.120 (0.073) | **0.029 / 0.006 / 0.030** (0.017) |
| band at 5·10^4 | 0.061 / 0.011 / 0.063 (0.037) | 0.030 / 0.011 / 0.033 (0.018) | **0.007 / 0.011 / 0.014** (0.004) |

- **T1-1.** The H11K sharp-threshold figure was evaluated at c(1.05·10^4) only (pre-review script l. 101). Weighted over the
  band like the margin figure it is 0.072 under Tier 1, 0.349 as emitted and 0.331 under Tier 0 (bb: 0.330, the same 0.3309).
  The RSC0 ledger's ≈ 0.07 was the right sharp-threshold figure for this band.
- **T1-2.** The crossing at 1.0–1.5·10^4 holds for the MEDIAN refusal point only. Per band under Tier 1, margin against mesh:
  0.030 vs 0.0064 at 1.2·10^4, 0.0141 vs 0.0078 at 2·10^4, 0.0141 vs 0.0091 at 3·10^4, 0.0070 vs 0.0100 at 4·10^4, 0.0070 vs
  0.0108 at 5·10^4. Margin refusals lead up to ≈ 4·10^4, and only above that is the template mesh-bound in the sense that
  most refusals are sub-1/64 gaps.
- **T1-3.** The 2.9-vs-3 calibration is a per-pair sum over the actual 2,109 close pairs (2.922). The per-band method (GUE
  small-gap density × lognormal scatter) applied to the same first 10^5 zeros predicts 5.52, 1.89× more; Poisson
  P(≤ 3 | 5.52) = 0.20. ζ has fewer small gaps than GUE at these heights: 4 vs 7.0 below 0.04, 30 vs 56.1 below 0.08. So the
  calibration does NOT validate the per-band probabilities (0.51, 0.49, 0.124 → 0.119, 0.035 → 0.030, 0.018 → 0.014),
  which likely over-predict by ≈ 1.9×. The per-pair check is also in-sample, since c was fitted on the same pairs. Per-band
  estimates with ζ's EMPIRICAL small-gap density (gaps in [t_b/2, 2t_b], rescaled to 3,541; COMPUTED; P(≥ 1), E ± error):
  H11K 0.357 (0.44 ± 0.20) as emitted, 0.334 (0.41 ± 0.18) Tier 0, **0.053 (0.055 ± 0.032) Tier 1**; at 1.2·10^4 0.097 /
  0.029 / 0.001; at 5·10^4 0.046 / 0.017 / 0.002. Each rests on two to eight gaps below 0.05, so the errors are 45–100%.
- **T1-4.** Z on the 1/64 grid recomputed for all 2,109 close pairs. Under Tier 1 the largest enclosure half-width at which
  each pair passes is 3.43e-4 (87761) and 3.54e-4 (95248); every other pair has more than 1.1e-3. So "no refusal among the
  first 10^5 zeros under Tier 1" holds at 1/64 only for hw < ≈ 3.4e-4. That covers the recorded 1.84e-4 and the modelled
  2.1e-4, but not the upper part of the measured 1.7–5.7e-4 spread. With refinement under Tier 1, 87761 passes at 1/128 up
  to hw 1.04e-3. 95248 has hw_max 3.54e-4 (1/128), 3.83e-4 (1/256) and 4.07e-4 (1/512, 1/1024), so at hw 5.7e-4 it is
  refused at every mesh. The kernel's enclosure width at t ≈ 7·10^4 is unmeasured.
- **T1-5.** The mesh share is 0.6–1.1% of bands at the tabulated heights; it reaches 2% only near 4·10^5.
- **T1-6.** With c resolved in height inside each bin (the < 10^4 bin's close pairs have median height 6.0·10^3; |Z''|
  ∝ t^{0.19}), the H11K margin probability under Tier 1 is 0.088, so ≈ 9% rather than ≈ 12%. It is model sensitivity.
- **T1-7.** "Either" now counts each gap once: no grid point, or a grid point that fails the margin. At 5·10^4 under Tier
  1 the margin refusals at gaps holding a grid point are 0.004 against 0.011 mesh, so mesh outnumbering margin is strengthened.

Statement (replaces §7's). At the Tier-1 constants the median refusal point is below the 1/64 mesh floor from ≈ 1.0–1.5·10^4,
but margin refusals still lead the mesh mode up to ≈ 4·10^4; above that, refusals are mostly sub-1/64 gaps curable by local
refinement (0.6–1.1% of bands between 10^4 and 5·10^4). The seam region below 10^4 costs the most: ≈ 9–12% per band at the
H11K height by the GUE-density model, 0.072 by the sharp threshold, and 0.05 ± 0.03 with ζ's empirical small-gap density.
All GUE-density per-band figures likely over-predict ≈ 1.9× at these heights. The Tier-1 "no refusal" result holds at 1/64
for hw < ≈ 3.4e-4; above 4.07e-4, 95248 is refused at every mesh. The enclosure width at t ≈ 7·10^4 is the unmeasured input.

Change log: 2026-10-15, §8 added and the superseded sentences in §4, §5 and §7 marked with dated pointers, original wording kept.

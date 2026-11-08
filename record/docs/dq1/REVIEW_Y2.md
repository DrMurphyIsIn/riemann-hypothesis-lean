# REVIEW_Y2: bb's review of wave-4 Y2 (the cluster clause: NG1, NG2, Theorem S, Lemma R, Theorem I, DH, FLINT)

2026-11-01. **AI review by bb, NOT an operator read-back.**
- Nothing was built in Lean, and no lake command was run.
- I re-ran copies of y2_arb_witness_cert.py and y2_arb_allg_cert.py on Y2's witness inputs, in bb's scratch directory (y2/).
- I wrote one independent float check of Lemma P (bb_lemmaP_check.py).
- I re-ran Y2's DH, EP5 and ζ-10⁶ boxes with a copy of Telperion arb_fakes (y2box/).
- I read MTY 2212.06867 at source (alphaXiv).
- No team file other than this one was written.

**Object.**
- dq1/Y2/memo.md **7e8ddd26bdd79927fc39039989a97090** (586 lines). It replaces a73244f5 (483 lines), which I read in full
  first. The new version keeps §0–§8 unchanged except §0 items 6–7 and the O-Y2.2 caveat, and adds §8b. No pre-edit copy was kept,
  so I compared by reading. Every finding below applies to 7e8ddd26.
- New in this version: y2_box_pilot 9bb5430c and y2_box_cost_probe 54b6d18e, calling Telperion arb_fakes a6832037.
- Certifiers: y2_arb_witness_cert aa07e9a7, y2_arb_allg_cert 8889ae1e.
- Witness inputs (md5 = memo): W_s cd3436c6, W_m 7229c88e, W_g 498c05b5.

## Verdict

| # | Claim | Verdict |
|---|---|---|
| 1 | **NG1 (pair lattice, B < πρ ⇔ X < √(t/2π)): identical slice and all-g data to the on-line lattice** | **PROVED ✓ (re-derived).** The wall at 10¹³ is X = 1.2616·10⁶ ✓. **Scope correction on "even exact equality data"** (§1) |
| 1′ | **Lemma P (Poisson / Toeplitz reduction), with Corollaries (a, b)** | **PROVED ✓ (re-derived).** Independent float check: the Poisson form equals the direct zero sum for W_s to within 2·10⁻⁶ at four values of t |
| 2 | **NG2 witnesses W_s, W_m, W_g (Arb)** | **CERTIFIED ✓.** All six certificate JSONs and the W_g conversion **reproduce byte-identically** from copies. The certifier logic is checked (§2). **Scope corrections:** (a) these defeat *threshold* hypotheses (m ≥ c, or Q ≥ μ‖g‖²), which is exactly what M3-iso consumes, not P2's full pointwise certified floor; (b) §0.2's "no positivity argument at X ≤ 10⁷ can improve on MTY" and §6's "none can" are proved for **slices** only. For all-g the threshold is certified only up to η = 0.234, and (0.234, 0.494) is OPEN, as §3.5 itself says |
| 3 | **Theorem S (periodic: M ≥ N ⇒ ν₋(T_K) = p; detection at X ≥ t/2π)** | **PROVED ✓ (re-derived).** V has full column rank, and Sylvester's law of inertia gives the count. A z₊ can never coincide with a z₋, since their moduli are < 1 and > 1. The general-configuration version is honestly SKETCH |
| 4 | **Theorem I (M3-iso with H discharged by P2's batch; η* = 0.4347; without isolation only MTY 0.493990)** | **PASS.** It agrees with my REVIEW_P2_S14: coverage 67/67, floor 0.42617, and the η₀ = 0.4347 pass / 0.4346 fail re-run. **MTY checked at source** (detail below the table). One nit: §3.1 repeats "E_out ≤ 10⁻²", but the value is 0.0189 (REVIEW_P2_S14 N-a). It is included in B and changes nothing |
| 5 | **DH calibration (13 clusters, onsets η·log X ∈ [1.26, 2.51])** | **COMPUTED, as labelled.** Not re-run. The arithmetic "every onset is above √(t/2π) ≤ 56.4" ✓. It is a calibration, not a margin |
| 6 | **Lemma R (periodic rigidity of equality data for K ≥ N/2 + 1)** | **PROVED ✓ (re-derived)** under a_{N/2−1} ≠ 0 and **N even** (state the odd-N variant, or the assumption). K = ⌊0.5737N⌋ ≥ N/2 + 1 holds iff N ≥ 14 ✓. Y2-L4 is true as stated |
| 7 | **FLINT 200-zero probe** | **Not load-bearing, as labelled.** Cross-check: FLINT's counts agree with θ(T)/π + 1 at all three heights to within \|S\| < 0.52 (§4) ✓ |
| — | Lean layer (§9) | Y2-L1 (needs V injective ⇔ Vᴴ onto), Y2-L2 (Poisson with B < 2π/s, φ(0) = 1) and Y2-L4 are all **true** |
| — | Process | 5 CPU-h, past the 4 CPU-h line (self-stopped), and one pgrep waiter. Both are noted by the lead; neither affects soundness |
| 8b.1 | **Direct Arb boxes (arb_fakes.certify_zero_box)** | **CERTIFIED ✓, reproduced from copies.** DH Spira winding 1 (32/52 segments), EP5 winding 1, ζ [0.51, 1.1] × [10⁶, 10⁶ + 1] winding 0 (1214/1149), all identical. certify_zero_box raises unless both precisions agree *and* equal `expected`, so a success at 0 is a real 0. The 10¹³ cost (≈ 3 CPU-h per box, ≈ 3000 CPU-h per window) is an **extrapolation**: the per-jet cost is measured, but the segment counts are taken from 10⁸. Label it an estimate. It is probably low, since denser on-line zeros near σ = 0.51 need more segments |
| 8b.2 | **Route verdicts and the "cost floor"** | The **length floor** X ≥ √(t/2π) for a cluster-proof prime-side method follows from NG1 ✓, with §1's far-field qualifier. The **cost comparison** ("never cheaper than direct evaluation by more than constants") is **heuristic, not PROVED**. Odlyzko–Schönhage amortises Riemann–Siegel to t^ε per point, and prime sums can be amortised too. Label it heuristic |
| 8b.3 | **Krein index as a cluster tool** | **Consistent ✓.** κ_a(pair lattice) = 0 for 2a < ½ log(t/2π) is NG1. The DH consistency check (2·1.75 > ½ log(t/2π) ⇔ t < 2πe⁷ ≈ 6.9·10³) ✓. "X1's Grams are empty at 10¹³" ✓. The "localized windowed index 0 at 10¹³" for W_g needs O-Y2.2's caveat (next row) |
| O-Y2.2 | **W_g caveat (periodic model vs embedded patch)** | **The caveat is correct, and I re-derived it.** For g in an H¹ ball, \|FT(h·cosh)(v)\| ≲ ‖g′‖₁²/v², so the patch-edge tail is O(‖g‖²_{H¹}/R′) uniformly. Positivity then transfers to classes where the L² and H¹ norms are equivalent (a finite smooth class). **But it is not applied wherever W_g is used.** It appears only at :294. Add "(periodic model; for an embedded patch only on localized classes, O-Y2.2)" at :41 (§0), :198/:203 (§3.3), :241 (§3.5), :262, :335 (§6 table), :390 and :493 (§8b.3 says "at 10¹³", which is the embedded reading) |

**Detail for item 4 (MTY at source).**
- Thm 1.3 (p.3): |t| ≥ 2, σ ≥ 1 − 1/(5.558691 log|t|). At 10¹³ this gives **η = 0.4939901** ✓.
- Thm 1.1 (p.2): |t| ≥ 3, constant 55.241. At 10¹³ this gives **η = 0.4987511** ✓.
- p.3: "the region of Theorem 1.3 provides the best known bound for 3·10¹² < |t| ≤ exp(64.1)" ✓. Ford's (1.8) needs t ≥ 1.88·10¹⁴, so it does not apply at 10¹³.
- HSW (3.8): E(10¹³) = 13.349 ✓.

## 1. NG1 and Lemma P

**Lemma P.**
- Poisson over the period gives c_k = (2π/ℓ)P(x_k), where P(x) = Σe^{ixu} + 2Σcosh(ηx)e^{ixv}. A pair contributes e^{(η+iv)x} + e^{(−η+iv)x} ✓.
- (i) The slice weights are (1 − |x_k|/B) ✓.
- (ii) h(x_k) = ∫g(y)conj g(y + kΔ)dy, sampled along y₀ + jΔ. This gives the Toeplitz form. The iff needs x_K < B strictly, so that K + 1 samples occur on a set of positive measure. The certifier checks this in Arb ✓.
- Corollary (a): T_K ⪰ μI ⇒ c_k − μδ_{k0} is a finite positive-definite sequence, hence the moments of a positive measure. The triangle weights (1 − |k|Δ/B′)₊ have a non-negative Fourier series, so m ≥ μ ✓.
- The unit-circle form is T = VJV*. This uses z₋ = 1/conj(z₊) ✓.

**NG1.**
- ℓ = 2/ρ with one pair per cell. When x₁ = πρ > B, only k = 0 survives, with c₀ = 2πρ for both lattices ✓.

**Scope correction: "not even exact equality data" (§0.1, §3.2, B-wall).**
- NG1's indistinguishability is between two **infinite** configurations.
- A configuration that differs from a given one by a **compactly supported** change is always distinguishable from exact band data, at *any* band B > 0. The data difference Σ_j a_j e^{λ_j x} on (−B, B) is a finite exponential polynomial with distinct λ_j ∈ {iγ, ±η + iγ}. If it vanishes on an interval, it vanishes identically.
- So exact equality data are blind below the wall only to *non-local* changes, such as replacing the far configuration. For ζ the far configuration is unknown, so the ambiguity is real. But the precise statement is a stability statement: *without control of the far zeros, or quantitatively*.
- That matches Y2's own Level-3a target (non-periodic, quantitatively stable rigidity). Reword the B-wall blocker to say "positivity, or equality without far-field control".

## 2. NG2

**Certifier logic checked.**
- *Slice.* m(t) = c₀ + 2Re Σ_{k=1}^{K} w_k c_k e^{−ix_k t}. The ℓ-periodic grid uses t_i = ih (Arb balls), and |m′| ≤ D₁ = 2Σw_k|c_k|x_k. Every t is within h/2 of a grid point, so m ≥ min lo − D₁h/2 ✓.
- *All-g.* Hermitian Toeplitz LDL* in ball arithmetic. Pivots are taken as the real part of an enclosure of a real number (sound); all pivots positive ⇒ T − μI ≻ 0 ✓.
- The data are exact rationals. η ≤ 4939/10000 < 0.4939901 ✓, and the density is ρ exactly.
- **Reproduction:** W_s 2b3373c4; W_m c43911ac / 33617391 / 2cb20701 / 1a943c96; W_g aff26983; e5w 04f63d9c. All are byte-identical.

**Independent check of the conventions** (bb_lemmaP_check.py). For W_s's rationalised data, I compared Lemma P's trig sum with a direct sum of 2k_η(γ − t) and k_0(γ − t) over 4·10⁵ periods, using the closed form k_η = Re[F(η+iv) + F(−η+iv)] with F(a) = (e^{aB} − 1 − aB)/(a²B). The values agree to within 2.1·10⁻⁶ (the truncation level) at t = 0, 0.37, 1.1 and 2.0, where m = 170.35, 2.23, 1.34 and 16.79.

**Scope (a): what the witnesses defeat.**
- W_s's m ranges from 1.15 to about 170. P2's batch certifies more than positivity: it gives per-point floors 0.1·lo(t_i), which follow ζ's own m.
- The witnesses defeat hypotheses of the form "m ≥ c on the window" (c ≤ 1.15 for W_s, ≤ 0.72 for W_m) and "Q ≥ μ‖g‖²". That is exactly what M3-iso uses (H: m > 0), so the no-go applies to M3-iso-type theorems.
- A theorem consuming the full certified floor function is between positivity and equality. W_s is not shown to satisfy it.
- Say so in §3.3.

**Scope (b): which tests are covered.**
- The no-go "cannot beat MTY" is certified for P2's slices: single X (W_s), or the four X jointly (W_m).
- For all-g at X = 10⁷ it is certified only up to 0.234 (W_g). §0.2 ("NG2 proves that no positivity argument at X ≤ 10⁷ can improve on it") and §6 ("none can (NG1, NG2)") should say "no slice-based argument", or else cite the open interval.
- §3.5 and the §6 table already state it correctly.

**The embedding SKETCH (O-Y2.2).**
- The |k_η(v)| ≤ TV(φ′)/v² ≤ 2000/v² estimate is plausible. The jumps of φ′ at ±B are about cosh(7.96)/16.1 ≈ 89, and the variation in between is about 1.4·10³.
- The tail bound ≲ 7·10⁴/R′ and the density-drift term R′²/(4πT₀) ≈ 0.008 check out.
- Writing it with Arb tails, as Y2 offers, would make NG2 a global statement. That is recommended before NG2 is cited outside the team.

## 3. Theorem S and Lemma R

**Theorem S.** T = VJV* with V an M × N Vandermonde matrix and M ≥ N.
- With distinct nodes, V* is onto, so choosing y with y*Jy < 0 gives a negative direction. Full-rank congruence preserves inertia, so ν₋ = p ✓.
- ⌊Bℓ/2π⌋ + 1 ≥ Bℓ/2π ≥ ρℓ = N once B ≥ 2πρ = log(t/2π) ✓. At 10¹³ that is X ≥ 1.59·10¹² ✓.

**Lemma R.**
- Newton's identities give a_1, …, a_K.
- e^{iφ} = a_{N/2+1}/conj(a_{N/2−1}). This needs K ≥ N/2 + 1 and a_{N/2−1} ≠ 0.
- Then a_j = e^{iφ}conj(a_{N−j}) for every j > K, because N − j < N − K ≤ N/2 − 1 ≤ K ✓.
- N must be even. An odd n_on gives odd N; state that variant.

## 4. FLINT counts (cross-check)

θ(T)/π + 1 (mpmath):
- 43 124 192 297 101.94 at 10¹³;
- …297 302.31 at 10¹³ + 44.81;
- …301 573.51 at 10¹³ + 1000.

FLINT's counts are …297 102, …297 302 and …301 573, so S(T) ∈ (−0.52, 0.07). The window count 4 471 agrees with the density 4 471.57 ✓. The probe remains FLINT-trust and not load-bearing.

## Nits

- **N-1.** §0.1 / §3.2 / B-wall: qualify "equality data" (§1).
- **N-2.** §0.2 and §6: the "no positivity argument … none can" sentences overreach for all-g (§2 (b)).
- **N-3.** §3.3: say that the witnesses meet threshold hypotheses, not P2's pointwise floors (§2 (a)).
- **N-4.** §3.1: E_out is 0.0189, not ≤ 10⁻².
- **N-5.** Lemma R: state N even, or give the odd-N form.
- **N-6.** Carry the O-Y2.2 W_g scoping to every W_g use (see the table).
- **N-7.** §8b.1: the 3000 CPU-h box cost is an extrapolation (likely a lower bound), not a measurement. §8b.2: the cost comparison
  is heuristic.

## bb's files (scratch directory y2/)

| file | md5 |
|---|---|
| out/ (6 certificate JSONs + e5w), byte-identical to Y2/out | as in Y2 §10 |
| bb_lemmaP_check.py (Lemma P vs direct sum) | 1295bbd64c74ed81e4cffd309645530c |
| scripts/run.sh (re-run driver) | b20392f021bb04e49d716cf711a917e0 |
| y2box/run_box.py (DH, EP5 and ζ-10⁶ box re-run; arb_fakes copy a6832037) | d03c0b3eef6c70e06e5c0bf31b9260ae |

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

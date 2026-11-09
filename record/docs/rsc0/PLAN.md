# RSC0 Phase 1: the Riemann-Siegel C0 remainder constant, read from the kernel proofs

RSC0 engineering agent, 2026-10-15. Working copy read: `[Arda checkout]` (branch wall3/telperion-certs at 2e897286c; the
RS files are byte-identical to origin/main 7e8b70fbc, `git log HEAD..origin/main` touches no `RS*` file). Nothing edited outside
`rsc0/`. conjecture1_proved = False throughout: this is finite-height verification engineering; nothing here bears on RH.

Labels. PROVED = kernel-checked statement in the checkout, read line by line. COMPUTED = my mpmath numerics
(`out/rsc0_numerics.py`, `out/rsc0_numerics2.py`, logs and JSON beside them; untrusted, design only). CITED-READ = a document read in
this session. FROM MEMORY = recalled, then marked how it was checked. Inputs incorporated: the brief; the contrarian scoping note
(`C0_CONSTANT_SCOPING_2026-10-15.md`, "contrarian scoping note 2026-10-15, COMPUTED by hand"); bb's Tier-0 verification and the
:819-823 pointer (lead's message); T's Tier-0 check (`T_tier0_check.md`); the contrarian's Tier-0 skeleton (`TIER0_SKELETON_2026-10-15.md`).

## 0. One-screen verdict

* The proved a-form constants are 2/5 (t >= 10000) and 13/20 (t >= 509); the t-forms 2 and 13/5 are those times (2 pi)^{3/4} <= 4,
  and the "2" carries a further 25% rounding (0.4 x 4 = 1.6 <= 2 at RS_B3Bound.lean:824). Exact t-constants: 1.5874 and 2.5796.
  (PROVED, read; COMPUTED for the decimals. The contrarian's 3.963 / 1.585 should read 3.9686 / 1.587.)
* 90% of the constant is one lemma chain, `norm_E1_integrand_near -> norm_rsE1_le -> E1_const_le` (0.36 of 0.40). Inside it the
  inflation is, in order: the triangle inequality between the two leading terms of the amplitude, whose signs are OPPOSITE along
  the steepest-descent line (|1 - 8 pi v^2/3| was bounded by 1 + 8 pi v^2/3: factor 1.75), the log-Taylor cubic coefficient 2/3 for
  the true 1/3 (factor 1.25), the Gaussian weakened from e^{-4 pi v^2} to e^{-10 v^2} plus prefactor rounding (factor 1.26), and
  budget rounding (1.08). Product 2.97 = 0.18 / 0.0606. (COMPUTED from the Lean text; section 2.)
* Tier 1 (same architecture, elementary edits, no new mathematics) reaches a-form 3/20 at t >= 10000, i.e. **(3/5) t^{-3/4}**
  (3.3x below 2, 2.6x below the exact 1.587), and a-form 21/100 at the seam, i.e. **(21/25) t^{-3/4}** (3.1x below 13/5). Both
  clear the Phase 2 thresholds (c' <= 1 and c' <= 1.3). The contrarian's Tier-1 estimate (~0.12 a-form, ~0.5 t^{-3/4}) is
  confirmed in kind and slightly optimistic in size: 0.147 a-form, 0.595 t^{-3/4}. (COMPUTED as the inequalities would be proved;
  section 3.)
* Hard floors. ANY bound of the shape |2 Re(e^{i phi} rsE1)| <= 2|rsE1| cannot go below 2 max_p |F(p)| = 0.0763 a-form =
  **0.303 t^{-3/4}** (F = the exact 1/a coefficient of rsE1; the maximum is at p -> 0, where NO odd/even cancellation exists). Only a
  phase-aware bound (Gabcke's) goes lower; its floor is max_p |C1(p)| = |C1(0)| = 0.0306 a-form = 0.121 t^{-3/4} [bb R1; this
  ledger first read 0.0301 / 0.120 at p = 0.001], and C1(p) =
  2 Re(e^{-i pi/8} F(p)) = -Psi'''(p)/(96 pi^2) to five digits at 18 points (COMPUTED; this identifies the "second-order saddle
  analysis" exactly). So the contrarian's "0.30" is also the floor of Tier 1's architecture, not just a mesh-floor marker.
* Payoff by T's law (delta* ∝ sqrt(c)): with 3/5 above 10^4 the template is margin-bound only below t ~ 1.2e4 (floor-crossing);
  with 21/25 at the seam heights delta*(<1e4) = 0.030 vs floor 0.016-0.018, still margin-bound there. Per-band refusal probability
  at the H11K height falls from ~0.5 (as emitted) to ~0.07 (SHARP-THRESHOLD figure, scaled from the contrarian's table; bb R2).
  T's scatter-calibrated law (CITED-READ, T_tier0_check.md §7 and its corrected §8): with 21/25 below 10^4 and 3/5 above, 0.124 at
  the H11K height (§8: 0.119); if the whole band is at 3/5, which the Phase 2 threshold t >= 4250 delivers, ≈ 0.035 (the 1.2e4 row;
  §8: 0.030); 0.018 at 5e4 (§8: 0.014). T's §8 (bb T1-3) adds that all GUE-density per-band figures likely over-predict ≈ 1.9x
  (empirical small-gap density: 0.053 ± 0.032 at H11K under Tier 1).
* Phase 2 GO (section 8). Tier 0 is written up separately (section 9) and NOT executed. Tier 2 is out of scope (section 10).

## 1. Proof architecture (PROVED, read end to end)

Vocabulary (RS_B3.lean:41-67). a = rsAlpha t = sqrt(t/2pi); N = rsNn t = floor a; p = rsFrac t = a - N; rsThetaMain t = the Stirling
main term; rsPsi p = cos(2 pi (p^2 - p - 1/16)) / cos(2 pi p); rsRem t = -lineUp (N + 1/2) (rsG x x^{-(1/2+it)}), the EXACT remainder
integral of B2; rsPhi a w = e^{2 pi i a w - pi i w^2} (1 + w/a)^{-(1/2 + 2 pi a^2 i)} (saddle amplitude); rsE1 a p = lineUp 0 (e^{2 pi i w^2}
/ rsD(p+w) (rsPhi a w - 1)); rsJ p = lineUp 0 (e^{2 pi i w^2}/rsD(p+w)) (RS_C0.lean:95); rsD x = e^{i pi x} - e^{-i pi x} = 2i sin(pi x)
(RS_Kernel.lean:46); lineUp c F = int F(c + v(1+i)) (1+i) dv (RS_Strip.lean:164).

The chain for `rs_remainder_C0` (RS_B3Bound.lean:813) is:

1. `rs_remainder_exact` (RS_B3.lean:260): the EXACT identity, for t > 0, 0 < p, cos 2 pi p != 0, any real phi, delta = phi - thetaMain:
   2 Re(e^{i phi} rsRem t) - (-1)^{N+1} a^{-1/2} Psi(p) = (-1)^{N+1} a^{-1/2} [ 2 Re(e^{-i pi/8}(e^{i delta} - 1) rsJ p) + 2 Re(e^{i(delta - pi/8)} rsE1 a p) ].
   Built from `rsRem_factor` (:162; line moved to the saddle, stationary phase factored), `rs_phase` (:218) and `rsJ_C0` (RS_C0.lean:398,
   2 Re(e^{-i pi/8} rsJ p) = Psi(p); verified numerically to 1e-21 at four p, COMPUTED). No constant enters here.
2. Phase term: |2 Re(e^{-i pi/8}(e^{i delta}-1) rsJ)| <= 2 |delta| |rsJ| <= 2 |delta| 4, with `norm_rsJ_le` (:421, |rsJ p| <= 4 uniformly in p,
   by shifting the contour to the midline Re w - Im w = 1/2 - p where |rsD| >= 2, `two_le_norm_rsD_midline` :345) and
   |e^{i delta} - 1| <= |delta| (Mathlib). Then |delta| <= 1/t = 1/(2 pi a^2) gives 8 |delta| <= 4/(pi a^2) <= (1/25)/a for a >= 39 (:761-767).
3. Error integral: |2 Re(e^{...} rsE1)| <= 2 |rsE1| <= 2 (9/50)/a, with
   * `norm_rsPhi_sub_one_le` (:105): for |w| <= a/2, |rsPhi a w - 1| <= eps e^{eps}, eps = |w|/(2a) + |w|^2/(2a^2) + (4 pi/3)|w|^3/a,
     from rsPhi = exp(E) with E = -2 pi i a^2 (log(1+u) - u + u^2/2) - (1/2) log(1+u), u = w/a (`rsPhi_eq_exp` :95), Mathlib's
     `norm_log_sub_logTaylor_le 2` (cubic remainder |u|^3 (1-|u|)^{-1}/3, the (1-|u|)^{-1} <= 2 at :113 giving the 2/3 and hence
     the 4 pi/3 in eps), `norm_log_one_add_le`, and |e^{E} - 1| <= |E| e^{|E|} (`norm_exp_sub_sum_le_norm_mul_exp E 1`, :154).
   * `norm_E1_integrand_near` (:483; |v| <= a/9, a >= 39): on w = v(1+i), |e^{2 pi i w^2}| = e^{-4 pi v^2}, |rsD(p+w)| >= 2 pi |v|
     (`norm_rsD_ge_two_pi_im` :83, from `norm_rsD_ge` RS_Kernel.lean:160, |rsD x| >= 2 sinh(pi |Im x|); this is the only place p
     enters and it is uniform in p), eps <= |w| (51/100 + 17/2 v^2)/a (:508), eps <= 5/2 v^2 + 1/10000 (:523), so the integrand is
     <= e^{1/10000}/(pi a) (51/100 + 17/2 v^2) e^{-(4 pi - 5/2) v^2} <= ... e^{-10 v^2} (:550-569: the Gaussian weakened).
   * `norm_E1_integrand_far` (:572; |v| >= a/9): |e^{2 pi i w^2} rsPhi| <= 2 e^{-pi v^2} (`norm_gauss_rsPhi_le` :263, from the
     derivative-sign lemma `saddle_arg_le` :217: the saddle is a global maximum on the line), |rsD| >= 1, giving 5 e^{-pi a^2/162} e^{-pi v^2/2}.
   * `norm_rsE1_le` (:609): integrates the two pointwise bounds (Gaussian moments `integral_gaussian`, `integral_sq_mul_exp_neg_mul_sq` :60).
   * `E1_const_le` (:659): numerics, right side <= 17/100/a + 1/100/a = 9/50/a (pi bounds `pi_gt_d2`/`pi_lt_d6`, e^{1/10000} <= 10000/9999,
     sqrt(pi/10) <= 0.5606, e^{-x} <= 120/x^5 at x >= 29).
4. Budget (`rs_remainder_C0_alpha` :727, calc :772-784): a^{-1/2} [2(|delta| 4) + 2(9/50)/a] <= a^{-1/2} (1/25 + 18/50)/a = (2/5) a^{-3/2}.
5. Conversion (`rs_remainder_C0` :813, :819-824): a^{-3/2} = (2 pi)^{3/4} t^{-3/4} (`rsAlpha_rpow_neg_three_halves` :792), (2 pi)^{3/4} <= 4
   (`two_pi_rpow_three_quarters_le` :800, from (2 pi)^3 <= (63/10)^3 <= 4^4), then 2/5 * 4 = 1.6 <= 2 by `nlinarith` (:824). So the
   t-constant 2 is (2/5)(2 pi)^{3/4} = 1.5874 rounded twice (to 1.6, then to 2). Confirms bb's pointer and the contrarian's reading.

The seam (RSSeam_B3Bound.lean) is the same chain re-run at a >= 9: split at |v| = a/3 (:42), eps <= |w|(13/25 + 17/4 |w|^2)/a (:67),
eps <= 27/5 v^2 + 1/600 (:82), Gaussian weakened to e^{-7 v^2} (:129), far bound 5 e^{-pi a^2/18} e^{-pi v^2/2} (:134), |rsE1| <= (49/200 +
1/200)/a = 1/4/a (:221), phase 4/(pi a^2) <= (3/20)/a for a >= 9 (:323), budget 2(1/4) + 3/20 = 13/20 (:340-343), t-form 13/5 (:352-363).
`rs_Z_C0` (RS_Bridge.lean:46) and `rs_Z_C0_seam` (RSSeam_Bridge.lean:41) discharge the phase hypothesis with the island's theta branch
(`ThetaConverge.convergence_obligation`, `ZeroSignDecomp.gamma_r_polar_t`, `RSDesignTheta.theta_sub_thetaMain`: |phi - thetaMain| <= 1/t
for every t > 0, RSTheta.lean:461) and B2's `completed_re_eq_rs_cos` (RS_B2.lean:438); they carry the constants 2 and 13/5 verbatim.

Consumers (read): RS4_Z.lean:43 uses `rs_Z_C0` (lane B4 checker, floor 10000, margin fixed at 2/1000 via `tpow_le` :26); RS5_Z.lean:45 uses
`rs_Z_C0_seam` (13/5 at every height >= 509); the 13/5 is hard-coded as integer tests `PosOK`/`NegOK` in RS5_Eval.lean:114/:117
(`13 * E * one < 5 * zlo`, `5 * zhi < -(13 * E * one)`), decided per `Sample` in `sampleOK` :140 and chained in `bandOK` :154; RS5_Z.lean:97-121
(`posOK_real`, `negOK_real`) turn them into the real inequality against (13/5) E/2^P; `tpow_le_margin` :53 turns `MarginOK` (E^4 tn^3 >=
one^4 (2^tq)^3, :111) into t^{-3/4} <= E/2^P. The emitter research/h11k/emit5h.py computes E at :61-66 and applies the same test at :127.
Correction to bb's note: `rs_Z_C0` is NOT unused outside RS_Bridge.lean; RS4_Z.lean:43 consumes it (the B4 lane). RS5's checker (`check5`)
only certifies 509 <= t (RS5_Eval.lean:41), so a per-height constant needs a decided height test (section 9).

## 2. Slack ledger (per inequality; constants are coefficients of a^{-3/2}, i.e. a-form; t-form = a-form x 3.9686)

### 2.1 Where the current 0.40 (t >= 10000) comes from (COMPUTED from the Lean text)

| step | lemma, line | current contribution | exact value of the same expression | proposed | floor of the architecture |
|---|---|---|---|---|---|
| phase: 2 (e^{i delta}-1) rsJ | `norm_rsJ_le` :421 (|rsJ| <= 4), budget :761 | 1/25 = 0.040 | 8|delta| <= 4/(pi a^2): 0.0327/a at a = 39, 0.0319 at a = 39.89 | |rsJ| <= 4/5 by completing the square on the midline (section 3.2) -> 4/(5 pi a^2) <= 0.0065/a, budget 7/1000 | |rsJ| <= 0.50 (sup over p, COMPUTED) -> 0.0041 |
| E1 near, first moment | `norm_E1_integrand_near` :486 -> `norm_rsE1_le` :610 | 2 x 0.0910 | — | — | — |
| E1 near, second moment | same, :611 | 2 x 0.0758 | — | — | — |
| E1 near total | `E1_const_le` :674-685 (17/100) | 2 x 0.17 = 0.34 | 2 x 0.16683 | 2 x 0.0679 -> 2 x 7/100 = 0.14 (section 3) | 2 x 0.0606 (p-uniform pointwise, 2 pi|v|); 2 x 0.0579 (2 sinh pi|v|); 2 x 0.0424 (exact p); 2 x 0.0382 = 0.0763 (any |rsE1| bound) |
| E1 far | `norm_E1_integrand_far` :572, `E1_const_le` :686-713 (1/100) | 2 x 0.01 = 0.02 | 2 x 1.1e-12 | 2 x 1/1000 (e^{-x} <= 720/x^6 at x >= 29) | 0 |
| a-form total | :778-781 | 2/5 = 0.40 | 0.3663 | 3/20 = 0.15 | 0.0763 (abs-value) / 0.0306 (phase-aware; bb R1) |
| a -> t | :800, :822-824 | x 4, then 1.6 -> 2 | x 3.9686 | x 4 (3/20 x 4 = 3/5 exactly) | — |
| t-form | :813 | 2 | 1.5874 | 3/5 = 0.600 (exact 0.5953) | 0.303 / 0.121 |

Decomposition of the near-term inflation 0.18 vs 0.0606 (per 1/a, |rsE1|), COMPUTED: exact |1 - x| with x = 8 pi v^2/3 -> 0.06058;
replacing |1 - x| by 1 + x (the triangle inequality between the linear and cubic terms of E_1, which is what `eps` does) -> 0.10610
(x1.752); doubling the cubic coefficient (Mathlib's (1-|u|)^{-1} <= 2 at :113-114, giving 4 pi/3 for 2 pi/3) -> 0.13263 (x1.250);
weakening the Gaussian to e^{-10 v^2}, the prefactor (51/100 + 17/2 v^2) and e^{1/10000} -> 0.16683 (x1.258); budget rounding -> 0.18
(x1.079). The claimed odd-cubic cancellation (contrarian (iii)) is a different, smaller effect: it exists for p near 1/2 and vanishes
as p -> 0, where |F(p)| is maximal (section 2.3). The dominant loss is the sign structure of E_1 on the line, not oddness.

### 2.2 The seam (t >= 509), same ledger

| step | current | exact | proposed | note |
|---|---|---|---|---|
| phase (:323, 3/20) | 0.15 | 4/(pi 9) = 0.1415 | 4/(5 pi 9) = 0.0283 -> 3/100 | |rsJ| <= 4/5 |
| E1 near (:236-247, 49/200) | 2 x 0.245 | 2 x 0.24076 | 2 x 0.0882 -> 2 x 9/100 | section 3.4 |
| E1 far (:248-275, 1/200) | 2 x 0.005 | 2 x 5.1e-6 | 2 x 3/1000 | e^{-x} <= 8!/x^8 at x >= 14 gives 302400/14^7 = 0.00287 |
| a-form | 13/20 = 0.65 | 0.6230 | 21/100 = 0.21 | |
| t-form | 13/5 = 2.6 | 2.5796 | 21/25 = 0.84 (exact 0.8334) | |

### 2.3 The two floors (COMPUTED; they bound every future tier)

rsE1 a p = F(p)/a + O(1/a^2) with F(p) = -(1/2) int e^{2 pi i w^2} (w + 4 pi i w^3/3)/rsD(p+w) dw along w = v(1+i). Numerically a |rsE1 a p|
is a-independent to four digits already at a = 9 (max_p = 0.03818 at a = 9, 0.03817 at a = 39.9 and 126.2), so the O(1/a^2) terms are
invisible at these heights. max_p |F(p)| = 0.03817, attained as p -> 0 or 1. Hence:

* Absolute-value architecture (bound |2 Re(e^{i theta} rsE1)| by 2|rsE1|, which is what every lemma in the chain does): floor
  2 x 0.03817 = 0.0763 a-form = 0.303 t^{-3/4}. The current 0.40 is 5.2x this floor; Tier 1's 0.15 is 2.0x it.
* Pointwise-then-integrate with a p-uniform denominator (|rsD| >= 2 sinh pi|v|, resp. 2 pi|v|): floor 2 x 0.0579 = 0.116 (resp. 2 x 0.0606 =
  0.121) plus phase; Tier 1's 0.14 for the E1 part is 1.16x the 2 pi|v| floor. The exact-p triangle integral is 2 x 0.0424 = 0.085.
* Phase-aware architecture: C1(p) := 2 Re(e^{-i pi/8} F(p)) equals Gabcke's C1 = -Psi'''(p)/(96 pi^2) (FROM MEMORY for the formula;
  COMPUTED agreement to five digits at 18 points, e.g. p = 0.001: -0.03014 both; p = 0.25: +0.01042 both). max_p |C1| = |C1(0)| = 0.0306 a-form =
  0.121 t^{-3/4} [bb R1, 40-digit mpmath: C1(0) = -0.030597, C1(1 - p) = -C1(p), the sup sits at the endpoints; this ledger's first
  figure 0.0301 / 0.1196 was the p = 0.001 value]: this is the asymptotic content of Gabcke's 0.127 (t >= 200). The ledger's measured worst 0.104 t^{-3/4} on [10000,
  11450] (CITED-READ, ANDURIL_RIEMANN_SIEGEL l. 19) is consistent (40 samples miss p -> 0 slightly); the "~0.02 t^{-3/4}" of l. 117 is the
  typical, not the worst, size. Nothing below 0.12 t^{-3/4} is provable by any method without the a^{-5/2} term (Gabcke's K = 1).

## 3. The proposed chain (Tier 1): every step elementary, no new mathematics

### 3.1 Pointwise amplitude bound (replaces the use of `norm_rsPhi_sub_one_le` in the near zone)

With u = w/a, E := -2 pi i a^2 (log(1+u) - u + u^2/2) - (1/2) log(1+u) (`rsPhi_eq_exp`), write E = E_1 + E_2,
  E_1 := -2 pi i a^2 u^3/3 - u/2 = -2 pi i w^3/(3a) - w/(2a),
  E_2 := -2 pi i a^2 (log(1+u) - u + u^2/2 - u^3/3) - (1/2)(log(1+u) - u).
On the line w = v(1+i): w^3 = v^3 (1+i)^3 = -2 v^3 (1 - i), so E_1 = -(1+i) (v/(2a)) (1 - 8 pi v^2/3) and
  |E_1| = sqrt2 |v| |1 - 8 pi v^2/3| / (2a)        (exact; a polynomial identity, `norm_mul`, `norm_one_add_I`).
Mathlib `norm_log_sub_logTaylor_le 3` and `norm_log_one_add_sub_self_le` with (1-|u|)^{-1} <= 2 (|u| <= 1/2) give
  |E_2| <= pi |w|^4/a^2 + |w|^2/(2a^2) = 4 pi v^4/a^2 + v^2/a^2.
Mathlib `norm_exp_sub_sum_le_norm_mul_exp E 3`: |e^E - 1 - E - E^2/2| <= |E|^3 e^{|E|}. Hence
  |rsPhi a w - 1| <= |E_1| + |E_2| + |E|^2/2 + |E|^3 e^{|E|},   |E| <= eps (the existing eps; `hεb` of :123 is exactly ‖E‖ <= eps),
and the existing `hε2` (eps <= 5/2 v^2 + 1/10000 for |v| <= a/9, a >= 39; 27/5 v^2 + 1/600 at the seam) is used ONLY on the cubic
remainder, so the main term keeps the full Gaussian e^{-4 pi v^2}.

### 3.2 The four pieces of |rsE1| (near zone), with |rsD(p+w)| >= 2 pi |v| and |dw| = sqrt2 dv, integrated over R

* Main: (1/(2 pi a)) int e^{-4 pi v^2} |1 - 8 pi v^2/3| dv. Exact value 0.06058/a (no closed form: an erfc). Polynomial majorant with
  closed-form Gaussian moments: |1 - x| <= 1 - x + (5/8)(x - 1/5)^2 for all x >= 0 (two cases, `nlinarith`), x = 8 pi v^2/3; then
  int e^{-4 pi v^2} (41/40 - (10 pi/3) v^2 + (40 pi^2/9) v^4) dv = 41/80 - 10/48 + 40 x 3/(9 x 128) = 49/120, main <= 49/(240 pi)/a =
  0.06499/a. An LP over polynomial majorants up to degree 4 gives 0.06497 (COMPUTED): the quadratic is optimal; the only way below
  0.065 is the exact piecewise integral with a Gaussian-tail estimate (0.0612, needs half-line integrals; deferred, section 7).
  Needs the fourth moment int v^4 e^{-b v^2} = (3 sqrt pi/4) b^{-5/2} (from `integral_rpow_mul_exp_neg_mul_rpow`, as :47-58 does for v^2).
* E_2 part: (sqrt2/(2 pi a^2)) int e^{-4 pi v^2} (4 pi |v|^3 + |v|) dv = sqrt2/(4 pi^2 a^2) = 0.03582/a^2 (odd absolute moments
  int |v| e^{-bv^2} = 1/b, int |v|^3 e^{-bv^2} = 1/b^2). At a >= 39: <= 0.00092/a; at a >= 9: <= 0.00398/a.
* Second order S_2: (sqrt2/(4 pi)) int e^{-4 pi v^2} eps^2/|v| dv, eps = sqrt2|v|/(2a) + v^2/a^2 + (8 sqrt2 pi/3)|v|^3/a: a polynomial in
  |v| of degree 5 over a^2: 0.00084/a at a = 39, 0.00371/a at a = 9 (COMPUTED, Lean form).
* Third order S_3: e^{1/10000} (sqrt2/(2 pi)) int e^{-10 v^2} eps^3/|v| dv (resp. e^{1/600}, e^{-7 v^2}): 0.00015/a at a = 39,
  0.0125/a at a = 9 (COMPUTED with the weakened Gaussian exactly as Lean would have it). Needs moments |v|^k e^{-bv^2}, k = 2..8:
  one general lemma int_R |v|^k e^{-bv^2} = Gamma((k+1)/2) b^{-(k+1)/2} (checked against quadrature for k = 1..8, COMPUTED) plus
  Gamma values at half-integers (`Real.Gamma_add_one`, `Gamma_one_half_eq`, `Gamma_nat_eq_factorial`).
* Far zone: `norm_E1_integrand_far` unchanged; its integral 5 e^{-pi a^2/162} sqrt2 is bounded by 1/1000/a via e^{-x} <= 720/x^6 at
  x >= 29 (true size 7e-24); seam 3/1000/a via the existing 8!/x^8 route (true 3e-11).

Totals (per 1/a): t >= 10000: 0.06499 + 0.00092 + 0.00084 + 0.00015 + 0.001 = 0.0679 -> budget 7/100. Seam: 0.06499 + 0.00398 +
0.00371 + 0.0125 + 0.003 = 0.0882 -> budget 9/100 (2% headroom; fallback 19/200 -> a-form 11/50, t-form 22/25). [bb R3: the seam
a-form budget 2 (9/100) + 3/100 = 21/100 has ZERO headroom at the budget level; the 2% lives inside the 9/100 piece. As built
(§12) that piece is bounded by 0.0821, so 9% headroom.]

### 3.3 Phase term

`norm_rsJ_le` bounds e^{-4 pi (c+v) v} by e^2 e^{-2 pi v^2} (:440-445), giving sqrt2/2 x e^2 x sqrt(1/2) = 3.69 -> 4. Completing the
square, -4 pi (c+v) v = pi c^2 - 4 pi (v + c/2)^2, and int e^{-4 pi (v + c/2)^2} dv = 1/2 (`integral_add_right_eq_self`, `integral_gaussian`),
so |rsJ p| <= (sqrt2/4) e^{pi c^2} <= (sqrt2/4) e^{pi/4} = 0.7754 (sup_p |rsJ| = 0.50, COMPUTED). Lean: e^{pi/4} = (e^{pi/64})^16 <=
(1/(1 - pi/64))^16 <= (64/60.8584)^16 = 2.2375 (`exp_bound_div_one_sub_of_interval'`, `pi_lt_d4`, `norm_num`), so |rsJ| <= 0.7911 <= 4/5.
Then 2 |delta| (4/5) <= (8/5)/(2 pi a^2) = 4/(5 pi a^2): 0.00653/a at a >= 39 (budget 7/1000), 0.02829/a at a >= 9 (budget 3/100).

### 3.4 Statements to add (new theorems; nothing existing is edited)

* `RSInt.norm_rsJ_le'` : |rsJ p| <= 4/5. (0 < p < 1)
* `RSInt.norm_rsPhi_sub_one_le'` : |rsPhi a w - 1| <= |E_1| + |E_2|-bound + eps^2/2 + eps^3 e^{eps}, |w| <= a/2.
* `RSInt.norm_E1_integrand_near'` (a >= 39, |v| <= a/9) and `RSSeam.norm_E1_integrand_near'` (a >= 9, |v| <= a/3): the pointwise bound of 3.2.
* `RSInt.norm_rsE1_le'`, `RSInt.E1_const_le'` : |rsE1 a p| <= (7/100)/a for a >= 39; seam versions (9/100)/a for a >= 9.
* `RSInt.rs_remainder_C0_alpha'` : ... <= (3/20) a^{-3/2} (t >= 10000); `RSInt.rs_remainder_C0'` : ... <= (3/5) t^{-3/4}.
* `RSSeam.rs_remainder_C0_alpha_seam'` : ... <= (21/100) a^{-3/2} (t >= 509); `RSSeam.rs_remainder_C0_seam'` : ... <= (21/25) t^{-3/4}.
* Corollaries re-deriving the existing statements from the new ones: `rs_remainder_C0_of_sharp` (<= 2 t^{-3/4}),
  `rs_remainder_C0_seam_of_sharp` (<= 13/5 t^{-3/4}); likewise at the Z level.
* Bridges `RSInt.rs_Z_C0'` (t >= 10000, 3/5) and `RSSeam.rs_Z_C0_seam'` (t >= 509, 21/25), proofs verbatim from RS_Bridge.lean:46-86 /
  RSSeam_Bridge.lean:41-81 with the new remainder lemma, plus `rs_Z_C0_seam_of_sharp` giving the old 13/5 statement.

Everything is Mathlib-elementary: Taylor remainders already in Mathlib, Gaussian moments via the Gamma integral already used at :47,
two polynomial inequalities, and numeric bounds on pi, e^{1/10000}, e^{pi/64}, sqrt. Estimated 900-1100 Lean lines across two new files.

## 4. What needs Gabcke's full analysis (out of scope)

Going below 0.303 t^{-3/4} requires bounding the REAL PART 2 Re(e^{i(delta - pi/8)} rsE1) with its phase, i.e. identifying the 1/a coefficient
F(p) exactly: 2 Re(e^{-i pi/8} F(p)) = -Psi'''(p)/(96 pi^2) (COMPUTED identity). The Lean route is clear but new: (i) differentiate `rsJ_C0`
three times in p (dominated convergence for the p-derivative of the Mordell integral; the dominating function is local in p because the
pole w = -p approaches the contour as p -> 0); (ii) integration by parts along the line, w e^{2 pi i w^2} = (4 pi i)^{-1} d/dw e^{2 pi i w^2},
expressing F(p) through rsJ'(p) and rsJ'''(p) (whole-line `integral_eq_zero_of_hasDerivAt_of_integrable`-type lemma plus Gaussian decay);
(iii) a sup bound |Psi'''(p)| <= 28.6 on (0,1) away from cos 2 pi p = 0, an explicit trigonometric inequality (the island's interval
tooling or a hand proof); (iv) the remainder rsE1 - F/a is then bounded by the pieces E_2, S_2, S_3 of section 3.2 (0.0023/a at a >= 39).
Result: a-form <= max|C1| + 0.0047 + 0.0065 = 0.041 -> about 0.16 t^{-3/4} at t >= 10000 (Gabcke's 0.127 holds from t >= 200 with
his finer second-order analysis). Estimate 1500-2500 lines, one to two weeks of agent time. This is the "second-order saddle analysis"
the contrarian names; the exact identity above is the thing to formalise. K = 1 (0.053 t^{-5/4}) would need the a^{-2} coefficient too.

## 5. Payoff per T's law (COMPUTED from `rs5_refusal.json` by-height fits; delta* ∝ sqrt(c), T's §6 and `T_tier0_check.md`)

delta* (median prefactor) by height bin, with the 1/64 mesh floor rho(t)/64 = 0.0183 (1e4), 0.0211 (3e4), 0.0223 (5e4), 0.0241 (1e5):

| c (t-form) | < 1e4 | 1-2e4 | 2-4e4 | 4-8e4 | margin-bound below t ~ |
|---|---|---|---|---|---|
| 13/5 as emitted | 0.0525 | 0.0345 | 0.0269 | 0.0213 | 5.2e4 (T: 5.1e4) |
| 2 (Tier 0a) | 0.0460 | 0.0303 | 0.0236 | 0.0187 | 3.9e4 (T: 3.7-4.1e4) |
| 1.587 (Tier 0b) | 0.0410 | 0.0269 | 0.0210 | 0.0166 | 3.0e4 (T: 2.9-3.4e4) |
| 0.84 (Tier 1 seam) | 0.0298 | 0.0196 | 0.0153 | 0.0121 | 1.6e4 |
| 0.60 (Tier 1, t >= 1e4) | 0.0252 | 0.0166 | 0.0129 | 0.0102 | 1.2e4 |
| 0.30 (abs-value floor) | 0.0178 | 0.0117 | 0.0091 | 0.0072 | 6.1e3 |
| 0.127 (Gabcke) | 0.0116 | 0.0076 | 0.0059 | 0.0047 | 2.7e3 |

The contrarian's 0.30 figure is verified: delta*(< 1e4 bin) = mesh(1e4) = 0.0183 at c = 0.317. (It coincides with the architecture floor
0.303 of section 2.3; a different fact, same number.) With Tier 1 the template is mesh-bound from t ~ 1.2e4 upward at the 1/64 mesh;
T's Tier-0 check (§4) shows the surviving refusals at t ~ 7e4 are mesh/enclosure-width questions (hw ~ 1.8e-4), not margin questions,
once c <= 1.587; under 0.6 the n = 95248 pair has true-max ratio 0.92 x 2.6/0.6 = 4.0 and grid ratio (hw = 2.1e-4) 0.47 x 4.33 = 2.0, i.e.
it PASSES at 1/64. Per-band refusal probability at the H11K height (contrarian's sharp-threshold table, scaled sqrt(0.6/0.5); a SHARP-THRESHOLD figure,
bb R2; T's scatter-calibrated values are in §0 and T_tier0_check.md §8): ~0.07
(as emitted 0.44 sharp / 0.51 with T's scatter). The seam constant 21/25 keeps t < 1e4 margin-bound (delta* 0.030 vs floor 0.016-0.018).

## 6. Migration path (statement shapes verified against the consumers)

1. New theorems only (section 3.4), in two new files: `RS_B3Sharp.lean` (imports `RS_B3Bound`; Mathlib-only chain) and
   `RS_BridgeSharp.lean` (imports `RS_Bridge`, `RSSeam_Bridge`, `RS_B3Sharp`). Old lemmas untouched; the corollaries
   `*_of_sharp` prove the old statements from the new, so `RS4_Z`, `RS5_Z`, the band chunks and the guards compile unchanged
   (they keep importing the old lemmas; nothing is re-pointed in this step).
2. A later, separate step (Tier 0 mechanics, section 9) adds per-height predicates `PosOK'/NegOK'` and glue lemmas using `rs_Z_C0'`
   (3/5, t >= 10000) and `rs_Z_C0_seam'` (21/25), and switches the emitter's test; existing certificates stay valid under the looser
   old predicate, no re-emission.
3. Guards: a new `RS_AxiomGuardSharp.lean` printing axioms of every new theorem; the existing `RS_AxiomGuardB3`/`RSSeam_AxiomGuard`
   counts are unchanged (nothing removed). Lakefile: the two new modules need `[[lean_lib]]` entries to be default targets; per the
   brief I do not change lakefile.toml in Phase 2 and compile with `lake env lean` (oleans written with `lean -o` for the import); the
   two append-only entries are the one follow-up for the landing PR.

## 7. Build cost (read: lean-toolchain, lakefile.toml, lake-manifest.json; sibling worktrees inspected)

* Toolchain `leanprover/lean4:v4.32.0` (installed in elan). Mathlib pin v4.32.0 = 81a5d257c8e410db227a6665ed08f64fea08e997; path
  dependency `zzl_core` (sibling island) with `ZeroFreeBridge`. Not changed.
* The working copy `[Arda checkout]` has NO `.lake` for the island. `[Arda checkout]` has a complete Mathlib build at the same
  pin (6.5 GB packages, `Mathlib.olean` present) and 38 island oleans (incl. ThetaConverge, ZeroSignDecomp_t14) but no `RS_*` olean.
  Plan: copy `.lake/packages` (6.9 GB) into the new worktree instead of `lake exe cache get`; then build.
* Modules that compile for `RS_B3Sharp`: RS_Strip (337 lines), RS_Kernel (940), RS_Mellin (594), RS_Fold (247), RS_Entire (377),
  RS_B2 (472), RS_C0 (512), RS_B3 (304), RS_B3Bound (826): 4609 lines of Mathlib-heavy analysis, estimated 20-45 min wall on this
  machine under one leanlock slot (FROM MEMORY of comparable island builds; the RS lane note records 8678 jobs for a full rebuild).
  For `RS_BridgeSharp`: additionally RSSeam_B3Bound, RSTheta (+ ThetaConverge, ThetaValue, ArctanTaylor, DlvpTheta),
  ZeroSignDecomp_t14 (+ XiLineZeros from zzl_core), RS_Bridge, RSSeam_Bridge: unknown, estimate 30-90 min more.
* Disk: 150 GB free now; +7 GB packages copy, +1-2 GB build. Stop rule: free < 40 GB.
* Each edit-compile cycle of a new file importing RS_B3Bound: 1-3 min (`lake env lean`).

## 8. Risks

1. Lean friction in the norm computation of E_1 and in the odd-moment integrals (|v|^k over R via Ioi + reflection); mitigated by
   copying the patterns at RS_B3Bound.lean:47-79 and :469-480.
2. Numeric headroom: 0.0679 vs 0.07 (3%) and 0.0882 vs 0.09 (2%). The Lean numerics use pi > 3.14 and pi < 3.1416, sqrt2 <= 1.4143,
   e^{1/10000} <= 10000/9999: each costs < 0.5%. Fallback for the seam: 19/200 -> 11/50 a-form -> 22/25 t-form.
3. Build time of the bridge closure (RSTheta, ZeroSignDecomp_t14, zzl_core) may exceed the session; the analytic file lands first,
   the bridge file is the second commit.
4. The far-zone lemma is reused verbatim, but its integral must be re-bounded to 1/1000 (not 1/100). The needed inequality is
   5 sqrt2 e^{-pi a^2/162} <= (1/1000)/a at a >= 39, i.e. <= 2.56e-5; the majorant e^{-x} <= 720/x^6 at x = pi a^2/162 >= 29 gives
   8.6e-6 [bb R4; the earlier "10800/29^5 = 5.3e-4" did not say what it bounded]. As built (§12) the split is |v| = a/3, the seam's
   far lemma is reused, and the bounds are 1/100000/a at a >= 26 (120/x^5, x >= 117) and 1/200/a at a >= 9 (8!/x^8, x >= 14).
4b. Seam budget at zero headroom (bb R3): 2 (9/100) + 3/100 = 21/100 exactly, so all slack must come from inside the 9/100 piece.
   As built: 0.0821 <= 0.09 and phase 0.0283 <= 0.03.
5. The constants proved are for `|phi - thetaMain| <= 1/t`; the bridge supplies exactly that (RSTheta.lean:461), so no interface change.
6. None of this changes any certificate, registry node or TOML; `AND_ladder_h11000_kernel` is not touched.
7. The ledger figures above are mpmath (untrusted); the Lean proof is the check. The floors in 2.3 are COMPUTED and cannot be
   kernel-checked without Tier 2; they are design guidance only.

## 9. Tier 0 one-page proposal (NOT executed; needs the auditor's read-back and the user's word)

What. Certify new bands with the per-height proved constant instead of the seam's 13/5 at every height. Sites (verified against
origin/main 7e8b70fbc; the RS files are identical in the working copy):
* Emitter: `telperion/research/h11k/emit5h.py` :61-66 `margin_E` (E/2^64 >= t^{-3/4} exactly), :127 `ok = (13 * E * o < 5 * lo) if pos else
  (5 * hi < -(13 * E * o))`, margin records :130/:133 (`13 / 5 * E / o`).
* Kernel predicates: `RS5_Eval.lean` :114 `PosOK` (`13 * E * one < 5 * zlo`), :117 `NegOK`, :140 `sampleOK`, :154 `bandOK` (chain of
  `sampleOK` + `ltH`), :111 `MarginOK`. Resolution of the bb/contrarian disagreement: the DEFINITIONS are in RS5_Eval.lean; RS5_Z.lean
  :97-121 are the sign lemmas (`posOK_real` :97, `negOK_real` :110) that USE them, cast at :100-104; the contrarian's addendum is right.
* Sign lemma glue: `RS5_Z.lean` :36-50 `rs5_Z_enclosure` calls `RSSeam.rs_Z_C0_seam` (:45); the per-height variant calls
  `RSInt.rs_Z_C0` (RS_Bridge.lean:46, t >= 10000, constant 2) or a new a-form bridge. `check5_sound` (RS5_Sound.lean:710) only yields
  509 <= t, so the variant needs a decided height test `10000 * 2^tq <= tn` per sample (as `RS4.Checks` has, RS5_Eval.lean:7).
* `rs_Z_C0` already has a consumer: RS4_Z.lean:43 (lane B4; margin fixed at 2/1000). bb's "no user outside RS_Bridge" is corrected.

Options for the constant k above 10000 (all mechanics identical: new `PosOK_k/NegOK_k` = `num * E * one < den * zlo`, `sampleOK'` branching
on the decided height test, `bandOK'`, a sign lemma per constant, `band_sound'` copies in RS5_Band, emitter :127 switched by height):
(0a) k = 2 via `rs_Z_C0` as it stands: margin / 1.30, delta* / 1.14. (0b) k = 159/100 via one lemma `(2 pi)^{3/4} <= 397/100` (from
(2 x 3.1416)^3 = 248.05 <= (397/100)^4 = 248.41, `Real.pi_lt_d4` exists at the pin, Bounds.lean:172) and a bridge `rs_Z_C0_159`:
margin / 1.64, delta* / 1.28 (T: crossover 2.9-3.4e4; pair 18859 passes; 87761/95248 become mesh-fixable in principle, 95248 only
if the enclosure half-width at t ~ 7e4 is below 1.3-1.8e-4). (0c) after Phase 2 lands: k = 3/5 above 10000 and 21/25 from 509,
`PosOK` tests `3 * E * one < 5 * zlo` and `21 * E * one < 25 * zlo`; margin / 4.3 and / 3.1; T's three refusals all pass at 1/64 (grid
ratios 0.47 -> 2.0, 0.44 -> 1.9, 0.91 -> 3.9 with hw = 2.1e-4). (0c) supersedes (0a)/(0b); the predicate and emitter work is the same.

What changes: new bands wholly above 10000 drop fewer samples; straddling bands certify per sample with the constant of each
sample's height. What does not change: every committed certificate (looser predicate remains sufficient; no re-emission, no sha or
registry change), every existing theorem and guard count, `AND_ladder_h11000_kernel`. Controls for the read-back (contrarian's list,
endorsed by bb): a knife-edge sample failing the 13/5 test and passing the new one, kernel-decided; the same sample with E
decremented rejected; a sample below 10000 refused by the height test; all existing chunks rebuilt unchanged; axiom guards at
[propext, Classical.choice, Quot.sound]. The hw lever (enclosure width, forge-set) the contrarian raises is a separate COMPUTED-side
question and is not verified here.

## 10. Tier 2 (recorded, out of scope)

Section 4. The named object is the second-order saddle expansion: F(p) exactly, through rsJ' and rsJ''' (derivatives of the Mordell
integral in p), with 2 Re(e^{-i pi/8} F) = -Psi'''/(96 pi^2); then |R| <= (|C1(p)| + O(1/a)) a^{-3/2}, about 0.16 t^{-3/4} at t >= 10000
with the section-3 remainder pieces, Gabcke-level (0.127 from t >= 200) with a finer treatment. Floor of any K = 0 bound: 0.121 t^{-3/4} (bb R1).

## 11. Confirmation of the contrarian's tier table (item (a) of the lead's instruction)

| claim | verdict |
|---|---|
| a^{-3/2} = 3.963 t^{-3/4}; 2/5 a-form = 1.585 | correct in kind; decimals are 3.9686 and 1.5874 (the author's own addendum already corrects this) |
| "2" is (2/5)(2 pi)^{3/4} rounded via (2 pi)^{3/4} <= 4 | confirmed at :819-824; note the extra rounding 1.6 -> 2 at :824 |
| seam 13/20 -> 13/5 | confirmed (:340-363); exact 2.5796 |
| Gabcke 0.032 a-form; measured 0.005 (~0.02) | confirmed; the ratio to the a-form constant is 12.5x (not 20x); 0.005 is typical, the worst-case is 0.030 a-form |
| budget :775-782 = 1/25 + 2 x 9/50; phase true 1.27/a^2 = 0.033/a at a = 39 | confirmed (4/pi = 1.273; 0.0327/a at a = 39) |
| inside E1: 0.091 + 0.076 + ~1e-12 = 0.167/a | confirmed (0.09100 + 0.07583 = 0.16683; far 1.1e-12) |
| (i) log-Taylor 2/3 for 1/3 | confirmed (:113-114, :134-140); worth a factor 1.25 on the integrated term |
| (ii) e^X paid for by surrendering e^{-(5/2)v^2}; prefactor | confirmed (:523-569); worth 1.26 together with the prefactor |
| (iii) the odd-cubic cancellation is what the true size needs | partly: the dominant inflation (1.75) is the opposite SIGNS of the linear and cubic terms along the line, exploitable elementarily; the odd/even cancellation is p-dependent and absent at p -> 0, where |F| peaks; the true size needs the PHASE (Re e^{-i pi/8} F), not oddness |
| careful absolute-value bound ~0.05/a; true ~0.0025/a | floors are 0.0606 (p-uniform), 0.0424 (exact p), 0.0382 (|F|); provable Tier 1: 0.07/a. The true worst |rsE1| is 0.038/a, not 0.0025/a (that is the typical remainder) |
| Tier 1 ~0.12 a-form, ~0.5 t^{-3/4}, days | confirmed in kind: 0.147 -> 3/20 a-form, 3/5 t^{-3/4}; seam 21/100, 21/25; about 1000 Lean lines |
| Tier 2 <= 0.127 toward 0.02 | <= ~0.16 at t >= 10000 by the route of section 4, 0.127 with Gabcke's finer analysis; "toward 0.02" is impossible for K = 0: the floor is 0.121 t^{-3/4} (max|C1| = |C1(0)|, bb R1) |
| Tier 0: /1.64, delta* /1.28; mesh-bound above ~4e4 | confirmed by T's check (2.9-3.4e4 for 1.587, 3.7-4.1e4 for 2) |
| 0.30 brings delta*(1e4) to the mesh floor | confirmed: c = 0.317 |

Phase 2 decision: GO (section 3 gives 3/5 and 21/25 with no new mathematics; both thresholds met).

## 12. Phase 2 as built (RSC0 engineering agent, Opus replacement, 2026-10-15; PROVED = kernel-checked in [Arda checkout])

Pre-edit copy of this file: `out/PLAN_pre_phase2.md` (md5 d2f6549ff9789153b38ba121f3ea2f9c, the version bb passed). This edit applies
bb's R1-R4 (§0, §2.1, §2.3, §3.2, §5, §8, §10, §11, each marked "bb R<n>") and adds this section. conjecture1_proved = False.

**Commit.** `3d84c47df` on `lean/rs-c0-sharper` (parent origin/main 7e8b70fbc), local only, no push. New files only, in
`telperion/examples/zeta_reflection/lean/`: `RS_B3Sharp.lean` (1184 lines), `RS_BridgeSharp.lean` (133), `RS_AxiomGuardSharp.lean`
(90). `git diff 7e8b70fbc --stat` touches no existing file; lakefile.toml unchanged. Landing follow-up: append-only `[[lean_lib]]`
entries for RS_B3Sharp and RS_BridgeSharp (default targets) and RS_AxiomGuardSharp (guard, not a default target).

**Build (all under `ARDA_LEAN_SLOTS=1 leanlock`).** Baseline closure `lake build RS_Bridge RSSeam_Bridge`: 8678 jobs,
exit 0 (`out/phase2/build_bridge.log`). New modules via `lake env lean -o .lake/rsc0_side/<M>.olean` (side directory on LEAN_PATH, not
lake's build dir): RS_B3Sharp exit 0, RS_BridgeSharp exit 0, no warnings (`out/phase2/compile_*.log`). `#print axioms` of all 71 new
theorems (`out/phase2/axioms_phase2.log`): every line `[propext, Classical.choice, Quot.sound]`; no sorry, no native_decide.
Disk: 141 GiB free before and after.

**Constants and thresholds achieved (PROVED).**

| statement | hypothesis | bound | was |
|---|---|---|---|
| `RSInt.rs_remainder_C0_alpha'` | t >= 4250 (a >= 26) | (3/20) a^{-3/2} | 2/5, t >= 10000 |
| `RSInt.rs_remainder_C0'` | t >= 4250 | (3/5) t^{-3/4} | 2, t >= 10000 |
| `RSSeam.rs_remainder_C0_alpha_seam'` | t >= 509 | (21/100) a^{-3/2} | 13/20 |
| `RSSeam.rs_remainder_C0_seam'` | t >= 509 | (21/25) t^{-3/4} | 13/5 |
| `RSInt.rs_Z_C0'` / `RSSeam.rs_Z_C0_seam'` | t >= 4250 / t >= 509 | (3/5) / (21/25) t^{-3/4}, same shape as rs_Z_C0 / rs_Z_C0_seam | 2 / 13/5 |
| `RSInt.norm_rsE1_le_main` / `norm_rsE1_le_seam'` | a >= 26 / a >= 9 | (7/100)/a / (9/100)/a (bounded sums 0.0689 / 0.0821) | 9/50 (a >= 39) / 1/4 |
| `RSInt.norm_rsJ_le'` | 0 < p < 1 | 4/5 (bounded value (sqrt2/4)(64/(64-3.1416))^16 = 0.7911) | 4 |

The old headline statements are re-derived from the new ones: `rs_remainder_C0_alpha_of_sharp` (2/5), `rs_remainder_C0_of_sharp` (2),
`rs_remainder_C0_alpha_seam_of_sharp` (13/20), `rs_remainder_C0_seam_of_sharp` (13/5), `rs_Z_C0_of_sharp`, `rs_Z_C0_seam_of_sharp`, each at
its old threshold. Exact t-constants of the new a-forms: (3/20)(2 pi)^{3/4} = 0.5953 and (21/100)(2 pi)^{3/4} = 0.8334 (COMPUTED).

**Threshold choice.** t >= 4250, i.e. a >= 26 (`rsAlpha_ge_26`: 2 x 3.1416 x 676 = 4247.4 <= 4250). It covers the Turing template from
7962.75 and the whole H11K band [7962.75, 11004] at 3/5. In this architecture, with the budget split 2 (7/100) + 1/100, the phase term
4/(5 pi a^2) <= (1/100)/a needs a >= 80/pi = 25.46 (t >= 4074), and the E1 piece is bounded by 0.0689/a at a >= 26 (1.6% headroom), so 26
is within 2% of the lowest threshold this split allows. Re-splitting (e.g. 69/1000 + 12/1000) would reach about a >= 24-25 (t ~ 3600-3900)
with under 0.5% headroom; going further needs a finer far/near split. Not pursued.

**The contrarian's three a-dependent numerics (for re-using the OLD chain at a >= 35.5), re-checked (COMPUTED, `out/phase2/`).**
(1) Old phase budget 8|delta| <= 4/(pi a^2) <= (1/25)/a needs pi a >= 100, a >= 31.83; at a = 35.5: 1.0103e-3 <= 1.1268e-3. Confirmed.
(2) Old far tail at a = 35.5: x = pi a^2/162 = 24.44, Lean-shaped 5 sqrt2 x 120/x^5 = 9.73e-5 (true 5 sqrt2 e^{-x} = 1.7e-10). Confirmed.
(3) Old `hε2` constant: NOT reproduced as stated. In RS_B3Bound.lean:526 the constant is the AM-GM term of n/(2a) <= n^2/2 + 1/(8a^2),
i.e. 0.125/a^2, which is 9.92e-5 <= 1/10000 at a = 35.5 (0.8% margin), not 0.152/a^2 = 1.21e-4. The contrarian's 0.152 matches a
different AM-GM weight. All three are moot for the proof as built: it does not reuse the a >= 39 near lemma. Its own a-dependent
constraints are the exponent bound |E1| + B <= (37/10) v^2 + 1/(2 a0^2) on |v| <= a/3 for a >= a0 >= 9 (`near_eta_le_sq`; coefficient
1/4 + 4 sqrt2 pi/9 + 4 pi/9 + 1/81 = 3.634 <= 3.7), the phase (a >= 25.46), and the far tails (1/100000/a at a >= 26, 1/200/a at a >= 9).

**As built versus §3 (design changes, all elementary).**
* One generic near-zone lemma `norm_E1_integrand_near'` for every 9 <= a0 <= a on |v| <= a/3 (instead of separate a/9 and a/3 lemmas).
  The far zone reuses `RSSeam.norm_E1_integrand_far` verbatim for both thresholds.
* |e^E - 1| <= |E| + |E|^2 e^{|E|} (Mathlib `norm_exp_sub_sum_le_norm_mul_exp E 2`) instead of the planned n = 3 split, with
  |E| <= |E1| + |E2| (the cubic coefficient halved, since |E1| <= (sqrt2/2)|v|(1 + 8 pi v^2/3)/a, plus |E2| <= (v^2 + 4 pi v^4)/a^2).
  The second-order term is |v| P0(|v|)^2 e^{-(4 pi - 37/10) v^2} with P0 = (sqrt2/2)(1 + (8 pi/3) r^2) + (r + 4 pi r^3)/a0. It costs
  0.0080/a at a = 9 and 0.0024/a at a = 26 (design 0.0083 / 0.0023).
* Gaussian moments through one lemma, `gaussMom_eq` (int |v|^j e^{-b v^2} = b^{-(j+1)/2} Gamma((j+1)/2), via `integral_comp_abs` and
  `integral_rpow_mul_exp_neg_mul_rpow`), closed forms j = 0..7, and `integral_poly_gauss` for Finset-sum polynomials in |v|.
* Main term exactly as designed: |1 - x| <= 41/40 - (5/4)x + (5/8)x^2, integrated against e^{-4 pi v^2} to 49/120.
* `norm_rsJ_le'` as designed: completing the square, `integral_add_right_eq_self`, e^{pi/4} <= (64/(64 - 3.1416))^16.
* pi bounds used: `Real.pi_gt_d4` (3.1415 < pi) and `Real.pi_lt_d4` (pi < 3.1416), both at the pin (Mathlib/Analysis/Real/Pi/Bounds.lean
  :167, :172); also pi_gt_d2 / pi_lt_d2 where the slack allows. sqrt2 <= 1.41422 and <= 1.415.

**Phase 3** (Tier 0 mechanics with these constants): §13.

## 13. Phase 3 as built: Tier 0 mechanics with the Phase 2 constant (2026-10-15; PROVED = kernel-checked in [Arda checkout])

Pre-edit copy: `out/PLAN_pre_phase3.md`. Authorised by the user's "proceed" (lead's brief). conjecture1_proved = False.

**Commit.** `2941bd528` on `lean/rs-c0-sharper` (on top of Phase 2's `3d84c47df`), local only. New Lean files beside the old ones
(`telperion/examples/zeta_reflection/lean/`): `RS5_EvalSharp`, `RS5_ZSharp`, `RS5_BandSharp`, `RS5_DemoSharp`, `RS5_AxiomGuardSharp`.
Edited (UNTRUSTED Python only): `research/h11k/emit5h.py`, `research/h11k/write_chunk.py`, `research/rs_b5/write_band.py`. No existing
Lean definition, theorem or certificate changed; nothing re-emitted; no registry or TOML change; lakefile.toml untouched.

**Constant used.** The FINAL Phase 2 constant 3/5 t^{-3/4} from `RSInt.rs_Z_C0'` (t >= 4250), not 159/100. As the brief specifies,
straddling and lower bands keep 13/5 (`RSSeam.rs_Z_C0_seam`). The sharpened seam constant 21/25 (t >= 509, `RSSeam.rs_Z_C0_seam'`) is
proved but NOT wired into the lane. Doing so is the same mechanics with no height test, if wanted later.

**Lean delta (PROVED).**
* `RS5_EvalSharp`: `HeightOK s` (4250 * 2^tq <= tn), `PosOK'` (3 E one < 5 zlo), `NegOK'` (5 zhi < -(3 E one)), `sampleOK'`
  (height test, then the unchanged `check5`, `MarginOK`, `PosOK'`/`NegOK'` on the claimed side), `bandAux'`/`bandOK'`.
* `RS5_ZSharp`: `rs5_Z_enclosure'` (`check5_sound` + `RSInt.rs_Z_C0'` under `4250 <= t`), `rs5_Z_enclosure_E'`, `posOK'_real`,
  `negOK'_real`, `rs5_sign_pos'`/`rs5_sign_neg'`, `heightOK_real`, `sampleOK'_sign`.
* `RS5_BandSharp`: `bandOK'_facts`, `band_sound'`, `bandZeros_of_ok'`. The output is the same `BandZeros`, so sharpened chunks glue with old ones.
* Axioms (`out/phase3/axioms_phase3.log`): all 25 theorems print subsets of [propext, Classical.choice, Quot.sound].

**Read-back controls (`RS5_DemoSharp`, every verdict `decide +kernel`).**
* Knife edge: an honest RS4 certificate at t = 40960269/2^12 = 10000.06567 (just past the zero at 10000.06535) with the TIGHT margin
  numerator E = 18446653214109191 (least E with `MarginOK`). Box [0.0011101, 0.0019134] (decimals UNTRUSTED). `knife_old_rejected :
  sampleOK knife = false` (13/5 margin 0.0026000); `knife_new_accepted : sampleOK' knife = true` (3/5 margin 0.0006000);
  `knife_sign : 0 < gLine (40960269/4096)`, glued by `sampleOK'_sign -> rs5_sign_pos' -> RSInt.rs_Z_C0'`.
* E decremented: `knife_Edec_rejected : sampleOK' {knife with E := E - 1} = false`; `knife_Edec_margin_fails : ¬ MarginOK ...`.
* Below threshold: the honest first sample of the [510, 520] band has `low_old_accepted : sampleOK low = true`, `low_height_fails`,
  and `low_refused : sampleOK' low = false`.
* Extra positive control (scratch, not committed): the 297 committed samples of `RS5_Band_T10000_C0`, re-emitted as a `bandOK'` chunk
  by `write_band.chunk_file(sharp=True)`, are accepted by the kernel and give `BandZeros ... 296`
  (`out/phase3/RS5_Band_T10000Sharp_C0.lean`, log `sharp_chunk_T10000_C0.log`, exit 0).
* The knife certificate came from `out/phase3/certgen.py`, an UNTRUSTED generator rebuilt from the RS4_Eval check list, because the
  lane-B4 emitter `emit5h.py` imports no longer exists (another session's scratch directory, gone; not in git history). The kernel re-checks
  every field.

**Emitter.** `emit5h.py`: `SHARP_T = 4250`; `sharp = tn0 >= SHARP_T * 2^tq` (the whole band lies at t >= 4250). The pre-check at the old
:127 is `num * E * o < den * lo` (or the negative form) with (num, den) = (3, 5) if sharp, else (13, 5). The recorded margins use the same
constant. The report gains `sharp_margin`, `margin_const` and `predicate`. `write_band.chunk_file(..., sharp=False)` gains a flag that emits
`import RS5_BandSharp` / `bandOK'` / `bandZeros_of_ok'` and asserts every sample is at t >= 4250. Its default output is byte-identical to
the committed writer's, and to the committed body of RS5_Band_T10000_C0. `write_chunk.py` passes `rep['sharp_margin']`. Not run on any
new band (the emitter needs the missing lane-B4 module).

**Regression (`out/phase3/regression*.log`, guard logs `out/phase3/guard_*.log`).** `lake build` of all 69 RS* lean_libs (RSTheta, RS_*, RSSeam_*,
RS4_*, RS5_* including every band chunk T510/T1000 C0-C31/T10000 C0-C3/T8000, RS5_Band_Joint, the guards): exit 0. Guards, all lines
within {propext, Classical.choice, Quot.sound}, counts = the files' `#print axioms` counts, unchanged since no guard file changed:
RS_AxiomGuard 186, RS_AxiomGuardB3 47, RSSeam_AxiomGuard 8, RS4_AxiomGuard 78, RS5_AxiomGuard 213. H11K_Line (imports only RS5 band chunks): `lake build H11K_Line`, 8786 jobs, exit 0 (`out/phase3/regression3.log`).
H11K_AxiomGuard was NOT rebuilt. Its closure is the Arb4/AND h11000 ladder (H1000-H8000 Lines/Edges, about 20 min per job), and no file
of that closure changed. A combined `lake build H11K_Line H11K_AxiomGuard` was started, reached 9069/9190 jobs with no error, and was
stopped by this agent to free the lock and the disk (`out/phase3/regression2.log`). Disk: 119-132 GiB free throughout.

## 14. Phase 3b: the enclosure half-width hw at t ≈ 7·10^4, measured (2026-10-15; COMPUTED, untrusted; recorded Phase 3 control)

Pre-edit copy: `out/PLAN_pre_phase3b.md`. Read-only on the repo: certificates were generated by `out/phase3/certgen.py` (the honest RS4
check list, P = 64, cfg64, tight E). The boxes are the EXACT `RS4.zBox` integers from Lean `#reduce` under the lock. Scripts and data:
`out/phase3b/hw_measure.py`, `run3b.py`, `hw_results.json`, `table.md`, `zeros.json` (mpmath zetazero). The pairs: n = 87761 has zeros at
66678.07586 and 66678.09534 (gap 0.01948); n = 95248 has zeros at 71732.90121 and 71732.91591 (gap 0.01470 < 1/64, one 1/64 point inside).
conjecture1_proved = False.

**Result.** At the two close pairs hw = 1.16e-5 (95248) and 2.1-2.2e-5 (87761). That is 15 to 30 times BELOW the ≈ 3.4e-4 (3.43e-4 / 3.54e-4) at
which bb found the Tier-1 1/64 pass would fail, and below the 4.6e-4 / 5.2e-4 that 95248 needs under any constant. Under 3/5 both pairs PASS at
the 1/64 mesh (PosOK'/NegOK' ratios 3.37 and 2.48 at 87761's two grid points, 3.55 at 95248's). Under 13/5 all three 1/64 points FAIL (0.78 / 0.57 /
0.82), as T found. With 1/512 refinement 87761 passes even at 13/5 (1.90), and 95248 still fails at 13/5 (0.909). So the Tier-1 "no refusal among
the first 10^5 zeros at 1/64" holds at the MEASURED enclosure width [COMPUTED, bb nit 2026-10-15: T's census of at-risk pairs, which
assumed a larger hw, plus hw measured at the two flagged pairs; not a statement checked at every pair. The two flagged pairs are
kernel-checked in Phase 4, §16]. The 1.84e-4 / 2.1e-4 / 1.7-5.7e-4 figures were measured at ordinary
samples with t <= 11004, and do not transfer to close pairs at 7·10^4 (see the formula below).

| sample | t | tn/2^tq | N | Zmain (mpmath) | hw | abs(Z)_lo | tight E | PosOK'/NegOK' ratio at 3/5 | at 13/5 | 1/t | phase-term estimate |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pair 87761 (1/64) | 66678.0781 | 4267397/2^6 | 103 | 5.1019e-04 | **2.227e-05** | 4.8792e-04 | 4445620816017780 | 3.37 (pass) | 0.779 (FAIL) | 1.500e-05 | 1.57e-05 |
| pair 87761 (1/64) | 66678.0938 | 4267398/2^6 | 103 | 3.7984e-04 | **2.119e-05** | 3.5865e-04 | 4445620034694896 | 2.48 (pass) | 0.572 (FAIL) | 1.500e-05 | 1.49e-05 |
| pair 87761 (1/512 best) | 66678.0859 | 34139180/2^9 | 103 | 1.2092e-03 | **2.174e-05** | 1.1875e-03 | 4445620425356298 | 8.21 (pass) | 1.9 (pass) | 1.500e-05 | 1.53e-05 |
| pair 95248 (1/64) | 71732.9062 | 4590906/2^6 | 106 | -4.9795e-04 | **1.159e-05** | 4.8636e-04 | 4208534605128295 | 3.55 (pass) | 0.82 (FAIL) | 1.394e-05 | 1.05e-05 |
| pair 95248 (1/512 best) | 71732.9082 | 36727249/2^9 | 106 | -5.5080e-04 | **1.159e-05** | 5.3921e-04 | 4208534519186630 | 3.94 (pass) | 0.909 (FAIL) | 1.394e-05 | 1.06e-05 |
| ordinary t~10000 (|Z| max on [T, T+1]) | 10000.2969 | 640019/2^6 | 39 | 5.3544e-01 | **3.600e-04** | 5.3508e-01 | 18446333356092555 | 892 (pass) | 206 (pass) | 1.000e-04 | 2.51e-04 |
| ordinary t~20000 (|Z| max on [T, T+1]) | 20000.6094 | 1280039/2^6 | 56 | -3.3326e+00 | **2.306e-04** | 3.3324e+00 | 10968249009871655 | 9.34e+03 (pass) | 2.16e+03 (pass) | 5.000e-05 | 9.08e-06 |
| ordinary t~40000 (|Z| max on [T, T+1]) | 40000.1719 | 2560011/2^6 | 79 | 7.6058e+00 | **2.398e-04** | 7.6056e+00 | 6521887894874894 | 3.59e+04 (pass) | 8.27e+03 (pass) | 2.500e-05 | 3.33e-06 |
| ordinary t~70000 (|Z| max on [T, T+1]) | 70000.9219 | 4480059/2^6 | 105 | -1.6124e+00 | **2.900e-05** | 1.6124e+00 | 4286392169512538 | 1.16e+04 (pass) | 2.67e+03 (pass) | 1.429e-05 | 3.06e-06 |

| phase bracket (TH1 - TH0)/2, scaled | half-width | hw |
|---|---|---|
| x 1 (the certificate's, = 1/t) | 1.394e-05 | 1.159e-05 |
| x 0 | 2.711e-20 | 7.569e-11 |
| x 0.020833333333333332 | 2.904e-07 | 2.415e-07 |
| x 0.25 | 3.485e-06 | 2.897e-06 |
| x 0.5 | 6.970e-06 | 5.794e-06 |

(The "phase-term estimate" column is |dZmain/dphi|/t, which matches at the pairs and undershoots at large |Z|. The exact model is below.)

**What sets hw: the phase ball, through the interval product.** Holding everything else fixed and scaling only the certificate's phase bracket
[TH0, TH1] (half-width exactly 1/t: hTH0/hTH1 must cover every phi with |phi - thetaMain| <= 1/t, `RSDesignTheta.theta_sub_thetaMain`) moves hw
LINEARLY: x 1/2 -> 5.79e-6, x 1/4 -> 2.90e-6, x 1/48 -> 2.42e-7, x 0 -> 7.6e-11 (95248 sample). On all nine samples hw equals
    hw = 2 (|Re S| + |Im S|) / t,     S = sum_{n <= N} n^{-1/2 - it},
to four digits (fit ratio 1.000). The cos(phi) and sin(phi) balls (radius 1/t) multiply Re S and Im S separately in `RS4.mainBox`, and the
sum is doubled. hw is therefore essentially CERTIFICATE-INDEPENDENT: every valid certificate has the same TH width, and the other brackets
(A, Y, LG, Q, U, V, F, the Dirichlet loop, the integer scale 2^-128) contribute < 1e-10. It is NOT set by `trig_forge.py` :82-92 ("1.5x
margin, dyadic-rounded up"). That forge serves the first-zero / ZeroHypBand lane and is not on the RS4/RS5 path. It is not set by precision
either: more bits change nothing. hw is small at the pairs because 1/t is 7x smaller than at 10^4, and because |S| = 0.38-0.53 there (against
1.3-3.8 at ordinary maxima).

**Local tightening (not needed at 87761 / 95248; recorded for higher bands).** (i) A sharper theta bracket |phi - thetaMain| <= c/t. The true
offset is ≈ 1/(48t), so c = 1/40 would cut hw ≈ 40x. This needs a NEW Lean lemma beside `theta_sub_thetaMain` and a TH check with c. It is a
Lean change, not an emitter change; cost: one Stirling term in RSTheta plus a variant checker. (ii) A rotation-aware enclosure,
|Re(e^{i phi} S) - Re(e^{i phi0} S)| <= |phi - phi0| |S|, gives 2|S|/t instead of 2(|Re S|+|Im S|)/t, at most a sqrt2 gain; it needs a checker
variant. (iii) More bits, a smaller forge margin: no effect. None of these is required for the Tier-1 claim at these pairs.

**Follow-ups noted, not fixed in 3b:** emit5h.py :14-15 imports the lost lane-B4 module (`sys.path` into the vanished ef083c48 scratch directory),
and :19 hardcodes that scratch directory's leanlock.sh. Both are addressed in Phase 3c. No per-band refusal probability is quoted here as a point
value (GUE-model, margin-mode, ≈ x2 uncertain, unvalidated; bb).

## 15. Phase 3c: emitter repair, an RS4 certificate generator in git, bb's Phase 3 nits (2026-10-15)

Pre-edit copy: `out/PLAN_pre_phase3c.md`. Commit `46914ffb7` on `lean/rs-c0-sharper` (local only). No committed certificate re-emitted in
the repo; no existing Lean definition changed. Scratch outputs: `out/phase3c/`. conjecture1_proved = False.

**Generator.** `telperion/research/h11k/rs4_certgen.py` (UNTRUSTED; the kernel re-checks every field) is promoted from
`out/phase3/certgen.py`. `certs(pts)` is batched: the brackets A, N, Y, LG, Q, U, V are exact integer floor/ceil in Python, and the Dirichlet
log bracket of `RS4.dstate` and the two `ArbEcon.trig` balls come from ONE Lean `#reduce` run, so no Nat kernel is re-implemented. TH and
F are then computed in Python. `cert(tn, tq) -> (cert, info)` is the lost lane-B4 signature; `E_min` gives the tight margin. Tightness: Phase 3b
showed hw is certificate-independent (it is 2(|Re S|+|Im S|)/t), so no "tighter configuration" exists to select. Against the lost emitter
(committed T8000Hi), rs4_certgen's F (Psi) bracket is about 2e3 ulps against 2^25, i.e. tighter, and hw agrees to 7 digits.

**Repairs.** emit5h.py :14-15 now imports rs4_certgen from its own directory, and :19 is
`LOCK = os.environ.get('ARDA_LEANLOCK', os.path.expanduser('leanlock'))`. rs_b5/emit5.py gets the same repair (bb nit 6;
its `../b4` import never existed in git). Also: `--out DIR` and `--margin auto|13/5|3/5` for emit5h; write_chunk `--json-dir` / `--out`;
batched certificates. Other `[scratch directory]` paths under telperion/research/ belong to unrelated lanes and are NOT touched:
li_face_numerics.py :49, weil_positivity/one_prime :38 and prony :49, heat_flow_diffraction :62.

**bb's eight nits.** (1) write_band.main() reads rep['sharp_margin'] and names the right predicate. (2) The emit5h local is renamed
`use_3_5`; rep['sharp'] stays the count check. (3) A band straddling 4250 warns, records `straddles_sharp_threshold`, and keeps 13/5
(split it at tn = 4250 * 2^tq for 3/5 above). A band with every sample dropped now exits with a message instead of an IndexError at :141. (4) The
height guard raises ValueError (it was a bare assert). (5) chunk_file(provenance=...); the default keeps the historical text, so its output is
byte-identical. (6) rs_b5/emit5.py is repaired. (7) Controls added to RS5_DemoSharp, all `decide +kernel`:
- tn = 4250 * 2^6 is accepted by sampleOK'; tn - 1 is accepted by sampleOK and refused by sampleOK' (HeightOK alone fails), both honest
  certificates from rs4_certgen.
- The knife box at its exact PosOK' threshold: E' = 34130278331733086 decides PosOK' FALSE, and E' - 1 decides it TRUE.
- A negative sample at t = 10000 (committed T10000 chunk 0) is accepted through NegOK', with `neg_sign : gLine 10000 < 0`.
- The header now says which proofs are decide +kernel and which are term proofs.
RS5_AxiomGuardSharp: 39 theorems, every line within {propext, Classical.choice, Quot.sound} (`out/phase3c/axioms_phase3c.log`).
(8) is Phase 4.

**End to end (scratch only).** The committed band `RS5_Band_T8000Hi_C0` ([11000, 11004], 6 samples, t >= 4250) was re-emitted with
`emit5h.py 704000 704256 6 T8000Hi --out ... --margin 13/5`, then again with the default (auto, which picks 3/5), and written with
`write_chunk.py --json-dir/--out`. Both compile against the island under the lock (exit 0): the kernel accepts `bandOK` resp. `bandOK'` and
both prove `BandZeros (704000/64) (704256/64) 5`, the committed count (mpmath N = 5). The files are NOT byte-identical. Differences: the
provenance line, and per sample exactly F0, F1, zlo, zhi. N, A0, A1, Y0, Y1, LG0, LG1, TH0, TH1, Q0, Q1, U0, U1, V0, V1, tn, tq and E are
identical. F1 - F0 is 2018-2158 ulps (rs4_certgen) against 36893489-36893490 ≈ 2^25.1 (lost emitter), which moves zlo up and zhi down by
1.546e-13. On the 3/5 path the certificates are identical to the 13/5 path's; only the import, the predicate and the margin text differ.

## 16. Phase 4: the result through Telperion's own pipeline (2026-10-15; all LOCAL on lean/rs-c0-sharper, nothing pushed, no grant)

Pre-edit copy: `out/PLAN_pre_phase4.md`. Logs and scratch: `out/phase4/`. The registry was parsed with Python 3.9 + tomli 2.2.1, and the judge and
verify runs used a Python 3.12 scratch venv (`out/phase4/venv312`; the judge needs `tomllib`). conjecture1_proved = False.

**(a) CI coverage.** Nine append-only `[[lean_lib]]` entries at the end of the island lakefile: RS_B3Sharp, RS_BridgeSharp, RS_AxiomGuardSharp,
RS5_EvalSharp, RS5_ZSharp, RS5_BandSharp, RS5_DemoSharp, RS5_HardPairsSharp, RS5_AxiomGuardSharp. No existing line or target changed;
`defaultTargets` is untouched (pre-edit copy `out/lakefile_pre_phase4.toml`). `lake build` under the lock: the first eight, 8788 jobs, exit 0
(`out/phase4/lake_build_sharp.log`); RS5_HardPairsSharp with the guard, exit 0 (`build_hardpairs.log`); all nine again in the local CI-step
run, exit 0 (`ci_step_local.log`). Guards as lake targets: RS_AxiomGuardSharp 71 lines and RS5_AxiomGuardSharp 49 lines, every axiom within
the standard three. The CI job that would see these files is `telperion-zeta-reflection.yml:zeta-reflection-compiles`. Its path gate fires on
the island, but it builds a NAMED target list, so it would NOT have compiled the new modules. A new, purely additive step
("Build and axiom-guard the RSC0 sharpened modules") builds the nine targets and runs both guards with the same three checks. Those checks are:
lean exit / no error / no sorryAx; floors 71 and 49; every axiom in the standard three; anchors rs_remainder_C0', rs_remainder_C0_seam',
rs_Z_C0', rs_Z_C0_seam', band_sound', sampleOK'_sign, knife_sign, p87761_sign, p95248_sign. The step above it is byte-unchanged. Run locally
through a lock shim: exit 0; with one anchor name corrupted: exit 1 ("anchor ... was not printed").

**(b) Registry: two DRAFT nodes** (`mission add` + `mission link`, author dr.murphy.is.in@[Arda checkout].com, session [session id];
status draft, no [readback], no [grant], depends_on = [], since the remainder bound uses no registry node; a Z-level node for rs_Z_C0' would
depend on AND_theta_branch):
- `AND_rs_remainder_c0_sharp`: `rs_remainder_C0'` (t >= 4250, (3/5) t^{-3/4}); artifact RS_B3Sharp.lean; statement module
  Statements.AND_rs_remainder_c0_sharp (header sha256 9e2974f1599ecb44).
- `AND_rs_remainder_c0_seam_sharp`: `rs_remainder_C0_seam'` (t >= 509, (21/25) t^{-3/4}).
The vocabulary is an `RSInt` block, first appended to Statements/ANDDefs.lean in 5e916b5f5 and MOVED to the new
Statements/ANDDefsRS.lean in the follow-up commit (see the end of this section): verbatim copies of lineUp, rsD, rsG, rsAlpha, rsNn, rsFrac,
rsThetaMain, rsPsi, rsRem, each citing its island line. ANDDefs and both statements elaborate standalone against Mathlib v4.32.0 (exit 0, only
the expected `sorry` warning). Results:
- `mission verify anduril --strict-provenance`: exit 0, "verify [anduril]: OK". The only warning concerns 14 OTHER islands without CI.
- Canonical gate path (`statement_matches` against `_normalized_statement`): True for both nodes. Incompleteness markers: [].
  A constant-tampered statement fails to match (False).
- `judge --island zeta_reflection --check`: exit 0. The committed bundle is unchanged (10 challenges, MANIFEST not regenerated; guardrail 3).
- `judge --pending --out out/phase4/judge_pending --only <both>`: exit 0. Both statements are CONSUMABLE: each is a single theorem, and the
  bridge opens the artifact's namespace. So the concern that the theorem uses rsRem / rsAlpha does not arise, and nothing was restated.

**(c) Second kernel: Comparator v4.32.0 + nanoda.** Toolchain: comparator tag v4.32.0 (07bc4ea), cloned and built locally, with
lean-toolchain v4.32.0 and lean4export from its manifest (`out/phase4/tools/`; the v4.34.0-tag build in [local path] tools] was NOT used). nanoda_lib
3a24072 ([local path]). The landrun pass-through shim preserves `--` (identical to the workflow's). Stack limit 65520 KB: macOS kills the process
under `ulimit -s unlimited` (first attempt exit 137).
- The judge's exact bridge (variant A) imports the 14 island AxiomGuard modules. Its closure has 209 local modules, 168 of them unbuilt here,
  including the h1000 edge/slab certificates. Per the lead it was NOT built: "not rebuilt: closure unchanged by this branch" (this branch
  touches no module in it).
- Variant B (`out/phase4/bundle_B/`) is the judge's bridge modules verbatim, except that the 14 guard imports are replaced by the 7 RS-lane
  guards (RS_AxiomGuard, RS_AxiomGuardB3, RSSeam_AxiomGuard, RS4_AxiomGuard, RS5_AxiomGuard, RS_AxiomGuardSharp, RS5_AxiomGuardSharp).
  Shadowing coverage is therefore the RS closure, not the whole island. Bridge build: 8830 jobs, exit 0, so the artifact theorem's type is
  definitionally the registered statement.

| node | theorem | Comparator (nanoda ON) | time / peak RSS |
|---|---|---|---|
| AND_rs_remainder_c0_sharp | MissionJudge.AND_rs_remainder_c0_sharp := RSInt.rs_remainder_C0' | PASS: "Nanoda kernel accepts", "Lean default kernel accepts", exit 0 | 111 s / 5.8 GB |
| AND_rs_remainder_c0_seam_sharp | ... := RSInt.rs_remainder_C0_seam' | PASS (both kernels), exit 0 | 127 s / 5.8 GB |

Negative controls (all fail as they must):
- Whitelist without Classical.choice: Comparator exit 1, "Illegal axiom detected: 'Classical.choice'".
- Bridges with the tampered constant 1/2 (main), the tampered threshold 4000 (main), or the tampered constant 4/5 (seam): Lean "Type mismatch",
  exit 1.
Not recorded with `mission comparator-record`: it refuses non-proved nodes, and this is a local, pending, variant-B run.

**(d) AXLE negative-control harness: not applicable.** `negative_control_harness` drives Telperion EMITTER families through per-family
adapters (`make_false_cert` corrupts one payload field). RS_B3Sharp / RS5_*Sharp are hand-written Lean, not emitter output, so there is no
adapter to wire. The systematic equivalents here are kernel-decided: E - 1 rejected, the PosOK' threshold at E' / E' - 1, the HeightOK
boundary tn = 4250 * 2^6 and tn - 1, t = 510 refused (RS5_DemoSharp); the hard pairs rejected by 13/5 and accepted by 3/5
(RS5_HardPairsSharp); plus the Comparator controls in (c).

**(e) Hygiene.** `telperion lint-lean` on all nine new Lean files: exit 0, "OK (no soundness issues)". `cert_deps.DepGraph` on RS_B3Sharp:
66 theorem blocks. rs_remainder_C0' has 55 local deps (main-only numerics IS_26_le / far_main_le / E1_sharp_const_main); the seam headline has
54 (IS_9_le / far_seam_le); dead atoms from the six headline and corollary theorems: none. `circularity` is not applicable: it tests a
REDUCTION lemma against a goal on probes, and these are finished inequalities.

**Hard pairs, kernel-checked (RS5_HardPairsSharp; certificates from rsc0-hw's `phase3b/hardpairs.json`, E = least E + 1 as the band emitters
use).** Every predicate verdict is `decide +kernel`; signs are term proofs from `sampleOK'_sign`.
- n = 87761 at t = 4267397/2^6 = 66678.078125: `sampleOK = false`, `sampleOK' = true`, `0 < gLine`.
- n = 95248 at t = 4590906/2^6 = 71732.90625: `sampleOK = false`, `sampleOK' = true`, `gLine < 0`.
- The finer 87761 sample at t = 8534795/2^7 = 66678.0859375: `sampleOK = true` and `sampleOK' = true`.
This turns the Tier-1 payoff at the two hardest known pairs from COMPUTED into kernel-checked.

**bb's 13 Phase 3c nits.**
- FIXED in the Phase 4 commit:
  - (1) E_min computes t inside the 40-digit block.
  - (3) strict true/false Bool tokens.
  - (4) skip-and-record of degenerate points (`certs(..., skipped=[])`). Tested: the degenerate a = 40 at tq = 72 yields None plus a record,
    while the good point in the same batch is certified. emit5h uses it.
  - (5) a .gitignore for emitter scratch in research/h11k and research/rs_b5, and an all-dropped guard in rs_b5/emit5.py.
  - (6) `--margin 3/5` below 4250 is refused before any Lean run (tested: exit 1, no Lean).
  - (7) `--out` is made absolute.
  - (8) the straddle test is now `tn0 < 4250*2^tq < tn1`.
  - (9) write_chunk `--out` creates its directory.
  - (11) an all-dropped run writes band_<tag>.dropped.json and never overwrites band_<tag>.json.
  - Regression: the re-emitted T8000Hi chunk is byte-identical to Phase 3c's.
- KNOWN LIMITATIONS (documented, not fixed):
  - (2) the band emitters use margin_E = least E + 1; only RS5_DemoSharp's knife uses E_min.
  - (5, part) rs_b5/emit5.py has no `--out`.
  - (10) write_band.main's sharp path is reachable only from hand-built JSON: emit5.py never writes sharp_margin, and emit5h's T0 is a string,
    so H11K chunks go through write_chunk.
  - (11, part) the remaining writer asserts are bare.
  - (12) PLAN §15 cites line numbers of 2941bd528's files.
  - (13) certs() is one Lean run per call, while reduce_boxes batches at 1500; fine to about 1500 samples.

**Guardrails (bb):**
- (1) [readback] empty, no [grant].
- (2) consumable, reported, not restated.
- (3) MANIFEST not regenerated, and `--check` is OK.
- (4) Comparator / Mathlib / toolchain all v4.32.0; shim; nanoda ON; no instance-path problem arose.
- (5) no remote workflow dispatched, missions-comparator-heavy.yml untouched.
- (6) lakefile append-only; existing guard counts unchanged (186 / 47 / 8 / 78 / 213); new guards monotone (RS5_AxiomGuardSharp 39 -> 49).

**Follow-up (lead, same day): RS vocabulary moved out of ANDDefs.lean.** ANDDefs.lean is imported by seven proved, granted nodes
(AND_checkline_correct, AND_em_tail3_number, AND_em_zeta_strip, AND_first_zero_kernel, AND_g2_reflected_band, AND_stirling_binet_k1,
AND_theta_branch) and lies outside every node's statement hash (verify.py drops import lines). So the `namespace RSInt` block is now in a NEW
file, Statements/ANDDefsRS.lean, imported only by the two RSC0 statement files. Those were regenerated through `statements.write_statement`
(new header hashes afd2bac1e30a09c9 and b9fae055ef95a809). The root Statements.lean imports ANDDefsRS (`ensure_root_import`; verify requires the
root to cover every file under Statements/).
- `git diff --exit-code origin/main -- telperion/missions/anduril/lean/Statements/ANDDefs.lean`: exit 0 (byte-identical).
- No clash: no other statement module uses any of the nine names. The whole Statements tree (ANDDefs, ANDDefsRS, all 19 node files) and the
  root, which imports both defs files, elaborate against Mathlib v4.32.0, exit 0 each.
- Re-run checks: `mission verify --strict-provenance` exit 0 OK; canonical statement_matches True for both, markers []; `judge --check` exit 0
  (bundle unchanged); `judge --pending` bridges are body-identical to before. The two nodes stay DRAFT: no [readback], no [grant]. Any audit or
  grant is a registry write that needs the user's word.

**Tooling follow-up (NOT this branch).** A statement's meaning depends on the local defs files it imports, but its hash does not cover them, so
drift in a shared defs file (e.g. ANDDefs.lean) changes what granted statements say without any hash noticing. Options: include a statement
file's transitive LOCAL imports in its header hash, or record a `defs_sha256` of those files at grant and re-check it in `mission verify`.

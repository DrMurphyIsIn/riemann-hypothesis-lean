# W1 (wave 6): the visibility-length law (lead, 2026-11-01). Same-session, unreviewed. conjecture1_proved = False.

**Labels:** PROVED / COMPUTED (float; not Arb) / CITED-READ / FROM MEMORY. Nothing here is progress on RH.
**Brief:** WAVE6.md W1 (3166486…). Scripts: w1_law_np.py d7ac2221 → w1_law_np.out 45523e52; w1_lattice.py → w1_lattice.out.

## 0. Summary
1. **Lemma V0 (PROVED).** An exact criterion for when one off-line pair makes a positive form indefinite.
2. **Theorem V-iso (PROVED criterion, COMPUTED table).** An explicit two-exponential test function g_{γ₀,η,L} detects an
   off-line zero ρ₀ = ½+η+iγ₀ whose other zeros are on the line (Iso) as soon as 2Δ² > (M_a/a)·Ξ(a,γ₀). Here Ξ = Re ξ′/ξ at
   Re s > 1 is prime-side, and no S(T) bound is used.
   - Numerically, η·L_vis ≈ ½ log(3.8·Ξ(γ₀)) with Ξ ≈ ½ log(γ₀/2π) + O(1): L_vis^iso ≍ (1/2η)·log log γ₀.
   - At γ₀ = 10¹³: ηL_vis = 2.08–2.26 for η ∈ [0.05, 0.494]. At 85.7: 1.28–1.42.
3. **Proposition V-lat (PROVED below the wall; COMPUTED above it).** For Y2's count-correct pair-lattice adversary (site
   spacing δ = 4π/log(γ₀/2π)), Q(g) > 0 exactly for L ≤ π/δ = ¼ log(γ₀/2π), the T2/NG1 wall.
   - Numerically it turns negative just above the wall: at 10¹³ for L ∈ [7.05, 7.35], i.e. 1.004–1.047× the wall (7.024),
     for η ∈ [0.15, 0.494].
4. **Picture (CONJECTURE, with evidence):** L_vis ≤ max{¼ log(γ/2π)(1 + o(1)), L_vis^iso(η, γ)}.
   - Isolated large-η zeros are visible at log-log cost in γ. Only coherent clusters cost the wall.
   - The wall corresponds to primes up to e^{2L} ≈ (γ/2π)^{1/2}, the Riemann–Siegel scale.
   - This locates the cluster clause (B78 / B-Z2.2) as the ONLY height-expensive part of zero detection by Weil positivity.
5. **Calibration** (both are consistent with the law being an a-priori upper bound):
   - At 10¹³, L = ½ log 10⁷: the law gives η_vis = 0.2665, against Z2's data-driven E-iso η* = 0.1522.
   - Z1's certified fake onsets ηL ∈ [0.42, 0.65] at low height, against the law's 1.28.

## 1. Setup
Zeros are ρ = ½ + i t_ρ, with t_ρ ∈ ℂ. For g ∈ L²(−L, L), let ĝ(w) = ∫ g(x) e^{ixw} dx. The zero-side Weil form is
Q(g) = Σ_ρ ĝ(t_ρ)·conj ĝ(conj t_ρ). This is Y1/Z1's Q: under RH it is Σ|ĝ(γ)|² ≥ 0 (Y4 Lemma K; Z1 Q vs R = Q − r·POLE). An
off-line pair {½ ± η + iγ₀} contributes 2 Re[ĝ(z) conj ĝ(z̄)], with z = γ₀ + iη.

**Lemma V0 (PROVED, Haynsworth).** Let P ≻ 0 be Hermitian on ℂⁿ and x, y ∈ ℂⁿ. Put a = x*P⁻¹x, b = y*P⁻¹y, c = x*P⁻¹y. Then
ν₋(P + xy* + yx*) = 1 if ab > |1 + c|², and 0 otherwise.

Proof. Take M = [[P, W], [W*, −J]], with W = [x y] and J = [[0, 1], [1, 0]], so J⁻¹ = J and In(−J) = (1, 1).
- The Schur complement on P gives In(M) = In(P) + In(−J − W*P⁻¹W).
- The Schur complement on −J gives In(M) = In(−J) + In(P + WJW*).
- Hence ν₋(P + WJW*) = ν₊(J + G) − 1, where G = W*P⁻¹W = [[a, c], [c̄, b]].
- J + G = [[a, 1+c], [1+c̄, b]] has a > 0. So ν₊ = 2 iff ab > |1 + c|².

Check: n = 1, P = 1. With x = y = 1 (P + 2 > 0) the criterion reads 1 > 4, false, so ν₋ = 0 ✓. With x = 1, y = −1 (P − 2 < 0)
it reads 1 > 0, true, so ν₋ = 1 ✓. ∎

**Reading.** An off-line pair is visible on a class V iff the P⁻¹-norms of its two evaluation functionals beat their
correlation. This is the exact form of "visibility". Lemma P of Z1 is the rank-1 pole analogue.

## 2. The test function (PROVED)
Take g(x) = −2 sinh(ηx)·e^{−iγ₀x} on [−L, L]. Then ĝ(γ₀ + u) = I(iu − η) − I(iu + η), where I(α) := ∫_{−L}^{L} e^{αx} dx =
2 sinh(αL)/α. So:
- ĝ(z) = I(−2η) − I(0) = Δ, where Δ := sinh(2Lη)/η − 2L > 0;
- ĝ(z̄) = I(0) − I(2η) = −Δ;
- hence ρ₀'s pair contributes **−2Δ²**;
- ĝ(γ₀) = 0, because g is odd;
- ‖g‖₂² = 2Δ.

## 3. Theorem V-iso
**Hypothesis (Iso):** every zero other than ρ₀, 1 − ρ̄₀ and their conjugates lies on the line.

Then, for every a > ½,

  Q(g) ≤ −2Δ² + (M_a/a)·Ξ(a, γ₀) + 8e^{4Lη}/γ₀²,

where:
- M_a := sup_{v∈ℝ} |ĝ(γ₀+v)|²(v² + a²);
- Ξ(a, γ₀) := Re ξ′/ξ(½ + a + iγ₀) ≤ −ζ′/ζ(½ + a) + ½ Re ψ((½+a+iγ₀)/2) − ½ log π + Re(1/s + 1/(s − 1)).

**Proof.**
- The on-line terms are |ĝ(γ_j)|² ≤ (M_a/a)·a/(v_j² + a²), with v_j = γ_j − γ₀.
- Since Re s = ½ + a > 1 > Re ρ for every zero, Σ_ρ Re 1/(s − ρ) has positive terms, and its on-line terms are exactly
  a/(a² + v²). So Σ_on a/(v² + a²) ≤ Re ξ′/ξ(s) (Hadamard product, symmetric summation). This one sum covers both signs of
  ordinate.
- The bound on Ξ uses ξ′/ξ = 1/s + 1/(s−1) − ½ log π + ½ψ(s/2) + ζ′/ζ, together with Re ζ′/ζ(σ+it) ≤ −ζ′/ζ(σ) for σ > 1.
- The conjugate pair at −γ₀ ± iη contributes at most 2·|ĝ|² ≤ 8e^{4Lη}/γ₀², since |ĝ(γ₀+u)| ≤ 4e^{2Lη}/|u| at |u| ≈ 2γ₀.
- For the tail, PROVED: for |v| ≥ 400, |ĝ(γ₀+v)| ≤ 4 sinh(Lη)/√(v²+η²) + 4η cosh(Lη)/(v²+η²). ∎

**Consequence.** If 2Δ² > (M_a/a)Ξ + 8e^{4Lη}/γ₀² for some a, then ν₋(Q|span g) ≥ 1. g is in C_c^∞ by density, so this holds
for the whole class on (−L, L).

**COMPUTED table** (w1_law_np.out). M_a is a grid sup on [0, 400] plus the proved tail; a ∈ {0.55, …, 1.3}. Each entry is
L_vis (ηL):

| γ₀ | η = 0.05 | 0.1 | 0.15 | 0.2 | 0.3 | 0.494 |
|---|---|---|---|---|---|---|
| 85.7 | 25.60 (1.28) | 12.85 (1.29) | 8.63 (1.29) | 6.53 (1.31) | 4.46 (1.34) | 2.87 (1.42) |
| 1e4 | 31.95 (1.60) | 16.04 (1.60) | 10.76 (1.61) | 8.14 (1.63) | 5.55 (1.66) | 3.55 (1.75) |
| 1e8 | 37.59 (1.88) | 18.87 (1.89) | 12.66 (1.90) | 9.57 (1.91) | 6.52 (1.96) | 4.15 (2.05) |
| 1e13 | 41.67 (2.08) | 20.91 (2.09) | 14.02 (2.10) | 10.60 (2.12) | 7.21 (2.16) | 4.57 (2.26) |
| 1e20 | 45.60 (2.28) | 22.86 (2.29) | 15.31 (2.30) | 11.55 (2.31) | 7.83 (2.35) | 4.95 (2.45) |

The fit ηL_vis ≈ ½ log(3.8·Ξ(0.8, γ₀)) holds to within about 0.02 across the table: a log log γ law.

**Rigor gap:** M_a is a grid sup (COMPUTED). An Arb sup over [0, 400] with a Lipschitz cover would make the table CERTIFIED.
This is cheap.

## 4. Proposition V-lat (Y2's NG1 adversary)
**Configuration:** off-line pairs at γ₀ + kδ ± iη for k ∈ ℤ, with no other zeros and δ = 4π/log(γ₀/2π) (count-correct, two
zeros per site).

**Identity.** ĝ(γ₀+kδ+iη) = φ̂₁(kδ) and ĝ(γ₀+kδ−iη) = φ̂₂(kδ), with φ₁ = e^{−2ηx} − 1 and φ₂ = 1 − e^{2ηx} on [−L, L]. So
Q = Σ_k 2 Re[φ̂₁ conj φ̂₂](kδ). By Poisson summation (the correlation of φ₁ and φ₂ is supported in [−2L, 2L]), if 2L < 2π/δ
only the m = 0 term survives:

  Q = 2 Re Σ_k H(kδ) = (4π/δ)·∫_{−L}^{L} φ₁φ₂ dx = (4π/δ)·2Δ = 8πΔ/δ > 0,

where H = φ̂₁ conj φ̂₂ and ∫φ₁φ₂ = ∫(2 cosh 2ηx − 2) dx = 2Δ.

**Result (PROVED):** the lattice is invisible to g for all L ≤ π/δ = ¼ log(γ₀/2π), i.e. the T2 wall, matching Y2's NG1 for
this family.

**COMPUTED** (w1_lattice.out, K = 2·10⁵ sites): the first L with Q < 0, and its ratio to the wall:

| γ₀ | wall π/δ | η = 0.15 | η = 0.3 | η = 0.494 |
|---|---|---|---|---|
| 1e13 | 7.024 | 7.352 (1.047) | 7.054 (1.004) | 7.054 (1.004) |
| 1e4 | 1.843 | 3.935 (2.135) | 2.125 (1.153) | 1.953 (1.060) |

So above the wall the coherent cluster becomes visible almost immediately at large height. At low height, or for small η, the
isolated-type scale (1/2η) log takes over.

## 5. The combined law, and what is open
- **CONJECTURE (V):** for any configuration whose maximal displacement in a window around γ is η,
  L_vis ≤ max{¼ log(γ/2π)·(1 + o(1)), C·(1/2η)·log Ξ(γ)}.
- **Evidence:** V-iso is the isolated extreme and V-lat the lattice extreme.
- **What is missing:** mixed configurations, i.e. on-line zeros plus partial off-line clusters. This is exactly Z2's
  B-Z2.2 / the W4 problem.
- **Distinction:** Z2 found "no stability constant for clustered atoms" (Moitra Thm 3.1). That is a RECOVERY statement.
  VISIBILITY only needs one negative direction, and a tight cluster of same-η pairs adds coherently negative terms: every
  Δ_k ≈ 0 term is ≈ −2Δ². So the super-resolution obstruction need not apply. This is the precise W4 target.

## 6. What it buys, honestly
- **Cost law (COMPUTED, conditional on Iso):** excluding an isolated zero with η ≥ η₁ near height T by Weil positivity on
  the explicit family {g_{γ₀,η,L}} needs primes only up to e^{2L} ≈ (3.8 Ξ(T))^{1/η₁} ≈ (1.9 log T)^{1/η₁}.
  - That is POLYLOGARITHMIC in T for fixed η₁. For example, η₁ = 0.3 at 10²⁰ gives L = 7.83 and X ≈ 6·10⁶.
  - Clusters cost the wall, √T primes, which is the Riemann–Siegel scale (Y2 §8b.2).
- **Not new in kind.** This is a Weil-form packaging of classical zero detection by explicit formulae (Turán / Montgomery
  style detectors; FROM MEMORY, not load-bearing). Z2's E-iso is sharper at fixed data (0.1522 against the law's 0.2665).
  - The new content: the exact visibility criterion (V0); the S(T)-free closed-form bound via Ξ at Re s > 1; the log log law;
    and the exact lattice threshold at the wall, quantifying T2 and NG1 from the visible side.
- **Y1/Z1's full-class certificates (L ≤ 1.75)** exclude nothing for ζ through this law: they need ηL ≥ 1.28 at γ = 85, i.e.
  η > 0.73. That is consistent with "fixed-L positivity sees only low zeros" (KWin2, T_op).

## 7. Lean statement layer (for the lead)
- **V0:** for P : Matrix (Fin n) (Fin n) ℂ, P.PosDef, and x y : Fin n → ℂ: (negative inertia of P + x yᴴ + y xᴴ) = if
  (xᴴP⁻¹x)(yᴴP⁻¹y) > ‖1 + xᴴP⁻¹y‖² then 1 else 0. A finite statement; Mathlib inertia via Sylvester (RHLinalg posIndex).
- **The Δ identity:** ∫_{−L}^{L} (e^{−ηx} − e^{ηx})e^{−ηx} dx = sinh(2Lη)/η − 2L (intervalIntegral).
- **The m = 0 lattice identity:** ∫_{−L}^{L} (e^{−2ηx} − 1)(1 − e^{2ηx}) dx = 2(sinh(2Lη)/η − 2L).

## 8. NEW ASSETS / NEW BLOCKERS
**Assets:**
- V0, the exact rank-2 visibility criterion (§1);
- the explicit two-exponential detector and its −2Δ² identity (§2);
- the S(T)-free on-line bound via Ξ at Re s > 1 (§3);
- the log log visibility law (§3, COMPUTED);
- the lattice wall exactness and the above-wall threshold (§4).

**Blockers:**
- W1-B1: M_a is a grid sup, so the table is not Arb-certified yet.
- W1-B2: mixed configurations (Conjecture V); this is W4.
- W1-B3: Iso → Iso(W) needs a far-field tail bound (MTY, as in Z2's Ψ). It is not done here.

## 9. Next (lead, or W4 after the reset)
1. Arb-certify M_a (minutes) to make the V-iso table CERTIFIED.
2. Iso(W) with MTY.
3. Attack Conjecture V on two-scale mixtures (an off-line cluster embedded in on-line zeros), using V0 on the explicit
   rank-2k form.

## 10. External input (lead, 2026-11-01): Caceres, Hexagon 2610.00688v1 (CITED-READ from its PDF text; unrefereed)
- M(N) = R(N) − 2Σ_{q<N} Λ(q)q^{−1/2} log(N/q) = Σ_ρ F_L(γ_ρ) (its Prop 2.1). That is Q on the UNMODULATED interval test
  function, i.e. W1's family at γ₀ = 0.
- **Thm 2.3 (Suzuki, arXiv 2206.03682):** RH ⇔ M(N) ≥ 0 eventually ⇔ M bounded above. The proof is Landau's theorem on Laplace
  transforms. This supersedes W1 §9 step "reduced criterion": a one-parameter family already suffices, and it is cluster-proof,
  but it is NON-EFFECTIVE.
- **Verification:** 0 < M < 0.18484 for N ≤ 2.15·10²⁹, using primes to 10¹⁰, 4520 certified zeros, PT 3·10¹², and KLN zero
  density for the off-line tail (its Thm 2.6). This is banking, and a template for W1-B3.
- **Part V no-go (Thm 19.1):** planted weights within q^{δ−1/2} of the primes carry an off-line zero. This is consistent with
  Z0 Lemma FR, Y2 NG1 and Z5 M-fake.
- **Next W1 target (replaces §9.3):** an EFFECTIVE Suzuki/Landau, i.e. an off-line zero at (δ, γ₀) forces Q < 0 by an explicit
  L. Classical tool: Turán power sums / Pintz effective oscillation of ψ(x) − x (FROM MEMORY; read at source next). It would
  settle Conjecture V without isolation.

## 11. Effective Landau–Pintz, read at source (lead, 2026-11-01; CITED-READ)
- **Johnston–Trudgian, arXiv 2511.09978v4, Thm 1** (the explicit Landau–Pintz result, simple zeros).
  - Statement: for A with ∫A(x)x^{−s−1}dx = F/G and G having a simple zero ρ₀,
    (1/Y)∫₁^Y|A| ≥ [Y^{β₀}|F(ρ₀)|/(β₀+2)^{B_G+2} − E(Ỹ)]/((1+|γ₀|)^{B_G}D₂) − (small).
  - For M(x) (F = s−1, G = s(s−1)ζ): B_G = 7/2, c_G = 13.38 (Lemma 3, from |ζ(½+it)| ≤ 2.53 t^{1/4}). It is useful only
    for |γ₀| ≲ Y^{1/5} (§3.2).
- **Pintz 1987, Thm A** (quoted in JT, Remark): (1/Y)∫₀^Y|M| > Y^{β₀}/|γ₀|⁵ for Y ≥ |γ₀|⁵, for EVERY off-line zero, with no
  simplicity and no isolation.
- **Pintz, arXiv 2608.24878** (2026): log D_M(x) ∼ log max_ρ x^β/γ (Thm 2.2). The average and maximal |M| equal the largest
  explicit-formula term, unconditionally. The proof uses the same kernel.
- **Mechanism (why no isolation is needed).** The kernel g(s) = G(s − 1 + iγ₀)/((s − 1 − β₀)(s+1)^{B_G+2}) MULTIPLIES by ζ,
  which cancels every zero's pole at once and leaves one artificial pole at ρ₀. This is the analytic counterpart of Z1 K∞'s
  "killing polynomials", done with ζ itself as the killer. The price is the sup |r_λ| ~ (1+|γ₀|)^{B_G}, i.e. bounds on ζ
  on the half-line.
- **Fit to W1:**
  - (+) It is effective and cluster-proof: in W1 units it gives a detection scale L ≈ ½ log Y ≈ (5/2) log γ₀. That is ~10×
    the ¼ log γ wall, but with NO isolation.
  - (−) It is a lower bound on the mean |A| (two-sided, an absolute value), NOT a sign. Weil positivity needs Q(g) < 0
    (one-sided).
  - (−) Its kernels are Gaussian-smoothed in Mellin space, not compactly supported. Weil's form extends to such
    Schwartz-class tests, but then the compact-support L-ladder (Y1/Z1) does not apply directly.
- **Next attempt, Conjecture V (sign version):**
  1. Read Kaczorowski–Pintz "Oscillatory properties of arithmetical functions" (ONE-sided effective Ω±) at source.
  2. Combine their one-sided method with W1's Lemma V0. The goal is a PROVED, isolation-free, one-sided law
     L_vis ≤ C·log γ, which would be an effective Suzuki criterion.
- Not progress on RH. Even a full effective one-sided law leaves "Q ≥ 0 for all L" as hard as RH (W1 §6, §10).

## 12. Effective K∞: an isolation-free, ONE-SIDED visibility law (lead, 2026-11-01). SKETCH, with each step to be made rigorous.
**Source:** Kaczorowski–Pintz (one-sided effective Ω±) is not on arXiv, so it was not read. Instead, quantify Z1's Theorem K∞
(Z1/memo.md §2.4, 08a73ccc; bb CONFIRMED in REVIEW_Z1). Its proof is already one-sided and isolation-free. The only
non-effective steps are "ε → 0" and "L large".

**Target theorem (V-eff), corrected after bb REVIEW_W1_S12_PRECHECK (015d25d2).** Let ρ₀ = ½ + η + iγ₀ be a zero of ζ with
γ₀ ≥ 10. Then ν₋(Q on C_c^∞(−L, L)) ≥ 1 for every

  L ≥ L_eff(η, γ₀) := C·η⁻¹·(log γ₀)^{3/2}·log log γ₀·(1 + log(1/η)/log log γ₀)^{1/2},

with an absolute constant C (to be made explicit). There is NO hypothesis on the other zeros.

**Consistency (bb ✓).** Every form is ≥ ¼ log(γ₀/2π), the NG1/T2 lower bound for the lattice adversary. V-lat's onsets at
1.004–1.047× the wall fit. Possible improvement: V0-style interpolation on the cluster may recover (log γ₀)·(…)^{1/2} (bb).

**Step plan** (Z1 K∞ with n = 1; a = γ₀ − iη in the z-plane; B = ½; W = 2):
1. **Kill.** D ≤ c·log γ₀ off-line zeros lie in the height window (Ξ trick, S(T)-free). P = K·(z − s)(z − s′), phase-rotated so
   that Re P(a)² ≤ −½|P(a)|².
2. **Ratio.** If every killed w_k has |a − w_k| ≥ τ, then |P(w)/P(a)| ≤ ((2W+1)/τ)^D. It suffices that
   ε ≤ ε* := η²/[2D log((2W+1)/τ) + log(4c log γ₀)].
3. **Coherence, REPAIRED (bb).** The term at an unkilled w is (2π/ε)e^{(η_w² − u²)/ε}·e^{2iuη_w/ε}·P(w)², with u = t_w − γ₀.
   The phase e^{2iuη_w/ε} matters: coherence needs |u| ≤ πε/(16η).
   - Pigeonhole over D + 1 nested annuli around a, with r₀ = πε/(16η) and ratio 8D. Some annulus (r_{k+1}, r_k] contains no
     zero.
   - Kill the zeros outside it, so |a − w_k| ≥ r_k. Keep those inside, |w − a| ≤ r_{k+1} = r_k/(8D).
   - Then |P′/P(a)| ≤ D/r_k gives |P(w) − P(a)| ≤ |P(a)|/8·(1 + o(1)). Also |2uη_w/ε| ≤ π/8 and η_w ≥ η − r_{k+1}. Hence every
     kept term is ≤ −c₀(2π/ε)e^{η²/ε}|P(a)|², with the same sign.
   - This sets τ = r_k ≥ r₀(8D)^{−D}, i.e. log(1/τ) ≲ D log D + log(η/ε).
4. **Far field** |t − γ₀| ≥ W: e^{−1/ε}·e^{−((t−γ₀)² − W²)}·(|t−γ₀| + W + 1)^{2D}, summed by the Ξ trick over dyadic windows.
   This is negligible for ε ≤ ε*.
5. **Truncation.** L ≳ √(D log D/ε*). With ε* ≍ η²/(D² log D + D log(η/ε)) this gives
   L_eff ≍ η⁻¹ D^{3/2} log D ≍ η⁻¹(log γ₀)^{3/2} log log γ₀, up to the log(1/η) correction above.

(The earlier sketch's additive target did not match its own step 5, and its "slightly better" claim was wrong for small η;
both are corrected here, per bb.)

**What V-eff would give.**
- (a) An EFFECTIVE Suzuki criterion: RH fails ⇒ for some L ≤ L_eff(η, γ₀) the Weil form on C_c^∞(−L, L) has a negative
  direction. Equivalently, certified positivity at L excludes ALL off-line zeros (clusters included) with
  L_eff(η, γ) ≤ L.
- (b) Combined with Y1's certified zero-free positivity at L = 1.75, it excludes nothing new for ζ. L_eff ≥ ¼ log γ ≥ 1.75
  already at γ ≳ 7000, and RH is verified to 3·10¹².
- (c) It does NOT prove RH. RH needs positivity at every L; V-eff converts "positivity up to L" into "no off-line zeros up to
  height ≈ exp((cηL/log L)^{2/3})", which is exactly the reach/verification exchange rate. The wall stays at large-L positivity, i.e.
  square-root cancellation or a sign source.

**Status:** SKETCH. Next: (i) make steps 2, 3 and 5 rigorous with explicit constants; (ii) bb pre-check of the plan, in
particular step 3's coherence lemma (the novel step); (iii) a numerical check on the lattice adversary and on DH (L_eff vs the
certified onsets).


## Pointer (2026-11-03)
W1C_memo.md: explicit isolated law ηL ≥ max{2, ½ log(4.7 log(γ₀/2π) + 33.1)} (PROVED, bb); the cluster law is η⁻¹(log γ₀)² log log γ₀ (SKETCH; supersedes §12's (log γ₀)^{3/2}, bb withdrew); W1-B1 CLOSED (30/30 certified).

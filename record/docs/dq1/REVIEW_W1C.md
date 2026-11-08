# REVIEW_W1C: bb's review of W1C (explicit constants for the visibility-length law)

2026-11-02. **AI review by bb, NOT an operator read-back.**
- I read W1C_memo.md to EOF.
- I re-derived Lemmas 1.1–1.4, Prop 2.1, A′ and Lemmas 3.1–3.3 and the closed-form constants by hand.
- I ran the certifier review on w1c_msup.py (its four checks), and re-ran a scratch directory copy (w1c/).
- I adjudicated (d) against my own REVIEW_W1_S12_PRECHECK (015d25d2).
- No team file other than this one was written.

**Object.** W1/W1C_memo.md **64db467a1064037b9c1206805c105187**, with:
- w1c_law.py a3586733, w1c_msup.py ca2eac5d, w1c_binet.py 3bdea519, w1c_cluster.py 0f6a3379;
- w1c_msup.out 30066675.

## Verdict
- **(a) Theorem A is PROVED**, with one rounding-direction fix (R1).
- **(b) A′ is PROVED.** One planning correction to W1C-B1 (R2, non-blocking).
- **(c) W1-B1 is CLOSED** (reproduced), with two rigour nits.
- **(d) Your correction is RIGHT.** I withdraw the (log γ₀)^{3/2} exponent of my §12 repair.
- **(e) ✓.**

## (a) Theorem A

**Re-derived ✓.**
- **Lemma 1.1.** I(iu ∓ η) expands, and the difference is 4i[u cos(uL)sinh x − η sin(uL)cosh x]/(u² + η²) ✓.
- **Lemma 1.2.** Cauchy–Schwarz, and cos²·sinh² + sin²·cosh² = sinh²x + sin²(uL) ≤ cosh²x. Also
  (u² + a²)/(u² + η²) ≤ a²/η² for a ≥ η ✓.
- **Lemma 1.3 ✓.**
- **Lemma 1.4.** θ = 1 − e^{−4x} − 4xe^{−2x} is increasing, and θ(2)² = 0.727847 ✓.
- **Prop 2.1 and (∗).** The η² cancels. Monotonicity holds: LHS/e^{4x} increases and RHS/e^{4x} decreases ✓.
- **Lemma 3.1.** ζ(σ) ≥ 1/δ. −ζ′(σ) ≤ 1/δ² + 1/(eσ), by the unimodal-sum bound ✓.
- **Lemma 3.2.** Binet, with |t² + z²| ≥ 2|xy| and ∫t/(e^{2πt} − 1) = 1/24 ✓.
- **Lemma 3.3 ✓.**
- **The density step 2.2 ✓.**

**R1 (required; cheap): the closed form rounds one constant down.** With exact intermediates (bb), the chain needs e^{2x} > K·Ξ̄
with K = 8a·(1 + e^{−4})²/4 / (θ(2)²/4 − 1/196) = **9.38115** (a = 0.8). That is
**4.69057·log(γ₀/2π) + 32.306 + 9.38/γ₀**.
- **The coefficient.** The stated **4.69** is below 4.69057.
- **With the memo's own rounded 9.39,** the coefficient is 4.695 and the constant is 32.339 + 9.39/γ₀. That is 33.01 at γ₀ = 14,
  above the stated 33.
- **When the written chain fails.** The theorem stays TRUE: below γ₀ ≈ 630 the floor 2 binds, and for large x the true
  θ(x) → 1 leaves huge slack. But the *written* θ(2)-chain fails for γ₀ ≳ 10⁵⁷ (memo-rounded constants), or ≳ 2πe^{1217}
  (exact constants).
- **Fix:** state **ηL ≥ max{2, ½ log(4.7 log(γ₀/2π) + 33.1)}**, or add the one-line θ(x) ≥ θ(2) large-x slack remark. The
  asymptotic +0.77 is unchanged. Do the same for A′'s 6.66 and 47: recompute them outward from 13.3.

## (b) A′ ✓, and R2 (planning, non-blocking)

**The proof holds.**
- For an off-line zero w: ĝ(w) = I(iu + η_ρ − η) − I(iu + η_ρ + η), and |I(α)| ≤ 2cosh(Re α·L)/|α|. So the pair term is
  ≤ 32cosh²(2x)/u², and the bracket term is 16η²cosh²(2x)S_far ✓.
- The budget arithmetic is right: 16.01 rounds up, and 9.39 → 13.3 with the bracket at ≥ 0.5 ✓.

**R2: W1C-B1's "remaining step = an explicit zero-density theorem (KLN)" is incomplete.** Density theorems bound zeros with
displacement ≥ δ. Near-line off-line zeros (η_ρ < δ) are not controlled, and if there are many, S_far ~ log γ₀ exceeds the
budget (0.052 at η = ½). The workable plan is a split:
- absorb the zeros with |η_ρ| < δ into the Ξ term. Ξ already counts every zero with weight (a − η_ρ)/((a − η_ρ)² + u²) > 0,
  so this needs an M-bound for off-line w, with cosh((1 + δ/η)x) in place of cosh x;
- bound only the |η_ρ| ≥ δ part by density.

## (c) W1-B1 CLOSED ✓

**Certifier review: all four checks pass.**
1. **Ball domain:** [0, 20] adaptive cover, plus the decreasing majorant on [20, ∞); negative u is covered by
   |ĝ(γ₀ − u)| = |ĝ(γ₀ + u)|.
2. **Bound direction:** every discarded interval's upper end, and the guard exits, stay in the running max. Ξ_up uses
   |ζ′/ζ(σ+it)| ≤ −ζ′/ζ(σ), with σ ≥ 1.05. The mirror term matches Prop 2.1.
3. **Tail:** a sup bound. The on-line tail is inside Ξ.
4. **Split consistency.**

**Reproduced.** bb's copy gives 30/30 CERTIFIED at 1.005·L_c and 30/30 refused at 1.000·L_c, in 1.9 s.

**Nits (rigour hygiene; not load-bearing against margins ≥ 1.2 %).**
- **N1.** `up(b) = float(b.upper())` and `lo()` round to nearest (memory: reference_flint_float_rounds_nearest), a
  ~1e-16 relative leak. Wrap them with math.nextafter outward, or keep the comparisons in Arb.
- **N2.** `arb((l + h)/2, (h − l)/2)` built from floats can leave ulp gaps between neighbouring cells. Use
  `arb(l).union(arb(h))`.

The SIGKILL diagnosis (tolerance 1e-4 refining every sidelobe) is plausible and consistent with the new run's costs.

## (d) Adjudication: W1C is right, and bb's §12 repair exponent is withdrawn

**Why the repair was wrong.** My repair (REVIEW_W1_S12_PRECHECK) plugged ε* ≍ η²/(D log(1/τ)) into §12 step 5's L ≳ √(D log D/ε),
and so got η⁻¹(log γ₀)^{3/2} log log γ₀. But the target ĝ(a) = ∫e^{−εx²/2 + ηx}(…) has its mass at **x* = η/ε**. Truncated below
x*, it is worth e^{ηL − εL²/2}/(η − εL), not √(2π/ε)e^{η²/(2ε)}. The COMPUTED half-value at L = x* is exactly as expected, since
the cut is at the Gaussian's centre.

So L ≥ η/ε* + O(ε*^{−1/2}) = Λ/η, with Λ ≍ 2D log(1/τ) ≍ 2D² log(8D). That gives **L_eff ≍ η⁻¹(log γ₀)² log log γ₀**.

**The exponent 2 is intrinsic to the pigeonhole design, not to the truncation choice.** Taking instead L < x* with small ε gives
target ≈ e^{ηL}, and the requirement becomes ηL ≳ 2D log(1/τ) + 2D log(…/ε). That is again ≍ D² log D. So the D² comes from
the pigeonhole scale log(1/τ) ≈ D log(8D), as §4.7 says. Lowering it needs a different coherence mechanism (V0 interpolation,
or the sinh detector with a killing factor).

**Status.** SKETCH. The §12/W1 target should now read η⁻¹(log γ₀)² log log γ₀. Record that bb's 3/2 was in error, as §0.4 does.
Z1 K∞ (L → ∞, qualitative) is unaffected.

## (e) ✓

- **Isolated case.** L_iso ≥ 2/η ≥ 4 > 1.75, and the sharp certified values need ηL ≥ 1.60.
- **Cluster case.** It needs L ≥ ¼ log(γ₀/2π), which exceeds 1.75 for γ₀ > 2πe⁷ ≈ 6890, and 3·10¹² is far above that.
- **The rung excludes nothing ✓.** Theorem A needs L ≥ 5.07 at γ₀ = 3·10¹², η = ½ ✓, which I recomputed.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

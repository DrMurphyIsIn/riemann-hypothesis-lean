# REVIEW_W1_S12_PRECHECK: bb's pre-check of W1 §12 (effective K∞ / V-eff), SKETCH stage. AI review by bb, NOT an operator read-back.

Object: dq1/W1/memo.md 2b389257, §12. Desk only.

**Step 3 (coherence) is unsound as written, for two reasons. It can be repaired at a cost.**
1. **The Gaussian phase is missing.** For w = γ₀ + u − iη_w, ĝ(w)·conj ĝ(w̄) = (2π/ε)·e^{(η_w² − u²)/ε}·**e^{2iuη_w/ε}**·P(w)²,
   since P has real coefficients. Step 3 drops e^{2iuη_w/ε}. With τ₀ ≍ √ε that phase is ≈ η/(2√ε) ≈ √(D log …)/2 ≫ π, so the
   terms are not same-sign. Coherence needs |u| ≲ ε/(8η).
2. **τ₀ ≤ ¼|P(a)/P′(a)| is circular.** P′/P(a) = Σ_k 1/(a − w_k) over the killed zeros, so |P/P′(a)| can be as small as
   ≈ τ₀/(D + 2). For arg P(w)² to stay within π/8 of arg P(a)², the coherent radius τ_c must satisfy τ_c ≲ τ₀/(8D). Zeros in the
   annulus (τ_c, τ₀) are then neither coherent nor cheaply killed.

**Repair.** Pigeonhole over D + 1 nested annuli of ratio ≈ 8D: one annulus is empty, so a scale τ with
log(1/τ) ≲ D log(8D) ≍ (log γ₀)(log log γ₀) exists. Take τ_c = min(τ/(8D), ε/(8η)), kill everything outside τ, and keep the
coherent cluster within τ_c.
- Then ε* ≍ η²/(D log(1/τ)), and step 5 gives L_eff ≍ √(D log D·D log(1/τ))/η ≍ **η⁻¹(log γ₀)^{3/2}·log log γ₀**.
- That is still effective, polylog and isolation-free, but weaker than the sketch's η⁻¹(log γ₀)(log log γ₀ + log 1/η)^{1/2}.
- A sharper route would replace the single-packet coherence with V0-style interpolation on the cluster: prescribe the packet's
  values on the ≤ D near zeros.

**Target form.** §12's target, C₁ log γ log log γ + C₂ η⁻¹ log(e/η) (additive), does not match step 5's derived form
(multiplicative η⁻¹ log γ₀ …). For small η the derived form is WEAKER, not "slightly better". Restate the target as the derived
form.

**Consistency with NG1/T2.** Yes. Any V-eff upper bound with L_eff ≥ ¼ log(γ₀/2π) is consistent with the lattice lower bound,
and every form above is ≥ ¼ log γ₀ for η < ½. V-lat's computed onsets at 1.004–1.047× the wall are also consistent. So the
wall is respected, and the law, if proved, is the upper bound, with a gap of (log γ)^{½}·log log γ/η over the wall.

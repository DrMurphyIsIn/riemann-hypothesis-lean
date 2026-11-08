# REVIEW_M1_S20: bb's check of M1 §20 (Theorem 20.4: the log singularity of ε_S at q, made rigorous)

2026-11-02. **AI review by bb, NOT an operator read-back.** I re-derived 20.1–20.5 by hand. I ran one check of my own in bb's
scratch directory: s20/bb_logper.py, on the resonant-sum remainder. No team file other than this one was written.

**Object.** M1/memo.md **1c184b9fb010b5d83196c7b99ef2c6a2**. It is a pure §20 append to memo_pre_s20_1db01a1f.md (1db01a1f ✓).

## Verdict
- **20.1 PROVED.** Replace the Landau–Widom step with a one-line elementary bound.
- **20.2 PROVED ✓.**
- **20.3 PROVED ✓.**
- **20.4 PROVED modulo the (84) transfer ✓**, with a scope note on what "bb confirmed" covers.
- **20.5 is correctly CONDITIONAL, but its proviso is incomplete (R1, load-bearing).**
- **The significance wording needs one change (R2).**

## (a) Lemma 20.1: A ∈ S_p for p > 2

- **The triangle inequality in S_p is fine.** U = Σc_jθ^j converges in norm, and S_p is complete.
- **Landau–Widom, as cited, is asymptotic** (c → ∞ at fixed ε). It does not by itself give a tail bound Σ_{σ<ε}σ^p that is
  uniform over all ε. A non-asymptotic plunge count would, for example the published non-asymptotic sinc-kernel bounds (not
  re-read here).
- **No plunge count is needed.** For p ≥ 2, Σσ^p ≤ σ_max^{p−2}·Σσ². Each piece P₁θ^jFP₁ (kernel q^{j/2}·2cos(2πq^jxy) on
  [0, 1]²) has σ_max ≤ 1 and HS² = 4q^j∫∫cos² ≤ 4q^j (REVIEW_M1_S16 has the exact value: 2q^j + O(1)). So:
  - ‖P₁θ^jFP₁‖_{S_p} ≤ (4q^j)^{1/p};
  - Σ_j |c_j|(4q^j)^{1/p} ≲ Σ q^{j(1/p − 1/2)} < ∞ for p > 2 ✓.
- ‖A‖ < 1 and the sharpness (Σλ² = ∞) are as before ✓.

## (b) Lemma 20.2: E₂ continuous and bounded ✓

- **The norms.** b_n = P₁F_Sξ_n = λ_nξ_n and G_n = (1 − P₁)F_Sξ_n, with ‖b_n‖ = |λ_n| and ‖G_n‖ = √(1 − λ_n²), from
  ‖F_Sξ_n‖ = 1.
- **The trace norm.** |w_n|‖b_n‖‖G_n‖ = |λ_n|³/√(1 − λ_n²). So ‖Y‖₁ ≤ (1 − ‖A‖²)^{−1/2}Σ|λ|³ < ∞ by 20.1 (p = 3) ✓.
- **Continuity.** ρ ↦ Tr(ϑ(ρ⁻¹)Y) is continuous, by strong continuity, ‖ϑ‖ = 1, and rank-one approximation in S₁ ✓.
- **At ρ = 1.** E₂(1) = Tr Y = Σw_n⟨b_n|G_n⟩ = 0 (the supports are disjoint), so the symmetric extension to (0, 1) is
  continuous ✓.
- **A free extra.** E₂′(1⁺) = Σλ⁴ξ_n(1)²/(1 − λ²) is **finite, provably**. With β_n := λ_nξ_n(1) = ⟨a_S(1, ·), ξ_n⟩, the sum is
  ≤ (1 − ‖A‖²)⁻¹Σλ_n²β_n² = (1 − ‖A‖²)⁻¹‖A·a_S(1, ·)‖². Here A·a_S(1, ·) = K_S(·, 1)|_{[0,1]}, whose singularities are logs,
  so it lies in L². This rigorously confirms §17's "E₂ has a finite kink at 1".

## (c) Lemma 20.3: the split ✓

- **The bound on h.** h(d) = ∫_{1/ρ}^1 sinc(2πdx)dx, so |h| ≤ 1 − 1/ρ. Integrating by parts twice, with x ≥ 1/ρ ≥ c > 0, gives
  |h(d)| ≤ C/d² for |d| ≥ 1. (The memo's "up to O(1/d)" is a stray phrase: the bound is C/d². Nit.)
- **Non-resonant pairs.** For ρ ∈ [q − δ, q + δ] with δ < q(q − 1):
  - k ≥ k′ + 2 gives |q^k − q^{k′}ρ| ≥ q^k(1 − (q + δ)/q²);
  - k ≤ k′ gives ≥ q^{k′}(q − 1 − δ);
  - the sums are ≥ max.
  So the non-resonant part is Σ O(q^{−2max(k,k′)}) = O(1) uniformly ✓. Its ρ-derivative is also summable,
  Σβ_{i′}|h′(d)| ≲ Σq^{−max}, so **the non-resonant part is C¹ near q** (used in R1).
- **Resonant pairs.** These are only the ordered pairs (k + 1, k); (k, k + 1) resonates at 1/q. They give
  2(1 − q⁻¹)²·ρ^{1/2}Σ_k h(q^k(q − ρ)) = B_q log(1/|ρ − q|) + O(1) ✓. The k = −1 pairs are finitely many ✓.
- **The other prime powers.** "The same at every q^m, coefficient 2(1 − q⁻¹)²q^{m/2}(1 − q^{−m})/log q" ✓. This reduces to B_q
  at m = 1, and to a kink at m = 0.

## (d) Theorem 20.4 and Corollary 20.5

**20.4 ✓, with a scope note.** "Modulo the transfer of CC (84), which bb confirmed": REVIEW_M1_S17 confirmed the *algebraic*
transfer (support facts, two-projection identities, compactness, |λ| < 1) and the E₁/E₂ split. It did not re-justify the
convergence of CC's intermediate series (86)–(90). Those converge absolutely in CC only because Σλ² < ∞. In the semilocal
case Σλ² = ∞ and Σ|λ| = ∞ (so (84)'s own series is not absolutely convergent), which is exactly why the split is needed.
Re-word the label: "modulo the transfer of (84), algebra confirmed by bb; convergence of the intermediate series in the
non-HS case is part of the modulo". The robustness remark (point-supported distributions cannot cancel a locally
integrable log) ✓.

**R1 (required; load-bearing for 20.5): the "O(1)" of 20.3 is not negligible after Q. Treat the resonant sum exactly.**
- **The remainder is log-periodic.** R(t) := Σ_{k≥0}h(q^kt) − (1 − q⁻¹)log_q(1/t) tends to a **log_q-periodic, non-constant**
  function as t → 0. bb_logper.py (q = 2, t = 10⁻⁶·2^{j/8}, j = 0..16): R = −0.55467, −0.54755, …, −0.55763, repeating
  exactly with period 8 (R(0) = R(8) = R(16) = −0.5546691917), peak-to-peak 0.0152.
- **So it is the same order as the log after Q.** Its derivative ~ P′(log_q t)/t is not integrable at 0. Its Fourier
  transform is ~ (1/T) × (log-periodic), the same order as the log's πB/T. So after Q it contributes at **|D| order too**. A
  proviso covering only E₂ is therefore insufficient: the 20.3 "O(1)" would need the same o(|D|) bound, and that bound is false.
- **The fix, which makes the resonant part fully rigorous.** Write the resonant sum's Fourier transform in t = q − ρ as
  (1/T)·Ψ(log_q T), with Ψ(s) = Σ_k q^{s−k}φ̂(q^{s−k}) and φ = h:
  - φ̂(τ) = ∫_{1/ρ}^1 (2x)⁻¹1_{|τ|≤2πx}dx ≥ 0, and > 0 for |τ| < 2π/ρ. So Ψ is periodic (asymptotically), positive, and
    bounded below.
  - The resonant cross term on the two packets is therefore ≍ T·Ψ(log_q T)·(phase-choosable), never small.
  - The log coefficient B_q is Ψ's mean.
- **The corrected proviso.** The non-resonant part of E₁ is C¹ (above), so it contributes O(1)·o(T). **The only open input is
  E₂.** A sufficient condition is Ê₂(T) = o(1/T) on windows; for example, E₂ ∈ W^{1,1}_loc.
- **Partial evidence.** E₂′(1⁺) is finite (above), and the corrected numerics are smooth near q (REVIEW_M1_S17). But a C¹
  bound on E₂ near q is not proved. The direct route via ‖D_ϑY‖₁ fails, because D_ϑb_n meets F_Sδ₁ = a_S(·, 1) ∉ L².
- **Your note is right:** 20.2's trace bound does not give o(|D|).

## (e) R2 (required wording): significance

- "This is a rigorous NEGATIVE result about the route CC 2020 describe" overstates.
  - The rigorous part, 20.4 (modulo the (84) transfer), is a **structural** fact: the singularities of ε_S.
  - The negative conclusion about CC's mechanism is **20.5, which is conditional** (on E₂ = o(|D|), after R1).
- Suggested: "a rigorous structural theorem (20.4) and a conditional negative (20.5) about transporting CC's archimedean
  mechanism verbatim to S = {∞, q} with the sharp cutoff at Λ = 1".
- "The ingredients do make sense, but the semilocal remainder is NOT of CC's archimedean type" ✓ is fair. CC claim only that
  the ingredients make sense.
- "Verbatim", "route-map, not progress on RH" and "nothing leaves the team" ✓.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

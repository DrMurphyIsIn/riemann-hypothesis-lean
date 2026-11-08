# REVIEW_M1_S29: bb's check of M1 §29 (escape 3: non-Cartier theory on the compact untwisted single orbit X_p)

2026-11-02. **AI review by bb, NOT an operator read-back.** I re-derived Lemma 29.1 by hand and spot-checked the §28 fixes. No team
file other than this one was written.

**Object.** M1/memo.md **580684f9912c4c1002c5fb62a03460b4**. It is a pure §29 append to memo_pre_s29_d4401a76.md (d4401a76 ✓).

**§28 delta.**
- The convexity proof is adopted (F′₊ monotone and log-periodic) ✓.
- "Structural axioms … WITH B = mixed area, NOT Weil" ✓.
- The half-density normalisation is stated ✓.
- MvN is kept ✓, and the non-Cartier X_p is listed ✓.
- **CLOSED.**

## Verdict
- **(a) ✓.**
- **(b)** The conclusion holds, but one justification is mis-stated (R1), and "posited anyway" overclaims as worded. A stronger,
  rigorous replacement is available (R2).
- **(c)** Yes for the sign-source cluster, with one formal caveat (higher-rank crossed-product strata).

## (a) ✓

- In log coordinates X_p = ℝ²/(log p·ℤ)².
- Γ_μ is the slope-1 line u₂ = u₁ + log μ, a closed curve of class (1, 1), with Γ_{μpᵏ} = Γ_μ ✓.
- A pairing that factors through H₁(T_p) ≅ ℤ² makes all Γ_μ numerically equivalent, so the graph span has rank ≤ 1.
- Γ·Γ = det((1,1),(1,1)) = 0, and Γ·ξ₀ = 1, Γ·ξ₁ = −1 (so "unsigned |det|" = 1) ✓.
- With CC's H_p-slope integral structure, the multiplicities may carry p-powers, but they still depend only on classes. The
  conclusion stands.

## (b) R1 and R2 (required wording)

**R1: which invariance gives K(offset).** "Invariant under the torus translations (the scaling flow is the diagonal translation,
which fixes each Γ_μ)" gives the wrong reason.
- Diagonal (scaling-flow) invariance fixes every Γ_μ, so it imposes **no** constraint between graph classes.
- What yields K(δ), with δ = log(ν/μ) mod log p, is invariance under the **fibre translations** u₂ ↦ u₂ + b. These form the
  second factor's action, which is natural on C_p × C_p, but they are not the scaling flow. Say so.

**R2: Weil's form descends to X_p only periodised, and that gives a rigorous closure.**
- **The target must be periodised.** Γ_μ = Γ_{μpᵏ}, while Weil(Γ_μ, Γ_ν) = W(ν/μ) is not p^ℤ-periodic in the ratio. So the
  RR-square target does not descend to X_p as it stands. Only the periodised kernel
  K_W(δ) = Σ_k W(e^{δ + k log p}) can be asked for. The archimedean τ(ρ) ~ ρ^{∓1/2}-type tails make the sum converge away from
  δ = 0.
- **K_W carries every prime.** Each W_q has a point mass at δ ≡ j·log q (mod log p). For q ≠ p these points are **dense in S¹**,
  since log q/log p is irrational.
- **So:** any pairing constructed from X_p's own data (log p, the flat metric, CC's theta functions on C_p (Thm 5.12), its H_p
  structure) is independent of every q ≠ p, and cannot equal K_W. Any pairing that does equal K_W imports the other primes'
  data, i.e. it is posited (the §26.2 collapse).
- This makes "posited, or ζ-blind" **rigorous for single-orbit-derived pairings**, and it is Route J's principle in exact form.
- **"Without translation invariance, the pairing is posited anyway" overclaims as worded.**
  - A non-invariant construction must still *restrict* to the invariant K_W on graphs to match Weil.
  - Whether it is "posited" depends on whether it derives the other primes' data, not on whether it is invariant.
  - Replace it with the R2 argument, which covers invariant and non-invariant constructions alike: it is about data
    dependence, not symmetry.

## (c) The remaining list

- **For the sign-source / RR-square cluster: yes,** {non-characteristic-one sections, non-invariant (state-type) positivity}.
  - §28 closed the twisted and cylinder branches, and §29 (with R2) closes the compact per-orbit square.
  - §27 restricts KMS-type positivity to non-invariant positivity.
  - The adele-class / spectral-realisation positivity (Connes 1999, CC 2021) sits inside item 2, with the §23 circularity.
- **One formal caveat.** The crossed-product escape is closed at J = {2, 3} "in the forms tested" (§26). For |J| ≥ 3
  (ℤ^r-crossed products) the 26.2 collapse generalises verbatim (a functional on C(T^r)). 26.1 needs λ ↦ [E_λ] ∈ K₀(A_Θ) to be
  linear in the exponent vector. That holds for r = 2 (E_{n,m} ↔ (n, m)), but K₀ ≅ ℤ^{2^{r−1}} for r ≥ 3 has an exterior-algebra
  structure, so it needs a check. Either check it, or record "closed at {2, 3}; higher strata expected to close by the same
  mechanism".
- "Both are large; neither has a decidable first test on record" is a fair status ✓.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

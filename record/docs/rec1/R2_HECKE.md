# REC-1 R2: Hecke's bound under (K), re-derived (lead, 2026-10-25; for bb)

This re-derives Jaswal's Lemma 2.1, Prop. 2.2 and the (K) step (jaswal.txt:285-357 and the proof of Prop. 2.7) line by
line. Together with P1 (certify_p27, which bb has step-checked), it carries range (4): h(D) ≥ 3562 > 3500 for every
fundamental D with |D| ≥ e^35.0131.

**Setting.** D < −4 is fundamental, K = Q(√D), χ = χ_D, h = h(D), and w = 2. Write
ζ_K(s) = ζ(s)L(s, χ) = Σ a(n) n^{−s}, where a(n) = Σ_{e|n} χ(e) is the number of ideals of norm n. So a(n) ≥ 0, and
a(m²) ≥ 1, since (m) has norm m². Let f(t) = Σ_{n≥1} a(n) e^{−2πnt/√|D|} for t > 0.

## Step 1: the theta inversion

Take one positive definite form Q_j = (a_j, b_j, c_j) in each of the h classes, and write
Q_j(v) = ½ vᵀA_j v with A_j = [[2a_j, b_j], [b_j, 2c_j]], so that det A_j = 4a_jc_j − b_j² = |D|. Let
θ_j(t) = Σ_{v∈Z²} e^{−2π t Q_j(v)/√|D|} = Σ_v e^{−π vᵀ M v}, with M = t A_j/√|D|.

- **Poisson summation** for a positive definite M: Σ_v e^{−π vᵀMv} = (det M)^{−1/2} Σ_w e^{−π wᵀ M^{−1} w}.
- **The determinant.** det M = t²·det A_j / |D| = t², so (det M)^{−1/2} = 1/t.
- **The inverse.** A_j^{−1} = (1/|D|)[[2c_j, −b_j], [−b_j, 2a_j]], so for w = (x, y),
  wᵀM^{−1}w = (√|D|/t)·(2c_jx² − 2b_jxy + 2a_jy²)/|D| = 2Q_j(−y, x)/(t√|D|),
  because Q_j(−y, x) = a_jy² − b_jxy + c_jx².
- **The result.** Since (x, y) ↦ (−y, x) is a bijection of Z², we get θ_j(t) = t^{−1} θ_j(1/t). ✓

## Step 2: counting the representations

Every form of discriminant D is primitive, since D is fundamental. Under the class correspondence, the total number of
representations of n ≥ 1 by Q_1, …, Q_h is w·a(n) = 2a(n) (CITED: Landau, as Jaswal cites; standard). So

    Σ_j θ_j(t) = h + 2f(t),

where the v = 0 terms give the h. Step 1 then turns this into h + 2f(t) = t^{−1}(h + 2f(1/t)), that is,

    f(1/t) = t·f(t) + (h/2)(t − 1).   ✓

## Step 3: Mellin, and Lemma 2.1

- **The Mellin integral.** For Re s > 1, Γ(s)(√|D|/2πn)^s = ∫₀^∞ e^{−2πny/√|D|} y^s dy/y, so
  Λ(s) := (√|D|/2π)^s Γ(s) ζ_K(s) = ∫₀^∞ f(y) y^s dy/y. Interchanging sum and integral is fine, since every term is
  positive.
- **The split.** Split at y = 1 and put y = 1/t on (0, 1):
  ∫₀¹ f(y)y^s dy/y = ∫₁^∞ f(1/t) t^{−s} dt/t = ∫₁^∞ f(t) t^{1−s} dt/t + (h/2)∫₁^∞ (t^{1−s} − t^{−s}) dt/t.
- **The last integral** is (h/2)(1/(s − 1) − 1/s), by direct integration for Re s > 1.
- **The result.** Λ(s) = (h/2)(1/(s−1) − 1/s) + ∫₁^∞ f(t)(t^s + t^{1−s}) dt/t.
- **Continuation.** f(t) = O(e^{−2πt/√|D|}) as t → ∞, so the integral is entire, and the identity holds for every
  s ≠ 0, 1. ✓

## Step 4: Prop. 2.2

Let 0 < β < 1 with ζ_K(β) ≤ 0.

- **The sign of Λ.** (√|D|/2π)^β > 0 and Γ(β) > 0, so Λ(β) ≤ 0.
- **The first term at s = β.** (h/2)(1/(β−1) − 1/β) = (h/2)·1/(β(β−1)) = −h/(2β(1−β)).
- **So** h ≥ 2β(1−β) ∫₁^∞ f(t)(t^β + t^{1−β}) dt/t.
- **Keeping only n = m².** Every term is positive and a(m²) ≥ 1, so f(t) ≥ Σ_{m≥1} e^{−α_m t} with
  α_m = 2πm²/√|D|. Hence

      h ≥ B(|D|, β) := 2β(1−β) Σ_m ∫₁^∞ e^{−α_m t}(t^β + t^{1−β}) dt/t.

- **Closed form.** The substitution u = α_m t gives the incomplete-Γ form α_m^{−β}Γ(β, α_m) + α_m^{β−1}Γ(1−β, α_m).
- **Monotone in x.** For fixed β and t ≥ 1, each e^{−α_m t} increases with x, so B is nondecreasing in x. ✓

## Step 5: (K) gives ζ_K(β_K) ≤ 0, for log|D| ≥ 35.0131

- **The character.** χ = χ_D is a primitive real character of conductor q = |D| ≥ 3, since D is fundamental.
- **(K)** (Kimura, Thm 1, second part, arXiv:2610.21511 v2): if log q ≥ 35.0131, every real zero σ ∈ (0, 1) of
  L(s, χ) satisfies (1 − σ) log q ≥ δ = 1193/200000, that is, σ ≤ β_K := 1 − δ/log q.
- **No zero on (β_K, 1].** L(1, χ) = πh/√|D| > 0, and L(σ, χ) is real and continuous on (0, ∞). So L(σ, χ) > 0 on
  (β_K, 1], and L(β_K, χ) ≥ 0 by continuity.
- **The sign of ζ.** ζ(σ) < 0 on (0, 1), so ζ_K(β_K) = ζ(β_K)L(β_K, χ) ≤ 0. ✓
- **Conclusion.** Step 4 applies at β = β_K, and P1 (Jaswal Prop. 2.7's chain, step-checked by bb) gives
  h ≥ g(|D|) ≥ g(e^35.0131) > 3561.297.

## What is cited and what is ours

- **CITED:**
  - (K) (Kimura; Lean-checked according to its author; our replay is deferred to the user, R1);
  - the representation count w·a(n) in Step 2 (classical; Landau, Zagier);
  - Poisson summation for positive definite forms.
- **Ours:** Steps 1, 3, 4 and 5, re-done here independently of Jaswal's text, with the same result.
- **Formalization is an option (R2 "stronger").** Our vendored CN1/HCN tree already has Epstein zeta and
  Chowla–Selberg machinery (HCN/Epstein/IdealZeta.lean), which could support a Lean version of Steps 1–4 later. That
  needs the user's word as a separate piece of work.

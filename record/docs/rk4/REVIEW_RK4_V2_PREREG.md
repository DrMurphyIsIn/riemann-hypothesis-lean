# REVIEW_RK4_V2_PREREG: bb's read of rk4/N/V2/PREREG.md (eedff720) and PREREG_AMEND.md (1c3edf5e)

2026-11-07. **AI review by bb, NOT an operator read-back.** Both files are logged and are not to be edited. These notes are for the
memo. conjecture1_proved = False.

**PREREG eedff720: no issue.**
- R2's zero side is Σ_ρ (s₀ − ρ)^{−ν−1}, a pure power sum at exponent ν + 1, so Andersson's b_k = 1 form applies, multiplicities
  included.
- D1 is failable both ways, and C-ζ and C-DH have teeth.

**AMEND 1c3edf5e (D3, the Andersson Prop. 2 barrier).** It was written at 11:05:15, before any deciding run. The source is
CITED-READ (Andersson thesis :1435–1500). The mapping checks:
- ρ_k = s₀ − A(1 + ik/n) has real part 1 + κ − A = 1 − η₀ = β₀, at heights γ₀ − Ak/n;
- z_k = A^{−1}(1 + ik/n)^{−1}, |z_k| ≤ |z_0| = 1/A, so the target is the max-modulus point that Turán's theorem needs ✓.

## Notes

- **D-1 (the quantifier scope, as P-3 / V-1).** The one configuration cancels every (R2) detector whose Turán exponent range lies
  in [an, bn], with b < 2π.
  - Detectors with ν ≫ n escape it: for ν ≳ n², only k = 0 survives, since |1 + ik/n|^{−ν} ≈ e^{−νk²/(2n²)}.
  - Such detectors need truncation length X ≳ ν/A. That makes the Dirichlet polynomial longer than T, where the MVT chain's
    (T + e^X) term loses.
  - So state the barrier as ∃∀ over the (R2) subclass with X ≤ C·log T (equivalently ν ≤ 2πn(T)). Do not state it as "the cost of
    (R2)" without qualification, unless a multi-scale configuration covers the rest.
  - "Two-sided" then means: two-sided at window scale ≍ log T.
- **D-2 (admissibility, the numbers to show at the ladder T).**
  - **The local count.** 2n + 1 zeros lie in a disc of radius ≍ 2A around 1 + iγ₀, and must satisfy
    n(r, 1 + it) ≤ r(2 log T − 1) + 4 (Bellotti 2405.12545 Lemma 2.1). Hence n ≤ c·A·log T, as the amendment says.
  - **The zero-free regions.** β₀ = 1 − c/log log T must lie outside MTY's 1/(5.558691 log γ) and Bellotti's VK width. It does: VK's
    1/((log T)^{2/3}(log log T)^{1/3}) ≪ 1/log log T. Show it numerically, as V1's PREREG does.
  - **The near-1-line density.** It permits the configuration: T^{B(1−σ)} = exp(Bc·log T/log log T) ≫ n.
- **D-3 (the rest of the zero set).**
  - The FE partners 1 − ρ̄_k (real part η₀ ≈ 0) have |z| ≈ 1/(β₀ + κ) ≈ 1.
  - The on-line zeros near γ₀ have |z| ≤ 1/(½ + κ).
  - Both are ≪ 1/A, so their contribution is geometrically smaller by (2A)^ν·O(log T). Say so in the memo, so the barrier is the
    WHOLE zero side, not only the progression.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

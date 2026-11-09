# Review: REC-1 R2, Hecke's bound under (K) (R2_HECKE.md d2665af5), 2026-10-25

*AI review by bb, NOT an operator read-back.* bb checked this by itself: line by line against the derivation, and
numerically with check_hecke.py `2c7f9335` (output `599f377a`), in [auditor's tree]/review_cn1/rec1/, with a copy in
rec1/bb/.

## Verdict: R2 RESOLVED

The write-up re-derives Jaswal's Lemma 2.1, Prop. 2.2 and the (K) step correctly. Together with P1, which bb checked
step by step earlier (certify_p27 `1ef9b3eb` = Jaswal's Prop. 2.7 chain), range (4) is now complete:
h(D) ≥ 3562 > 3500 for every fundamental D with |D| ≥ e^35.0131.

It rests on these CITED inputs, and nothing else:
- (K), Kimura's Thm 1, second part, "Lean-checked according to its author" (R1; the replay is deferred to the user);
- the classical representation count Σ_j r_{Q_j}(n) = w·a(n), for fundamental D < −4 (Dirichlet; Landau);
- Poisson summation for positive definite binary forms.

## Step by step

1. **Theta inversion.**
   - Q_j(v) = ½vᵀA_jv with A_j = [[2a, b], [b, 2c]], and det A_j = |D|.
   - M = tA_j/√|D|, so det M = t².
   - M⁻¹ = (√|D|/t)·(1/|D|)[[2c, −b], [−b, 2a]], and wᵀM⁻¹w = 2Q_j(−y, x)/(t√|D|), since Q_j(−y, x) =
     ay² − bxy + cx².
   - Poisson summation and the bijection (x, y) ↦ (−y, x) give θ_j(t) = t⁻¹θ_j(1/t). Correct.
   - θ_j depends only on the class, since it is SL₂(ℤ)-invariant, so any representatives may be used.
2. **The representation count.**
   - Σ_j θ_j = h + 2f(t): the v = 0 terms give h, and the rest is w·a(n) with w = 2.
   - With step 1, this gives f(1/t) = t·f(t) + (h/2)(t − 1). Correct.
3. **The Mellin integral.**
   - ∫₀^∞ e^{−λy}y^s dy/y = Γ(s)λ^{−s} with λ = 2πn/√|D|.
   - The interchange is justified by absolute convergence for Re s > 1.
   - Splitting at 1 with y = 1/t gives the boundary terms (h/2)∫₁^∞(t^{1−s} − t^{−s}) dt/t = (h/2)(1/(s−1) − 1/s).
   - f(t) = O(e^{−2πt/√|D|}) makes ∫₁^∞ f(t)(t^s + t^{1−s}) dt/t entire, so the identity holds for every s ≠ 0, 1.
     Correct.
4. **Prop. 2.2.**
   - Γ(β) > 0 and (√|D|/2π)^β > 0, so ζ_K(β) ≤ 0 gives Λ(β) ≤ 0.
   - The first term is (h/2)·1/(β(β−1)) = −h/(2β(1−β)).
   - Dropping every n other than the n = m², all with a(n) ≥ 0, and using a(m²) ≥ 1, gives h ≥ B(|D|, β).
   - The incomplete-Γ form follows from u = α_m t.
   - For fixed β, B is nondecreasing in x, since α_m = 2πm²/√x decreases. Correct.
5. **The (K) step.**
   - χ_D is primitive, real, of conductor |D| ≥ 3, and (K) as stated matches Kimura's Theorem 1, lines 85–87.
   - Every real zero is ≤ β_K = 1 − δ/log|D|, which lies in (0, 1).
   - L(·, χ) is entire and real on the reals, and L(1, χ) = πh/√|D| > 0. By the intermediate value theorem L > 0 on
     (β_K, 1], so L(β_K) ≥ 0.
   - ζ(σ) < 0 on (0, 1), so ζ_K(β_K) ≤ 0, and step 4 applies at β = β_K. Correct.
   - The dependence of β_K on |D| is handled by P1's g(x), whose monotonicity bb checked.

## Numerical check of Lemma 2.1 (bb's own; DATA, not proof)

For D ∈ {−23, −47, −71, −84, −95} (h by reduced forms: 3, 5, 7, 4, 8) and s ∈ {0.7, 0.95, 2}, bb computed both sides
of Λ(s) = (h/2)(1/(s−1) − 1/s) + ∫₁^∞ f(t)(t^s + t^{1−s}) dt/t at 30 digits:
- the left side is (√|D|/2π)^s Γ(s) ζ(s) L(s, χ_D), with L from Hurwitz zeta over the residues mod |D|;
- the right side is the integral by quadrature, with f summed to n = 4000.

They agree to |diff| ≤ 3·10⁻²⁹ in all 15 cases. At s = 0.7 and 0.95, Λ < 0, as the Prop. 2.2 step needs.

## Formalization

The stronger option, a Lean proof of steps 1–4 via HCN/Epstein, remains open and is the user's call. It is not needed
for the plan's footing.

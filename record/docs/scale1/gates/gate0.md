# SCALE-1 gates (2026-10-13)

## Phase 0, B (similitude polarization SP): NO-GO
- **The target is not weaker.** SP ⇔ RR-□ ⇔ RH as statements. As constructions, SP is RR-□'s conclusion written in
  GNS form, so it can only record RH (it is the d → 0 rung of gate 5).
- **Where the Euler product lives.** It sits in the effectivity axiom S4, which is independent of positivity in both
  directions: 764 integer Euler products pass S4 (d ≤ 40) and fail positivity.
- **Band.** The archimedean negative band gives negative index 4, 8 and 12 at L = 1, 2, 3, against 1 for C₂ over F₅.
  So positivity must be global.
- **Memo:** B/similitude.md.

## Phase 1, J (Route J: Weil's Jacobian proof, an ample Θ with χ(L) = L^g/g!): NO-GO, obstruction sharpened
- **Route J's sign axiom is nef stability:** χ(nΘ + ξ*Θ) has all roots real and ≤ 0. It needs no effectivity.
  - FK3 passes it.
  - It holds on all 22 curves.
  - It fails on every fake, each with a witness ξ = F − c.
  - A Hankel test built from point counts detects every fake.
- **New, positive:** χ(nΘ + D) is computable from Λ(n) and Γ_R without zeros. Its power sums match the 60-zero sums to
  1e-39. RR-□ has no counterpart.
- **But ampleness, the hyperbolicity of χ, is equivalent to RH** (PROVED). Truncated Hermite/Stieltjes tests are only
  necessary conditions.
- **CC 2602.15941 (read in full).** Jac = Pic/R*₊ ≅ Pic(Spec Z) × {0, ∞}, a monoid. The scaling acts trivially on
  it. It has no ample class, theta, Riemann-Roch, Rosati involution or positivity.
- **Five candidates were tried.** One class is a proved impossibility: compact Kähler with a continuous flow, since
  φ_t* = id on homotopy-invariant cohomology. The other four are failures of that candidate.
- **Obstruction.** Route J needs three things at once, and every existing object supplies at most two:
  - (1) a cohomology where a connected scaling family has multiplier e^t (char one or foliated);
  - (2) a nef cone preserved geometrically;
  - (3) a non-toric H¹.
- **Lead (SPECULATIVE).** Gate 8's regularized Δ_B excess intersection in characteristic one meets (1) and (2). Can it
  add a non-toric H¹ correction while staying Lorentzian, proved geometrically?
- **Memo:** J/jacobian.md.

conjecture1_proved = False.

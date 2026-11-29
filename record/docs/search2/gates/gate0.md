# SEARCH-2 Gate 0 (lead), 2026-10-14: both tracks NO

conjecture1_proved = False. Same-session AI work, unreviewed, except where a cross-session check is noted.

## M1 multiplicative positivity: NO (M1/mult_positivity.md)
- **σ > 1.** Product-closed ID is equivalent to a positive Euler product. FK1/4/5 pass it, so FF calibration kills it.
- **The strip.** ID fails for ζ itself: crossing the pole subtracts li and makes the Lévy measure signed.
- **Strip PD statements that hold** (Λ-kernel; Ξ via Pólya's Φ) are theta positivity. DH and EPQ2 pass them.
- **RH-equivalent members** (Nakamura 2015; Nakamura–Suzuki 2023) put their Lévy measures on the zeros and reach RH
  via Landau's lemma: collapse.
- **Break point:** the Lévy condition Σ p^{-σ} < ∞, which holds only for σ > 1.
- **NEW FAKE EPQ2** = ζL(χ₋₂₀) − L(χ₋₄)L(χ₅), with zeros at 0.8623855149 + 41.7669732591i and 0.8366600675 +
  56.1831450700i. Lead + 23 cross-checked at 30 digits.

## M2 Hurwitz approximants: NO (M2/approximants.md)
- **Classical:** Ξ is a locally uniform limit of real-zero functions ⇔ Ξ ∈ LP ⇔ RH.
- **Every family fails at the convergence step.**
  - Either the members' RH is EP5/FK5-blind and the limit step is RH: H_t (Λ ≤ 0); Jensen (uniformity in d; EP5's
    Jensen polynomials are hyperbolic for d ≤ 8); Selberg/Eisenstein (EP5 = E(i√5)); CCM (window Weil positivity).
  - Or the members' RH is ζ-specific (Gonek's sum form) and convergence near the line ⇔ a zero-free half-plane. FF
    calibration: the convergence half-plane is σ > log max|α|/log q, i.e. exactly the zero-free region.
- **EP5 under the heat flow:** its zeros collide at t ≈ 0.068 in the agent's units, so Λ_EP5 > 0.26 in Rodgers–Tao
  units vs Λ_ζ ≤ 0.2. The separation is positional, not structural.

## Synthesis after BRIDGE + SEARCH-2
- Every sign source tested is one of three kinds:
  - (i) blind to EP5/EPQ2/DH/FK5 (functional equation, nonnegative sections, theta/PD positivity, self-adjointness of
    automorphic objects that contain EP5 as a specialisation);
  - (ii) ζ-specific but valid only where the Euler product converges (σ > 1, the PD/ID cone; Gonek's convergence
    half-plane);
  - (iii) equivalent to RH by collapse (Weil, Landau-type, Nakamura–Suzuki, LP-limits).
- **The missing ingredient** is a mechanism that carries Euler-product specificity ACROSS the pole at s = 1 into the
  strip. Everything ζ-specific dies at the pole (Lévy condition, convergence), and everything that survives the pole
  is fake-blind.
- In FF the pole is crossed by geometry: the curve and its surface C×C exist independently of the Euler product.

# Next-steps gate (lead), 2026-10-14. Tracks 1-4 after gates 0-12.

conjecture1_proved = False. Every item below is AI work and same-session unless stated otherwise.

## Track 1, semilocal: NO (no derived sign). The kill test is AMENDED.
- **SEMI-1** (semi/semilocal.md, §0b reruns gate-12 conventions verbatim; the Gram rows reproduce 0.2369 / 0.2031):
  - A finite S does NOT fix the δ at u=1 (PROVED): C_S ≅ R*₊ × Π Z_p^× has no compact open subgroup along R*₊.
    Only Poisson self-duality of Z[1/S] fixes it, at c_∞, which is Tate's FE again, with no sign.
  - The pole-free semilocal form is W_S(g) = ∫|ĝ|² dN_S with N_S = (θ + arg ζ_S)/π. N_S′(0) < 0 for every S, so it
    is indefinite until S covers the window, where it equals Weil.
  - The gate-12 kill test is PASSED by known objects, so it is too weak:
    - C1 is Gonek's symmetrised finite Euler product: 0.0069 at P = 9973 vs Gram 0.237. DH fails only structurally,
      at P ≥ 7.
    - C2 is CCM 2025: about 10³ better than Gram, and fails DH only at L ≥ 1.86 (Weil on a window).
  - Positions and sign DECOUPLE: positions get more accurate exactly as semilocal positivity fails more.
- **HODGE-2** (hodge2/hodge2.md):
  - The pole-free margin goes like exp(10.6 − 56L²): 6.6e-5 at 0.60, 2.3e-6 at 0.65.
  - Certifiable at 0.60 and 0.65 at 20-40× the cost of 1b-B; infeasible past log 2.
  - The prime content moves into the pole-free step, and p = 3 is pinned 10²–10⁴ times more loosely than p = 2. No
    S-unit or log3/log2 structure.
  - DH is comfortably POSITIVE on every window up to log(5)/2, so no window positivity there separates ζ from DH.
  - **Decision: no HODGE-2 Lean.**
- **Amended kill test** (proposed by SEMI-1 and C, adopted): a candidate must ALSO supply a derived sign that is NOT
  RH-equivalent by collapse. Positions and DH-failure come for free from the Euler product.

## Track 2, absolute point (sphere spectrum): NO.
- Z ⊗_S Z is the square, and THH(Z) = Z ⊗_{Z⊗_S Z} Z is the derived Δ² inside it.
- π_0 S = Z, so rationally the square collapses to the diagonal: no off-diagonal classes, no NS, no Hodge index.
- The Frobenius + weight N^× action is CC's Θ. Its spectrum is integer Tate weights, so its determinants are
  Γ-factors, never zeros.
- The Δ-row is Λ(n) with no n^{-1/2}.
- c_∞ = ψ(1/2) − log 2π − π/2: THH gives only ψ(1/2). The −½ log 2π is half the MS-bar scheme point (a scheme
  choice, as the geometry session suggested).
- FF calibration passes only because π_0 S = Z maps onto F_p.
- **Missing:** a base with π_0 strictly below Z, so that Z ⊗ Z has off-diagonal rational rank, with a non-Tate H¹
  and the archimedean periods inside it.

## Track 3, spectral: Theorem N CONFIRMED-CONDITIONAL (cross-session AI review, referee/thmN/report.md).
- The topological theorem holds.
- "Only K = Q" is a GAP: naturality forces χ_Co = 0 for every K, so nothing singles out Q.
- The covering corollary is a GAP.
- The "∞ as an end" route is neither closed nor opened by N. It reduces to gates 10-12's end analysis (no sign from
  the end term). No new spectral agent.

## Track 4, consolidation
- #725 is merged.
- The obstruction paper is at 24 pp, with the co-author accuracy check applied. It needs the Theorem N verdict and
  tracks 1-3 folded in, then a second co-author pass.
- Registry nodes for #725/#726 are with agent reg-nodes; e9 reads them back.

## Net
Every route now ends at the same place: a sign derived from geometry, not equivalent to RH by collapse, acting on
derived intersection numbers that include Δ².
- The semilocal objects give positions without signs.
- The sphere spectrum gives a diagonal without a square.
- Foliations give flatness (χ = 0) without arithmetic.

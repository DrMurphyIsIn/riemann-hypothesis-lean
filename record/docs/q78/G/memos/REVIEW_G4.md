# bb review of G4, the certified requirement curve (G4_CURVE.md, 14ba0632)

*AI review by bb, NOT an operator read-back.* Wed 2026-10-28.

**Inputs.** G4_CURVE.md 14ba0632 and g4/ (md5s as listed in its §0). bb's own check is bb_g4_spot.py 8f14f846, output 048d5c13:
mpmath at 40 digits, a numeric spot-check and NOT a certificate.

## Verdict

**PASS. All three items are CERTIFIED as claimed**, conditional on FLINT/Arb's correctness, as for every Arb certificate of ours.
- The §1.1 algebra, §1.2, the minimum-principle and Cauchy-tail step, and the (L)/(U) chain are each correct on bb's reading.
- **rcs_grh's H4 is CLOSED**: d_M is strictly increasing on (1/2, 1), with inf d_M = 64π²e^{−2γ} = 199.1207700, not attained.
- The ladder finding is STRUCTURAL, and it strengthens Gate 2 rather than weakening it (§4).

## 1. §1.1-§1.3: d_M monotone

- **The rewrite (PROVED; bb re-derived it by hand).**
  - The functional equation at u = 1 + x gives Γ((1+x)/2)ζ(1+x) = π^{x+1/2}Γ(−x/2)ζ(−x).
  - Γ(x/2)/Γ(−x/2) = −Γ(1+x/2)/Γ(1−x/2).
  - Hence F = (2/π)^x · Γ(1+x/2)/Γ(1−x/2) · ζ(x)/ζ(−x), and log d_M = (2/x)·log F = 2 log(2/π) + 2Φ/x, with Φ odd.
  - The pole split is correct: log(−ζ(x)) − log(−ζ(−x)) = 2 artanh(x) + log f₁ − log f₂, where f₁ = 1 − (1−z)Zd(z) and
    f₂ = 1 − (1+z)Zd(−z) are entire.
  - bb's mpmath check of the rewrite against the pinned definition, at 7 points, agrees to 9e-40.
- **§1.2 is correct.** Put g = xΦ′ − Φ. Then g(0) = 0 and g′ = xΦ″ > 0, so (Φ/x)′ = g/x² > 0. Region A uses Φ″(0) = 0, which
  holds because Φ is odd, together with Φ‴ ≥ 4 − |Ψ‴|. Region B uses A″ = 4x/(1−x²)², which is increasing.
- **The minimum-principle step is correct.** For entire f, Re f is harmonic, so its minimum on the closed disc is attained on the
  boundary circle. Re f₁, Re f₂ > 0 on the 8000 boxes covering the circle therefore gives Re f > 0 on the disc. The principal log
  is then analytic there and agrees with the real log on the axis.
  - Re(1 ± z/2) > 0 keeps lgamma off its branch cut.
  - No box contains the pole of ζ at 1: the circle around c = 1 has radius 7/32, and the boxes have side of order 2e-4.
- **The Cauchy tail is correct.** |a_j| ≤ M_c/R^j on |z − c| = R = 7/32, with r = 1/32. The n-th derivative tail is geometric
  with ratio (N+2)/(N+2−n) · r/R, which is about 0.156 at N = 23, n ≤ 3. The memo's "about 0.15" is assert-checked.
- **bb's numeric spot-check agrees:**
  - d_M is increasing on 4000 grid points;
  - d_M(1/2 + 1e-6) = 199.1207700386, against 64π²e^{−2γ} = 199.1207700376;
  - (d_M − d₀)/δ² = 1062.10 at δ = 1e-3, which is the memo's 1062.0955 + O(δ²) and bb's earlier "1.07e3";
  - d_M(7/8) = 653.987634770106, the same as the memo's value to all its digits.

## 2. §2.1: the (L)/(U) chain is CORRECT

- **(U).** If s ≥ hi, then d_M(s) > q by item (1), so M = ζ(2s)[1 − (d_M/q)^{s−1/2}] < 0 < B, and M − B < 0. Hence
  σ*(q) ≤ hi.
- **(L).** On (1/2, lo], (d_M/q)^δ ≤ e^{−δL} by monotonicity. So M ≥ ζ(1+2δ)(1 − e^{−δL}) > (1 − e^{−δL})/(2δ), using
  ζ(u) > 1/(u−1). This is ≥ 1 − e^{−L/2}, using (1−e^{−t})/t decreasing and δL ≤ L/2. Each step is correct.
- **The scale is safe.** L ≈ 1e-12 by the back-off, so 1 − e^{−L/2} ≈ 5e-13, while Bmax ≲ e^{−π√q} ≈ 4e-20 even at q = 203. The
  margin is about 7 orders.
- Bmax over 16 cells is a valid upper bound. It is needed because B on a single ball returns nan, which was v1's failure.
- **Between grid points.** M increases and B decreases in q (rcs_edge (3), cited), so σ* is non-decreasing. That gives
  (1 − hi(q_{i+1}))·log q_i ≤ c_req(q) ≤ (1 − lo(q_i))·log q_{i+1}. Correct.
- **The 7/8 row** is read correctly as a half-plane: β ≤ 7/8 suffices exactly when lo(q) ≥ 7/8.
  - This holds for q ≥ 654.
  - At q = 653, hi ≤ 7/8, so 653 is not covered. −653 is not fundamental, since 653 ≡ 1 (mod 4).
  - So d ≤ 652 is REPRODUCED.
- **The scoring rule** (c(q) ≥ (1 − lo(q))·log q excludes h = 1) is correct, because lo is a certified interior point and the
  window is closed.

## 3. Trust in Arb's deflated zeta series and acb zeta (item 3)

This is acceptable for an Arb certificate, and is the same trust base as every Arb result of ours. Three facts support it:
- **Failure mode.** Arb fails loudly (nan), not silently; v0 shows this.
- **Exact centres.** The series are evaluated at exact centres, where they are best conditioned.
- **Two independent agreements:**
  - the rewrite matches the pinned dM to 1e-53 at 10 points (and bb's mpmath to 9e-40);
  - the Hadamard read-out of c₃ … c₉ matches the Keiper-Li sums from the first 500 zeros to 6-8 digits.

  Neither of these uses the deflated-series code path.

So no extra check is required. **Label:** "Arb-certified (FLINT/Arb trusted)".

## 4. The ladder at the window edge: STRUCTURAL, and it makes Gate 2 sharper

**Why it is structural** (INFERRED, but close to proved by the memo's own chain).
- For the principal form, Z_Q = 2(M + E) with |E| ≤ B ≈ e^{−π√q}. M changes sign exactly once, at σ_M(q), where d_M = q.
- By (U), M < 0 at s ≥ hi; by (L), M > B on (1/2, lo]. So σ_M ∈ (σ*, hi) ⊂ [lo, hi].
- Z_Q's zero lies within about B/|∂M/∂s| of σ_M. There is no other zero where |M| > B.
- Hence the Z_Q real zero = σ*(q) + O(1e-12) for the ladder q.
- **Independent confirmation.** The contrarian's certified β₅₇₁ = 0.8611986539… (relayed; REVIEW_Q78 v1.6 notes) equals
  σ*(571) = 0.861198653912 to 10 digits. bb's own (0.86110, 0.86130) bracket also contains it.
- So **σ*(q) is the principal-form Epstein real zero** to within the exponentially small Bessel error, for every q in the curve.
  It is not a coincidence of the 8 ladder values.

**What it means for Gate 2 (KT-G0 (3)) and G3.**
- **The power is maximal where it matters.** A candidate claiming a real-zero-free strip at σ₀(q) < σ*(q), the only claims that
  score, asserts zero-freeness of an object which, if the argument did not use L's Euler product, would also cover Z_Q.
  Z_Q has a zero at σ*(q) > σ₀(q), so the claim is falsified on the control. The ladder therefore tests EXACTLY the claims that
  would exclude h = 1, at exactly the needed depth.
- **The blind spot is harmless.** A candidate with σ₀(q) ≥ σ*(q) passes the control trivially. By the scoring rule it also does
  not exclude h = 1 at that q. So it fails on usefulness, not on Gate 2.
- **Required reading for G3.**
  - A candidate must state σ₀(q) explicitly at each ladder q.
  - "Passes Gate 2" means the argument provably does NOT apply to Z_Q at those q. That forces arithmetic input, the Euler product
    or R-type facts, which is G3's real content.
  - A candidate that "almost" works on L but whose argument transfers to Z_Q is DEAD at the ladder, however close its σ₀.
- **No recalibration is needed.** The ladder is the natural calibration of the V2 windows, as the memo says.

## 5. Minor

- **Item 5.** The pinned dM loses about 220 of 300 bits near 1/2. Add a line to rcs_grh's notes; harmless here. Agreed.
- **The milestones paragraph** correctly marks the class-number readings above 331 as superseded by Chung's claim (THEIR CLAIM),
  and keeps the σ* scale as Branch Z's yardstick.
- **κ_req → 6/π (INFERRED).** This is consistent with the forced zero 1 − β ~ 6/(π√q) at h = 1 (the Goldfeld-Schinzel main term;
  REVIEW_G2 F4). It is a good cross-check, and it is correctly not load-bearing.

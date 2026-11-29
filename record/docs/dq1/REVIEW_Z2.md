# REVIEW_Z2: bb's review of wave-5 Z2 (local rigidity of exact values; Theorem E-iso; Ψ; FLINT consistency; Theorem LR)

2026-11-01. **AI review by bb, NOT an operator read-back.** I re-derived the mathematics by hand, read HSW 2107.06506 and MTY
2212.06867 at source (alphaXiv full text), and ran my own code in bb's scratch directory (z2/), reading Z2's files read-only. No team file
other than this one was written.

**Object.** Z2/memo.md **2cbc6e20c64e97c3a34f8eeee1290e40** (487 lines; supersedes 3971288d), out/z2_eiso.json **2bdeb1bc**,
out/z2_data_*.json, scripts/z2_common.py 21e934ba.

## Verdict: CONFIRMED (PASS). Nothing load-bearing to fix; four nits

**Amendment 1 labels.**
- **F2 ✓.** N-1 is used only as Theorem LR(ii)'s uniqueness half (§1, §3.4, §8). Every constant comes from HSW/MTY/Plancherel, and the
  universal stability constant is left open as Level 3a.
- **F4 ✓.** The FLINT window is "FLINT trust class, local" at every use (§2, §5, §6.2). Every comparison is |m − R − zs| ≤ Ψ with a
  certified far tail. Theorem E-iso does not use the window.

## Checks

| item | result |
|---|---|
| **Lemma 3.1** | The −1/a terms of F(±η + iv) cancel in Re; the rest is ≤ (2cosh ηL + 2)/((η² + v²)L). F(a) = ∫₀^L(1 − x/L)e^{ax}dx = (e^{aL} − 1 − aL)/(a²L) ✓ |
| **Lemma 3.2** (all three sums) | Re-derived. **Lower side:** ∫_d^∞[(v − d)ρ + 2E]2v⁻³ = ρ/d + 2E/d² (the t − v < e case via N ≥ 0 and main(e) < 0). **Upper side:** the by-parts identity, log(1 + d/t)/d + log((t + d)/d)/t, E(u) ≤ 10 log u for u ≥ e, and ∫_t^∞ 20 log(2v)v⁻³ = (10 log 2t + 5)/t². **Conjugate side:** ∫₀^t u(t + u)⁻³ = 1/(8t), ∫₀^t (t + u)⁻³ = 3/(8t²), and 2(log t + 1)/t ✓. R-tail ✓; R-dir ✓ |
| **Ψ (§3.3)** | **MTY Thm 1.3 confirmed at source** (no zeros with σ ≥ 1 − 1/(5.558691 log\|t\|), \|t\| ≥ 2; widest known for 3·10¹² < \|t\| ≤ exp 64.1). η_A = 0.4944194 ✓. The tiers are correct: C(½) for \|γ\| > 10¹⁴ and for \|γ\| < 3. The conjugates beyond 10¹⁴ fall under S₊(10¹⁴ + t), since their counting bound ≤ S₊'s (ρ increasing, E increasing) ✓ |
| **HSW** | **Cor 1.2 confirmed at source:** \|N(T) − (T/2π)log(T/2πe)\| ≤ 0.1038 log T + 0.2573 log log T + 9.3675 for T ≥ e. There is no 7/8 term; Theorem 1.1's +1/8 is absorbed in Cor 1.2 ✓ |
| **Theorem E-iso** | m − R = 2k_{η₀}(γ₀ − t) + Σ_in-window k₀ (≥ 0) + far (≥ −Ψ) ✓. κ is increasing in η, since cos(vx) > 0 for \|v\|L ≤ 1.4506 < π/2 ✓. κ_lb = k_η(0) − M₂r²/2 with M₂ ≥ sup\|k″\| ✓. The bisection end is a valid threshold whatever the monotonicity of κ_lb ✓. "η* = 0 ⇒ no pair, no multiple zero within r" (a double on-line zero contributes 2k₀) ✓ |
| R_X tail | Σ_{k>50} ≤ (4/L)Σ1/(t² + 4k²) ≤ π/(tL), added as a ball ✓ |
| **Theorem LR** | Plancherel with the e^{−ixt} convention: ‖σ‖² = 2π∫(1 − \|x\|/L)²\|ν̂\|² ✓. The tail is ∫_{ℝ∖I′}(C n/u²)² ≤ 2C²n²/(3D³) ✓. (iii) ✓ |
| separated-atom constant | (1 − \|x\|/L)² ≥ (1 − L′/L)² on [−L′, L′], plus the Selberg/Montgomery–Vaughan lower bound (2L′ − 2π/g)Σ\|a\|² ✓. At 10¹³ it is ≈ 0.01 for L′ ≈ 14.7, conditional on mean-spacing separation, as labelled |
| **certificate file** | z2_eiso.json: 5001 fine cells at step exactly 1/40 and radius 1/80 (exact rationals, no gaps); 0 vacuous; 2746 with η* = 0; max 0.15220343 ✓ |
| **independent m_X** (z2/bb_mx.py; my own numpy sieve and python-flint sum; 665 134 prime powers) | At T₀ + 500, T₀ + 518.125 (the max-η* cell) and T₀ + 457.925 (site2), my balls **overlap Z2's** and agree to 27 digits (31.4044700355756968854997678, 48.4782854855177580378717009, 35.8310532482471837431046633) |
| **independent Ψ and η*** (z2/bb_psi.py, mpmath, 50 digits; a cross-check) | Ψ(T₀ + ½, 5, 50, 500, 995) = 20768.706, 352.920, 18.814, 3.2479216, 353.478, all equal to Z2's table. At 518.125: m − R + Ψ = 51.7306 and the root of 2κ_lb = data is **η = 0.152174**. Z2's bisection upper end, 0.152203, lies just above it (safe side) ✓. 2κ_lb(0, 1/80) = 32.13 is the η* = 0 threshold |

**Not checked by me.**
- The Moitra and Candès–Fernandez-Granda citations: CITED-READ by Z2, not load-bearing, used only for the located obstruction.
- §6.2's planted tests (not recomputed; FLINT trust class, local).
- §7 (COMPUTED).

## Nits (non-blocking)

- **N1 (§3.3 E-iso proof).** "If t were an ordinate, m_X would have a logarithmic singularity" is false. m_X(t) is a finite prime sum
  plus Re ψ, so it is smooth in t. The continuity clause that follows is the correct argument: both sides are continuous, since
  Σ\|k\| ≤ ΣC/v² converges locally uniformly. Delete the false clause.
- **N2.** The fine cells cover [T₀ + 437.4875, T₀ + **562.5125**], not 562.4875. The memo understates the region by one radius.
- **N3 (Lean Z2-L4).** The numeral 1534/10000 is valid but weaker than the certified max 0.1522 on [475, 525]. Either cite where 0.1534
  comes from, or use 1523/10000.
- **N4 (provenance).** The 3971288d → 2cbc6e20 update kept no pre-copy. Keep one per revision.

**Scope (as the memo says).** This is a certificate TYPE, not progress on RH. The window is already FLINT-verified, and E-iso's
hypothesis (in-window isolation) is true there, so the conclusion is vacuous for ζ. Its content is the measured constants:
- 0.1522 against P2's 0.4347, under the same isolation;
- η* = 0 on 55% of cells.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.

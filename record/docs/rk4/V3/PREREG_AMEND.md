# RK-4 Phase II track V3: PREREG amendment 1 (long windows), written before any deciding run

Agent V3, 2026-11-07. PREREG.md 65fb603e is unchanged. This file adds hypotheses; it was written before any run or write-up.
conjecture1_proved = False.

**Why.** PREREG §0 fixed frame (A) at window scale, L ≤ L_cap. On re-reading the M-D functional (M0 rev 0 §5) I see that the same
detectors also fire under (Iso) at long L: F(η) > 0 needs roughly a_1e^{−2εL} > a_0, so a target at width ε can be used with any
L ≤ L_hi(ε) ≈ log(a_1/a_0)/(2ε). For ε at VK width that is L ≍ Φ(T), not log log T. That is the natural way for the window frame to try to
reach VK, so it must be tested. Call it frame (A_long): the rk4/M detectors (V1's class 𝒟) at every L.

**Hypotheses for (A_long), registered now.**
- **AM1 (band).** At length L, an off-line zero at displacement η′ can be absorbed into Ξ (W1C erratum R2) only if
  η − η′ ≥ Δ₀(L) := log(c·ℓ)/(2L) with c ≥ 1. For L ≤ L_hi(ε): Δ₀ ≥ ε·log(cℓ)/log(a_1/a_0). So the band of companions that must be
  counted always has width ≥ ε·log ℓ/log(a_1/a_0), which is much larger than ε (PROVED). Registered: Δ₀(L_hi)/ε ≥ 10 at every ladder T.
- **AM2 (need).** The dual-order route (V1(c), Dirichlet in L over [L_lo, L_hi]) tolerates at most k(ε) ≈ log(L_hi/L_lo)/log 4
  companions in the band. This is V1's registered form, used here as an estimate only. Registered: k(ε_Ford(T)) ≤ 12 on the ladder.
- **AM3 (supply).** The growth-derived count of zeros in the band box {1 − β′ ≤ ε + Δ₀, |γ′ − T| ≤ ½}, obtained by covering it with
  Ford Lemma 4.2 discs, is ≥ 3.752/R_disc and exceeds k(ε) by a factor ≥ 10 at every ladder T. Separately, the right-of-target
  zeros (1 − β′ < ε) need an extremal (rightmost) hypothesis; Ford gets it from VK qualitatively (§8, "M > 0"), which is circular here.
- **AM verdict.** (A_long) also LOSES: it needs local counts O(log log T) at resolution ≍ 1/L, while growth supplies counts ≥ 3.75 per
  disc (≍ Φ per unit box). A supply below the need at some ladder T would make (A_long) exclude width ε there. If that ε were beyond
  VK: STOP, report ≤ 8 lines, claim nothing.
- **FC-Iso-long.** Under (Iso), the M-D detector fires at η = ½ − ε_Ford(T) for some L (CERTIFIED). This is the positive control
  that (A_long) has the resolution in principle.

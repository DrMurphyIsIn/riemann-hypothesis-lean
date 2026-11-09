# Scoping note: the Riemann-Siegel C0 remainder constant (G-N9), read from the kernel proofs
Author: the Riemann contrarian session ([session id]), 2026-10-15; saved verbatim by the lead (Riemann researcher)
from the cross-session message; attribution for every number: "contrarian session, 2026-10-15, COMPUTED by hand from the Lean
statements". Status: scoping, not results; the RSC0 agent's Phase 1 ledger must confirm or correct it from the Lean text; T
validates Tier 0 in its refusal harness before any figure is quoted. conjecture1_proved = False. Read-only; no builds, no edits.

Inputs: RS_B3Bound.lean (rs_remainder_C0_alpha / rs_remainder_C0, norm_rsE1_le, E1_const_le, norm_rsPhi_sub_one_le,
norm_E1_integrand_near/far), RSSeam_B3Bound.lean (the 509 seam), the ANDURIL notes of 09-23/09-24, T's refusal law (ratio ~
delta^2 / margin; delta* = 0.053 at t<1e4, 0.021 at 4-8e4; mesh floor 0.018 at 1e4). All numbers below COMPUTED by hand from
those statements.

## 1. What is proved, in one table (a = sqrt(t/2 pi); a^{-3/2} = 3.963 t^{-3/4})
| bound | range | a-form constant | t-form constant | source |
|---|---|---|---|---|
| kernel main theorem | t >= 10000 (a >= 39) | 2/5 = 0.40 | 1.585 (stated as 2 after (2 pi)^{3/4} <= 4) | rs_remainder_C0_alpha / rs_remainder_C0 |
| kernel seam | t >= 509 (a >= 9) | 13/20 = 0.65 | 13/5 = 2.6 | rs_remainder_C0_seam |
| Gabcke K = 0 (literature, unformalised) | t >= 200 | 0.032 | 0.127 | ARB_DISCHARGE :313 |
| measured true size | [200, 20000] | 0.005 | 0.02 | RIEMANN_SIEGEL :117 |

Budget of the main theorem (RS_B3Bound :775-782): a^{-1/2} [ 2(|phi - theta|.4) + 2(9/50)/a ] with |phi - theta| <= 1/t =
1/(2 pi a^2): phase term budgeted as 1/25/a (true size 1.27/a^2, i.e. 0.033/a at a = 39, 0.013/a at a = 100); E1 term
2 x (9/50)/a = 0.36/a. So 90% of the proved constant is ONE lemma chain: norm_E1_integrand_near -> norm_rsE1_le -> E1_const_le.

Inside that chain (t >= 10000 version): |rsE1| <= K1 (51/100) sqrt(pi/10) + K1 (17/2) sqrt(pi/10)/20 + 5 e^{-pi a^2/162} sqrt 2,
K1 = e^{1/10000}/(pi a): = 0.091/a + 0.076/a + (negligible) = 0.167/a <= 9/50/a. The far tail (|v| > a/9) is ~1e-12 and
irrelevant; the inflation is all in the near integrand bound, which (i) uses Mathlib's log-Taylor remainder with coefficient 2/3
where the true cubic coefficient is 1/3, (ii) bounds |rsPhi - 1| by X e^X and pays for the e^X by giving up e^{-(5/2) v^2} of the
e^{-4 pi v^2} Gaussian (RS_B3Bound :551 -> :567: e^{-(4 pi - 5/2) v^2} -> e^{-10 v^2}) and by the generous prefactor
(51/100 + 17/2 v^2), and (iii) ignores the cancellation of the leading cubic term, which is ODD in v (w^3 = v^3(-2+2i)) against the
even Gaussian. A careful absolute-value bound with exact coefficients and the full Gaussian gives roughly |rsE1| ~ (0.027 + 0.02)/a
~ 0.05/a (cubic + linear terms, |rsD| >= 2 on the midline); the true ~0.0025/a comes from (iii), which only a second-order saddle
analysis (Gabcke's) can capture.

## 2. Three tiers
TIER 0, FREE (no new proof; emitter + glue only). For t >= 10000 use the main theorem's margin (2/5) a^{-3/2} = 1.585 t^{-3/4}
instead of the seam's 2.6 t^{-3/4} (the template applies the seam constant at every height; T's refusal model used 13/5
throughout). Margin / 1.64, delta* / 1.28. Consequences: at t = 4-8e4, delta*(13/5) = 0.021 is already level with the mesh floor
(0.022 at 5e4: (1/64) log(t/2 pi)/(2 pi)); tier 0 takes it to 0.016, so above ~4e4 the template is MESH-bound, not margin-bound.
Prediction for T to check with its harness: the n = 95248 pair (delta 0.0219, t ~ 7.5e4, raw gap 0.0147 < 1/64) moves from
"unfixable" to "mesh-fixable" (needs local 1/128 or finer). At H11K height (1e4) tier 0 leaves delta* = 0.041 vs floor 0.018: still
margin-bound. Work: an emitter switch on t >= 10000 plus using RS_Bridge.rs_Z_C0 instead of the seam glue for bands above 10000.
Mechanical; hours. [Lead's remit note: Tier 0 changes the emitter's margin for NEW bands; it is written up by the RSC0 agent as a
separate one-page proposal, validated by T in its harness, and executed only on the auditor's read-back and the user's word.]

TIER 1, CHEAP (rewrite one lemma chain, same architecture). Sharpen norm_rsPhi_sub_one_le with the exact Taylor coefficients and a
bounded e^X on |v| <= a/9, keep e^{-4 pi v^2}, tighten the prefactor, and make the phase budget a-dependent (1.27/a^2). Estimated
budget ~0.10/a + 0.013/a -> ~0.12/a a-form -> ~0.5 t^{-3/4} (5x below 13/5, 3x below 1.585). delta* / 2.3 from the seam value: at
1e4, 0.053 -> 0.023 (floor 0.018: nearly mesh-bound); above ~2e4 mesh-bound. Work: a few hundred Lean lines in RS_B3Bound (and the
seam copy), one leanlock slot per build; days of agent time, not weeks. No new mathematics. [Lead: this is the RSC0 Phase 2 target.]

TIER 2, GABCKE-LEVEL (new analytic module). Exploit the odd-cubic cancellation (second-order saddle expansion): constant <= 0.127
t^{-3/4} (Gabcke's K = 0), possibly toward the measured 0.02. delta* / 4.5 from the seam value at every height: 0.053 -> 0.012 at
1e4, below the floor 0.018, so the template is mesh-bound EVERYWHERE and the ladder is future-proof to the mesh's own limit; K = 1
(0.053 t^{-5/4}) buys another ~15x and is only needed past ~1e6. Work: weeks; this is the formalisation task G-N9 names. The proof
is the verification; Gabcke becomes a pointer. [Lead: out of scope for RSC0; recorded.]

In every tier the local mesh refinement at close pairs is a co-requisite past the crossover (bb's point): tier 0 needs it above
~4e4, tier 1 above ~2e4, tier 2 everywhere.

## 3. What this does to the decision
- Tier 0 is not a decision; it is a correction the lead can make now (the sharper theorem already exists and is axiom-clean). It
  also changes T's refusal numbers above 1e4 and should be re-run before the gate's hand-off figures are quoted again.
- Tier 1 vs tier 2 is the real choice: tier 1 buys the H11K-height regime almost to mesh-bound for days of work; tier 2 buys
  everything for weeks. If the ladder is meant to climb past ~1e5 with the Turing template, tier 2 is the one with the measured
  payoff; if the template's purpose is the method (as the h11000 read-back recorded), tier 0 + tier 1 suffice.
- The absolute floor for any proof is the measured ~0.02 t^{-3/4}; Gabcke's 0.127 is itself 6x above it. Nobody should promise
  better than ~0.05 without a second-order analysis.
- The contrarian's earlier "0.30" figure is the constant at which delta* at 1e4 reaches the mesh floor 0.018 (delta* ∝ sqrt(c):
  0.053 x sqrt(0.30/2.6) = 0.018); to be re-derived from T's own fitted law before relying on it.
Labels: tier constants are COMPUTED by hand from the Lean statements; T validates tier 0 in its harness before anything is quoted;
tiers 1-2 are estimates of achievable constants, not results.

## Dated correction (author's own, 2026-10-15, after RSC0 Phase 1; pre-edit copy out/C0_CONSTANT_SCOPING_pre_corr.md)
RETRACTED: (a) "(2 pi)^{3/4} = 3.963" (it is 3.9686; exact t-constants 1.5874 and 2.5796); (b) "the dominant exploitable loss is the
odd-cubic cancellation": replaced by the ledger's mechanism, opposite signs of the linear and cubic amplitude terms on the
steepest-descent line with the loss a triangle inequality (x1.75), elementary; the cancellation is absent at p -> 0 where the
remainder peaks; (c) "Tier 2: toward the measured 0.02": wrong. The ledger's exact K = 0 coefficient reproduces Gabcke's
-Psi'''(p)/(96 pi^2) with max 0.120 t^{-3/4}, so 0.127 is essentially SHARP at K = 0; 0.02 is the typical size, 0.12 the worst case
over p. Tier 2 reads "<= 0.127, sharp at K = 0; anything below needs K = 1 (0.053 t^{-5/4})".
ACCEPTED: Tier 1 lands at 3/5 (t >= 1e4) and 21/25 (seam) with |rsE1| <= 0.068/a and |rsJ| <= 4/5; my 0.5 was slightly optimistic.
Payoff: delta*(3/5) at 1e4 = 0.0255 -> per-band refusal ~0.06 (sharp GUE), consistent with the ledger's ~0.07; below 1e4 the seam's
21/25 governs: delta* = 0.030, refusal ~0.10; both 5-7x below the as-emitted 0.44/0.51.
FLOOR COINCIDENCE: the architecture floor for any 2|rsE1|-shaped bound, 0.303 (verified 0.317 at 1e4), equals the constant at which
delta* at 1e4 meets the 1/64 mesh floor (0.30); two independent numbers, so a coincidence, but the consequence is exact: pushed to its
floor the present architecture reaches mesh-bound at 1e4 and not one step further; past Tier 1 the next lever at 1e4 is the mesh
(local refinement) or K = 1, not the constant.
95248 under 3/5: margin 1.32e-4 at t = 7.5e4, ratio = 0.92 x 2.6/0.6 - hw/margin = 3.99 - 1.39 = 2.6 > 1 with the recorded hw 1.84e-4:
passes at 1/64; the hw caveat is live only for the 1.587 tier.

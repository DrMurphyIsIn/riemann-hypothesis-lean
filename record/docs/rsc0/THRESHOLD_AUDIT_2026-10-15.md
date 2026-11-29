> **SUPERSEDED by RSC0 Phase 2's route (2026-10-15, at the author's request):** commit 3d84c47df proves the sharp chain from
> t ≥ 4250 (a ≥ 26) with ONE NEW near-zone lemma valid for every 9 ≤ a0 ≤ a (split at |v| = a/3), not by re-tuning the old a ≥ 39
> lemma, so the literal list below is history for that proof, not a constraint. Pre-edit copy out/THRESHOLD_AUDIT_pre_superseded.md.

# Threshold audit ledger: can the RS C0 remainder chain be stated below t = 10000? (contrarian, 2026-10-15)
Author: the Riemann contrarian session ([session id]); saved verbatim by the lead. Read-only audit; all numbers
COMPUTED; tested on the EXISTING main chain against origin/main 3444b6114. It refutes three of the author's own earlier claims
(the "t >= 7900 gives a >= 35.5" pairing; the hε2 1/8000 fix; the "floor 32"). conjecture1_proved = False.

## 1. Corrections to the author's amendment
- C1 (pairing). "t >= 7900 (a >= 35.5)" is FALSE: 2 pi 35.5^2 = 7918.38, so t >= 7900 gives only a >= 35.4588 (true pi), and only
  35.4114 certifiable with pi_lt_d2. rsAlpha_ge at 35.5 needs t >= 7940 (pi_lt_d2: 6.3 x 1260.25 = 7939.575) or t >= 7919 (pi_lt_d4).
  Alternative: keep t >= 7900 with a0 = 177/5 = 35.4 (6.3 x 35.4^2 = 7894.9). Both cover the Turing template (from 7962.75).
- C2 (hε2). "c ~ 0.152, needs 1/8000" is WRONG. The constant is exactly 1/(8a^2) (AM-GM: n/(2a) <= n^2/2 + 1/(8a^2)). At 35.5 it is
  1/10082 <= 1/10000, so exp(1/10000) STAYS. But it is the BINDING constraint of the whole chain: a >= sqrt(1250) = 35.3553. Margin
  at 35.5 is 0.145; at 35.4 it is 0.045 (thin).
- C3 (floor). "floor a ~ 32 where the phase budget binds" is wrong for literal-only changes: at a = 32 both hε2 (1/8192 > 1/10000)
  and the far-tail quintic step (1800/x^4 = 0.0116 > 1/100) fail. Reaching ~31.85 (phase floor 5000/157) needs wider numeric changes
  (exp(1/8000), 8000/7999, rebalancing the internal 17/100 + 1/100 split or a 6th-order Taylor tail). Not recommended.
- C4 (far tail). "Negligible" is true in value (6e-9 at 35.5) but the Lean ROUTE breaks: hx29 (29 <= x, x = pi a^2/162) needs
  a >= 38.67; at 35.5, x >= 24.43. Literal 29 -> 24 required.

## 2. Complete literal list (every a0-dependent site; critic re-scanned lines 1-830)
- hypotheses (ha : 39 <= a) at 483, 572, 609, 659: 39 -> 71/2.
- rsAlpha_ge_39 at 719-722, used at 734: 10000, 39 -> t >= 7940 (pi_lt_d2), since 6.3 x 35.5^2 = 7939.575.
- hε1 h1 at 514: 78 -> 71. hε1 needs only a >= 11.18.
- hε1 h3 + hint at 517: 78, 10/78 -> 71, 10/71. Discriminant -4541/2520500.
- hε2 h1 at 524: 78 -> 71.
- hε2 e1 + hint at 526: 12168 = 2 x 78^2, 1/78 -> 10082 = 2 x 71^2, 1/71. Exact identity.
- hε2 e2 at 527: 3042 = 2 x 39^2 -> 2520 (<= 2520.5). v^2 coefficient 605/504 <= 5/4.
- hε2 close at ~539-540: 1/10000 unchanged. Slack 1/10000 - 1/10082 = 8.1e-7. This is the BINDING site.
- E1_const_le ha2 at 688: 1521 = 39^2 -> 1260 or 5041/4.
- E1_const_le hx29 at 689 and 712: 29, 29^4 -> 24, 24^4. 1800/24^4 = 0.0054 <= 0.01.
- Unchanged, a-independent at this range: 579 (needs a >= 9), 693 (a >= 25.8), 766 (phase, a >= 31.85; 0.0359 <= 0.04).
Budget at 35.5 (Lean route, all changes applied): E1 = 0.1669 + 0.0054 = 0.1724 <= 9/50; headline 1/25 + 2 x 9/50 = 2/5, unchanged.
True values: E1 x a = 0.16683; headline x a = 0.3695 (slack 0.030). Pi-tight but a0-INDEPENDENT constants (no change, note only):
1/20 <= 17/4 - 4pi/3 (:516, tight with pi_lt_d2), 4pi/18 <= 7/10 (:536, tight), 4pi - 5/2 >= 10 (:569), (2pi)^{3/4} <= 4 (:800).

## 3. Downstream (critic)
- The phase discharge has NO threshold: ThetaConverge.convergence_obligation, ZeroSignDecomp.gamma_r_polar_t (needs t != 0) and
  RSDesignTheta.theta_sub_thetaMain (needs 0 < t) are threshold-free, and RSSeam_Bridge runs the identical discharge from 509. The
  upstream RS_B3 lemmas (rs_remainder_exact, t_eq_rsAlpha, rsFrac_lt_one) have no threshold either.
- RS4_Z.lean:22 tpow_le (10000 <= t, t^{-3/4} <= 1/1000) is RS4's own checker floor (RS4_Sound :115); unaffected unless RS4 is
  reused below 10000.
- RS4_Z.lean:43 calls RSInt.rs_Z_C0 positionally, so weakening rs_Z_C0's hypothesis needs a (by linarith) adapter there.
  RS_AxiomGuardB3.lean:67 (#print axioms RSInt.rsAlpha_ge_39) breaks on rename.
- RSSeam_B3Bound has its own threshold copies (ha : 9 <= a) and reuses only threshold-free main lemmas.
- Stale t >= 10000 docstrings: RS_B3Bound 6/12/31/658/724/810; RS_Bridge 7/18/41; RS_AxiomGuardB3 13; RS4_Z 9-10; RS5_Eval 7;
  RSSeam_Bridge 15.

## 4. Recommendation for RS_B3Sharp
State the sharp chain with a0 = 71/2 and t >= 7940 (pi_lt_d2), or t >= 7919 with pi_lt_d4. This covers the template (from 7962.75)
with a 0.145 margin over the binding hε2 constraint in the existing chain; prefer it to a0 = 35.4 with t >= 7900 (margin 0.045).
Add NEW lemmas (rsAlpha_ge_355 and *_sharp variants) beside the old ones, so rs_Z_C0, RS4_Z:43 and RS_AxiomGuardB3:67 stay
untouched (no adapter, no rename). In RS_B3Sharp re-derive the binding constraint first: with |rsE1| <= 0.068/a the AM-GM constant
1/(8a^2) still enters hε2 the same way unless the near-integrand bound is restructured, so check sqrt(1/(8 x the exponent budget))
against 35.5 before building.

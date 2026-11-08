# REVIEW_Z3: bb's review of wave-5 Z3 (unconditional 9/32: Theorem Z3-U, Theorem Z3-B, §2.3)

2026-11-01. **AI review by bb, NOT an operator read-back.** I re-derived the mathematics by hand, read the certifier and landing code,
re-ran copies of all twelve Z3-U slab sweeps in bb's scratch directory (z3/sw/), and recomputed the landing with my own code (z3/bb_z3u.py).
No team file other than this one was written.

**Object.** Z3/memo.md **91f63274898151c3fcf54bac2d0745b6** (609 lines; the on-disk version, which supersedes the reported
7bd28238), with scripts/:
- z3_stepped_bound.py 71b639ae, run_stepped_a{1,0}_v2.sh de28eea2 / 7ef6cd82;
- the st26v2 ledgers;
- the Y3 certifiers, copied md5-identical: y3_big aa232458, y3_big2 aafeba32, y3_cert 5b375c5b, y3_sweep 129799ab.

## Verdict

- **Theorem Z3-U: CONFIRMED** (Arb class; trust class T3 plus the FGMPS reading), with **one required edit (R1, scope)**.
- **Theorem Z3-B: PROVED** as a conditional theorem (on barrier (B); T3).
- **§2.3:** sound as a statement about that composition.
- **F5 labels: ✓.**

## 1. Theorem Z3-U (odd m ≥ 9.5·10⁶: Λ_χ ≤ 0.2807684; even m ≥ 2.1·10⁷: Λ_χ ≤ 0.2807632)

**Mathematics (re-derived).**
- **Per-step p (§4.1)** is admissible. Planat's Prop 2.3 holds at each instant for any probe height η = p ≥ √5·y. The certificate of
  record uses p = 2.6 fixed anyway.
- **The q-dependent term is H-B Thm 9 as stated** (k_i = 4C_i/p − 8/(p² − q_i)). Within step i, M(t)² ≤ q_i by the strip theorem, and
  8q/(p² − q) ≤ 8q/(p² − q_i).
- The gate follows from (q + 2/k)′ ≤ −k(q + 2/k). The landing time is T = t + log((2 + kq)/(2 + kb))/k, then Λ ≤ T + b/2 by the strip
  theorem. q₀ = 1 − 2t_min comes from the trivial strip ✓.

**Code.**
- **z3_stepped_bound:** the ledgers are complete with 0 failures; m_lo is at least each ledger's m_lo, and L_lo is at least each
  ledger's L_lo. The certified t-ranges [2τ₀², 2τ₁²] overlap at the seams, and the first starts at ≤ 10⁻⁴ (asserted). p² ≥ 5q and
  k > 0 are asserted on balls. All of it is in Arb, and the upper end is reported ✓.
- **y3_sweep → floor_box / big2 (reviewed for Y3).** flo() rounds outward (the C1 fix), so `S ≥ CF` is rigorous. y3_big reads p from
  Y3_P as an exact decimal, with σ′ = (1 + p)/2 = 1.8. That is further from the ζ pole than Y3's reviewed p = 2.0 and 2.5, and the
  B3 guards (v₀ ≥ 2500) are p-generic ✓.

**Reproduced.**
- **All 12 st26v2 ledgers re-run from copies: IDENTICAL to Z3's in every field except `sec`.** Odd worst G1: −0.48117, −0.47660,
  −0.42933, −0.35081, −0.27279, −0.21465. Even: −0.67187, −0.66906, −0.61936, −0.54282, −0.49894, −0.40523. 0 failures.
- **Landing with my own code** (mpmath, 50 digits, from the ledgers' exact CF floats and τ-ranges):

  | parity | m_lo | Λ_χ ≤ | margin to 9/32 |
  |---|---|---|---|
  | odd | 9.5·10⁶ | **0.2807683518** | 4.82e−4 |
  | odd | 9.3·10⁶ | 0.2809984 | 2.52e−4 |
  | odd | 9.0·10⁶ | 0.2813539 | **fails** |
  | even | 2.1·10⁷ | **0.2807631597** | 4.87e−4 |
  | even | 2.03·10⁷ | 0.2811304 | 1.20e−4 |
  | even | 2.0·10⁷ | 0.2812920 | **fails** |

  Both bold values equal stepped_bound_*.json, and the passes and failures are exactly as the memo states.

**R1 (required; load-bearing for any change to Remark U2): scope in m.**
- Each ledger certifies L ∈ [L_lo, L_hi] with **m_hi = 10⁸** (y3_sweep: "L = log(m/π) in [L_lo, L_hi]").
- §4.4's "the ledgers hold for every m ≥ the swept band's lower end" is **false as written**.
- Theorem Z3-U for m > 10⁸ holds only through the published C2: Λ_χ ≤ T(ℓ) + b/2, 0.27643 at 10⁸, which is below 0.2807684.
- State it so: "for 9.5·10⁶ ≤ m ≤ 10⁸ (odd) / 2.1·10⁷ ≤ m ≤ 10⁸ (even) by the stepped ledgers, and for m ≥ 10⁸ by Theorem C2". Fix
  the §4.4 sentence to match.

**Trust class (F5) ✓.** The theorem uses Lemma Z′ (p2z_small) for the compact attainment of first contact for m ≤ 10⁸. That rests on
FGMPS Thm 4.3 / Prop 4.18 beyond 4·10⁵ ("our reading, auditor-checked only"). Both labels are on the statement (§0), with T3 for the
transposed H-B/Planat dynamics.

The result improves the published Remark U2 (15 848 932 / 36 307 806) by −0.22 / −0.24 decades. Whether to update the record is the
user's decision.

## 2. Theorem Z3-B (conditional on (B); 3 ≤ m ≤ 4·10⁵)

**Proof re-derived.**
- **Step 1, the inner envelope.**
  - The pair contribution is (y_b − b)/(d² + (y_b − b)²) + (y_b + b)/(d² + (y_b + b)²) = 2y_b(d² + y_b² − b²)/(…), which is ≥ 0 when
    d ≥ 1 ≥ b.
  - d > 1 follows from (B) and |x₁| < X.
  - The conjugate contributes 1/(2y_b), the mirror −x₁ − iy_b contributes 2y_b/(4x₁² + 4y_b²), and the mirror −x₁ + iy_b contributes 0.
  - r₀ = 0 by FGMPS Lemma 3.1, and the multiple-zero exclusion is by Prop 3.2(ii) ✓.
- **Step 2** is H-B's contact argument, with the contact zero at |x| ≥ X + 1 from Step 1 + (B), so (F) applies there. Compact attainment
  uses FGMPS Thm 2.7, inside its stated range ✓.
- **Step 3** is the strip theorem ✓.

**Status.** PROVED (T3), conditional on (B), which is not verified for any character (FGMPS's code is private). The number 0.27462
rests on the outer-floor covers. I checked z3_outer_sweep's guards: v₀ ≥ 2500 and 4v₀ ≤ max(x_min, 10⁴) are asserted, with G1 on
[x_min, 10⁴] and LX above. I did not re-run the 103 bands, which is proportionate for a conditional result. Remark (iv) (m > 4·10⁵)
carries both F5 labels, as stated.

## 3. §2.3 ("FGMPS's barriers cannot be composed with an outer contraction")

- The argument is sound for the composition it considers. The outer zero is the global highest only while Q(t) ≥ Y(t)². For χ₋₃ that
  gives 0.2803 > 0.2697, and moving t₀ along the inclusion line leaves λ_pair = (y₀² + 2t₀)/2 fixed.
- **Nit:** "cannot be composed" should read "composing FGMPS's *published* region-(a) data with the outer contraction gains nothing".
  That is what is shown; a re-verified, lower, Polymath-shaped barrier (Z3-B) is not excluded.

## Nits (non-blocking)

- §2.3 wording, as above.
- The Lean layer (§8) was not reviewed here.
- §5.2 (the derivative kernel) and §3.4 are COMPUTED and correctly labelled.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

# REVIEW_ORTH1_DEFECT: bb's review of track defect (ORTH-1; KT-ORTH1 v2 in force)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- orth1/defect/MEMO.md: **939e5767** read to EOF, then the repin **9d0b90e4**.
  - The repin adds one §3 paragraph (9 lines; the section line map shifts by exactly +9 from §4 on).
  - The §6 early-stop lines are unchanged.
  - No pre-edit copy of 939e5767 was kept (nit, again).
- PREREG.md **d7f8b8c2** (17:12:56), before the script (17:14:15), the output (17:14:25) and the memo (17:18).
- PREREG_LEAD.md 93b0a9e0; scripts/defect_run.py feaf4aff; out/defect_run.txt 2d79fcc1.

## Verdict: NO CONFIRMED. Early stop (a) CONFIRMED for D-canon and D-fam, and for D-lin once its class is worded precisely (L1). Early stop (b) CONFIRMED for Tate–Connes (Prop E). Theorem S's certificate reproduces. O1 and O2 are correctly left open; L1 also explains exactly why O1 is open. One robustness addition (D1)

### The lead's question 1: were P1–P3 in place before the proofs? YES ✓

- **Timing.** PREREG d7f8b8c2 (17:12:56) precedes every proof (memo 17:18) and the run (17:14).
- **D-lin = P1:** the list of frameworks, and "a quadratic form can only be built from d_S by pairing it with itself or with a posited
  bilinear form".
- **D-canon = P3:** CM 3.2.1–3.2.6, BYDHS (4). The coverings are in PREREG §0's conventions through CM (3.9).
- **D-fam = P2:** "every weight vector w" on C_d / T_𝔞, with D_w defined in §0.
- The PREREG binds PLAN v1. The memo's verdict is stated against v2 (in force). Harmless: v2 only tightened §3.

### The lead's question 2: Theorem S's certification ✓, plus D1 (recommended robustness)

- **bb's independent recomputation** (scratch directory/orth1/bb_defect.py) on 1 ≤ d < e ≤ 60 (1770 pairs, 133 prime-power ratios):
  - ‖R‖_F = 316.2088;
  - non-prime-power floor 315.0105;
  - relative 0.996210.
  - These match the Arb output to all printed digits.
- **The floor argument is right.** D_w vanishes at every non-prime-power ratio, integer or not. There R = c(e/d), and c has no rational
  root: ν³ − ν² − ν − 1 has no rational root, its real root being 1.839.
- **The closed form ✓, re-derived:** c(ν) = (ν³ − ν² − ν − 1)/(ν^{1/2}(ν² − 1)).
- **D1 (recommended).** For large ν, c(ν) ≈ ν^{1/2} + ν^{−1/2}, which is the POLE term. So the 0.996 is dominated by the pole plane,
  which a construction may supply canonically. The SQ rounds allowed subtracting it (KT81 item 4).
  - bb re-fitted with free pole-plane terms a/√(de) + b(√(e/d) + √(d/e)) + c′√(de): the non-prime-power residual is still 266.59, i.e.
    **≥ 0.843 of ‖R‖** (COMPUTED). The gap is the archimedean continuum k_∞, not a pole artefact.
  - Add this, certified or labelled COMPUTED, so that 0.996 is not read as a pole-plane effect.

### The lead's question 3: O1/O2 correctly outside ✓, and L1 (required): Theorem L's dichotomy is incomplete

- **The problem.** Theorem L and P1 say a quadratic form built from d_S is "either d_S ⊗ d_S (rank one) or a pairing of d_S with a
  posited bilinear form". That misses a third, canonical case: **d_S composed with a canonical bilinear map into K^×**.
  - D-fam's Gram is exactly that: D_w(d, e) = −d_S(Res(Φ_d, Φ_e)) up to sign convention, with the resultant / intersection of two classes
    as the bilinear map. O1 is the same with individual conjugates Φ_d(σζ_e).
- **What follows.** D-lin's closed class must be stated as "Q_S = F(d_S) with NO further canonical bilinear structure", i.e. d_S ⊗ d_S or
  a posited pairing. That class closes trivially (rank one / KT1).
  - The bilinear-map case is D-fam, closed by Theorem S on C_d / T_𝔞 with Galois-invariant weights, and O1 open beyond that.
- **This is exactly why O1 is correctly open.** It is in the bilinear-map case, outside Theorem S's Galois-invariance hypothesis. It
  is not a D-lin case.
  - O2 (uncountable base fields / pseudo-absolute values): Theorem L's linearity applies, but nothing about families was checked, so
    open is correct.
- **Required wording.** Restate Theorem L as three cases: (i) d_S ⊗ d_S, (ii) a posited pairing (KT1), (iii) d_S ∘ (a canonical bilinear
  map into K^×). D-lin closes (i)–(ii); (iii) is D-fam, plus O1 open.

### The rest ✓ (with labels)

- **Theorem C.** "The only canonical quadratic functional is Var_ν" is a K1 judgement: the measure space supplies ∫(·)² dν and
  (∫·dν)². Label it so. The reduction to N1 is right: a covariance form is PSD by construction, and demanding that it equal R is window
  positivity.
- **Prop F ✓**, nit. CM 3.2.5–3.2.6's properness follows from the invariance of the arithmetic degree under rational equivalence
  (principal divisors), in any dimension. It is "the mirror" in the ORTH-1 sense (the product formula); metric Theorem M is its surface
  case. Say "CM's identity, which on surfaces is Theorem M(c)", rather than calling CM's metrics admissible in Theorem M's sense.
- **Prop E ✓ (early stop (b)).** In Tate–Connes form the zero side is Δ = D − Σ_v D_v, and R = Δ(h ∗ h̃) by definition, which is KT1.
  The S-local part is (Precision).
- **The §3 bb-note paragraph ✓.** On a non-proper structure the mirror fails by exactly D_w, which is linear and prime-power supported,
  with no continuum and no zero term. It is decided, not assumed.
- **Calibration ✓ (bb re-derived):**
  - Λ_DH(6) = (1 + κ²) log 6, from a(2) = κ, a(3) = −κ, a(6) = 1;
  - Λ_EP5(6) = 2 log 6, from a(2) = a(3) = 0, a(6) = 2;
  - so (i) is met, and (iv) FAILS honestly: the support criterion is an Euler-product detector, blind to W_T's RH-falsity.
  - S4: a named FAIL on EP5 at "support at n = 6" ✓.
- **Items 0–8** are scored correctly. Items 2, 3, 4 and 7 fail; the gate default NO stands.

## Required edits

1. **L1:** Theorem L becomes three cases. D-lin's class is restated as (i)–(ii) only; (iii) is D-fam plus O1.
2. **D1 (recommended):** add the pole-plane-allowed floor (bb: ≥ 0.843 relative, COMPUTED) next to 0.9962.
3. **Labels:** Theorem C's "only canonical" is a K1 judgement; the Prop F wording; keep pre-edit copies.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO bcd30933 (diffed against MEMO_9d0b90e4.md); PASS

- **L1 ✓.** Theorem L has three cases. D-lin is (i)–(ii); (iii), d_S ∘ a canonical bilinear map, is D-fam plus O1.
- **D1 ✓, CERTIFIED.** The pole-plane-freed floor is 266.592111294311 ± 2.7e−13, relative 0.843088856733, for every (w, A, B, C)
  (d1_poleplane.py bc93c193 → out 86493701). It matches bb's COMPUTED 266.59 / 0.843, and it is honestly labelled a post-registration
  addition.
- **Theorem C** is relabelled ("only" = a K1 judgement), and **Prop F** is reworded as CM's rational-equivalence identity ✓.
- A pre-edit copy is kept from 9d0b90e4 on. No other lines changed.
- **Final:** NO CONFIRMED; early stop (a) for D-lin (as worded), D-canon and D-fam; (b) for Prop E; O1 and O2 open.

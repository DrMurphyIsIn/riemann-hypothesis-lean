# RK-3 track DH: pre-registration (agent DH, 2026-11-06)

Binding: rk3/RULES.md; rk3/PLAN.md (KT-RK3 §4 IN FORCE); DH/PREREG_LEAD.md 9cf3bbf9 (not edited). conjecture1_proved = False.
Written BEFORE any proof write-up and BEFORE any deciding computation. Never edited after its md5 is sent (amendments go to
PREREG_AMEND.md).

## 0. Inputs read before this file (input only; nothing below is a result)

- Record: rk3/S/MEMO.md 52977570 (rev 2; Theorems X̃, B0, H-BC, OPEN list); rk2/A/MEMO.md 8195263e + REVIEW_RK2_A0
  (Theorems C, D, D′, O, O′); rk2/B/MEMO.md fad25f25 (real-zero Epstein pairs); CORE.md 066f9c35 (:30–32 Conrey–Iwaniec, :63 DH
  direction, (Reach)); KT_INDEX KT53/KT60 rows (Siegel-first declaration).
- At source this session (alphaXiv full PDF pages):
  - BGTZ = Benli–Goel–Twiss–Zaman, arXiv:2410.06082v3 (all 15 pp.): Cor. 1.1 (c₁ = 10, c₂ = 1, c₃ = 107, c₄ = 1/16; q > 400 000,
    T ≥ 4, β > ½, |γ| ≤ T), (1.2) McCurley's region 1/(10 log max{q, q|t|, 10}) with at most one zero of L_q, Thm 1.3, Thm 2.7
    (Bordignon, B = 100, ε = ½), Lemma 2.8, the proof's positivity inputs (4.2)–(4.3), (5.4).
  - LZZ = Lu–Zaman–Zhao, arXiv:2602.03626v2 (pp. 1–5, 7, 9, 11, 13, 17–21): Thm 1.1 (no real zero in σ ≥ 1 − 1/(5 log q),
    q ≤ 10¹⁰, quadratic χ), Cor. 1.2, the Platt (q ≤ 4·10⁵, σ > 0) and Watkins (odd χ, q ≤ 3·10⁸, σ > 0) statements as quoted there.
  - Kadiri math/0510570 (abstract only); Conrey–Iwaniec math/0111012 (abstract only).

## 1. Classes this memo intends to close (hypotheses fixed here)

- **𝒟_DH⁺ (detectors with dichotomy zero-side input).** A detector for a real zero ½ + η of L(s, χ_D) on g ∈ V_L whose final
  certificate is B(g, F) + E < 0, where B(g, F) is S's 𝒟_0 expression (S §2.1, F even, F ≥ 0, F̂ ≥ |ĝ|² on ℝ, explicit formula
  valid) and E ≥ 0 is any payment for zeros allowed off the line by the hypotheses. The hypotheses are: case (i) "an exceptional
  β₁ of L(s, χ_{D₁}) exists" with BGTZ Cor. 1.1 / McCurley's region as the only information on off-line non-real zeros; or case
  (ii) "no exceptional zero for the modulus" (McCurley's region alone).
- **𝒞_DP (certification with dichotomy input).** Class-C certification laws (rk2/A) that may in addition use any CITED-READ
  statement of the dichotomy (LP uniqueness, DH region, Lemma 2.8, Bordignon) as an extra hypothesis.
- Not in scope (left OPEN, as S §6 item 1 lists them separately): zero-counting / zero-density detectors that do not use a
  majorant F, large-sieve inputs.

## 2. Predictions (with falsifiers). "Success" = a dichotomy source that buys something for windows; the tests PASS on success.

- **T1 (does DH prove D′'s far field?).** Define δ_DH(q, T, ε₁) := log(c₄/(ε₁M))/M, M = 10 log q + log T + 107 (BGTZ (1.3)). A
  source that PROVES (F_h) must give δ = ½ at all |γ| ≤ h₀ (no zero with β > ½). Prediction: sup over q > 4·10⁵, T ≥ 4 and
  admissible ε₁ ≥ 100/(√q log²q) of δ_DH lies in [0.045, 0.06]. Falsifier: sup ≥ 0.25 (DH alone would then be half-way to F_h).
  T1 PASSES (success) only if sup ≥ ½; predicted to FAIL.
- **T2 (DH non-vacuity threshold).** Predicted: δ_DH ≤ 0 (no content) at ε₁ = Bordignon's minimum for log q below some ℓ₀ with
  ℓ₀ ∈ [15, 40]; and DH beats McCurley's 1/(10 log(qT)) only for log q above some ℓ₁ ∈ [20, 80] (at T = 4).
- **T3 (displaced-far-field detector D″).** With the off-line zeros of L(s, χ_D) allowed up to η_ρ ≤ ½ − δ_DH (the DH-region) and
  paid by |ĝ| bounds and the HSW count (CITED-RECORD rk2/A :233), the smallest firing window L_D″ satisfies L_D″ ≥ 30 for every
  ℓ ∈ [12.9, 2995] even with the most favourable admissible ε₁; hence L_D″ > 8 ≥ every certified L_cert there. Falsifier:
  L_D″ ≤ L_ceil(ℓ) + 1 at some ℓ in the range (that would be a CANDIDATE: STOP).
- **T4 (barrier, PROVED expected).** Every 𝒟_DH⁺ detector fires only where ℓ < X̃_η(L) (S Theorem X̃), so Theorem B0's no-overlap
  conclusion holds for 𝒟_DH⁺ on ℓ ∈ [12.9, 2995.455). Falsifier: a step of S's X̃ proof that uses (Iso_K) itself rather than the
  form of B(g, F) (then the reduction fails and T4 is MISS).
- **T5 (monotonicity).** Case (i)'s zero-side hypotheses are implied by (Iso_K) plus "no other real zero above 1 − δ_DH", so no
  detection theorem under case (i) fires earlier than the best one under that Iso-type hypothesis. Expected PROVED.
- **T6 (prime side).** No CITED-READ dichotomy statement constrains any χ_D(p), p ≤ e^{2L}, at polylog scale; so 𝒞_DP has the
  same class ceiling as C (Theorem O) and Corollary O′ still binds. Falsifier: a read statement that forces a split prime
  p ≤ (log|D|)^A for all but one D per range (that would be a CANDIDATE: STOP).
- **T7 (combined strength).** The combined statement is exactly explicit Landau–Page: for every Q ≥ 3, at most one fundamental
  D < 0 with |D| ≤ Q has a real zero β > 1 − 1/(20 log Q) (from McCurley's region applied to the modulus lcm), plus DH repulsion
  for the others; windows add nothing. Registered expectation (lead): Landau–Page strength. Any gain = CANDIDATE: STOP, report,
  claim nothing.
- **T8 (verified ranges).** Case (i) is verified empty for |D| ≤ 10¹⁰ (LZZ, unrefereed, not reproduced) and real zeros are absent
  for |D| ≤ 3·10⁸ (Watkins via LZZ); so on ℓ ≤ 23.03 the dichotomy is decided (case (ii)) and B0's race there concerns no real zero.

## 3. Failing controls (registered)

- **FC-A (F_t, rk2/A §6.6; σ₀ = 0.8, 0.95 at D = −20).** No law of this memo may exclude its planted real zero. The BGTZ/McCurley
  inputs must fail on F_t at a named Euler-product step (a(n) = Σ_{d|n}χ₁(d) ≥ 0 multiplicative, BGTZ (4.2)–(4.3); Λ ≥ 0).
- **FC-B (B's Epstein pairs, D = −232, −235, −403, −427, real zeros β = 0.66366, 0.66993, 0.81460, 0.82375).** Not excluded by any
  law here; the failing input must be named (multiplicativity: e.g. a(119) ≠ a(7)a(17) at −427; c ≥ 0 holds there to n ≤ 400, so
  positivity alone must NOT be the step named).
- **FC-C (FC4 planted pairs, formal).** Not excluded; they are not L-functions, so no dichotomy statement applies.
- **FC-D (Siegel ineffectivity).** Every constant must trace to an effective source (McCurley 1/10, Bordignon B = 100 at ε = ½,
  BGTZ Cor. 1.1). BGTZ Cor. 1.2 (ineffective) and Siegel's ε < ½ are NOT used. A statement uniform in D that bounds 1 − β₁ below
  better than Bordignon's |D|^{−1/2} scale would be a CANDIDATE (STOP).

## 4. Deciding computations (Arb, python-flint 0.9.0, [local venv]; BLAS threads 1; 1 worker)

- dh_arb.py: (a) certified upper bound for sup δ_DH (grid in ℓ = log q plus a proved monotone tail bound); (b) ℓ₀ and ℓ₁ of T2;
  (c) L_D″(ℓ) of T3 on an ℓ-grid, with a proved monotonicity step; (d) the controls' numbers (McCurley/LP thresholds at the
  control conductors). Budget ≤ 0.2 CPU-h of 2. Output DH/out/*.out with a DONE file.

# RK-4 track M0: PRE-REGISTRATION (multi-height window laws W^P_T)

Agent M0, 2026-11-07. Written BEFORE any literature read for this track, any proof write-up and any deciding run. Never edited after
its md5 is sent; changes go to PREREG_AMEND.md. conjecture1_proved = False. Nothing here is progress on RH.
Binding: rk4/RULES.md; rk4/PLAN.md §1 M0 and §4 (KT-RK4 DRAFT); M/PREREG_LEAD.md 996a3420 (not edited).
Inputs read to EOF before this file: rk3/H/MEMO.md (aaec161f line) + REVIEW_RK3_H0; rk3/S/MEMO.md; rk3/GATE_RK3.md;
dq1/W1/W1C_memo.md + its erratum (REVIEW_W1C aee8db6e: valid 4.7 / 33.1); CORE.md v18.4 ((Derived sign lost), (Reach), (Phase)).

## 0. Objects (fixed here)

- Weil form and height localisation exactly as rk3/H §1: W_T(φ) = Q(φe^{iT·}) = R^{(T)}_{c_T}(φ), φ real BV, supp φ ⊂ [−L, L],
  class S_L(κ) (Var φ ≤ κ‖φ‖, end jumps included), κ = 4. C_φ(t) = ∫φ(x)φ(x+t)dx.
- **Non-negative trigonometric polynomials.** P(θ) = Σ_{j=0}^{J} a_j cos(jθ) ≥ 0 with a_j ≥ 0; A_1 := Σ_{j≥1} a_j, P(0) = a_0 + A_1.
  Registered family: dlVP (3, 4, 1); Fejér K_J (J = 2, 4, 8); the extremal "EFS" polynomial |Σ_{k=0}^{J} sin(π(k+1)/(J+2))e^{ikθ}|²
  (J = 2, 4, 8), normalised a_0 = 1. Literature polynomials (Stechkin / Kadiri / Mossinghoff–Trudgian) enter only the classical
  calibration, as read at source.
- **Multi-height form.** W^P_T(φ) := Σ_j a_j W_{jT}(φ) (the j = 0 term is ζ's height-0 form, with the pole).
- **Joint phase class 𝒥_T.** Patterns c^{(j)}(n) = Λ(n)e^{−ijθ_n} at height jT, with ONE phase θ_n per prime power used at every
  height (θ_n arbitrary); sub-class 𝒥_T^× with θ completely additive (ζ at height T: θ_n = T log n). The phase-free counterfeit
  class ℱ_T: independent phases θ_n^{(j)} at each height j ≥ 1 (the joint constraint dropped); height 0 stays aligned.
- **N-cone.** N_L(κ) := {φ ∈ S_L(κ) real : C_φ(log n) ≤ 0 for every n ≥ 2}. Witness/detector: the two-bump
  φ_δ = 1_{[−L,−L+δ]} − 1_{[L−δ,L]}, δ ≤ log 2, L ≥ 3δ/2 (κ = 4/√(2δ)).
- **1-line (strip-positive) family 𝔉(x0, V).** Even real BV kernels h, supp h ⊂ [−x0, x0], Re ĥ ≥ 0 on the closed strip
  |Im z| ≤ ½ (every possible zero contributes ≥ 0), Var h ≤ V·h(0), used with the same P at heights jT. This is the de la
  Vallée Poussin / Heath-Brown / Kadiri mechanism in Weil normalisation.
- **(Iso)** as W1C: every zero other than the target pair ½ ± η + iγ₀ is on the line.

## 1. Sub-classes I intend to close, with their hypotheses (stated now)

- **H-S (joint class on all of S_L(κ)).** Hypothesis: the aligned member θ ≡ 0 lies in 𝒥_T^× and attains max P = P(0), so the
  joint ceiling equals the single-height ceiling up to O(1) in e^L: L^P_ceil(T) − L_ceil(T) → 0. The joint constraint does no work
  on S_L(κ) as a whole.
- **H-N (N-cone).** Hypothesis: on N_L(κ), for EVERY pattern in 𝒥_T (every T), W^P_T(φ) ≥ Σ_j a_j[pole_{jT}(φ) + arch_{jT}(φ)]
  ("pole law"; primes dropped as ≥ 0 since P ≥ 0, Λ ≥ 0, C_φ ≤ 0). On N_L the height-0 pole is NEGATIVE (anti-pole) and is the
  only cost. The law is sharp up to prime powers (Liouville joint member θ_p = π, where P(π) = 0 for dlVP). Single-height N-cone
  ceiling (anti-aligned member) sits lower by log(A_1/a_0) + o(1) in L.
- **H-D (detection on the N-cone; CONDITIONAL on (Iso)).** With the two-bump detector at T = γ₀, the pole law and W1C-type Ξ̄
  bounds for the on-line zeros near 0, T, …, JT, an off-line zero is excluded iff a_1·(zero term) beats a_0·(pole) plus O(A log T).
  Hypothesis: this excludes ½ − η < ε_P(T) with ε_P(T)·log log T → ½ log(a_1/a_0) (dlVP: ½ log(4/3) = 0.1438; sup over P:
  ½ log 2). Without (Iso), off-line zeros near jT contribute with indefinite sign and magnitude comparable to the target; no
  unconditional input at O(1) height windows is expected (cluster obstruction).
- **H-X (dichotomy).** Hypothesis (to PROVE): in 𝔉(x0, V), success of the 3-4-1-type argument needs
  x0 ≥ (A_1/(4a_0))·log(T/2π)·(1 − o(1)) (Bochner: k = h·cosh(x/2) is positive definite, |k| ≤ k(0), so pole ≤ 4x0·h(0) while
  arch ≈ A_1 h(0) log T). So unconditional multi-height laws live at the classical scale x0 ≍ log T, and window-scale
  (x0 = 2L ≍ log log T) laws are not strip-positive and need (Iso)-type control.
- **H-C (classical calibration).** σ > 1 bookkeeping (W1C Lemmas 3.1–3.3, CITED-RECORD) with dlVP gives 1 − β ≥ 1/(R log T),
  R ∈ [28, 40]. Literature constants are read at source and quoted with location.

## 2. Predictions (numbers registered before any run)

| id | prediction | falsified by |
|---|---|---|
| P1 | H-S: on H0's ladder T ∈ {10⁶, 3·10¹², 10²⁰, 10¹⁰⁰}, the dlVP joint ceiling (aligned cosh witness, H0's certified ρ) satisfies L^P_ceil − L_ceil ∈ {0, 1/16, 2/16} (grid 1/16) | a difference ≥ 3/16 at any ladder point |
| P2 | H-N: L-gain of the multi-height pole law over the single-height N-cone ceiling = log(A_1/a_0) ± 0.15 (dlVP 0.511; Fejér K_4: log 4 = 1.386) at T ≥ 10²⁰ | gain outside the band |
| P3 | Liouville joint member's crossing − pole-law threshold ≤ 1/16 in L at every ladder point with L ≤ 8 | > 1/16 |
| P4 | H-D (Iso): dlVP exclusion width ε(3·10¹²) ∈ [0.004, 0.03]; ε(T)·log log T increasing towards 0.1438 and within a factor 2 of it by T = 10^{10⁴}; η = ½ (the 1-line) excluded at every ladder T | ε outside band, or ε·log log T unbounded (→ STOP, §4) |
| P5 | Phase-free counterfeit ℱ_T: min P_free = a_0 − A_1 < 0, the N-cone law fails, its ceiling is within ± 1/16 of the single-height N-cone ceiling, and the (Iso) race has NO overlap for any η < ½ | any gain or any overlap at η < ½ |
| P6 | DH control: Λ_DH(3) = −κ_DH·log 3 ≈ −0.3121 < 0 and Λ_DH(6) ≠ 0 (CERTIFIED); at a named two-bump φ whose negative lobe holds only n = 3, DH's multi-height prime term has the wrong sign for every T with P(T log 3) > 0, so the pole law FAILS for DH by name, by a certified margin | the law holds for DH |
| P7 | W1C's sinh detector is NOT in N_L for ηL ≥ 1 (C_sinh > 0 on part of the prime range), so with it the multi-height race is the H0 race (gap ≥ 0.6 in L) | sinh ∈ N_L |
| P8 | H-C: my dlVP bookkeeping gives R ∈ [28, 40]; Kadiri 5.69693, Mossinghoff–Trudgian 5.573412, MTY 5.558691 (FROM MEMORY now; to be read) | R < 5.5586 unconditionally (→ STOP) |
| P9 | EFS: max a_1/a_0 over non-negative degree-J P is 2cos(π/(J+2)), attained (PROVED + CERTIFIED for J ≤ 8) | counterexample |

Registered overall reading (failable): on S_L(κ) the lead's (i) MISSES (no gain); on the N-cone it HITS (gain log(A_1/a_0)).
(ii): the j = 0 pole does NOT carry the positivity; on N_L it is negative and is the cost that caps reach and resolution
(a_1/a_0 < 2). (iii): unconditionally the window-scale multi-height laws give NO zero-free region (worse than classical: the
lead's expectation MISSES); the classical region appears only in 𝔉 at x0 ≍ log T; under (Iso) the window laws give the
CONDITIONAL width c/log log T.

## 3. Controls (failing controls named, PREREG_LEAD)

- FC-DH: P6 (DH must FAIL at the Euler-product input by name: Λ_DH(3) < 0, Λ_DH(6) ≠ 0).
- FC-free: P5 (phase-free counterfeit must fall back to the single-height ceiling; the joint constraint is what does the work).
- FC-sinh: P7. FC-reg: H0's ρ table reproduced at 3 grid points from my own Arb prime sums before use (regression).

## 4. STOP rules and how conditional results are treated

- Any UNCONDITIONAL zero-free region at or beyond Vinogradov–Korobov, or of classical shape with R < 5.5586, is a PRESUMPTIVE ERROR:
  STOP, report to the lead, claim nothing.
- The (Iso)-conditional width c/log log T predicted in H-D is beyond VK in SHAPE but rests on an RH-strength hypothesis (every
  other zero on the line); the classical "RH-except-one-zero" heuristic predicts exactly this scale. I will label it CONDITIONAL,
  claim nothing unconditional from it, compare it with that heuristic, and flag it for bb. If a conditional result comes out
  STRONGER than that heuristic scale (ε·log log T unbounded), that is treated as a presumptive error: STOP.
  The lead may rule that the STOP rule covers the conditional result too; I will then stop at that point and claim nothing.

## 5. Runs (deciding), budget

m0_dh.py (P6), m0_efs.py (P9), m0_ceilS.py (P1, FC-reg), m0_ncone.py (P2, P3, P5), m0_race.py (P4, P5, P7), m0_class.py (P8).
python-flint 0.9.0, OPENBLAS/OMP/MKL threads 1, ≤ 4 workers, DONE files, outputs < 5 MB. Expected cost < 0.3 CPU-h (budget 6).

## 6. Mapping to the lead's amendment and KT-RK4 v1.1 (added before the md5 was sent and before any read or run)

§0–§5 were written (10:15:06) without having read M/PREREG_LEAD_AMEND.md 285257f0 (10:06:37), REVIEW_RK4_PLAN_KT.md or PLAN v1.1
(ac2dc7ae). I read them right after writing §0–§5 and add this section. Nothing in §0–§5 is changed; this section binds where it is more specific.
- **Frames (0a).** H-S, H-N and H-D are frame (A) (compact φ, lower-bound certification of W^P_T). H-X and H-C are frame (B)
  (upper bound "zero side ≤ pole + arch", positive at every zero). Every inequality in the memo will carry its frame.
- **Deciding test (amendment item 3 = K-3).** H-S IS the deciding test: the joint ceiling computed at θ = 0 against the single-height
  ceiling, auditing bb's K-1 sketch as a theorem. Registered: no gain beyond O(1/log T) in L (P1). H-N is the
  sign-changing-window term: my N-cone is the extreme case Σw⁺ = 0, where the joint saving (P(0) − 2a_0)Σw⁻ is the whole prime
  term. Registered (P2): this lifts CERTIFICATION on the sub-cone N_L(κ) by log(A_1/a_0) in L, but NOT the ceiling of S_L(κ) (the
  aligned cosh witness still binds there), so it is a "live gain" only together with a detector inside N_L, i.e. H-D, which is
  (Iso)-CONDITIONAL. FC-free (P5) is kept as a check but is NOT the deciding test (amendment item 3).
- **4b (K-4).** I report the j = 0 sign on even windows (POLE_0 ≥ 0; the j = 0 term is a_0·Q(φ), ζ's height-0 form) and on odd /
  N-cone windows (POLE_0 < 0, the cost). Registered: the j = 0 term does NOT supply the positivity in frame (A) on either parity;
  in frame (B) the argument is pole-carried (3/(σ−1) against 4/(σ−β)), the "kept sign" shape is to be stated there.
- **5b (K-5, DMV).** Registered: every frame-(B) input I use holds for Beurling systems, so frame (B) is DMV-capped at the classical
  region (CITED-READ BDV pp. 1–2 via wall9/P/out/refs/BDV.txt :21–39, :52–60). The (Iso)-conditional H-D width c/log log T names
  its non-DMV ingredient: (Iso) itself (DMV's ζ has zeros off the line, with the dlVP region sharp), plus ζ's Γ-factor in the
  frame-(A) archimedean term. It is therefore not a 5b presumptive error, but it is CONDITIONAL on an RH-strength hypothesis and is
  flagged as such (§4).
- **Heath-Brown-type kernel (M0(e), n2).** To be CITED-READ at source if a source is reachable this session; otherwise labelled
  CITED-SECOND with the secondary location, and the frame-(B) re-derivation done with σ > 1 (dlVP kernel n^{−σ}), which needs no
  such lemma (H-C).
- **Scope.** M0 is a SHORT gate (one memo). I will state at the end whether (c) leaves a live gain for M1 (registered: only the
  (Iso)-conditional N-cone gain, which is not an unconditional live gain).

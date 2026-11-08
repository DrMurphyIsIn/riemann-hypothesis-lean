# WALL-4 Gate 0 (lead, session e4), 2026-10-15. S and W CLOSED by bb; gate reviewed by bb (3 fixes applied)

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH.
- **Tracks.**
  - S (Selberg-class axiom audit): wall4/S/selberg.md; reviewed by bb's referee, CLOSED (md5 4d236dd9…).
  - W (the weak target): wall4/W/weak.md; reviewed by bb in two parts, CLOSED.
- **Reviews.** [auditor's tree]/review_wall4_S/ (+ addendum); W reviewed in-session by bb (parts 1–2, applied and logged in weak.md).
- **Telperion.** S's four zero boxes (ZP, ZP5, SH, TW) and TW's pole exclusion are ARB, independently re-done by T
  (S_request_boxes.cert.json); |a_TW(n)| ≤ d₃(n) PROVED for all n. W has no ARB result (its §5 says why).

## Verdict: the wall HOLDS. The Selberg axioms do not escape it, and the weak target is calibrated from the "no" side

**Where WALL-3 left it.** No known object refuted "Γ-FE + FE + Euler product over independent primes + density +
ζ-strength (F)", essentially the Selberg-class axioms. And nothing calibrated the weak target (T^κ for one fixed disc)
from the "no" side.

**What WALL-4 adds.**
1. **S: the Selberg-class axioms, audited.** Verdict NO.
   - Axiom checklists for every fake (PROVED / NUMERICALLY CHECKED / FAILS, with evidence). DH and EP5 fail only the
     Euler product; ZP and ZP5 fail only ϑ < 1/2; SH fails two axioms, TW fails (ii) and (iii), SYM four.
   - TW's (iii) failure is ARB (TW(1−ρ̄0) ≠ 0); its (ii) failure is unconditional (trivial-zero poles at ρ0−1−2k).
   - **Survey statement, scoped:** among the fakes examined (DH, EP5, ZP, ZP5, SH, TW, SYM), every one that keeps the
     standard FE fails density, and every one that keeps density breaks the FE or (ii). As a general statement this
     would be essentially GRH for S; it is NOT claimed.
   - "S axioms + density ⇔ GRH(S ∩ Dens)" is a DEFINITION. The content is: every element of degree ≤ 2 satisfies
     density (Kaczorowski–Perelli; Kaczorowski–Kulas for degree 1, CITED). Degree ≥ 3 is open for the class.
   - **Limitation, stated plainly:** if GRH holds for S, no fake satisfies all five axioms plus density, so calibration
     is silent for a mechanism using all of them. That silence is not evidence either way.
   - **TW_fix** (primes p < 101.6 untwisted; a(n) > 0, min 0.0075) is the resonance calibrator; the raw TW's 1170
     negatives are explained (odd number of p ∈ {23, 53} to the first power; γ0 to full precision).
   - **§4.3, CLOSED:** under RH, TW fails the weak target (W1(a) is the meromorphic Rouché step; meas E(T) ≤ 2r for
     r < 0.35). A valid kill for any RH programme, not an unconditional counterexample.
2. **W: the weak target, calibrated.** Verdict GO (for the calibration; bb: SOUND): the weak target is NOT a consequence of EP + (R) + density.
   - **Theorem W1 (PROVED):** sub-polynomial zero count in the strip ⇒ the weak target fails; finitely many ⇒ meas E(T)
     bounded. Only meromorphy on the strip is used.
   - **Proposition W2 (PROVED):** the converse is false. BZ·(1 − 2^{β0−s})² has ≍T zeros in the strip yet
     E(T) ⊂ [0, r). "Weak target ⇒ ≥ T^κ zeros" is necessary, not sufficient.
   - **Lemma W3 (PROVED):** Bohr almost periodicity on a strip containing D gives κ = 1. Hence an object with density
     and an off-line zero is not almost periodic there; for ζ this is the easy half of Bohr's criterion.
   - **§1.6 (bb's converse question):** BZ∞ with infinitely many sparse off-line zeros. Log-sparse: FAILS. T^η-sparse
     with parity mismatch: FAILS (the cleanest result: ρ0 simple, all other planted zeros double, so a shifted disc
     holds 0 or 2 zeros, never 1). T^η-sparse, simple: CONJECTURED to hold with κ = η. Counting decides the target
     only below every power of T. bb: SOUND, "PROVED in outline" (the discretisation step is unchecked); BZ∞ has
     EP + (R) + density but NOT a proved (F), so it is not a θ-calibrated object.
   - **"No"-side objects:** Selberg zeta with an exceptional eigenvalue (PROVED from CITED-READ inputs; unconditional;
     bb: a strong unconditional calibrator, with Hashimoto universality at zero-free discs and bounded recurrence at s₁
     on the same object), BZ (PROVED), the W2 example, BZ∞ variants, N8 and ζ_A (unconditional, θ = 0), TW_fix (UNDER RH), and for integer coefficients BDR-deletion (KT37, under QRH(0.6); preferred) with TWI
     secondary. DH and the FF fake are "yes"-side.
   - **§3, what a proof of the weak target for ζ would need:** a propagation statement, "one off-line zero forces
     ≥ T^κ zeros in its own strip", using something ζ has that Z_Γ and BZ both lack. Under RH, TW strips the list; and
     UNCONDITIONALLY, WALL-5's N8 and ζ_A (θ = 0, one off-line pair, EP + (R) + density) fail the weak target by W1,
     so ζ-strength (F) is NOT a standalone candidate (bb, part 2). What remains: ζ-strength (F) TOGETHER WITH integer
     multiplicities (arithmetic positions), or a Selberg-class FE. It must also exclude isolated off-line zeros (cf. exceptional
     zeros, where the Deuring–Heilbronn phenomenon points towards repulsion; FROM MEMORY).
   - **Numerics (COMPUTED, float):** BZ_X zero disc, τ ∈ [400, 4000), 0 hits, min sup/m = 2.57. Controls (§4.2): on the
     same object under the same relative rule, three zero-free discs recur on 32–81% of τ (κ = 1 behaviour) while the
     zero disc recurs only at τ < r; so the zero, not a lack of recurrence, kills E(T). Converse (§4.3): the W2 object
     has 89 strip zeros and E ⊂ [0, r); the simple-companion contrast also shows no shape match to T = 400. Caveats:
     the relative criterion is coarse for zero-free discs, and BZ_X is not a faithful proxy for BZ at τ > X^{1/2}.

## New kill tests (numbers final)
- **KT26** Selberg transport (S). Calibration addendum: ZP, ZP5, H (and WALL-6's G) as ϑ-calibrators.
- **KT27** TW-list blindness (S). A mechanism whose inputs TW_fix all has is dead; escape: any input TW_fix lacks
  (an FE with Γ-factors, integer coefficients, (F) at θ ≤ 0.382, or a polynomial EP with |α| ≤ 1). (For real weights,
  N8/ζ_A show (F) alone is not an escape; the list is about what TW_fix lacks.)
- **KT28, KT29** (W; wording as proposed in weak.md §6, confirmed by the lead).

## The uncalibrated core after WALL-4 (consistent with WALL-3/5)
- Under QRH(0.6) (WALL-5's quantitative core): mechanisms using integer multiplicities with pointwise (F) at θ ≤ 0.437 (in
  particular θ = 0), or beyond Prop D's controlled-ratio class, or a Γ-FE not covered by KT30 / Theorem A. (WALL-3's
  disjunction is superseded: N8/ζ_A calibrate real-weight (F) to θ = 0 unconditionally, and BDR-deletion calibrates
  integer coefficients for θ_pw ∈ (0.437, 0.455) under QRH(0.6).)
- For the weak target specifically: a Selberg-class FE, or ζ-strength (F) jointly with integer multiplicities. ζ-strength
  (F) can be dropped as a standalone ingredient: N8 and ζ_A have θ = 0 and fail the weak target unconditionally (W1).

## What this does NOT establish
- No mechanism toward RH survived. Every object is a calibration object.
- The Selberg-class statement "all of S satisfies density" is known only for degree ≤ 2 and is a definition-level
  equivalence otherwise.
- W's calibration of the weak target is from the "no" side only; nothing certifies the weak target for ζ.
- W's numerics are float; W has no ARB result.
- TW's role needs RH for ζ.

## Hand-offs
- WALL-5 D1's D-arith conjecture (Q-C) is the live successor question: its one missing input splits into a
  Lindelöf-on-average mean value (FE-type) and prime-sum/zero independence (LI/GSH-type), per bb; both OPEN.
- WALL-5 (CLOSED) and WALL-6 (Q1/Q2 CLOSED; Q3/Q4 running) continue the calibration of the core.
- Paper, registry and release are the user's call.

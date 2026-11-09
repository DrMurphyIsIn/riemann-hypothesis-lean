# RK-4: multi-height window laws: can the one prime-derived positivity beat the phase ceiling? (round plan, v1.1, KT IN FORCE, 2026-11-07; after bb REVIEW_RK4_PLAN_KT 666d1cf2 K-1..K-6; v1 kept as PLAN_v1_c50e61cf.md)

The lead's plan, on the user's request for another honest attempt on RH. It follows RK-3, which was held open and closed NO
(rk3/GATE_RK3.md e530b3ab). KT-RK4 (§4) is IN FORCE (bb REVIEW_RK4_PLAN_KT 666d1cf2 → 6e3d3c5e PASS, nits n1/n2 applied; put in force 2026-11-07 under the
user's standing approval of 2026-11-06, an internal step). conjecture1_proved = False. Nothing here is progress on RH.

## 0. Why this lead, and the honest expectation

- **Where RK-3 left the single-height laws** (rk3/H/MEMO.md, bb CONFIRMED). On the frequency-localised class, a single-height
  window law certifies up to log log(T/2π) − c. A class ceiling sits at log log(T/2π) + O(1). The BINDING ceiling witness is the
  aligned member c ≡ Λ, i.e. θ_p = 0, p^{−iT} ≈ +1 (rk3/H/MEMO.md :45, :152–161). The Liouville (θ_p = π) witness's ceiling is
  ¼–½ higher and does not bind (:345). [v1 said "aligned at −1": WRONG, bb K-1.] Detection minus certification is ≥ 0.707 for every η, so single-height laws "exclude nothing, not even the
  1-line". RK-3 H0's OPEN list names "multi-height (3-4-1) laws" as untried.
- **The mechanism.** De la Vallée Poussin's 3 + 4 cos θ + cos 2θ ≥ 0 is the one classical positivity that is DERIVED FROM THE
  PRIMES and yields a zero-free region. Combine height-localised forms at 0, T, 2T, … with the coefficients of a non-negative
  trigonometric polynomial, P(θ) = Σ a_j cos(jθ) ≥ 0, a_j ≥ 0. Each prime then contributes Λ(n) n^{−1/2}·P(T log n)-type terms with
  a FIXED sign for EVERY phase pattern. **Correction (bb K-1).** The joint constraint disarms only the Liouville (θ_p = π) witness. The
  binding aligned witness (θ_p = 0) is IN the joint class (jθ_p = 0 for every j). In the window frame the 3-4-1 sign fixes the
  SUBTRACTED prime term (0 ≤ P ≤ P(0)), so bb's sketch (from H0 Lemma H1; unaudited) gives L_ceil^P = L_ceil(T) + O(1/log T). A gain
  is possible only on windows with sign-changing autocorrelation, by (P(0) − 2a_0)·Σ_n w_n⁻; the Schur worst case has φ ≥ 0, where
  w⁻ = 0. The joint ceiling must therefore be computed at θ = 0 FIRST. The lead now expects early stop (a) in frame (A).
- **Two frames (bb K-2).** (A) the RK-3 window frame: compact φ, lower-bound certification of W^P_T on S_L(κ). (B) the σ > 1 kernel
  frame of de la Vallée Poussin / Stechkin / Kadiri / Heath-Brown: an UPPER bound "zero side ≤ pole + arch", positive at EVERY zero,
  effective length 1/(σ − 1) ≍ log T. In (B) the classical region is a KNOWN theorem; re-deriving it is calibration, not exclusion.
- **The honest expectation (registered, failable; revised v1.1).** Frame (A): early stop (a), a proved cap — L_ceil^P = L_ceil +
  O(1/log T), L_cert^P ≤ L_cert, race gap ≥ H0's 0.707. Frame (B): the classical region, pole-carried and DMV-capped (K-5). What
  would falsify this: a joint ceiling at θ = 0 exceeding the phase-free one by more than o(1), or a window-frame law whose
  certification passes L_ceil(T). Either is a CANDIDATE (STOP).
- **Presumptive error.** A result at or beyond Vinogradov–Korobov is a PRESUMPTIVE ERROR: STOP, and bb checks it before any claim.
- **(Derived sign lost) (bb K-4).** a_0 = (1/2π)∫P > 0 is FORCED, so the j = 0 (pole) term is in every admissible law. The
  classical argument is itself pole-carried (3/(σ − 1) against 4/(σ − β)). POLE_0(φ) = 2φ̂(i/2)φ̂(−i/2) is ≥ 0 for even φ and < 0 for
  odd φ, and the j = 0 term is ζ's height-0 form, certified only to L = 1.495 (Y1). A positivity supplied by the pole is clause (ii)'s
  "kept sign that carries no prime" (Bost–Charles) shape.

## 1. Tracks (Fable; at most 3 concurrent including the Telperion overlay agent; RULES as rk3/RULES.md, adapted)

- **M (FULL track): multi-height window laws.**
  - **M0 (theory).**
    - (a) Define the combined form W^P_T = Σ_j a_j W_{jT} on the frequency-localised class (rk3/H's S_L(κ); bb P-1). Do this for
      P = 3-4-1, Fejér kernels, and the optimal non-negative trig polynomials of a given degree (cite the dlVP / Stechkin /
      Kadiri-type optimisations at source).
    - (b) Prove a T-uniform certification law for W^P_T over the JOINT phase class, where each phase vector is (θ_p, 2θ_p, …,
      jθ_p) and so is NOT free. State the role of the pole term (the j = 0 term, at height 0, is ζ near s = 1).
    - (c) Prove the joint class's ceiling, STARTING at θ = 0 (bb K-1): audit bb's sketch L_ceil^P = L_ceil + O(1/log T) as a theorem
      (or refute it), then treat sign-changing windows (the (P(0) − 2a_0)Σw⁻ term). This is the deciding test (K-3).
    - (d) Detection: an off-line zero at height T, distance η, enters W_{T} and makes the combination indefinite. Set up the race
      against W1C Theorem A (valid constants 4.7 / 33.1), including the extra zeros near 2T and 0.
    - (e) Frame (B) calibration: re-derive the classical region via a compact kernel (Heath-Brown 1992 type; bb's pointer is FROM MEMORY, to be CITED-READ at source by M0), and run the
      DMV calibration (K-5). State which frame each inequality lives in.
    - **Scope (v1.1).** M0 is now a SHORT gate. M1 numerics run only if (c) leaves a live gain.
  - **M1 (numerics, Arb, after M0).** Certify W^P_T at a ladder of heights. Calibrate on DH's certified off-line zeros at their heights
    (external/berzai_dh/certs/arb_all_above2000.jsonl), and check certification refuses DH at the Euler-product input (DH's
    coefficients are signed, so 3-4-1 positivity FAILS for DH by name).
- **N (partner, ONE memo): non-majorant detectors** (the family outside RK-3 S's Theorem B0).
  - What do counting / zero-density / large-sieve detectors give when paired with RK-type certified positivity? Count off-line zeros
    in a box through a mollified or large-sieve majorant, not through a single majorant certificate.
  - Registered expectation: zero-density statements of Ingham type or weaker, and no exclusion. Anything beyond the best known
    density is a candidate (STOP).

## 2. Order

1. M0 and N start now, theory first.
2. M1 runs after M0.
3. Then the gate. RK-4 is held open with RK-2 and RK-3 unless the user closes them.

## 3. Common requirements

As in rk3/PLAN.md §3:
- PREREG first, with its md5 sent to the lead BEFORE the first deciding run;
- the test is failable by success, and names a failing control;
- every claim labelled, with Arb numerics;
- the DH soundness control, applied at the Euler-product input and through the margin.

## 4. Kill test KT-RK4 (IN FORCE): KT-RK3 v1.1 (rk3/PLAN.md c3709403 §4) applied verbatim, with additions

KT-RK4 = KT-RK3 items 0–7, with "height-localised window" read as "multi-height window combination W^P_T".

Additions:
- **0a (bb K-2).** Item 0 names the frame: (A) the window frame or (B) the σ > 1 kernel frame. A track mixing frames states where
  each inequality comes from.
- **4a.** The joint phase class is stated exactly: every θ in the torus over the primes used (the Kronecker closure of ζ's
  phases). Realisability at a given T is H0 Theorem R's open question, and no law may rely on it.
- **4b (bb K-4).** State whether the j = 0 term supplies the positivity. If so, that positivity is the completion's, the (ii)
  "carries no prime" shape. State which windows (even or odd) the law covers, and the j = 0 sign on each.
- **5a.** Calibration adds the classical benchmark: de la Vallée Poussin's region (with its constant), Stechkin's / Kadiri's
  explicit constants, and Vinogradov–Korobov. At or beyond VK is a PRESUMPTIVE ERROR.
- **5b (bb K-5).** Run the DMV calibration (KT13/KT14 style; BDV pp. 1–2, wall9/P/out/refs/BDV.txt :24–67). A region beyond the
  classical one must name the ingredient DMV systems lack (integer primes, ζ's functional equation or Γ-factor used essentially, an
  exponential-sum growth bound à la VK), and show the law uses it. Otherwise it is a PRESUMPTIVE ERROR. This applies between
  classical and VK too.
- **6a (bb K-6).** Positivity alone, with only trivial growth input, gives the classical region (5b, DMV); improvements need named
  growth input. (v1's claim that Ω-results cap zero-free regions was false: RH is consistent with every Ω-result.)

Gate default: NO. Early stop (a): a proved cap, e.g. "in frame (A), L_ceil^P = L_ceil + O(1/log T)" or "in frame (B), DMV-capped at
the classical region". It is recorded as a theorem.

## 5. Resources

- **Agents:** Fable, at most 3 concurrent, the Telperion overlay agent included.
- **Compute:** Arb with at most 4 workers per track; about 8 CPU-h for M1 and 2 CPU-h for N.
- **Disk:** floor 40 GB; about 44 GB is free now, so no Lean.
- **Stop rule:** no automatic next round.

# REVIEW_RK4_PLAN_KT: bb's check of rk4/PLAN.md v1 (c50e61cf) and the KT-RK4 draft

2026-11-07 10:05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF):
- rk4/PLAN.md **c50e61cf**;
- rk4/RULES.md 98de8c73. It is rk3/RULES.md 0db83922 with the round name, the date, the user quote and "KT-RK4" changed; nothing else
  differs;
- M/PREREG_LEAD.md 996a3420 and N/PREREG_LEAD.md 46a11e2a.

**Record read:**
- KT-RK3 v1.1 (rk3/PLAN.md c3709403 §4, items 0–7, IN FORCE);
- rk3/H/MEMO.md 59543d19 (§0, §1, §3);
- CORE v18.4 066f9c35 :104–131 (Derived sign lost);
- dq1/Y1/memo.md :27, :38;
- wall9/P/out/refs/BDV.txt :24–67.

At 10:03 neither track had written a PREREG.md, so every item below can still reach M0 before it pre-registers.

## Verdict

- **KT-RK4 is FIT after K-1 to K-6.**
- **PLAN §0 misstates RK-3 H0's ceiling witness.** Correct it before M0 pre-registers (K-1). As drafted, the mechanism sentence would
  send M0 after a gain that the record already rules out in the window frame.

### K-1 (required, PLAN §0 and M0(c)). The binding ceiling witness is aligned at +1, and it lies IN the joint class

- **What the plan says.** The single-height ceiling is set by "phases aligned at −1", and "p^{iT} ≈ −1 forces p^{2iT} ≈ +1"
  disarms it.
- **What the record says.** H0's binding witness is the ALIGNED member c ≡ Λ, that is θ_p = 0 and p^{−iT} ≈ **+1**. These are ζ's
  own height-0 phases, used with φ = cosh(ηv)1_{[−L,L]} ≥ 0 (MEMO :45, :152–161: "The aligned witness is the better one for every
  L ≥ 1"). The θ_p = π (Liouville) witness is the −1 case. Its ceiling is ¼ to ½ higher (:345), so it does not bind.
- **θ_p = 0 is in the joint class**, because jθ_p = 0 for every j. So the joint constraint disarms only the non-binding Liouville
  witness.
- **Why there is no gain in the window frame (PROVED here, a sketch from H0 Lemma H1; unaudited).** For real φ, write
  C(a) = ⟨τ_aφ, φ⟩, which is even. Then

  Σ_j a_j W_{jT}(φ) = Σ_j a_j(POLE_{jT} + ARCH_{jT}) − Σ_n Λ(n)n^{−1/2}·2C(log n)·P(T log n).

  - So 3-4-1 positivity fixes the sign of the **subtracted** term. That is a liability, not an asset: 0 ≤ P ≤ P(0) = Σa_j.
  - For φ ≥ 0 (so C ≥ 0), the joint-class supremum of the prime term is reached at θ = 0. It equals P(0)·ρ(L)‖φ‖², which is
    exactly Σ_j a_j times the single-height bound (Lemma H4).
  - With the aligned witness, W^P_T(φ_w) = a_0·Q(φ_w) + Σ_{j≥1} a_j R^{(jT)}_Λ(φ_w). Here Q(φ_w) is ζ's own height-0 form, where
    there is no phase freedom. Its pole and its prime term cancel down to the explicit formula's zero sum, which is Σ_γ|φ̂_w(γ)|² for zeros on the line
    (verified to 3·10¹²; the tail is O(1/γ²)). That is O(‖φ_w‖²) and small.
  - Hence the joint ceiling is ρ(L) > log(T/2π) + O(1) after weighting by a_j. That is, **L_ceil^P = L_ceil(T) + O(1/log T).**
  - A gain is possible only on windows with a sign-changing autocorrelation. There the joint bound improves on the separate bounds
    by (P(0) − 2a_0)·Σ_n w_n⁻, where w_n = Λ(n)n^{−1/2}·2C(log n) (2Σw⁻ for 3-4-1). The worst case of the Schur bound has
    φ ≥ 0, where w⁻ = 0.
- **Fix.** Replace the sentence with: "the joint constraint disarms the Liouville (θ_p = π) witness. The binding aligned witness
  (θ_p = 0) is in the joint class, so the joint ceiling must be computed at θ = 0 first". M0(c) then starts there.

### K-2 (required, KT item 0). Name the direction of the inequality and the frame

The classical de la Vallée Poussin, Stechkin and Kadiri argument is **not a window-certification law**. Its ingredients:
1. It evaluates to the right of every zero (σ > 1), so Re 1/(s − ρ) > 0 for EVERY zero, on or off the line.
2. With compact support, the analogue is a kernel f ≥ 0 on [0, d] whose Laplace transform has Re F(z) ≥ 0 for Re z ≥ 0 (Heath-Brown
   1992 type; FROM MEMORY, cite at source).
3. Λ ≥ 0 and P ≥ 0 on the prime side.
4. The pole a_0/(σ − 1) is the dominating positive term, and a_1 > a_0 is needed (4 > 3).
5. An O(log T) bound for the rest.

The inequality then runs "zero side ≤ pole + arch", an UPPER bound. The effective length is 1/(σ − 1) ≍ log T in log n, against the
window range L ≍ log log T.

So item 0 must state the frame:
- **(A) the RK-3 window frame** (compact φ, lower-bound certification of W^P_T). Here K-1 predicts early stop (a): capped at the
  single-height ceiling + o(1), with detection no easier, because the on-line zeros near 0 and 2T add positive mass.
- **(B) the σ > 1 kernel frame.** Here the classical region is a KNOWN theorem. Re-deriving it is calibration (5a), not an exclusion.

A track that mixes the frames must say where each inequality comes from.

### K-3 (required, M/PREREG_LEAD). The lead's failing control does not discriminate

- The control is: "a phase-free counterfeit (independent phases at T and 2T) must hit the single-height ceiling".
- That passes for EVERY candidate. The phase-free class contains the joint-aligned pattern θ = 0, which is binding by K-1.
- Under RULES' ORTH-1 lesson ("a question every candidate answers the same way decides nothing"), the deciding test is the other way
  round: **does the joint class's ceiling, computed at θ = 0, exceed the phase-free one by more than o(1)?** bb predicts no.
- Amend PREREG_LEAD (as an amendment file, keeping the original) before M0 writes PREREG.md.

### K-4 (required wording, KT 4b). The pole is forced, and "carries the positivity" is not clause (ii) as worded

- **a_0 > 0 is forced.** a_0 = (1/2π)∫P, so a non-negative trig polynomial with a_0 = 0 vanishes identically. The j = 0 (pole)
  term is therefore part of every admissible P, never an option.
- **The classical argument is itself pole-carried** (3/(σ − 1) against 4/(σ − β)). "Recovers classical" and "the pole carries it"
  are compatible.
- **The pole's sign depends on the window's parity.** POLE_0(φ) = 2φ̂(i/2)φ̂(−i/2):
  - for even φ it is 2(∫φ cosh(x/2))² ≥ 0;
  - for odd φ it is −(2∫φ sinh(x/2))² < 0.
  So on S_L(κ), which contains odd windows, expect RK-2's height-0 pole penalty to return, weighted by a_0.
- **Also,** the j = 0 term is ζ's height-0 form, whose positivity is certified only to L = 1.495 (Y1, dq1/Y1/memo.md :27). That is
  below L_cert(T) for T ≥ 10⁴ (1.703).
- **Clause (ii) has two shapes:**
  - a prime-derived sign destroyed by the pole factor (Suzuki);
  - a kept sign that carries no prime (Bost–Charles).
  - A positivity supplied by the j = 0 pole is the second shape.
- **Rewrite 4b:** "State whether the j = 0 term supplies the positivity. If so, that positivity is the completion's, the (ii)
  'carries no prime' shape. State which windows (even or odd) the law covers, and the j = 0 sign on each."

### K-5 (required, KT 5a). The presumptive-error threshold is "beyond classical with no named non-DMV ingredient", not only VK

- **DMV, CITED-READ via BDV pp. 1–2 (wall9/P/out/refs/BDV.txt :24–46, :63–67).** For 1/2 < θ < 1 there are Beurling systems with
  N(x) = ρx + O(x^θ) whose ζ "also realizes the classical de la Vallée Poussin zero-free region". So "a zeta function might not
  have a wider zero-free region than that of de la Vallée Poussin if we only require … multiplicative structure and (1.1)".
- **Consequence.** Λ ≥ 0 and P ≥ 0 hold for every Beurling system. Any RK-4 law whose inputs all hold for DMV systems is capped at
  the classical region.
- **Add 5b:** "Run the DMV calibration (KT13/KT14 style). A region beyond the classical one must name the ingredient DMV lacks
  (integer primes, ζ's functional equation or Γ-factor used essentially, an exponential-sum growth bound à la VK), and show the law
  uses it. Otherwise it is a PRESUMPTIVE ERROR."
- That applies **between** classical and VK too (Littlewood and Chudakov need growth input). It turns the plan's "no better than
  classical" from an expectation into a calibration check.

### K-6 (required wording, KT 6a). The stated rationale is false

- 6a says the Ω-results "bound how good any zero-free region from positivity alone can be".
- RH (width ½) is consistent with every Ω-result near the 1-line. Ω-results bound the size of ζ, 1/ζ and ζ′/ζ on the line; they
  do not cap zero-free regions.
- **Fix:**
  - drop the clause, since item 6 already carries the Ω consistency check;
  - or replace it with "positivity alone (with only trivial growth) gives the classical region (K-5, DMV); improvements need named
    growth input".

### Minor

- **4a.** "Realisable by some T": say "every θ in the torus over the primes used". That is the Kronecker closure of ζ's phases.
  Realisability at a given T is the open question of H0 Theorem R, and no law may rely on it.
- **N track.**
  - Use H0's Theorem E_T (N_{A′} ≤ T^{1−η/2+o(1)}, MEMO :311) as the on-record baseline to beat. It is weaker than Ingham.
  - KT13 binds any density-form result: in-measure reach needs the step from density zero to empty, and that step must fail for
    DMV-type systems. N's "no exclusion" expectation is consistent with this.
- **M1.** The DH control is right as worded: DH's signed coefficients fail 3-4-1 positivity at the Euler-product input.

### Checked ✓

- KT-RK3 v1.1 items 0–7 and the early stops are as cited (rk3/PLAN.md §4).
- RULES is unchanged apart from the round renames.
- The tracks are on Fable, at most 3 concurrent. The disk floor of 40 GB is respected with 44 GB free, and there is no Lean.
- The stop rule: no automatic next round.
- **Governance.** The user's request for another honest attempt is relayed by the lead. bb treats it as covering internal steps only.

**bb's prediction** (from the record; stated openly, not blind). In frame (A), early stop (a) is a theorem:
- L_ceil^P = L_ceil + O(1/log T);
- L_cert^P ≤ L_cert;
- the race gap is ≥ H0's 0.707.

In frame (B), the result is the classical region re-derived, pole-carried and DMV-capped.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-07 ~10:20): PLAN v1.1 0b7f782a + M/PREREG_LEAD_AMEND 285257f0 + N/PREREG_LEAD_AMEND 56783fc5. PASS, with two nits

- **Pre-edit copy.** PLAN_v1_c50e61cf.md is verified. The diff v1 → v1.1 is confined to the title, §0 and §1 M0(c)/(e)/scope, and
  §4 (0a, 4a, 4b, 5a, 5b, 6a, early stop) ✓.
- **K-1 ✓.**
  - §0 names the binding witness θ_p = 0 (+1), with the H0 anchors.
  - v1's "−1" is marked WRONG.
  - The joint constraint disarms only the Liouville witness.
  - θ = 0 comes first.
- **K-2 ✓.** Two frames are named, and new item 0a requires the frame.
- **K-3 ✓.** M amendment item 3 drops the phase-free control. The deciding test is the joint ceiling at θ = 0 against the
  single-height ceiling, with an audit of bb's sketch "as a theorem or refute it". It is failable, and the PLAN states its
  falsifiers.
- **K-4 ✓.** a_0 > 0 is forced; the pole sign is given for even and for odd windows; Y1 L = 1.495; the "carries no prime" shape.
- **K-5 ✓.** 5b gives DMV with the BDV anchor, and covers the range between classical and VK.
- **K-6 ✓.** The false Ω clause is withdrawn.
- **Minor ✓.** 4a uses the Kronecker torus. The N amendment adds the E_T baseline, KT13 with the step that fails for DMV, and the
  frame.
- **The originals.** PREREG_LEAD 996a3420 and 46a11e2a are unchanged, and the amendments are separate files. Neither track had a
  PREREG.md when the amendments were written (10:06:37) ✓.
- **Nits:**
  - **n1.** The title still reads "the one prime-derived positivity that beats the phase ceiling". v1.1 now expects early stop (a)
    in frame (A), so put the title as a question ("does … beat the phase ceiling?").
  - **n2.** M0(e) writes "(Heath-Brown 1992 type, CITED-READ)". bb's pointer was FROM MEMORY. Make it "to be CITED-READ at source by
    M0", so the label is not taken as already met.
- **Final: KT-RK4 v1.1 FIT, and can be put IN FORCE after n1–n2.** No re-check is needed if they are applied as worded.

AI review by bb, NOT an operator read-back.

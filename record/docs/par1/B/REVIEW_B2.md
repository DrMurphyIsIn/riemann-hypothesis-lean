# REVIEW_B2: bb's review of PAR-1 track B2 draft ("where exactly the ζ large-values frontier binds at σ = 9/13"), 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
PAR-1 is held open by the user (relayed). B2 scores nothing.

**Versions reviewed.**
- par1/B/B2_frontier.md 2798e846756706ea53ea5726db1e77e8, read to EOF. bb's copy: B2_frontier_2798e846.md.
- B2/b2_tie.py 8e3f06666487fba364b0ad2ba5483fbf, read to EOF and run from a scratch copy. The output matches the memo.
- TTY sources: Thm 31 (:924–926), (13)–(16) (:935–954), Thm 32 (Bourgain, :957–1024), Lemma 29 (:878–879), Lemma 34 (:1054–1069),
  and M1 :53–59.
- bb's independent check: B2check/bb_b2_check.py, md5 922666c485dda41b85da2ff89a8c54ab. It uses exact rationals and was written
  independently of b2_tie.py.

## Verdict: the computation is VERIFIED, including the tie and "either suffices", with one precision (F2). The sixth-moment caution is WRONG and must be replaced (F1). PASS after F1–F3.

## (a) The script and "no other input beats the mean value theorem at σ = 9/13": VERIFIED

- **bb's independent run** at σ = 9/13, over τ ∈ [2, 12] on a 1/260 grid that includes 34/13, gives **sup LV_ζ/τ = 12/17 at
  τ = 34/13 only**. The routes tying there are the fourth moment, k = 2, k = 3 and reflection. bb's inputs:
  - the trivial bound and MVT;
  - Huxley (13), Heath-Brown (14), Jutila (15) for k ≤ 20, and GM (16);
  - Bourgain's Thm 32(ii);
  - the fourth and twelfth moments (Lemma 34(ii));
  - off-line moments at σ₀ ∈ {9/16, 19/32, 5/8}, with m(σ₀) = 4/(3 − 4σ₀) FROM MEMORY (Ivić Thm 8.4);
  - Lemma 33 raising for k ≤ 11;
  - reflection, Lemma 34(iii) (the σ′ = σ branch);
  - optionally, LV-1's external component 2.

  Adding component 2 changes nothing. **12/17 = Ingham's A(1 − σ)**, which reproduces 39/17.
- **Why each input fails to beat the mean value theorem at σ = 9/13** (PROVED, exact).
  - GM (16) is below MVT only when σ > 7/10.
  - Huxley (13) is below MVT only when σ > 3/4.
  - Heath-Brown (14) is below MVT only when σ > 9/11.
  - Jutila (15): its middle term τ + (4 − 2/k) − (6 − 2/k)σ is below MVT once σ > 2/3 (k = 2), but its third term τ + (6 − 8σ)k = τ + 6k/13
    makes the max worse.
  - Bourgain (Thm 32(ii)): two of its terms alone already force ρ ≥ (2A + B)/3, with A = τ + 12 − 16σ and B = 2 + max(1, 2τ − 2) − 4σ.
    That is at least 15/26 above MVT for every τ′ ∈ [1, 3].
  - This agrees with M1 :57–59 (LV-1 L1: "nothing beats MVT for s ≤ 7/10 at any tau > 1", re-checked against Thm 31 and (13)–(16)).
    bb's check adds Bourgain and reflection.
- **Component 2** (LV-1's external claim, coefficient-agnostic) equals MVT exactly at τ′ = 17/13 (6·17/91 − 18/91 = 12/13). It beats
  MVT only for τ′ > 17/13, which is right of the crossing, where the cube route already binds. So it does not lower the supremum at
  9/13. That is consistent with 39/17 being attained at σ = 9/13.
- **Scope.** "The inputs on record" is TTY's paper list. TTY themselves say the complete listing is the ANTEDB (:955–956), and that
  was not read. The memo should say so (F3). That Ingham's 3/(2 − σ) is the best published bound at σ = 9/13 < 7/10 is consistent with
  the result (FROM MEMORY).

## (b) The tie: VERIFIED exactly

- At τ₀ = 34/13, three routes all give 24/13:
  - the fourth moment, τ − 4(σ − 1/2) = 34/13 − 10/13;
  - k = 2, 2·LV(17/13) = 2·max(8/13, 12/13);
  - k = 3, 3·LV(34/39) = 3·max(8/13, 19/39).

  So the value is 24/34 = 12/17.
- The fourth moment and k = 2 with MVT are **identical**, not only tied: 2(1 + τ/2 − 2σ) = τ − (4σ − 2) for τ ≥ 2. Reflection reproduces
  the same value.
- To the left of τ₀ the square route binds, with LV_ζ/τ increasing; to the right the cube route binds, 24/13 constant on [34/13, 3].
- The general crossing of the k-th and (k+1)-th routes gives 8(k + 1)/(13k + 8): 12/17 at k = 2 and 32/47 at k = 3, tending to 8/13.
  That matches the memo's 0.6809 at 47/13.

## (c) "Lowering either route suffices": RIGHT, on a neighbourhood (F2)

- The supremum is attained only at τ₀, as a strict maximum of min(S, C)/τ. Lowering the square route on [τ₀ − δ, τ₀], or the cube route
  on [τ₀, τ₀ + δ], lowers the supremum strictly below 12/17 (PROVED).
- A bound at the single point τ₀ is not enough in general. Lemma 28's subdivision, which would spread a pointwise bound, holds only for
  LV, not for LV_ζ-type classes (TTY :876–877).
- So state H2 and H3 on a (one-sided) τ-neighbourhood. Moving sup A below 39/17 also needs a σ-neighbourhood of 9/13.

## (d) The sixth-moment heuristic: WRONG (F1)

- The memo claims ∫_T^{2T}|Z_N|⁶ ≍ T·N³ + N⁶, dominated by N⁶ when N³ > T, "exactly the mean value theorem's size, so a gain must use
  the sparsity of large values".
- **T·N³ + N⁶ is the mean value theorem's upper bound, not the truth.** Under the Lindelöf hypothesis, |Σ_{n∼N} n^{−it}| ≪ N^{1/2+ε} on
  [T, 2T] (TTY Lemma 34(i): LV_ζ = −∞ for σ > 1/2). So ∫|Z_N|⁶ ≪ T·N^{3+ε}, which is much smaller than N⁶ once N³ > T^{1+ε}.
- The near-coincidence count behind "≍ N⁶" ignores the cancellation of the smooth (mean) part of the cubed coefficients in the
  off-diagonal. That is the same mechanism that makes a long coefficient-1 sum behave like an integral.
- **A power-saving sixth-moment bound would itself deliver H3** (PROVED, Markov). On the large-value set W, |W|·N^{6σ} ≲ ∫|Z_N|⁶.
  So ∫_T^{2T}|Z_N|⁶ ≪ N^{6−δ} at N = T^{13/34}, on a neighbourhood, gives |W| ≪ N^{24/13−δ}. That beats the cube route, and with (c)
  it beats 39/17. MVT's N⁶ is exactly the cube route's 24/13.
- **Replace the caution with:** "The cube route is the sixth-moment mean value theorem. A power saving over it, ∫|Σ_{n∼N} n^{−it}|⁶
  ≪ N^{6−δ} for N ≈ T^{13/34} (true under Lindelöf), would deliver H3. Whether any unconditional saving is known for T^{1/3} < N < T^{1/2}
  is open here (FROM MEMORY: none known to bb)."
- This makes H3 a clean moment target, still in ζ's own data.

## Binding

- **F1.** Replace the sixth-moment caution as in (d).
- **F2.** State H2 and H3 on one-sided τ-neighbourhoods, and the sup-A goal on a σ-neighbourhood of 9/13, as in (c). Note that
  subdivision is not available for these classes.
- **F3.** Scope "the inputs on record" as TTY's paper list. Say the ANTEDB was not read, and record bb's additions: Bourgain Thm 32(ii)
  (never below MVT here), reflection (ties) and off-line moments (weaker). Label component 2 as LV-1's external claim; it ties at
  τ′ = 17/13 and does not lower the supremum.

## Notes (do not block)

- **N1.** "H3 is impossible for general polynomials (Lemma 29)" is right. LV(σ, 34/39) ≥ min(2 − 2σ, 34/39) = 8/13, so H3 is
  intrinsically ζ-structural (PROVED from Lemma 29).
- **N2.** The bearing on PAR-1 is right: both hypotheses, and with F1 the sixth-moment form, are in ζ's own partial sums, with no prime
  data. That confirms B3's finding at the binding point. "MQ-1 did not consider H3" is natural, since H3 is impossible in MQ-1's
  agnostic class.

## Record

- B2 2798e846: the computation is VERIFIED independently (sup = 12/17 at τ = 34/13; tie exact; nothing on TTY's list, nor Bourgain,
  reflection, off-line moments or component 2, beats MVT at σ = 9/13).
- The sixth-moment heuristic is WRONG (F1): a sixth-moment power saving would suffice.
- It PASSES after F1–F3.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-20): B2 rev 2 delta-checked. F1–F3 are applied. PASS. The md5 does not match the message

- **The md5.** The file bb read is par1/B/B2_frontier.md **731a4a4dd2d7205ce029790b90595a27**. The lead's message gave "f8ccf7c1
  (computed above)", which does not match the file on disk. bb reviewed 731a4a4d, and the lead should confirm that this is the intended
  rev 2.
- **The pre-edit copy.** B2_frontier_pre_rev2_2798e846.md is byte-identical to bb's rev 1 copy. The diff was read in full.
- **F1 RESOLVED.** The rev 1 caution is marked WRONG, with the reason: MVT's upper bound is not the truth, because of off-diagonal
  cancellation; under Lindelöf ∫|Z_N|⁶ ≪ T·N^{3+ε}. H3 is restated as the moment target ∫|Z_N|⁶ ≪ N^{6−δ} at N ≈ T^{13/34}, which
  delivers H3 by Markov. An unconditional saving is marked open.
- **F2 RESOLVED.** There are one-sided τ-neighbourhoods of the strict maximum at τ₀ and a σ-neighbourhood for sup A, with the notes that
  a pointwise bound is insufficient and that there is no subdivision for LV_ζ-type classes (:876–877).
- **F3 RESOLVED.** The scope is TTY's paper list, and the ANTEDB was not read (:955). bb's additions and exact reasons are recorded, and
  component 2 is labelled as LV-1's external claim (the V0 artefact).
- **Verdict.** B2 rev 2 (731a4a4d) PASSES. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

**Note (2026-10-20).** The lead confirmed that 731a4a4d is the intended rev 2; the "f8ccf7c1" in their message was a pre-hash slip.
The md5 question in Addendum 1 is closed.

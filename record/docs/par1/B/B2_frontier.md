# PAR-1 track B2 (lead, 2026-10-20; rev 2): where exactly the ζ large-values frontier binds at σ = 9/13

conjecture1_proved = False. AI work. bb's REVIEW_B2 (38541672): the computation is VERIFIED independently
(bb_b2_check.py 922666c4); the sixth-moment caution was WRONG; PASS after F1–F3, applied in this rev 2 (pre-edit copy
B2_frontier_pre_rev2_2798e846.md). Nothing here is progress on RH. Done by the lead before the subagent reset, as
narrowed by B3 (B3_reduction.md rev 3 d01250b3): which inputs on ζ's own large values exist at σ = 9/13, τ ≥ 2, and which one binds?
Labels: CITED-READ (TTY = lv1/L0/papers/2501.16779.txt), COMPUTED (exact rationals, script below), PROVED, PROPOSED.

Script: B2/b2_tie.py (8e3f0666), exact Fraction arithmetic. **Scope (F3): "the inputs on record" means the list in TTY's paper; the
ANTEDB database itself was not read (TTY :955).** The script takes (TTY numbering):
- LV_ζ ≤ LV;
- raising to a power, Lemma 33;
- the mean value theorem, Theorem 31;
- the fourth moment via Lemma 34(ii) (A = 4, M = 1, σ₀ = 1/2): LV_ζ ≤ τ − 4(σ − 1/2);
- the twelfth moment, (25): LV_ζ ≤ 2τ − 12(σ − 1/2);
- Guth–Maynard (16): LV ≤ max(2 − 2σ, 18/5 − 4σ, 12/5 − 4σ + τ).

At σ = 9/13, Huxley's, Heath-Brown's and Jutila's ranges do not extend Montgomery's range past τ = 1 (Huxley's is τ ≤ 4σ − 2 =
10/13; Heath-Brown's and Jutila's are empty there; consistent with LV-1 L1's "nothing beats MVT for s ≤ 7/10 at any tau > 1", as quoted
at M1 :57–59). Exponent pairs give nothing at this σ: TTY's (26) needs
σ > 7/10 + 3τ/40.

**bb's independent check (F3).** bb's run adds Jutila for k ≤ 20, Bourgain's Theorem 32(ii), reflection (Lemma 34(iii)), off-line
moments, and optionally component 2 of LV-1's external 39/17 claim (the V0 artefact). It reproduces the same supremum. The exact
reasons nothing beats MVT at 9/13:
- GM applies only for σ > 7/10; Huxley for σ > 3/4; Heath-Brown for σ > 9/11.
- Jutila's third term τ + 6k/13 spoils it.
- Two terms of Bourgain (ii) already force ρ ≥ (2A + B)/3, at least 15/26 above MVT for τ′ ∈ [1, 3].
- Component 2 equals MVT exactly at τ′ = 17/13 and beats it only to the right, where the cube route binds. So it does not lower the
  supremum, consistent with 39/17 being attained at 9/13.

## Result (COMPUTED, exact)

- **sup_{τ≥2} LV_ζ(9/13, τ)/τ = 12/17 = Ingham's A(1 − σ) at 9/13, attained only at τ = 34/13**, i.e. at partial sums of length
  N = T^{13/34}. This reproduces 39/17 exactly, through Lemma 39 and the argument of TTY's Theorem 46 (B3).
- At τ = 34/13 the routes tie at 24/13 (with reflection in bb's run as well). The fourth moment and "k = 2 with MVT" are identical
  for τ ≥ 2, not merely tied: 2(1 + τ/2 − 2σ) = τ − (4σ − 2). The crossing values are 8(k + 1)/(13k + 8): 12/17, then 32/47.
- To the left (τ < 34/13) the fourth moment, equivalently the square raised once with the mean value theorem, binds.
- To the right the cube binds, raised with LV(σ, τ/3) ≤ 2 − 2σ (Montgomery-level, since τ/3 = 34/39 ≤ 1).
- Values: LV_ζ/τ = 0.6154 at τ = 2; 0.7048 at 34/13 − 0.01; 12/17 at 34/13; 0.7032 at 34/13 + 0.01; 0.6154 at τ = 3. Between
  integers there are smaller local maxima (0.6809 at 47/13), all below 12/17.
- The twelfth moment is weaker everywhere here.

## The two minimal hypotheses that would beat 39/17 (PROPOSED; either one suffices)

The supremum is a strict maximum at τ₀ = 34/13. Lowering the square route on a one-sided neighbourhood [τ₀ − δ, τ₀], or the cube
route on [τ₀, τ₀ + δ], lowers it below 12/17. A pointwise bound at τ₀ alone is not enough, and subdivision does not hold for LV_ζ-type
classes (TTY :876–877). For a bound on sup_σ A(σ), each hypothesis is also needed on a σ-neighbourhood of 9/13 (F2). So it suffices to
have one of the following, on those neighbourhoods:
- **H2 (squares).** A power saving over the mean value theorem for large values of Z_N², the square of ζ's partial sum, with
  N² = T^{13/17}, at σ = 9/13. That is, LV for {pieces of Z_N²} at (9/13, 17/13) below 12/13. This is M1's window target (M1 :61–80)
  restricted to squares of ζ-segments. A coefficient-agnostic version would also do it, by extending Montgomery's range past τ = 1
  at σ = 9/13, but CORE's Phase line records that every agnostic route stays at or above the mean value theorem there.
- **H3 (cubes).** For Z_N³ with N³ = T^{39/34} > T, a large-values bound below the Montgomery value 2 − 2σ at τ = 34/39. For
  general 1-bounded polynomials this is impossible: random signs give LV ≥ min(2 − 2σ, τ) = 8/13 (TTY Lemma 29). So H3 is
  intrinsically ζ-structural.
- **H3 as a moment target (F1; the rev 1 caution here was WRONG).** Rev 1 claimed the full sixth moment could not deliver H3,
  because a near-coincidence count gave ∫_T^{2T}|Z_N|⁶ ≍ T·N³ + N⁶. That is the mean value theorem's upper bound, not the truth: the
  count ignored the off-diagonal cancellation of the smooth part of the cubed coefficients. Under Lindelöf, |Σ_{n∼N} n^{−it}| ≪
  N^{1/2+ε} (TTY Lemma 34(i)), so ∫|Z_N|⁶ ≪ T·N^{3+ε}, far below N⁶ when N³ > T. Correctly: **the cube route is the sixth-moment
  mean value theorem. A power saving over it, ∫_T^{2T}|Z_N|⁶ ≪ N^{6−δ} at N ≈ T^{13/34} (true under Lindelöf), delivers H3 by Markov's
  inequality: |W|·N^{6σ} ≲ ∫|Z_N|⁶, so |W| ≪ N^{24/13−δ}.** Whether any unconditional saving is known for T^{1/3} < N < T^{1/2} is open
  here (not read). So H3 is a clean moment target, still in ζ's own data.

## Bearing on PAR-1 (PROPOSED)

- Both minimal hypotheses are statements about ζ's own partial sums (squares or cubes), with no prime data. This confirms B3's finding,
  phase not parity-shaped, at the exact binding point.
- It sharpens MQ-1: its window target (M1) is H2, and H3 is a second, independent target that MQ-1 did not consider. MQ-1's
  coefficient-agnostic closure argues against H2's agnostic version only. H3 has no agnostic version at all.
- Nothing here is a candidate. H2 and H3 are open; they are stated so that a successor round, if wanted, has exact targets.

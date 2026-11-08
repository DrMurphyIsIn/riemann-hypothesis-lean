# REVIEW_RK4_PHASE_I: bb's check of RK-4 M0 (MEMO rev 1 7d28c576) and N (MEMO f171aa45)

2026-11-07. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects** (md5s verified):
- M/MEMO.md **7d28c576** (rev 1), with the pre-edit copy MEMO_6f7166bf.md (rev 0). The diff is confined to M-D's withdrawal and
  the H-D tests (§0.3, §0.7, §5);
- M/PREREG.md 1457cebe;
- N/MEMO.md **f171aa45**;
- N/PREREG.md d20c0939.

**Part 1 (this section) gives the two STOP rulings the lead asked for first.** The audit of M-S, M-N, M-X and N1–N3 follows in
Part 2.

## Ruling 1: M-D (the (Iso)-conditional cone exclusion, rev 0 §5) is classically implied under (Iso). It is NOT a candidate

**The claim (rev 0).** Under W1C's (Iso) (every zero other than the target quartet is on the line), the window frame excludes
½ − η < ε_P(T) with ε_P·log log T → ½log(a_1/a_0). That is a zero-free width ≍ 1/log log T at the height of the target.

**Classical derivation (PROVED here as a sketch; the citations are FROM MEMORY and should be checked at source).**
1. **Setup.** Let ζ*(s) := ζ(s)/∏_q(1 − s/ρ_q), where q runs over the quartet ρ₀, ρ̄₀, 1 − ρ₀, 1 − ρ̄₀. Under (Iso), ζ* has every
   zero on Re s = ½.
2. **log ζ\* is analytic in σ > ½, with Re log ζ\* = log|ζ| − Σ_q log|1 − s/ρ_q| ≤ C log t** on the discs used. Near ρ₀ the
   singularities cancel, so use the maximum principle on a small circle.
3. **Littlewood's argument goes through unchanged** (Borel–Carathéodory plus three circles, as in Titchmarsh §14 under RH). It gives
   |ζ\*′/ζ\*(σ + it)| ≤ C₁ log log t for σ ≥ 1, t ≥ t₀ (and in fact for σ ≥ 1 − c/log log t).
4. **The 3-4-1 positivity.** For σ = 1 + δ, write F(s) := −Re ζ′/ζ(s) = Σ Λ(n)n^{−σ}cos(t log n). Then
   3F(σ) + 4F(σ + iγ₀) + F(σ + 2iγ₀) ≥ 0, with:
   - F(σ) ≤ 1/δ + O(1);
   - F(σ + 2iγ₀) ≤ C₁ log log γ₀ + O(1/γ₀), since the quartet is at distance ≍ γ₀;
   - F(σ + iγ₀) ≤ C₁ log log γ₀ − 1/(δ + ε) − 1/(σ − 1 + β₀) + O(1/γ₀) ≤ C₁ log log γ₀ − 1/(δ + ε), with ε := 1 − β₀.
5. **Conclude.** So 3/δ − 4/(δ + ε) + 5C₁ log log γ₀ + O(1) ≥ 0. Take δ = λε with λ > 3: (λ − 3)/(λ(λ + 1)ε) ≤ 5C₁ log log γ₀ + O(1),
   that is **1 − β₀ ≥ c/log log γ₀**.

So "(Iso) ⇒ the target has 1 − β ≫ 1/log log γ" is the classical de la Vallée Poussin argument with Littlewood's conditional bound.
- **M-D reproduces that shape in the window frame.** Its constant ½log(a_1/a_0) is better than this crude λ-optimisation with
  C₁ ≈ 2 (ε·log log γ ≥ ≈ 0.007 classically, against ≥ 0.047 for M-D at 3·10¹²). Constants in a statement conditional on an
  RH-strength hypothesis have no bearing on RH.
- **The lead's test (1) was right but not decisive.** It asked whether (Iso) constrains the target pair, and it does not. The
  decisive form is: **does (Iso) plus the classical toolkit imply the conclusion?** Yes, as above.
- **Ruling.** M-D is calibration: frame (A) reproduces the classical (Iso)-conditional width. Not a candidate, nothing to claim. The
  rev-1 withdrawal can stand; if it is reinstated, label it "classical shape, conditional on (Iso); re-derived".

## Ruling 2: N §6 (the A′-isolated count ≤ T^{2(1−σ)+o(1)} at long windows) is harmless. Record it as conditional and restricted, not as a candidate

1. **The hypothesis does the work.**
   - A′ carries the far-field budget over ALL other off-line zeros (Σ 1/u² ≤ ≈ 0.014/η²).
   - By N's own note 1–2, which bb checked as stated, it also makes ρ₀ a rightmost zero, so ζ ≠ 0 for Re s > ½ + η*.
   - Under that RH-strength configuration every counted zero is DETECTED by one window of length L = ½log T. One mean-value
     inequality (MR Lemma 7, k = 1, polynomial length N = T) then gives the DH exponent.
   - That is the standard large-values principle: detection at value V by a length-≤T polynomial, plus the MVT, gives
     T^{2(1−σ)}. Unconditionally, detection is exactly what is missing (P4, W1C-B2, MP's bows).
2. **No reach.** It counts zeros already assumed to exist in a one-line rightmost configuration. It never gives emptiness, and says
   nothing about Z_all. KT13 binds, as N says.
3. **Partly implied.** For σ in the unconditional density-hypothesis range (σ ≥ 25/32, Bourgain, FROM MEMORY; read the current
   threshold at source in TTY 2501.16779), the bound holds for ALL zeros, so the restricted statement is implied there.
4. **Not checked by bb.** Lemma N3.1 at long windows (x = ηL with L = ½log T, and W1C's (∗) and the far-field budget uniform in L)
   is not audited. Any error would be there, not in the count.
- **Ruling.** Not a candidate in the KT sense. Record it as "CONDITIONAL on A′ (RH-strength far field and rightmost), restricted
  class, unaudited at long L; DH exponent via one MVT; no reach (KT13)". It is not worth more rounds. Whether it is literally in the
  literature is not established; MP Cor. 5 is the published analogue for its own half-isolated class.

## Proposed KT wording (both rulings rest on it)

- **Add to KT-RK4 item 6:** "A result conditional on an RH-strength hypothesis ((Iso), A′, QRH, isolation of the target) is compared
  with the classical consequences of that SAME hypothesis, not with VK or with the unconditional density records. It is a
  candidate only if it beats those consequences."
- Both STOPs then resolve mechanically.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Part 2: the audit of M0 rev 1 (7d28c576) and N rev 1 (43576acc; bb read an intermediate save a949c021 nine seconds earlier, which differs by 16 bytes in §10; the full diff from the pre-edit copy MEMO_f171aa45.md, 47 lines, was re-read). Both PASS

**N rev 1 diff.** It is confined to the Ruling-2 wording (§0.6, §6, §8, §9) and KT 6c. It also reads the density-hypothesis
threshold at source (TTY :1660–1661, Bourgain A(σ) ≤ 2 for σ > 25/32), which replaces bb's FROM MEMORY pointer. No number changed ✓.

### M0: PASS. The deciding test is answered, and the theorems are sound as far as bb checked

- **M-S ✓.** It is bb's K-1 sketch made explicit.
  - c_P = [Σ_{j≥1}a_j log j + a_0 max D]/A_1. bb recomputed dlVP (log 2 + 3·4.609)/5 = 2.904 and Fejér K_4
    (1.2 log 2 + 0.8 log 3 + 0.4 log 4 + 4.609)/4 = 1.719. Both match.
  - The 3/16 at T = 10⁶ (P1 partial miss) is disclosed. The shift is mostly the crude ARCH_0 bound, as stated.
- **M-N ✓.** On the cone, w_n ≤ 0 and P ≥ 0 make the prime term ≥ 0 for every joint pattern, so the law uses no prime data.
  - The threshold a_0|POLE_0| ≈ A_1ℓ‖φ‖², against the single-height S ≈ |POLE_0| ≈ ℓ‖φ‖², gives a gain → log(A_1/a_0). bb checked
    log(5/3) = 0.511 and log 4 = 1.386.
  - The memo's own caveat is right: the certified object is a positive combination of heights, and says nothing at any single height.
- **M-X ✓.**
  - Re ĥ(u ± i/2) = (h·cosh(x/2))^ is right.
  - Harmonic positivity in the strip gives |k| ≤ k(0) = h(0).
  - "Zero side ≤ pole + arch", minus the target, with a_1 < 2a_0 (Fejér–Egerváry–Szász), gives x0 ≥ (A_1/4a_0)log T + O(1).
  - So strip-positive (zero-dropping) laws live at the classical scale. This is the clean form of bb's K-2.
- **M-L ✓.** R = A/(2(√a_1 − √a_0)²) = 5/(2·0.0717968) = 34.8205 for dlVP, and EFS ½log(2cos(π/(J+2))) = 0.2747 (J = 4) and
  0.3215 (J = 8) both match. The literature constants are as read (MT, MTY, Bellotti). The DMV cap is right.
- **FC-DH.** Λ_DH(3) = −κ log 3 = −0.31209 with κ = 0.284079 ✓.

### M0 nits (n-M1..n-M4)

- **n-M1.** §5's caveat ("RH-except-one-zero heuristic FROM MEMORY; no source") and §11.1 are now answered by Ruling 1's sketch.
  Point to it, and mark H-D "classical shape under (Iso), re-derived; not a finding".
- **n-M2.** The race line "L_det − L^P_ceil ≥ 0.636 − 3/16" uses the single-height L_det for the multi-height form. Add the one-line
  reason L^P_det ≥ L_det: in the race's scenario (only the target off-line), a_0W_0 + Σ_{j≥2}a_jW_{jT} is ≥ −O(e^{2ηL}/T²), since
  the heights 0 and 2T see only on-line zeros plus the far quartet.
- **n-M3.** §7 (i): "the sign P(θ_n) ≥ 0 depends on the phases and is not weight-blind" muddles the point. P ≥ 0 holds for EVERY
  phase. Write "(i) does not apply: no multiplicative-weight (Lorentzian) generating form is used".
- **n-M4.** The record sentence is FIT. Add "for class-uniform laws (frame (A))" to its first clause. For the cone gain, keep "a
  positive combination of heights 0…JT; nothing at any single height".

### N: PASS

- **N1 ✓.** bb re-derived it by Parseval: φ̂(w ∓ iη) are the transforms of φe^{∓η·}, so ∫ = 2π∫φ² for every η. Height averaging is
  blind to β, which is KT29 in window form. V1 is certified.
- **N2 ✓** as argued: C_T is the trivial coefficient bound, and it is silent at L ≥ L_det.
- **N3 ✓** at the level checked: the 1-separation from A′, prime powers removed, k! diagonal (MR Lemma 8), MR Lemma 7 at length N^k ≤ T.
  - bb verified the algebra (3/2 − σ) − 3(1−σ)/(2−σ) = σ(σ − ½)/(2 − σ) > 0, so the result is weaker than Ingham, and better than
    E_T by η/2.
  - The P3-cap is a correct method cap: the Gaussian k! is the true moment of the random model.
- **Controls.**
  - C3 has teeth (Σ|b_n| ≫ V_det while D/V_det ≤ 0.076).
  - C2's sub-prediction MISS (20 boxes) is disclosed, and its FAIL condition did not occur.
  - The json key misnomer ("S_far_certified_lower" is an upper bound) is disclosed. Leave it.
- **n-N1.** Fill the record sentence's "[outcome]" with Ruling 2's wording.

**Phase I verdict.** Gate NO, with early stop (a) PROVED in both frames:
- (A): L^P_ceil = L_ceil + O(1/log T). On the cone the gain is log(A_1/a_0), for a positive combination only. Unconditionally the
  window laws exclude nothing (Prop M-C: one companion zero cancels detection).
- (B): the classical region, pole-carried, DMV-capped.
- N: non-majorant detectors add nothing unconditionally.
- Both STOPs are resolved (Rulings 1–2).
- The lead may record the round after n-M1..n-M4 and n-N1. No re-check is needed if they are applied as worded.

AI review by bb, NOT an operator read-back.

## Part 3 (2026-11-07): M MEMO rev 3 (3000b1f4; pre-edit copy MEMO_467d4acf.md) after the I_s fix. PASS after M3-1

- **The diff** (72 lines) is confined to the rev-3 header, the M-N table rows, S/|POLE_0|, the FC-free and P5 scoring, M-C's target
  value, the files list, and §12a ✓.
- **Unchanged outputs.** ceilS f05f7003, shift 0ac40212, efs 376ace7c, dh b29b7b06 and cls f2754712 are byte-identical to rev 2 (bb
  md5) ✓.
- **The library.** m0_lib da786b9f, with pole0_cosh factored and called by m0_run 176633a5 and m0_shift 1086be5b. bb's rerun of test
  025703a1 on copies: 58 OK, FAILS 0, rc 0 ✓. The pole-W check now calls the shipped function ✓.
- **What moved, all consistent with the error's direction.**
  - Multi-cert rose: the old |POLE_0| was too big, so the law was conservative.
  - Multi-ceil rose: the old upper bounds were too low.
  - The dlVP gains at 10⁶ / 3·10¹² / 10²⁰ are 0.219 / 0.375 / 0.406; the 10¹⁰⁰ gains are unchanged.
  - S/|POLE_0| = 1.542 … 1.0010, matching bb's correction factors.
  - P5 becomes a PARTIAL MISS (+3/32 at 10⁶), disclosed. P2 stays HIT.
- **M3-1 (required, Prop M-C; the lead's flag).**
  - **The flag is resolved.** The detection criterion is s > m, not "net zero side < 0". At the M-D window, K = U_on − cert ≈ 30 960
    (dlVP, a = 1.5), far above a_1·4.98 ≈ 20. So the companion's +7733.3 (s = 0.99936) lowers F by ≈ 30 930.
  - **But the example now has nothing to cancel.** With the corrected I_s the threshold moved to η* = 0.486012. At η = 0.486 the
    TARGET ALONE does not fire: bb's float with the fixed v1_float.K gives F_target = −6.8 (a = 1.5) and −164.6 (a = 1.25).
  - **Restate the example at an admissible firing target.** For example η = 0.49 (ε = 0.01 ≥ ε_adm = 6.26e−3 at 3·10¹²):
    - F_target = +2374.6 (m = 0.071);
    - one companion at u* = 0.1695 (u*L/π = 0.517, s = 0.99932) gives F = −30 937.
    - These are bb COMPUTED (float); certify them if the example is load-bearing.
  - The claim "one companion cancels the detection" then stands as written.
- **Phase I verdict unchanged.** Gate NO, early stop (a) in both frames. After M3-1 the record can proceed with the rev-3 numbers. The
  record sentence does not depend on the moved values.

AI review by bb, NOT an operator read-back.

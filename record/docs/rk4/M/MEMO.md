# RK-4 track M0 (theory): multi-height window laws W^P_T — the joint ceiling at θ = 0, sign-changing windows, the pole, frame (B)

Agent M0, 2026-11-07. Same-session AI work. bb: Phase I PASS (rk4/REVIEW_RK4_PHASE_I.md 51bf1199); AI review, NOT an operator read-back. **conjecture1_proved = False.
Nothing here is progress on RH, and nothing here excludes any zero, conditionally or not.**

**Revision 1 (after the report; pre-edit copy MEMO_6f7166bf.md).** The lead's ruling on H-D (the STOP rule covers conditional results
beyond VK in shape; circularity and class tests first) reached me only after rev 0 had been written and reported. Rev 1 applies it:
the (Iso)-conditional detection result is WITHDRAWN as a finding and is STOPPED pending bb (§5). Both tests are recorded. No other
result or number changed.

**Revision 2 (bb nits n-M1..n-M4, REVIEW_RK4_PHASE_I 51bf1199, applied as worded; pre-edit copy MEMO_7d28c576.md).** H-D is
now marked "classical shape under (Iso), re-derived; not a finding" (bb Ruling 1). The race carries the reason L^P_det ≥ L_det. §7 (i)
is reworded. The record sentence is scoped to class-uniform laws. No number changed.

**Revision 3 (I_s correction; pre-edit copy MEMO_467d4acf.md).** bb found that m0_lib.I_s used the even window's transform (sinh).
The correct odd two-bump form is ∫φe^{sx} = −(2/s)(cosh sL − cosh s(L−δ)). The lead fixed it (m0_lib 0e6b808f) and added
test_m0_lib_quadrature.py (0 FAILS on the fixed library). I re-ran every stage that uses I_s, tb_pole0 or tb_pair (ncone, race),
plus ceilS and shift, whose outputs are byte-identical. The cosh-witness pole is now one function, m0_lib.pole0_cosh (bb nit
2fd254db). §12a lists every number that moved. No verdict changed; P5 becomes a PARTIAL MISS at T = 10⁶.

**Revision 4 (bb M3-1, REVIEW_RK4_PHASE_I Part 3 b836c2b8; pre-edit copy MEMO_3000b1f4.md).** Prop M-C's example is restated at a
firing admissible target (η = 0.49) and CERTIFIED in Arb (m0_mc.py, out/mc.out). Nothing else changed.

Binding: rk4/RULES.md; rk4/PLAN.md v1.1 (ac2dc7ae; KT-RK4 IN FORCE); M/PREREG_LEAD.md 996a3420 + M/PREREG_LEAD_AMEND.md 285257f0
(both unedited); **M/PREREG.md 1457cebe** (mtime 10:16:14; md5 sent to the lead before any literature read, proof write-up or run;
§0–§5 were written before I had read the amendment, §6 maps them onto it, nothing in §0–§5 was changed).
Inputs read to EOF: rk3/H/MEMO.md + REVIEW_RK3_H0; rk3/S/MEMO.md; rk3/GATE_RK3.md; dq1/W1/W1C_memo.md + erratum (REVIEW_W1C aee8db6e,
valid 4.7 / 33.1); CORE.md v18.4 (Derived sign lost, Reach, Phase); rk4/REVIEW_RK4_PLAN_KT.md (bb K-1..K-6 + delta).

Labels: PROVED (argued here, unaudited) · CITED-READ (read at source this session; file:line given) · CITED-SECOND (read only via a
secondary source, named) · CITED-RECORD (file:line) · CERTIFIED (python-flint 0.9.0 Arb, both ends of every deciding inequality) ·
COMPUTED · FROM MEMORY (never load-bearing). Frames (KT 0a): **(A)** window frame, compact φ, LOWER-bound certification of W^P_T;
**(B)** σ > 1 / strip-positive kernel frame, UPPER bound "zero side ≤ pole + arch".

---

## 0. One screen

1. **Deciding test (amendment item 3 / bb K-3), frame (A): NO GAIN. Early stop (a) is a theorem.**
   - **Theorem M-S (PROVED; CERTIFIED on the H0 ladder).** The joint ceiling at θ = 0 is H0's single-height ceiling at a height shifted
     by at most c_P in log(T/2π): L^P_ceil(T) ≤ L_ceil(ℓ + c_P), with c_P ≤ 2.904 (dlVP), 1.719 (Fejér K_4), 1.725 (EFS_4). Hence
     L^P_ceil − L_ceil = O(1/log T). This is bb's K-1 sketch, now audited as a theorem with explicit constants.
   - Certified differences (1/16 grid): dlVP 3/16, 2/16, 1/16, 0 at T = 10⁶, 3·10¹², 10²⁰, 10¹⁰⁰. P1 registered ≤ 2/16, so P1 is a
     **PARTIAL MISS** at T = 10⁶ only; the shape O(1/log T) is a HIT. The shift is mostly my crude upper bound for ζ's height-0 value.
   - So L^P_cert ≤ L^P_ceil ≤ L_ceil + O(1/ℓ), and the race with W1C stays H0's (gap ≥ 0.636 − 3/16 > 0.44 in L, every η).
2. **Sign-changing windows (bb's (P(0) − 2a_0)Σw⁻ term), frame (A).** On the N-cone N_L(κ) = {C_φ(log n) ≤ 0 ∀ n ≥ 2} the joint saving
   is the whole prime term.
   - **Theorem M-N (pole law; PROVED, CERTIFIED).** For EVERY joint pattern (every θ on the torus over the prime powers),
     W^P_T(φ) ≥ a_0[POLE_0(φ) + Ω(0)‖φ‖²] + Σ_{j≥1} a_j(log(jT/2π) − E_κ(jT, L))‖φ‖². No prime data at all.
   - It certifies the cone beyond the single-height cone ceiling by log(A_1/a_0) + o(1) in L. CERTIFIED gains at T = 10¹⁰⁰: dlVP
     0.469 (limit 0.511), Fejér K_4 1.344 (1.386), EFS_4 1.25 (1.293). **P2 HIT.**
   - The S_L(κ) ceiling does NOT move (the aligned cosh witness is outside the cone): this is a gain on a SUB-CONE only.
3. **Detection on the cone (H-D): STOPPED, nothing claimed (lead's ruling; §5).**
   - Both of the lead's tests PASS: (1) circularity, since (Iso) puts no constraint on the target pair and single-height detection with
     (Iso) excludes nothing; (2) class, since the detector lies in the same sub-cone N_L(κ).
   - So under the ruling this is a STOP. The derivation and its certified table exist only in the pre-edit copy MEMO_6f7166bf.md and
     in out/race.*, for bb. They are not a finding here.
   - **Unconditionally the window laws exclude nothing.** Off-line zeros near T, 2T contribute with indefinite sign and with size
     comparable to the target (Prop M-C). That is W1C-B2's cluster case, and no input in the sources read controls it.
4. **Frame (B) calibration.**
   - **Theorem M-X (dichotomy; PROVED).** A kernel positive at EVERY possible zero (strip-positive) needs support
     x0 ≥ (A_1/(4a_0))·log(T/2π)·(1 − o(1)) for the 3-4-1 argument to exclude anything. So unconditional multi-height laws live at the
     classical scale x0 ≍ log T, not at the window scale x0 = 2L ≍ log log T. Window-scale laws are not strip-positive and need
     (Iso)-type control.
   - **Prop M-L (PROVED + CERTIFIED).** My σ > 1 bookkeeping gives exactly Landau's R = A/(2(√a_1 − √a_0)²): 34.8205 for dlVP
     (P8 HIT), 17.27 for Kondrat'ev's k8. This matches Landau's V/2 as quoted by Mossinghoff–Trudgian (CITED-READ). It is weaker than
     dlVP's own 30.4679, Stechkin 9.65, Kadiri 5.69693, MT 5.573412 and MTY 5.558691. No STOP.
   - DMV caps frame (B) at the classical shape (CITED-READ, BDV).
5. **Pole (4b).**
   - Even windows: POLE_0 = 2(∫φ cosh(x/2))² > 0, and the j = 0 term is a_0·Q(φ), where the pole cancels the height-0 primes down to
     ζ's zero sum (≤ 4.6‖φ‖², certified upper bound).
   - Odd / cone windows: POLE_0 = −2I_{1/2}² < 0 (the anti-pole), and it is the COST.
   - **On neither parity does the j = 0 term supply the positivity.** In frame (A) the positivity is the Γ_ℝ factor's at heights
     jT ≥ T (clause (ii), "kept sign that carries no prime" shape, as in H0). The prime-derived sign P ≥ 0 only removes the prime
     liability on the cone. Frame (B) is pole-carried (3/(σ − 1) against 4/(σ − β)) and DMV-capped.
6. **Controls.**
   - FC-DH **PASS**: Λ_DH(3) = −κ log 3 = −0.31209 < 0 and Λ_DH(6) = 1.93636 ≠ 0, CERTIFIED. At a named window the pole law fails for DH
     by −1.425‖φ‖².
   - FC-free (phase-free counterfeit; non-deciding per amendment) **PASS** (P5 PARTIAL MISS at 10⁶): within 3/32 of the single-height cone ceiling, and no
     exclusion even of the 1-line.
   - FC-sinh **PASS**: W1C's detector is not in the cone (PROVED).
   - FC-reg **PASS**: H0's ρ reproduced at L = 3, 5, 8 to all digits.
   - Degree-1 no-go **PASS**: P = 1 + cos θ excludes nothing.
   - P3 (Liouville member sharp to 1/16) **MISS** (§4).
7. **Live gain for M1 (amendment item 6): NONE unconditional.** The STOPPED H-D item is bb's to check first.
8. **Cost:** all runs < 10 CPU-s (Arb). Outputs 1.7 MB. No process left running. 44 GB free.

---

## 1. Objects

- **Weil form, height localisation, S_L(κ)**: as rk3/H §1 (CITED-RECORD rk3/H/MEMO.md :88–102). W_T(φ) = Q(φe^{iT·}), φ real BV on
  [−L, L], κ = 4, C_φ(t) = ∫φ(x)φ(x + t)dx. For real φ (H0 Lemma H1):
  W_T(φ) = POLE_T(φ) + (1/2π)∫|φ̂(u)|²Ω(T + u)du − Σ_n Λ(n)n^{−1/2}·2C_φ(log n)cos(T log n).
- **P** = Σ_{j=0}^{J} a_j cos jθ ≥ 0, a_j ≥ 0, A_1 = Σ_{j≥1}a_j. The family: dlVP (3, 4, 1); Fejér K_J; EFS_J = |Σ_{k=0}^{J} sin(π(k+1)/(J+2))e^{ikθ}|²
  (normalised a_0 = 1). a_0 = (1/2π)∫P > 0 is forced (bb K-4).
- **W^P_T := Σ_j a_j W_{jT}.** The j = 0 term is ζ's height-0 form, with the pole.
- **Joint class 𝒥_T** (KT 4a): c^{(j)}(n) = Λ(n)e^{−ijθ_n}, θ ANY point of the torus over the prime powers used. The multiplicative
  sub-class 𝒥_T^× has θ_{p^k} = kθ_p. The phase-free class ℱ_T has independent θ_n^{(j)} per height j ≥ 1.
- **N-cone** N_L(κ) := {φ ∈ S_L(κ) real : C_φ(log n) ≤ 0 ∀ n ≥ 2}. **Two-bump** φ_δ = 1_{[−L,−L+δ]} − 1_{[L−δ,L]}, δ ≤ log 2,
  L ≥ 3δ/2.
  - Odd, ‖φ‖² = 2δ, Var = 4, κ = 4/√(2δ) (= 3.40 at δ = log 2).
  - C_φ(t) = 2(δ − t)⁺ − (δ − |t − (2L − δ)|)⁺ for t ≥ 0, so φ_δ ∈ N_L.
  - I_s := ∫φe^{sx} = −(2/s)[sinh(sL) − sinh(s(L − δ))].
  - POLE_0 = 2φ̂(i/2)φ̂(−i/2) = −2I_{1/2}².
  - |φ̂(u)| = 4|sin(u(2L−δ)/2)sin(uδ/2)|/|u|, hence M_a := sup_u|φ̂|²(u² + a²) ≤ 16(1 + a²δ²/4) (PROVED).

## 2. Lemma M1 (structure; PROVED, frame (A))

For real φ and any pattern in 𝒥_T:
W^P_T(φ) = Σ_j a_j[POLE_{jT}(φ) + ARCH_{jT}(φ)] − Σ_n w_n P(θ_n), with w_n := Λ(n)n^{−1/2}·2C_φ(log n).
- Proof: H0 Lemma H1 at each height jT with c^{(j)}(n) = Λ(n)e^{−ijθ_n}; Σ_j a_j cos(jθ_n) = P(θ_n). ∎
- **Worst cases.**
  - Joint class: P(θ_n) ∈ [min P, P(0)] = [0, P(0)] for the family (min P = 0). So the subtracted term is
    ≤ P(0)Σw⁺, attained at θ = 0 on supp w⁺ and at argmin P on supp w⁻.
  - Phase-free class: ≤ P(0)Σw⁺ + (A_1 − a_0)Σw⁻.
  - The joint saving is (P(0) − 2a_0)Σw⁻, which is bb's K-1 term.

## 3. The deciding test: the joint ceiling at θ = 0 on S_L(κ) (frame (A))

**Theorem M-S (PROVED; constants CERTIFIED).** Let φ_w = cosh(ηv)1_{[−L,L]} be H0's aligned witness (η ∈ {0.45, 0.5, 0.55}) and θ ≡ 0.
θ ≡ 0 is in 𝒥_T^× because jθ_p = 0 for every j. Then
W^P_T(φ_w) ≤ [a_0 D(L) + Σ_{j≥1}a_j(log(jT/2π) + E⁺(jT)) − A_1ρ(L)]‖φ_w‖²,
with D(L) := [POLE_0 + ARCH_0^{up}]/‖φ_w‖² − ρ(L) ≥ Q(φ_w)/‖φ_w‖².
- So the joint member is indefinite once ρ(L) − Ē⁺ > ℓ + c_P, where c_P := [Σ_{j≥1}a_j log j + a_0 max_L D]/A_1. That is,
  **L^P_ceil(T) ≤ L_ceil at log-height ℓ + c_P.**
- Since ρ(L) ~ e^L (H0), L^P_ceil − L_ceil ≤ log(1 + c_P/ℓ)(1 + o(1)) = O(1/log T).
- **Proof.**
  1. Lemma M1 with θ ≡ 0 gives prime term P(0)ρ‖φ‖².
  2. At height 0 the prime term IS ζ's own (θ·0 = 0), so a_0W_0 = a_0Q(φ_w) = a_0[POLE_0 + ARCH_0 − ρ‖φ‖²].
  3. H0 Lemma H5 bounds ARCH_{jT} + |POLE_{jT}| for j ≥ 1 (CITED-RECORD rk3/H/MEMO.md :146–150; the code E_upper is copied verbatim).
  4. ARCH_0 ≤ Ω_up(4π)‖φ‖² + (Var²/π)[(log 2 + 1)/(4π) + …], because Ω is even and increasing (Y1 (C4)), Ω(4π) > 0, and
     |φ̂(u)| ≤ Var/|u|.
  5. POLE_0 = 2(∫φ_w cosh(x/2))² in closed form. ∎
- **The constant** (out/shift.out 0ac40212): max_{L∈[1,8]} D = 4.609 (η = 0.45), 4.525 (0.5), 4.452 (0.55).
  - D's true value is ≈ Q(φ_w)/‖φ‖², which is small (ζ's zero sum). Most of the 4.5 is my crude ARCH_0 bound plus the pole/PNT
    difference, so it is an upper bound only.
  - c_P ≤ 2.904 (dlVP), 1.719 (Fejér K_4), 1.725 (EFS_4).
- **CERTIFIED table** (out/ceilS.out f05f7003). L_ceil is H0's rule recomputed from H0's certified ρ (rk3/H/out/ceil_even_*.json);
  L^P_ceil is the joint upper bound; grid 1/16.

| T | ℓ | L_ceil | dlVP | Fejér K_4 | EFS_4 |
|---|---|---|---|---|---|
| 10⁶ | 11.98 | 2.4375 | 2.625 (+3/16) | 2.5625 (+2/16) | 2.5625 (+2/16) |
| 3·10¹² | 26.89 | 3.1875 | 3.3125 (+2/16) | 3.25 (+1/16) | 3.25 (+1/16) |
| 10²⁰ | 44.21 | 3.75 | 3.8125 (+1/16) | 3.75 | 3.75 |
| 10¹⁰⁰ | 228.42 | 5.4375 | 5.4375 | 5.4375 | 5.4375 |

- **FC-reg PASS.** My own Arb prime sums (n ≤ e¹⁶, 595 877 prime powers) give ρ(3) = 22.44219319096…, ρ(5) = 154.97865871252…,
  ρ(8) = 2993.77056920959…. Each overlaps H0's certified ball.
- **Reading.** The joint constraint disarms only the Liouville (θ_p = π) witness, which never bound. The binding witness (θ = 0) is
  in the joint class, so every law valid on 𝒥_T × S_L(κ) is capped at L_ceil + O(1/log T).
  - L^P_cert ≤ L^P_ceil, so certification cannot pass the single-height ceiling by more than O(1/ℓ) (here ≤ 3/16).
  - **Race.** W1C's sinh detector has κ ≤ 3.01 (in S_L(4)), so H0's Theorem G_T carries over with L^P_ceil in place of L_ceil:
    L_det − L^P_ceil ≥ 0.636 − 3/16 > 0.44 at every η.
    - Why the single-height L_det may be used for the multi-height form (n-M2): L^P_det ≥ L_det. In the race's scenario (only the
      target off-line), a_0W_0 + Σ_{j≥2}a_jW_{jT} ≥ −O(e^{2ηL}/T²), because the heights 0 and 2T see only on-line zeros plus the far
      quartet. So the combination is indefinite no earlier than a_1W_T is. This is crude; the 3/16 occurs only at ℓ ≈ 12, where H0's gaps are larger.
  - **Early stop (a), frame (A), PROVED: L^P_ceil = L_ceil + O(1/log T).** This is analogous to (Phase): phase-agnostic multi-height
    laws stop where single-height ones do.

## 4. Sign-changing windows: the N-cone (frame (A))

**Theorem M-N (pole law; PROVED).** For φ ∈ N_L(κ), every T with jT ≥ 2πe², and EVERY θ in the torus:
W^P_T(φ) ≥ a_0[POLE_0(φ) + Ω(0)‖φ‖²] + Σ_{j≥1}a_j[log(jT/2π) − E_κ(jT, L)]‖φ‖².
- **Proof.**
  1. Here w_n ≤ 0 and P ≥ 0, so −Σw_nP(θ_n) ≥ 0 (Lemma M1).
  2. ARCH_0 ≥ Ω(0)‖φ‖², because Ω ≥ Ω(0).
  3. For j ≥ 1, use H0 Lemmas H2–H3 (E_κ = E_lower, copied verbatim). ∎
- **No prime data enters.** On N_L, POLE_0 < 0, and the bound's only cost is a_0|POLE_0|.
- **Equivalent form:** a_0Q(φ) + Σ_{j≥1}a_j ARCH − a_0S with S := Σ|w_n|, since Q = POLE_0 + ARCH_0 + S on the cone. By PNT,
  S/|POLE_0| → 1 (from above). CERTIFIED: 1.542, 1.151, 1.057, 1.018, 1.007, 1.0025, 1.0010 at L = 2…8 (out/ncone.out e923c61d).

**Comparators (two-bump, δ = log 2; all CERTIFIED with exact Arb prime sums for L ≤ 8).**
- Single-height cone law (class C_T): W_T ≥ (ℓ − E)‖φ‖² − S.
- Single-height cone ceiling: the Liouville member, W_T ≤ (ℓ + E⁺)‖φ‖² − S_odd + S_even.
- Joint ceiling, Liouville joint member (θ_p = π):
  W^P = a_0(POLE_0 + ARCH_0) + Σ_{j≥1}a_j(·) + P(π)S_odd + P(0)S_even, bounded above with ARCH_0^{up}.
- Phase-free ceiling: a_0(POLE_0 + ARCH_0^{up}) + Σa_j(ℓ_j + E⁺)‖φ‖² − (A_1 − a_0)S.

| T | P | single cert | single ceil | multi cert (pole law) | multi ceil (Liouville) | free ceil | gain = multi cert − single ceil | log(A_1/a_0) |
|---|---|---|---|---|---|---|---|---|
| 10⁶ | dlVP | 3.156 | 3.25 | 3.469 | 3.875 | 3.344 | 0.219 | 0.511 |
| 3·10¹² | dlVP | 3.969 | 4.031 | 4.406 | 4.594 | 4.0625 | 0.375 | 0.511 |
| 10²⁰ | dlVP | 4.469 | 4.531 | 4.938 | 5.0625 | 4.531 | 0.406 | 0.511 |
| 10⁵⁰ | dlVP | 5.406 | 5.469 | 5.906 | 5.969 | 5.469 | 0.438 | 0.511 |
| 10¹⁰⁰ | dlVP | 6.125 | 6.156 | 6.625 | 6.656 | 6.156 | 0.469 | 0.511 |
| 10¹⁰⁰ | Fejér K_4 | 6.125 | 6.156 | 7.5 | 7.781 | 6.156 | 1.344 | 1.386 |
| 10¹⁰⁰ | EFS_4 | 6.125 | 6.156 | 7.406 | 7.469 | 6.156 | 1.25 | 1.293 |

(Full table at five heights for each P: out/ncone.out. Grid 1/32.)

- **P2 HIT** at T ≥ 10²⁰ (every entry within log(A_1/a_0) ± 0.15). The gain tends to log(A_1/a_0) because the pole law's threshold is
  a_0|POLE_0| ≈ A_1ℓ‖φ‖², while the single ceiling is S ≈ |POLE_0| ≈ ℓ‖φ‖².
  - **Corollary (PROVED):** with Fejér K_J (A_1/a_0 = J) the cone is certified at e^L ≍ J·log T for ANY J. The certified object is a
    positive combination of Weil values at heights 0, T, …, JT. It says nothing about any single height.
- **P3 MISS** (multi ceil − multi cert ≤ 1/16 everywhere). Observed: dlVP 0.41, 0.19, 0.125, 0.0625, 0.031, i.e. O(1/ℓ) from the
  height-0 bounds (Ω(0) against ARCH_0^{up}). Fejér/EFS 0.06–0.41: these have P(π) > 0, so θ_p = π is the wrong member; argmin P is
  not π. The pole law's sharpness for those P is OPEN (§11.3). P3 matters only for sharpness, not for the gain.
- **FC-free PASS** (P5, a check, not deciding): the phase-free ceiling is within 0 … +1/16 of the single-height cone ceiling at every entry except dlVP at 10⁶ (+3/32; P5 PARTIAL MISS there)
  entry. Dropping the joint constraint returns the single-height situation, so the joint constraint is what does the work ON THE CONE.
  On S_L(κ) the same control decides nothing (bb K-3), as §3 shows.

## 5. Detection on the cone and the race (frame (A))

**H-D (the (Iso)-conditional detection on the cone): STOPPED.**
- **The lead's ruling.** The STOP rule covers conditional results whose shape is beyond VK. Rev 0 contained such a result (width
  ≍ ½log(a_1/a_0)/log log T under W1C's (Iso)). The ruling reached me after rev 0 was written.
- **Test (1), circularity (KT 3a / KT39): PASS.**
  - (Iso) asserts that every OTHER zero is on the line, so it places no constraint on the target pair ½ ± η + iγ₀ itself.
  - Single-height detection with the same (Iso) input excludes nothing:
    - the degree-1 polynomial (a_1 = a_0) gives F(½) < 0 at every L (CERTIFIED below);
    - the anti-aligned phase pattern mimics a zero ON the 1-line at height T (Σ Λ(n)n^{−σ}cos(γ₀ log n) ≈ −Σ Λ(n)n^{−σ}), so no
      single-height phase bound can separate the two.
  - Within this frame the width therefore comes from P ≥ 0 at heights 0, T and 2T, not from (Iso) alone.
  - **Answered by bb (n-M1; REVIEW_RK4_PHASE_I Ruling 1).** The decisive form of test (1) is whether (Iso) PLUS the classical toolkit
    implies the conclusion, and it does:
    - divide the quartet out to get ζ*, which has all zeros on the line;
    - Littlewood's argument (Borel–Carathéodory plus three circles) then gives ζ*′/ζ* ≪ log log t;
    - 3-4-1 then gives 1 − β₀ ≫ 1/log log γ₀.
  - **H-D: classical shape under (Iso), re-derived; not a finding** (KT-RK4 6c).
- **Test (2), class: PASS.**
  - The detector φ_δe^{iγ₀·} is the two-bump window, and φ_δ ∈ N_L(κ). The cone condition is on φ only, so it does not depend on the
    height. The off-line zero's window therefore lies in the same sub-cone as the certification law.
  - The S_L(κ) ceiling is computed separately (§3) and is unchanged.
- **Hence STOP.** Nothing is claimed. The statement, proof and certified table are in MEMO_6f7166bf.md §5 and out/race.out (now c928c9ae, re-run with the corrected I_s),
  for bb. They are not a finding in this memo.
- **Why the joint constraint is what does the work here (PROVED).**
  - **Degree 1** (P = 1 + cos θ, a_1 = a_0) excludes nothing, even under (Iso): F(½) ≤ 2(a_1 − a_0)I² − (…) < 0. CERTIFIED: max_L F(½) ≤ −179.5,
    −272.9, −645.1, −1265 at T = 3·10¹² … 10¹⁰⁰.
  - **The phase-free counterfeit** adds the cost (A_1 − a_0)S ≈ (A_1 − a_0)|POLE_0|. CERTIFIED for L ≤ 8: max_L F_free(½) ≤ −869
    (dlVP, 3·10¹²) … −6299 (dlVP, 10¹⁰⁰), and for EFS_4 and Fejér K_4 similarly. So it does not even exclude the 1-line.
  - For L > 8 the same holds by PNT (S/|POLE_0| → 1, and ≥ 1.001 on L = 2…8; needs S ≥ (a_1 − a_0)|POLE_0|/(A_1 − a_0), i.e. ≥ ½|POLE_0| for dlVP). That
    step uses an explicit Chebyshev bound, FROM MEMORY and not load-bearing (FC-free is non-deciding).
- **Prop M-C (the unconditional obstruction; PROVED).**
  - For real odd φ, an off-line pair at height T + u with displacement η′ contributes −2Re[φ̂(u − iη′)²] to W_T.
  - For the two-bump, φ̂(w) = 2[cos(wL) − cos(w(L − δ))]/(iw) exactly. For small δ the contribution is
    ≈ 4δ²(1 − cos(2uL)cosh(2η′L)): it changes sign in u on the scale 1/L. The same holds near 2T, weighted a_2.
  - **CERTIFIED example at a FIRING target (rev 4, bb M3-1; m0_mc.py 29b844c8 → out/mc.out f412e5f8).**
    - The detector d₀: dlVP, δ = log 2, L = 9.59, a = 1.5, centred at the target, T = γ₀ = 3·10¹².
    - Target at ½ + 0.49 + iγ₀ (admissible: ε = 0.01 > ε_adm(3·10¹²) = 0.0063): F(d₀) = +2374.606… > 0, so the target alone fires.
    - Add one companion pair ½ ± 0.49 + i(γ₀ + 0.1695), with the same displacement: its contribution is c = +33311.746…, against
      the target pair's −33334.382…. Then F(d₀) = −30937.140… < 0, and the detector no longer fires.
    - All Arb balls, radii < 1e−40.
    - This is a per-detector instance (one d₀), not an ∃∀ barrier (bb P-3).
    - Rev 1–3 quoted η = 0.486, where the target alone does NOT fire (F = −6.833, CERTIFIED). That example was stated at a
      non-firing target and is replaced.
  - Absorbing zeros with η′ ≤ η_max through Ξ (W1C erratum R2) costs ≍ e^{2η_maxL}·A ℓ. Against the target e^{2ηL} this leaves a
    band η − η_max ≲ log(Aℓ)/(2L) ≈ ½ at the window scale.
  - So an unconditional version needs a count of off-line zeros with displacement in [η − ½ + o(1), η] in unit windows at T and 2T,
    i.e. cluster control (W1C-B2). No such input is in the sources read; zero-density near σ = 1 is global in height (KLN not
    re-read; FROM MEMORY).
  - **Unconditionally, the window laws therefore exclude NOTHING.** That is worse than classical: the lead's v1 expectation
    "recovers classical" MISSES in frame (A).
- **FC-sinh (P7; PROVED).** For W1C's sinh(ηv) detector with ηL ≥ 1, η ≤ ½:
  C_sinh(log 2) = ½[sinh(z)/η − (2L − log 2)cosh(η log 2)], with z = η(2L − log 2) ≥ 2 − ½log 2 = 1.653.
  - sinh z/z ≥ 1.52 > cosh(0.347) = 1.061, so C_sinh(log 2) > 0 and sinh ∉ N_L.
  - So W1C Theorem A's detector meets only the S_L-wide ceiling of §3, and its race is H0's.

## 6. Frame (B): the strip-positive kernels, the classical calibration, DMV

**Theorem M-X (dichotomy; PROVED from the explicit formula).** Let h be even, real, Lipschitz with h′ of bounded variation,
supp h ⊂ [−x0, x0], h ≥ 0 on [log 2, x0], Var h′ ≤ V·h(0), and strip-positive: Re ĥ(u + iy) ≥ 0 for u ∈ ℝ, |y| ≤ ½. Use it at heights
jT with P (a_j ≥ 0, a_1 > a_0). If the resulting 3-4-1 inequality excludes a zero at height T for some η, then
x0 ≥ [A_1 log(T/4π) + Σa_j log j − a_0|Ω(0)| − O_V(1/T)]/(4a_0).
- **Proof.**
  1. **Strip positivity ⇔ k := h·cosh(x/2) is positive definite.** Re ĥ(u ± i/2) = k̂(u). Re ĥ is harmonic, bounded and → 0 in the
     strip, so boundary positivity implies interior positivity. Then |k(x)| ≤ k(0) = h(0) (Bochner; k is continuous).
  2. **Inequality "zero side ≤ pole + arch".** It comes from h ≥ 0 on the primes and P ≥ 0. Every zero contributes ≥ 0 (strip
     positivity), so drop all but the target quadruple. That leaves
     2a_1∫k·w_η ≤ 2a_0∫k + Σ_j a_j ARCH_j + |POLE_{j≥1}|, with w_η := cosh(ηx)/cosh(x/2) ∈ (0, 1].
  3. **Bounding the zero side minus the pole.** a_1w_η − a_0 ∈ (−a_0, a_1 − a_0], and a_1 < 2a_0 (EFS, Prop M-E). So the LHS minus
     2a_0∫k is ≤ 2a_0∫|k| ≤ 4a_0x0·h(0).
  4. **Bounding the arch terms.** ĥ ≥ 0 on ℝ (y = 0 is in the strip) and |ĥ(u)| ≤ V h(0)/u². So ARCH_j ≥ h(0)[Ω(jT/2) − O(V/T)] for
     j ≥ 1 and ARCH_0 ≥ Ω(0)h(0). Binet bounds Ω(jT/2) ≥ log(jT/4π) − O(1/T). ∎
- **Reading.**
  - Unconditional (zero-dropping) multi-height laws need prime support up to T^{A_1/(4a_0)·(1−o(1))} ⊃ T^{1/4}: the classical scale.
  - Window-scale kernels (x0 = 2L ≍ log log T) cannot be strip-positive, so they need (Iso)-type control (§5).
  - The dichotomy is exponential against linear: Weil autocorrelation kernels get POLE ≍ e^L at the price of positivity at on-line
    zeros only, while strip-positive kernels get POLE ≤ 4x0h(0).
  - **CITED-SECOND (via MT 1410.3926 §2, refs/1410.3926.txt :173–264):** Kadiri's compact kernel h_θ on [0, d_1(θ)] with
    K(w, θ) = ∫_0^{d_1}(a_1e^{−u} − a_0)h_θ(u)e^{wu}du is this frame. Its (a_1e^{−u} − a_0) is my (a_1w_η − a_0). Heath-Brown 1992 was
    not reachable at source this session (n2).

**Prop M-E (EFS; PROVED, CERTIFIED J ≤ 8).** For P ≥ 0 of degree J, a_1/a_0 ≤ 2cos(π/(J+2)) < 2, attained by EFS_J.
- **Proof.** Fejér–Riesz gives P = |Σq_ke^{ikθ}|², hence a_0 = Σq_k² and a_1 = 2Σq_kq_{k+1}. The ratio is a Rayleigh quotient of
  the path adjacency matrix, whose λ_max is 2cos(π/(J+2)), with Perron vector sin(π(k+1)/(J+2)).
- Fejér–Riesz is FROM MEMORY. a_1 ≤ 2a_0 alone follows from ∫P(1 − cos θ) ≥ 0, PROVED.
- CERTIFIED (out/efs.out 376ace7c): |a_1/a_0 − 2cos(π/(J+2))| < 10⁻⁴⁶ for J = 1…8. J = 1 gives a_1 = a_0: **degree 1 can never beat
  the pole**.

**Prop M-L (classical calibration; PROVED, CERTIFIED).** With W1C Lemma 3.1 (−ζ′/ζ(1 + r) ≤ 1/r + r/e), the Hadamard/Binet bound
−Re ζ′/ζ(σ + it) ≤ −Re 1/(s − ρ₀) + ½log(t/2π) + O(1/t) (W1C Lemma 3.3 route, CITED-RECORD) and P ≥ 0, one gets
a_1/(σ − β) ≤ a_0/(σ − 1) + (A/2)log T + O(1).
- With σ − 1 = r/log T, 1 − β = ε/log T: ε ≥ a_1/(a_0/r + A/2) − r. Maximised over r, this gives
  **R = 1/ε = A/(2(√a_1 − √a_0)²)** (out/cls.out f2754712):

| P | R (mine = Landau V(P)/2) |
|---|---|
| dlVP (3, 4, 1) | **34.8205** |
| EFS_4 | 18.2314 |
| Kondrat'ev k8 (MT Table 2 coefficients) | 17.2723 |
| Fejér K_4 | 28.4990 |

- This is exactly Landau's R_0 = V/2 with V_n = inf (f_n(0) − a_0)/(√a_1 − √a_0)² (CITED-READ, MT refs/1410.3926.txt :89–103). MT
  :147–160 gives 34.468305 < V < 34.48899, so Landau's method gives R ≈ 17.24 at best.
- **Literature constants (CITED-READ, MT Table 1, :61–68; MTY 2212.06867 abstract :12–14 and Thm 1.3 :123–126):**
  - dlVP 1899: 30.4679. Westphal: 17.537. Stechkin 1970: 9.65 (CITED-SECOND via MT). RS 1975: 9.64591. Ford 2002: 8.463.
  - Kadiri 2005: 5.69693 (via MT §2). MT 2015: 5.573412. MTY 2022: 5.558691.
  - VK: Bellotti 54.004 (wall3/P/refs/2306.10680.txt :15, :100–103, CITED-READ); MTY 55.241 (:13); Ford 57.54 (MT :43).
- **P8 HIT.** Mine (34.82) is weaker than dlVP's own 30.4679 (I did not read his bookkeeping). There is no unconditional
  region below R = 5.5586 or at VK, so **no STOP**.
- **DMV (KT 5b; CITED-READ via BDV, wall9/P/out/refs/BDV.txt :21–39, :52–60).**
  - Every frame-(B) input above (Λ ≥ 0, P ≥ 0, strip positivity, a pole, an O(log T) bound for −Re ζ′/ζ) holds for Beurling systems
    with N(x) = ρx + O(x^θ).
  - DMV's system "also realizes the classical de la Vallée Poussin zero-free region" (:37–39) and "a zeta function might not have a
    wider zero-free region … if we only require … multiplicative structure and (1.1)" (:56–59).
  - So frame (B) is **DMV-capped at the classical shape**. Going beyond needs growth input (Littlewood, VK) or the functional
    equation used essentially. M-X and M-L use neither.
  - **Early stop (a), frame (B): the classical region, pole-carried, DMV-capped**, as bb predicted. That is a known theorem
    re-derived, so it is calibration and not exclusion.

## 7. The pole (KT 4b) and (Derived sign lost)

| window | POLE_0 sign | j = 0 term | who supplies the positivity |
|---|---|---|---|
| even (cosh, aligned witness) | 2(∫φcosh(x/2))² > 0 | a_0Q(φ): pole and height-0 primes cancel to ζ's zero sum. Certified upper bound D ≤ 4.6‖φ‖²; the true value is small | Γ_ℝ at heights jT ≥ T (ℓ per unit a_j), as in H0. Primes are the liability (θ = 0) |
| odd / N-cone (two-bump) | −2I_{1/2}² < 0 (anti-pole) | the COST, a_0\|POLE_0\| ≈ a_0S | Γ_ℝ at heights jT ≥ T. The prime term is ≥ 0 for every joint pattern (P ≥ 0, Λ ≥ 0, C ≤ 0), so it is harmless, not supplying |
| frame (B) kernel | 2∫k > 0 | dominant upper term a_0·2∫k, beaten by a_1 > a_0 | pole-carried inequality. Sign from P ≥ 0, Λ ≥ 0 and zero-side strip positivity |

- **Does the j = 0 term supply the positivity? No, in frame (A), on both parities.** In frame (B) the argument is pole-carried in the
  classical sense: the pole is the term the zero must beat.
- **(Derived sign lost).**
  - (i) does not apply: no multiplicative-weight (Lorentzian) generating form is used.
  - (ii): in frame (A) the kept positivity is the completion's (Γ_ℝ at heights ≥ T), the "kept sign that carries no prime" shape. The
    prime-derived sign survives the completion only on the cone, and only as harmlessness of the prime term; there the pole (j = 0) is
    the cost that caps the reach (log(A_1/a_0)) and the resolution (½log(a_1/a_0)/log log T, a_1 < 2a_0).
  - In frame (B) the prime-derived sign survives the completion and yields the classical region. That is a sign for an UPPER bound on
    a combination of R-values, not a sign for R, so it falls outside the pattern's scope (CORE :108–109).
  - I do not claim either frame meets the pattern's refutation clause.

## 8. Controls

| control | result | detail |
|---|---|---|
| FC-DH (Euler-product input, by name) | **PASS** | Λ_DH via a(n)log n = Σ_{d\|n}Λ_DH(d)a(n/d), a = (1, κ, −κ, −1, 0) mod 5, κ = 0.284079 (CITED-RECORD wall2/H/harness.py :243–250, as in H0). Λ_DH(3) = −κ log 3 = −0.312093 < 0; Λ_DH(6) = 1.936356 ≠ 0. 30 certified negatives and 31 non-prime-power supports for n ≤ 100. **Named failure:** δ = 0.12, L = 0.61. The negative lobe (0.98, 1.22) holds only n = 3 (no boundary ambiguity) and the positive lobe holds none. DH's multi-height prime functional is −0.0427447·P(T log 3) < 0 whenever P(T log 3) > 0, i.e. −0.342 = −1.425‖φ‖² at T = 2π/log 3. The pole law (which needs it ≥ 0) FAILS for DH. out/dh.out b29b7b06 |
| FC-free (phase-free counterfeit; non-deciding) | **PASS** | §4 ceilings within 1/16 except dlVP at 10⁶ (+3/32); §5 no exclusion even at η = ½ |
| FC-sinh | **PASS** | §5 (PROVED) |
| FC-reg (H0 ρ) | **PASS** | §3 |
| Degree-1 no-go | **PASS** | §5 and Prop M-E |
| P3 sharpness of the Liouville member | **MISS** | §4 |

## 9. KT-RK4 scoring (PLAN v1.1 §4, IN FORCE)

| item | status |
|---|---|
| 0 / 0a | **No exclusion claimed.** Frame (A): Theorem M-S (all T; c_P explicit), M-N (all T, every θ), H-D: STOPPED, nothing claimed (§5). Frame (B): M-X, M-L, DMV cap. Every inequality is labelled with its frame |
| 1 Labels | Load-bearing: CITED-RECORD H0 Lemmas H1–H5 (code copied verbatim, md5 b00d5394 source), Y1 (C2)/(C4), W1C Lemmas 3.1–3.3 (bb ✓), (Iso) as in W1C. CITED-READ: MT, MTY, Bellotti, BDV/DMV, GS (:11–12). CITED-SECOND: dlVP, Stechkin, Kadiri, Heath-Brown (via MT). FROM MEMORY, not load-bearing: Fejér–Riesz (Prop M-E's attainment only), the Chebyshev step in FC-free for L > 8, KLN, the RH-except-one-zero heuristic |
| 2 Uniformity | M-S and M-N are theorems for every T. Tables are calibration. H-D is not scored (STOPPED) |
| 3 Circularity | (3a) No Σp^{−1/2−iT} input: the laws use only Λ ≥ 0 and P ≥ 0. (3b) No realisability is used; 𝒥_T is the whole torus (4a). (3c) Euler-product input named: Λ(n) ≥ 0 on prime powers, which DH fails at n = 3 |
| 4 Detection | No detection result is claimed. H-D (with W1C's (Iso)) is STOPPED. Theorem A's sinh detector is outside the cone (FC-sinh) |
| 4a | 𝒥_T = every θ in the torus. M-N holds for all of it. M-S's witness θ = 0 is in it |
| 4b | §7 |
| 5 / 5a / 5b | Closure (i): DH fails by name (FC-DH). EP5/EPQ2 fail Λ ≥ 0 / prime-power support (as H0 §8). TW, G, BDR/PT2 fail at the explicit formula. Weng W has no Euler product, so out of class. (iv)/(v) n/a. 5a: §6 table. 5b: frame (B) DMV-capped |
| 6 / 6a | Consistent with classical and VK: nothing unconditional. Ω: GS refs/math_0501232.txt :11–12 (Levinson, improving Littlewood: \|ζ(1+it)\| ≥ e^γ log₂t + O(1) i.o., unconditional) is consistent with everything here, and no claim is drawn from it (bb K-6). AH: no correlation statistic. (Phase): M-S is analogous. (Reach): no exclusion is claimed, so not used |
| 7 Governance | Unreviewed. bb to check, and to check the STOPPED H-D item before anything is written as a finding. Nothing leaves the team |

**Gate (M0): NO.**
- Early stop (a) REACHED in both frames:
  - (A) L^P_ceil = L_ceil + O(1/log T), Theorem M-S;
  - (B) classical region, pole-carried, DMV-capped.
- Early stop (b) KT1: not triggered (no fitted per-T parameter; L, δ, a are chosen, not fitted to ζ's data).

**Proposed record sentence (for the lead; not applied).**
> RK-4 M0: for class-uniform laws (frame (A)), a 3-4-1-type multi-height window law cannot pass RK-3 H0's ceiling, because the binding aligned witness θ = 0 is in the joint
> class (L^P_ceil ≤ L_ceil at log-height + c_P, c_P ≤ 2.9). The joint constraint helps only on windows with non-positive autocorrelation
> on the primes. There it removes the prime liability for every phase pattern, and the height-0 anti-pole becomes the only cost: a gain
> of log(A_1/a_0) in certification, on that sub-cone only, for a positive combination of heights 0…JT; nothing at any single height. Unconditionally, window-scale laws exclude nothing (off-line zeros near T
> and 2T have indefinite sign).
> Zero-dropping (strip-positive) kernels need support ≥ (A_1/4a_0) log T, which returns Landau/dlVP's classical region, DMV-capped.

## 10. PREREG predictions against outcomes (PREREG 1457cebe)

| id | outcome |
|---|---|
| P1 joint − single ceiling ∈ {0, 1/16, 2/16} | **PARTIAL MISS**: 3/16 at T = 10⁶ (dlVP), otherwise in band. O(1/ℓ) shape HIT |
| P2 cone gain log(A_1/a_0) ± 0.15 at T ≥ 10²⁰ | **HIT** (dlVP 0.406–0.469; K_4 1.31–1.34; EFS_4 1.22–1.25) |
| P3 Liouville member within 1/16 of the pole law | **MISS** (dlVP O(1/ℓ): 0.41 → 0.03; Fejér/EFS have P(π) > 0) |
| P4 (Iso) width | **NOT SCORED**: H-D STOPPED under the lead's ruling (values in MEMO_6f7166bf.md, for bb) |
| P5 phase-free | **PARTIAL MISS** (ceilings within 1/16 except dlVP at 10⁶, +3/32; no exclusion at η = ½) |
| P6 DH | **HIT** (−0.31209; named failure −1.425‖φ‖²) |
| P7 sinh ∉ N_L | **HIT** (PROVED) |
| P8 R ∈ [28, 40]; literature constants | **HIT** (34.8205 = Landau's V/2; constants as read) |
| P9 EFS | **HIT** |
| Overall reading | **HIT**: S_L-wide (i) MISS (no gain); cone gain HIT; (ii) the pole does not supply positivity; (iii) unconditional: nothing at window scale, classical only in frame (B); H-D STOPPED |

## 11. OPEN

1. **H-D: resolved by bb (Ruling 1).** It has the classical shape under (Iso) and is re-derived; it is not a finding (n-M1).
2. **Unconditional cone detection** needs cluster control at unit height windows near T and 2T (Prop M-C; W1C-B2). No source read
   supplies it. A Turán power-sum / Jensen local count at displacement ½ − O(1/log log T) is the obvious place to look; FROM MEMORY,
   it costs T^{c(1−σ)}-type factors, which are fatal here.
3. **Sharpness of the pole law** for P with P(π) > 0: the member θ_p = argmin P (e.g. 2π/5 for K_4) was not computed. Also, a sharper
   ARCH_0 upper bound would shrink c_P (4.5 is mostly my bound; ζ's true Q(φ_w)/‖φ‖² is small).
4. **M-X's constant** (A_1/(4a_0)) is not optimised against Kadiri-type kernels. A region cap (the best R from 𝔉) is not proved; DMV
   gives only the shape.
5. **A′ (far-field) version of H-D** (other off-line zeros with displacement ≤ η and a far-field budget): SKETCH only; not done.
6. **M1 (amendment item 6):** no unconditional live gain, so M1 should not run. The STOPPED H-D item waits for bb.

## 12. Files (rk4/M/; md5, first 8 characters)

- **Memo copies:** MEMO_6f7166bf.md (rev 0, pre-edit).
- **Pre-registration:** PREREG.md 1457cebe; PREREG_LEAD.md 996a3420 and PREREG_LEAD_AMEND.md 285257f0 (both unedited).
- **Code:**
  - m0_lib.py da786b9f (rev 3: lead's I_s fix 0e6b808f, plus pole0_cosh; pre-edit copies m0_lib_4eda1eaa.py, m0_lib_0e6b808f.py). Lines "verbatim from rk3/H/h0_run.py" are h0_run.py :26–89 (b00d5394), identical apart from blank and
    section-comment lines (checked by diff).
  - m0_run.py 176633a5 (pole0_cosh; pre-edit copy m0_run_4caf6103.py). test_m0_lib_quadrature.py 025703a1 (poleW check calls pole0_cosh; pre-edit copy _ff08ec06).
  - m0_mc.py 29b844c8 (rev 4, Prop M-C) → out/mc.out f412e5f8.
  - m0_shift.py 1086be5b (pole0_cosh; pre-edit copy m0_shift_294f31ca.py).
- **Outputs (out/):**
  - efs.out 376ace7c / .json 70cbfc1a;
  - dh.out b29b7b06 / .json 89768746;
  - cls.out f2754712 / .json 92cea009;
  - ceilS.out f05f7003 / .json 56f3c0c3;
  - ncone.out e923c61d / .json edc2afdc (re-run; pre-fix copies in out_pre_isfix/);
  - race.out c928c9ae / .json b9361788 (re-run);
  - shift.out 0ac40212 / .json f59c68a0.
  - DONE files for each stage.
- **Sources (refs/):** 1410.3926 (MT), 2212.06867 (MTY), math_0501232 (GS), as PDF + pdftotext. Bellotti and BDV were read from
  wall3/P/refs and wall9/P/out/refs.
- **Environment:** python-flint 0.9.0 ([local venv]), prec 160, BLAS/OMP/MKL threads 1, ≤ 3 concurrent workers. Total
  under 10 CPU-s. No process left running.

## 12a. I_s correction: every number that moved (rev 3)

- **Test:** test_m0_lib_quadrature.py → FAILS 0 (I_s, odd symmetry, tb_pole0, tb_Ma, tb_norm2, C_φ, φ̂, C0, Cfun, pole0_cosh).
- **Unchanged (byte-identical outputs):** ceilS (M-S table, FC-reg), shift (c_P), efs, dh, cls. These do not use I_s.
- **M-N table (§4):**
  - dlVP multi cert / multi ceil / free ceil / gain:
    - 10⁶: 3.281 → 3.469, 3.75 → 3.875, 3.1875 → 3.344, gain 0.031 → 0.219;
    - 3·10¹²: 4.344 → 4.406, 4.531 → 4.594, 4.0 → 4.0625, 0.313 → 0.375;
    - 10²⁰: 4.906 → 4.938, 5.031 → 5.0625, 4.5 → 4.531, 0.375 → 0.406;
    - 10⁵⁰: free ceil 5.4375 → 5.469.
  - Fejér K_4 at 10¹⁰⁰: multi ceil 7.75 → 7.781. At 10⁶–10⁵⁰, Fejér/EFS entries moved by ≤ 1/16 (out/ncone.out e923c61d).
  - The 10¹⁰⁰ gains (0.469, 1.344, 1.25) are unchanged.
- **S/|POLE_0| at L = 2…8:** 0.710, 0.868, 0.953, 0.980, 0.993, 0.997, 0.9991 → 1.542, 1.151, 1.057, 1.018, 1.007, 1.0025, 1.0010. The
  old |POLE_0| was too large. The limit 1 is unchanged; it is now approached from above.
- **Race (rev-0 H-D table, STOPPED, in MEMO_6f7166bf.md):**
  - ε_P moved in the 5th decimal (dlVP 3·10¹²: 0.013995 → 0.013988; EFS_8: 0.029411 → 0.029403); the 10^{10⁴} values are unchanged
    to 6 digits.
  - FC-free maxima: e.g. −869 → −872.9 (dlVP, 3·10¹²).
  - Degree-1 values unchanged.
- **Prop M-C:** target −7742.1 → −7738.2 (Arb); the companion's +7733.3 is unchanged (it used φ̂ directly). Superseded in rev 4 by the
  firing-target example (§5, out/mc.out).
- **Scoring:** P2 still HIT (dlVP 0.406–0.469 at T ≥ 10²⁰). P3 still MISS (dlVP 0.41 → 0.03). **P5 becomes PARTIAL MISS** (dlVP at
  10⁶: free ceil 3.344 vs single ceil 3.25, +3/32 > 1/16). FC-free's no-exclusion part still PASSES.


# REVIEW_ORTH2_TENSOR: bb's review of the tensor gate (ORTH-2; KT-ORTH2 in force, PLAN 8922611a)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF).
- tensor/MEMO.md **8125887c** (200 lines).
- PREREG.md **736283b0** (mtime 19:14:56).
- numerics.py 3f1be408 and numerics.out **ada45775** (both 19:20:46).
- PREREG_LEAD 6a261795 and PREREG_LEAD_AMEND 190e8ebb.
- orth2/PREREG_LOG.md.

## Verdict: G-T = NO CONFIRMED. Early stop (a) is CONFIRMED for T₀ (Theorems B, B′), once the test wording is corrected (G-1). Class T \ T₀ for (L1) is NOT closed as written (A-1). There are two more required fixes, B-1 (scope of "classical shape") and S-1 (the 6″ scorecard)

### Checked ✓

- **Timing (mtime).** PREREG 19:14:56 < numerics 19:20:46 < MEMO 19:24:48. P2's bound "w_k(γ) ≤ 1/(C_H log γ), uniform in k" and P3's
  DMV statement were registered before the proof.
- **Theorem B's algebra, re-derived.**
  - With δ = 1 − β and σ − 1 = λδ, the inequality gives δ·Pen ≥ c_j/(1+λ) − c_0/λ.
  - This is maximised at λ = √c_0/(√c_j − √c_0), with value (√c_j − √c_0)², which is (4.1).
  - Pen ≥ c_j·C_H log(γ+2) gives (4.2), w < 1/(C_H log(γ+2)).
  - c_j ≤ 2c_0 follows from the Bohr mean of P(θ)(1 − cos τ_jθ) ≥ 0, giving κ ≤ (1 − 1/√2)² = 3/2 − √2.
- **The numbers, checked by hand.**
  - dlVP: (2 − √3)²/5 = 0.0143594.
  - κ₄ = (√8 − √5)²/20 = 0.0175445.
  - The cap is 0.0857864.
  - k·κ_k → (√2 − 1)². The CERTIFIED ordering (maximum at k = 4) is right, and the registered "decreasing in k" sub-prediction
    FAILED, honestly reported.
- **DH, re-derived by bb.** a₂ = κ, a₃ = −κ, a₄ = −1 give Λ_f(2) = 0.19691, Λ_f(3) = −0.31209 and Λ_f(4) = −1.44223. These match
  numerics.out, so the mixed signs are confirmed.
- **(T4) Sym^k E_t × Sym^k E_t is the Fejér family at 2t ✓.** The Satake products p^{i(2k−2a−2b)t} give multiplicity k + 1 − |m|.
- **The Weil I reading (§2) ✓ and useful.**
  - (N1): Landau's lemma bounds LOCAL poles by the GLOBAL pole, and the Lefschetz-pencil dictionary makes the fibre's zeros local
    eigenvalues. Over Spec ℤ, ζ's zeros are global and every local factor in class T has eigenvalues known in advance.
  - (N2): rationality with known poles.
  - Künneth ↔ ζ^k.
  - The CITED-READ locations are given.
- **Theorem B′ ✓.** It is closure rule (i) BDR-deletion applied to the class: the Beurling analogue exp(Σ Λ_𝒫/log n · P(t log n) n^{−s})
  has non-negative coefficients, and DMV has zeros at 1 − a/log t (CITED-RECORD). So no input shared with Beurling systems beats width
  ≍ 1/log t.
- **Calibration ✓.** DH and EP5 fail at the Euler-product step; W fails at a non-RH step. S4 is NOT MET (no target computed). The EP5
  versus ζ_{ℚ(√−5)} wording correction is disclosed.

### Required

- **G-1 (the test as registered is vacuous in the passing direction, which is exactly item 6′(a)).**
  - (L2) reads "w_k(γ)·log γ → ∞ as k → ∞ for **fixed γ**". Since w_k ≤ 1/2, for fixed γ the product is ≤ ½ log γ, so (L2) can never
    be passed. A SUCCESS (w_k → 1/2) would FAIL it.
  - PREREG §2(a)'s argument ("forces w_k(γ) → 1/2 … hence passes (L2)") is therefore false. Its closure condition would close a
    successful source, which is the G-C defect that KT-ORTH2 6′ was written to stop.
  - **The intended test is "w_∞(γ) := lim sup_k w_k(γ) satisfies w_∞(γ)·log γ unbounded as γ → ∞."** A success passes it, and the
    dlVP/Fejér controls fail it.
  - The verdict survives because P2 was registered in the right form. Theorem B bounds w_k(γ) ≤ κ/(C_H log(γ+2)) uniformly in k AND
    γ, which fails the corrected test.
  - The memo must state the defect and the corrected test in a PREREG_AMEND, disclosed as post-registration, and close T₀ on Theorem
    B's uniform bound, not on the literal (L2).
- **A-1 (Theorem A for class T \ T₀ is not proved).**
  - (T3), as registered, explicitly lets t be "specialised to a zero's ordinate after the inequality is derived".
  - Theorem A's proof labels exactly that case "a fitted choice, KT1". That contradicts the registered class.
  - As written, Theorem A closes (L1) only on T₀, where (T2) for all t forces P ≥ 0 with mean c_0 > 0, so the pole at 1 is σ_c at
    every t.
  - Either prove the T \ T₀ case or move "(L1) on T \ T₀" to OPEN.
    - A possible route: (T2) for all t forces the factor with the smallest real shift to have τ = 0 and a positive exponent, since an
      oscillating dominant term n^{−α}cos(τ t log n) goes negative. Its pole 1 − α_min then dominates every shifted zero β − α_i ≤ β −
      α_min. The G_k and twist terms need care.
  - The "class T closes for (L1)" line in §0, §7 and the early-stop sentence must match.
- **B-1 (scope of "the classical shape").**
  - "Every T₀ family yields a zero-free region of the classical shape 1 − κ/(C_H log)" holds for the Hadamard input (H0)/(H1).
  - The lead's amendment asked for Vinogradov–Korobov to be named if it enters, and it does. The SAME 3–4–1 positivity with VK growth
    bounds near σ = 1 gives the VK shape, which is better in t. So the penalty is input-dependent, and (N2)'s "the penalty C_H log t …
    is what caps w_k" overstates.
  - What IS input-independent is the k-cap. Pen ≥ c_j·E(γ) for any per-unit penalty E, so w ≤ (1 − √(c_0/c_j))²/E(γ), and κ ≤ (1 −
    1/√2)² comes from P ≥ 0 alone. The k → ∞ limit gains nothing whatever the growth input.
  - B′ (DMV) shows that any gain beyond 1/log t must use an input Beurling systems lack. VK's integer exponential sums are such an
    input, and they buy a better t-shape, not a k-gain.
  - State all of that.
- **S-1 (item 6″ scorecard).**
  - The scorecard row "6/6′/6″" reports only mtime. Per orth2/PREREG_LOG.md, the PREREG md5 was NOT sent to the lead before the run,
    so 6″'s md5-log requirement is NOT MET. Record that, with mtime as the only timing evidence.
  - Also record G-1 under 6′.

### Nits

- The (Derived sign lost) discharge calls the Beurling-shared positivity "(i) … in the Beurling sense". CORE's (i) is the
  weight-blindness of prime-indexed forms. The precise statement is B′ (closure rule (i) BDR), together with (ii) at the pole and
  archimedean factors, which is ✓ as written.
- The header says "KT-ORTH2 … DRAFT". It is in force (PLAN 8922611a).
- The S_ℝ line "singularities of G, all ≤ 1 − α_i − 2" is loose; G's real singularities are at (1 − a)/m.

## Required before the gate

1. **G-1:** a PREREG_AMEND with the corrected (L2), and T₀ closed on Theorem B's uniform bound.
2. **A-1:** prove Theorem A on T \ T₀, or move it to OPEN.
3. **B-1:** scope the "classical shape" to the Hadamard input, name VK, and state the input-independent k-cap.
4. **S-1:** the 6″ md5 log NOT MET, in the scorecard.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Repin (2026-11-05): MEMO 410c96f9 (kept copy 8125887c; one scorecard row changed) and the new PREREG_AMEND cbbe0c4c (written after the memo); PREREG 736283b0 unchanged

- **S-1 ✓.** The scorecard now records "6″ md5-before-run NOT MET; mtime evidence only".
- **G-1 is STILL OPEN.** PREREG_AMEND repeats "a construction meeting G-T's goal forces w_k(γ) → 1/2, so it passes (L2). As
  registered." That is the defect itself: for fixed γ, w_k·log γ ≤ ½ log γ, which never tends to ∞. The corrected test (w_∞(γ)·log γ
  unbounded in γ) and its disclosure are still required. The verdict survives on P2 / Theorem B's uniform bound.
- **B-1 is narrowed but STILL OPEN.** The AMEND says no Vinogradov–Korobov input enters class T's argument, and that is consistent
  with (Q2)'s definition of w_k through the Hadamard bounds, so Theorem B as stated is ✓. But MEMO §0/§2 (N2) still says "the only
  route from Re s > 1 into the strip is the Hadamard product", which is false: VK growth bounds with the same 3–4–1 positivity give
  a better t-shape. Correct that sentence, and state that the k-cap κ ≤ (1 − 1/√2)² does not depend on the growth input.
- **A-1 is STILL OPEN** (Theorem A on T \ T₀).
- **On "the lead's amendment arrived after the run although its mtime is 19:05:47".** This is noted. The amendment changed nothing
  this track registered: its items are already in PREREG §§2–3 (BDR P3/P6, named failing controls, a classical-shape statement).

AI review by bb, NOT an operator read-back.

## Delta 2 (2026-11-05): MEMO f63c874a (kept copies 8125887c, 410c96f9) and PREREG_AMEND2 66edfa06; PREREG 736283b0 and AMEND cbbe0c4c unchanged; PASS

- **G-1 ✓.**
  - AMEND2 discloses the defect, including AMEND's wrong "→ 1/2 passes (L2)" line.
  - It states the corrected (L2′), w_∞(γ)·log γ unbounded in γ, with (a) a success passes and (b) the controls fail. It marks (L2′) as
    post-registration.
  - It grounds T₀'s closure on P2 and Theorem B (uniform in k and γ), which were registered in the right form. That is the correct basis.
- **A-1 ✓.** Theorem A is relabelled "PROVED for T₀"; (T3)'s allowed specialisation is no longer called KT1; T \ T₀ (L1) is OPEN as O5,
  with the proof route recorded and marked not proved. §0, §7 and the early-stop line agree.
- **B-1 ✓.**
  - "The only route is Hadamard" is deleted.
  - Vinogradov–Korobov is named (CITED-RECORD wall2/F2 rung Z3).
  - The input-independent k-cap is PROVED: Pen ≥ c_j·E(γ) for any per-zero, per-unit-penalty input, and (1 − √(c_0/c_j))² ≤ (1 − 1/√2)²
    from P ≥ 0.
  - The scope note (density and large-value inputs fall outside Theorem B and under (Phase)/(Precision)) is right.
- **S-1 and the nits ✓.** The scorecard records the 6′(a) defect and 6″ NOT MET; the (i)/B′ wording is fixed; G's singularities are
  corrected.
- **Final: G-T = NO CONFIRMED.**
  - Early stop (a) for T₀: (L1) by Theorem A and the k → ∞ test by Theorem B's uniform bound plus B′.
  - OPEN: T \ T₀ for both tests (O1, O5), O2–O4.
  - The 6″ md5 log was NOT MET; mtime is the evidence (accepted).

AI review by bb, NOT an operator read-back.

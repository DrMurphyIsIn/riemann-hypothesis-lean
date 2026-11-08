# REVIEW_X2_D13: bb's closing delta on X2 (§12 as run, §13 with the β₀ = 7/4 certificates and AC1 in DH's frame, §14)

2026-10-31. **AI review by bb, NOT an operator read-back.** No Lean or lake was run, and no X2 script was run. I did a few Arb
arithmetic checks in the scratch directory and one read-only grep of Telperion's Mathlib (lean-env, v4.35.0). No X2 file was written.

**Object.**
- X2/memo.md **ff5f582bee4b4974e8a1a8cb1f08a42e** (1464 lines), the lead's corrected target. It is the same as 652bae17 (copy:
  memo_pre_reviewS10_652bae17.md) plus §14 and the :885 prose fix.
- **Diff against e5bd4670.** No copy of e5bd4670 is on disk. I compared the 395 lines (:777–1171) that I read verbatim from e5bd4670
  for REVIEW_X2_S10. **All are identical except :885** (the M_σ prose fix, my earlier N1). §13 (:1174–1404) and §14 (:1405–1464) are
  new.
  - Lines :1–776 were not byte-compared, for lack of a copy. Their line positions are unchanged.
- **Scripts.**
  - The **as-run** versions for §13.1 are the §13.6 hashes: m2z_R1cert.py 8a3fd6f3, m2z_fullclass.py d27388af and
    m2z_twisted_cert.py 04151a58. I read these at the time.
  - The **current** versions are 24791f7a, a9a1ce1e and 5c5221e0. I diffed them against what I read. The only changes are Plan A′
    plumbing: set_prec, the X2CLS order classes, the 384-bit retry, a glob loader with a **metadata assert** (L, N, Ω₀, β₀), and
    one-vertex-per-job mode. None of this touches the §13.1 path.

## Verdict: PASS, with R1 (small, fix it) and notes N1–N4

| # | Item | Verdict |
|---|---|---|
| 1 | §13.1 β₀ = 7/4 admissibility, against Liu Thm A's comparison and two-block step | **PASS (PROVED, re-derived)** |
| 2 | Full-class certificates and the brackets 3.1e-5 ≤ θ*(1.07) ≤ 3.6785e-5, 1.2e-5 ≤ θ*(1.0986) ≤ 1.4465e-5 | **PASS**, subject to R1 (a correction of at most 8e-17) and N1 (3.1e-5 is really 3.09999996e-5) |
| 3 | My REVIEW_X2_S10 run conditions | 1 ✓, 3 ✓, 4 ✓. 2 (256 bits) not literally met, but immaterial at Ω₀ = 100 (see §2) |
| 4 | The θ fraction bug | **PASS**: the final numbers come from the fixed run |
| 5 | §13.2 AC1 in DH's frame | **PASS as COMPUTED** (models, labelled). It also cross-checks against W1's certified DH witnesses (§4) |
| 6 | §13.4 Lean statement layer | 8 of 9 TRUE as stated. **legendre_fourier_bound needs a restatement** (N3) |

## 1. β₀ = 7/4 (PASS)

**Admissibility.**
- For n = 2 only, Q = P + (1/2π)∫σ₁|F|². With Plancherel, Q − R₁ = (1/2π)∫_{|t|>Ω₀}(σ₁ − β₀)|F|² ≥ 0 whenever
  β₀ ≤ inf_{|t|>Ω₀} σ₁ (σ₁ is even).
- Liu A.1 (read at source) gives A(t) ≥ log(t/2π) − 1/t for t ≥ 15/4. So σ₁ ≥ log(t/2π) − 1/t − √2 log 2, which is increasing.
- At 100 that is **1.7770350 > 1.75**. It is asserted in Arb (m2z_fullclass.py :130).
- This is exactly the slack I noted in REVIEW_X2_S10 §1 step (1).

**Two-block step.** Nothing in Liu's two-block argument needs β₀ to be small.
- R₁(β₀) − R₁(β₀′) = (β₀ − β₀′)·(1/2π)∫_{|t|>Ω₀}|F|² ⪰ 0. So R₁ is monotone in β₀, which explains ℓ rising from 31% to 85%.
- For y ⊥ V_N, the complement constant is a = β₀ − M_σν − 2π₀² = 1.75 (from the output).
- M_σ = |A(0)| + √2 log 2 + β₀ = **8.10244** multiplies only ν = 8e-62 and √ν, so b₀ = 2.3e-30 ✓.
- The rod-form ν is ‖(I − P_N)e_t‖² = 2LΣ_{j≥N}(2j+1)j_j(Lt)², with |j_j| ≤ x^j/(2j+1)!!. The ratio of successive terms is at most
  r = x²/((2N+1)(2N+3)), so the sum is ≤ T_N/(1 − r) ✓, at the maximiser t = Ω₀ ✓.
- N4 (prose): §13.1's "M_σ ≤ 8.10" understates the code's Arb value 8.1024416. Write ≤ 8.1025.

## 2. Certificates and run conditions

**The outputs match the memo.**
- m2z_fullclass_L0.535_beta7o4.txt 009381bc: even ≥ 1.163461e-7, odd ≥ 2.486270e-5.
- …L0.5493… 7ca912e0: even ≥ 4.357965e-8, odd ≥ 1.102199e-5.
- Both pass Telperion psd and the ball recheck, with e ≈ 1.5e-12.
- Twisted:
  - 6dc64c06 (1.07): v₁ ℓ ≥ 6.613664e-9, and ℓ(a − ρ) = 1.1574e-8 > 9.234e-10.
  - 8bf1319e (1.0986): v₁ ℓ ≥ 5.42384e-10, and 9.4917e-10 > 1.3837e-10.
  - I re-derived ρ and (b₀ + ρ)² from θ by hand ✓.

**R1 (small, real): the [0, a₀] padding constant is not updated for β₀.**
- m2z_R1cert.py `entry()` (:68 now; also in the as-run 8a3fd6f3) pads with a₀·**7.42**·c_jk.
- Its own docstring (:12–13) says (5.3721 + 0.9803 + β₀ + 1).
- 7.42 covers β₀ = 1/16 (|σ₁ − β₀| ≤ 6.415). At β₀ = 7/4, **|σ₁(0⁺) − β₀| = 8.1024416 > 7.42** (Arb).
- The per-entry ball shortfall is ≤ a₀(8.1024416 − 7.42)·2L(2·127+1)/π = **6.09e-19**.
- Through Weyl, the certified floors drop by ≤ n·6.09e-19:
  - **3.9e-17** for R₁|V_N (n = 64);
  - **7.8e-17** for the twisted vertices (n = 128).
- Every §13.1 statement survives with large slack: 9.49e-10 against 1.38e-10, and floors around 1e-8.
- But the printed 7-digit floors (for example "≥ 4.357965e-8") are formally over-stated in about the 10th digit.
- **Fix:** use the docstring's constant in `entry()` and recompute the four β₀ = 7/4 entry files (about 16 CPU-min). Or, cheaper,
  add n·a₀(|A(0)| + c₂ + β₀ − 7.42)·max c_jk/π to e in both assemblies and re-run them (about 15 min). The §10 β₀ = 1/16 runs are
  unaffected.

**N1.** The certified θ is p/q from round(θ·2⁴⁰)/2⁴⁰.
- At 2L = 1.07 the run certified **θ = 3.0999999581e-5 < 3.1e-5**.
- So "W_φ ⪰ 0 for |φ| ≤ 3.1e-5" over-states it by 4e-13. Write θ* ≥ 3.0999999e-5, or round θ up before forming the fraction.
- At 1.0986 the run used 1.2000000424e-5 ≥ 1.2e-5 ✓.

**Run conditions.**
1. **2L < log 3** is now asserted in all three scripts. The as-run fullclass and twisted versions already had it ✓.
2. **Precision.** The entries are at 128 bits (prec field in the entry JSONs), with max radius 2.4e-14. My condition was for Ω₀ = 200 at
   high orders. At Ω₀ = 100 the balls are informative and e ≪ the margins. So it was not literally met, and it is immaterial ✓.
3. **N2.** The pole terms use the Taylor π₀ (valid at ±i/2), and rod is used only for the real-t ν ✓.
4. **N3.** Rounding is inside e: 2^{−K} for round-to-nearest in fullclass, 2·2^{−K} for floor in twisted, both times n ✓.

## 3. The θ fraction bug (PASS)

- The fixed run (8bf1319e, 19:43) printed θ = 1.1500000255e-5 and 1.2000000424e-5.
- The BUG copy (46061d71) printed 3.59375e-7 and 3.0000001e-6, matching §13.1's description.
- The memo's table entries (ℓ ≥ 5.42e-10; 9.49e-10 > 1.38e-10) are the fixed run's ✓.
- The 1.07 twisted run (19:59) used the fixed code (θ = 3.0e-5 and 3.1e-5 printed) ✓.
- Current twisted code also records theta_exact = p/q per vertex, and asserts it on combine ✓.

## 4. AC1 in DH's frame (PASS as COMPUTED)

- Validation file 9491d2ca: at L = 0.535, DH's zero side gives λ_e = 0.233528, against the arch side's 0.2338 ✓.
- **Cross-check against certified data.** The model's DH-true minimum eigenvalues at L = 1.75 (dhgrid d9b0e26a) are
  λ_e = −2.3086e-23 and λ_o = −7.2624e-21.
  - Each is ≤ W1's ARB-certified Rayleigh quotients on V_192: −2.2132e-23 (cert2_DH_gate3…_even 7ad32e37) and −7.1718e-21 (…_odd
    8f5df805). The minimum eigenvalue must sit at or below any quotient, so this is consistent.
  - The match is within 4%. The model sees the same object W1 certified.
- The first-pair-only variant at y = 0.3085 gives λ_e = −2.2006e-23 at 1.75, which supports reading 2 ✓.
- Readings 3–5 (c₀/y fails, frame-margin delay, odd sector first in DH's frame) are model readings, labelled COMPUTED, with the "not
  established" list. Fine.

## 5. Notes

- **N3 (Lean, §13.4).**
  - **`Polynomial.legendre` does not exist** in Telperion's Mathlib. Only `Polynomial.shiftedLegendre : ℤ[X]` exists (Σ(−1)^k C(n,k)
    C(n+k,n) X^k, which is P_n(1 − 2x)). So `legendre_fourier_bound` does not elaborate.
  - Restate it with P_n(s) = ((shiftedLegendre n).map (Int.castRingHom ℝ)).eval ((1 − s)/2).
  - The other eight are **TRUE** as stated:
    - expI_sub_one_abs;
    - twoState_pos;
    - twoBlock_lower (b₀ ≥ 0 isn't even needed);
    - planewave_tail (the imaginary-argument Taylor remainder; vacuous for L < 0);
    - affine_psd_hull (holds without Hermitian A, B, C under ℂ's order);
    - local_eventually_const (take w = p^{k−e} + q/p^e, which is coprime to q; e = 0 is fine);
    - shift_zero_of_two_primes (unique factorization);
    - twist_rows_on_imag_axis.
  - Hygiene: `⬝ᵥ` needs `open Matrix`; `∑ k in` is the deprecated syntax (use `∑ k ∈`); prefer `‖·‖` to `Complex.abs`.
- **Record the as-run hashes.** The §13.1 outputs came from 8a3fd6f3, d27388af and 04151a58. The scripts have since moved to
  24791f7a, a9a1ce1e and 5c5221e0, so keep as-run copies next to the outputs, as X1 does.
- §14.2 (Plan A′) was dropped by the lead and is not reviewed.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

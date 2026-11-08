# REVIEW_RK5_W_MEMO: bb's audit of rk5/W/MEMO.md (rev 1 70373c15; rev 0 50463044) — the standing-condition audit

2026-11-08. **AI review by bb, NOT an operator read-back.** Binding: PLAN ff1616ad (KT-RK5 in force), PREREG 1e2e96ea and AMEND
27134d54 (both unedited), and REVIEW_RK5_W_PREREG ad89fc4a (GO, with the standing condition).

**Method, and its limits (disclosed).**
- bb's audit panel ([workflow run]) failed entirely: the Fable subagents hit the weekly limit. **This audit is bb's own, done in the
  main session.** It is one auditor, with no adversarial second reader.
- An independent Fable panel re-audit is possible after 2026-11-11 15:00 ET, if the user wants one before any external use.
- **What bb did:**
  - read §0–§4.9 line by line and checked every step of the Arm-1 lemmas;
  - re-ran a COPY of w_barrier.py (e4821484, with W's w_lib and the record's m0_lib/m0_run) in bb's scratch directory;
  - computed E_prof independently with its own code;
  - diffed the barrier results across all revisions;
  - read every control output;
  - checked the timeline against bb's GO.

## Verdict: the standing condition is MET. Arm 1 is a BARRIER (calibration at the two grid heights; trimmed class), as labelled. Arm 2 is OPEN. No STOP

**The BARRIER as it counts:** "BARRIER for 𝒟 ∪ cone ∪ S_L(κ) [S_L off the cone only for L ≤ 29.17] — **Turán excluded (trimmed
class)**".
- It holds at T ∈ {10¹⁰⁰, 10¹⁰⁰⁰}, at every 0e depth (ε₁, 2ε₁, 4ε₁), for each member: c = 0 (Gaussian; the core is the single target
  site) and c = λ (erf-box core).
- Every ε₁ result is "admissible against the stated theorems".
- **It is calibration at the two grid heights** (T-uniformity was withdrawn) and **method scope only**:
  - it covers only L ≤ L₁, about 15–60% of RK-4's firing range;
  - it makes no claim on RK-4's full-𝒟 ∀P or V4;
  - it is not an exclusion, and it has no bearing on RH.

What it adds beyond the PROVED NG1 is explicit R′ and tails, admissibility at the actual depth, and the boundary, taper and every
centre.

### The lemma audit (the standing condition)
- **W-1, the pair kernel: PASS.** H = ∫C e^{−iτy} gives c_η = 2∫C cosh(ηy)cos(uy), and the odd-φ form follows.
- **W-2, the Poisson split: PASS.**
  - bb re-derived f̂(ω) = ∫C(y)[e^{−ivy}Ĝ_y(ω − y) + e^{ivy}Ĝ_y(ω + y)]dy. Evenness of C and G_y gives |f̂| ≤ 2‖φ‖²∫|Ĝ_y(ω − y)|.
  - Poisson summation applies because f decays like η̃².
  - E_prof includes m = 0, and is uniform in v, φ, ε, j and the conjugate lattice, and increasing in L.
  - R: the mean-value bound ∫₀^{2L}y sinh(y/2) dy = 4L cosh L − 4 sinh L gives the stated ρ_err, covering both the rounding and the
    |k| > K sites.
- **W-3, the contour shift: PASS** for both members. The Gaussian bound is exact. For the erf-box, |Ψ(x − iτ)| ≤ e^{τ²/λ²}Ψ(x) by the
  triangle inequality under the integral. cosh(Au) − 1 ≤ u²(cosh A − 1) on [0, 1] gives W₂ = λ√(π/2) and 2λ/erf(1). The m ≠ 0 bound
  is ≤ 1e−478 / 1e−64070.
- **W-R, the reduction: PASS.** The lattices are the patch and its conjugate, and each j-term sees each at a real offset. Dropping
  Σc₀ ≥ 0 is conservative, and Σa_j = P(0) together with the 2 lattices gives 2P(0)(E_prof + ρ_err).
- **W-J, the common j ≥ 1 margin: PASS.**
  - Plancherel gives M_a/a ≥ 2‖φ‖².
  - 1/da + da/e decreases on [¼, 1] (its minimum point is √e > 1), so the minimum is 2(1 + 1/e) = 2.7358.
- **W-D (𝒟): PASS,** as CITED-RECORD (race_K's two-bump formulas, reviewed in RK-4). Only nonnegative terms are dropped.
- **W-P0, the cone pole constant: PASS** step by step.
  - POLE₀ = 2φ̂(i/2)φ̂(−i/2) = 4∫₀^{2L}C cosh(t/2).
  - ‖φ‖_∞ ≤ Var/2, so Lip(C) ≤ Var²/2 ≤ 8‖φ‖² on the cone.
  - C(log n) ≤ 0 at both gap ends for n ≥ 2, with gap integrals ≤ g²/4.
  - bb recomputed c_pole = 4[0.70711 + 8(0.2107074 + 3.54e-4)] = 9.5824. bb's earlier panel figure, 9.5767, omitted part of the tail,
    so the memo's 9.5824 is the valid upper bound.
- **W-N, the cone margin: PASS.** It uses W-P0 and Xi0_up > 0 (CERTIFIED minimum 0.6258). Recomputed: κ_N(dlVP) = 13.679 −
  3(9.5824 + Ω(0) − 2Xi0_up(1.5)) = 4.794, consistent.
- **W-S, the S_L tail: PASS.**
  - On-line zeros: |φ̂|² ≤ M_a/(a² + γ²) = (M_a/a)Re 1/(½ + a − ρ). Adding the off-line terms (positive real parts) gives
    Re ξ′/ξ(½ + a) ≤ Xi0_up.
  - Off-line zeros: |φ̂(u ∓ iη)| ≤ Var(φe^{±η·})/|u| ≤ e^{ηL}(4 + √(L/2))‖φ‖/|u|, with the quartet factor 4.
  - The σ-split at σ₁ = 0.60 and summation by parts give 2∫N(σ, t)t⁻³ dt, with N(σ, H₀) = 0 by Platt–Trudgian.
  - N ≤ min(N⁺, KLN_i), as registered in AMEND WR-1 with no substitution.
  - Recomputed: Tail₀ = 4(4 + √14.585)² × 4.7166e-4 = 0.1153, so κ_S(dlVP) = 13.33.
- **The HSW junction (§4.8): PASS.**
  - Because E ≥ ½, b = min(max(½, 1 − E − e₀), E − e₀) satisfies 1 − E − e₀ ≤ b ≤ E − e₀. So the excess stays in [−E(γ_J), E(γ_J)].
  - The patch window adds at most ±1 at each end, against E(T) − E(γ_J) ≈ 21.5.
  - The Xibar consistency check is CERTIFIED, with margins 1.34–4.08.
- **§4.9, the deciding inequality: PASS.** bb's arithmetic gives 4.794 − 16 × 0.10575 = 3.10 and 4.794 − 16 × 0.05585 = 3.90, as
  printed. All 144 cells hold.

### The numbers reproduce
- **The barrier re-run.** A copy of w_barrier.py, re-run by bb, gives barrier.out byte-identical (e5c73c3c), and barrier.json equal
  in all 458 values. No bytecode was written into rk4/M.
- **E_prof, independently.** bb's own computation (mpmath, the τ-optimised contour bound, m = 0) gives 0.05560 at 1e100, c = 0. W's
  CERTIFIED cell-cover upper bound is 0.05585, which lies above it, as it should; the ESTIMATE is 1/18 = 0.0556.
- **The controls** (out/ctrl.out df5ea6a6, out/sums.out 93c02607, out/quad.out):
  - (i) the target fires alone at all 24 (T, ε, P) cells, and F_N = F_𝒟 to 10 digits;
  - (i′) (R2) fires alone at all 6 (T, ε), so it is not vacuous;
  - (ii) 6/6; (iii) passes;
  - WR-2(b): all 288 within the bound, max 0.9666. bb accepts the structural explanation in §1.7(3); the slack survives a doubled
    E_prof;
  - Xibar PASS; quadrature FAILS 0.

### Rulings on the disclosed deviations
1. **The 1e100 named-Beurling DMV check was NOT PERFORMED** (the registered λ_R range [4Δ, ⅙] is empty, since 4Δ = 0.22): a
   registration defect.
   - The check is a shape-only calibration control. AMEND makes only a 1e1000 shape FAIL a HOLD, so this neither holds nor voids the
     1e100 result. It is recorded as "not performed".
   - (c) "forced clustering at Beurling/DMV level" rests on the 1e1000 shape check alone (PASS, min ratio 1.34).
2. **The direct cone certificate replacing AMEND's inexact reduction: ACCEPTED.** It evaluates the registered cone law (E₄) at the
   registered detector, with U bounded above via tb_Ma. That is stronger than the reduction and independent of it.
3. **The ρ factor 2P(0)(E + ρ) instead of 2P(0)E + ρ: ACCEPTED.** It is stronger, and all 144 cells hold before and after (max Δslack
   2.76e-5).
4. **The code fixes: ACCEPTED, none is a forking path for Arm 1.**
   - w_lib's float floor was stopped by the exact asserts before any output.
   - w_quad's first FAIL was a sign error in the TEST, not the library. The quadrature rule worked as designed.
   - w_tables v3a → v3b refines a rigorous cell cover (a geometric grid). A finer cover cannot make a false inequality pass.
   - w_barrier rev 1 → rev 2 changed only the (R2) bookkeeping (a split of one sup). **bb verified that the window-family results are
     identical in rev 1, rev 2 and rev 3 (0 differing values).**
   - The w_ctrl repr crash was cosmetic.
   - Two first versions were overwritten without copies (w_lib, w_quad). They are disclosed, and neither produced a deciding output.
     Keep copies.
5. **Arm 2 OPEN: correct.** The registered ν box is uncapped, and the bound fails beyond about 2.4·10⁴.
   - The partial (R2) certificate for ν ≤ 2·10⁴ is NOT audited by bb (Regimes A/B), and its rev-2 evaluation followed a rev-1 FAIL.
   - Record it as **calibration only**. It carries no claim.

### For the gate (KT-RK5)
- The gate default stands: **NO** (no exclusion of any kind).
- W gives the first band-restricted ∃∀ barrier in the RK frame, for a trimmed class, at two calibration heights. D2 is FAIL on the
  sources read. U′ was not run.
- Nothing here is progress on RH. CORE/KT text and any external use are the user's word.

AI review by bb, NOT an operator read-back. My PASS is technical, not an authorisation.

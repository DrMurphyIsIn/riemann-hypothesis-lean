# RK-4 Phase II, track V1 (rk4-M0 continues): the cluster law for the multi-height cone detector — MEMO (short)

Agent M0/V1, 2026-11-07. Same-session AI work, NOT reviewed by bb, NOT an operator read-back. **conjecture1_proved = False. Nothing
here is progress on RH, and nothing here excludes any zero.**
Binding: V1/PREREG.md dd1bd652 (unedited); PLAN_II v1.1 e1bdfd13 §1 V1, §3 (0b, 5c, 6b, 6c); bb REVIEW_RK4_V1_PREREG V-1..V-5;
V1/STOP_NOTE.md d00227ca (SKETCH; this memo is built from it).
Code: m0_lib da786b9f (cosh I_s) and v1_float e2ba4725, both covered by the tests:
- test_m0_lib_quadrature.py 025703a1 → FAILS 0;
- test_v1_closed_forms.py 0eec94af → FAILS 0. It covers v1_opt2's re-typed φ̂², v1_kD's large-L closed form for L_hi, and v1_float.K
  against the Arb race_K (rel ≤ 2e−8).
Every V1 number below comes from runs made after the fix (V1/out/, 12:02–12:15; MANIFEST.txt). The pre-fix outputs (sinh I_s, VOID)
are in V1/out_void_sinh/ (32 files, listed in MOVED_LIST.txt).

## 0. One screen

1. **Scope (V-1).** Every statement is about the detector class 𝒟:
   - two-bump windows;
   - P ∈ {dlVP, EFS_4, EFS_8, Fejér K_4};
   - δ ∈ [0.2, log 2], a ∈ [0.75, 1.5], all centres v and all L.

   The phrase "𝒟 excludes nothing" is meant for this class only. No claim is made about the window frame as a whole.
2. **The clustering law (V1(c)) is CONDITIONAL on (Iso_k)** (V-2; SKETCH). (Iso_k) says every zero other than the target quartet
   and k companion quartets near γ₀ and 2γ₀ is on the line or inside the far-field budget, with the companions in |u| ≤ 4/δ.
   - Under it, Dirichlet's simultaneous approximation (Q = 4) gives this: some d ∈ 𝒟 fires unless
     k ≥ k_D(ε) = ⌈log(L_hi(ε)/L_lo)/log 4⌉.
   - k_D is unbounded as T → ∞ at the admissible boundary, so the pre-registered STOP was taken (STOP_NOTE).
3. **Key line (V-3; COMPUTED, out/kD.out).** k_D never exceeds the proved local count n(r, 1 + iγ₀) ≤ r(2 log T − 1) + 4
   (Bellotti 2405.12545 Lemma 2.1, read at source), with r = ε + 1/L_lo.
   - k_D ≤ 6 against n = 12 … 3300, i.e. k_D/n ≤ 0.17, on T = 3·10¹² … 10^{10⁴} and ε ∈ {1, 2, 4}·ε_adm(T).
   - **So the law never asks for more companions than ζ can have, and no unconditional consequence follows.**
4. **6c: classically dominated, NOT a candidate** (SKETCH; the Littlewood step is FROM MEMORY; §2).
   - Under the law's own (global) hypothesis (Iso_k), Littlewood's explicit-formula route with the k quartets excised gives
     ζ̃′/ζ̃ ≪ (k + 1) log log t, and then 1 − β₀ ≫ 1/((k + 1) log log γ₀).
   - That beats the window's 4^{−k}/L_lo.
   - bb V-5's stronger form ("using less than H_mid, local discs only") has a gap: the local three-circles route gives only
     (log t)^{o(1)} at σ = 1.
5. **Barrier (V1(a)): COMPUTED (float), NOT CERTIFIED; the full-class search FAILED, so it is OPEN (W-1).** Details in §3.
6. **Other items:**
   - V1(d) argmin pole-law member: Q6 HIT (gap 1/32).
   - V1(b) density for S_far: Q5 PARTIAL MISS. Every density source read is beaten by the local count.
   - 5c DH: Q7 HIT. DH has no cancelling clusters, and the law fails for DH at the Euler-product input anyway (Λ_DH(3) < 0).
7. **Cost:** ≈ 4.0 CPU-h of the 4 + 0.5 allowed, including ≈ 2.2 h of VOID pre-fix runs. No process is running.

## 1. The clustering law (V1(c)), CONDITIONAL on (Iso_k), SKETCH

- **Functional.** F_Z(d) = cert(d) − U_on(d) − Σ_{ρ∈Z} c_ρ(d), with c_ρ = −2a_j Re[φ̂(u_ρ − v − iη_ρ)²] and
  φ̂(w) = 2[cos wL − cos w(L − δ)]/(iw).
  - With φ̂(w)² = −16 sin²(wM)sin²(wδ/2)/w² and M = (2L − δ)/2, a companion contributes
    c ≈ 16a·Re g − 8a e^{2η′M}|g|cos(2uM + ψ), with g := sin²(wδ/2)/w² = |g|e^{iψ}.
  - For |u| ≤ 4/δ, |ψ| is small (coherent zone).
- **Dirichlet step.** For k companions in the coherent zone there is an integer m ≤ 4^k with ‖m·uᵢM₁/π‖ ≤ ¼ for all i.
  - At M = mM₁ every companion term is then ≤ O(1) (it helps or is harmless), and the target term is undiminished.
  - So d fires whenever [L₁, 4^kL₁] fits inside the target-only window (L_lo, L_hi).
- **The middle field (4/δ < |u| ≤ U_far)** has uncontrolled phases ψ. That is why the law needs (Iso_k).
  - Unconditionally (near-supremal ρ₀, far field from the W1C §4.1 count beyond U ≈ 23(ℓ + 3)), the law forces only k ≥ 1.
  - That much is classically implied (Ruling 1 with local isolation).
- **k_D table** (out/kD.out; max over the four P; L_hi beyond L = 300 from the closed form checked in test_v1_closed_forms.py):

| T | ε | k_D | n(r) ≤ |
|---|---|---|---|
| 3·10¹² | 0.00626 / 0.0125 / 0.025 | 2 / 1 / 1 | 11.7 / 11.3 / 11.8 |
| 10²⁰ | 0.00391 / 0.0078 / 0.0156 | 2 / 2 / 1 | 16.0 – 16.3 |
| 10¹⁰⁰ | 7.8e−4 / 1.6e−3 / 3.1e−3 | 3 / 3 / 2 | 54.4 – 54.7 |
| 10¹⁰⁰⁰ | 7.8e−5 / 1.6e−4 / 3.1e−4 | 5 / 4 / 4 | 397 – 407 |
| 10^{10⁴} | 1.06e−5 / 2.1e−5 / 4.2e−5 | 6 / 6 / 5 | 3258 – 3288 |

## 2. 6c analysis (SKETCH; FROM MEMORY on Titchmarsh §14)

- **Excise** the k companion quartets: ζ̃ = ζ/∏_q(s − ρ_q).
- **Bound ζ̃′/ζ̃.** In Littlewood's smoothed explicit formula at x ≍ (log t)^C:
  - each excised zero leaves (x^{ρ_q−s} − 1)/(ρ_q − s), whose modulus is ≤ log x;
  - the non-excised zeros are on the line by (Iso_k), and give x^{½−σ}log t;
  - so |ζ̃′/ζ̃(1 + δ′ + it)| ≤ (k + 1) log x + O(1) near γ₀ and 2γ₀.
- **3-4-1.** The excised zeros enter as −Re 1/(s − ρ_q) ≤ 0, which helps. So 1 − β₀ ≫ 1/((k + 1) log log γ₀).
- **Comparison.** The window law, under the same hypothesis, excludes only ε < c·4^{−k}/L_lo. Classical dominates for every k.
  **Not a candidate.**
- **bb V-5 points:**
  - (2) holds (the constants cancel, and M is additive in k). (3) holds. (4) holds given the log log bound.
  - (1) has a GAP. The purely local route does not give log log t (STOP_NOTE §3a).
  - So classical dominance is established under (Iso_k), not under the weaker purely local hypothesis.

## 3. The barrier (V1(a), ∃∀): COMPUTED (float), NOT CERTIFIED

- **Sub-class (dlVP, δ = log 2, a = 1.5), T = 3·10¹², fixed code** (out/screen_*.out, out/opt_*.log). Each line gives sup over
  (v, L) of F_Z:

| ε | one companion (u, h = η − η₁) | two companions |
|---|---|---|
| 0.0139 | (0.14, 0.03): −522 | — |
| 0.012 | (0.195, 0.128): −831 | — |
| 0.009 | (0.147, 0.091): −652 | — |
| 0.0065 | best +1950 (fails) | (0.099, 0.048), (0.221, 0.072): −462 |

- **Full 𝒟 (max over the four P, δ = log 2, a = 1.5): FAILED SEARCH, OPEN (W-1).**
  - No barrier found with k ≤ 2: best +8.8e4 at ε = 0.012, +1.7e16 at 0.0065. EFS₈ fires at L ≈ 26–48.
  - The k = 3 runs were stopped at the budget (partial logs kept).
  - It is not established either that a barrier exists or that none exists.
- **Not certified.** An Arb cover of continuous (L, v, δ, a) needs ~10⁷ ball evaluations per (P, δ, a) cell, which is beyond the
  budget.
- **The per-detector instance** is certified in Arb in M/MEMO.md rev 4 (Prop M-C, out/mc.out):
  - η = 0.49, F = +2374.606 (the target alone fires);
  - adding one companion at u = 0.1695 gives F = −30937.140.
- **FC-Dirichlet consistent:** no found barrier uses fewer companions than k_D.

## 4. PREREG scoring (dd1bd652)

| id | outcome |
|---|---|
| Q1 k = 1 barrier over the whole 3·10¹² window | **MISS** (sub-class: k = 2 needed at 0.0065; full 𝒟: none found) |
| Q2 minimal k ∈ [2, 6] at 10¹⁰⁰, 10¹⁰⁰⁰ | **NOT RUN** (budget) |
| Q3 best companion at u·L_mid ∈ [1.2, 2], η₁ = η | **MISS** on η₁ = η (best has h = 0.03–0.13). u·L_mid ≈ 1.4–2.0 is in range |
| Q4 Dirichlet bound vs barrier k | **consistent** (FC-Dirichlet) |
| Q5 U_dens ≥ 10⁵ for every source | **PARTIAL MISS** (KLN at σ₀ = 0.99: 4.1e3) |
| Q6 argmin member gap ≤ 1/16 at 10¹⁰⁰ | **HIT** (1/32; EFS₈ at 10⁵⁰) |
| Q7 DH pairs | **HIT** (8 within height 1, one with \|Δσ\| ≤ 0.02; median gap 13.8) |

## 5. KT-RK4 (with 0b, 5c, 6b, 6c)

- **0b.** The companion class is stated (§0, (Iso_k)). Admissibility uses only proved constraints: quartets, the MTY/Bellotti regions,
  the W1C count, and Bellotti's local count n(r).
- **5c.** For DH, the pole law fails at n = 3 (Λ_DH(3) = −0.31209, Phase I FC-DH). DMV: no zero-free region beyond the classical one
  is implied, so no DMV clause is needed (P-2).
- **6b.** Density was compared at source (KLN Table 1, Bellotti 2311.05136 Thm 1.2, Bellotti 2405.12545 Thm 1.1). All are beaten
  by the trivial local count for the far field.
- **6c.** The law is classically dominated under its own hypothesis (§2).
- **Gate for V1: NO.** No candidate, and nothing excluded.

## 6. OPEN

1. The ∃∀ barrier against all of 𝒟 (k ≥ 3), and its Arb certification.
2. A citable, at-source Littlewood statement with k excised zeros (Titchmarsh §14). §2 is FROM MEMORY.
3. Whether classical dominance holds under a purely local hypothesis (bb V-5 (1)). My answer: not by the three-circles route.

# V1 STOP_NOTE (rk4-M0/V1, 2026-11-07): the clustering law's STOP, re-run after the I_s fix — SKETCH

Not a write-up of a result. This note claims nothing. conjecture1_proved = False. It replaces my earlier STOP message, whose
barrier numbers were VOID (they used the sinh I_s).
Binding: V1/PREREG.md dd1bd652 (§4 STOP rule); bb REVIEW_RK4_V1_PREREG V-1..V-5; the lead's local-count instruction.
Library: m0_lib da786b9f (cosh I_s, pole0_cosh); v1_float e2ba4725; test_m0_lib_quadrature 025703a1 → FAILS 0.
Outputs: V1/out/MANIFEST.txt. The VOID outputs are kept in V1/out_void_sinh/ (the lead's naming).
Pre-edit copy of this note: STOP_NOTE_56d4bdae.md. Everything in §3 is SKETCH.

## 1. What triggered the STOP

**(V-2) The clustering law, CONDITIONAL on (Iso_k).** Hypothesis (Iso_k): every zero other than the target quartet and k companion
quartets near γ₀ and 2γ₀ is on the line or within the far-field budget. The k companions must also lie in the coherent zone |u| ≤ 4/δ,
i.e. there are no middle-field companions.
- Under (Iso_k), Dirichlet's simultaneous approximation (Q = 4) aligns all k companion phases at some L ∈ [L₁, 4^k L₁].
- So some d ∈ 𝒟 fires unless k ≥ k_D(ε) := ⌈log(L_hi(ε)/L_lo)/log 4⌉, where (L_lo, L_hi) is the target-only detection window.
- k_D(ε) → ∞ as T → ∞ at the admissible boundary. That is what triggered PREREG §4.
- **(V-1) Scope.** Both this law and the barrier below are statements about the class 𝒟: two-bump windows, the four P, δ ∈ [0.2, log 2],
  a ∈ [0.75, 1.5], all v and L. They are not claims about "the window frame".

## 2. The key line (the lead; V-3): k_D never exceeds what ζ can have locally

COMPUTED with the fixed I (out/kD.out). The local count is n(r, 1 + iγ₀) ≤ r(2 log T − 1) + 4 (Bellotti 2405.12545 Lemma 2.1,
:253–261, read at source), with r = ε + 1/L_lo. ε_adm = max(MTY 1/(5.558691 log T), Bellotti-VK).

| T | ε (= ε_adm, 2ε_adm, 4ε_adm) | k_D (max over P) | n(r) ≤ | k_D/n |
|---|---|---|---|---|
| 3·10¹² | 0.00626, 0.0125, 0.025 | 2, 1, 1 | 11.7, 11.3, 11.8 | ≤ 0.17 |
| 10²⁰ | 0.00391, 0.0078, 0.0156 | 2, 2, 1 | 16.0–16.3 | ≤ 0.13 |
| 10¹⁰⁰ | 7.8e−4, 1.6e−3, 3.1e−3 | 3, 3, 2 | 54.4–54.7 | ≤ 0.055 |
| 10¹⁰⁰⁰ | 7.8e−5, 1.6e−4, 3.1e−4 | 5, 4, 4 | 397–407 | ≤ 0.013 |
| 10^{10⁴} | 1.06e−5, 2.1e−5, 4.2e−5 | 6, 6, 5 | 3258–3288 | ≤ 0.002 |

**The clustering law never needs more companions than ζ can have in the window.** k_D grows like log(log T/log log T)/log 4, while n
grows like 2 log T·r. So no unconditional zero-free consequence follows from it (V-3's prediction holds).

## 3. 6c (V-5): the law is classically dominated (PROVED-sketch; the Littlewood step FROM MEMORY)

- **Excise** the k companion quartets: ζ̃ := ζ/∏_q(s − ρ_q).
- **Bound ζ̃′/ζ̃.** In Littlewood's explicit-formula route, with x ≍ (log t)^C:
  ζ′/ζ(s) = −Σ_{n≤x}Λ(n)n^{−s}(…) − Σ_ρ x^{ρ−s}/(ρ − s)(…) + small.
  - Each excised zero leaves (x^{ρ_q−s} − 1)/(ρ_q − s) = ∫_0^{log x}e^{(ρ_q−s)τ}dτ in ζ̃′/ζ̃. Its modulus is ≤ log x, since
    Re(ρ_q − s) < 0.
  - The non-excised zeros are on the line, under (Iso_k), and give the usual x^{½−σ}log t.
  - So |ζ̃′/ζ̃(1 + δ′ + it)| ≤ (k + 1) log x + O(1) ≪ (k + 1) log log t near γ₀ and 2γ₀. This is linear in k, as in bb V-4/V-5.
- **3-4-1.** At σ > 1 the excised zeros enter −Re ζ′/ζ as −Σ Re 1/(s − ρ_q) ≤ 0, which helps. So 1 − β₀ ≫ 1/((k + 1) log log γ₀).
- **Comparison.** The window law (exponential in k: ε < c·4^{−k}/L_lo) is dominated by the classical consequence of the same
  hypothesis (ε < c′/((k + 1) log log γ₀)). **Not a candidate (6c).**
  - Littlewood's smoothed explicit formula (Titchmarsh §14) was not read at source this session. That step is FROM MEMORY, as in bb
    Ruling 1.
- **Unconditional remnant.** Without (Iso_k): take ρ₀ near-supremal above T₀. The far field beyond U ≈ 23(ℓ + 3) is then controlled
  by the W1C §4.1 count. The law then forces only k ≥ 1 companion (one middle-field companion can cancel), and that is also
  classically implied (Ruling 1 with local isolation). No candidate.

## 3a. bb's V-5 points (1)–(4): confirmed under the law's own hypothesis; one gap in the "less than H_mid" claim

- **(3) ✓.** At σ > 1 the excised zeros enter −Re ζ′/ζ as −Σ Re 1/(s − ρ_q) ≤ 0.
- **(4) ✓, given a log log bound.** Classical dominates the window's 4^{−k} once ζ̃′/ζ̃(1 + δ′ + it) ≪ poly(k)·log log t near γ₀ and 2γ₀.
- **(2) ✓ as arithmetic.** Working with log ζ̃(s) − log ζ̃(s₀), the |ρ_q| constants cancel, and Borel–Carathéodory's M is
  C log t + O(k(log 1/r + log 1/δ)).
- **(1) GAP: locality does not give the log log bound.**
  - The purely local route (Borel–Carathéodory plus three circles on discs of radius < 3/2, with only the off-line zeros within O(1)
    excised) gives Littlewood's (log t)^{2−2σ+ε}-type bound (FROM MEMORY, Titchmarsh §14.2). At σ = 1 that is (log t)^{o(1)}, not
    log log t.
  - With only that, the classical width is ≫ (log T)^{−o(1)}/poly(k). For FIXED k and T → ∞, that is smaller than the window's
    c·4^{−k}/log log T. So the local classical route alone does NOT dominate.
  - The log log t bound comes from Littlewood's smoothed explicit-formula route (§3 above). That route uses every non-excised zero:
    each must be on the line, or contribute only through a far-field budget.
- **So:** under the clustering law's OWN hypothesis (Iso_k), which is global (bb V-2), the classical consequence 1 − β₀ ≫
  1/((k + 1) log log γ₀) holds and dominates. 6c resolves to "not a candidate".
  - bb's stronger form (classical dominance using LESS than H_mid, local information only) is not established. The local route gives
    only (log t)^{o(1)}.
  - This does not change the 6c verdict, because 6c compares under the same hypothesis.
- **Label.** SKETCH. The two Littlewood bounds (the log log t explicit-formula route; the (log t)^{2−2σ+ε} three-circles route) are
  FROM MEMORY; Titchmarsh §14 was not read at source.

## 4. Barrier (∃∀), re-run with the fixed I. COMPUTED (float), NOT Arb-certified

- **Sub-class dlVP, δ = log 2, a = 1.5, T = 3·10¹²:**
  - ε = 0.0139: one companion (u = 0.14, h = 0.03) gives sup F = −522.
  - ε = 0.012: one companion (0.195, 0.128) gives −831.
  - ε = 0.009: one companion (0.147, 0.091) gives −652.
  - ε = 0.0065: one companion fails (best +1950); two give −462.
- **Against the max over the four P** (the full 𝒟 at δ = log 2, a = 1.5): no barrier found with k ≤ 2 (best +8.8e4 at ε = 0.012).
  The k = 3 runs were stopped at the budget. EFS₈ fires at L ≈ 26–48.
- Q1 MISS. Q3 MISS (the best companion has lower displacement, h ≈ 0.03–0.13). Q2 not run (budget).
- **FC-Dirichlet** is consistent: no found barrier uses fewer companions than k_D (k_D = 1 at ε ≥ 0.0125 and 2 at 0.0063 for 3·10¹²).
- Arb certification over continuous (L, v, δ, a) needs ~10⁷ ball evaluations per (P, δ, a) cell. That is beyond the budget, so the
  barrier stays COMPUTED.

## 5. Other registered items (re-run)

| item | outcome |
|---|---|
| Q6 argmin member | **HIT**: ceil − cert = 1/32 at 10¹⁰⁰ (dlVP, Fejér K_4, EFS_4) and at 10⁵⁰ (EFS_8) |
| Q5 density | **PARTIAL MISS**: Bellotti ≥ 1.8e6, but KLN at σ₀ = 0.99 needs only 4.1e3 (< 1e5, > 1e3). All density sources are beaten by the local count |
| Q7 DH | **HIT**: 8 pairs within height 1, one with \|Δσ\| ≤ 0.02. Median gap 13.8, so DH has no cancelling clusters |

## 6. Cost and state

About 4.0 CPU-h used, including ≈ 2.2 h of VOID pre-fix runs. The budget is reached. No process is running. Waiting for the lead and
bb before any memo.

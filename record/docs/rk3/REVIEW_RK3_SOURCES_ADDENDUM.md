# REVIEW_RK3_SOURCES_ADDENDUM: bb's at-source checks of RK-3 citations, closing the "not re-read by bb" gaps

2026-11-06, after the round's gate closed (GATE_RK3 rev 3 e530b3ab: its two nits were applied as worded, plus the status line).
**AI review by bb, NOT an operator read-back.** No verdict changes. This file only upgrades CITED-READ claims that bb had
accepted on the agents' word. conjecture1_proved = False.

## Read at source this session

| Track | Source (how read) | Claim checked | Result |
|---|---|---|---|
| F | Bombieri, Sém. Bourbaki 430, page images ff1/E/out/sources/bomb-2/4/7.png (the .txt drops formulas) | p. 234: (1) v_r = q^r − Σω_i^r + 1, (2) ω_iω_{2g−i} = q, (3) \|ω_i\| = q^{1/2}, (4) \|v_r − (q^r + 1)\| ≤ 2g q^{r/2}, "(3) lies deeper". p. 236, Thm 1: q = p^α with α even and q > (g+1)⁴ ⇒ v₁ < q + (2g+1)q^{1/2} + 1. p. 239: the ω = (q, 1) example ("v_r is always 0 but (3) is false"); "by a well-known approximation argument, it is sufficient to prove v₁ = q + O(q^{1/2})"; the cover C′ → C → ℙ¹ | ✓ verbatim |
| F | Bombieri, Clay description, wall1/A/refs/bombieri_clay.txt | :346–362 (FE, poles, numerator of degree 2g, \|t\| = q^{−1/2}); :363 "easy to verify if g = 0, because the numerator is 1"; Weil's criterion and the index theorem | ✓. **Anchor nit:** "Weil also proved that the Riemann hypothesis is equivalent to the negativity…" is at :444–446. The cited :450–457 holds only the index-theorem part |
| H0 | TTY 2501.16779 (lv1/L0/papers .txt) | Thm 47 (Ingham), :1575–1576: A(σ) ≤ 3/(2−σ); Table 2, :1940ff | ✓ |
| H0 | Guth–Maynard 2405.20552 (.txt) | Thm 1.2, :87–92: N(σ, T) ≤ T^{15(1−σ)/(3+5σ)+o(1)}; with Ingham, 30/13 | ✓ |
| H0 | Bellotti 2306.10680 (alphaXiv) | Thm 1.5: S(N, t) ≤ 8.7979 N^{1−1/(132.94357λ²)} for N ≤ t, λ = log t/log N. S has R ≤ 2N in its definition (1.7), which the memo's paraphrase omits; this is harmless. Thm 1.2: 54.004 | ✓ |
| H0 | Chandee–Soundararajan 0908.2008 (alphaXiv) | Thm 1.1 (RH): log\|ζ(½ + it)\| ≤ (log 2/2) log t/log log t + O(…). (4) is the positivity Σ_γ f ≥ Σ_γ g_Δ under RH. "Taking πΔ = log log t − 3 log log log t in (5)", with the prime sum bounded trivially (Σ Λ(n)n^{−1/2}\|ĝ_Δ\| ≪ e^{πΔ}) | ✓ |
| H0 | Dong–Wang–Wang–Zhang 2608.31060 (alphaXiv) | Thm 1.1, unconditional: T ≤ \|t\| ≤ 2T, exp(√log T) ≤ x ≤ √T, \|S(x, t)\| = x/N with N ≤ (log x)^{1/100}. The zeros cluster in a disc at 1 + iϕ with \|ϕ − t\| ≤ cN | ✓ |
| H0 | Soundararajan 0708.3990 (alphaXiv) | Thm 1 (p. 1): max ≥ exp((1 + o(1))√(log T/log log T)). Resonator support L² ≤ p ≤ exp((log L)²), L = √(log N log log N) | ✓. **Page nit:** the support is defined in the proof of Thm 2.1 on **p. 5**, not p. 4 |
| DH | Lu–Zaman–Zhao 2602.03626v2 (alphaXiv) | Thm 1.1: q ≤ 10¹⁰ ⇒ L(σ, χ) ≠ 0 for σ ≥ 1 − 1/(5 log q). Platt: σ > 0, q ≤ 4·10⁵. Watkins: odd χ, q ≤ 3·10⁸. Cor 1.3: L(1, χ) ≥ 1/(8 log q) | ✓ (still unrefereed and not reproduced, as labelled) |
| S | rk3/S/copies/ORIGIN_MD5.txt | All 129 script copies match an unedited original in rk1/ or rk2/ by md5 | ✓ 129/129 |

## One observation (not a nit)

- **Bordignon's constant.** LZZ (p. 2) quotes Bordignon's real-zero bound with the constant 80. BGTZ Thm 2.7, which DH uses and
  which is refereed (PAMS 2026), states B = 100, derived from 800 (odd) and 100 (even).
- DH correctly follows its cited source. bb checked the sensitivity anyway, and it is immaterial:

| | B = 100 (BGTZ, DH) | B = 80 (LZZ's quote) |
|---|---|---|
| sup δ_DH at ℓ = 2995.5 | 0.049764 | 0.049771 |
| all-q bound | 0.0500023 | 0.0500029 |
| vacuity threshold ℓ₀ | 15.03 (q ≈ 3.4·10⁶) | 14.65 (q ≈ 2.3·10⁶) |

- DH-1 to DH-6 and the gate's "≤ 0.05, vacuous for q ≤ 3.4·10⁶" hold under BGTZ's B = 100, as cited.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

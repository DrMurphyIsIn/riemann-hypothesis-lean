# RK-4 Phase II track V3: growth input in the multi-height window frame, against Vinogradov–Korobov

Agent V3, 2026-11-07. Same-session AI work, unreviewed.

**Revision 2** (pre-edit copy MEMO_be905567.md). It applies bb's review (REVIEW_RK4_V3 6471de75) and the m0_lib I_s fix.
- **The error.** The two-bump transform used through rev 1 was wrong. For the odd two-bump, ∫φe^{zx} = −(2/z)(cosh zL − cosh z(L − δ)),
  not the sinh form. The error was in M0's I_s and also in my own spoil().
- **(a) The fix and its check.**
  - spoil() now uses the cosh form, and so does m0_lib.py (now da786b9f).
  - M0's quadrature test (test_m0_lib_quadrature.py ff08ec06) gives FAILS 0 (out/m0_libtest.out 540a13c3).
  - My own stage qtest checks the closed form against midpoint quadrature at 4 points, complex u included: relerr ≤ 1.5·10⁻¹²
    (out/qtest.out 47de7602).
  - side, comp, long and band were re-run on M0's re-run race.json (b9361788, M MEMO rev 3 3000b1f4).
- **(b)** Lemma V3-1 is restated as s ≤ 1 + O(e^{−η(2L−δ)}) (§4.3).
- **(c)** The M_a envelope is detector slack, separate from Ξ (§4.2).
- **(d)** eps_root now carries guards for η ≤ ½ + δ (Lemma 4.1) and δ + η ≤ 0.8 (I3(ii)). cvk was re-run and cvk.json (deb30aea)
  is unchanged.
- bb's sign nit: φ̂(u − iη) = ±I(η + iu), depending on the transform convention; only the square enters.

**Numbers that moved in rev 2.** Every one moved in the 3rd to 5th digit, in the direction favourable to cancellation or neutral.
No verdict or score changed.
- The M-D optimum L for dlVP at 3·10¹² moved from 9.5866 to 9.6022 (M0's race.json). Its PV2 ratio moved from 0.3052 to 0.3057;
  the maximum ratio is unchanged at 0.3256.
- The ε_P(T) widths in race.json moved by ≤ 1.3·10⁻⁵. FC-Iso still reproduces them exactly.
- The spoil lower ends rose: the minimum s moved from 0.99831 to 0.99922, and at 3·10¹² from ≈ 0.9985 to ≈ 0.9993.
  - The margins m are unchanged to 4 digits; the maximum is 0.4548.
  - Δ_cert and Δ_cert/ε_Ford5 are unchanged; all 72 entries still cancel.
- The band envelopes at L = 9.587 rose by 0.0007 to 0.0008. At L = 116.6 and 547.1 they are unchanged.
- In the long stage, no number changed by more than 10⁻⁶ relative. long.out is byte-identical (034139f9).

**Revision 1** (pre-edit copy MEMO_d0b9c37a.md). It applies the lead's at-source check and bb's notes (REVIEW_RK4_V3_PREREG
6e0785ac and 2f239721), as worded:
- σ > 1 is stated throughout;
- Lemma 2.2's pole term is carried; cvk was re-run and every number is unchanged;
- FC-Iso-long is relabelled a resolution control;
- the rightmost condition is a named HYPOTHESIS under 6c;
- PV1 and PV5 are scored non-blind.

Nothing else changed. **conjecture1_proved = False. Nothing here is progress on RH, and nothing here
excludes any zero that was not already excluded.**

Binding: rk4/RULES.md; PLAN.md §4 (KT-RK4 IN FORCE); PLAN_II.md v1.1 e1bdfd13 (§1 V3; §3 0b, 5c, 6b, 6c); REVIEW_RK4_PLAN_II cfcbddf4
(P-1 binds; P-3 quantifiers); REVIEW_RK4_PHASE_I (Ruling 1); **V3/PREREG.md 65fb603e** (mtime 11:32:39) and **V3/PREREG_AMEND.md 27b12cb7**.
The lead received both md5s before any write-up or run. Both are unedited.
Inputs read: M/MEMO.md 467d4acf, with §5 of its rev-0 copy MEMO_6f7166bf.md (M-D); W1C_memo.md with its erratum; CORE.md v18.4
(Derived sign lost); M/V1/PREREG.md dd1bd652 (for the quantifier split only); and Ford's two papers, read at source (wall3/P/refs):
- 1910.08209, Ford 2002, "Vinogradov's integral and bounds for the Riemann zeta function": :1–100 and :155–330;
- 1910.08205, Ford 2002b, "Zero-free regions for the Riemann zeta function": :1–1300, which covers every lemma used and §8.

**Anchor correction to PREREG §1 (the PREREG is not edited):** the correct line anchors in 1910.08205.txt are Lemma 2.2 :243, Lemma 3.1 :343, Lemma 3.4 :464, Lemma 4.1 :555, Lemma 4.2 :583, Thm 5 :177, "M > 0" :1260, and the Ford/Heath-Brown constants :46–53. The PREREG's :333, :383, :554, :582, :150 and :1270 are off by a few lines. The content cited is the same.
Labels follow RULES: PROVED (argued here, unaudited), CITED-READ, CITED-RECORD, CERTIFIED (Arb, both ends), COMPUTED, FROM MEMORY.
There are two frames (KT 0a):
- **(A)** is rk4/M's window frame: two-bump cone detectors, the M-N pole law, and the M-D functional with (Iso) removed.
- **(B)** is the classical σ > 1 frame: 3-4-1 at s = 1 + δ + ijt.

---

## 0. One screen

**Verdict: LOSES, and the loss is the whole VK region.** With growth input in place of (Iso), the window frame has no exclusion
of its own. VK comes back only in frame (B), at scale Φ(T) ≍ B^{2/3}(log T)^{2/3}(log log T)^{1/3}. No STOP: nothing beats VK
and nothing is excluded.

1. **C-VK (calibration): frame (B) plus growth gives VK by the standard route.** PROVED, CERTIFIED. The chain is Ford Lemma 4.1 at
   1 + δ + it (keep the target) and at 1 + δ + 2it (drop every zero), then Ford Lemma 3.1, then 3-4-1. It gives
   - 1 − β ≥ c(T)/((log T)^{2/3}(log log T)^{1/3});
   - c(T) = 1/239 at T = 3·10¹² and 1/210 at 10^{10⁴};
   - c(T)·B^{2/3} → c_∞ = 0.013807 (PROVED asymptotics).
   - **PV1 HIT.** c_∞ is in the registered band [0.012, 0.016]. Every c(T) is in [1/400, 1/150].
   - It is weaker than Ford's own 0.05507B^{−2/3} by about 4 (×3.5 to ×4.2 against Ford Thm 5 at the ladder T). It is weaker than
     Heath-Brown's 0.0269B^{−2/3}.
   - It is also weaker than MTY's classical region at every ladder T up to 10^{10⁴}. The crossover lies between 10^{10⁴} and
     10^{10⁶}.
2. **Frame (A), prime side: growth's exponential-sum content is vacuous at window scale.** PROVED from Ford Thm 2. Ford's bound
   S(N, t) ≤ 9.463N^{1−1/(133.66λ²)} is ≥ N (trivial) unless log N > 6.6972(log t)^{2/3}.
   - The M-D optimum windows have 2L/(6.6972(log T)^{2/3}) ≤ 0.326 at 3·10¹², falling to 0.006 at 10^{10⁴}. **PV2 HIT.**
   - So growth does not move the S_L-wide ceiling M-S. On the cone it is not needed, because M-N uses no prime data.
3. **Frame (A), on-line term: growth cannot lower it.** PROVED: Ξ ≥ ½log(γ/2π) − 1/δ − δ/e − O(1/γ). The (Iso) route's on-line
   cost is already the true zero mass up to O(1/δ). **PV3 HIT.**
4. **Frame (A), companions at window scale.** This is per detector. It is NOT the ∃∀ barrier of P-3, which is V1(a)'s question.
   - The test points: the M-D optimum detector of each P ∈ {dlVP, EFS_4, EFS_8, Fejér K_4}, at every ladder T, at three target
     widths. The widths run down to ε_adm = max(MTY, Bellotti, Ford Thm 5).
   - **The margin.** m = F/(2a_1I_η²) ≤ 0.455.
   - **One companion cancels.** A single admissible companion pair at the target's own displacement, at height offset
     u* ≈ 0.51π/L, has spoil ratio s ≥ 0.9992 (CERTIFIED lower end; rev 2). s ≤ 1 + O(e^{−η(2L−δ)}) is PROVED. So it cancels the detector at all 72 entries.
   - **The band.** Companions displaced to the left by up to Δ_cert ∈ [0.022, 0.40] still cancel. That is ≥ 40× Ford's VK width
     everywhere.
   - **PV4 HIT. PV5 HIT.** Every growth-derived local count read (Ford Lemma 4.2) is ≥ 3.752 + (2/3)log log t/1.879 > 1. Growth's
     only zero-free output is the VK region, which lies far inside the band.
   - **FC-Iso PASS.** My evaluation reproduces M0's race widths exactly (difference 0).
5. **Frame (A_long), the long-window escape (PREREG_AMEND).** Under (Iso) the same detectors fire at VK width up to
   L_hi ≈ log(a_1/a_0)/(2ε), which is 23 to 41 000 on the ladder (117 to 32 300 for Ford-width targets). **FC-Iso-long PASS.**
   - Without (Iso), the companion band that must be counted is Δ₀ ≥ ε·log ℓ/log(a_1/a_0). That is 5.1 to 35 times ε.
   - The dual-order (clustering) route tolerates k(ε) ≤ 6 band companions, using V1's registered Dirichlet estimate with Q = 4.
   - Growth's disc-cover count of the band box (height ±½) is ≥ 102. That is 74× to 9300× the need. A single disc alone already
     gives ≥ 9.8.
   - The detector's height bandwidth is ≥ 2: the spoil stays ≥ 0.82 at |u| ≈ 2 (CERTIFIED lower ends at grid points). So the ±½ box
     is conservative.
   - **AM2 HIT, AM3 HIT. AM1 PARTIAL MISS.** Δ₀/ε ≥ 10 was registered. EFS_8 gives 5.1 to 15.6, because log(a_1/a_0) is larger for
     EFS than I allowed. The PROVED inequality behind AM1 holds, and the verdict does not depend on the factor 10.
6. **Controls.**
   - **FC-DH(B) PASS (refused by name at the Euler-product input).** DH satisfies the growth input: through Ford Thm 1's Hurwitz
     clause, |f_DH| ≤ 144.42·t^{B(1−σ)^{3/2}}log^{2/3}t. But Λ_DH(3) = −κ log 3 = −0.312093 < 0 (CERTIFIED). A kernel supported
     around log 3 gives DH's 3-4-1 prime functional −0.83225 < 0 at t = 2π/log 3 (CERTIFIED). So the chain breaks for DH at I5.
   - **FC-Iso and FC-Iso-long PASS.**
   - **FC-convex PASS (PROVED).** With a linear growth exponent the same chain gives only 1/log t. The VK shape comes from the 3/2
     power.
   - **FC-cot PASS (PROVED).** This is the series bound, used directly.
7. **Why frame (A) loses.**
   - Frame (A)'s zero-side kernel is indefinite on companions: −2Re[φ̂(u − iη′)²] changes sign at height scale 1/L (M-C). So
     detection needs local counts of near-target zeros at resolution ≍ 1/L, and those must be below 1 (one detector) or below k(ε)
     ≤ 6 (dual order).
   - Growth supplies local counts only through Jensen-type bounds, which are ≥ 3.75 per disc. Its zero-free output comes only
     through 3-4-1, that is, through frame (B).
   - Frame (B)'s detector kernel (π/2η)cot(π(s − ρ)/2η) is positive on EVERY zero to the left of s, so it drops them all and uses
     growth at one point only. This is Theorem M-X's dichotomy with growth in place of Hadamard: zero-dropping costs scale, and the
     scale with growth is Φ(T), not log log T.
8. **Cost:** about 20 CPU-s in total, single process, < 100 MB. No process left running. 44 GB free.

---

## 1. Inputs (as registered, PREREG §1)

| id | input | label |
|---|---|---|
| I1 | Ford 2002 Thm 1: \|ζ(σ+it)\| ≤ 76.2·t^{4.45(1−σ)^{3/2}}log^{2/3}t, t ≥ 3, ½ ≤ σ ≤ 1; the same bound for \|ζ(s,u) − u^{−s}\|, 0 < u ≤ 1 | CITED-READ 1910.08209 :36–42 |
| I1′ | Ford 2002 Thm 2: S(N,t) ≤ 9.463N^{1−1/(133.66λ²)}, λ = log t/log N | CITED-READ :162–172 |
| I2 | Ford 2002b Lemma 4.1 (zero detector); its proof uses Lemma 2.2 (any finite-order f), Lemma 3.4 (log\|ζ\| along a vertical line, from I1) and Re cot ≥ 0 | CITED-READ 1910.08205 :555–582, :243–330, :464–560 |
| I3 | Ford 2002b Lemma 3.1 (σ > 1: 1/ζ(σ) ≤ \|ζ(σ+it)\| ≤ ζ(σ); −ζ′/ζ(σ) < 1/(σ−1); ζ(σ) ≤ 0.64 + 1/(σ−1) for σ ≤ 1.8) | CITED-READ :343–372 |
| I4 | cot x ≥ 1/x − x/3 − x³/(45(1 − x²/π²)) for 0 < x < π. I use this sharper series form in place of Ford's −0.348x | PROVED (§2.2) |
| I5 | Λ ≥ 0; 3 + 4cos θ + cos 2θ ≥ 0; P ≥ 0 | PROVED |
| I6 | Frame-(A) objects: M-N pole law, M-D functional F (race_K, eta_threshold in M/m0_run.py), I_s, Ξ̄ | CITED-RECORD; code imported read-only |
| I7 | Admissibility only (0b): Ford Thm 5 (:177–181), Bellotti 1/54.004, MTY 1/(5.558691 log t), Ford Lemma 4.2 (:583–620), W1C window count, explicit density constants ≥ 10²⁰ (N/V2_SOURCES.md :30–38) | CITED-READ / CITED-RECORD |

**At-source check of Ford 2002b Lemmas 3.1 and 4.1 (lead's request; bb P-1 PASS, 6e0785ac).**
- **Lemma 3.1 (:343–372)** uses only the Dirichlet series of ζ, 1/ζ and ζ′ at σ > 1, and ∫x^{−σ}.
- **Lemma 4.1 (:555–582)** uses:
  - Lemma 2.2 (contour plus Hadamard, for any finite-order f);
  - Lemma 3.4 (I1 plus ζ's integral representation (2.1.4) near s = 1);
  - Lemma 3.1(i);
  - Re cot ≥ 0;
  - "all zeros have real part < 1".
- **The last fact is the only zero input.** At σ = 1 it would be 1-line nonvanishing. **Every use here has σ = 1 + δ > 1**
  (§2.1), so the only fact needed is Re ρ < σ, which is the Euler product at σ > 1 (I3).
- Neither lemma uses a zero-free region inside the strip, or a ζ′/ζ bound derived from one. Nothing is dropped.

**P-1 compliance.**
- No bound for ζ′/ζ, 1/ζ or log ζ inside the strip that rests on a zero-free region is used anywhere.
- Ford 2002b Thms 1, 2, 5 and Lemma 7.1 are NOT inputs. Thm 2's proof starts "By the Korobov–Vinogradov theorem, M > 0" (:1260) and
  uses (6.1).
- The only zero fact in I2 is "zeros have Re ρ < σ" for σ > 1, and that is I3 (the Euler product).
- I7 is used only to show that counterfeit configurations are not ones ζ provably cannot have.

## 2. C-VK: the classical frame with growth gives VK by the standard route (frame (B); PV1, PV6)

### 2.1 Theorem V3-B (PROVED; constants CERTIFIED)

Let ρ₀ = β₀ + it be a zero with t ≥ 100, and put ε := 1 − β₀. Take η ∈ (0, ½] (guarding Lemma 4.1's σ − η ≥ ½, i.e. η ≤ ½ + δ; rev 2), λ > 3, δ = λε, and suppose
y := (λ + 1)ε ≤ η/2 and η + δ ≤ 0.8 (guarding I3(ii); both guards are enforced in eps_root, rev 2). Put
G*(τ) := (1/2η)[(2/3)log log τ + Bη^{3/2}log τ + log A + log(0.64 + 1/η)],
R(ε) := 3/δ − 4/y + 4(π/2η)[x/3 + x³/(45(1 − x²/π²))] + 4G*(t) + G*(2t), with x = πy/(2η).
If R(ε) < 0, then ρ₀ does not exist. R is increasing in ε, so R(ε₁) < 0 excludes every ε ≤ ε₁.

**Proof.**
1. **3-4-1 (I5).** 3(−ζ′/ζ)(1+δ) + 4(−Re ζ′/ζ)(1+δ+it) + (−Re ζ′/ζ)(1+δ+2it) = Σ Λ(n)n^{−1−δ}(3 + 4cos + cos 2) ≥ 0.
2. **Height 0.** −ζ′/ζ(1+δ) < 1/δ (I3).
3. **Height t.** Apply I2 at s = 1 + δ + it (σ = 1 + δ > 1 strictly, here and at 2t) with S = {ρ₀}. The hypotheses hold:
   - 0 < η < π/4;
   - σ − η ≥ ½;
   - 1 ≤ σ = 1 + δ ≤ 1 + η, since δ < y ≤ η/2;
   - ρ₀ lies in the strip, since β₀ ≥ σ − η ⟺ y ≤ η.

   I2's bracket has B(1 − σ + η)^{3/2} = B(η − δ)^{3/2} ≤ Bη^{3/2}.

   The line integral is −(1/4η)∫log|ζ(s + η + 2ηiu/π)|sech²u du. On Re w = 1 + δ + η > 1 we have log|ζ(w)| ≥ −log ζ(1+δ+η), and
   ∫sech² = 2. So the integral term is ≤ (1/2η)log ζ(1+δ+η) ≤ (1/2η)log(0.64 + 1/η), by I3(ii) with δ + η ≤ 0.8.

   The target term: s − ρ₀ = y is real with x = πy/2η ≤ π/4, and by I4
   (π/2η)cot x ≥ 1/y − (π/2η)[x/3 + x³/(45(1 − x²/π²))].
4. **Height 2t.** Apply I2 with S = ∅. It is allowed, because every omitted zero has Re cot ≥ 0. The bound is G*(2t).
   **The pole term (bb).** Lemma 2.2's sum includes the pole at s = 1 (m = −1, |Re(z₀ − 1)| = δ ≤ η). Ford's statement of 4.1 omits
   it. It adds (π/2η)Re cot(π(δ + iτ)/2η) ≥ 0 at height τ. Since Re cot(x + iy) = sin 2x/(cosh 2y − cos 2x), it is
   ≤ (π/2η)/(cosh(πτ/η) − 1) ≤ (π/2η)·4e^{−πτ/η}, which is < e^{−400} for τ ≥ 100, η ≤ 0.75. I carry it: R includes
   4·pole(t) + pole(2t) (v3_run.py pole_term). The re-run cvk gives identical numbers.
5. **Combine.** Summing gives 0 ≤ R(ε).
6. **Monotonicity.** With λ > 3, 3/(λε) − 4/((λ+1)ε) = (3 − λ)/(λ(λ+1)ε) increases in ε. The cot correction increases in ε, and
   G* is ε-free. ∎

**I4 (PROVED).** cot x = 1/x − Σ_{k≥1}2ζ(2k)x^{2k−1}/π^{2k} for |x| < π. So cot x − 1/x + x/3 = −Σ_{k≥2}… ≥ −(2ζ(4)x³/π⁴)/(1 − x²/π²),
and 2ζ(4)/π⁴ = 1/45. On (0, 0.75] this also gives Ford's −0.348x: we need (x²/45)/(1 − x²/π²) ≤ 0.348 − 1/3, and at x = 0.75 the left
side is 0.01326 ≤ 0.01467 (FC-cot).

### 2.2 Asymptotics (PROVED)

- G* ≈ (2/3)L₂/η + (B/2)η^{1/2}L₁ + O(1/η), using log(1/η) ≈ (2/3)L₂, where L₁ = log t and L₂ = log log t.
- The minimum is at η^{3/2} = (8/3)L₂/(BL₁). There G* = 2L₂/η = 2(3/8)^{2/3}B^{2/3}L₁^{2/3}L₂^{1/3} = 1.04004·B^{2/3}L₁^{2/3}L₂^{1/3}.
- max_λ (λ − 3)/(λ(λ + 1)) = 0.071797, at λ = 3 + √12.
- So ε ≥ 0.071797/(5G*) gives **c_∞ = 0.013807·B^{−2/3}**. With B = 4.45 that is 1/195.95.

### 2.3 CERTIFIED table (out/cvk.out 55667d0f; grid η = η_as·2^{k/12}, |k| ≤ 24, ten λ values)

| T | ε_V3 ≥ | c(T) | c·B^{2/3} | Ford Thm 5 (×ε_V3) | Bellotti | MTY classical (×ε_V3) | 1/ε_V3 |
|---|---|---|---|---|---|---|---|
| 3·10¹² | 2.9735e−4 | 1/239.4 | 0.01130 | 1.237e−3 (×4.16) | 1.318e−3 | 6.262e−3 (×21.1) | 3363 |
| 10²⁰ | 2.1265e−4 | 1/233.9 | 0.01156 | 8.646e−4 (×4.07) | 9.212e−4 | 3.906e−3 (×18.4) | 4703 |
| 10⁵⁰ | 1.1108e−4 | 1/226.4 | 0.01195 | 4.370e−4 (×3.93) | 4.656e−4 | 1.563e−3 (×14.1) | 9002 |
| 10¹⁰⁰ | 6.8082e−5 | 1/222.3 | 0.01217 | 2.631e−4 (×3.86) | 2.803e−4 | 7.813e−4 (×11.5) | 14 688 |
| 10¹⁰⁰⁰ | 1.3543e−5 | 1/214.0 | 0.01264 | 5.038e−5 (×3.72) | 5.368e−5 | 7.813e−5 (×5.8) | 73 837 |
| 10^{10⁴} | 2.7324e−6 | 1/209.6 | 0.01291 | 9.952e−6 (×3.64) | 1.060e−5 | 7.813e−6 (×2.9) | 365 980 |
| 10^{10⁶} | 1.1441e−7 | 1/204.9 | 0.01321 | 4.073e−7 (×3.56) | — | 7.813e−8 (×0.68) | 8.7e6 |
| 10^{10⁹} | 1.0219e−9 | 1/201.6 | 0.01342 | (×3.50) | — | (×0.08) | 9.8e8 |
| 10^{10¹⁵} | 8.7770e−14 | 1/199.0 | 0.01359 | (×3.46) | — | — | 1.1e13 |

- c(T)·B^{2/3} rises slowly towards 0.013807, as §2.2 predicts.
- **No STOP.** No c(T) is ≥ 1/57.54.
- **PV6 HIT.** 1/(ε_V3·L) at the window optimum L = 9.60 is 350 at 3·10¹², and it grows like Φ/log log T.
- **KT 5b (DMV).** The shape is beyond the classical one. The ingredient DMV systems lack is named: I1, the exponential-sum growth
  bound for ζ. BDV says that beyond-classical regions need input beyond multiplicativity plus (1.1) (CITED-RECORD M/MEMO.md :297–302).
- **FC-convex (PROVED).** Replace B(1−σ)^{3/2} by θ(1−σ) in Lemma 3.4's exponent. The bracket becomes θηL₁ + O(L₂ + log(1/η)), so
  G* ≥ θL₁/2 for every η, and the chain gives only ε ≫ 1/(θ log t).

## 3. FC-DH(B): DH satisfies the growth input and is refused at the Euler-product input (out/dh.out 92bd8287)

- **Growth (PROVED from I1's Hurwitz clause).** For χ mod 5, L(s,χ) = 5^{−s}Σ_{m≤4}χ(m)ζ(s, m/5). With
  |ζ(s,u)| ≤ u^{−σ} + A t^{…}log^{2/3}t:
  |L| ≤ Σm^{−σ} + 4·5^{−1/2}A t^{…}log^{2/3}t ≤ 138.93·t^{B(1−σ)^{3/2}}log^{2/3}t for t ≥ 3.
  DH's combination has |coefficients| summing to √(1 + κ²), so A_DH ≤ 144.42 (CERTIFIED arithmetic).
- **What carries over.** Lemma 2.2's complex analysis and the functional equation hold for DH. So I1, I2's analytic core and I6
  hold for DH.
- **Failure by name (CERTIFIED).** κ = 0.28407904…, Λ_DH(2) = κ log 2 = 0.196909, and Λ_DH(3) = −κ log 3 = −0.312093 < 0.
  - Take any f ≥ 0 supported in (log 2.5, log 3.5) with f(log 3) = 1. Then Σ Λ_DH(n)n^{−1}f(log n)P(t log n) = Λ_DH(3)P(t log 3)/3.
  - At t = 2π/log 3 this is −0.83225 < 0 for dlVP (P = 8).
  - So step 1 of §2.1 (I5) is false for DH. So is I3's 1/ζ(σ) ≤ |ζ(σ+it)|, which needs 1/ζ = Σ μ(n)n^{−s} with |μ| ≤ 1.
- **Frame (A).** M0's FC-DH (the pole law fails for DH by −1.425‖φ‖²) is CITED-RECORD.
- **Reading.** Growth plus the functional equation plus the explicit formula is satisfied by a function with off-line zeros. The
  positivity input is the one that excludes. The certified DH zeros (external/berzai_dh, 1148 zeros above height 2000) reach
  β = 0.89775 at t = 2442.5. That is outside every region here, so the refusal is by name, not by a contradicting zero.

## 4. Frame (A) with growth in place of (Iso)

The detection inequality has three zero-side pieces besides the target: the on-line zeros, the off-line companions, and the far
field. (Iso) sets the companions to zero. Here I test what growth gives for each piece, and also for the prime side.

### 4.1 The prime side (PV2; PROVED; out/side.out d3e0e390 (rev 2))

Ford's bound beats N only if log N/(133.66λ²) > log 9.463, that is (log N)³ > 300.39(log t)², that is
log N > 6.6972(log t)^{2/3}.

The window frame's prime length is log N = 2L. At the M-D optimum, 2L/(6.6972(log T)^{2/3}) is:

| T | dlVP | EFS_4 | EFS_8 | Fejér K_4 |
|---|---|---|---|---|
| 3·10¹² | 0.306 | 0.309 | 0.326 | 0.318 |
| 10¹⁰⁰ | 0.094 | 0.095 | 0.099 | 0.097 |
| 10^{10⁴} | 0.0062 | 0.0062 | 0.0064 | 0.0063 |

- For all T ≥ 3·10¹², L ≤ log(Kℓ) + O(1) ≪ (log T)^{2/3}. So the VK exponential-sum bound says nothing about the prime phases the
  window sees.
- The aligned witness of M-S is not disarmed, and the S_L-wide ceiling L^P_ceil = L_ceil + O(1/log T) stands.
- On the cone, M-N already uses no prime data, so no growth input is needed there.
- (At L ≍ Φ the exponential sums would be non-trivial. §4.4 treats that range, and there the obstruction is the companions, not
  the primes.)

### 4.2 The on-line zeros (PV3; PROVED)

Write Ξ(a, γ) = Re ξ′/ξ(½ + a + iγ), with a = ½ + δ. Then:
- Ξ = Σ_ρ Re 1/(s − ρ) is the true positively weighted zero sum;
- by the Hadamard identity (W1C Lemma 3.3 route), Re ζ′/ζ ≥ −(−ζ′/ζ(1+δ)) ≥ −1/δ − δ/e (I3), and Binet's two-sided bound
  (W1C Lemma 3.2), Ξ ≥ ½log(γ/2π) − 1/δ − δ/e − O(1/γ).

So in the on-line cost in M-D, (M_a/a)·Ξ, the Ξ factor is the zero mass up to O(1/δ).
- **The other factor is separate (bb (c)).** M_a/a = sup_u|φ̂(u)|²(u² + a²)/a is the detector's envelope slack: it measures how far
  the window's |φ̂|² sits below the Poisson kernel a/(u² + a²) that Ξ weights by.
- That slack is a property of the chosen window, not of the zeros.
- Growth input cannot change either factor. Ξ is fixed by the zero positions. The M_a slack is the detector's own loss, and it can
  be reduced only by changing the window, which is a frame-(A) design question untouched by growth. Growth input changes no zero position, so it cannot lower this
term. W1C's L_det is unchanged.

### 4.3 The companions at window scale (PV4, PV5, FC-Iso; CERTIFIED; out/comp.out 67ae2225, comp.json c0ab08aa (rev 2))

**The setup.**
- Companion pair: ½ ± η′ + i(T + u), with its quartet. It adds c = −2a_1Re[φ̂(u − iη′)²] to W^P_T. Its conjugate half sits at
  offset ≈ 2T, where it is τ-small.
- φ̂(u − iη′) = I(η′ + iu) := ∫φe^{(η′+iu)x}, computed exactly.
- Spoil ratio: s(u) := −Re[I(η + iu)²]/I_η².
- **Lemma V3-1 (PROVED; restated in rev 2).** |I(η + iu)| ≤ J_η := ∫|φ|e^{ηx} = (2/η)(sinh ηL − sinh η(L − δ)).
  - With the correct I_η = −(2/η)(cosh ηL − cosh η(L − δ)):
    |I_η| = J_η − (2/η)(e^{−η(L−δ)} − e^{−ηL}) < J_η.
  - Hence s ≤ J_η²/I_η² = 1 + O(e^{−η(2L−δ)}). In particular s ≤ 1 + O(e^{−2ηL}), as bb asks.
  - Rev 1's "J_η = |I_η|, s ≤ 1" was false, an artefact of the sinh error.
  - Only the CERTIFIED lower ends of s are used in any deciding inequality, so the upper bound is descriptive.
- **The cancellation condition.** The detection survives a same-displacement companion iff F > 2a_1I_η²·s(u), that is iff
  m := F/(2a_1I_η²) > s(u).

**Results.** At the M-D optimum (L, δ, a) for each P and ladder T (from M/out/race.json), with
- **FC-Iso:** eta_threshold recomputed; it matches race.json to 0.0 at all 24 entries ✓;
- targets η* (threshold), η_mid, and η_adm = ½ − ε_adm;
- ε_adm = max(MTY, Bellotti, Ford5) = MTY's on the ladder:

| P | T | m(η_adm) ≤ | u*·L/π | s(u*) ≥ | Δ_cert (η_adm) | Δ_cert/ε_Ford5 |
|---|---|---|---|---|---|---|
| dlVP | 3·10¹² | 0.134 | 0.517 | 0.99929 | 0.108 | 87 |
| dlVP | 10^{10⁴} | 0.237 | 0.510 | 0.99963 | 0.042 | 4220 |
| EFS_4 | 3·10¹² | 0.315 | 0.517 | 0.99927 | 0.060 | 48 |
| EFS_8 | 3·10¹² | 0.368 | 0.516 | 0.99923 | 0.050 | 40 |
| EFS_8 | 10^{10⁴} | 0.455 | 0.510 | 0.99966 | 0.022 | 2211 |
| Fejér K_4 | 3·10¹² | 0.262 | 0.517 | 0.99924 | 0.068 | 55 |

(All 72 entries are in comp.out. Everywhere m ≤ 0.455, s ≥ 0.9992, cancels = True, and Δ_cert/ε_Ford5 ≥ 40.)

- Δ_cert is the largest displacement offset on a 0.002 grid at which a companion at η − Δ, at its own best u, still has a certified
  s > m.
- At η* (m = 0), every companion with displacement ≥ η − 0.398 cancels. That is the edge of the grid.

**Admissibility of the companion (I7, PV5).**
- Target and companion both have 1 − β = ε ≥ ε_adm, which satisfies MTY, Bellotti and Ford Thm 5.
- Two zeros in any disc against Ford Lemma 4.2's bound, which is ≥ 3.752 + (2/3)log log t/1.879 > 2 for every R ∈ (0, ¼]. For
  example, 9.84 at 3·10¹² with R = 0.02.
- W1C's window count is unaffected: ζ has ≈ (2/π)log(T/2π) zeros in |u| < 2, against the bound 4 log(T/2π) + 11.1.
- The density constants are ≥ 10²⁰.
- So the configuration is not one ζ provably cannot have.

**What this proves, with the P-3 quantifier stated.**
- For each tested detector there is an admissible single companion that cancels it (∀d ∃Z).
- That is NOT a barrier. A barrier needs ∃Z ∀d over 𝒟 (V1(a), in progress under its own PREREG, which uses this same admissible
  class). I claim no barrier.
- What V3 needs is the supply side, which is decided. **No growth-derived input can certify the absence of these companions**,
  because:
  - every local count read has an additive floor > 1;
  - growth's only zero-free output is the VK region, through frame (B), and that region is 40× to 4000× narrower than the band
    Δ_cert.

  So with growth in place of (Iso), the detection inequality cannot be closed at any target width the window frame could address
  (ε ≥ ε_adm), detector by detector.

### 4.4 Long windows (PREREG_AMEND; AM1–AM3, FC-Iso-long; out/long.out 034139f9, unchanged in rev 2; long.json d5857740)

**Why look.**
- F(η) > 0 needs roughly a_1e^{−2εL} > a_0. So under (Iso) a target at VK width can be detected with L up to L_hi(ε), which is
  far beyond log log T.
- At such L the companion band narrows like 1/L. This is the window frame's best chance to meet growth's resolution.
- dlVP and EFS_8, δ = log 2, a = 1.5. The firing set is scanned on a ×1.02 grid in L; each firing is CERTIFIED; L_hi is refined by
  bisection.

| P | T | ε target | fires (Iso) for L ∈ | Δ₀ = log ℓ/(2L_hi) (Δ₀/ε) | k(ε) (V1 est., Q = 4) | disc radius | per disc ≥ | box ±½ supply ≥ (×need) |
|---|---|---|---|---|---|---|---|---|
| dlVP | 3·10¹² | Ford5 1.24e−3 | [7.31, 116.6] | 1.41e−2 (11.4) | 2 | 0.0217 | 9.84 | 325 (×162) |
| dlVP | 10¹⁰⁰ | Ford5 2.63e−4 | [9.27, 547] | 4.96e−3 (18.9) | 3 | 0.0074 | 11.48 | 1102 (×367) |
| dlVP | 10^{10⁴} | Ford5 9.95e−6 | [13.8, 14 454] | 3.48e−4 (34.9) | 6 | 5.1e−4 | 15.23 | 21 308 (×3551) |
| EFS_8 | 3·10¹² | Ford5 1.24e−3 | [7.61, 260] | 6.33e−3 (5.1) | 3 | 0.0107 | 9.86 | 660 (×220) |
| EFS_8 | 10^{10⁴} | MTY 7.81e−6 | [14.3, 41 148] | 1.22e−4 (15.6) | 6 | 1.8e−4 | 14.54 | 56 008 (×9335) |

(All 24 rows are in long.out. The minimum supply/need is ×74, at dlVP 10²⁰ with the MTY target.)

- **AM1 (PROVED; numeric PARTIAL MISS).**
  - Absorbing a zero at displacement η′ into Ξ costs about e^{−2(η−η′)L}·ℓ relative to the target (W1C erratum R2). So zeros with
    η − η′ < Δ₀ := log ℓ/(2L) must be counted. Taking c = 1 makes the band smallest, which favours the frame.
  - Since L ≤ L_hi ≲ log(a_1/a_0)/(2ε), Δ₀ ≥ ε·log ℓ/log(a_1/a_0).
  - The band is always ≥ 4.7ε, because a_1/a_0 < 2 (EFS, Prop M-E), and is wider at larger T. So it always reaches beyond the target's
    own distance to the 1-line.
  - The registered ≥ 10 fails for EFS_8 (5.1 to 15.6), because log(a_1/a_0) = 0.643 there. The memo's conclusions do not depend
    on the factor.
- **AM2 HIT.** k(ε) ≤ 6 ≤ 12. This is V1's registered Dirichlet estimate, used only as an estimate of the need.
- **AM3 HIT.** Supply/need ≥ 74 for the ±½ box.
  - The box is conservative. Two-bump spoil envelopes, as max of s over one period at offset U (out/band.out d55ac4c6, rev 2, CERTIFIED
    lower ends at grid points):
    - 0.999 at U = 0.1;
    - 0.990 at U = 0.5;
    - 0.946 to 0.961 at U = 1;
    - 0.82 to 0.85 at U = 2, for L = 9.6, 117 and 547.
  - So companions up to height ≥ 2 matter at full strength, and the true box is larger.
  - Even ONE disc's growth bound (≥ 9.8) exceeds the need (≤ 6) at every ladder T.
- **The asymptotic per-disc race (PROVED, leading order).**
  - The per-disc bound is ≈ (log(1/R) + (2/3)L₂)/1.879 ≈ 0.710L₂.
  - The need is ≈ log(L_hi/L_lo)/log Q ≈ (2/3)L₂/log Q = 0.481L₂ at Q = 4.
  - So the per-disc ratio → 1.475: a constant-factor gap only, and it depends on V1's Q.
  - The structural gap is the box: the detector's height bandwidth is O(1), not O(R), so ≍ 1/R discs are needed, and the supply
    grows like Φ(T).
  - See OPEN 2.
- **Right of the target: a named HYPOTHESIS (6c; bb).** Zeros with 1 − β′ < ε also spoil, and more strongly, since s grows with η′.
  Excluding them needs
  - **HYP-R (rightmost):** ρ₀ is rightmost in the boxes |γ − T| ≤ H and |γ − 2T| ≤ H.

  Ford §8 obtains this from VK qualitatively ("M > 0", :1260), which is circular here, so it stays a hypothesis. Any clustering
  statement in the dual-order route therefore carries the residual hypotheses HYP-R plus
  - **HYP-F (far field):** the zeros outside the boxes and outside the band are absorbed by Ξ, with an A′-type budget.

  It is scored under 6c against the classical consequences of HYP-R + HYP-F. No such statement is made in this memo: the supply
  comparison fails before HYP-R is reached. See OPEN 4.
- **FC-Iso-long PASS. This is a resolution control, not a result (bb).** Under (Iso) the detectors fire at η = ½ − ε_Ford5 at
  every ladder T. That is expected: (Iso)'s classical consequence, width ≍ 1/log log T (Ruling 1, 6c), already contains ε_Ford. It
  shows only that (A_long) has the resolution in principle.
- **Verdict for (A_long): LOSES.** It would need ≤ k(ε) ≈ 0.5 log log T band zeros, certified, at resolution ≍ 1/L. Growth supplies
  per-unit-box counts ≳ Φ(T)/log log T (disc cover) at best. It also still needs the right-of-target exclusion.

## 5. The verdict, and the calibration question "is the window frame lossless relative to the classical frame?"

**No. The loss is total under growth input, although the frame was lossless (better constant) under (Iso).**
- **Under (Iso)** (Ruling 1), frame (A) reproduces the classical (Iso)-conditional width ≍ 1/log log T with a better constant.
  (Iso) removes companions at every displacement, which is exactly what the window frame's indefinite kernel needs.
- **Under growth,** frame (A) inherits none of VK. Its exclusion is empty unless it is given companion control. Growth's companion
  control is only the VK region itself, delivered through frame (B).
- **By how much it loses.** The whole region 1 − β < ε_V3(T) (or ε_Ford5(T)) is reproduced in frame (B) and not at all in frame (A).
- **Why.**
  - Frame (A)'s weights are relative to the critical line, e^{(β−½)x} on [−2L, 2L]. Its zero kernel is indefinite at height scale
    1/L (M-C).
  - Frame (B)'s kernel (π/2η)cot(π(s − ρ)/2η) is ≥ 0 on every zero with Re ρ ∈ [σ − η, σ], so every companion is dropped. Growth is
    needed only on one vertical line, through Lemma 3.4.
  - The price of zero-dropping is scale: with growth, the optimal Jensen width η_F ≍ (L₂/(BL₁))^{2/3} and the resolution
    1/ε ≍ Φ(T). This is M-X with growth in place of Hadamard (M-X with Hadamard gave x0 ≍ log T; with growth it is ≍ Φ(T)).
  - Window-scale kernels sit at L ≍ log log T ≪ Φ(T), and long ones (§4.4) need counts that growth does not supply.
- **The lead's registered expectation** ("V3: reproduces VK up to constants, or loses to it"): the "loses" branch, HIT. My verdict
  V (P = 0.9) is HIT.

## 6. PREREG scoring

| id | outcome |
|---|---|
| PV1 | **HIT (non-blind; PREREG disclosure).** c_∞ = 0.013807 ∈ [0.012, 0.016]; c(T) ∈ [1/239, 1/199]; weaker than Ford5, Bellotti and Ford's asymptotic; weaker than MTY at every ladder T ≤ 10^{10⁴} |
| PV2 | **HIT.** Max ratio 0.326 ≤ 0.35, decreasing |
| PV3 | **HIT** (PROVED) |
| PV4 | **HIT.** m ≤ 0.455, s ∈ [0.9992, 1 + O(e^{−2ηL})], Δ/ε_Ford5 ≥ 40 |
| PV5 | **HIT (non-blind; PREREG disclosure)** |
| PV6 | **HIT.** 350 at 3·10¹², growing |
| AM1 | **PARTIAL MISS** (numeric factor, EFS_8 5.1 < 10); the inequality is PROVED |
| AM2 | **HIT** (k ≤ 6) |
| AM3 | **HIT** (×74 minimum) |
| V | **HIT** (LOSES) |
| Controls | FC-DH(B), FC-Iso, FC-Iso-long, FC-convex, FC-cot: all PASS |

## 7. KT-RK4 scoring (PLAN §4 + PLAN_II §3)

| item | status |
|---|---|
| 0 / 0a | **No exclusion claimed in frame (A).** The one exclusion statement, Thm V3-B, is frame (B) and re-derives a known theorem (VK, with a weaker constant): calibration. Frames are labelled throughout |
| 0b | The companion class is stated: one pair (with quartet) at displacement η′ ∈ [η − Δ_cert, η], offset u*, height window ≤ 2, multiplicity 1; far field = ζ's other zeros through Ξ. It is a certified counterfeit, per detector |
| 1 | Load-bearing steps: I1–I4 CITED-READ or PROVED; I6 CITED-RECORD (code imported unmodified); all tables CERTIFIED except the scan extent of the L-firing sets (COMPUTED grid; each firing CERTIFIED). FROM MEMORY, not load-bearing: the RvM average in §4.2, DH zeros in σ > 1 (not used) |
| 2 | Thm V3-B holds for every t ≥ 100 with the stated parameters. The tables are calibration |
| 3 | (3a) No Σp^{−1/2−iT} input at polylog length is used. I1′ is unconditional, and is shown vacuous at that length. (3b) No realisability is used. (3c) The Euler-product inputs are named: Λ ≥ 0 (I5) and \|μ\| ≤ 1 (I3); DH fails both |
| 4 | No detection is claimed without (Iso). The (Iso) detections FC-Iso and FC-Iso-long are controls |
| 4a / 4b | Unchanged from M0: M-N holds for every θ in the torus. The positivity in frame (A) is the Γ_ℝ completion's at heights ≥ T. In frame (B) it is Λ ≥ 0 with the pole as the term to beat |
| 5 / 5a / 5b / 5c | DH: §3. 5a: §2.3, against dlVP/Stechkin/Kadiri (via M0), Ford, Bellotti and MTY. 5b: the beyond-classical shape in §2 names I1, which DMV systems lack. 5c: DH's certified zeros are not touched by any clustering claim (none is made) |
| 6 / 6a / 6b | Consistent with VK (weaker). 6a: improvement over the classical region only with named growth (I1) ✓. 6b: no density output |
| 6c | The conditional parts are the (Iso) controls (resolution controls, not results) and HYP-R + HYP-F in §4.4 (named, unused). They are compared with (Iso)'s classical consequence (Ruling 1: 1 − β ≫ 1/log log γ, which contains every width here), so they are not candidates |
| (Derived sign lost) | (i) does not apply: no multiplicative-weight generating form. (ii) Frame (B)'s sign is prime-derived (Λ ≥ 0) and survives, but it is a sign for an upper bound on −Re ζ′/ζ combinations, not for R, so it is outside the pattern's scope, as M0 §7 said. The growth input carries no sign. Frame (A)'s kept positivity is the completion's ("carries no prime"). Neither refutes the pattern |
| 7 | Unreviewed. bb to check §2.1, Lemma V3-1, §4.3's quantifier statement and §4.4's AM1 |

**Gate (V3): NO.** Early stop (a), proved cap: "with growth input in place of (Iso), frame (A)'s detection inequality cannot be
closed (prime side vacuous at window scale, on-line term unchanged, companions not controllable by any growth consequence read);
VK is recovered only in frame (B) at scale Φ(T)."

**Proposed record sentence (for the lead; not applied).**
> RK-4 V3: growth for ζ itself (Ford 2002, B = 4.45), put in place of (Iso), gives the window frame nothing:
> - its exponential-sum content is vacuous at prime lengths log N ≤ 6.70(log T)^{2/3};
> - the on-line cost is already the true zero mass;
> - growth's only zero-free output, the VK region, is 40× to 4000× narrower than the companion band the window detector must clear,
>   while its local counts are ≥ 3.75 per disc against a need of 0 (one detector) or ≤ 6 (dual order).
>
> The classical frame with the same input re-derives VK, c_∞ = 0.0138B^{−2/3} (Ford: 0.0551B^{−2/3}), by dropping every companion
> through Re cot ≥ 0. Zero-dropping costs scale Φ(T) ≍ (log T)^{2/3}(log log T)^{1/3}, which is M-X with growth in place of Hadamard.

## 8. OPEN

1. **∃∀ barrier** over 𝒟 with growth-admissible configurations. This is V1(a)'s. V3 shows per-detector cancellation and supply
   failure only.
2. **The per-disc race at long L.** It tends to 1.475 with V1's Q = 4, a constant factor. The decisive gap is the O(1) height
   bandwidth of the two-bump (band.out). A detector family with height bandwidth ≍ R would turn this into a constant-factor race.
   - FROM MEMORY (SKETCH, not proved class-free; bb V-1's caution applies): narrowing the bandwidth to 1/L forces φe^{ηx} to be
     spread over [−L, L], which forfeits the e^{ηL} gain.
   - All claims are stated for the two-bump class 𝒟.
3. **Littlewood-lemma box count with growth** (expected ≍ Φ(T)): SKETCH only. I used the disc cover of Ford Lemma 4.2 instead.
4. **The right-of-target exclusion without VK.** A finite-height extremal argument replacing Ford's "M > 0" was not examined.
5. **Sharper C-VK.** Ford's compact kernel (Lemmas 4.5–7.1) gives 0.05507, but it needs (6.1), the extremal device. Not attempted:
   calibration needs only the shape.
6. **Lemma 3.4's implicit bound at heights 1 ≤ |y| < 3** (needed by Ford's (3.1) with X = A) is accepted as part of the CITED-READ
   Lemma 4.1. Not re-checked.

## 9. Files (rk4/V3/; md5, first 8 characters)

- PREREG.md 65fb603e; PREREG_AMEND.md 27b12cb7 (both unedited).
- MEMO_d0b9c37a.md (rev 0, pre-edit copy).
- MEMO_be905567.md (rev 1, pre-edit copy).
- v3_run.py f99cece5 (rev 2: cosh fix, qtest stage, eps_root guards, docstring; pre-edit copy v3_run_4de70306.py = rev 1; rev 0 was 65651dd3), stages cvk, side, comp, long and dh. It imports M/m0_run.py and M/m0_lib.py read-only, with bytecode
  writing disabled.
  - The comp stage was re-run once, after a meaningless admissibility field was removed from the json; the numbers are unchanged.
- v3_band.py 72f137a3.
- out/ (rev 2): cvk.out cb1dc9ed / .json deb30aea (unchanged); side.out d3e0e390 / .json d5cc7b9d; comp.out 67ae2225 / .json c0ab08aa; long.out
  034139f9 / .json d5857740; dh.out 92bd8287 / .json 2a870d89; band.out d55ac4c6 / .json 7b5203bd; qtest.out 47de7602 / .json f5c4c417;
  m0_libtest.out 540a13c3; DONE files for each stage. The rev-1 outputs of side, comp, long and band are kept in out/rev1/ (computed with the
  wrong I_s; VOID per bb).
- Environment: python-flint 0.9.0, prec 160, BLAS/OMP/MKL threads 1, a single process. Total about 20 CPU-s. No process left running.

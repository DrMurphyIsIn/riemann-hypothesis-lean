# LY-1 / B: Lee-Yang and Hermite-Biehler on the prime torus (computations), 2026-10-13

**Summary (6 lines)**
1. The torus-wide HB / Lee-Yang inequality for ζ's lift is FALSE for every N ≥ 3 at every height. COMPUTED to N = 60, PROVED by elementary means (agrees with A's Thm B). The failure strip is (1/2, σ_max(N)), with σ_max(3) = 0.788, σ_max(19) ≥ 1.007, and σ_max(60) ≥ 1.015.
2. The Euler product's only torus-wide effect is to lower σ_max. ζ's value is ≈ 1.0, against 1.31–1.34 for ±1 non-multiplicative coefficients. The strip never closes. Every completely multiplicative unimodular twist is EXACTLY torus-equivalent to ζ (PROVED; the numbers agree).
3. The separation that does exist lives on the line, in the approximation regime N ≈ √(t/2π). ζ_N has 1.4% off-line zeros (0.6% at T = 10⁶), L(χ₄) and L(χ₅) have 0.7–1%, and DH has 8%. A torus-equivalent fake has 21%, and random ±1 coefficients have 31%. For fixed N, where the line fills the torus, ζ and the fakes coincide (12.0% vs 11.5–11.6%).
4. So what separates ζ is the POSITION of a short Kronecker segment relative to the archimedean coordinate. No torus-wide (translation-invariant) inequality can see it. Every off-line zero of ζ_N in the regime sits at a close pair of ζ zeros (40/40 checked), so these are truncation artefacts.
5. Function fields (iii): the GM-type split is exact there, and its HB test never passes an off-circle polynomial (0 of 7,928), passes about 75% of the RH-satisfying ones, and fails the on-circle fake FK3. But the "torus" there is one-dimensional, so this sanity baseline has no multivariate content.
6. Heat (iv): the coupling e^{(t/4)log²n} is a rank-one ferromagnetic coupling J_pq ∝ t log p log q. For t > 0 it makes torus-wide HB TRUE for x ≥ X_tor(t,y) ≈ exp(5–9/t) (t = y = 0.2: x ≥ 2·10¹³). There is no feature at t = Λ-bound = 0.2812. Gate-0 input: **NO-GO for torus-wide Lee-Yang; the live object is the curve, i.e. RH itself.**

conjecture1_proved = False. Scripts and outputs are in `B/` and `B/out/`. Every number below is reproducible by the named script.
Labels: PROVED (argument given here), COMPUTED (script), CITED (literature, read status as stated), CONJECTURED.

---

## 0. Conventions and the plan's "structure" section, re-derived

- **Conventions.** s = 1/2 + ix, x = t + iy, z_p = p^{-ix}. Then |z_p| = p^{Im x} = p^{1/2-σ}. Truncation: A_N(s) = Σ_{n≤N} a_n n^{-s}. The lift is A_N(z) = Σ a_n n^{-1/2} z^{α(n)}.
- **FE factors.** X(s) = (q/π)^{1/2-s} Γ((1-s+a)/2)/Γ((s+a)/2), checked against mpmath to about 2e-15 for ζ, χ₄, χ₅ and DH (DH has q = 5, a = 1, root number 1). COMPUTED (`common.py`, check in the session log).
- **DH.** a_n is periodic mod 5, with a = (1, κ, -κ, -1, 0) and κ = (√(10-2√5)-2)/(√5-1). |DH(0.808517+85.699348i)| = 6.5e-7. COMPUTED.

Plan items:

1. **Bohr lift: correct.** Minor: with z_p = p^{-ix} the line is x ↦ (e^{-i x log p}), so the direction is all-NEGATIVE in the e^{iℓx} convention. Only the common sign matters. PROVED.
2. **Lee-Yang / ACV: correct as a theorem, but it does not apply to ζ_N in prime coordinates.** In (z_p, u = χ), ζ_N = A(z) + u·A(1/z) is a Laurent polynomial. On the full polydisc it vanishes trivially: let z → 0 with u fixed small (PROVED, one line). Clearing denominators by z^D, with D_p = ⌊log N/log p⌋, gives z^{-D} = lcm(1..N)^{ix}, checked to 1e-11 (COMPUTED, `s1_structure.py`). The archimedean variable v = χ·lcm^{ix} then has frequency log(t/2π) − log lcm(1..N). In the regime that frequency is −0.875 at N = 5 and −28.8 at N = 40. It has the WRONG sign for N ≥ 5, so there is no same-sign polynomial representation in prime coordinates. The only meaningful multivariate test is therefore on the radius-coupled slice tori: |z_p| = p^{-δ}, |u| = |X| ≈ (t/2π)^{-δ}, all phases free. That is what is tested below. A reaches the same conclusion (map §1).
3. **Archimedean coordinate: VERIFIED.** |χ(σ+it)|/(t/2π)^{1/2-σ} = 1 + O(1/t): 1.0000016 at t = 50 and 1.00000000 at t ≥ 5000. d/dt arg χ(1/2+it) = −log(t/2π): −8.98190122 vs −8.98190122 at t = 5·10⁴. So χ behaves locally as z_Q = Q^{-ix} with Q = t/2π, with the SAME orientation as the primes. COMPUTED (`s1_structure.py`). The GM form ζ_N = Σn^{-s} + χ(s)Σn^{s-1} is CITED (IMRN 2013; A read only the abstract).
4. **Correction 4: agree, and sharpen.** The truncation A_N is not a product: the hyperbolic cross n ≤ N is not a box. So the Euler product's non-vanishing does not transfer. A_N vanishes on slice tori up to σ_max(N) > 1 (T2).
5. **Heat = ferromagnetic coupling: VERIFIED in the multivariate form** (§6). The reading "Λ ≤ 0.2812 says Lee-Yang at coupling 0.28" is a restatement, and the torus computation sees nothing at 0.2812. The best published bound is Λ ≤ 0.22 (Polymath15, CITED via A); Platt–Trudgian's 0.2 is UNVERIFIED.
6. **Regime: confirmed, and it is the crux** (§3). In a regime window, t ∈ [2πN², 2π(N+1)²], the line has length about 4πN. Kronecker density in T^{π(N)} needs length about ε^{-π(N)}. So the line sees a vanishing part of the torus (heuristic, CONJECTURED as stated). The data in §3 shows that position matters exactly there.

## 1. (i) Torus-wide HB for ζ's lift

**The inequality.** Write s = 1/2 + δ + it. Torus-wide HB on the δ-slice says

  sup_φ R < 1,  where R(δ, φ) = Q^{-δ} · |Σ a_n n^{-1/2+δ} e^{-iφ·α(n)}| / |Σ a_n n^{-1/2-δ} e^{iφ·α(n)}|.

Holding for all δ > 0, it implies that all zeros of the GM truncation lie on the line, at every height where the Kronecker line is dense. It fails, with sup = ∞, whenever A_N has a zero on the δ-slice. So the failure strip is (1/2, σ_max(N)). PROVED; this is A's Thm B.

**σ_max(N).** It is computed by multi-start L-BFGS minimisation of |A_N|² over T^{π(N)} plus bisection in σ (`s2_torus_zeros.py`). A found zero is certified by |A| < 1e-9, so the values are LOWER bounds. One cross-check: ζ and rand_cm are equal by theorem, yet at N = 60 the two runs give 1.015 vs 0.999. That puts the optimiser's miss at about 0.02 when k = 17.

- N = 3 reproduces the triangle edge 0.78788 (A: 0.7878849).
- N = 19 is the first N with σ_max > 1. This matches Spira's classical N = 19 for zeros of the partial sums in σ > 1 (CITED from memory, UNVERIFIED).
- The "triangle" bound σ_tri(N), the root of Σ_{n≥2}|a_n|n^{-σ} = 1, is Gonek–Ledoan's β_N for ζ. Its values: 1.08 (N=4), 1.50 (N=10), 1.61 (N=20), 1.68 (N=60). It overshoots σ_max for ζ by about 0.6, because composite phases are tied to prime phases. For random non-multiplicative signs, σ_max comes much closer to σ_tri.

**T2 (COMPUTED).** σ_max(N), the sup σ with a zero on the slice. Random families are mean [min, max] over 5 seeds. "none" or 0.500 means no zero with σ > 1/2.

| N | π(N) | ζ (= rand_cm) | χ₄ | χ₅ | DH | rand ±1 | rand ±1, (n,5)=1 | rand, \|a_n\| = DH's |
|---|---|---|---|---|---|---|---|---|
| 2 | 1 | none | none | none | none | none | none | none |
| 3 | 2 | 0.788 | none | 0.788 | none | 0.788 | 0.788 | none |
| 4 | 2 | 0.626 | none | 0.626 | none | 0.991 [0.626, 1.082] | 0.991 [0.626, 1.082] | none |
| 5 | 3 | 0.891 | 0.518 | 0.626 | none | 1.166 [0.891, 1.235] | 0.991 [0.626, 1.082] | none |
| 8 | 4 | 0.920 | 0.729 | 0.745 | 0.683 | 1.209 [1.065, 1.436] | 1.050 [0.913, 1.346] | 0.599 [0.540, 0.773] |
| 10 | 4 | 0.901 | 0.634 | 0.721 | 0.819 | 1.247 [1.096, 1.431] | 1.076 [0.898, 1.298] | 0.679 [0.567, 0.736] |
| 15 | 6 | 0.992 | 0.795 | 0.863 | 0.955 | 1.286 [1.187, 1.418] | 1.161 [1.011, 1.305] | 0.842 [0.816, 0.869] |
| 19 | 8 | 1.007 | 0.888 | 0.927 | 0.949 | 1.314 [1.257, 1.443] | 1.206 [1.119, 1.340] | 0.866 [0.839, 0.885] |
| 30 | 10 | 1.006 | 0.890 | 0.922 | 0.993 | 1.313 [1.250, 1.394] | 1.203 [1.109, 1.284] | 0.918 [0.870, 0.973] |
| 42 | 13 | 1.021 | 0.928 | 0.943 | 1.031 | 1.328 [1.274, 1.407] | 1.231 [1.168, 1.303] | 0.964 [0.912, 1.008] |
| 60 | 17 | 1.015 | 0.950 | 0.963 | 1.047 | 1.343 [1.292, 1.415] | 1.247 [1.178, 1.314] | 0.995 [0.951, 1.037] |

Full table: `out/tables.md` and `out/s2_torus_zeros.json`.

Readings:
- (a) For every family the torus-wide HB fails from N = 3, or as soon as the family's support allows it. That holds for any height, so in particular for N ≈ √(t/2π).
- (b) Multiplicativity lowers σ_max. Compare ζ at about 1.0 with random ±1 at about 1.33 (|a_n| = 1 in both), and χ₅ at 0.96 with matched random signs on (n,5) = 1 at 1.25. The gap is about 0.3 at every N ≥ 8. This is the quantitative "Euler-product effect" on the torus.
- (c) The effect is not a closing of the strip: σ_max(ζ) → ≥ 1, as Montgomery's 1 + (4/π−1) log log N/log N predicts (CITED via A).
- (d) DH sits between the L-functions and random signs. Its |a_n|-matched random control is lower than DH itself, because its κ-weighted terms are small.

**Where the torus-wide HB does hold.**
- It holds for N = 2 at every height Q ≳ 2 (PROVED by hand: the ratio is (1+2^{δ-1/2})/(1+2^{-δ-1/2})·Q^{-δ} at φ = 0).
- For N ≥ 3 it holds only on σ > σ_HB(N, Q) ≥ σ_max(N).
- T5 records sup_torus R at δ = 0.3: finite only for N = 3 (30.3, still > 1) and for χ₅ at N ≤ 10. sup_torus R < 1 occurs only for DH at N = 3, 5, whose truncations are dominated by a₁ = 1.

**T5 (COMPUTED, `s4_hb_torus_vs_line.py`).** Bad fraction P[R ≥ 1] under Haar measure on the torus vs uniformly along the actual line in the regime window, at Q = t/2π. The fractions are 3–8% for every family and indistinguishable between ζ and the controls. Haar ≈ line for this statistic. Example at N = 40, δ = 0.02:

| family | Haar | line |
|---|---|---|
| ζ | 0.081 | 0.075 |
| rand_cm | 0.079 | 0.082 |
| χ₅ | 0.066 | 0.063 |
| DH | 0.042 | 0.030 |
| rand ±1 | 0.072 | 0.071 |

So HB with E = A_N fails on about 7% of the line slice near the line, while only about 1% of zeros leave the line. It is far from necessary.

## 2. (ii) Controls and the twist theorem

**PROVED (twist invariance; also A's Cor. D).** Let a_n = f(n) with f completely multiplicative and |f(p)| = 1. Then the lift is A_ζ(f(p)z_p), a rotation of the torus. Every torus-wide quantity (σ_max, sup R, Haar bad fractions, at any coupled radius) coincides with ζ's, with the archimedean coordinate unrotated. COMPUTED agreement:
- σ_max(ζ) = σ_max(rand_cm) to 1e-5 for all N ≤ 54;
- T5 rows for ζ and rand_cm agree within Monte-Carlo noise;
- χ₅ = ζ on the torus at N = 3, 4.

So **no torus-wide inequality can separate ζ from L(s,χ) or from a random multiplicative fake carrying ζ's FE.** The Euler product is visible on the torus only as "multiplicative vs not", and only through σ_max.

## 3. On the line: where the separation actually is

**T3 (COMPUTED, `s3_line_zeros.py`, argument principle on [−2,3]×window minus sign changes of the real Z-form).** The GM symmetrisation is A_N + X·A_N(1−s). The regime is N = ⌊√(qt/2π)⌋, with N = 2..40 (t up to about 10⁴ for ζ).

| family | FE paired with | zeros | off-line | off-line % | max β |
|---|---|---|---|---|---|
| ζ | own | 10802 | 152 | 1.41 | 0.702 |
| L(χ₄) | own | 2700 | 26 | 0.96 | 0.632 |
| L(χ₅) | own | 2164 | 14 | 0.65 | 0.710 |
| DH | own | 2159 | 172 | 7.97 | 0.882 |
| rand_cm (twist of ζ) | ζ's (fake) | 10802 | 2242 | 20.76 | 1.061 |
| rand ±1 (4 seeds) | ζ's (fake) | 43209 | 13190 | 30.53 | 1.560 |
| rand ±1 on (n,5)=1 (4 seeds) | χ₅'s (fake) | 8639 | 2399 | 27.77 | 1.320 |
| rand, \|a_n\| = DH's (4 seeds) | DH's (fake) | 8638 | 1128 | 13.06 | 1.051 |

**Higher in the regime (COMPUTED, `s8_regime_highT.py`).** All off-line zeros at T = 10⁴ and 10⁶ have β ≤ 0.562. The rate falls with T, consistent with the O(t^{-1/4}) truncation error. Short windows, so it is small-sample.

| T = t/2π | N | window | zeros | off-line | off-line % |
|---|---|---|---|---|---|
| 10⁴ | 100 | 500 | 734 | 6 | 0.82 |
| 10⁶ | 1000 | 300 | 660 | 4 | 0.61 |
| 10⁸ | 10⁴ | 100 | 294 | 0 | 0.00 |

**The off-line ζ_N zeros are close-pair artefacts.** All 40 off-line zeros sampled (N = 5..40) were re-found by mpmath findroot at 40 digits, with |ζ_N| < 5e-37. Every one sits between two true ζ zeros at gap 0.04–0.34 × the mean spacing. Example: 0.5765 + 7005.084i, between ζ zeros 7005.063 and 7005.101 (gap 0.042 × mean). The GM truncation error O(t^{-1/4}) splits Lehmer-type pairs off the line. COMPUTED (`s3_verify.py`, `out/s3_verify.json`).

**T4 (fixed N, ζ only, `s3_line_zeros.py B`).** The line is dense in the torus here.

| N | t ∈ [10, 1010] | [1010, 5010] | [5010, 20010] | max β, last 5 windows |
|---|---|---|---|---|
| 3 | 11.6% | 9.7% | 8.6% | 0.842 (→ 0.788 as t → ∞, Rouché) |
| 5 | 16.7% | 13.1% | 12.2% | 0.931 |
| 10 | 13.9% | 16.0% | 13.9% | 0.889 |

The slow decline is consistent with GM's "100% on the line for fixed N" (CITED via A). Infinitely many off-line zeros for each fixed N ≥ 3 is PROVED (A; Kronecker + Rouché) and COMPUTED here: hundreds per 10⁴ of height.

**The decisive control (COMPUTED, `s3c_fixedN_equivalence.py`).** Fixed N, t ∈ [10010, 16010].

| N | f(p) signs | off-line % |
|---|---|---|
| 5 | ζ | 12.0% |
| 5 | (−,+,+) | 11.5% |
| 5 | (+,−,−) | 11.6% |
| 10 | ζ | 12.9% |
| 10 | three twists | 13.9–14.4% |

With fixed N, ζ is just one point of its twist class, as the twist theorem and ergodicity predict. In the regime, ζ has 1.4% against 20.8% for its twist. **ζ's special behaviour is a property of where a short Kronecker segment sits relative to the archimedean phase. It is NOT a torus-wide property.** COMPUTED. The interpretation is CONJECTURED, but it is forced by the twist theorem plus these numbers.

Off-line rates also rank genuine L-functions (0.7–1.4%) < DH (8%) < FE-mismatched fakes (13–31%). Within FE-consistent objects, the Euler product helps by about 6–10×. That too is a line statement, not a torus statement.

## 4. Euler-product lift (A's B2, B3; `s5_euler_lift.py`, `s9_euler_model.py`)

The model is Z_X = E_X(s) + X(s)E_X(1−s), with E_X = ∏_{p≤X}(1−p^{-s})^{-1}.

**Torus-wide sup factorises (PROVED; A's Thm C).** sup_φ R = Q^{-δ} ∏_p (1−p^{-1/2-δ})/(1−p^{-1/2+δ}) for δ < 1/2, and ∞ for δ ≥ 1/2. The factor 1 − p^{δ-1/2} → 0 as δ → 1/2. So the full-strip torus-wide HB fails at EVERY height for EVERY X; A's t*_X = ∞. What survives is a strip 1/2 < σ < 1/2 + y_c above the height Q_X(y_c) = sup_{y≤y_c} m_y^{-1/y}.

| X | log₁₀ exp(S_X) | y_c = 0.05 | 0.10 | 0.25 | 0.40 | 0.49 |
|---|---|---|---|---|---|---|
| 2 | 1.45 | 1.46 | 1.48 | 1.62 | 2.10 | 3.79 |
| 10 | 4.91 | 4.94 | 5.01 | 5.60 | 7.51 | 14.25 |
| 100 | 17.60 | 17.74 | 18.17 | 21.75 | 33.49 | 75.51 |
| 10³ | 56.11 | 56.92 | 59.45 | 80.92 | 155.21 | 434.13 |
| 10⁴ | 175.95 | 180.41 | 194.35 | 319.82 | 806.19 | 2802.09 |
| 10⁶ | 1740.68 | 1847.84 | 2195.66 | 6087.17 | 28367.68 | 148149.73 |

The columns from y_c = 0.05 on give log₁₀ Q_X(y_c). The sup is approached at y → 0 only for small y_c. Near the line, Q > exp(S_X) is needed, i.e. X ≲ (log Q)²/16.

**On the line (COMPUTED, `s5`, `s9`).** The holomorphic Euler model is a poor ζ-model.

The table counts off-line zeros in the right half only.

| X | t ∈ [100, 1100] | t ∈ [10⁴, +200] | t ∈ [10⁸, +40] |
|---|---|---|---|
| on-line (all X) | 701 | 235–236 | 104–106 |
| 2 | 110 | 22 | 4 |
| 3 | 285 | 57 | 10 |
| 5 | 541 | 108 | 14 |
| 7 | 851 | 169 | 18 |
| 11 | 1232 | 245 | 23 |
| 30 | 3588 | 709 | 61 |
| 100 | 12217 | 2327 | 170 |

- Nearly all of these zeros have β ∈ [0.75, 1.19] and sit within 0.05 (median) of the pole ordinates 2πk/log p of E_X(1−s) on σ = 1. At t = 10⁸ they are at β = 1.000 and distance 0.000: pole shadows.
- A's aligned-phase check (Q2) has only 3 zeros with β < 0.75 (X = 2, and X = 100 twice). For none of them does S(γ) > log Q. That is too few to test the prediction; recorded as untested.
- On-line counts are the same for every X, because the sign changes are governed by the phase of χ.
- So Q1 must exclude a neighbourhood of σ = 1 at every height, and the near-line strip is what Theorem C gives.

### 4b. Lead's (a)–(c) on the holomorphic Euler model (`s10`, `s11`, `s12`; all COMPUTED unless labelled)

**(b) RH above an explicit height: NO, at no height, for every X ≥ 2. The failure is near σ = 1.**
- Every pole ordinate s = 1 + 2πik/log p of E_X(1−s) carries a zero of Z_X next to it.
- Newton from each pole found a zero next to every pole in nearly all windows:

| X | t ≈ 10³ | t ≈ 10⁵ | t ≈ 10⁷ | β range |
|---|---|---|---|---|
| 2 | 2/2 | 2/2 | 2/2 | 0.95–1.08 |
| 7 | 17/17 | 18/18 | 18/18 | 0.95–1.08 |
| 30 | 68/72 | 70/73 | 73/73 | 0.95–1.08 |

- The four X = 30 misses are Newton failures at these windows' resolution; no counterexample was found.
- β → 1 as t grows.
- 40-digit check: W_2 = (1−2^{s−1}) + χ(1−2^{−s}) vanishes at 1.00021378 + 9999999.99255i, with |W_2| = 4e-37.
- Rouché gives this for every pole once |χ| is small (PROVED in outline: near the pole, χE_X(1−s) ≈ χ·c/(s−s₀) takes every large value). So the holomorphic Euler model has infinitely many off-line zeros at every height, about (t/2π)Σ_{p≤X} log p of them up to t.

**What does hold (PROVED, Theorem C + Lemma A):** RH in the strip 1/2 < σ < 1/2 + y_c above 2πQ_X(y_c). The numerics agree with this. Zeros with 0.501 < β < 0.9, t ∈ [20, 10⁵], against the proved y_c = 0.4 height:

| X | zeros | highest window starts at t ≈ | proved height |
|---|---|---|---|
| 2 | 7 | 720 | 794 |
| 3 | 47 | 66,270 | 7.1e4 |
| 5 | 95 | 99,570 | 4.3e6 |
| 7 | 199 | 99,570 | 2.0e8 |
| 11 | 352 | 99,070 | 7.1e9 |

No zero lies above its proved height. For X ≥ 5 the zeros continue to the edge of the scan, as the far larger proved heights allow.

**(a) The actual line vs the worst phase.** At δ = 0.01, in windows of length 500 at Q = 10²–10⁸, with log R measured in units of δ:

| X | gap = torus_sup − line_max |
|---|---|
| 3 | ≈ 0 (the line reaches the worst phase) |
| 7 | 0.5–3.5 |
| 30 | 6–11 |
| 100 | 22–28 |
| 1000 | 99–113 |

- torus_sup ≈ S_X − log Q.
- line_max stays at the extreme-value scale of the prime sum. At X = 1000 it is 7–12 across Q = 10²–10⁸, while torus_sup is about 110–124.
- So the line's near-line HB threshold sits far below the torus threshold:

| X | line good by Q ≈ | torus needs Q ≈ |
|---|---|---|
| 30 | 10⁶ | 10^9.6 |
| 100 | 10⁸ | 10^17.6 |
| 1000 | still bad at 10⁸ (bad fraction 0.4%) | 10⁵⁶ |

- CONJECTURED: the line threshold scales like the extreme values of Σ_{p≤X} log p·p^{−1/2}cos(t log p) over the window, not like S_X ~ 4√X. Over unbounded t, Kronecker brings the line arbitrarily close to the worst phase, but by then log Q has grown.

**(c) Controls through the same line measure (`s11`).**
- ζ, the three ±1 multiplicative twists, L(χ₄) and L(χ₅) are statistically indistinguishable: same gaps, same line_max scale, same bad fractions.
- DH is different. Its two-product model vanishes on the near-line slice, so line_max is 88–295 and torus_sup is effectively ∞.

**Controls paragraph (zeros of the Euler model in 0.501 < β < 0.9, windows of length 500 at Q = qt/2π, `s12`).** In the Euler model, ζ, L(χ₄), L(χ₅) and the random multiplicative controls all thin out with height. DH does not.

| X | family | Q = 10² | Q = 10⁴ | Q = 10⁶ |
|---|---|---|---|---|
| 30 | ζ | 23 | 2 | 2 |
| 30 | L(χ₄) | 12 | 5 | 0 |
| 30 | L(χ₅) | 15 | 6 | 0 |
| 30 | ±1 twists carrying ζ's FE (3 seeds) | 54–74 | 14–17 | 2–5 |
| 30 | DH | 40 | 30 | 28 |
| 7 | ζ, twists, L(χ₄), L(χ₅) | 1–18 | 0–2 | 0 |
| 7 | DH | 13 | 10 | 15 |

- This is the expected Euler-product effect: one Euler product is zero-free in σ > 1/2 on the torus, so its off-line zeros die out once |χ| is small (Theorem C). DH's two-product combination has zeros on the slice tori (`s5` (c)), and the line keeps hitting them.
- The twists sit above ζ at low height because they carry a mismatched FE.
- This separation is again "single Euler product vs not". It is twist-blind (ζ ≈ L(χ) ≈ multiplicative fakes), as Corollary D requires.

## 5. (iii) Function-field control (`s6_funcfield.py`)

Write p(w) = P_C(q^{-1/2}w). The GM split is p = a + w^{2g}a(1/w), with a the first half of the coefficients and the middle one halved. It is EXACT here: the "approximate FE" with N = half the degree has no remainder. HB on |w| < 1 holds iff a has no zeros in the open disc (max principle; PROVED). HB ⇒ RH. Cohn's criterion (p' has all zeros in the closed disc) is ⇔ RH for self-inversive p (CITED, classical).

| object | root moduli \|w\| | RH | GM-HB | Cohn |
|---|---|---|---|---|
| G2F5, y² = x⁵+x³+3x+2 / F₅ | 1, 1, 1, 1 | yes | yes (min \|root a\| = 1.195) | yes |
| FK1 (g1, q2) | 0.707, 1.414 | no | no | no |
| FK2 (g2, q3) | 0.595², 1.681² | no | no | no |
| FK3 (g2, q2, on-circle, N₁ < 0) | 1 (double) | yes | **no** (0.707) | yes |
| FK4 (s3 fake, β = 0.85) | 0.569², 1.757² | no | no | no |

All integer genus-2 FE polynomials for q ∈ {2,3,4,5,7,9,11}:
- GM-HB holds for 72–77% of the RH ones;
- GM-HB holds for 0 of 7,928 off-circle ones.

For g = 1, GM-HB ⇔ |a| ≤ 2√q ⇔ RH (PROVED).

So the HB test separates curves from off-circle fakes, as the theorem requires. It also rejects the on-circle fake FK3, but as a sufficient-only test it rejects about 25% of genuine RH polynomials too, so that rejection is not evidence of anything.

The structural lesson is CITED via A, and agrees with this computation. Over F_q, log N𝔭 ∈ ℤ·log q, so the "torus" is one-dimensional and the Kronecker line is a closed subgroup. Position and torus coincide, and the torus statement is RH. Over ℚ they come apart (§3). The function-field baseline therefore cannot calibrate a multivariate torus statement.

## 6. (iv) Heat coupling (`s7_heat.py`, `s7b_heat_largex.py`, `s7c_heat_regime_zeros.py`)

**Implementation.** This is Polymath15's effective approximation H_t ≈ (A+B)/8, ported from `A/dbn_upper_bound` (mputility.Ht_Effective).
- It agrees with that code to 1e-13.
- At t = 0 it agrees with ξ/8 up to the Riemann–Siegel remainder: |f−ξ|/scale = 0.15, 0.10, 0.06, 0.06 at x = 300, 10³, 3·10³, 10⁴. That is below (x/2)^{-1/4}, as expected.

**Multivariate form (PROVED, algebra).** The heat multiplier on the n-th term is b_n = e^{(t/4)log²n} = exp((t/4)(Σ_p α_p log p)²). In the lift it is a rank-one (Curie–Weiss) ferromagnetic pair coupling J_pq = (t/2) log p log q between the prime "spins" α_p. It equals e^{−(t/4)D²}-type action with D = Σ log p · z_p∂_p, the generator of the Kronecker flow. So the coupling acts only along the line direction.

Together with the shift (t/2)α(s) in the exponent, the effective abscissa of the n-th term rises by about (t/4)log N.

**Torus-wide HB at t > 0 (COMPUTED, triangle bound, i.e. sup over all phases).** With y > 0, B is the dominant part. The condition is |A0/B0|·Σ|n^{-w_A}| < 1 − Σ_{n≥2}|n^{-w_B}|. The smallest X beyond which it holds (x-grid to 10⁶⁰; mpmath for the O(x)-cancelling Γ ratio):

| t | y = 0.05 | 0.10 | 0.20 | 0.30 | t·ln X |
|---|---|---|---|---|---|
| 0 | never | never | never | never | |
| 0.02 | > 10⁶⁰ | > 10⁶⁰ | > 10⁶⁰ | > 10⁶⁰ | |
| 0.05 | 1.7e47 | 6.3e43 | 5.0e41 | 9.6e39 | 4.6–5.4 |
| 0.10 | 9.4e27 | 3.5e24 | 4.3e22 | 3.1e21 | 5.0–6.4 |
| 0.20 | 3.1e17 | 1.0e15 | 2.0e13 | 3.4e12 | 5.8–8.1 |
| 0.2812 | 1.1e14 | 9.1e11 | 4.2e10 | 7.3e9 | 6.4–9.1 |

Readings:
- At t = 0, torus-wide HB never holds (consistent with §1).
- For t > 0 it holds for x ≥ X_tor ≈ exp(C/t), with C ≈ 5–9.
- Combined with de Bruijn's lemma this is Polymath15's architecture: Λ ≤ t + y²/2 once H_t has no zeros with Im ≥ y in x < X_tor. Unmollified, t = y = 0.2 needs x < 2·10¹³; Polymath15 used Euler mollifiers to cut this down (CITED via A).
- **No threshold at Λ.** X_tor(t,y) is smooth and monotone in t through 0.2812. The "Lee-Yang at coupling 0.28" reading has no torus content beyond the restatement (CONJECTURED, supported by the table; A expected the same).

**On the line in the regime (COMPUTED, `s7c`).** These are non-real zeros of A + B in |Im z| < 1, over the windows N = 3..30, 5619 zeros in total:

| t | non-real zeros | share |
|---|---|---|
| 0 | 76 | 1.35% |
| 0.02 | 28 | 0.50% |
| 0.05 | 4 | 0.07% |
| 0.10 | 0 | 0 |
| 0.20 | 0 | 0 |

The t = 0 count reproduces T3's 1.4% for the GM truncation (same main terms). A small heat time removes all the close-pair artefacts on the line at these heights, long before the torus-wide inequality holds (X_tor ≈ 10²⁷ at t = 0.1). This is the Ki–Kim–Lee / de Bruijn mechanism: zeros attract along the line (CITED via A). It does not bear on the Euler-model questions (a)–(c) below, except that it again works on the line, not torus-wide.

## 7. Finite N vs N → ∞

Finite-N facts (COMPUTED or PROVED here):
- torus-wide HB fails for N ≥ 3, with strip (1/2, σ_max(N)) and σ_max(N) ≥ 1 for N ≥ 19;
- twist invariance;
- line rates in the regime;
- fixed-N equivalence of ζ and its twists;
- the close-pair origin of regime artefacts;
- the Euler-lift strip heights;
- function-field separation;
- X_tor(t, y).

What N → ∞ would need: as N → ∞, σ_max(N) → ≥ 1 (Montgomery), and for the Euler lift m_y → 0 for every y < 1/2 (A, Thm C). So no torus-wide statement survives the limit at t = 0. Any route must use the curve, the specific Kronecker segment, and its alignment with the archimedean phase. A statement of that kind, uniform in N, is RH-equivalent (Bagchi's strong recurrence, CITED via A). A reformulation is not progress.

## 8. Gate-0 input (for the lead)

- GO criterion: a torus-wide or near-torus-wide property that holds for ζ in the regime and fails for DH and random controls. It is **not met**.
  - Torus-wide HB fails for ζ (T2).
  - Measure-wise ("near-torus-wide", Haar bad fraction) it does not separate ζ from controls (T5).
  - By the twist theorem it cannot separate ζ from L-functions or from multiplicative fakes.
- What does separate is a line property in the regime (T3, s3c). That is real and quantified, but it is position-sensitive by construction.
- Still-open computational items that are not torus-wide (from A's Q1/Q2):
  - RH for the holomorphic Euler model above an explicit height in a strip: §4 says it is false near σ = 1 at every height, so Q1 must be restricted to 1/2 < σ < 1/2 + y_c;
  - extreme-value control of the aligned prime sum.

## Files

All under `the internal tree/ly1/B/`.

| script | what it does |
|---|---|
| `common.py` | families, FE factors, lift |
| `s1_structure.py` | plan §3 checks |
| `s2_torus_zeros.py` | T2 |
| `zerocount.py` | argument principle and sign changes |
| `s3_line_zeros.py` (A / B) | T3 / T4 |
| `s3_verify.py` | 40-digit checks and close pairs |
| `s3c_fixedN_equivalence.py` | fixed-N twist control |
| `s4_hb_torus_vs_line.py` | T5 |
| `s5_euler_lift.py`, `s9_euler_model.py`, `s10_euler_rh_height.py`, `s11_line_vs_worst_phase.py`, `s12_euler_controls_zeros.py` | Euler lift and the lead's (a)–(c) |
| `s6_funcfield.py` | function-field control |
| `s7_heat.py`, `s7b_heat_largex.py`, `s7c_heat_regime_zeros.py` | heat |
| `s8_regime_highT.py` | regime at high T |
| `summarize.py` | builds `out/tables.md` |

Outputs are in `out/*.txt` and `out/*.json`.

# REVIEW_M1_S19: bb's check of M1 §19 ((C3): the S-growth law of the Sonin-remainder obstruction)

2026-11-02. **AI review by bb, NOT an operator read-back.**
- I re-derived (a) and (b) by hand.
- I read sl/sl_S.py and sl/sl_S2.py read-only, without running them.
- I computed with my own code in bb's scratch directory:
  - s19/bb_tail.py: the shift dictionary compared, memo against bump tail;
  - s19/bb_ratios.py: G_m for general rational m. It reproduces sl_S.out's G₂ and G_{3/2} at P = 3 exactly.
- No team file other than this one was written.

**Object.**
- M1/memo.md **a135e034b8840de812c0df3194614b5e**. It is a pure §19 append to memo_pre_s19_26188fd0.md (26188fd0 ✓).
- sl_S.py 7a792006 / .out 0a9b5622 ✓; sl_S2.py 9d585e40 / .out c2e52441 ✓.

## Verdict
- **(a) PROVED ✓.**
- **(b) The formula and the sign of the 2 | d branch are correct ✓.** The truncation claim is slightly overstated.
- **(c) The diagonal bookkeeping is right. The shift bookkeeping is NOT (R1), and the bookkeeping omits the other ratios
  (R2).** With both corrected, the "recedes like e^γ log P, fades like w_P²" law and the "Euler-truncation artefact" reading
  are **not supported** (R3).
- **(d)** The reduction is honest about the uniformity point, but needs two re-wordings (R3).

## (a) C(n/d) = w_P·μ(d)/φ(d)

- In the u(ry) normalisation, U_p = Σ_{j≥−1} c_jθ(p)^j has coefficient C_p(p^j) = c_j p^{j/2}. That is 1 − 1/p for j ≥ 0, and
  −p^{−1/2}·p^{−1/2} = −1/p for j = −1 ✓.
- The θ(p) commute. So U_S = ΠU_p has, at r = Π p^{j_p} (with every j_p ≥ −1, so r = n/d, d = Π_{j_p = −1} p squarefree,
  (n, d) = 1):
  C(r) = Π_{p|d}(−1/p)·Π_{p∤d}(1 − 1/p) = w_P·Π_{p|d}(−1/(p − 1)) = **w_P μ(d)/φ(d)** ✓.
- The expansion converges absolutely in operator norm: Σ_r |C(r)| r^{−1/2} = Π_p(p^{−1/2} + (1 − 1/p)/(1 − p^{−1/2})) < ∞ ✓.

## (b) The G₂ formula

- **d odd.** 2s = 2n/d is reduced, and C(2s) = C(s). That gives +w²/φ(d)² for each n ≤ Xd with (n, d) = 1 ✓.
- **d = 2d′ (d′ odd).** n is odd, 2s = n/d′, and C(s) = w·μ(2)μ(d′)/(φ(2)φ(d′)) = −C(2s). That gives **−**w²/φ(d′)² for each
  odd n ≤ 2d′X with (n, d′) = 1 ✓.
- So G₂ = w²Σ_{d′ odd}(N(d′, X) − N_odd(2d′, X))/φ(d′)², which is sl_S2's formula ✓. sl_S.py's branch is also right (the
  sign enters through μ(d)) ✓.
- **Single-prime check ✓.** G₁(10) = ¼(1 + 4) = 1.25 and G₂(10) = 4·¼ − ¼ = 0.75, as in the .out.
- **Truncation.** "Insensitive to D" is true for P ≤ 13 (identical to 4 digits). At P = 97, X = 20, G₂/w² moves
  10.24 → 10.42 (+1.7%) between D = 3·10³ and 3·10⁴. Say "converged to ≈ 2%".

## (c) The frequency law

**The diagonal, ~ c₀ + G₁(T): right.** On primitives, a diagonal pair at scale s contributes (ρ − 1)·bump_s, which is a kink
of width 1/s. At frequency T, every pair with s ≲ T gives a full kink, and the s ≳ T tail is weighted by (T/s)². So
diag ≈ c₀ + O(G₁(T)) ✓.

**R1 (required; load-bearing): the shift is NOT ~ T·G₂(T).**
- **The right dictionary.** A resonant pair (ms, s) is a bump of height 2C(ms)C(s) and width ~ 1/s at offset log m. It has no
  (ρ − 1) factor; that factor is what makes the diagonal a kink. Its contribution to the primitives' symbol at frequency T is
  T²·(1/s)·φ̂(T/s), and φ̂ (a sinc transform) is supported on s ≳ T. So:

  **shift(T) ≈ T²·H_m(T),  H_m(T) := Σ_{s ≳ T} C(ms)C(s)/s = T²∫_T^∞ dG_m(s)/s.**

- **Calibration at P = 2.** §17's log singularity B log(1/|u − a|) has a symbol of order T: its Fourier transform is ~ πB/T,
  times T². H₂ gives exactly this. bb_tail.py: T²H₂ = 1.5625, 3.125, 6.25 at T = 5, 10, 20, i.e. **0.3125·T**. The memo's
  T·G₂(T) = ¼T log₂ T gives 2.5, 7.5, 20, which is too large by log T.
- **Multi-prime** (bb_tail.py; d ≤ D = 300 for P = 13 and D = 100 for P = 31; S is the tail cutoff):

  | P | T | memo's T·G₂ | T²H₂ (S = 10², 10³, 10⁴) |
  |---|---|---|---|
  | 13 | 5 | 0.443 | 1.597, 2.043, 2.176 |
  | 13 | 10 | 2.295 | 4.404, 6.190, 6.719 |
  | 13 | 20 | 8.395 | 11.76, 18.90, 21.02 |
  | 31 | 5 | 0.203 | 1.119, 1.593, 1.796 |
  | 31 | 10 | 1.128 | 3.361, 5.258, 6.068 |
  | 31 | 20 | 4.915 | 9.558, 17.14, 20.38 |

  - In the linear regime (G₂ ≈ ½w²s up to some S_eff(P)), H₂ picks up w²/2·log(S_eff/T). It is still growing at S = 10⁴ for
    P = 31.
  - At fixed T the corrected shift is **≈ P-independent** from P = 13 to 31 (T = 10: 6.72 vs 6.07, and P = 31 is less
    converged). The memo's T·G₂ instead **halves** (2.30 → 1.13).
  - The diagonal G₁(T) ≈ 0.7w_P T changes only from 1.17 to 1.04 at T = 10. So shift/diagonal does **not** fall with P on
    this range, and T*(P) ≍ e^γ log P is not supported.
- **The memo also omits c₀.** Its "measured T·G₂/G₁" leaves out the c₀ (~ CC's 23) of its own diagonal "c₀ + G₁(T)". Here
  G₁(T) ≈ 1 ≪ c₀ for T ≤ 20.

**R2 (required; load-bearing): every ratio m in the window resonates, not only m = 2.**
- bb_ratios.py, G_m(X) at X = 10, 10², 10³, 10⁴:

  | P | m | log m | G_m(X) |
  |---|---|---|---|
  | 3 | 2 | 0.693 | 0.556, 1.889, 3.972, 6.722 (= sl_S.out ✓) |
  | 3 | 3/2 | 0.405 | −0.056, 0.722, 2.333, 4.722 (= sl_S.out ✓) |
  | 3 | 4/3 | 0.288 | −0.056, 0.667, 2.167, 4.167 |
  | 3 | 9/8 | 0.118 | −0.056, 0.278, 1.222, 3.167 |
  | 5 | 16/15 | 0.065 | −0.098, −0.142, 0.258, 2.107 |
  | 5 | 81/80 | 0.012 | 0.018, 0.000, −0.098, 0.622 |

- The P-smooth ratios accumulate at 1 as soon as S ⊇ {2, 3} (2^a/3^b). Each carries a growing resonance count, of the same
  order as G₂ at large X. Each is its own hypersingular shift at offset log m.
- By §17's two-packet argument, at the same SKETCH level as §19, **CC's explicit count would then fail on every window
  2L > log m_min**. That is arbitrarily small once S ⊇ {2, 3}, and below CC's own log 2.
- So adding primes **adds** obstructions at ever smaller offsets. Any S-growth law must take a maximum (or a coherent sum
  within ~1/T) over all m in the window, not m = 2 alone.

**R3 (required wording).** "The §17/18 obstruction is an EULER-TRUNCATION ARTEFACT … does NOT persist into the limit" is not
supported, given R1 and R2. Relabel it as an OPEN question: "does the obstruction fade as P → ∞?". The m = 2 coefficients do
fade pointwise (C ∝ w_P), but the corrected shift strength and the accumulating ratios point the other way on P ≤ 31.

## (d) The reduction to C3a/C3b

- **Correct.** W_p(f) stabilises once p > e^{2L}. So lim_P Tr(ϑ(f)S_{S_P}) exists **iff** lim_P ε_{S_P}(f) exists. Its
  positivity on f = g∗g* is then automatic. W = T_glob − E_glob is an identity at every P ✓. "Uniform count in the window is
  where RH-strength enters; must not be assumed" ✓, which is not overclaiming.
- **Re-word C3a.** It must ask whether the **full** ε_{S_P}(f) converges, not only its "REGULAR part". The singular parts are
  not shown to fade (R1–R3). Note also that U_{S_P}'s symbol Π_{p≤P} L_p(½ − it)/L_p(½ + it) has no limit on the critical line,
  so the limit is genuinely delicate.
- **"Either failing would locate RH's content precisely"** overclaims. A failure of C3a or C3b locates the obstruction of
  **this** route (fixed Λ = 1, Sonin compression, P → ∞), not RH's content. Say that.

## Nits (non-blocking)

- "The large-P regime is reached only for X ≤ 20" is correctly labelled. Add that the tail S_eff(P) is not reached either
  (bb_tail.py, S ≤ 10⁴).
- Fakes: agreed, not ζ-specific at this level.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

# HODGE-1 / D: design of a kernel-checked proof of the archimedean strip inequality (ARCH)

Agent `arch-ineq-design`, 2026-10-12. `conjecture1_proved = False`. No Lean was built and nothing was committed.

**Tags.**
- PROVED: the argument is written here.
- VERIFIED-NUMERICALLY: from a script in `D/src/`, with output in `D/out/`.
- ESTIMATE: a cost extrapolated from KWin/KWin2's measured costs, not measured.

**Numerics.**
- float64, Legendre basis P_{2k+par}(x/L), BLAS pinned to one thread. mpmath is used for the tail constants and the
  Gram eigenvalues. The margins below are >= 1e-4, so float64 (about 1e-13) is adequate.
- Validation:
  - My Fourier-side archW matrix converges to B's 60-digit e9 K. At L = 0.45, λ_min(K - w2Π|H) is 0.060484 against
    0.060626, the residual being the T-truncation (`out/validate.txt`).
  - My KWin2 head-matrix builder reproduces KWin2's published head eigenvalues (`out/cert_scan_kwin2.txt`):

    | instance | mine | KWin2_Par920 / Par12 | expected difference |
    |---|---|---|---|
    | 9/20 even | 5.330e-6 | 5.18e-6 | minorant gap 1.2e-7 + Econst charge 3e-8 |
    | 9/20 odd | 1.1234e-3 | 1.12e-3 | |
    | 1/2 even | 5.717e-7 | 4.50e-7 | 1.2e-7 |
    | 1/2 odd | 1.069e-4 | 1.07e-4 | |

    Every difference matches the expected gap.

## 0. The inequality and the answer in brief

    (ARCH)  archW g >= w2 ∫_S |g|^2   for IsWeilTest g, tsupport g ⊆ [-L, L], PoleFree2 g (ĝ(±i/2) = 0),
            S = stripSet L = [-L, L - log 2] ∪ [log 2 - L, L],  w2 = log 2/√2,  (log 2)/2 < L.

This is exactly the hypothesis `hArch` of `Hodge1_Reduction.weil_positivity_poleFree2_of_arch`, on branch
hodge1/one-prime-pole-free in [Arda checkout].

**Which class: two conditions (VERIFIED-NUMERICALLY, `src/one_condition.py`, `out/one_condition.txt`, B's K at N = 24).**
Everything in this design is for the TWO-condition class ĝ(i/2) = ĝ(-i/2) = 0, which is B's H_e ⊕ H_o (`PoleFree2`).
The ONE-condition class ĝ(i/2) = 0 is a single hyperplane p_e·c_e - p_o·c_o = 0 coupling the sectors. It is much
worse. Each cell gives the one-condition margin, then the two-condition margin.

| L | (ARCH): K - w2Π | archW alone: K |
|---|---|---|
| 0.3466 | 0.0722, 0.547 | 0.0723, 0.547 |
| 0.36 | 0.0071, 0.477 | 0.0330, 0.509 |
| 0.362 | **-0.0048**, 0.463 | 0.0272, 0.503 |
| 0.37 | -0.056, 0.408 | **0.0045**, 0.481 |
| 0.38 | -0.125, 0.338 | **-0.023**, 0.454 |
| 0.45 | -0.547, 0.061 | -0.201, 0.284 |
| 0.4775 | -0.662, 0.00015 | -0.264, 0.224 |

**Reach of (ARCH):**
- one-condition class: L ≈ **0.361**, only (0.3466, 0.361] of the window;
- two-condition class: L ≈ **0.4775**.

(archW alone stays positive on the one-condition class to about 0.372, which matches [owner]-23's 0.0723 and
~0.37.) So (ARCH) is stated for `PoleFree2`. The Lean side uses `weil_positivity_poleFree2_of_arch`, whose extra
hypothesis paperFT g (-I/2) = 0 is free. The penalty certificate of §2 is built per sector on p_e = cosh and
p_o = sinh, which is exactly this class. The direct route of §3(b) is also on H_e ⊕ H_o.

**Monotonicity (PROVED).** One certificate at L* covers every L <= L*. If supp g ⊆ [-L, L] ⊆ [-L*, L*], then
∫_{S(L)} |g|^2 <= ∫_{S'(L*)} |g|^2. Here S'(L*) = {s0 <= |x| <= L*}, and any s0 <= log 2 - L* contains S(L) ∩ supp g.

| | Route 1: conceptual (Sonin) | Route 2: certificate (KWin2-style) |
|---|---|---|
| reach | **0.389** (B's split, strip version). 0.420 with the k-side surplus of -E. Both are VERIFIED-NUMERICALLY. | **0.47** in practice (T = 40). Its limit is the truth L1 = 0.4775. |
| at L = 0.45 | fails: even S - w2Π on H is -0.142, and with the k-surplus -0.080 | certified floor **0.0375** (even), 0.348 (odd), at T = 24, N = 16/15 |
| what remains after the conceptual steps | a certificate for S + cV*V - w2Π on H, a form containing the ε kernel: strictly harder than Route 2 | the certificate itself |
| Lean cost | χ on [0, 2L], a new ArchS11-size K_I family at \|I\| = 2L, and a new 3-kernel certificate pipeline | about KWin2_Cert25: ~40 s and a few GB per sector (ESTIMATE). It reuses Par25's Ψ minorant verbatim. |

**Recommendation: Route 2 at L* = 9/20.**

Two strategic points for the lead, both PROVED or VERIFIED below (§3):
- (a) The Weil-positivity corollary of (ARCH) on L <= 0.47 is already implied by main's full-class KWin2 theorem
  (L <= 1/2), because the pole-free class is a subclass.
- (b) The same Lean generalisation (a penalty coefficient in place of the pole coefficient 2ε) also yields a
  **direct** pole-free certificate with the prime in the symbol. It reaches **L = 0.5493 < (log 3)/2**, the whole
  one-prime window, with floor 6.3e-4. That is a statement main does not have.

---

## 1. Route 1: the conceptual Sonin route

### 1.1 The chain

Write S = K + E for the Sonin-trace form: SoninTr(g) = archW g + Re E_plus(autocorr g), from `ArchS7.cc_thm47`, which
holds for every support. Then (ARCH) is literally SoninTr - Re E_plus >= w2 Π on H. Any proof that stays
conceptual must split it.

- **Split A** (B's 1b, strip version): (A1) S - w2Π >= 0 on H, and (A2) -E >= 0 on H.
  - (A2) is CC-Theorem-1 type. By CC Prop 5.5 / `ArchS8`, with g = k' - k/2, k(±L) = 0 on H:

        -E(g*g~) = 2ε'(1+)(||k||^2 - <k, K_I k>),

    so (A2) holds iff λ_max(K_I | ∫k e^{u/2} = 0) <= 1, where |I| = 2L.
- **No other weighting of the split exists (PROVED).** -E is compact. The argument of B's 1a, applied to any
  -E - sΠ with s > 0, gives infimum <= -s: take g_n oscillating in a strip, weakly null, corrected into H by o(1).
  So all of w2Π must sit on S.
- **Split B** (new): use the k-side surplus of (A2) instead of discarding it. On H,

      -E >= c ||k||^2,   c = 2ε'(1+)(1 - λ_max(K_I|H)),   k = Vg,  (Vg)(x) = ∫_{-L}^x e^{(x-s)/2} g(s) ds,

  so (ARCH) follows from (B1) S + c V*V - w2Π >= 0 on H. In the g-basis -E - cV*V >= 0 checks out (+1e-5); in fact
  it holds by construction.

### 1.2 Numbers (VERIFIED-NUMERICALLY)

Source: `src/sonin_route.py`, output `out/sonin_route.txt`. K and E are B's (N = 24); λ_max(K_I) comes from B's
Nyström with n = 600. Each cell gives the even sector, then the odd sector.

| L | truth K - w2Π \| H | Split A: S - w2Π \| H | 1 - λ_max(K_I\|H) | c | Split B: S + cV*V - w2Π \| H |
|---|---|---|---|---|---|
| 0.38 | 0.338, 0.659 | 0.040, 0.262 | 0.213 | 9.80 | 0.178, 0.331 |
| 0.39 | 0.276, 0.620 | **-0.0031**, 0.217 | 0.189 | 8.69 | 0.126, 0.281 |
| **0.40** | 0.223, 0.590 | **-0.041**, 0.181 | 0.167 | 7.66 | 0.078, 0.241 |
| 0.42 | 0.143, 0.539 | -0.097, 0.128 | 0.126 | 5.80 | **0.00004**, 0.177 |
| **0.45** | 0.061, 0.431 | **-0.142**, 0.050 | 0.074 | 3.39 | **-0.080**, 0.083 |
| **0.47** | 0.017, 0.330 | **-0.155**, -0.019 | 0.043 | 1.99 | **-0.116**, 0.002 |

**Reach.**
- Split A reaches **L = 0.389**, with the even sector binding. That is B's 0.39 for the Q2 version, now confirmed for
  the strip version.
- Split B reaches **L ≈ 0.420**.
- Neither reaches 0.45 or 0.47. Route 1 cannot deliver the Phase-1 target 2L <= 0.9.

### 1.3 What a proof would need, at L <= 0.42

**Status of the ArchS results past 2L = log 2** (from [owner]-23, the author of the ArchS modules).
- Usable as they stand, for any support:
  - `ArchS1.archSide_autocorr_dirichlet_identity`;
  - the ArchS2 pole-free lift (qLift, hsq_lift, paperFT_lift);
  - `ArchS3.cc_cor_2_3` and `Lfun_eq_integral_Nnorm`;
  - `ArchS4.jump_lemma` and `jump_lemma_window`;
  - `ArchS7.cc_thm47`.
- Usable as they stand, for interval length l < log 3 (half-width up to (log 3)/2): `ArchS8` prop55, prop55_KI and
  prop55_lift.
- Fixed to the prime-free window:
  - `ArchS10.chi_enclosure` (|v| <= log 2);
  - the `ArchS11` certificates (|I| = 1/2 and log 2 only);
  - all of `ArchS12` (via full_window_core);
  - `ArchS3.re_weilForm_eq_archW`.

The generators to rerun are research/arch_rung/s10/gen_s10.py and s11/gen_s11.py on main. Items 1 and 2 below are
therefore available, and items 3 and 4 are reruns of existing generators at new parameters. Item 5 has no existing
pipeline.

1. `cc_thm47`. On main, any support.
2. `ArchS8`: N_I = -2ε'(1+)(Id - K_I) and the Volterra map. On main; check that it is stated for general |I|.
3. **χ certified on [0, 2L] = [0, 0.84].** `ArchS10` certifies only [0, log 2] = [0, 0.693] (to 1.41e-7). The
   enclosure must be extended past log 2.
4. **K_I spectral certificate at |I| = 0.84 on the class ∫k e^{u/2} = 0.** `ArchS11` exists only at |I| = 1/2 and
   log 2, for the unconstrained top and CC's rank-one class ∫k = 0. That is about 45 modules (CGam, CLam2, COvl, CT1,
   CTop × D/Q/R/U/UU). A new family is needed at the new |I|, with the e^{u/2} deflation. Its margin is comfortable,
   1 - λ_max = 0.126.
5. **(B1) itself: S + cV*V - w2Π >= 0 on H.** CC give no lower bound on SoninTr beyond >= 0, and B found no idea
   either. (B1) is a certificate on a form with three ingredients:
   - the Ψ symbol;
   - the x-space ε kernel on [0, 2L], which needs ε enclosed: it is a prolate series, with `ArchS9`/`ArchS10`-type
     data;
   - exponential moments for V*V.

   That is strictly more than Route 2 certifies, at smaller reach.

**Verdict: DEAD for (ARCH) at 2L <= 0.9.**
- Route 1 is never certificate-free: step 5 is a certificate.
- Its reach is 0.42 or less, below the target.
- It needs two new certified-kernel families (χ on [0, 2L], and K_I at a new |I|) on top of a certificate harder than
  Route 2's.
- Conceptual value: the strip form makes plain what B suspected. The Sonin trace lacks exactly the near-endpoint
  strip mass. The binding even direction lives in the strips, where -E (compact) can contribute nothing.

---

## 2. Route 2: the KWin2-style certificate (recommended)

### 2.1 The chain (PROVED; each step is a KWin2 step or elementary)

Fix L* = l, a sector par (ε = ±1, p = cosh(x/2) or sinh(x/2)), a real v of parity par with supp v ⊆ [-l, l], and
Pl v = ∫ v p. Write Tr v(t) = ∫ v cos(tx) or ∫ v sin(tx). Let S' = {s0 <= |x| <= l}, s0 rational with s0 <= log 2 - l,
Π'(v) = ∫_{S'} v^2, and w2up >= w2 rational.

0. **Sector form.** archW(v) = (1/π) ∫_0^∞ Ψ(t) Tr v(t)^2 dt, with Ψ = Re ψ(1/4 + it/2) - log π.
   - Complex g ∈ PoleFree2 splits into four real parity pieces (Re/Im × even/odd).
   - archW and ∫_{S'} |·|^2 are additive over the pieces: Ψ is even and real, and S' is symmetric.
   - Each piece has Pl = 0: the conditions ∫g e^{±x/2} = 0 give ∫ v_e cosh = ∫ v_o sinh = 0.
   - This is the archW analogue of ZhuParity Lemma 6.1, with the pole-free conditions carried along.
1. **Split** (KWin2_Split with the comb set to 0). With β0 <= log(T/2π) - 1/T (`ZhuEnvelope.envelopeBound`, the
   comb-free half of `weilSymbol_ge_betaStar`):

       archW(v) >= β0 ||v||^2 + (1/π) ∫_0^T (Ψ - β0) Tr v^2.

2. **Penalty.** On H, Pl v = 0. So for any M >= 0 the right side equals

       Rb_M(v) := M (Pl v)^2 + β0||v||^2 + (1/π) ∫_0^T (Ψ - β0) Tr v^2.

   KWin2's Rb is the case M = 2ε.
3. **Strip upper bound.** w2 ∫_S v^2 <= w2up Π'(v).
4. **Head/tail** (KWin2_Tail). Write v = h + r, with h the L^2[-l, l] projection onto (x/l)^{2k+par}, k < N, using the
   kernel-checked Cauchy inverse `ginvCheck`. So r ⊥ head.
   - (Fourier and pole part, as in KWin2.) Rb_M(v) >= Rb_M(h) + Rb_M(r) - 2 kapT A1(h) A1(r).
   - Rb_M(r) >= dT ||r||^2. The tail pole term M (Pl r)^2 >= 0 is dropped.
   - kapT = M·Cp·dPT + (S0/3)·I1T, and dT = β0 - 2l(S0/3)I2T. These are KWin2's formulas with 2 → M.
   - (Strip, NEW.)

         Π'(h + r) = Π'(h) + 2<Π'h, r> + Π'(r),   Π'(r) <= ||r||^2,
         2<Π'h, r> = 2<(1 - P_N)Π'h, r> <= η B(h) + ||r||^2/η,
         B(h) = ||(1 - P_N)Π'h||^2 = a^T (Πm - Πm G^{-1} Πm) a        (exact; uses the same G^{-1}),

     where Πm_jk = ∫_{S'} (x/l)^{2j+par}(x/l)^{2k+par}. In closed form this is
     2l/(2j+2k+2par+1)·(1 - (s0/l)^{2j+2k+2par+1}), which is rational.
5. **Head certificate** (psdCert or psdCertR on rationals). It certifies

       Rb_M|head - w2up(Πm + ηBm) - λ G >= 0.

6. **Tail closure** (KWin2's 2×2). Set dT' = dT - w2up(1 + 1/η). If

       f <= λ,  f <= dT',  4 kapT^2 l^2 <= (λ - f)(dT' - f),

   then archW(v) - w2 ∫_S v^2 >= f ||v||^2 for every v of the sector in H.
7. **Sum over the four pieces.** This gives (ARCH) with margin f||g||^2, for every L <= l, by monotonicity.

**Why no log 2 enclosure is needed inside the matrices.**
- Rational s0 <= log 2 - l is a side condition, checked from `KWin2_Consts.log2_near_S`.
- w2up >= log 2/√2 uses `log2_near_S` and `sqrt2_bounds`.
- The comb machinery is switched off (c0 = dc = combK = 0).

### 2.2 The penalty constant M (PROVED, plus numbers)

**Rule (2×2 Schur, PROVED).** Let A = K - w2Π with A|H >= m, e = p/|p|, α = <Ae, e> and b = |P_H A e|. Then
A + M pp^T >= m' for 0 <= m' < m as soon as

    M|p|^2 >= m' - α + b^2/(m - m').

Numbers (VERIFIED-NUMERICALLY, `out/penalty.txt`, B's K at N = 24):

| L | sector | m | α | b | \|p\|^2 | M (m' = m/2) | λ_min full sector, M = 300 |
|---|---|---|---|---|---|---|---|
| 0.40 | even | 0.2234 | -1.514 | 0.296 | 0.811 | 3.0 | 0.22337 |
| 0.40 | odd | 0.5896 | -0.160 | 0.421 | 0.0108 | 98 | 0.58438 |
| 0.45 | even | 0.0606 | -1.748 | 0.331 | 0.915 | 5.9 | 0.06061 |
| 0.45 | odd | 0.4313 | -0.395 | 0.487 | 0.0153 | 112 | 0.42205 |
| 0.47 | even | 0.0166 | -1.832 | 0.348 | 0.958 | 17 | 0.01662 |
| 0.47 | odd | 0.3302 | -0.464 | 0.503 | 0.0175 | 124 | 0.31865 |

- **With M = 300 to 1000, the full-sector margin is within 2% of the hyperplane margin.**
- The odd sector needs the larger M, because |sinh(x/2)|^2 on [-L, L] is small.
- M enters the tail only through M·Cp·dPT ~ 1e-20, so it is free there. In the head it only enlarges entries.

### 2.3 Key numbers at L ∈ {0.40, 0.45, 0.47} (VERIFIED-NUMERICALLY)

Settings, all Lean-faithful:
- β0 = log(T/2π) - 1/T - 1e-6, minorant gap 1e-3, Econst = 1e-4.
- N is the smallest giving f >= 0.9 λ_head.
- R is the psdCertR level, estimated as log10(2N / (π (λ_head - λ_cert) λ_min(G_mono))) with λ_cert = 0.9 f.
  Calibration: this estimator gives 54 at KWin2's L = 1/2, where KWin2 used R = 70 with safety margin. Add about 15.

Output: `out/cert_scan_main.txt`. Each cell reads N / floor f / R.

| L | sector | T = 16 | T = 20 | T = 24 | T = 30 | T = 40 | T = 60 |
|---|---|---|---|---|---|---|---|
| 0.40 | even | 10 / 0.094 / 16 | 12 / 0.147 / 19 | 14 / 0.169 / 22 | 17 / 0.185 / 26 | 22 / 0.184 / 34 | 33 / 0.205 / 51 |
| 0.40 | odd | 12 / 0.219 / 19 | 12 / 0.448 / 19 | 13 / 0.484 / 20 | 16 / 0.500 / 25 | 22 / 0.565 / 34 | 32 / 0.527 / 49 |
| 0.45 | even | 13 / 1e-5 / 24 | 14 / 0.026 / 22 | 16 / 0.036 / 25 | 19 / 0.041 / 30 | 25 / 0.046 / 39 | 37 / 0.049 / 57 |
| 0.45 | odd | 11 / 0.195 / 18 | 13 / 0.304 / 21 | 15 / 0.341 / 24 | 19 / 0.383 / 30 | 25 / 0.398 / 39 | 37 / 0.408 / 57 |
| 0.47 | even | none | none | none | 21 / 0.0016 / 34 | 27 / 0.0067 / 43 | 40 / 0.0108 / 63 |
| 0.47 | odd | 11 / 0.122 / 18 | 13 / 0.208 / 21 | 16 / 0.258 / 25 | 19 / 0.255 / 30 | 26 / 0.295 / 41 | 38 / 0.291 / 59 |

**The proposed instances** (`out/final_design.txt`). These use exact rational parameters and Econst = 1e-6.

| instance | L | T | sector | N | Mt | head on H | head (M, η) | dT' | kapT | floor f | R |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **H45** | 9/20 | 24 | even | 16 | 21 | 0.0380 | 0.0378 (1000, 2) | 0.563 | 1.4e-2 | **0.0375** | ~25 |
| **H45** | 9/20 | 24 | odd | 15 | 21 | 0.375 | 0.360 (1000, 1.5) | 0.481 | 4.4e-2 | **0.348** | ~24 |
| H40 | 2/5 | 20 | even | 13 | 17 | 0.156 | | | | 0.152 | ~20 |
| H40 | 2/5 | 20 | odd | 12 | 17 | | | | | 0.449 | ~19 |
| H47 | 47/100 | 40 | even | 27 | 32 | | | | | 0.0077 | ~43 |
| H47 | 47/100 | 40 | odd | 26 | 32 | | | | | 0.304 | ~41 |

H45's other parameters:
- β0 = 1.298 <= log(24/2π) - 1/24 = 1.29835; S0 = 6.68; Cp = 1.0257 >= cosh(9/40).
- s0 = 6/25, so s0/l = 8/15, which keeps the strip moments short. s0 changes the head by only 3e-5
  (`out/s0_check.txt`).
- w2up = 0.490130.
- The leakage term ηB costs 2e-4 of the head margin.

**Negative controls**, which must return `false` from the same pipeline (`out/final_design.txt`):
- weight 1.3 w2 at 9/20 (above c*/w2 = 1.25): even head -0.037;
- L = 0.48 at T = 24: even head -0.026.

**Reach of Route 2 against T** (`out/cert_reach.txt`). This is the even head on H crossing zero. The truth crossing at
T = ∞ is 0.4775, and it is N-converged: at L = 0.4775, λ is 1.5e-4 at N = 16 and 1.0e-4 at N = 80
(`out/truth_conv.txt`).

| T | 20 | 24 | 30 | 40 | 60 | 80 | 120 |
|---|---|---|---|---|---|---|---|
| L where the even head on H = 0 | 0.4627 | 0.4676 | 0.4708 | 0.4732 | 0.4750 | 0.4757 | 0.4763 |
| N needed there | 17 | 20 | 24 | 30 | 43 | 56 | 82 |

**Why the margin is lost at finite T.** The loss λ_truth - λ_head is about 0.5/T. The (ARCH)-critical direction
lives in the strips, at the endpoints ±L: there it is large and its transform decays like 1/t. The split replaces
Ψ ~ log(t/2π) by the constant β0 beyond T. So 0.4775 is approached only like 1/T, and the practical L* is 0.45, or
0.47 at heavy cost.

### 2.4 Cost (ESTIMATE, scaled from main's measured KWin/KWin2 certificates)

| certificate (main) | N even/odd | Mt | T | checker | measured |
|---|---|---|---|---|---|
| KWin (2L = log 2) | 12/10 | | 20 | exact LDL | default target (cheap) |
| KWin2_Cert25 (L = 2/5) | 16/14 | 20 | 24 | exact LDL | **~40 s per sector** (file header); default target |
| KWin2_Cert920 (L = 9/20) | 22/19 | 26 | 30 | exact LDL | ~6 min, **17 GB peak** (heavy) |
| KWin2_Cert12 (L = 1/2) | 31/29 | 36 | 40 | psdCertR R = 70 | ~50 min CPU, **19 GB peak per sector** (heavy) |

**H45 is KWin2_Cert25's shape:** N = 16/15, Mt = 21, T = 24.
- Ψ minorant: the identical one, Par25's brks, degTab, nS = 24 and Nser = 400 on [0, 24] reused verbatim. The minorant
  does not depend on L, and its gap of about 1e-7 is far below f = 0.037.
- The comb polynomial disappears: Cert25 carries a degree-62 upper polynomial.
- New items:
  - the strip matrix Πm, closed-form and short (powers of 8/15);
  - the leakage Bm = Πm Ginv Πm, about N^3 = 4k products of ~100-digit rationals, negligible against the head's
    N^2·Mt^2 ≈ 1.1e5;
  - a margin 10^3 to 10^4 times KWin2's, which allows exact LDL or psdCertR at R ≈ 40.
- **Expected: under 1 min and a few GB per sector. It can be a default target like Cert25.**

**Compared with the lead's reference** (L = 1/2: N = 31, 19 GB):
- Our margin of 0.037 (against 4.5e-7) buys a smaller T: 24 against 30 at the same L = 9/20. Hence N = 16 against
  22, and Mt = 21 against 26.
- It also buys the cheap minorant (Nser = 400 against 1200, γ <= a_16).
- **The digits saving is smaller than the margin ratio suggests.** The rounding level is dominated by the monomial
  Gram conditioning: λ_min(G_mono) = 7.7e-32 at N = 22. The margin moves R by only log10(1e5) = 5 digits.
- The real savings come from N (cost about N^2·Mt^2) and from the minorant.

H47 (stretch) has N = 27/26, Mt = 32, T = 40. That is larger than Cert920, so expect ~10 to 30 min and ~17 GB per
sector (heavy, not in defaultTargets).

### 2.5 Risks

1. **Sector decomposition for archW.** A new lemma is needed: the archW analogue of ZhuParity's
   `windowFloor_of_sectors`, with PoleFree2 inherited by the four pieces. It is routine but about 300 lines. Check
   `paperFT`'s sign convention: `Hodge1_Reduction.paperFT_I_half` gives ∫g e^{-u/2}.
2. **Generalising the pole coefficient.** KWin2's Rb, headEntry, pole_sq_bound and kapT hard-code 2ε (KWin2_Head
   §D, KWin2_Data `headEntry`, `kapT`). Main cannot be edited, so the Hodge1 copies must take a coefficient `pc : ℚ`.
   This is the largest Lean task, a copy-and-generalise of KWin2_Head/Tail (~1000 lines).
3. **KWin2_Split.Q_ge_Rb is about weilForm, not archW.** The archW split (step 1) needs its own short lemma: the
   half-line Plancherel and evenness steps of Q_ge_Rb, with weilSymbol replaced by Ψ and β0 <= log(T/2π) - 1/T from
   `envelopeBound`.
4. **The head is discontinuous nowhere, but Π' is.** h is a polynomial, and only the integral over S' enters, via
   closed-form moments. No continuity issue arises: r = v - h stays continuous, as in KWin2.
5. **Kernel memory.** H45 should be light. If the exact LDL grows (as at 9/20), switch to psdCertR with R = 40.
   Lesson from #699 ([owner]-23): peak memory is set by the largest single `decide +kernel` declaration. So split
   the checks into many small theorems (per row block or per LDL stage) rather than lowering precision. Heavy
   certificate modules go in a sequential CI job outside defaultTargets; the template is rvm-bridge-arch-heavy,
   arch_heavy_modules.txt and ArchHeavy_Guard. macOS RSS overcounts compared with the Linux runner, so the GB figures
   here, scaled from local runs, are upper-side.

---

## 3. Two strategic observations for the lead

**(a) (ARCH) gives no new Weil-positivity theorem below L = 1/2 (PROVED, trivial).**
- `KWin2_BridgeHeavy` proves 0 <= Re weilForm(autocorr g) for every IsWeilTest g with L <= 1/2.
- PoleFree2 is a subclass.
- So `weil_positivity_poleFree2_of_arch` at L* = 9/20 or 0.47 re-proves a special case of main.

What is new is (ARCH) itself:
- a prime-free archimedean uncertainty inequality, archW >= w2·(strip energy) on the pole-free class;
- with a margin of 0.037 (5% of ||g||^2 at 9/20) in place of 4.5e-7;
- with a short, robust certificate.
- Together with the proved reduction (steps (a) to (c) of Phase 1), it gives the structural proof shape "CC Thm 1 plus
  one prime, where the prime is handled by a proved lemma". Its only numerical input contains no prime.

That is the value of Phase 1b-A. It is not a new positivity range.

**(b) A direct pole-free certificate reaches the whole one-prime window (VERIFIED-NUMERICALLY).**
- Skip the strip relaxation. Use KWin2's existing split `Q_ge_Rb`, with the comb inside the symbol.
- On H the pole term vanishes, so replace 2ε by the penalty M.
- Certify the pole-free Weil form directly.
- The ceiling is then the truth (H) margin λ_min(K - w2Q2|H), not (ARCH)'s 0.4775.

Source: `out/direct_route.txt`, `out/direct_cost.txt`. M = 1000.

| L | truth (H): even, odd | T | N even/odd | Mt | floor f: even, odd | R |
|---|---|---|---|---|---|---|
| 0.45 | 0.0662, 0.484 | 40 | 28 | | 0.0506, 0.384 | |
| 0.50 | 0.0119, 0.190 | 40 | 29/27 | 35 | 0.0075, 0.134 | ~46 |
| 0.549 | 0.00096, 0.0339 | 40 | 32/31 | 37 | 6.3e-4, 0.0143 | ~52 |
| **0.5493** | | 40 | 32/31 | 37 | **6.3e-4**, 0.0138 | ~52 |

(log 3)/2 = 0.549306.

**Theorem this would give:** 0 <= Re weilForm(autocorr g) for PoleFree2 g with L <= 0.5493. That covers the whole
window (log 2)/2 < L < (log 3)/2. It is the Phase-1 target with L1 at the window's end, not 0.4775.

- **Cost:** about KWin2_Cert12, i.e. heavy at ~30 to 50 min and 15 to 19 GB per sector (ESTIMATE). It has the same
  N, Mt and T, a margin 10^3 larger, and a cheaper minorant allowed.
- **Lean delta over Route 2:**
  - no strip or leakage, and no archW sector lemma;
  - `Q_ge_Rb` is reused as is (on H, Rb_{2ε} = Rb_M);
  - a pole-free variant of `windowFloor_of_sectors` is needed;
  - the shared item is the pole-coefficient generalisation of risk 2.
- **Controls:** B's (H) fails at 0.549 for q = 2.1 (-0.0695), q = 2.5 and 1.05·w2 (-0.0066). The direct certificate with
  those comb data must return `false`, which makes it a meaningful negative control. At L <= 0.50, (H) holds for the
  fakes, so it is non-specific there, as PLAN expects.

---

## 4. Recommendation and Phase-1b work plan

**Choose Route 2. Drop Route 1** (reach 0.42 or less, and not certificate-free). Do the shared generalisation once,
then two instances. 1b-A is cheap and completes the designed Phase-1 chain. 1b-B is the new theorem, and it is
optional on the lead's call because of the heavy run.

New modules (rvm_bridge island, `Hodge1_*`, appended to lakefile.toml, nothing on main edited):

| module | content | reuses | size |
|---|---|---|---|
| `Hodge1_KPen` | `HPar` = KPar + pc (penalty) + optional strip block (s0, w2up, η). headEntryP = π·pc·pv pv + diagc·Gm + Bm·WB·Bm - π_hi·w2up·(Πm + ηBm_leak). tailCondP with kapT = pc·Cp·dPT + S0/3·I1T and dT' = β0 - 2l(S0/3)I2T - w2up(1 + 1/η). Πm closed form; leak = Πm·ginvM·Πm. | KWin2_Data (Gm, Bm, pv, WBmat, momList, ginvM, ginvCheck, Ehead), KWin2_Round | ~300 lines |
| `Hodge1_HeadP` | head_floor with pc and the strip block: π(Rb_pc h h - w2up Π'(h) - w2up η B(h) - λ‖h‖^2) >= aᵀ headEntryP a. Proof of ∫_{S'} h^2 = aᵀΠm a and of B(h) = aᵀ leak a. | copy and generalise KWin2_Head (A to D) | ~700 lines |
| `Hodge1_TailP` | Rb_floor with pc >= 0 (tail pole term dropped) and the strip cross term (Young with η, r ⊥ head) | copy and generalise KWin2_Tail | ~450 lines |
| `Hodge1_ArchSplit` | archW v = (1/π)∫_0^∞ Ψ Tr v^2 (real parity v); archW v >= Rb_pc v when Pl v = 0; β0 <= log(T/2π) - 1/T via `ZhuEnvelope.envelopeBound` | KWin2_Split's Plancherel and evenness steps | ~300 lines |
| `Hodge1_ArchSectors` | complex PoleFree2 g gives four real parity pieces in H; archW and ∫_{S'} additive; assembles (ARCH) with margin f; monotonicity in L | ZhuParity pattern | ~300 lines |
| `Hodge1_Par45`, `Hodge1_Cert45E/O`, `Hodge1_Window45` | instance H45. Fields: ell 9/20, T 24, beta0 649/500, S0 167/25, Cp 10257/10000; Par25's minorant fields; comb zero (c0 = dc = combK = 0, Mc = 1); Mt 21, Mp 8, Econst 1e-6, pc 1000, s0 6/25, w2up 49013/100000, η 2 (even) / 3/2 (odd), lamFloor 3/100; N 16/15; λ_E = 0.033, λ_O = 0.31. Side checks: s0 <= log 2 - 9/20 and w2 <= w2up (log2_near_S, sqrt2_bounds), cosh(9/40) <= Cp, β0 <= log(24/2π) - 1/24, \|Ψ - β0\| <= S0 on [0, 24] (KWin2 sideCheck pattern). **Negative controls:** λ above the head eigenvalue, and w2up·13/10. Headline: `hArch` for every L <= 9/20, then `weil_positivity_poleFree2_of_arch` for (log 2)/2 < L <= 9/20. | Window25 pattern | ~250 lines |
| (1b-B) `Hodge1_Par5493`, `Hodge1_Cert5493E/O`, `Hodge1_PoleFreeWindow` | direct pole-free instance: KPar like Par12 (T = 40, its minorant, or Nser 400 since the gap budget is now 6e-5), comb as in Par12, pc = 1000, no strip block, N 32/31, Mt 37, psdCertR R ~ 65, λ_E ≈ 5.5e-4. Pole-free variant of `windowFloor_of_sectors`. Negative controls: comb data for q = 2.1 or 1.05·c2 at 0.549 must return `false`. | KWin2_Split.Q_ge_Rb verbatim | ~400 lines + heavy certs |

**Emitter.** A new `D/src`-style generator, `hodge1_gen.py`, exact-rational mirror of `Hodge1_KPen`.
- KWin2's designer (gen_L.py) was not found on disk, so the rational mirror of KWin2_Data must be rewritten.
- `cert_scan.py` / `final_design.py` here are the float design layer it should reproduce.
- It must:
  - emit Πm, leak and headEntryP with exact Fractions;
  - run the LDLᵀ / psdCertR pre-check in Python (it must agree with the kernel);
  - print the head eigenvalue and the negative-control λ.

**Expected time and memory (ESTIMATE).**
- 1b-A: H45 certificates about 1 min and ≤ 5 GB per sector. Generalisation modules are ordinary builds (minutes).
  Total Lean work about 2,300 lines.
- 1b-B: about 30 to 50 min and 15 to 19 GB per sector. Run one sector at a time through leanlock with
  ARDA_LEAN_SLOTS = 1, and stop if swap exceeds 8 GB. Not a default target (mirror KWin2_BridgeHeavy/GuardHeavy).

**Order.**
1. HPar and the generator, with Python pre-checks of H45.
2. HeadP and TailP.
3. ArchSplit and ArchSectors.
4. H45 certificates and window.
5. Axiom guard.
6. Only then 1b-B.

---

## Reproduction

    cd hodge1/D/src; PY=[local engine dir]/venv/bin/python
    $PY validate.py                       # conventions vs B's 60-digit K (out/validate.txt)
    $PY cert_scan.py kwin2                # reproduces KWin2_Par920/Par12 head eigenvalues (out/cert_scan_kwin2.txt)
    $PY sonin_route.py 0.36,0.38,0.39,0.40,0.42,0.45,0.47     # Route 1, splits A and B (out/sonin_route.txt)
    $PY penalty.py 0.40,0.45,0.47         # M and full-sector margins (out/penalty.txt)
    $PY cert_design.py 0.45               # first Route-2 scan (out/cert_design_0.45.txt)
    $PY cert_scan.py 0.40,0.45,0.47       # Route-2 scan over T (out/cert_scan_main.txt)
    $PY cert_reach.py; $PY truth_conv.py  # reach vs T; N-convergence of the truth
    $PY final_design.py; $PY s0_check.py  # the proposed instances + negative controls; choice of s0
    $PY direct_route.py; $PY direct_cost.py   # §3(b): direct pole-free certificate to L = 0.5493
    $PY one_condition.py 0.3466,0.35,0.36,0.362,0.364,0.366,0.368,0.37,0.38,0.39,0.40,0.42,0.45,0.47,0.4775   # class choice

Read-only inputs from B: `B/scratch/forms/L*_N24_*_d60.pkl` (K), `cc_L*_N24_*.pkl` (E), and `B/src/hside.py` with
`B/out/hside_tables.npz` (K_I Nyström). Nothing outside D/ was written.

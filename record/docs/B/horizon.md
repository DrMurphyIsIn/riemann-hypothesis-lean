# B0 weil-scoper: Weil detection horizon and the QRH-conditioned positivity gate (2026-10-07)

`conjecture1_proved = False`. Nothing here is RH progress. All numbers are float64 numerics (not Arb, not
kernel-checked). Scripts are in `B/scripts/`, read-only worktree `the internal tree-wt-b0` @ origin/main 790d67dec.

**Gate recommendation: KILL B.** No QRH-conditioned statement gains anything over the unconditional
certificates without an on-line lower bound. That holds at every support L, not just past 1/2. The strip
|delta| <= 3/8 only caps the size of the possible negativity. One off-line quadruple at delta = 3/8 can push
the form down by 2.4e-2 ||g||^2 at L = 1/2, while zeta's true margin there is 9.4e-7 ||g||^2.

## 0. Conventions (one convention throughout)

- **L is the half-width.** We have supp g in [-L, L], and autocorr g has support [-2L, 2L]. This is the
  convention of every Lean statement (`tsupport g ⊆ Icc (-L) L`) and of `prime_free_window_numerics.py`.
- **The form.** `weilForm f = h_f(i/2) + h_f(-i/2) - f(0) log pi + (1/2pi) ∫ |ĝ|^2 Re psi(1/4 + ir/2) dr
  - sum_n Lambda(n)/sqrt n (f(log n) + f(-log n))`. It equals `sum_rho h_f(t_rho)` with
  `h_f(z) = ĝ(z) conj ĝ(conj z)`, the `hermitianTransform` of `RvMBridge6.weilForm_autocorr_eq_zeroSide`.
  Normalisation is by ||g||_2^2 = f(0), the same as `WeilWindow.WindowFloor`.
- **The test class.** Complex g = e^{-i gamma u} · (polynomial of degree < K in u/L) on [-L, L]. This is the
  goal-node class, with pole terms kept and no vanishing conditions. Endpoint smoothness is a density
  argument. Because the class is restricted, every minimum is an upper bound on the true infimum, and every
  L* is an upper bound on the true L*.

## 1. Reconciliation: 0.36 versus 1/2

The two numbers measure different functionals, in the same L convention.

- **0.36 is not a Weil threshold.** The "true threshold ~0.36" in `PRIME_FREE_WINDOW_PLAN_2026-09-23.md`
  §0/§2 and `prime_free_window_numerics.py` is where the archimedean-only form Q stops being positive. Q is
  arch side plus poles with the prime side dropped. Q equals the Weil form only while 2L <= log 2, that is
  L <= 0.3466. Past that point Q is no longer the Weil form, so its sign change near L ≈ 0.37 says nothing
  about Weil positivity.
- **The KWin2 certificates prove a different statement.** They prove positivity of the full Weil form,
  with the n = 2 prime term kept exactly (n = 3 enters only at L > 0.549).
- **There is no Weil threshold.** Under RH the Weil form equals the zero sum, which is >= 0 for every L. The
  floor is positive at every L but decays super-exponentially. The frontier is a certificate-cost frontier,
  not a truth threshold.

Data below come from `scripts/reconcile.py` (exact u-space arch form from the repo, plus the prime matrix,
Legendre K = 30/40, real tests, converged to 3 or more digits):

| L | 2L | lam_min Q, arch only | lam_min weilForm | zero sum at argmin (2000 pairs) | Lean floor |
|---|---|---|---|---|---|
| 0.30 | 0.60 | +7.57e-3 | +7.57e-3 | 7.54e-3 | |
| 0.3466 | log 2 | +1.33e-3 | +1.33e-3 | 1.32e-3 | |
| 0.36 | 0.72 | +1.08e-3 | +8.50e-4 | 8.46e-4 | |
| 0.38 | 0.76 | **-2.36e-2** | +4.07e-4 | 4.05e-4 | |
| 0.40 | 0.80 | -7.80e-2 | +1.82e-4 | 1.80e-4 | 4.0e-5 (`windowFloor25`) |
| 0.45 | 0.90 | -2.05e-1 | +1.62e-5 | 1.61e-5 | 4.5e-6 (`windowFloor920`) |
| 0.50 | 1.00 | -3.22e-1 | +9.4e-7 | 9.3e-7 | 3.5e-7 (`windowFloor12`) |
| 0.55 | 1.10 | -4.32e-1 | +5.4e-8 | 5.3e-8 | |
| 0.60 | 1.20 | -5.36e-1 | +1.6e-9 | 1.6e-9 | |
| 0.70 | 1.40 | -7.34e-1 | ~3e-13 (noise) | ~4e-13 | |

**Correct current frontier.** Weil positivity, on the goal-node class with half-width L, is proved for
L <= 2/5 (`weil_positivity_window_two_fifths`, default build, floor 4e-5). With the heavy certificates it is
proved for L <= 9/20 and L <= 1/2 (`KWin2_BridgeHeavy`, floors 4.5e-6 and 3.5e-7, roughly 17 to 19 GB peak).

The proved floors sit 2.7 to 4.5 times below the true floors, so they are consistent. The explicit formula
closes to 0.5%; the gap is the truncation of the zero list at 2000 pairs.

Each 0.05 step in L costs about 20 times in margin. Extending to L = 0.55 needs a floor of about 5e-8, and
L = 0.6 needs about 1.6e-9.

## 2. Detection horizon L*(delta, gamma)

**The world.** It contains all true zeta zeros, entered exactly through arch minus prime, which includes
every zero. One hypothetical off-line quadruple 1/2 ± delta ± i·gamma is added. This world is realised by
the entire, functional-equation-symmetric function xi(s)·(s-rho)(s-rho̅)(s-1+rho)(s-1+rho̅).

**The quadruple's contribution.** It is Off(g) = 2(|C_+|^2 - |S_+|^2) + 2(|C_-|^2 - |S_-|^2), where
C_± = ∫ g e^{±i gamma u} cosh(delta u) du and S_± = ∫ g e^{±i gamma u} sinh(delta u) du.

**The definition.** L* is the least half-width at which min_g W_world(g)/||g||^2 < 0, with a noise threshold
of -1e-10. The scan uses bisection, which is valid because the infimum over nested classes is nonincreasing
in L. The test modulation is at gamma.

**Two scenarios.** "Add" is the scenario the brief specified. "Replace" also deletes the nearest true
on-line zero's term, as if that zero had left the line.

Results from `scripts/horizon.py` (best K shown, with the drift over the previous K in brackets):

| gamma | delta = 0.05 | 0.1 | 0.2 | 0.3 | 0.375 | L_c = ½ log(gamma/2pi) |
|---|---|---|---|---|---|---|
| 14.1347 (= gamma_1), K=192 | 0.490 | 0.464 | 0.431 | 0.408 | 0.394 | 0.405 |
| 50, K=192 | 1.208 (-0.005) | 1.161 (-0.01) | 0.960 | 0.942 | 0.913 | 1.037 |
| 100, K=192 | 1.478 (-0.005) | 1.461 | 1.440 | 1.428 | 1.419 | 1.384 |
| 1000, K=224 | 2.66 (-0.05) | 2.65 (-0.04) | 2.57 | 2.56 | 2.49 | 2.535 |

The "replace" scenario (K = 128, or 160 at gamma = 1000) is lower, as expected:

| gamma | delta = 0.05 | 0.375 |
|---|---|---|
| 14.13 | 0.490 | 0.394 |
| 50 | 1.020 | 0.912 |
| 100 | 1.372 | 1.264 |
| 1000 | 2.61 | 2.46 |

At gamma = 14.13 the K = 64 to 192 values agree to 4 digits. At gamma = 1000 with small delta the values
still drift downward by about 0.05 per K step, so treat them as upper bounds.

**Reading of the table.** L* tracks L_c(gamma) = ½ log(gamma/2pi) within about 15%, and it depends only
weakly on delta: from delta = 0.05 to 3/8 it moves by 10 to 25%.

Mechanism: ĝ is entire of exponential type L, so its real zeros have density L/pi. The zeta zeros near
height gamma have density log(gamma/2pi)/(2pi). Once L > L_c, ĝ can vanish on every on-line zero near gamma.
The on-line sum then becomes negligible, while ĝ(gamma ± i·delta) stays free and makes -2|S|^2 win for any
delta > 0. Below L_c the on-line zeros near gamma cannot all be nulled, and their sum dominates.

Consequence: verified RH (Platt) puts any off-line zero above 3e12, where L_c ≈ ½ log(4.8e11) ≈ 13.4.
Weil positivity at half-width L "sees" off-line zeros only up to a height of roughly 2pi·e^{2L}. That height
is about 17 at L = 1/2, which is far below the verified range.

## 3. Step-3 verdict: no QRH-conditioned gain, at any L

**Claim (no strip-only positivity at any L > 0).** Let the zero side be W = Σ_on |ĝ(gamma)|^2 + Σ_off Off_rho(g),
with every off-line quadruple obeying |delta| <= 3/8. Using only "on-line terms >= 0" and the strip, the
lower bound one can prove is

    W(g) >= Σ_off Off_rho(g) >= -2 Σ_off (|S_+,rho|^2 + |S_-,rho|^2),

and this bound is strictly negative for suitable g, for every L > 0 and every delta > 0.

*Proof.* Take g in the closed subspace where C_±,rho(g) = 0 and S_+,rho(g) ≠ 0. This imposes two linear
constraints on L^2[-L, L]. On any interval, e^{i gamma u} sinh(delta u) is not in the span of
e^{±i gamma u} cosh(delta u), so such g exist, and smooth ones exist by density. For such g,
Off_rho(g) = -2|S_+|^2 - 2|S_-|^2 < 0. If this is the only off-line quadruple, W(g) is bounded below only by
the on-line terms, which the gate rules out. ∎

The strip constant enters only through Cauchy–Schwarz:
|S_±|^2 <= ||g||^2 · (sinh(2 delta L)/(2 delta) - L). It never changes the sign. Numerically
(`scripts/step3.py`), lam_min of Off on [-L, L] matches -2(sinh(2 delta L)/(2 delta) - L):

| L | delta = 0.05 | delta = 3/8 | true floor of W_zeta |
|---|---|---|---|
| 0.10 | -3.3e-6 | -1.9e-4 | 4.6e-1 |
| 0.50 | -4.2e-4 | -2.4e-2 | 9.4e-7 |
| 0.55 | -5.5e-4 | -3.1e-2 | 5.3e-8 |
| 1.00 | -3.3e-3 | -1.9e-1 | < 1e-12 |

At L = 1/2 and L = 0.55, a single quadruple can supply 4 to 6 orders of magnitude more negativity than zeta's
actual margin. To prove W >= 0 for L > 1/2 through the zero side, one needs Σ_on |ĝ(gamma)|^2 >= 2 Σ_off |S|^2
for every g. That is exactly a quantitative on-line lower bound, and it is the excluded ingredient.

**Why RH verified to height T0 does not rescue it.** Suppose one grants RH(T0), which is Platt's computation
and is not in Lean, so it is itself an unproved on-line lower bound in our setting.

- For g modulated to a frequency gamma > T0, the known on-line terms are negligible, and the zero side is
  entirely unknown off-line terms.
- Positivity there comes only from the arithmetic arch-minus-prime identity: archimedean dominance,
  arch ≈ log(gamma/2pi)·||g||^2.
- That identity is unconditional and is what the certificates already do. The strip adds nothing to it.

**Where the conditioning could matter, and why it is still empty.** The only regime in which the zero side
"knows" something is L >= L_c(gamma) at heights where off-line zeros are allowed, which is L >= 13. There the
strip is irrelevant because detection happens for every delta > 0.

**Gate arithmetic.** The conditioned statement gains 0% in L over 1/2, for all delta <= 3/8, without an on-line
lower bound. The GO criterion requires 10% or more. **KILL.**

## 4. Negative control: an in-strip counterfeit (synthetic, honestly labelled)

**Construction.** xi_cf(s) = xi(s)·R(s), where

    R(s) = Π_j (s-r_j)(s-r̅_j)(s-1+r_j)(s-1+r̅_j) / [(s-rho_a)(s-rho̅_a)(s-rho_b)(s-rho̅_b)].

Here rho_a and rho_b are consecutive true on-line zeros, and r_j = 1/2 + delta + i(gamma_a + gamma_b)/2.

**Properties.**

- R(1-s) = R(s), because both zero sets are closed under s -> 1-s, and R(s̅) = conj R(s).
- The denominator cancels simple zeros of xi, so xi_cf is entire of order 1, satisfies the functional
  equation, and is real on the real axis.
- Its zero count N(T) is unchanged outside the merged window.
- Every zero satisfies |Re s - 1/2| <= delta <= 3/8, so no zero has Re s > 7/8. Unlike Davenport–Heilbronn,
  whose zeros reach sigma > 1, it respects the QRH strip.
- It is not an L-function: it has no Euler product, so its "prime side" is zeta's plus a non-Dirichlet
  correction.
- Its zero side is W_cf = W_zeta - Σ_merged (|ĝ(±gamma_k)|^2) + Σ_j Off_{r_j}.

L*_cf from `scripts/counterfeit.py` (K = 160) and `scripts/cf1000.py` (K = 160):

| merged zeros | height(s) | delta = 0.05 | 0.1 | 0.2 | 0.3 | 0.375 |
|---|---|---|---|---|---|---|
| gamma_1, gamma_2 | 17.58 | 0.434 | 0.405 | 0.375 | 0.356 | 0.344 |
| pair nearest 50 | 51.37 | 0.893 | 0.853 | 0.828 | 0.794 | 0.784 |
| pair nearest 100 | 100.08 | 1.248 | 1.218 | 1.181 | 1.156 | 1.134 |
| 4 pairs near 100 | 93.6 to 106.3 | 1.011 | 0.954 | 0.878 | 0.846 | 0.820 |
| pair nearest 1000 | 1000.57 | 2.51 | 2.46 | 2.30 | 2.19 | 2.07 |
| 4 pairs near 1000 | 996.9 to 1004.0 | 1.82 | 1.72 | 1.60 | 1.52 | 1.47 |

**What step 3 says on the counterfeit.**

- **FE plus strip cannot imply positivity at those L.** The hypotheses "functional equation + all zeros in
  |delta| <= 3/8 + correct zero counting" hold for xi_cf. Its Weil form is negative for L >= L*_cf. So no
  argument from those hypotheses alone can prove Weil positivity at any L >= L*_cf for gamma near 17.6. The
  step-3 claim is the sharper version of this: no positivity at any L > 0 without on-line input.
- **Clusters are easier to detect than single pairs.** At 4 pairs, L* drops by about 20% at height 100 and
  about 30% at height 1000. The minimal L*_cf over all counterfeits is therefore below the single-pair numbers.
- **Zeta's L = 1/2 certificate does separate zeta from the low-lying counterfeit.** L*_cf ≈ 0.34 to 0.43 at
  height 17.6, which is below 1/2. It does so through the Euler product, that is, the exact prime side. The
  strip plays no role. This is the honest positive content of the existing certificates: they exclude a
  first-two-zeros-off-line counterfeit with delta >= 0.05. That is already known from verified zeros.

## 5. Caveats

- **Precision.** Everything is float64. Floors below about 1e-12 are noise, and the threshold for "negative"
  is -1e-10. Explicit-formula cross-checks close to about 0.5% (2000 zero pairs) at heights 0, 14, 50, 100
  and 1000.
- **Test class.** It is polynomial times modulation. L* values are upper bounds. They are converged to about
  0.01 for gamma <= 100, and to about 0.05 at gamma = 1000 with small delta.
- **The "add" world.** It is the brief's scenario. It is realised by xi times a symmetric quartic, so it is
  itself an FE-respecting entire function with N(T) shifted by 2.
- **No Arb, no Lean.** Nothing here is Arb-enclosed or kernel-checked. The verdict in §3 is analytic and
  does not rest on the numerics.

## Reproduce

    cd B/scripts
    PY=[local engine dir]/venv/bin/python
    $PY reconcile.py                     # §1 (about 1 min)
    $PY horizon.py 192 add 14.134725141734694,50,100; $PY horizon.py 224 add 1000; $PY horizon.py 128 replace 14.134725141734694,50,100
    $PY step3.py                         # §3 table
    $PY counterfeit.py 160; $PY cf1000.py 160   # §4
    # core: weil_u.py (exact u-space arch form for modulated complex tests + Chebyshev-exact prime side)

## Addendum 2026-10-11: high-precision values from [owner]-23's Weil ladder

Session [owner]-23 recomputed this form in Arb, at 768 bits for zeta, with exact rational
autocorrelation moments, in the convention of section 0. Source: `gate0/weil_ladder.md`.

- **Section 1 reproduced.** At L = 0.3 the ladder gives 7.5724e-3 (K = 30) and 7.5719e-3 (K = 40). At
  L = 0.5 it gives 9.4120e-7 and 9.3766e-7. These match the table.
- **The L = 0.70 row is now known.** The float64 entry was correctly marked noise. The Arb value is
  4.39e-13, which agrees with the zero-sum column.
- **The floor.** It decays like exp(-(60..80) L^2): 4.3e-20 at L = 0.85 and 6.3e-30 at L = 1. It is
  converged in the basis size only up to L of about 1. There is no step at (log 2)/2, (log 3)/2 or (log 5)/2.
- **Davenport-Heilbronn control.** It used the conductor-5 archimedean side, with no pole terms. DH stays
  positive for unmodulated tests, at 3.4e-5 when L = 1. A test modulated at its off-line height 85.70
  first goes negative for L in [1.860, 1.888], and at 114.16 for L in [2.143, 2.529].
- **What this means for section 2.** Rungs below L of about 1.86 cannot separate zeta from DH. This agrees
  with the detection-horizon picture of section 2.

**Note 2026-10-12.** The scripts no longer depend on `the internal tree-wt-b0`, which has been removed.
`zeros2000.json` and `prime_free_window_numerics.py` are copied into `scripts/` from main at d24a2e74c.
reconcile.py rerun after the change reproduces section 1 (for example 9.4120e-7 at L = 0.5, K = 30).

**Correction 2026-10-12 (from [owner]-23's near-kernel memo, gate3/g3_near_kernel.md).**
- **DH first fails at L ≈ 1.713, not in [1.860, 1.888].** Legendre class: lambda_min = +3.3e-30 at L = 1.71 and
  -5.97e-30 at 1.715. This is stable at N = 192 and 256, at 1536 to 3072 bits, and with doubled quadrature.
- **Why the earlier figure was wrong.** The ladder's 1.860 came from a -1e-10 negativity threshold, which
  cannot see a failure of size 1e-30.
- **What drives the failure.** The off-line quadruple at 85.70: -1.55e-19 against +1.47e-19 from the on-line
  zeros at L = 1.75. The failing vector is low-frequency and Phi-like.
- **So rungs below L ≈ 1.71, not 1.86, cannot separate zeta from DH.**

# HODGE-1 / B: structural inequalities for one-prime Weil positivity, (log 2)/2 < L < (log 3)/2

Agent `one-prime-structure`, 2026-10-12. This is a numerical search. **Nothing here is PROVED unless an
argument is written out next to the claim.** `conjecture1_proved = False`. Every number comes from a script in
`B/src/`, with outputs in `B/out/`. Unless a line says otherwise, the setup is: Legendre basis P_{2k+par}(x/L)
with N = 24 functions per sector, 60-digit mpmath, eigenvalues M-normalised (units of ||g||^2), BLAS pinned to
one thread. The CC kernels are float64 (about 1e-12).

Notation (e9's, from `common.py`):
- K = ARCH - CONST is W_inf on g*g~, with no pole terms.
- The pole term is +2(∫g cosh(u/2))^2 on even g and -2(∫g sinh(u/2))^2 on odd g.
- Q2(g) = f(log 2) + f(-log 2), w2 = log 2/√2.
- G = K + pole - w2 Q2.
- X = K - w2 Q2.
- H = the pole hyperplane of each sector: p.c = 0, where p is ∫φ cosh(u/2) (even) or ∫φ sinh(u/2) (odd).
  H_e ⊕ H_o = {ĝ(i/2) = ĝ(-i/2) = 0}.
- S = K + E is the Sonin-trace form, SoninTr(g) = ||Sϑ(g)||_HS^2 (CC Thm 4.7). E(f) = ∫ f(v) ε(e^{|v|}) dv.
- D(f) = ∫ f(v) δ(e^{|v|}) dv (CC Cor 2.3).

## 0. Anchors and corrections to the reduction

**Floor.** λ_min(G) at L = 0.5 is 9.3766e-7 at N = 20 and 9.3654e-7 at N = 24. Both match e9.
VERIFIED-NUMERICALLY (`anchors.py`).

**Schur scalars at L = 0.549.** The lead's anchors (-1.000000057, 0.99910) are values in the **spline basis
(n = 240)**. `spline_anchor.py 240` reproduces them exactly: ρ_even = -1.00000005701, ρ_odd = 0.999102555. In the
Legendre basis the values are different. That basis is the better one, because its floors are lower.

| N | ρ_even | -1 - ρ_even | ρ_odd |
|---|---|---|---|
| 16 | -1.0000000439 | | |
| 24 | -1.0000000434 | 4.34e-8 | 0.999314 |
| 32 | -1.0000000432 | | 0.999315 |

So the even knife edge is **4.3e-8, not 5.7e-8**.

**Correction to the (H)+(S) criterion, which matters for the controls.** PROVED (linear algebra). We have
det(X + s·2pp^T) = det X·(1 + sρ), with s = +1 (even) and s = -1 (odd). If X|H ≥ 0, then X has at most one
negative eigenvalue, and

    G ≥ 0  ⟺  X|H ≥ 0  and  S_margin := (-1)^{n_neg(X)}·(1 + sρ) ≥ 0.

For the true input this reduces to -1 - ρ_even ≥ 0 (n_neg = 1) and 1 - ρ_odd ≥ 0 (n_neg = 0). For fake inputs in
the odd sector, X can have a negative eigenvalue (q = 2.1 does). Then "ρ_odd ≤ 1" is the wrong test: ρ = -0.27
passes it while the form fails. `structure.py` records `S_margin`.

**Polynomial-basis artefact (important for anyone repeating Candidate 1).** -E and -D are compact forms in g. Their
negative directions are g = k' - k/2 where k ∈ L^2(I) does not vanish at ±L, so g has spikes at the ends. A
polynomial g-basis cannot see them. It reports min(-E|H) ≈ +1e-4 at L = 0.52 to 0.549, when -E|H is in fact
indefinite there.

The correct test is on the k-side. Write g = k' - k/2, k ∈ C_c(I). Then -E(g*g~) = 2ε'(1+)(||k||^2 - <k, K_I k>)
(CC Prop 5.5 / ArchS8), and the class conditions are:
- ĝ(-i/2) = 0 ⟺ ∫k e^{u/2} = 0;
- ĝ(0) = 0 ⟺ ∫k = 0.

`check_lift.py` confirms that the two sides agree to 2e-5 on random g ∈ H. `hside.py` reproduces CC (127):
λ(K_I) = 1.05156, 0.68651 and 0.02875 against CC's 1.05158, 0.686494 and 0.0288921. It also reproduces main's
one-condition crossing L = 0.2791.

## Candidate 1: the hyperplane step (H) through the Sonin trace

**1a. S_L = SoninTr itself, i.e. K - w2Q2 ≥ S ≥ 0 on H. DEAD, PROVED to fail for every L > (log 2)/2.**

Argument. K - w2Q2 - S = -E - w2Q2. -E is compact. Q2 = τ + τ* has eigenvalue +1 on every g = h + τh, where h is
supported in the left strip [-L, L - log 2]. Take such g_n with h_n oscillating faster and faster. Then g_n ⇀ 0,
and a correction of size o(1) puts g_n in H (two linear conditions). So -E(g_n) → 0 while
-w2 Q2(g_n) = -w2||g_n||^2. The infimum is ≤ -w2 < 0. Numerically, λ_min(-E - w2Q2|H) = -0.48 at L = 0.549.

**1b. Split: K - w2Q2 = (S - w2Q2) + (-E). Each piece must be ≥ 0 on the class.**

(i) -E ≥ 0 on the class. This is CC Thm 1 type: λ_max(K_I | class) ≤ 1. Crossing points (`hside_cross.py`, Nyström
with n = 600 and n = 900, which agree to 1e-5). VERIFIED-NUMERICALLY.

| class | condition on k | -E ≥ 0 holds for L ≤ |
|---|---|---|
| one condition ĝ(i/2) = 0 | none | 0.27913 (matches main's 0.279) |
| CC two-condition ĝ(i/2) = ĝ(0) = 0 | ∫k = 0 | **0.50575** |
| H_e ⊕ H_o (our (H)) | ∫k e^{u/2} = 0 | **0.50400** |
| H_e∩{∫g = 0} ⊕ H_o | both | 0.57655 (covers the window) |

Side result: **CC Theorem 1 (W_inf ≥ SoninTr on the two-condition class) holds numerically up to L = 0.5057, not
only up to 2L = log 2.** The margin λ_max(K_I|CC2) is 0.687 at L = 0.3466 and 0.923 at L = 0.45.

(ii) S - w2Q2 ≥ 0 on the class. The polynomial basis is valid here because S is coercive. VERIFIED-NUMERICALLY
(`classpos.py`, `structure.py`).

| L | 0.36 | 0.38 | 0.39 | 0.40 | 0.45 | 0.47 | 0.48 | 0.549 |
|---|---|---|---|---|---|---|---|---|
| even H | 0.133 | 0.0447 | 0.0029 | -0.034 | -0.141 | -0.155 | -0.159 | -0.166 |
| odd H | 0.447 | 0.409 | 0.389 | 0.365 | 0.137 | 0.022 | -0.030 | -0.252 |
| even H∩{∫g = 0} | 0.727 | 0.614 | 0.581 | 0.557 | 0.495 | 0.473 | 0.456 | 0.090 |
| truth K - w2Q2, even H | 0.478 | 0.342 | 0.279 | 0.225 | 0.066 | 0.036 | 0.026 | 0.00096 |

- On our H, the split reaches **L1 = 0.390**. The even sector binds: S - w2Q2 has λ_min = +0.0029 at 0.39 and
  -0.034 at 0.40.
- On H_e∩{∫g = 0} ⊕ H_o, the split reaches L1 ≈ 0.475, with the odd sector binding. That class adds the condition
  ∫g_e = 0, which Weil positivity does not supply.
- **N-convergence:** λ_min(K - w2Q2|H) agrees to 1e-4 at N = 16, 24 and 32 (`out/run_N16_32.txt`).

**Controls.** Every candidate here is an exact sufficient condition, so it fails wherever (H) fails. Examples:

| L | input | (H), even H | S - w2Q2 |
|---|---|---|---|
| 0.549 | q = 2.1 | -0.0695 | fails |
| 0.549 | q = 2.5 | -0.165 | fails |
| 0.549 | 1.05 w2 | -0.0066 | fails |
| 0.50 | q = 2.1 | -0.038 | fails |

But **(H) itself holds for most fakes.**

| L | q = 1.9 | q = 2.1 | 1.05 w2 |
|---|---|---|---|
| 0.45 | 0.108 | 0.062 | 0.055 |

The weight reach of the truth on even H is c_hi/w2:

| L | c_hi/w2 |
|---|---|
| 0.40 | 1.906 |
| 0.45 | 1.284 |
| 0.50 | 1.064 |
| 0.549 | 1.0064 |

So (H) cannot carry the prime specificity for L ≤ 0.50. See Candidate 4.

**Verdict:**
- 1a is DEAD (proved).
- 1b is PROMISING only as a conceptual route to (H) on (0.3466, 0.390]. It is CC-shaped. It needs (i) the K_I bound
  at |I| ≤ 0.78 on the class ∫k e^{u/2} = 0, where the margin is 1 - λ_max ≥ 0.21. It also needs (ii)
  SoninTr ≥ w2 Q2 on H, and for (ii) I have no proof idea beyond the numbers. Candidate 2b dominates 1b.

## Candidate 2: control of Q2

**2a. Exact structure.** PROVED (elementary).
- For L < log 2 the strips [-L, L - log 2] and [log 2 - L, L] are disjoint.
- τ is a partial isometry from the left strip onto the right strip, and Q2 = τ + τ* has spectrum {-1, 0, 1}.
- Hence |Q2(g)| ≤ 2||g_left||·||g_right|| ≤ ||g·1_strips||^2. The overlap is 2L - log 2.

Singular values of the compressed shift in the degree-<N basis (`structure.py shift`). The count of singular values
above 0.5 grows linearly in N, with no gap:

| L | N = 16 | N = 32 | N = 48 | N = 64 |
|---|---|---|---|---|
| 0.40 | 3 | 5 | 8 | 10 |
| 0.549 | 5 | 9 | 13 | 18 |

**The "top singular vectors" two-space argument is DEAD.** The top space is infinite-dimensional (σ = 1 with
infinite multiplicity), so no finite top space captures Q2. Numerically, the |Q2|-split always picks k = N - 2 and
still gives a negative bound (-0.13 at 0.549).

**2b. Strip bound (best candidate for (H)).** PROVED: K - w2Q2 ≥ K - w2Π, where Π is multiplication by 1_strips.
VERIFIED-NUMERICALLY (`strip_bound.py`):

| L | 0.36 | 0.40 | 0.45 | 0.47 | 0.4725 | 0.475 | 0.4775 | 0.48 | 0.50 |
|---|---|---|---|---|---|---|---|---|---|
| λ_min(K - w2Π \| even H) | 0.477 | 0.223 | 0.0606 | 0.0166 | 0.0112 | 0.0057 | 0.00015 | -0.0054 | -0.053 |
| c*/w2 (even) | 4.00 | 1.90 | 1.250 | 1.069 | 1.047 | 1.024 | 1.0006 | 0.977 | 0.787 |
| λ_min(K - w2Π \| odd H) | 0.771 | 0.590 | 0.431 | 0.330 | | | 0.291 | 0.278 | 0.178 (-0.025 at 0.549) |

- **(H) follows from the prime-free inequality K ≥ w2·1_strips on H for L ≤ L1 = 0.4775.** The even sector binds.
- The bound is nearly sharp at 0.45: the strip reach is 1.250 against the truth's 1.284. The (H)-critical
  direction lives in the strips.
- K ≥ c·1_strips is an archimedean uncertainty inequality with no prime in it.
- Going through Sonin (S - w2Π on H, together with -E ≥ 0 from 1b(i)) reaches only L ≈ 0.389.
- Full sector, K + pole - w2Π ≥ 0. This is sufficient for **positivity itself**. It holds at L = 0.36 (even
  7.8e-4, odd 7.1e-3) and fails at 0.362 (odd -0.0048). The even sector holds to 0.37 (2.4e-4). So positivity on
  **(0.3466, 0.361]** reduces to the prime-free statement A ≥ w2·1_strips. That statement still carries the pole,
  so it is certificate territory (KWin-type), not a conceptual proof.

**2c. Low/high split by the K-spectrum on H** (`two_space_kmin.py`). V is the bottom k eigenvectors of K|H.

    X ≥ [[a, -w2β], [-w2β, κ_{k+1} - w2]],  with |Q2| ≤ 1 on W (2a).

With **k = 1** this is a rank-one-plus-coercivity argument, and it gives (H) at these values:

| L | even | odd |
|---|---|---|
| 0.40 | 0.177 | 0.643 |
| 0.45 | 0.0416 | 0.383 |
| 0.47 | 0.0030 | 0.257 |
| 0.50 | -0.062 | |

At L = 0.45 the k = 1 bound is 0.0424, 0.0416 and 0.0413 at N = 16, 24 and 32, so it has converged. At 0.549 even,
no k < 21 works. So L1 ≈ 0.47. The pen-and-paper inputs are three numbers per L: κ_1 and κ_2 of K|H, and
β = ||P_⊥ Q2 v_1||. At L = 0.45 these are κ_2 = 0.902 and β = 0.24. Caveat: the κ are Ritz values, so they are
upper bounds. A proof needs lower bounds for them, for example by prolate comparison.

**Verdict:**
- 2a's top-singular-vector route is DEAD.
- 2b is **PROMISING for (H)** on (0.3466, 0.4775]. Its margin at L = 0.45 is 0.061||g||^2, and the step that
  removes the prime is proved.
- 2c is PROMISING for (H) on (0.3466, ~0.47]. It is the most "hand-sized" form.
- Neither gives positivity: see Candidate 3.

## Candidate 3: the Schur scalar ρ_even(L)

Source: `schur_scan.py 24`, analysed in `schur_analysis.py` and `out/schur_analysis_N24.txt`. The columns below are
-1 - ρ_even, the same quantity with no prime (w = 0), and the Lanczos steps needed to resolve the margin to 1e-3.

| L | -1-ρ_even | no prime | Lanczos | L | -1-ρ_even | no prime | Lanczos |
|---|---|---|---|---|---|---|---|
| 0.30 | 7.39e-3 | 7.39e-3 | 8 | 0.45 | 1.32e-5 | -7.7e-3 | 13 |
| 0.3466 | 1.20e-3 | 1.20e-3 | 9 | 0.50 | 7.38e-7 | -4.6e-2 | 15 |
| 0.36 | 7.55e-4 | 9.70e-4 | 9 | 0.52 | 2.72e-7 | -8.1e-2 | 16 |
| 0.40 | 1.54e-4 | 5.70e-4 | 10 | 0.54 | 8.24e-8 | -0.141 | 18 |
| 0.41 | 9.88e-5 | 7.9e-6 | 10 | 0.549 | 4.34e-8 | -0.182 | 18 |

VERIFIED-NUMERICALLY:
- **Monotonicity.** The margin is strictly decreasing on the 27-point grid 0.30 to 0.5493, in both sectors.
- **Size.** |ρ_even + 1| > 1e-3 only for L ≤ 0.352, which is the log-interpolated crossing. Inside the window that
  leaves only (0.3466, 0.352]. Everywhere else the margin is near the edge.
- **Decay.** log(margin) is close to -57.0 L^2 + const on the window, with max residual 0.13. The local slope in L is
  -38 near 0.35 and -58 near 0.53. The interpretation is CONJECTURED: this is the scale of how small an entire
  function of type L can be on the zeros (γ_1 = 14.13) when ĝ(i/2) = 1. Here m_W = 2/ρ + 2 is exactly
  min{W(g) : ∫g cosh(u/2) = 1}.
- **The prime hurts the even scalar for L ≤ 0.40 and is needed for L ≥ 0.411.** At L = 0.411, A alone fails in the
  even sector, consistent with e9's 0.40 to 0.42. In the odd sector it always helps: dρ_odd/dw goes from -0.09 at
  0.36 to -17 at 0.549.
- **Resolvent structure.** ρ_even is a cancellation between O(1) pieces. The negative mode contributes -1.025 and
  the positive modes +0.025 at 0.549. Resolving it to 1e-3 of the margin takes 9 Krylov steps at the window start
  and 18 at 0.549. No small Gram matrix captures it, and a hand bound would need relative accuracy of 1e-3 at
  L = 0.35 and 4e-8 at 0.549.

**Verdict: DEAD as a structural (hand-boundable) inequality beyond L ≈ 0.352.** Two caveats:
- **It is a pole problem, not a prime problem.** The margin is already 1.2e-3 at L = (log 2)/2 with no prime. A
  conceptual proof of (S) does not exist even on the prime-free window: CC handle only the pole-free class, and
  KWin is a certificate.
- On (0.3466, 0.352], (S) has margin ≥ 1e-3. It is "comfortable" only relative to 1e-8.

## Candidate 4: specificity

Fake inputs are the lag log q with natural weight log q/√q, or the true lag with 1.05 w2. Source:
`out/controls_summary.txt`.

Where positivity fails, and in which step:

| L | q = 1.9 | q = 2.1 | q = 2.5 | 1.05 w2 |
|---|---|---|---|---|
| 0.36 | fails, (S) even (-3.4e-3); (H) ok | inactive | inactive | holds |
| 0.40 | fails, (S) even | fails, (S) odd (n_neg = 1); (H) ok | inactive | holds (S 1.9e-5) |
| 0.45 | fails, (S) | fails, (S) | inactive | fails, **(S) only** (-4.5e-4); (H) 0.055 |
| 0.50 | fails, (S) | fails, (H) and (S) | fails, (S) | fails, (S); (H) 0.0026 |
| 0.52 to 0.549 | fails | fails, (H) and (S) | fails, (H) and (S) | fails, (H) and (S) |

- **For L ≤ 0.50 the knowledge of the prime lives entirely in the Schur scalar (S).** (H) passes for the fakes.
- Every candidate in 1b and 2 is a rigorous sufficient condition for (H), so it automatically fails where (H)
  fails. It also cannot detect fakes where (H) holds, and it should not.
- The full-sector strip bound (2b) is a sufficient condition for positivity, so it fails on every fake where
  positivity fails. Example: q = 1.9 at 0.36 gives -0.0067.
- **No candidate passes a fake where positivity fails.** That is automatic, not evidence of a mechanism.
- A mechanism that is specific to q = 2 would have to sit inside (S). None was found.

## Summary for Gate 0

| candidate | inequality | holds for L ≤ (margin) | controls | verdict |
|---|---|---|---|---|
| 1a | K - w2Q2 ≥ SoninTr on H | never (PROVED) | n/a | DEAD |
| 1b | (S - w2Q2 ≥ 0) and (λ_max(K_I \| ∫k e^{u/2} = 0) ≤ 1) ⇒ (H) | 0.390 (even S - w2Q2 = 0.0029 at 0.39) | fails where (H) fails | PROMISING for (H) only |
| 2a | top singular vectors of τ | no gap; count ∝ N | n/a | DEAD |
| 2b | K ≥ w2·1_strips on H ⇒ (H) | **0.4775** (0.061 at 0.45) | fails where (H) fails | PROMISING for (H) only |
| 2b' | A ≥ w2·1_strips (full sector) ⇒ positivity | 0.361 (odd 7.1e-3 at 0.36, even 7.8e-4) | fails on fakes | a reduction to a prime-free statement that still contains the pole |
| 2c | k = 1 low/high split by K on H ⇒ (H) | ~0.47 (even 0.0416 at 0.45) | fails where (H) fails | PROMISING for (H) only |
| 3 | hand bound on ρ_even ≤ -1 | margin > 1e-3 only to 0.352; ~ e^{-57L^2} | specificity lives here | DEAD past ~0.352 |

**Gate-0 reading (my recommendation): the full GO criterion is NOT met.** Positivity requires (H) and (S).
- (H) has PROMISING structural routes (2b, 2c, 1b) up to L1 ≈ 0.4775.
- (S) is the pole step, and it has no conceptual proof even without the prime.
- The obstruction: on the whole window the (S) margin is ≤ 1.2e-3 (at L = 0.3466) and falls to 4.3e-8 (at 0.549).
  It is about 1e-3 at L = 0.352, which is the last point where a hand estimate is conceivable.

A Phase-1 target that *is* within reach: **"Weil positivity on the pole-free class H_e ⊕ H_o with the prime 2
inside, for (log 2)/2 < L ≤ 0.4775", via 2b.** This is the CC Thm 1 analogue with the first prime inside. It is a
conceptual statement. It is non-specific to the prime, because the statement itself holds for q = 1.9 and 2.1 at
L = 0.45.

## Reproduction

    cd hodge1/B/src; PY=[local engine dir]/venv/bin/python
    $PY anchors.py 24                      # floor 9.37e-7 @0.5, rho at 0.549 (Legendre)
    $PY spline_anchor.py 240               # lead's spline anchors -1.00000005701 / 0.999102555
    $PY cc_kernels.py                      # prolates, eps'(1+) = 22.99647568387 (ArchS10: ...387053)
    $PY cc_forms.py calib 24               # K+D >= 0, S >= 0 (CC Cor 2.3, Thm 4.7)
    $PY check_lift.py 0.549                # g-side vs k-side -E agree (2e-5)
    $PY hside.py 0.3466,...,0.549 400; $PY hside_cross.py      # -E / -D on the classes (Cand. 1b(i))
    $PY structure.py run L N               # floor, (H), rho, S_margin, Sonin split, controls -> out/rec/
    $PY structure.py shift 0.36,0.40,0.45,0.50,0.549 16,32,48,64   # compressed-shift singular values
    $PY classpos.py 24 <L list>            # weight reach on H / H+mean for K, S, K+D
    $PY strip_bound.py 24 <L list>         # Cand. 2b
    $PY two_space_K.py 24 <L list>; $PY two_space_kmin.py 24 <L list>   # Cand. 2c
    $PY schur_scan.py 24 <L list>; $PY schur_analysis.py 24            # Cand. 3

Copied from e9 (read-only originals), with only the paths changed: `one_prime.py`, `weil_form.py` and
`gram_experiments.py`. `prolate_cc_ref.py` is from main, kept for reference. Form caches are in `B/scratch/forms`.

---

# Round 2 (2026-10-12): Sonin slack first, then the follow-ups from e9, #699 and the literature map

This round adds the following scripts:
- `src/strategy_checks.py`, which writes `out/gamma_N24.txt`, `out/temple_N32.txt`, `out/temple_conv.txt` and
  `out/cont_N24.txt`;
- `src/zeros_check.py`, which writes `out/zeros_check.txt`.

Results are given for L ≤ 0.45 first, as e9 asked.

## R1. Sonin slack on the window (the #699 identity)

**The "Sonin slack" is the Weil form itself.** PROVED (algebra). With SoninTr = archW + Re E_plus (ArchS7.cc_thm47,
any support):

    SoninTr - Re E_plus + pole - w2 Q2 = K + pole - w2 Q2 = G,

since archW = K on the window. So the measurement against the true floor is the floor itself: 1.62e-5 at L = 0.45
and 5.65e-8 at L = 0.549 (§0). The question with content is whether SoninTr - Re E_plus + pole = A dominates the
prime. That is item 8:

    gamma(L) = sup |w2 Q2| / A   (two-sided; needs A > 0)
    gamma+(L) = sup w2 Q2 / A   (W ≥ 0 iff gamma+ ≤ 1 while A > 0)

Values per sector, N = 24, 60 digits, VERIFIED-NUMERICALLY:

| L | λ_min A even | gamma+ even | gamma even | λ_min A odd | gamma+ odd | gamma odd |
|---|---|---|---|---|---|---|
| 0.35 | 1.23e-3 | 0.174 | 0.174 | 0.0628 | 0.088 | 0.193 |
| 0.36 | 1.08e-3 | 0.424 | 0.424 | 0.0333 | 0.150 | 0.811 |
| 0.37 | 1.06e-3 | 0.652 | 0.652 | 4.6e-3 | 0.188 | **9.49** |
| 0.38 | 1.05e-3 | 0.808 | 0.808 | **-0.024 (A not > 0)** | - | - |
| 0.40 | 6.3e-4 | 0.947 | 2.08 | -0.078 | - | - |
| 0.41 | 8.6e-6 | 0.972 | 243 | -0.104 | - | - |
| 0.42 | **-1.0e-3** | - | - | -0.130 | - | - |
| 0.45 | -7.4e-3 | - | - | -0.205 | - | - |

**Verdict on Strategy I: DEAD past L ≈ 0.375 (2L ≈ 0.75).**
- The domination form, gamma < 1, crosses 1 between L = 0.36 and 0.37 in the odd sector.
- Beyond about 0.375 (odd) and 0.411 (even), A is not positive. There the prime term must actively help, so no
  inequality of the form "Sonin + pole surplus ≥ |prime|" can hold.
- This refutes the literature map's CONJECTURED reach of 2L ≈ 0.8 (L = 0.40). The one-sided gamma+ stays below 1
  until A itself fails, but that is just positivity restated.

**Two-scale coupling. PROVED: ||P_S ϑ(2) P_S|| = 1 on L^2(R)_ev,** where S = S(1,1) is Sonin space and ϑ(2) is the
unitary dilation.
- Take ξ in S(1,2): ξ = 0 on |x| < 1 and ξ^ = 0 on |y| < 2.
- Then ϑ(2)ξ vanishes on |x| < 2, and its Fourier transform, a dilate of ξ^, vanishes on |y| < 1. So ϑ(2)ξ ∈ S(1,1)
  and P_S ϑ(2) P_S ξ = ϑ(2)ξ, which has norm ||ξ||.
- S(1,2) ≠ {0}, because Sonin spaces S(a, b) are infinite-dimensional for all a, b > 0 (the standard fact used by
  CC/CCM).

This proves the literature map's conjecture that the pure Sonin compression of the prime coupling has norm 1.
Together with R1, any gain must come from the window, that is, from the ϑ(g) side with supp g ⊂ [-L, L]. The
Sonin structure alone gives none. The "pure compression versus SoninTr slack" candidate is therefore DEAD.

## R2. Strategy II (Schur/Temple), proxy version, L ≤ 0.45

**The CCM radical vector E(h_λ) (2511.22755, (7.5)-(7.6)) was NOT built in this round.** I did not reconstruct
its normalisation with confidence.

Proxy: the trial vector is the lowest Ritz vector of the full even form G (pole included exactly, as e9 requires)
on the first n even Legendre functions. Its residual is measured in the N = 32 space. The Temple bound is
T = ρ - ||r||^2/(μ2 - ρ). VERIFIED-NUMERICALLY.

| L | λ1 | μ2 (Temple denominator) | n = 4 T | n = 8 T | n = 12 T | overlap (n = 8) |
|---|---|---|---|---|---|---|
| 0.36 | 8.50e-4 | 0.601 | 8.19e-4 | 8.40e-4 | 8.45e-4 | 1 - 1e-6 |
| 0.40 | 1.81e-4 | 0.307 | 7.97e-5 | 1.65e-4 | 1.75e-4 | 1.000000 |
| 0.45 | 1.62e-5 | 0.0957 | -7.4e-5 | **7.6e-6** | 1.26e-5 | 1.000000 |

- **An 8-dimensional trial (degree ≤ 14) already gives a positive Temple bound at L = 0.45.** At L = 0.40, n = 4
  suffices, and at 0.36, n = 4 gives 96 % of λ1. The trial overlaps the ground state to better than 1e-6.
- Controls behave correctly:

| L | input | n = 16 Temple bound | λ1 |
|---|---|---|---|
| 0.36 | q = 1.9 | -4.12e-3 | -4.09e-3 |
| 0.45 | q = 2.1 | -7.71e-3 | -7.33e-3 |
| 0.45 | 1.05 w2 | -6.3e-4 | -5.9e-4 |
| 0.40 | 1.05 w2 (truth positive) | 1.6e-5 | 2.2e-5 |

  At L = 0.40 with 1.05 w2 the bound needs n ≥ 10 to turn positive.
- **Caveats.** These are what separates this from a proof.
  1. The residual is truncated. ||r|| for n = 8 at L = 0.45 is 8.13e-4, 8.96e-4 and 9.27e-4 at N = 16, 24 and 32
     (`out/temple_conv.txt`). It is converging slowly from below. With ||r|| = 1.0e-3 the bound is still
     +6.1e-6. The true L^2 residual needs an analytic tail bound for K applied to a polynomial with endpoint jumps.
  2. μ2 is a Ritz value, which is an upper bound. Temple needs a rigorous lower bound for μ2, for example from
     (H)-type positivity on the complement.
- **Verdict:** PROMISING for L ≤ 0.45, as a low-dimensional verification. It is "conceptual up to one scalar" only
  in the sense that one 8-vector plus two error bounds suffices. This supports the literature map's CONJECTURED
  reach of 2L ≤ 0.9 for Strategy II. The margin is thin: 7.6e-6 out of 1.6e-5 at n = 8. It is the Schur/pole step
  in disguise, because the trial must resolve the knife-edge direction.

## R3. Strategy III (continuation), item 6

Source: `strategy_checks.py cont 24`, on a grid of step 0.01 (step 0.005 not run). v is the even ground state,
normalised so ∫v^2 = 1.

| L | floor | κ = -d log λ/dL | v(L)^2 |
|---|---|---|---|
| 0.32 | 3.49e-3 | 38.7 | 1.00e-2 |
| 0.35 | 1.19e-3 | 31.9 | 2.88e-3 |
| 0.40 | 1.81e-4 | 42.4 | 5.84e-4 |
| 0.45 | 1.62e-5 | 54.6 | 6.71e-5 |
| 0.47 | 5.19e-6 | 58.3 | 2.19e-5 |
| 0.50 | 9.37e-7 | 52.7 | 3.84e-6 |
| 0.53 | 2.08e-7 | 59.2 | 8.92e-7 |

- κ lies between 32 and 59 and is not monotone. The bump near 0.47 and the dip near 0.51 are at the 1 % basis
  noise of the floors, so the finite differences are rough.
- v(L)^2 tracks λ: v(L)^2/λ ≈ 2.4 to 4.3. κ/v(L)^2 grows from 4e3 to 7e7, so there is no constant
  Hadamard-type ratio.
- **Verdict: CONJECTURED-only.** Strategy III needs an a-priori upper bound κ ≤ 60, and κ is the derivative of the
  quantity being bounded. No route to such a bound was found.

## R4. Item 9: the RH-side reading of the Schur scalar

Source: `zeros_check.py 1500`. The (S)-minimiser c* = X^{-1}p/(p^T X^{-1} p) satisfies G(c*) = m_W = 2/ρ + 2. Its
zero sum, Σ_{γ>0} 2 ĝ(γ)^2 over 1500 zeros plus a density tail, reproduces m_W:

| L | m_W | zero sum | rel. diff | share of γ1 | share of γ1..γ5 |
|---|---|---|---|---|---|
| 0.36 | 1.5096e-3 | 1.5093e-3 | 2e-4 | 2.8 % | 70 % |
| 0.40 | 3.0826e-4 | 3.0822e-4 | 1.4e-4 | 0.8 % | 56 % |
| 0.45 | 2.6316e-5 | 2.6315e-5 | 1.5e-5 | 0.1 % | 39 % |
| 0.50 | 1.4768e-6 | 1.465e-6 | 8e-3 (tail quadrature warning) | 0.01 % | 53 % |

**Refinement of e9's caution 2.**
- The margin is set by the low zeros collectively, not by γ1 = 14.13 alone.
- The minimiser places an approximate zero of ĝ at γ1: ĝ(γ1)^2 = 1.4e-8 at L = 0.45, carrying 0.1 % of the sum.
- The remaining mass sits on γ2..γ5 and the tail.
- So a conceptual lower bound must control a whole interpolation problem: ĝ of type L with ĝ(i/2) = 1, small on
  the first several ordinates at once.
- This is CONJECTURED as the mechanism. The numbers above are VERIFIED-NUMERICALLY.

## R5. e9's cautions, applied

1. **Basis.** Done in §0. Legendre gives margins 4.34e-8 (even) and 6.86e-4 (odd) at 0.549, against the spline
   values 5.70e-8 and 8.97e-4. These differ by 24 %, not 1 %. The Legendre values are converged: the even margin is
   4.39e-8, 4.34e-8 and 4.32e-8 at N = 16, 24 and 32. **Use the Legendre value; the spline anchor is superseded.**
2. **The scalar.** See R4.
3. **The hyperplane step is comfortable.** This holds for the truth: K alone on even H is 0.083 and on odd H is 0.38
   at 0.549. But note that (H) with the prime has an even weight margin of only 0.64 % at 0.549 (c_hi/w2 = 1.0064),
   against 28 % at 0.45. The zeta-overlap starting vector (CC Lemma 6.4) was not tested in this round.
4. **Target 2L ≤ 0.9.** On (log 2/2, 0.45] these are covered, all VERIFIED-NUMERICALLY:
   - (H) by the strip bound (2b), with margin 0.061 at 0.45, and by the k = 1 split (2c), with margin 0.042;
   - (S) and positivity by Temple with an 8-dimensional trial (R2), with margin 7.6e-6 out of 1.62e-5 at 0.45.
   - **The open conceptual piece remains the Temple residual and μ2 bounds, which is the pole step.**
5. **DH.** Candidates that drop the pole are relevant only to (H): 1b, 2b and 2c. They are marked as (H)-only and
   cannot give positivity. Strategy I keeps the pole exactly but is DEAD by R1. Strategy II keeps it and is alive
   to 0.45.

## Updated summary for Gate 0

- No conceptual proof of full positivity on any interval.
- Best structure on (0.3466, 0.45]:
  - (H) via the strip bound (proved reduction, prime-free inequality, margin ≥ 0.061);
  - (S) via a Temple bound with an 8-dimensional explicit trial, conditional on two error bounds: the L^2 residual
    tail and a μ2 lower bound.
- Dead: Strategy I (Sonin domination) past 2L ≈ 0.75, and the pure two-scale Sonin compression (norm 1, PROVED).
- Strategy III has no bound on κ.

Not done:
- the CCM vector E(h_λ);
- the CC ζ starting vector;
- step-0.005 κ grid;
- literature items 5 and 7;
- DH Temple control (DH's floor is about 0.2, so it is trivially positive).

`conjecture1_proved = False`.

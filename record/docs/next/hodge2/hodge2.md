# HODGE-2: Weil positivity with two primes inside, S = {∞, 2, 3} (track 1, agent `hodge2`, 2026-10-14)

**Summary (6 lines).**
1. COMPUTED: the pole-free margin λ_min(W|H) falls from 9.4e-4 at L = 0.5493 to 6.6e-5 (0.60), 2.3e-6 (0.65), 9.9e-8 (log 2), 7.4e-10 (0.75) and 3.3e-12 (log(5)/2). That is about exp(10.6 − 56 L²), the same Gaussian law as the full form. The full form's margin is 1.6e-9 at 0.60 and 3.9e-11 at 0.65.
2. Certifiable, but heavy. A KWin2-style direct certificate with the comb {2, 3} in the symbol needs T ≥ 2π·e^{c₂+c₃} ≈ 60, because the comb costs its full mass Σc_n = 2.25 in β₀. It works at L = 0.60 (T = 70, N = 60/59, floor 2.6e-5) and at 0.65 (T = 70, N = 67/65, floor 7.9e-7). R is about 100–110 digits. Cost: about 20–40× HODGE-1 1b-B. Past log 2 (comb {2,3,4}, Σc = 2.94), it is infeasible.
3. Structure: the two-prime identity is trivial (PROVED). The new fact is that the prime-specific content has left the pole Schur scalar. The pole-free step H is now itself prime-specific: q₃ = 3.001, w₃·1.001 and q₂ = 2.001 all break W|H at L = 0.65. The strip/Sonin relaxations are dead in this window.
4. The newest prime is nearly invisible to the minimiser: its strip carries < 5e-4 of the minimiser's mass. So p = 3 is pinned 10²–10⁴ times more loosely than p = 2. The 2–3 "interaction" is O(1) but carries no structure: no S-unit or log 3/log 2 signal, and the true q sits near one wall of its positivity interval (first-order law), not at an extremum.
5. Controls: unimodular twists on p = 2 or 3 break positivity (full form: |θ₂| ≥ 1e-3 at 0.60; |θ₃| ≥ 1e-3 at 0.65), which is explicit-formula bookkeeping. Davenport–Heilbronn, however, is comfortably POSITIVE here (λ_min 0.138 at 0.60, 0.082 at 0.65, 0.017 at 0.75). That is more than its genuine sibling L(s, χ₅). So positivity on these windows cannot separate ζ from DH, and the gate-12 kill test cannot be met below L ≈ 1.7.
6. Recommendation: do NOT do a HODGE-2 Lean extension now. It would move the RH-reduction window from 0.5493 to about 0.60–0.65, at 20–40× the cost of 1b-B, with zero RH content. Nothing in the two-prime structure points beyond verification. `conjecture1_proved = False`.

**Labels.**
- PROVED: an argument is given here.
- COMPUTED: from a script in `src/`, output in `out/`, with the discretisation stated.
- CITED: with the source.
- CONJECTURED, UNVERIFIED and ESTIMATE are as named.

All numerics are float64 with BLAS pinned to one thread; mpmath is used for constants and Gram eigenvalues. Margins below about 1e-13 are at the float64 floor, and I flag them.

---

## 1. Setup and validation

**The forms** (`src/wcore.py`, `src/pwmulti.py`; conventions identical to HODGE-1/C `pw.py`, which is copied verbatim):
- f = g ∗ g̃.
- K is the archimedean form without poles.
- POLE = 2 Re(U V̄), with U = ∫g e^{x/2} and V = ∫g e^{−x/2}.
- The prime side is Σ_{n ≤ e^{2L}} (Λ(n)/√n)(f(log n) + f(−log n)).

The two-prime windows:
- for (log 3)/2 < L < log 2 = (log 4)/2, the lags are log 2 and log 3;
- for log 2 < L < (log 5)/2 = 0.8047, the lag log 4 is added, with weight Λ(4)/2 = (log 2)/2.

H is the two-condition pole-free class U = V = 0, which is H_e ⊕ H_o. W|H means the form K − Σ w_n Q_n on H. "Full" means K + POLE − Σ w_n Q_n on the sector.

**Bases.**
- **Truth.** HODGE-1/C's discontinuous piecewise-Legendre basis. Its mesh includes ±L, 0 and the strip edges ±|log n − L| of every lag, with geometric grading. It is converged to 4–6 digits at n = 270 against n = 528 to 1300.
- **Certificate-relevant.** The global Legendre basis P_k(x/L), as in the HODGE-1 numerics and KWin2. It converges only algebraically, about 1% at n = 128, because the minimiser has kinks at the strip edges.

**Anchors reproduced (COMPUTED, `out/validate.txt`, `out/validate_pw.txt`).**

| Anchor | Source | Reference value | Reproduced |
|---|---|---|---|
| W\|H at L = 0.45, even/odd | D's truth (B's 60-digit K, N = 24) | 0.066161 / 0.483559 | 0.0661614 / 0.4835590 (global Legendre, n = 48) |
| W\|H two-condition even class at 0.45 | 23's | 0.066128 | 0.066128 (n = 64) |
| Full floor at L = 0.5 | C | 9.3317e-7 | 9.3317e-7 (piecewise) |
| Full floor at 0.549 | PLAN | 5.63e-8 | 5.617e-8 |
| W\|H at 0.75 | gate 12 (CITED, ASSESSMENT §19.1) | 7.5e-10 | 7.39e-10 |

The global Legendre and piecewise bases agree on W|H to about 1% for L ≤ 0.80 (`out/crosscheck.txt`).

## 2. The margins on the two-prime windows (COMPUTED, `out/scan.txt`; piecewise p = 10, nsub = 4, grade = 4)

| L | lags n | W\|H even | W\|H odd | full even | full odd |
|---|---|---|---|---|---|
| 0.5493 | 2 | 9.45e-4 | 3.31e-2 | 5.53e-8 | 1.49e-5 |
| 0.555 | 2, 3 | 7.35e-4 | 2.51e-2 | 3.83e-8 | 1.06e-5 |
| 0.58 | 2, 3 | 2.09e-4 | 8.42e-3 | 6.77e-9 | 2.29e-6 |
| **0.60** | 2, 3 | **6.61e-5** | 3.33e-3 | **1.60e-9** | 5.94e-7 |
| 0.62 | 2, 3 | 1.83e-5 | 1.18e-3 | 3.87e-10 | 1.44e-7 |
| **0.65** | 2, 3 | **2.30e-6** | 1.84e-4 | **3.94e-11** | 1.83e-8 |
| 0.68 | 2, 3 | 3.07e-7 | 2.55e-5 | 2.46e-12 | 1.49e-9 |
| 0.6931 | 2, 3 | 9.86e-8 | 1.09e-5 | 7.5e-13 | 4.76e-10 |
| 0.70 | 2, 3, 4 | 5.50e-8 | 6.50e-6 | 4.1e-13 | 2.54e-10 |
| 0.72 | 2, 3, 4 | 9.21e-9 | 1.28e-6 | ~8e-14 (floor) | 4.40e-11 |
| 0.75 | 2, 3, 4 | 7.39e-10 | 9.12e-8 | below the float64 floor | 3.35e-12 |
| 0.80 | 2, 3, 4 | 5.29e-12 | 9.75e-10 | below the float64 floor | ~1e-14 (floor) |
| 0.804 | 2, 3, 4 | 3.30e-12 | 6.80e-10 | below the float64 floor | below the float64 floor |

**The margin law** (COMPUTED, `out/fit.txt`). Fits of log λ against L²:
- W|H even ≈ exp(10.6 − 56.4 L²), with local slope d log λ/dL going from −44 to −118 across the window;
- W|H odd ≈ exp(12.7 − 51.2 L²);
- full even ≈ exp(1.85 − 61.4 L²) on [0.549, 0.68].

The even sector binds throughout. CONJECTURED (extrapolating the fit): full even ≈ 6e-15 at 0.75 and 5e-17 at 0.80. I did not resolve this; it needs arb or mpmath.

**What changed relative to HODGE-1** (COMPUTED). At L ≤ 0.549 the pole-free step had a comfortable margin, and all the tightness sat in the pole Schur scalar: full/pf ≈ 6e-5 at 0.549. In the two-prime window W|H decays at the same Gaussian rate as the full form:
- the ratio full/pf is 2.4e-5 at 0.60, 1.7e-5 at 0.65 and about 1e-5 at 0.75;
- this is consistent with gate 12's KEY FACT (CITED, §19.1), that the pole-free form is bounded below iff RH, with infimum 0 under RH.

Removing the pole buys a constant factor of about 10⁵, not a better rate.

**The near-kernel is multi-dimensional** (COMPUTED, `out/nearkernel.txt`). Even full, bottom eigenvalues:

| L | bottom eigenvalues |
|---|---|
| 0.60 | 1.6e-9, 1.0e-4, then 0.22 |
| 0.65 | 3.9e-11, 3.6e-6, then 0.032 |
| 0.75 | 5e-15 (floor), 1.2e-9, 4.3e-5, then 0.088 |

The second and third eigenvalues decay at the same rate, one step behind. Each new near-null mode appears roughly as L passes a new "resolvable zero". This matches the zero-sum picture W(g) = Σ_γ |ĝ(γ)|²: CONJECTURED interpretation, consistent with gate 12.

## 3. Certifiability and cost

### 3.1 The KWin2 symbol route with comb {2, 3} (COMPUTED, `src/kwin_design.py`, `src/cert_cost.py`)

The route is D's direct pole-free design (HODGE-1 1b-B), generalised from one comb term to several:
- weilSymbol = Ψ − Σ c_n cos(t log n), with c_n = 2Λ(n)/√n: c₂ = 0.980, c₃ = 1.269, c₄ = 0.693;
- the penalty M = 1000 replaces the pole;
- head on the Legendre modes P_{2k+par}(x/L), k < N;
- KWin2's 2×2 tail closure.

The designer reproduces D's numbers at L = 0.549 exactly (`out/kwin_design_check0549.txt`): even head 6.3394e-4 at T = 40.

**The β₀ obstruction (PROVED).** The split needs β₀ ≤ inf_{t ≥ T} weilSymbol(t).
- log 2 and log 3 are Q-linearly independent. By Kronecker, (t log 2, t log 3) mod 2π is dense along t ≥ T, so inf_{t ≥ T}(−c₂ cos(t log 2) − c₃ cos(t log 3)) = −(c₂ + c₃).
- With cos(t log 4) = cos(2t log 2), the infimum for {2, 3, 4} is −(c₂ + c₃ + c₄), attained at t log 2 ≡ t log 3 ≡ 0.
- Ψ(t) ≥ log(t/2π) − 1/T on t ≥ T (ZhuEnvelope.envelopeBound, CITED, D/design.md §2.1). So the route needs log(T/2π) − 1/T > Σ c_n:
  - T > 2π e^{2.249} ≈ 60 for {2, 3};
  - T > 2π e^{2.942} ≈ 119 for {2, 3, 4};
  - against T = 40 in 1b-B, where Σc = 0.98.

**Instances.** Smallest N with floor ≥ 0.9·head, minorant gap δ = Econst = 1e-7 (`out/cert_cost.txt`). R is D's psdCertR estimator for the monomial Gram; KWin2's practice adds about 10 for safety.

| L | sector | T | N | Mt | head eigenvalue | floor f | R (monomial basis) |
|---|---|---|---|---|---|---|---|
| 0.5493 (1b-B, for scale) | even/odd | 40 | 32/31 | 37 | 6.3e-4 / 1.38e-2 | 6.3e-4 / 1.38e-2 | ~52 (used 60) |
| 0.60 | even | 64 | 56 | 60 | 1.68e-5 | 1.68e-5 | ~90 |
| **0.60** | even | 70 | **60** | 65 | **2.67e-5** | **2.60e-5** | ~96 |
| 0.60 | odd | 70 | 59 | 64 | 1.61e-3 | 1.60e-3 | ~94 |
| 0.62 | even | 70 | 63 | 67 | 6.46e-6 | 6.45e-6 | ~101 |
| 0.65 | even | 64 | 62 | 64 | 4.82e-7 | 4.82e-7 | ~101 |
| **0.65** | even | 70 | **67** | 70 | **7.89e-7** | **7.89e-7** | ~108 |
| 0.65 | odd | 70 | 65 | 69 | 6.68e-5 | 6.68e-5 | ~104 |
| 0.65 | even | 100 | 93 | 96 | 1.39e-6 | 1.39e-6 | ~148 |

The head converges to the truth like T^{−1.8}. At 0.65 even: 0.79e-6 at T = 70, 1.39e-6 at T = 100 and 2.0e-6 at T = 320, against a truth of 2.30e-6.

**Reach** (`out/kwin_design_066_069.txt`, gap 1e-9):
- the even head stays positive up to log 2, but needs T ≥ 80–100 and N ≈ 80–100 past L ≈ 0.68;
- the practical reach at N ≤ 70 is L ≈ 0.66.

**Past log 2** (`out/kwin_design_070_075_gap1e-12.txt`):
- at L = 0.70 the even head is positive only for T ≥ 160 (N ≈ 156, floor 2.8e-8), and needs a minorant gap ≤ 1e-10;
- at L = 0.75 the even head is 3.4e-10 to 6.5e-10 for T = 130 to 320, but the floor is still negative at N = 330;
- **INFEASIBLE** in this form (N ≥ 150, Mt ≥ 150, monomial R ≥ 300).

### 3.2 Cost of a HODGE-2 certificate at L* = 0.60 or 0.65 (ESTIMATE)

Scaled from 1b-B (N = 32/31, Mt = 37, R = 60, staged at ≤ 10.4 GB per module) and KWin2_Cert12 (same shape, about 50 min CPU and 19 GB per sector monolithic; CITED, D/design.md §2.4).

| item | L* = 0.60 (T = 70, N = 60/59, Mt = 65, R ≈ 105) | L* = 0.65 (T = 70, N = 67/65, Mt = 70, R ≈ 118) |
|---|---|---|
| head and WB stages, ∝ N²·Mt² × bigint size | about 11× in entries, × about 2 in digits: **~20×** 1b-B | **~30×** |
| exact LDL, ∝ N³ × (N·R)^1.6 | **~40×**, ~40 GB working set in one declaration: must be staged (block LDL), which is new infrastructure | **~60×** |
| minorant gap budget δ + 2L·Econst/π | ≤ 2e-6: Nser 400 suffices | ≤ 7e-8: Nser ≥ 1200 and a finer Ψ minorant |
| total CPU | **~1–2 CPU-days** per sector pair | **~2–3 CPU-days** |

New Lean beyond Hodge1_*, about 1,500–2,500 lines:
- a comb **list** in KPar: today one (a0, c0) pair with its comb polynomial, combCheck and comb polynomial for each term;
- the side condition log 3 < 2L* ≤ log 4: exp Taylor bounds, as for log3_q;
- the two-prime analogue of primeSide_autocorr_eq_two;
- staged block-LDL.

**Cheaper variant (UNVERIFIED design idea).** Round the head matrix in the **Legendre** basis, not the monomial one. Use the congruence C^T B C with rational lower-triangular C, plus a one-line lemma that PSD is preserved. The rounding level then needs only log10(2N/(π·gap)) ≈ 10–15 digits instead of ~100, because the Gram of orthogonal Legendre modes is diagonal. This would remove most of the LDL cost and memory, and would also help 1b-B-type certificates. The exact congruence is an N³ product of big rationals, comparable to the head stage.

**Answer to "what precision and basis size".**

| L | N per sector | T | R, monomial | R, Legendre | minorant/truncation gap |
|---|---|---|---|---|---|
| 0.60 | ≈ 60 | 70 | ≈ 100 | ≈ 15 (UNVERIFIED) | ≤ 1e-6 |
| 0.65 | ≈ 67 | 70 | ≈ 110 | ≈ 15 (UNVERIFIED) | ≤ 5e-8 |

Beyond log 2 the route is not viable.

## 4. Structure

### 4.1 The two-prime identity (PROVED; Lean-routine)

For IsWeilTest g with tsupport g ⊆ [−L, L] and paperFT g (I/2) = 0:
- for 2L ≤ log 4: Re weilForm(autocorr g) = archW g − w₂ Re(f(log 2) + f(−log 2)) − w₃ Re(f(log 3) + f(−log 3));
- for log 4 < 2L ≤ log 5, add −w₄ Re(f(log 4) + f(−log 4)).

**Proof.**
- The poles vanish (RvMBridge31.poles_vanish), and ArchS3.re_archSide_eq_poles_add_archW gives the archimedean part. Both are CITED via Hodge1_Reduction.
- autocorr g is supported in [−2L, 2L], so the prime side keeps only n with log n ≤ 2L, and Λ(n) ≠ 0 there exactly for n ∈ {2, 3}, and also n = 4 past log 4.

In Lean this is primeSide_autocorr_eq_two with a two- or three-term finite sum. In semilocal form it reads W = archW − W₂ − W₃, with W₂ = w₂Q_{log 2} + w₄Q_{log 4} the local factor at 2 and S = {∞, 2, 3}. This is bookkeeping, not structure.

### 4.2 The strip and Sonin relaxations are dead in this window (PROVED from cited numerics)

- **Strip bounds.** Q_{log p}(g) ≤ ∫_{strip_p}|g|² holds for each p with log p > L (C's strip lemma, CITED, gate0.md). The strip of 3, {|x| ≥ log 3 − L}, is contained in the strip of 2.
- **(ARCH2) implies (ARCH).** The two-prime relaxation is (ARCH2): archW ≥ w₂Π₂ + w₃Π₃ on H. Because Π₃ ≥ 0, it implies the one-prime (ARCH).
- **(ARCH) already fails.** It fails for L > 0.4775 (CITED, gate0.md and C/verdicts.md), and every L in the two-prime window exceeds that. So (ARCH2) fails on the whole window.
- **Sonin.** Its reach is 0.42 or less (CITED, D/design.md §1).

### 4.3 Where the prime-specific content sits now (COMPUTED, `out/structure.txt`, `out/pinning.txt`)

**(a) It has moved into the pole-free step.** In HODGE-1 every fake input broke only the pole Schur step at L ≤ 0.50. At L = 0.65, W|H itself breaks for q₂ = 2.001, q₃ = 2.999 and 3.001, and for w₂·1.001, w₃·1.001, w₃·0.95 and w₂·0.95. Positivity intervals for one fake location q (weight log q/√q, the other prime true):

| L | p | W\|H positive for q in | full form positive for q in |
|---|---|---|---|
| 0.60 | 2 | [2 − 0.20, 2 + 7.6e-5] | [2 − 1.2e-8, 2 + 8.7e-7] |
| 0.60 | 3 | [3 − 1.6e-3, 3 + 1.3e-2] | [3 − 5.9e-5, 3 + 2.7e-4] |
| 0.65 | 2 | [2 − 1.9e-2, 2 + 2.5e-6] | [2 − 2.6e-10, 2 + 2.7e-8] |
| 0.65 | 3 | [3 − 3.4e-5, 3 + 8.4e-4] | [3 − 3.6e-7, 3 + 3.3e-6] |

The intervals are asymmetric by factors of 5 to 7,800. The true prime sits close to one wall. That is the first-order law λ_fake ≈ λ − δ·v^T Q' v. The true q is **not** an interior maximum of λ_min, so there is no variational characterisation of 2 or 3. This is the same verdict as 23's cone experiment for one prime (CITED, gate0.md).

**(b) The newest prime is nearly invisible to the minimiser.**
- The bottom eigenvector of the full form carries less than 5e-4 of its L² mass in the newest prime's strip {|x| ≥ log n_new − L}. The strip is 0.10 wide at 0.60, 0.20 at 0.65, and 0.11 at 0.75 for n = 4 (`out/nearkernel.txt`).
- So ∂λ_full,even/∂w₃ = −1.5e-5, against ∂/∂w₂ = −5.6e-2 at 0.65, and p = 3 is pinned 10²–10⁴ times more loosely than p = 2 (compare the interval widths in (a)).
- Removing the newest prime leaves a near-null eigenvalue of the same order with the same zero strip mass: 1.6e-7 at 0.65 without p = 3, 2e-12 at 0.75 without n = 4. The negative direction it creates lives elsewhere.
- Each new prime power enters through a strip of width 2L − log n that the knife-edge mode avoids. The knife-edge is carried by the older primes and the archimedean place.

**(c) The 2–3 "interaction" is O(1), but it is not structure.**
- Neither prime alone gives positivity on H or in full: W|H even is −2.2e-2 without p = 3 and −0.35 without p = 2 at 0.65.
- The mixed second difference of λ_min equals minus the additive prediction to 3–5 digits (`structure.txt` (2)). That is only because λ_min of the true form is ≈ 0 while the single-prime forms are O(0.1) negative.
- The even Schur scalar ρ = 2pᵀA⁻¹p is −1 − 2.9e-11 at 0.65. Without p = 3 it is −1 − 1.3e-7, but A then has two negative eigenvalues, so the Schur criterion does not apply.
- Read honestly: positivity is a joint property of the whole explicit formula, and there is no factorisation into prime contributions.

**(d) No S-unit or resonance signal.**
- Within 2L < log 5 the S-unit group {2^a 3^b} enters the form only through the lags log 2, log 3 and log 4. A product of compressed shifts, such as the lag log(3/2) = log 3 − log 2, appears only inside inverses and Schur complements, never linearly.
- I looked for anything special at the true locations beyond the first-order law: a kink, an extremum, or symmetric walls. I found none: the q-scans are smooth, with the truth near a wall.
- The 2–3 resonance log 3/log 2 cannot be probed below 2L = log 4. There the first exact multiplicative relation inside the window is 4 = 2², which is the Euler-product tie. Its weight sensitivity at 0.75 is tiny (∂λ/∂w₄ ≈ −9e-6, by (b)).
- UNVERIFIED: whether a larger window, with 6 = 2·3 at 2L > log 6, L > 0.896, shows a cross-term signature. The margins there are about 1e-17 or below, which needs arb.

### 4.4 Twists, genuine L-functions and Davenport–Heilbronn on the same windows (COMPUTED, `out/lfun.txt`)

**Models.**
- Complex g, piecewise basis.
- Archimedean part K_{b,q}: symbol Re ψ(b + it/2) − log π + log q, with b = 1/4 (even) or 3/4 (odd).
- DH: a = (1, ξ, −ξ, −1, 0) mod 5, ξ = 0.2840790438, odd Γ factor, q = 5. Its log-derivative coefficients are b₂ = ξ log 2, b₃ = −ξ log 3, b₄ = −log 4 − ξ² log 2.
- Characters: χ₋₃, χ₋₄, χ₅ real and χ₅ complex odd (χ(2) = i), each with its own Γ factor and conductor.

λ_min over all g (on H in brackets):

| L | ζ | χ₋₃ | χ₋₄ | χ₅ real | χ₅ complex | **DH** |
|---|---|---|---|---|---|---|
| 0.45 | 1.6e-5 (6.6e-2) | 4.2e-2 | 0.22 | 0.15 | 0.39 | **0.40** (1.83) |
| 0.60 | 1.6e-9 (6.6e-5) | 3.5e-3 | 3.4e-2 | 2.0e-2 | 9.6e-2 | **0.138** (1.65) |
| 0.65 | 3.9e-11 (2.3e-6) | 9.3e-4 | 1.6e-2 | 9.5e-3 | 5.7e-2 | **0.082** (1.64) |
| 0.75 | ~1e-14, below the floor (7.4e-10) | 4.1e-5 | 2.0e-3 | 2.1e-3 | 1.4e-2 | **0.017** (1.62) |

**Unimodular twists** of ζ's primes, keeping ζ's archimedean part and poles:
- At L = 0.60: θ₂ = 1e-3 breaks the full form (−3.3e-4) but not W|H (+5.4e-5). θ₂ = 1e-2 breaks both. θ₃ = 1e-3 is still positive (full +1.1e-9), θ₃ = 1e-2 breaks the full form (−5.6e-7), and θ₃ = 0.1 breaks both.
- At L = 0.65 and 0.75: every tested phase ≠ 0, including θ₂ or θ₃ = 1e-3, breaks both. For example θ₃ = 1e-3 gives W|H −1.2e-6 and full −5.0e-6 at 0.65.
- At 0.45 the p = 3 phases are inert, as they must be.

**Reading.**
- **The twists and fake primes fail, but trivially.** These "fakes" have ζ's archimedean part and poles with altered primes, so they are not L-functions. Their failure is the explicit formula's bookkeeping: the first-order law with |v^T Q v| ≫ λ.
- **The real test is DH.** DH is a genuine Dirichlet series with a functional equation and off-line zeros, and it is **positive with large margin** on every window here. Its margin exceeds that of its genuine sibling L(s, χ₅) with the same Γ factor and conductor.
- The margins rank by conductor and the height of the first zeros: ζ ≪ χ₋₃ < χ₅ < χ₋₄ < χ₅ complex < DH. They do not rank by the presence of an Euler product.
- **Consequence.** No positivity statement on L ≤ log(5)/2 separates ζ from DH. DH's form goes negative only near L ≈ 1.713 (CITED: 23's near-kernel memo, gate3/g3_near_kernel.md, via hodge1/PLAN.md). There ζ's margin is about exp(−57·1.7²) ≈ 1e-72. So the gate-12 kill test ("beat the Gram residual and FAIL on DH") cannot be met by window positivity in the S = {∞, 2, 3} range.

## 5. Recommendation

1. **A HODGE-2 Lean extension: not now.**
   - Value. It would prove PoleFree2 positivity for L ≤ 0.60 (or 0.65), a new range past 0.5493, and move Hodge1_RHReduction's window edge from 0.5493 to 0.60–0.65.
   - The statement is unconditionally true (DH satisfies its analogue), carries no RH information, and has no structural content beyond 1b-B.
   - Cost: ~20–40× 1b-B (§3.2), with new comb-list and staged-LDL infrastructure.
   - If the operator wants it anyway, do L* = 0.60 (T = 70, N = 60/59), and first build the Legendre-basis rounding (§3.2). It is the one piece of infrastructure with lasting value, because it cuts the precision of every KWin-style certificate from ~100 digits to ~15.
2. **Beyond verification: nothing found.**
   - Three observations are new and worth recording:
     - (i) the prime-specific content migrates from the pole scalar into the pole-free step once a second prime enters, and both decay at the same Gaussian rate;
     - (ii) each new prime power enters through a strip the knife-edge mode avoids, so the knife-edge is carried by the older primes plus ∞;
     - (iii) the near-kernel is multi-dimensional, with one new mode per resolvable zero.
   - None of these suggests an inequality, an S-unit mechanism or a 2–3 resonance. All the prime dependence is the first-order law.
   - The DH result rules out using window positivity at these L as the SEMI-1 kill test.
3. **For SEMI-1 (to `semi-local`).**
   - A semilocal object for S = {∞, 2, 3} must be judged on what it predicts at L ≳ 1.7, or on the Gram-residual test of gate 12, not on window positivity below log(5)/2. DH passes every such window, with margins larger than ζ's.
   - If someone wants the two-prime cross term 6 = 2·3 (L > 0.896), the numerics need arb at margins ≤ 1e-17. I would only do this with a concrete hypothesis about what the 6-lag should show.

`conjecture1_proved = False`.

## 6. Reproduction

Run from `next/hodge2/src`, with `PY=[local engine dir]/venv/bin/python`. Each script pins BLAS threads itself.

| command | output |
|---|---|
| `$PY validate.py` | `../out/validate.txt` (global Legendre against HODGE-1 anchors) |
| `$PY validate_pw.py` | `../out/validate_pw.txt` (piecewise against C's floors) |
| `$PY scan.py` | `../out/scan.txt`, `scan.json` (§2 table) |
| `$PY fit.py` | `../out/fit.txt` (margin law) |
| `$PY crosscheck.py` | `../out/crosscheck.txt` (two bases) |
| `$PY nearkernel.py` | `../out/nearkernel.txt` (§2 and §4.3(b)) |
| `$PY structure.py` | `../out/structure.txt` (§4.3: sensitivities, Schur scalar, fakes) |
| `$PY pinning.py` | `../out/pinning.txt` (§4.3(a) intervals) |
| `$PY lfun.py` | `../out/lfun.txt` (§4.4: twists, characters, DH) |
| `$PY kwin_design.py 0.549 40,60` | `../out/kwin_design_check0549.txt` (reproduces D) |
| `$PY kwin_design.py 0.6,0.65 60,70,80,100,120,160,240,320` | `../out/kwin_design_060_065.txt` |
| `$PY kwin_design.py 0.66,0.68,0.69 70,80,100,160 1e-9` | `../out/kwin_design_066_069.txt` |
| `$PY kwin_design.py 0.70,0.75 130,160,240,320 1e-12` | `../out/kwin_design_070_075_gap1e-12.txt` |
| `$PY cert_cost.py 0.56,0.58,0.60,0.62,0.65 64,70,80,100` | `../out/cert_cost.txt` (§3.1) |

- `src/pw.py` is copied verbatim from `hodge1/C/src/pw.py`.
- `kwin_design.py` copies D's Sector, tail_consts, floor_2x2, R_needed, lam_min_Gmono and Mt_needed, generalised to a comb list.
- Nothing outside `next/hodge2/` was written. No Lean was built and no git command was run apart from read-only `git show`.

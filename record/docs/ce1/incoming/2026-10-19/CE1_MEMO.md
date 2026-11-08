# CE-1 memo: counterexample anatomy, verification push, consequence hunting

Contrarian session (cloud), 2026-10-19. Brief and addendum from the lead (Riemann researcher session), delegated by
Dr. Murphy through the lead. conjecture1_proved = False.

**Nothing has been pushed.** No branch, commit, PR, issue, comment or post was made from this session for CE-1.
All artefacts are in `[scratch directory]`, listed with md5 in `MANIFEST.md5`.

Labels: PROVED (exact algebra, or a Lean theorem kernel-checked in the repo's CI, re-run pending bb),
CERTIFIED (Arb interval arithmetic with every remainder bounded by a PROVED or CITED-READ bound), CITED-READ (read at
source, location given), CITED-SECOND (read only as quoted elsewhere, quoting source given), COMPUTED (non-rigorous),
HEURISTIC, FROM MEMORY (not load-bearing anywhere below).

No C1 (off-line zero) and no C2 (criterion violation) was found. Every result here is C3 (certified window) or
C4 (region), and none of it is evidence for RH beyond what it certifies.

---

## 1. A1: the region B

### 1.1 Statement (main, refereed and kernel-checked inputs only)

> **If ζ(β + iγ) = 0 with β ≠ 1/2 and γ > 0, then γ > H0 = 3 000 175 332 800 and δ(γ) < β < 1 − δ(γ), where**
> δ(γ) = max{ 1/(5.558691 log γ),  log log γ/(21.233 log γ),  1/(55.241 (log γ)^{2/3}(log log γ)^{1/3}) }.
> **The four points β ± iγ, 1 − β ± iγ are all zeros.**

| Input | Statement | Source and location | Label | Refereed |
|---|---|---|---|---|
| H0 | "The Riemann hypothesis is true up to height 3 000 175 332 800. That is, the lowest 12 363 153 437 138 non-trivial zeroes ρ have ℜρ = 1/2." | Platt–Trudgian, Bull. LMS 53 (2021), Theorem 1 (arXiv 2004.09765) | CITED-READ | yes |
| classical width | no zeros for \|t\| ≥ 2, σ ≥ 1 − 1/(5.558691 log\|t\|) | Mossinghoff–Trudgian–Yang, Res. Number Theory 10 (2024) no. 11, Theorem 1.3 (arXiv 2212.06867) | CITED-READ | yes |
| Littlewood-type width | no zeros for \|t\| ≥ 3, σ > 1 − log log\|t\|/(21.233 log\|t\|) | Yang, J. Math. Anal. Appl. 534 (2024) 128124, Corollary 1.2 (arXiv 2301.03165) | CITED-READ | yes |
| Korobov–Vinogradov width | no zeros for \|t\| ≥ 3, σ ≥ 1 − 1/(55.241 (log\|t\|)^{2/3}(log log\|t\|)^{1/3}) | MTY 2024, Theorem 1.1 | CITED-READ | yes |
| (also) Ford | 57.54, \|t\| ≥ 3 (weaker than 55.241 everywhere) | Ford 2002, Theorem 5 (corrected arXiv 1910.08205v5) | CITED-READ | yes (proceedings) |
| reflection β ↦ 1 − β | ζ(ρ) = 0, Im ρ ≠ 0 ⇒ ζ(1 − ρ) = 0; and ζ(ρ̄) = 0 | `M6gap.ZetaZeroConfinement.zeta_zero_reflect`, `M6gap.ZeroFreeBridge.riemannZeta_reflect_line_eq_zero` (telperion/examples/dbn/lean; AxiomGuardDBN anchors 810, 818) | PROVED (kernel-checked in CI; re-run pending bb) | n/a |
| γ < 0 | by conjugation, same lemma file (`riemannZeta_conj_eq_zero`) | as above | PROVED | n/a |

The lower bound β > δ(γ) is the cited upper bound applied to the zero 1 − ρ (real part 1 − β, |Im| = γ).

**Decisive arithmetic (CERTIFIED, Arb at 200 bits, `b_region.py`, `b_region.json`; UNREVIEWED until bb has checked
this relay).**
- log H0 ∈ 28.72969184715552495358217196 ± 4e-29.
- δ(H0) = 0.00626176117235077… (classical binding). So at the bottom of B, 0.0062618 < β < 0.9937382, i.e.
  |β − 1/2| < 0.4937382 (UNREVIEWED: pending bb's check of the relay).
- The Littlewood-type width overtakes the classical one at log γ = exp(21.233/5.558691) = 45.5943675…, certified bracket log γ ∈ [45.59, 45.60].
- Korobov–Vinogradov (55.241) overtakes Littlewood-type at log γ ∈ [532140, 532142] (Yang's own figure: exp(532 141)).
- Sample boundary: log γ = 30: δ = 0.0059966; 100: 0.0021689; 10^4: 4.338e-5; 10^6: 7.544e-7.
- No Lean toolchain is available in this container (download blocked), so these are Arb checks, not Lean.

### 1.2 What B does NOT contain: the de Bruijn–Newman constant gives no bound on β

The addendum asked for "Λ ≤ 0.2 gives |β − 1/2| ≤ √(Λ/2), so β ≤ 0.8162", stated at source. **No such theorem
was found, and the implication is false in the generality it would need.**
- The only quantitative theorem is de Bruijn's forward one (CITED-READ, Polymath15 arXiv 1904.12438, Theorem 3.2,
  citing de Bruijn 1950 Theorem 13): no zeros of H_{t0} with Im z > y0 ⇒ no zeros of H_t with Im z >
  max(y0² − 2(t − t0), 0)^{1/2}; "In particular one has Λ ≤ t0 + y0²/2." It bounds Λ from above by the zeros. The
  addendum's statement is its converse (via Im z = 2|β − 1/2|, from H_0(z) = (1/8)ξ(1/2 + iz/2)).
- **PROVED counterexample to the converse in the heat-flow class** (`toy_debruijn.py`, exact sympy):
  H_0(z) = (z² + 1)(z² − 1) under ∂_t H = −∂_z² H has the non-real pair ±i (y0 = 1), and H_t = z⁴ − 12t z² + 12t² − 1
  has all zeros real exactly for t ≥ √3/6 ≈ 0.2887 < y0²/2 = 1/2. Real zeros pull a complex zero to the axis faster.
- Polymath15 itself points the other way (CITED-READ): Remark 9.4, "if the Riemann hypothesis fails and there is a
  zero x + iy of H_0 with y comparable to 1, it should take time comparable to 1/log x … leading to the heuristic
  lower bound Λ ≳ 1/log x". At x ≈ 6·10^12 that is about 0.034, below 0.2. **HEURISTIC:** so Λ ≤ 0.2 is consistent
  even with |β − 1/2| of order 1/2 above H0.
- Rodgers–Tao (CITED-READ): Newman's conjecture "asserts that if the Riemann hypothesis is true, it is only 'barely so'."
  The slogan concerns RH being *true* barely; it does not say a failure would be barely off the line.
- The brief's background line "if RH fails, it fails only barely" should be withdrawn.
- **Status (reported by the lead, 2026-10-19):** the lead accepted this finding, and the reversed Λ ⇒ β claim is
  withdrawn from the plan.

### 1.3 Counting constraints (not part of the region; how many off-line zeros B can hold)

- Kadiri–Lumley–Ng, J. Math. Anal. Appl. 465 (2018) 22–46, Theorem 1.1 and eq. (1.7), Table 1 (CITED-READ, refereed;
  arXiv 2101.12263; the brief's 1708.06647 is a physics paper): for T ≥ 3.0610046·10^10 and σ = 0.60,
  N(σ, T) ≤ A (log kT)^{2σ}(log T)^{5−4σ} T^{8(1−σ)/3} + B log² T with A = 2.177, B = 5.663.
- Simonič, J. Math. Anal. Appl. 491 (2020) 124303, Theorem 1 (CITED-READ, refereed): N(σ, 2T) − N(σ, T) ≤
  a T^{1−(σ−1/2)/4} log T + b log² T + c log T log log T + d log T, σ ∈ [1/2, 0.831], a = 10395.2, b = 1.104,
  c = 0.173, d = 0.51, T ≥ 3.0610046·10^10.

### 1.4 Non-refereed sharpenings, listed separately

| Sharpening | Source | Label |
|---|---|---|
| width 1/(4.896 log t), t ≥ 3 | Bellotti–Trudgian–Yang, arXiv 2603.21490 (Mar 2026) Theorem 1 | CITED-READ, preprint |
| KV constant 53.989 | Bellotti, J. Math. Anal. Appl. 536 (2024) 128249, as quoted in 2603.21490 eq. (4) (arXiv v1 read: 54.004) | CITED-SECOND (published value) |
| N(σ,T) ≤ 8.604 T^{3(1−σ)/(2−σ)} log³T + 9.461 log²T + 167.8 log T, σ ∈ [0.5, 0.625], T ≥ 3·10^12 | Chourasiya–Simonič, arXiv 2507.15184, Corollary 1 | CITED-READ, preprint |
| γ > g_b (this session's window, §2) instead of γ > H0 | `prod_H0.json` | CERTIFIED here, not refereed, pending bb |
| Gourdon 2004: first 10^13 zeros | Gourdon preprint; Platt–Trudgian: "not peer reviewed" | CITED-READ, non-rigorous by its author's own words |

---

## 2. A2: verification push

### 2.1 Method

- **Z(t)** by the Riemann–Siegel formula with the C0 term, in Arb at 128 bits (`ce1lib.Z_rs`). The main sum
  2 Σ_{n≤N} n^{−1/2} cos(θ − t log n) (N ≈ 6.91·10^5 at t ≈ 3·10^12) is a ball sum, so all rounding is enclosed.
  θ(t) = Im logΓ(1/4 + it/2) − (t/2) log π with Arb's continuous log-gamma, checked to give nπ at Gram points to 1e-24.
- **Remainder.** The run uses C_R = 1, i.e. |remainder| ≤ t^{−3/4}. This covers three bounds:
  1. **PROVED (kernel-checked in CI on main, PR #751, merge d612435cb):** `RSInt.rs_Z_C0'` in
     telperion/examples/zeta_reflection/lean/RS_BridgeSharp.lean:83, guarded at RS_AxiomGuardSharp.lean:87. For
     t ≥ 4250, 0 < p and cos 2πp ≠ 0, with Γℝ(1/2+it) = M e^{iφ}, |φ − θ_main| ≤ 1/t:
     |Re Λ(1/2+it)/M − (2 Σ n^{−1/2} cos(φ − t log n) + (−1)^{N+1}(t/2π)^{−1/4} Ψ(p))| ≤ (3/5) t^{−3/4}.
     Re Λ/M is Hardy's Z(t) exactly. This is the variant computed here, so the addendum's concern does not apply.
     The verifier certifies t ≥ 4250, p > 0, p ∉ {1/4, 3/4} at every evaluation point.
     **Phase term.** The theorem's main sum uses the true φ = arg Γℝ(1/2+it), which it locates within 1/t of
     rsThetaMain. Knowing φ only to that window would leave up to 2 Σ n^{−1/2}/t ≤ 4√N/t of uncertainty. At
     t ≈ 3·10^12 that is 1.108·10^−9, more than the remainder (3/5) t^{−3/4} = 2.632·10^−10, and at 10^12 it is
     2.53·10^−9 against 6.0·10^−10. The pipeline does not use the window:
     - It encloses φ itself as θ(t) = Im logΓ(1/4 + it/2) − (t/2) log π in Arb. Since Γℝ(s) = π^{−s/2}Γ(s/2),
       θ ≡ arg Γℝ(1/2+it) mod 2π, so cos(θ − t log n) = cos(φ − t log n).
     - `phase_check.py` certifies θ − rsThetaMain = 1/(48t) to 10 digits, inside [−1/t, 1/t], so θ is the
       theorem's representative.
     - rad(θ) ≈ 4·10^−25, so the phase part of the Z ball is ≤ 4√N·rad(θ) ≈ 1.4·10^−21.
     - `verify_window.py` re-certifies |θ − rsThetaMain| ≤ 1/t at every evaluated point and reports the largest
       phase contribution: 7.6·10^−22 on `cal_1e12`.
     - The pipeline never truncates the Stirling series for θ (rsThetaMain + 1/(48t) + 7/(5760 t³) + …). It evaluates
       log Γ exactly in Arb, so every term is inside the enclosure. For scale: rsThetaMain alone would leave
       4√N·|θ − rsThetaMain| ≈ 4·831·6.944·10^−15 ≈ 2.3·10^−11 unenclosed at 3·10^12, and adding only the
       1/(48t) term would leave an O(t^{−3}) truncation that would also have to be bounded. Neither is needed here.
  2. Gabcke 1979, |R| ≤ 0.127 t^{−3/4}, t ≥ 200. CITED-SECOND only, via Hiary–Patel–Yang, J. Number Theory 256 (2024),
     Lemma 2.1 (the thesis was unreachable).
  3. Independent path: every point is also evaluated as Re(e^{iθ} ζ(1/2+it)) with Arb's own ζ (Arias de Reyna 2011
     Theorem 4.2 bound, CITED-SECOND via FLINT's zeta_rs_bound.c). The two enclosures must overlap and Im must
     contain 0. Every point passed.
- **Counting.** Gram blocks and Rosser's rule, then Turing's method in the Brent–Lehman form:
  - Trudgian, Math. Comp. 80 (2011) 2259–2279, Corollary 2.3 (CITED-READ): "If N consecutive Gram blocks with union
    [g_n, g_p) satisfy Rosser's Rule where N ≥ 0.0031 log² g_p + 0.11 log g_p, then N(g_n) ≤ n + 1; N(g_p) ≥ p + 1."
    Underlying S1 bound, Theorem 2.2: |∫_{t1}^{t2} S(t) dt| ≤ 2.067 + 0.059 log t2 for t2 > t1 > 168π.
  - **Amberger, arXiv 2512.23064 (Dec 2025, preprint):** "the lower bound on K is off by a factor of 2. This error is
    also present in Brent's and Trudgian's estimates for K." Corrected Theorem 2.3, with his constants
    (1.680, 0.186, 0.0314), needs 9 blocks at ≤ 3·10^12.
  - **Adopted rule:** K ≥ ⌈max(2 × Trudgian, Amberger)⌉ consecutive Rosser blocks on each side of the window.
    At g ≈ 3·10^12 that is 11 or 12; at 10^12 it is 11.
- **Conclusion step.** N(g_a) ≥ a + 1 (blocks left of g_a), N(g_b) ≤ b + 1 (blocks right of g_b), so
  N(g_b) − N(g_a) ≤ b − a. Finding b − a certified sign changes in (g_a, g_b] forces every zero there to be simple
  and on the line.
- **Rosser-rule exceptions.** A Gram block with too few sign changes after refinement to m = 64 is rescued by
  refining the intervals of its two neighbouring blocks until the union of the three blocks has its full quota. Every
  block is then recounted from all recorded points. Rosser's rule is needed only for the K blocks at each end, and
  inside the window only the total count enters. So an interior exception is harmless once its zeros are found.
- **Independent re-check** (`verify_window.py`, separate code, from the exact records only) re-derives every sign,
  Gram point, block, Rosser run, K and count.

### 2.2 Calibration

| Run | What | Result |
|---|---|---|
| `cal_low` | Gram 127..2125 (t ≈ 280–2960), code check only (below 4250, outside the kernel-checked range) | 1998 = 1998; FLINT's independent `zeta_nzeros` gives N(g_2125) = 2126 = b+1; g_126 is the first bad Gram point, as known |
| `cal_1e12` | Gram 3945951430303..3945951431300, t ∈ [1000000000007.97, 1000000000250.84], inside the verified range | 997 sign changes = 997; Rosser runs 31 left, 29 right ≥ K = 11; 0 cross-check failures. Remainder basis Gabcke only (run at C_R = 0.127) |
| `ctrl_zeta_200` | ζ, rectangle (−1/2, 3/2) × (10, 200), argument principle with box enclosures, quadtree off the strip ±2^−10 | N = 79 = 79 sign changes; 0 off-line boxes: **reports none on ζ** |
| `ctrl_dh_200` | Davenport–Heilbronn, same code | N = 128 = 120 sign changes + 8 off-line zeros, in 4 mirror pairs: **detects the known positives** |

**Certified DH off-line zero boxes** (each has certified winding number 1; edges exact dyadic rationals; σ-range × t-range):

| # | σ ∈ | t ∈ |
|---|---|---|
| 1 | [847557/1048576, 3391251/4194304] ≈ [0.808293, 0.808537] | [44931125/524288, 11232805/131072] ≈ [85.69932, 85.69950] |
| 1′ | [803053/4194304, 201019/1048576] ≈ [0.191463, 0.191707] | same t |
| 2 | [1364685/2097152, 2730393/4194304] ≈ [0.650733, 0.650976] | [29927195/262144, 59854485/524288] ≈ [114.16319, 114.16337] |
| 2′ | [1463911/4194304, 732467/2097152] ≈ [0.349024, 0.349267] | same t |
| 3 | [602037/1048576, 2409171/4194304] ≈ [0.574147, 0.574391] | [87283075/524288, 43641585/262144] ≈ [166.47925, 166.47943] |
| 3′ | [1785133/4194304, 446539/1048576] ≈ [0.425609, 0.425853] | same t |
| 4 | [3037293/4194304, 759579/1048576] ≈ [0.724147, 0.724391] | [92642975/524288, 46321535/262144] ≈ [176.70245, 176.70263] |
| 4′ | [288997/1048576, 1157011/4194304] ≈ [0.275609, 0.275853] | same t |

f_DH has no zeros with Re s ≥ 1.4, because Σ_{n≥2}|a(n)| n^{−1.4} = 0.98468 < 1 (Arb). So the rectangle captures
every zero with 10 < t < 200. **Cross-check (reported by the lead, not verified in this session):** the 4 pairs match
the lead's local ARB catalogue, the 4 Spira 1994 pairs below t = 200. Odlyzko's and LMFDB's tables
were unreachable (proxy), so no comparison with published zero tables was made.

### 2.3 Production window (above H0)

Run: `python window.py 12363153437130 12363153457130 60 1 prod_H0.json 4` (C_R = 1, 128-bit Arb, margin 60 Gram
points on each side). A first run was lost to a container restart before checkpointing existed and was rerun from
scratch; the rerun checkpointed every evaluation and, after a second restart, resumed from its checkpoint with the
same command and the same keys.
Independent re-check: `python verify_window.py prod_H0.json` → `prod_H0.verify.json`. Sign digest with exact keys:
`prod_signs.txt`.

Status: **CERTIFIED** (C3; pending bb's independent re-check).

> **All 20000 zeros of ζ(s) with [3000175332798.574911824343 +/- 1.60e-13] < t ≤ [3000175337471.510047088127 +/- 1.86e-13] are simple and lie on the critical line.**
> Equivalently, with Platt–Trudgian Theorem 1 (RH to H0 = 3 000 175 332 800), and since g_a < H0: **RH holds up to height g_b**,
> conditional on this certificate passing bb's review.

| Quantity | Value |
|---|---|
| window Gram indices a, b (snapped to good Gram points) | 12363153437130, 12363153457130 |
| g_a (Arb ball) | [3000175332798.574911824343 +/- 1.60e-13] |
| g_b (Arb ball) | [3000175337471.510047088127 +/- 1.86e-13] |
| g_a < H0 = 3 000 175 332 800? | True |
| g_b − H0 | [4671.51004709 +/- 1.88e-9] |
| zeros in (g_a, g_b]: b − a | 20000 |
| certified sign changes in (g_a, g_b] | 20000 |
| Gram blocks inside; Rosser failures inside | 15880; 1 |
| consecutive Rosser blocks ending at g_a / starting at g_b | 43 / 50 |
| K required: Trudgian Cor. 2.3 / doubled / Amberger Thm 2.3 | [5.71899 +/- 1.21e-6] / [11.4380 +/- 1.76e-5] / [9.14967 +/- 4.10e-6] |
| K_conservative used as the threshold | 12 |
| evaluation points; hypothesis, phase-window or path-disagreement failures | 33472; 0 |
| Gram-point recomputation mismatches | 0 |
| largest phase contribution 4√N·rad(θ) | [4.10e-21 +/- 2.61e-24] |
| smallest certified lower bound on abs(Z) over all points | 2.39·10^-5, at the Gram point g_12363153442274 |
| remainder basis | kernel-checked RSInt.rs_Z_C0' (3/5 t^-3/4, t>=4250) |


**Rosser-rule exception inside the window.** One block, [g_n, g_{n+2}) with n = 12363153449051 (t ≈ 3000175335583.88),
has Z < 0 throughout, down to −13.6 at the bad Gram point g_{n+1}: 129 certified samples at m = 64, all negative. Its
two zeros sit in the preceding Gram interval (g_{n−1}, g_n), which holds 3 sign changes at t ≈ 3000175335583.7337,
583.7630 and 583.8689. That is a close cluster with |Z| ≲ 3·10^−2, one sample as low as 3.4·10^−4, still about 10^6
times the remainder bound. The union [g_{n−1}, g_{n+3}) has 4 = 4. The rescue needed 8 extra evaluations. Before the
rescue the window count was 19 998 of 20 000; the pre-rescue certificate is kept as `prod_H0.prerescue.json`.

**Consistency with the record (KT item 3).** The certificate gives N(g_a) = a + 1 = 12 363 153 437 131 and finds
exactly 7 certified sign changes in (g_a, H0], with no evaluation point straddling H0. Platt–Trudgian Theorem 1
(CITED-READ) counts 12 363 153 437 138 zeros up to H0, and 12 363 153 437 138 − 12 363 153 437 131 = 7. The
certificate therefore reproduces the published count at H0 independently.

---

## 3. A3: criteria and detection horizons

Full sources with verbatim quotes are in `A3_SOURCES.md`. Everything computed here is a **reproduction, at small scale,
of a range already on record**. It is a check of this session's code against the record, not new information about
RH. All reproductions are Arb-rigorous (`li_coeffs.py`, `a3_arith.py`). A horizon counts as a lower bound only if
PROVED from B. Otherwise it is labelled with what it rests on.

**How a horizon follows from B.** B says every off-line zero has γ > H0 = 3 000 175 332 800, with
δ(γ) < β < 1 − δ(γ). For each finitary criterion, the horizon below is the smallest n (or x, or p_k) at which such a
zero could first make the criterion fail.

### 3.1 Per criterion

**Li** (λ_n > 0 for all n ⇔ RH)
- Equivalence: Li 1997, Bombieri–Lagarias 1999. CITED-SECOND via Lagarias math/0404394 Thm 2.2; sources differ on ≥ vs >.
- Record: λ_n determined for n ≤ 10^5, Johansson arXiv 1309.2877 §4.2, Arb (CITED-READ).
- Reproduction here: λ_n > 0 certified for every n ≤ 10^4 (`li_10000.json`, 16 000-bit Arb, 6157 s; λ_10000 = 34736.5797322416…). λ_1 = 0.0230957089661210338143… agrees with the closed
  form 1 + γ/2 − ½ log 4π to 30 digits.
- Horizon from B: n ≤ H0² ≈ 9.001·10^24. It uses only B's γ > H0, through Oesterlé's theorem ("RH for |γ| ≤ T0 ⇒
  λ_n ≥ 0 for n ≤ T0²"), which is unpublished: CITED-SECOND via Voros arXiv 1703.02844 eq. (13). **Not PROVED from B.**

**Robin** (σ(n) < e^γ n log log n for n > 5040 ⇔ RH)
- Equivalence: Robin 1984. CITED-SECOND via Morrill–Platt Thm 1.
- Record (CITED-READ, refereed): Morrill–Platt, Integers 21 (2021) #A28, Theorem 5 (= arXiv 1809.10813v4,
  Theorem 13; the arXiv version dates from 2018): "Robin's inequality holds for all 5040 < n ≤ 10^(10^13.114 85)."
  Proof, §4 p. 6: "We implemented Brigg's algorithm … using extended precision (100 bits) and interval arithmetic".
- Record (CITED-SECOND): Briggs, Experiment. Math. 15 (2006) 251–256, CA numbers to 10^(10^10). Not readable at
  source (Project Euclid bot wall); quoted in Morrill–Platt §4 p. 6 ("Briggs' work [Bri06] on the colossally abundant
  numbers, which implies (RI) for 5040 < n ≤ 10^(10^10)") and in Axler arXiv 2406.04018 §5 p. 8.
- Reproduction here: every 5040 < n ≤ 10^7 (minimum ratio 0.985819 at n = 10080); every colossally abundant number
  with largest prime ≤ 10^8 (5 763 315 numbers, n ≤ 10^(4.34·10^7)); 0 failures. This lies far inside the record.
- Horizon from B: HEURISTIC (no theorem found). An off-line zero ρ changes θ(x) by about x^β/|ρ|, against an RH-size
  fluctuation of about √x log² x. With β < 1 − δ ≤ 1 and γ > H0 it can dominate only once x^{β−1/2} ≳ γ, so
  x ≳ H0² ≈ 9·10^24. For CA numbers log n ≈ θ(x), so n ≳ 10^(3.9·10^24).

**Lagarias** (σ(n) ≤ H_n + e^{H_n} log H_n ⇔ RH)
- Equivalence: Lagarias 2002, Thm 1.1 (CITED-READ, math/0008177).
- Record: no range stated. Lagarias Lemma 3.1 (Robin(n) ⇒ Lagarias(n) for n ≥ 3, with n ≤ 5040 checked) transfers
  Robin's range. That transfer is an inference, not stated in any paper.
- Reproduction here: none separately (via Robin above).
- Horizon from B: as Robin (HEURISTIC).

**Nicolas** (N_k/φ(N_k) > e^γ log log N_k for all primorials N_k ⇔ RH)
- Equivalence: Nicolas 1983 Thm 2(a),(b). CITED-SECOND via Choie–Planat–Solé 1012.3613.
- Record (CITED-READ): Nicolas, Acta Arith. 155 (2012) 311–321 (arXiv 1202.0729v2), §4 pp. 10–11: c(N_k) computed for
  every k ≤ k_0 = 50 847 534, the number of primes up to 10^9, with c(N_1) = c(2) ≤ c(N_k) ≤ c(N_66) on that range.
- Record (CITED-SECOND, via Akbary–Francis arXiv 1810.11524 p. 4): Nicolas 1983, Theorem 3(a), proves the inequality
  for 2 ≤ x ≤ 10^8 analytically, using Rosser–Schoenfeld estimates.
- Reproduction here: every primorial with p_k ≤ 10^9 (50 847 534 values), minimum certified margin 2.98·10^-6 at
  p_k = 999 999 937, radius ≤ 1e-29.
- Horizon from B: HEURISTIC, as Robin: p_k ≳ H0² ≈ 9·10^24. Nicolas poses the question as open (NOT FOUND).

**Báez-Duarte** (c_k = Σ_{j≤k} (−1)^j C(k,j)/ζ(2j+2) ≪ k^{−3/4+ε} for every ε ⇔ RH)
- Equivalence: Báez-Duarte, math/0307215 Thm 1.1, IJMMS 2005:21, 3527–3537 (CITED-READ). It is not a finite
  inequality |c_k| ≤ C k^{−3/4}.
- Record: numerics only (Wolf, Maślanka).
- Horizon from B: **none finite.** PROVED (logic): an O(k^{−3/4+ε}) statement cannot be violated by finitely many
  values, so no finite computation is a C2.

**Riesz** (Σ (−1)^{k+1} x^k/((k−1)! ζ(2k)) = O(x^{1/4+ε}))
- Equivalence: Riesz 1916; CITED-SECOND via Báez-Duarte p. 2 and Cislo–Wolf eq. (3).
- Horizon: none finite (PROVED, logic).

**Hardy–Littlewood** (Σ (−x)^k/(k! ζ(2k+1)) = O(x^{−1/4+ε}))
- Equivalence: Hardy–Littlewood 1918; CITED-SECOND via Agarwal–Garg–Maji eq. (1.6). The ε-free form O(x^{−1/4}) in
  the brief was NOT FOUND in any source read.
- Record: numerics to x = 10^8 (Paris).
- Horizon: none finite (PROVED, logic).

### 3.2 Positive controls for the arithmetic code (same comparison code as the checks above)

| Control | What must be flagged | Result |
|---|---|---|
| Robin, 3 ≤ n ≤ 5040 (`robin_ctrl.json`) | Robin's inequality fails for small n. Convention n ≥ 3: n = 1 is undefined (log log 1), and n = 2 fails trivially because log log 2 = −0.3665129… < 0 makes the right side negative | exactly 26 flagged: 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 30, 36, 48, 60, 72, 84, 120, 180, 240, 360, 720, 840, 2520, 5040; 0 undecided |
| Nicolas variant (i), primorials p_k ≤ 10^7 (`nicolas_ctrl_1e7.json`) | upper bound N/φ(N) < e^γ L + (5/2)/L, L = log log N (Rosser–Schoenfeld type), false at N_9 = 223092870 | flagged at p_k = 23 (N_9) and nowhere else; 0 undecided. Independent direct check: N_9/φ(N_9) = 676039/110592 exceeds e^γ L + (5/2)/L by 0.0021546 (Arb). With 2.50637 in place of 5/2 it holds at N_9 by 2.4·10^-7. Attribution to Rosser–Schoenfeld 1962 Thm 15 is CITED-SECOND, and the secondary sources disagree (5/2 with this exception, 2.50637 or 2.51 without). The control does not depend on the attribution: its falsity at N_9 is certified here directly |
| Nicolas variant (ii), η = 10^-4 | N/φ(N) > (1+η) e^γ log log N, false for all large k by Mertens' theorem and θ(x) ~ x | first flagged at p_k = 1 939 787 |

### 3.3 Gate (c)

- **Li.** Granting Oesterlé (CITED-SECOND, unpublished), no off-line zero allowed by B can make λ_n < 0 for
  n ≤ 9·10^24. A search there tests the record and the code, not RH.
- **Robin, Lagarias, Nicolas.** The horizons are HEURISTIC only. Every computed range, including the record's
  (log n ≈ 3·10^13 for Robin), lies far below the heuristic horizon (log n ≈ 10^25). A violation found there would by
  KT item 3 be presumed a bug.
- **Báez-Duarte, Riesz, Hardy–Littlewood.** No finite search can disprove RH through them.

---

## 4. Ten-line labelled summary

1. [C4, CITED-READ + PROVED] B: γ > 3 000 175 332 800 and δ(γ) < β < 1 − δ(γ), with δ = max(classical 5.558691, Littlewood 21.233, KV 55.241). At H0, |β − 1/2| < 0.4937382 (CERTIFIED arithmetic).
2. [PROVED, toy; CITED-READ] Λ ≤ 0.2 gives NO bound on β. The addendum's √(Λ/2) is the converse of de Bruijn's theorem, which fails (H_0 = (z²+1)(z²−1): Λ = √3/6 < 1/2).
3. [CITED-READ] Polymath15's heuristic Λ ≳ 1/log x allows |β − 1/2| of order 1/2 above H0 with Λ ≤ 0.2. "Fails only barely" is unsupported.
4. [CITED-READ, preprint] Amberger 2025: Brent/Trudgian's Turing block count is too small by a factor of 2. All windows here meet the doubled count.
5. [CERTIFIED] DH positive control: 8 off-line zeros in 4 mirror pairs in exact boxes for 10 < t < 200; identity 128 = 120 + 8 closes.
6. [CERTIFIED] ζ negative control: 79 = 79 for 10 < t < 200, no off-line zeros.
7. [CERTIFIED; remainder CITED-SECOND] t ∈ [10^12 + 7.97, 10^12 + 250.84]: all 997 zeros simple and on the line (inside the verified range: calibration only).
8. [CERTIFIED, C3, pending bb] All 20000 zeros with t in (g_a, g_b], g_a = [3000175332798.575 +/- 8.82e-5] < H0, g_b = H0 + [4671.5100 +/- 4.71e-5], are simple and on the line.
9. [CERTIFIED reproductions inside the record] Robin for 5040 < n ≤ 10^7 and at every CA number with largest prime ≤ 10^8; Nicolas at every primorial with p_k ≤ 10^9; Li λ_n > 0 for n ≤ 10^4 (`li_10000.json`, 16 000-bit Arb, 6157 s; λ_10000 = 34736.5797322416…). Positive controls flag Robin's 26 small violators and two false Nicolas variants.
10. [PROVED logic / HEURISTIC] Báez-Duarte, Riesz and Hardy–Littlewood cannot be violated by finite computation. The Li, Robin and Nicolas horizons (n or x ≳ 10^25 scale) are cited (Li, unpublished Oesterlé) or HEURISTIC, and lie far beyond every computed range.

## 5. Not established

- Gabcke's 0.127 bound at source (thesis unreachable): CITED-SECOND only. The 1e12 calibration rests on it. The production run instead rests on the kernel-checked 3/5 bound.
- Arias de Reyna 2011 Thm 4.2 at source: CITED-SECOND via FLINT. It underlies only the cross-check path.
- Brent 1979 and Lehman 1970 at source. Amberger's factor-2 claim is unrefereed and unchecked against Lehman. Whether Platt–Trudgian 2021 used enough blocks under the corrected count is not established here.
- Any Lean re-run: no toolchain in this container. Kernel-checked means "checked in the repo's CI", pending bb's local re-run.
- Comparison with Odlyzko's or LMFDB's published zero tables (proxy blocked). Calibration used FLINT's independent counter instead.
- An explicit horizon theorem for Robin, Lagarias or Nicolas (NOT FOUND); Oesterlé's Li theorem read at source (unpublished).
- Equivalence theorems for Li, Robin, Nicolas, Riesz and Hardy–Littlewood read at source (CITED-SECOND only).
- Independent re-implementation by bb (KT item 5).

## 6. Regeneration (commands, from `ce1_relay/`, with this session's timings on 4 cores)

Environment: Python 3.13 with python-flint 0.9.0 (Arb/FLINT), numpy, sympy, mpmath. Run every command from the
bundle's top directory. Timings are wall-clock in this container (4 cores, shared).

| Output | Command | Time |
|---|---|---|
| A2 production window | `python window.py 12363153437130 12363153457130 60 1 prod_H0.json 4` (checkpoints to `prod_H0.json.cache.jsonl`; rerun the same command to resume) | ~1.7 h |
| its independent re-check | `python verify_window.py prod_H0.json` | ~10 min |
| its sign digest | `python sign_digest.py prod_H0.json prod_signs.txt prod_H0.verify.json` | ~1 min |
| calibration at 1e12 | `python window.py 3945951430300 3945951431300 40 0.127 cal_1e12.json 4` | ~5 min |
| low code check | `python window.py 126 2126 40 0.127 cal_low.json 4` | ~1 s |
| DH positive control | `python controls.py dh 200 8000 ctrl_dh_200.json` | ~6 min |
| ζ negative control | `python controls.py zeta 200 8000 ctrl_zeta_200.json` | ~8 s |
| phase check | `python phase_check.py` | ~5 s |
| region B arithmetic | `python b_region.py` | ~1 s |
| toy de Bruijn converse | `python toy_debruijn.py` | ~2 s |
| Li | `python li_coeffs.py 2000 4000 li_2000.json`; `python li_coeffs.py 10000 16000 li_10000.json` | 7 s; ~10–25 min |
| Robin, exhaustive | `python a3_arith.py robin_all 1e7 robin_all_1e7.json` | ~30 s |
| Robin, CA numbers | `python a3_arith.py robin_ca 1e8 robin_ca_1e8.json` | ~45 s |
| Nicolas | `python a3_arith.py nicolas 1e9 nicolas_1e9.json` | ~2.5 min |
| positive controls | `python a3_arith.py robin_ctrl 5040 robin_ctrl.json`; `python a3_arith.py nicolas_ctrl 1e7 nicolas_ctrl_1e7.json` | ~3 s each |

`prod_signs.txt` format (for bb's recomputation), one line per evaluation point:
- `g n sign lb`: t = g_n.
- `s n i m M E sign lb`: the exact dyadic t = M·2^E, the shortest dyadic inside the certificate's ball around the
  nominal g_n + (g_{n+1} − g_n)·i/m.

The sign and lb ≤ |Z| (3 digits, rounded down) were certified over the whole ball, so they hold at the exact key.
The header gives the K used at each end, the required K under each reading, the Turing and Rosser constants with
sources, and the precision schedule (fixed 128-bit Arb).

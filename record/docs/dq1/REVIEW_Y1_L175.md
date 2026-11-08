# REVIEW_Y1_L175: bb's review of Y1 §13, the zero-free full-class rung at L = 1.75 (ζ certified, DH refused)

2026-11-01. **AI review by bb, NOT an operator read-back.** I read all of the new code. I re-ran copies of Y1's as-run code in bb's
scratch directory (y1v/), reading Y1's files read-only:
- prep (the v2 copy, with Gauss rules recomputed, not taken from Y1's cache);
- head assembly from Y1's saved partials (the v3 copy).

I also ran my own code:
- an independent residual check of the verified Cholesky;
- head-entry recomputations;
- independent Kaiser–Bessel tails;
- Bessel tables against Arb's bessel_j;
- ε_C and DD with corrected remainders.

No team file other than this one was written. CPU used is about 1.7 CPU-h.

**Object.**
- Y1/memo.md **a38e27f0f021e09fef47a76412db2291** (§13 and §0 item 0). The delta since my review 0438fab0 is
  delta_since_review.diff bb76c191, which equals the actual diff (cmp).
- Z/certificate.json **f3c527bf**, prep.json 1b9c99af, params.json.
- As-run code (out/L175_full/asrun/): y1_fz3 v2 ac842018 (prep) and v3 540f318e (products, assembly, final; = scripts/y1_fz3.py),
  y1_kb 808628e6, y1_bessel c0be512b, y1_bchol 455375c0, y1_lib 5c9279db (= reviewed), y1_refuse 2956dc0f, y1_schur_dh 807c13a5,
  y1_dh_wall 3b08bd1c.

## Verdict: CONFIRMED

For every complex g ∈ C_c^∞(−1.75, 1.75), **Q(g) ≥ 1.8266·10⁻¹⁶⁷‖g‖²**, with no zero input. This is in the Arb trust class: certified
by Y1, with the certificate's post-product stages reproduced by bb and its products spot-checked by bb.

The DH refusal is sound as stated: a statement about the pipeline, not about Q. Findings: two numerically negligible R-tail nits
(T1, T2), one missing assertion (D1) and one provenance nit (P1). None affects the certificate.

## 1. Code against the soundness checklist (all of y1_kb, y1_bessel, y1_fz3 v2/v3, y1_bchol, y1_refuse read)

**Kaiser–Bessel kernel (y1_kb).**
- Kaiser's transform: ∫_{−σ′}^{σ′} I₀(b√(1 − (ω/σ′)²))e^{iωt}dω = 2σ′·sinh√(b² − σ′²t²)/√(b² − σ′²t²) = 2σ′·₀F₁(; 3/2; ·/4) ✓.
- N_f = 2π∫w² by Plancherel ✓. K₁ = f²/N_f ≥ 0, ∫K₁ = 1, and K̂₁ ∝ w⋆w is supported in [−2σ′, 2σ′] = [−ε/2, ε/2] ✓.
- K̂₁ is Lipschitz (w jumps at ±σ′), so φ̌ and ψ̌ are compactly supported L¹ functions. Hence h⋆φ̌ and g⋆ψ̌ stay in C_c^∞, and
  chain steps C1–C9 carry over unchanged ✓.
- tail(x) = ½ − G(x)/N_f, with G built from rigorous acb.integral increments over exact midpoints (signed; order-independent), plus the
  Lipschitz radius K₁(0)·rad, since |f| ≤ f(0) ✓.
- |χ(z)| ≤ e^{(ε/2)|Im z|} re-derived: |χ(z)| ≤ ∫|f(z − s)|²ds/N_f = 2π∫w²e^{−2ωv}/N_f ≤ e^{2σ′|v|}, for all Re z ✓.
- The ₀F₁ precision boost is capped and only widens balls ✓.

**Bessel tables (y1_bessel): rigorous enclosures, not just accurate midpoints (R-box, R-ball).**
- j₀ and j₁ are evaluated in ball arithmetic at the exact dyadic midpoint, and the upward recurrence runs in balls.
- The analytic switch uses |j_n(x)| ≤ xⁿ/(2n+1)!! for all real x ≥ 0, which I re-derived from the Poisson integral, with a
  factor-2 margin over the float log₂. A switch also triggers when the recurrence ball exceeds the bound.
- The node radius is added via |j_n′| ≤ 1 (j_n′ = (n j_{n−1} − (n+1)j_{n+1})/(2n+1), |j_k| ≤ 1).
- The precision only controls ball width; an insufficient P gives wide balls and a retry.

So **x up to 8367 needs no validation for rigour.** The validation to 8300 is a sanity check, and my check below covers x = 8366.75.

**Pipeline (y1_fz3).**
- **R-round ✓.**
  - β and λ_D are `.lower()`; η, ω_max and ‖C_AD‖ are `.upper()`.
  - ω_max's float(…upper()) + 1e−12 absorbs float's round-to-nearest.
  - Ω is increasing on t > 0 (Re ψ(a + iy) = ψ(a) + Σy²/((n+a)((n+a)² + y²))), so |Ω| ≤ max(|Ω(0)|, Ω(T♯)) ✓.
- **R-box ✓.**
  - The Bernstein-ellipse rectangle covers the ellipse.
  - The digamma rectangle has a pole assertion. For DH, Re ∈ [¾ − y/2, ¾ + y/2] covers both w and conj(w′).
  - |j_mj_n| ≤ e^{2b}; |comb| ≤ Σ|c|cosh(y log n); |ψ| ≤ 1 + |χ|, |φ| ≤ |χ|(2 + |χ|).
- **R-split ✓.**
  - x₁ = LT₁ is a panel breakpoint, and the high/low flag is set by the panel midpoint. That matches C5/C6: W₁ − β on |t| < T₁ and
    W − β on [T₁, T♯).
  - ψ = tail(t + T) + tail(T − t) for t < T, and tail(t + T) + 1 − tail(t − T) for t > T, with a raise on an undecided t = T.
  - The head/tail split at N_cut is bounded by Zhu (13); the parity sectors decouple (C7 remark).
- **Assembly ✓.** (2/π)Σ√((2m+1)(2n+1)) j_m j_n v + [0 ± (2/π)√((2m+1)(2n+1))E_tot] + (±2·r_pole)a′_ma′_n + (β − η)δ_mn.
- **final:** min(λ_A^even, λ_A^odd, λ_D) − ε_C, `.lower()` ✓.
- **Verified Cholesky (y1_bchol) ✓.** R = A − cI − LLᵀ is computed in Arb with A's own ball radii, so the head radius is carried. Lower
  blocks are transposes of the stored upper blocks, and the diagonal blocks are used in full. With any midpoint L, λ_min(A) ≥ c − ‖R‖_F
  by Weyl, using `.upper()` and `.lower()` correctly. The residual jobs are asserted to tile the block rows, and the c strings to
  agree.

**Findings.**
- **T1 (R-tail, negligible).** In prep's ε_C, the head sum stops at N + 399, and the remainder is t_{N+401}/(1 − r) with
  r = t_{N+401}/t_{N+400}. So **t_{N+400} is never counted.** (DD does it right: t_{N+400}/(1 − r).) Fix: use t_{N+400}/(1 − r).
- **T2 (R-tail, negligible).** Both remainders apply one ratio test to a sum of two sequences, the Ω part and the pole part. Each
  component's ratio is decreasing; I checked: √((2k+3)/(2k+1))·X/(2k+3)·(k+N+1)/(k+N+2) for the Ω part, and the (L/2)/(2k+3)
  analogue for the pole part. The sum's ratio need not be decreasing, so bound each component's geometric tail separately.
- **Effect of T1 and T2:**
  - My corrected recomputation (epsc/bb_epsc.py) gives **ε_C = 1.08435511000·10⁻¹⁹¹**, equal to prep's to 12 digits.
  - The omitted term is 3.9·10⁻¹⁸⁴ of the sum.
  - DD is 2.163891453·10⁻³⁹² either way.
  - The margin is c ≈ 1.83·10⁻¹⁶⁷ against ε_C ≈ 10⁻¹⁹¹.
- **D1 (R-dir, holds but unasserted).** C4's bound φ·comb + ψ²λ ≤ λ + 2tail·(A − λ) needs A ≥ λ. It holds: ζ has A = 19.3063 > 6.4051,
  and DH has A_|b| = 20.910 > 6.184. But y1_fz3 does not assert it. Add `assert A >= lam`.
- **P1 (provenance).** Four md5s cited in §13/§10 do not match the files on disk. The values inside the files do match the memo.

  | file | memo cites | on disk |
  |---|---|---|
  | schur_dh_L1.81.json | 8e6b2b18 | **bef8083e** (8e6b2b18 is dh_wall.json's md5) |
  | dh_wall.json | 91b1a51f | **8e6b2b18** |
  | DH/refuse_par0.json | 28c41287 | **acf04cfa** |
  | DH/refuse_par1.json | 5c8a17d0 | **10148ec7** |

  The values match: Rayleigh −2.68968448084614e−23 / −7.78121225860504e−21, λ^DH 6.18419577128656, wall 4.02625137526. Correct the
  citations, at §13 and A11.

## 2. Reproductions and independent checks

| check | result |
|---|---|
| **prep reproduced** (v2 copy; Gauss rules recomputed fresh, Y1's gl_cache not used) | **prep.pkl byte-identical (92039cc2)**; prep.json equal except timing. So nodes, weights, node values v_i, E_tot 1.2082e−206, ψ_top, η, β, ω_max, ε_C, DD and λ_D all reproduce |
| **assembly from Y1's partials** (v3 copy) | head_par0.pkl **93a397f5** and head_par1.pkl **a6a78999**: **byte-identical** to Y1's |
| **independent residual** (bb_resid.py 7bb1b792, my own code: full symmetric A from the upper blocks, concatenated L block-rows, explicit Frobenius over both triangles) | even: ‖R‖_F ≤ **2.5290620e−189**, giving **λ_A ≥ 1.82668338106374e−167**, identical to Y1. Odd: ‖R‖_F ≤ **2.5288814e−189**, giving **λ_A ≥ 1.25344308242508e−162**, identical to Y1 (res0.out e52ce5d4, res1.out 48ccbfd5) |
| **head entries, sampled** (bb_prodcheck.py; my own summation over all 31 184 nodes from prep.pkl) | **56/56 overlap** Y1's stored head (orders 0–3, 1000/1001, 4000/4001, 8366/8367, 11 806–11 809, both parities). Max \|mid diff\| 1.0e−198, against stored radii of 1e−196 to 1e−192 |
| **head entries, one per block pair** (bb_prodcheck2.py ff30a5a2, seed 20261102) | **156/156 overlap**: one random entry in EVERY upper block pair, 78 per parity, so all 12 × 13 / 2 blocks are touched. Max \|mid diff\| 7.0e−201, at most 1.2e−7 of the stored radius (prodcheck2.out 739c22d7). With the byte-identical assembly, this covers the 4 product jobs; I judge a full products rerun (≈ 5.6 CPU-h) unnecessary |
| **Bessel tables vs Arb bessel_j** (j_n = √(π/2x)·J_{n+½}; exact midpoint + rad; references required finite with rad < 2⁻⁶⁰⁰) | 8 nodes: the **3 largest (x = 8366.73–8366.75)** and 5 seeded random (x = 15 … 6278). 10 orders each, including n ≈ x, n ≈ ex/2 and n = N − 1. **80/80 overlap, \|mid diff\| = 0.** My first pass let non-finite references through, which made some comparisons vacuous; the rerun requires tight references (bes/bes2.out 05dc7a09 for the 3 top nodes; bes/bes3.out for the 5 random nodes, from the final bb_bes_check2.py 4b3237e4 with precision retries) |
| **KB tails, independent** (tails/bb_tails.py: N_f via Arb bessel_i; tail by DIRECT integration from x outward, sinh/sin closed form, chunked, plus the far bound (2σ′/b)log((σ′X_f + b)/(σ′X_f − b)); no ½ − G cancellation) | tail(T − T₁) ∈ [5.4732, 5.4979]·10⁻⁹⁵ ∋ Y1's ψ_top/2 = 5.48555e−95. tail(T♯ − T) = 0.0068501709183279 gives **β = 0.0527218536994 exactly**. Y1's η = 3.0947e−187 lies inside my bracket |
| A_{L′} | Σ_{log n ≤ 3.62} 2Λ(n)/√n = 19.306310619744097871, recomputed from scratch ✓ |

**The validation gap at 1.495** (2.4599e−96 against the record 2.9648e−96) is explained by design, not error:
- V1495's head estimate is 2.4848e−96, certified at f = 0.99.
- The record uses a different design: ε 0.3 against 0.25, T♯ 1705 against 1418, N_cut 3694 against 3112.
- λ_min(R̃) depends on the design, and every design's R̃ is a valid lower form, R̃ ≤ Q. So both numbers are lower bounds for λ*(1.495),
  and neither contradicts the other.
- The same holds at 1.15 (β 0.10 against 0.26).
- At 1.75 the shift fraction is f = 0.9 (c = 0.9 × 2.0296e−167), so the certificate sits about 10% below the head's estimated
  λ_min.

## 3. DH twin (code read; not re-run)

- y1_refuse computes vᵀFv/vᵀv in Arb on the ball matrix F, with the head radii included. It is certified negative: **−2.6897e−23 even,
  −7.7812e−21 odd**. By interlacing, the full head is then indefinite.
- "Exactly one negative eigenvalue per parity" is an approximate-eig count, labelled as such ✓.
- The memo frames it correctly: refusal by the pipeline, R̃^DH ≤ Q^DH. DH's own negativity is W1/gate 3 (A151).
- The values sit just below the V_192 class values (−2.2132e−23, −7.1718e−21), as min over a larger space of R̃ ≤ min Q requires ✓.
- β_DH = 1.858 needs A_|b| ≥ λ^DH: 20.91 ≥ 6.18 ✓ (D1).

**Scope** (as the memo says): POS(1.75) is a finite fragment, with no inductive step. It does not isolate the Euler product as the
cause (DH also differs in Γ-factor and conductor). It is not RH, and it uses no RH input.

## 4. Status

**CONFIRMED.** T1, T2, D1 and P1 are for Y1 to apply (wording and asserts; no recompute needed). The 1.75 rung now supersedes:
- Z0's held Z-2;
- B94, B113 and B114 (at X ≤ 8367);
- the "≈ 200 CPU-h as built" text.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

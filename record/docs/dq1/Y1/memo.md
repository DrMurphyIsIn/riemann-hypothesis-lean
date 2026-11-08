# Y1: the zero-FREE rung of X1's ladder — full-class Weil positivity from the prime and archimedean sides only (wave 4, agent Y1, 2026-11-01)

AI work, same session, NOT reviewed by bb, NOT an operator read-back. conjecture1_proved = False, which is a status, not a
prediction. **Nothing here is progress on RH.** Brief: dq1/WAVE4.md (1a847b4f) §1, §2, §4 Y1; lead's message (Y1 task 1–5).

**Labels.** PROVED = argued in full here. CERTIFIED = python-flint 0.6.0 ball arithmetic (Arb), every operation enclosed, every
remainder bounded (trust class ARB; same-session code, unreviewed). COMPUTED = float/mpmath or an Arb run that is not a
certificate. RECORD = a team file, quoted with file:line and md5. CITED-READ = not used this session (no literature was re-read;
the literature comparisons below are RECORD, via X1's CITED-READ entries). FROM MEMORY = none is load-bearing.

**No zero of ζ (or of any fake) enters any certificate in this memo.** No FLINT zero list, no kernel RH-to-height, no zero count.
The inputs are: Λ(n) for log n ≤ 2L′, the digamma function, π, the Arb Schur bound λ ≥ λ_max(P_{L′}) (X1's code), and, for the
calibration fakes, their Dirichlet coefficients and Γ-data (W1's Arb code).

---

## 0. One screen

0. **UPDATE (§13, user-approved run): the DH rung at L = 1.75 is CERTIFIED full class and zero-free.**
   - For every complex g ∈ C_c^∞(−1.75, 1.75): **Q(g) ≥ 1.8266·10⁻¹⁶⁷‖g‖²**. The inputs are only Λ(n), the digamma function and
     λ_max(P_{1.81}).
   - The identical pipeline REFUSES DH at its head: it is certified indefinite at −2.6897e−23 (even) and −7.7812e−21 (odd), with one
     negative direction per parity, matching κ_DH ≥ 2. DH itself is certified negative there (W1/gate 3).
   - New pieces: a Kaiser–Bessel split kernel, adaptive exact-midpoint Bessel tables (Miller turned out unnecessary), and a blocked
     split verified Cholesky. Prolate columns were not needed.
   - Cost ≈ 7.5 CPU-h against the 16 CPU-h cap. **CONFIRMED by bb** (REVIEW_Y1_L175 965a9b4c; findings T1, T2, D1, P1 applied, §13.5).
1. **The zero-free rung exists and is cheap. It is certified full class to L = 1.495, past EP5's certified crossing.**
   - For every complex g ∈ C_c^∞(−L, L), with NO zero input (CERTIFIED, Arb; bb PASS (REVIEW_Y1 5dcc2b16; AI review, not an operator read-back)):

     | L | Q(g)/‖g‖² ≥ | CPU |
     |---|---|---|
     | 1.0 | 3.9736e−30 | 68 s |
     | 17/16 | 3.4663e−35 | 127 s |
     | 1.15 | 1.4208e−43 | 237 s |
     | 1.2 | 3.8649e−49 | 145 s |
     | 1.3 | 4.1678e−62 | 383 s |
     | 1.4 | 5.8947e−78 | 656 s |
     | **1.495** | **2.9648e−96** | **2319 s** |

   - Gates: inside Zhu's two-sided certified enclosure at L = 0.8 (1.0641e−17 ∈ [8.9e−18, 2.27e−17]). At 1.15 it sits above X1's
     banking value and inside X1's bracket [1.4125e−43, 4.8118e−43]. The head blocks agree with X1's independent geometric
     evaluator to 1e−13.
2. **The exact chain (§2)** is X1's band inequality with the low band read on the PRIME side:
   Q ≥ POLE + (β − η)‖g‖² + (1/2π)∫_{|t|<T♯}|ĝ|²(W₁ − β), with W = Ω − φ·comb_{L′} − ψ²λ_max(P_{L′}), plus Zhu's tail coupling and a
   verified Cholesky.
   - Its only inputs are Λ(n) for log n ≤ 2L′, the digamma function and the Arb Schur bound on λ_max(P_{L′}).
   - **The zeros never bought reach; the operator bound did.** The zero-free head is the same size as X1's zero-side head, so the
     zero-free certificate costs the same: 105 CPU-s against X1's 324 at L = 1.15.
3. **Calibration: the certificate fails at the axiom each fake breaks.**
   - **Full class, same parameters:** ζ passes and the fake is refused at the head.
     - Gdiv at 0.555: ζ ≥ 2.4832e−8.
     - H at 1.15: ζ ≥ 1.1792e−43; H refused, and H certified negative zero-free at −0.31011.
     - EP5 at 1.495: ζ ≥ 2.9648e−96, while EP5 is certified negative from 1.493945 (W1).
   - **Class level, both sides certified zero-free:** ζ ≥ 7.9431e−101 and DH ≤ −2.2132e−23 on V_192 at 1.75, and likewise for EP5,
     H and Gdiv at their crossings. Each fake's value equals W1's independent witness to 10–12 digits.
4. **Bottleneck toward DH (1.75), measured:** the head size N_cut ≈ eLT♯/2 is set by T♯ ≈ max(T_op(L′), T* + D(margin)). At 1.75 the design is N_cut = 22 162, ≈ 260 000 nodes, ~170 digits, and the upward Bessel recurrence breaks down even at 12 288 bits. Probe-measured unit costs give **≈ 200 CPU-h as built, ≈ 10–13 CPU-h with all the designed workarounds**.
   - Workarounds that WORK: exact ψ² from T* (−30% modes), wide ellipses (−59% nodes), adaptive Bessel precision, split jobs.
   - Better Schur weights cannot help: λ_max is twist-invariant (PROVED), and the bound is within about 1% of it.
   - The band split FAILS as a certificate for a located, PROVED reason, Lemma B: forms with a compactly supported symbol are PSD
     on PW_L only if the symbol is ≥ 0 a.e. This is so even though all 54 bands at 1.75 have positive local margins (COMPUTED).
     Next: a coupled multi-band LDLᵀ.
   - Designed, not built: a Kaiser–Bessel kernel (split distance ÷ e) and a prolate basis.
   - **Full class at 1.75 was beyond the 4 CPU-h cap: STOPPED, cost reported (§5.3). SUPERSEDED: approved and certified, §13.**
5. **What it means (§7).**
   - It is not RH and not banking. It uses no RH input. It is ζ-specific.
   - It is a zero-free separation, in the sense "ζ certified positive at an L where F is certified negative", of ζ from TW, EPQ2,
     Gdiv, H and **EP5** in the full class, and from **DH** only on V_192.
   - KWin2's ladder: the DH-discriminating full-class rung, L ∈ [1.71, 1.75], was the one not reached, and the obstacle was cost,
     not a verification height. **It is now reached (§13).**


---

## 1. Inputs read (all RECORD, md5 checked this session)

| file | md5 | read |
|---|---|---|
| dq1/WAVE4.md | 1a847b4f | all |
| dq1/X1/memo.md | 1a36b1d3 | all (1503 lines): §2 band inequality, §3 operator bound, §3(c) the prime-side version, §13.4 cost model, §14–§18 |
| dq1/REVIEW_X1_FINAL.md, REVIEW_X1_S1517.md | abf22096, 427b1cdc | all; :1–80 (R-a, λ_max round-up, the Trefethen remainder) |
| ww1/W1/crossings.md | dbdd71d9 | :1–140 (L*_F table, §1 the seven forms, §2 discretisation) |
| ww1/W1/out/cert_witnesses.json, cert_all_*.json | — | witness quotients (L, N, quotient) |
| ww1/W1/out/wobjects.py, wcert.py, wcert2.py | 39228e11, 88af6ca3, 73cfbbcc | copied to Y1/scripts/x1copy/ and imported (Γ constants, prime data in Arb) |
| ww1/gates/gate0.md | bf01c550 | :1–60 (verdict NO; W3.2: λ*(1.5) ≤ 2.3e−81 at N = 192, :26) |
| gates/kwin2_one_prime_decision.md | 5b18f659 | :15–35 ("rungs below L ≈ 1.86 cannot separate ζ from DH", :26–27) |
| X1 scripts (copied, never edited) | x1_schur_iter 5de59f8f, x1_schur_exact 333aed95, x1_popnorm ea66c118, x1_geom a4cf94a3, x1_pilot_lib 83476f99, x1_pilot (as-run) 33baaad5 | Y1/scripts/x1copy/ |

---

## 2. Task 1: the zero-free rung — the exact inequality chain (PROVED)

**Setting** (X1 §2 normalisation = W1 §1 = Zhu (2) = Liu (1), RECORD X1/memo.md:237–243). g ∈ C_c^∞(−L, L), complex allowed;
ĝ(z) = ∫g(u)e^{−izu}du; ĥ(z) = ĝ(z)·conj ĝ(z̄); ‖g‖² = (1/2π)∫|ĝ|². The Weil form is

  Q(g) = ĥ(i/2) + ĥ(−i/2) + (1/2π)∫|ĝ|²Ω dt − ⟨P_L g, g⟩,   Ω(t) = Re ψ(¼ + it/2) − log π,

P_L = Σ_{log n ≤ 2L} Λ(n)n^{−1/2}(τ_{log n} + τ_{−log n}) compressed to L²[−L, L]. This is the explicit formula read from the prime
side; **it contains no zero**. (Its zero side Σ_ρ ĥ(γ_ρ) is never used.) For g ∈ L²[−L, L], ⟨P_L g, g⟩ = (1/2π)∫|ĝ|² comb_{L′}
for every L′ ≥ L, comb_{L′}(t) = Σ_{log n ≤ 2L′} 2Λ(n)n^{−1/2}cos(t log n), because the extra terms are h(log n) = 0.

**Smooth split** (X1 §2, §3(c); RECORD :245–268, :338–340). Fix ε > 0, k even, a = ε/(2k), T > 0;
K₁(t) = c_k sinc(at)^k (c_k = a/I_k, ∫K₁ = 1, type ε/2), χ = 1_{[−T,T]} ⋆ K₁ ∈ [0, 1], ψ = 1 − χ, φ = 1 − ψ². L′ = L + ε/2,
λ ≥ λ_max(P_{L′}).

**Chain.** For every complex g ∈ C_c^∞(−L, L):

(C1) Q(g) = Q[ĥφ] + Q[ĥψ²], where Q[F] := F(i/2) + F(−i/2) + (1/2π)∫FΩ − (1/2π)∫F·comb_{L′} is the prime-side explicit-formula
     functional. Linearity, and both test functions are admissible: ĥφ is the transform of h ⋆ φ̌ ∈ C_c with support in
     [−2L′, 2L′] (φ̌ = 2χ̌ − χ̌⋆χ̌, χ̌ = (sin Tx/πx)·K̂₁, K̂₁ a compactly supported C^{k−2} spline), and ĥψ² = |ĝ₁|² with
     g₁ = g ⋆ ψ̌ ∈ C_c^∞(−L′, L′).
(C2) Q[ĥψ²] = Q_{L′}(g₁) ≥ ĥψ²(±i/2) + (1/2π)∫|ĝ|²ψ²(Ω − λ)  since ⟨P_{L′}g₁, g₁⟩ ≤ λ‖g₁‖² (Schur bound, X1 §3; the one line).
(C3) The pole terms recombine: ĥφ(±i/2) + ĥψ²(±i/2) = ĥ(±i/2), since φ + ψ² ≡ 1 as entire functions.
     Hence **Q(g) ≥ R(g) := POLE(g) + (1/2π)∫|ĝ|²W dt,  W = Ω − φ·comb_{L′} − ψ²λ**.
(C4) On |t| ≥ T♯ (T♯ > T): ψ ≥ 1 − tail(t − T), so φ ≤ 2 tail(t − T), and φ·comb + ψ²λ ≤ λ + φ(A − λ) with A = comb_{L′}(0).
     Ω is increasing (X1 §2, PROVED). So W ≥ β := Ω(T♯) − λ − 2 tail(T♯ − T)(A − λ) on |t| ≥ T♯. [tail(x) = ∫_x^∞K₁.]
(C5) On |t| < T₁ (any T₁ < T): ψ ≤ 2 tail(T − T₁), so ψ²(comb − λ) ≥ −η, η := (2 tail(T − T₁))²(λ + A).
     Write W = Ω − comb + ψ²(comb − λ) and replace W by W₁ := Ω − comb on |t| < T₁.
(C6) Dropping (1/2π)∫_{|t|≥T♯}|ĝ|²(W − β) ≥ 0:
     **Q(g) ≥ R̃(g) := POLE(g) + (β − η)‖g‖² + C(g),  C(g) = (1/2π)∫_{|t|<T♯}|ĝ|²(W₁ − β) dt**  (W₁ = W on T₁ ≤ |t| < T♯).
(C7) Legendre class per parity, primed coordinates (X1 §4): C′_mn = (2/π)√((2m+1)(2n+1))∫_0^X j_m j_n (W₁(x/L) − β)dx, X = LT♯;
     POLE′ = ±2a′a′ᵀ (+ even, − odd), a′_n = s_n√L√((2n+1)/2)·2i_n(L/2), s_n = (−1)^{⌊n/2⌋}. Parity sectors decouple for complex g
     (PROVED in the remark below). R̃ is then [[A, C_AD],[C_ADᵀ, D]] with A the N_cut-mode head.
(C8) Zhu (13) (X1 §14.1, bb-reviewed): |C′_mn| ≤ √((2m+1)(2n+1))K_n for n ≥ N_cut, K_n = (2/π)ω_max X^{n+1}/((n+1)(2n+1)!!) +
     2a_max√(2L)(L/2)^n e^{L²/8}/(2n+1)!! (|j_m| ≤ 1; |j_n(x)| ≤ x^n/(2n+1)!!; i_n(z) ≤ z^n e^{z²/2}/(2n+1)!! from its series).
     λ_min(R̃) ≥ min(λ_A, λ_D) − ‖C_AD‖, λ_D ≥ β − η − ‖C′_DD + POLE′_DD‖.
(C9) λ_A: verified Cholesky. A_c = A − cI; L_m = approximate Cholesky factor (midpoints); R = A_c − L_mL_mᵀ in Arb;
     λ_min(A) ≥ c − ‖R‖_F (Weyl; L_mL_mᵀ ⪰ 0 for any L_m).

**Remark (parity, PROVED).** Write g = g_e + g_o (even and odd parts). Then ĝ_e is even and ĝ_o odd as entire functions.
- The cross term 2Re(ĝ_e·conj ĝ_o) is odd in t, and W₁ − β is even, so it integrates to 0.
- With E = ĝ_e(i/2) = ĝ_e(−i/2) and O = ĝ_o(i/2) = −ĝ_o(−i/2), the pole terms are (E + O)·conj(E − O) + (E − O)·conj(E + O) =
  2|E|² − 2|O|².
So R̃(g) = R̃(g_e) + R̃(g_o), and the even sector carries +2|E|² and the odd sector −2|O|². This is the ±2a′a′ᵀ of (C7). A real
symmetric matrix that is positive definite gives a positive definite Hermitian form, so complex g are covered.

**Result.** If (C8)–(C9) give λ_min(R̃) ≥ c > 0, then **Q(g) ≥ c‖g‖² for every complex g ∈ C_c^∞(−L, L), with no zero input.**

**The rigorous quadrature** (C7). Gauss–Legendre on panels of [0, X], breakpoint at LT₁; remainder per panel (Trefethen ATAP
Thm 19.3, the form bb checked in REVIEW_X1_S1517 item 2): h(64/15)Mρ^{−2n}/(ρ² − 1), M ≥ sup|j_mj_nω| on the Bernstein ellipse
of semi-minor b, bounded by e^{2b}·M_ω with:
- |Ω(z)| ≤ max over the boundary of the w-rectangle of |ψ(w)| (+ log π), w = ¼ + iz/2; Arb balls on the boundary, maximum
  modulus; digamma poles excluded by an assertion (either Re w > 0 throughout, or Im w > 0 throughout);
- |comb(z)| ≤ Σ 2Λ(n)n^{−1/2}cosh(|Im z|log n);
- |χ(z)| ≤ (2/I_k)(k/(k−1))cosh(a|Im z|)^k (PROVED: |sinc w| ≤ cosh(Im w)·min(1, 1/|Re w|)), |ψ| ≤ 1 + |χ|, |φ| ≤ |χ|(2 + |χ|);
- |j_n(z)| ≤ e^{|Im z|} (Poisson representation).
Node values: Ω by Arb digamma; ψ = tail(t + T) + tail(T − t) (t < T), tail(t + T) + 1 − tail(t − T) (t > T), tail by cumulative
acb.integral over exact midpoints from a far point X_f with tail(X_f) ≤ c_k a^{−k}X_f^{1−k}/(k−1), plus the Lipschitz radius c_k·rad.

**Why this is the zero-free rung and not X1's.** X1 evaluated the low band Σ_ρ F_lo(γ_ρ) on the ZERO side (it needs every zero
below T₀ on the line: banking). Here the low band is evaluated on the PRIME side: the same explicit formula, read the other way.
The price is that the head must resolve the exact Weil symbol Ω − comb (sign-changing) instead of a sum of squares |ĝ(γ)|², so
the head must reach the frequency T♯ where the pointwise floor β > 0 holds (C4) — i.e. T♯ ≳ T_op(L′) = Ω⁻¹(λ_max(P_{L′})).

---

## 3. The pipeline, and its validation

### 3.1 Code (Y1/scripts; X1 and W1 code only as copies in x1copy/, never edited)

| file | role |
|---|---|
| y1_lib.py (5c9279db) | Bessel tables (X1's upward recurrence with the analytic switch), Λ-comb, Ω, the rectangle bound for \|ψ\|, the kernel K₁ with rigorous I_k and cumulative tails, the pole vector, approximate block Cholesky + Arb residual (chol_floor), inverse-iteration shift estimate |
| y1_fz.py (376259e0) | the zero-free full-class certificate (§2 chain), first version: runs up to L = 1.15 |
| y1_fz2.py | the same mathematics, memory-light (sub-chunked tables, incremental accumulation), configurable panels, Gauss-rule rounding and disk cache, adaptive Bessel precision, head saving for split jobs. Versions as run: f9499844 (Z4w), b2c3d0ce (Z4s, Z5s), 3a948608 (C1, C1G, C2H; VOID Z6s_L1.4b), 68bf1aec (VOID Z6s_L1.4c), 94276e2c (Z6s_L1.4d, Z7s_L1.495) |
| y1_chol.py (acdaa223), y1_assemble.py (7a172391) | split jobs: verified Cholesky of a saved head; final assembly min(λ_A, λ_D) − ‖C_AD‖ |
| y1_controls.py (735b8aa6) | Δ_F = Q^F − Q^ζ on the head, exactly, for the Γ_R-type fakes H and Gdiv (W1 §1 coefficients) |
| y1_class.py (v2 1e4d5130; v1 0a9136d9) | zero-free CLASS Gram on V_N in position space, for ζ, DH, EP5, H, Gdiv: product integration of W1's archimedean kernel, exact for polynomials |
| y1_geom.py | X1's geometric evaluator x1_geom (a4cf94a3) plus Gdiv |
| y1_validate_head.py (b5ea4443), y1_witness.py | independent cross-checks against x1_geom |
| y1_design.py (72ae0715) | float planning only |
| y1_band.py, y1_bandlib.py, y1_local_explore.py, y1_band_explore.py | the band-split attempt (§5.2(d)) |
| y1_schur_record.py → out/schur_roundup_Y1.json (942af38c) | every λ string used, regenerated and checked against the Arb sup |

### 3.2 Validation (before any number below is quoted)

- **(V1) Smoke, L = 0.5:** Q ≥ 6.5822e−7‖g‖², below W1's certified upper bound 9.334e−7 (RECORD X1/memo.md:393) and above KWin2's
  kernel-checked 3.5e−7 (RECORD X1/memo.md:993–994; gates/kwin2_one_prime_decision.md:17). 5 CPU-s.
- **(V2) Gate, L = 0.8 (the R0 test X1 used):** even ≥ 1.0641e−17, odd ≥ 1.0903e−14. Both lie inside Zhu's certified two-sided
  enclosures, even [8.9e−18, 2.27e−17] and odd [8.206e−15, 2.347e−14] (RECORD X1/memo.md:1122). Zhu's certificate is itself on the
  prime side; ours sits 20% above his lower end. **PASS.**
- **(V3) An independent code path.** The stored head block was evaluated on g = (1 − (u/L)²)⁴ (even) and u(1 − (u/L)²)⁴ (odd) and
  compared with x1_geom, a separate position-space Arb evaluator that shares no code with the frequency pipeline:
  - L = 0.5: R̃ − Q = −8e−12 and −6.5e−11, i.e. R̃ ≤ Q as the chain requires, with the gap equal to the dropped high band;
  - L = 0.8 and 1.15: agreement inside x1_geom's ±1e−13 ball (validate_head.json 4fe9b3e7, dec7f990).
  This checks the pole vector, Ω, the comb, the primed signs and the normalisation in one stroke.
- **(V4) Against X1's banking certificates (same window, zero side, RECORD X1/memo.md:24, :42, :51):**

  | L | zero-FREE (this memo) | X1 zero-side lower bound | certified upper bound on λ* |
  |---|---|---|---|
  | 1.0 | 3.9736e−30 | 4.2169e−30 | 6.283e−30 (gate0) |
  | 17/16 | 3.4663e−35 | 3.7558e−35 | 7.5211e−35 (X1 §18) |
  | 1.15 | **1.4208e−43** | 1.4125e−43 | 4.8118e−43 (X1 §17) |

  At L = 1.15 the zero-free bound is above X1's banking one, and inside X1's bracket.
- **(V5) Class level, zero-free (y1_class), two-sided.** At L = 1.15 on V_64: 2.9305e−34 ≤ λ_min ≤ 2.9602e−34, against X1's
  zero-side COMPUTED 2.94e−34. The fakes' class minima reproduce W1's independently certified witnesses to 12 digits (§6.2).
- **(V6) Regression:** y1_fz and y1_fz2 give identical certificate strings at L = 0.8.
- **(V7) Defects found during the work.** All were found and fixed before any affected number was used.
  - The split point T₁ was carried at 320 bits into the HIPREC panel geometry. This produced Bessel radii of 4.8e−27; fixed, they
    are 7.7e−121.
  - Arb's digamma returned NaN on wide rectangle balls. Replaced by maximum modulus on boundary balls.
  - The kernel-tail far bound was fixed at 2⁻²⁶⁰. That made run 1.4b VOID; the bound now follows the working precision.
  - **HIPREC = 2048 bits is not enough for the upward Bessel recurrence when x < n < ex/2 and X is large.** At x ≈ 1557, n ≈ 2120 the
    ball radius reaches 1e−39. Run 1.4c was refused by the ladder: residual 1.6e−30 against a margin of 6e−78. VOID; fixed by
    making HIPREC adaptive (3072 bits at 1.4, 4096 at 1.495). X1 flagged the same issue at x ≈ 3000 (X1/memo.md:770).
  - y1_class v1 evaluated the Legendre moments at the working precision, and the ball recurrence widened them by (1 + √2)^m. For
    ζ at 1.75, N = 192 this left a radius of 9e−67; v2 fixes it.
  Each VOID directory carries a VOID.txt.


---

## 4. Task 2: the zero-free ladder, measured cost versus L

**Theorem family (CERTIFIED; ZERO-FREE; bb PASS (REVIEW_Y1 5dcc2b16; AI review, not an operator read-back)).** For every complex g ∈ C_c^∞(−L, L), Q(g) ≥ c(L)‖g‖², with
c(L) as in the "full class" column. The values are lower ends of Arb balls, rounded DOWN at the 5th digit. The inputs are only
Λ(n) for log n ≤ 2L′, the digamma function, and λ ≥ λ_max(P_{L′}).

| run | L | mode | ε, k | L′ | λ (≥ Arb sup) | T₁ | T | T♯ | N_cut | nodes | η | β | ‖C_AD‖ | **full class c(L) ≥** | odd sector ≥ | CPU-s | wall-s | peak RSS (GB) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| smoke_L0.5 | 0.5 | op | 0.8, 20 | 0.9 | 1.6651557847379626 | 33.217 | 122 | 137 | 232 | 2209 | 4.5e−12 | 0.2369 | 2.1e−91 | **6.5822e−7** | 1.3198e−4 | 5.4 | 2.4 | 0.35 |
| C1_L0.555 | 0.555 | star | 0.8, 20 | 0.955 | 1.7697243560608669 | 19.1 | 114 | 131 | 240 | 2432 | 6.6e−14 | 0.2869 | 7.1e−92 | **2.4832e−8** | 7.2518e−6 | 3.4 | 1.4 | 0.19 |
| Z0_L0.8 | 0.8 | op | 0.8, 20 | 1.2 | 2.745840688724518 | 97.878 | 216 | 247 | 407 | 4384 | 4.9e−23 | 0.3225 | 2.3e−72 | **1.0641e−17** | 1.0903e−14 | 17.0 | 6.7 | 1.06 |
| Z0s_L0.8 | 0.8 | star | 0.8, 20 | 1.2 | 2.745840688724518 | 31.2 | 150 | 185 | 345 | 3439 | 2.2e−23 | 0.2539 | 8.2e−80 | 8.7702e−18 | 9.1328e−15 | 11.7 | 4.8 | 0.83 |
| Z1_L1.0 | 1.0 | op | 0.6, 30 | 1.3 | 3.2339700800620386 | 159.47 | 400 | 450 | 750 | 9251 | 2.2e−35 | 0.2958 | 4.9e−65 | **3.9736e−30** | 1.0124e−26 | 67.6 | 24.7 | 2.97 |
| Z1s_L1.0 | 1.0 | star | 0.8, 30 | 1.4 | 3.727233982008139 | 46.5 | 262 | 338 | 600 | 7115 | 3.0e−39 | 0.2511 | 3.1e−68 | 3.2434e−30 | 8.3142e−27 | 40.4 | 15.1 | 1.94 |
| Z2_L17_16 | 17/16 | op | 0.6, 40 | 1.3625 | 3.550415307998193 | 218.83 | 524 | 582 | 980 | 12020 | 9.7e−41 | 0.2767 | 7.1e−64 | **3.4663e−35** | 1.2862e−31 | 126.6 | 46.2 | 5.69 |
| Z3s_L1.15 | 1.15 | star | 0.6, 40 | 1.45 | 4.007545974988206 | 62.7 | 389 | 483 | 895 | 10331 | 7.9e−49 | 0.2644 | 1.2e−64 | 1.1792e−43 | 5.7016e−40 | 104.5 | 39.3 | 5.01 |
| Z3_L1.15 | 1.15 | op | 0.5, 40 | 1.4 | 3.727233982008139 | 261.15 | 653 | 722 | 1270 | 15109 | 5.6e−49 | 0.2764 | 1.4e−63 | **1.4208e−43** | 6.8984e−40 | 236.8 | 86.9 | 9.71 |
| Z4s_L1.2 | 1.2 | star | 0.6, 50 | 1.5 | 4.315665784655873 | 69.3 | 471 | 608 | 1135 | 15247 | 5.6e−58 | 0.2508 | 6.0e−65 | **3.8649e−49** | 2.5160e−45 | 144.7 | 56.1 | 2.77 |
| Z4w_L1.2 | 1.2 | star, wide panels | 〃 | 〃 | 〃 | 〃 | 〃 | 〃 | 1135 | **6200** | 〃 | 〃 | 〃 | 3.8649e−49 (identical) | 〃 | 304.7 (250 s were Gauss roots, since cached) | 288 | 2.45 |
| Z5s_L1.3 | 1.3 | star, wide | 0.5, 60 | 1.55 | 4.609696979082146 | 84.6 | 654 | 822 | 1595 | 10368 | 3.2e−66 | 0.2511 | **3.6e−63** | **4.1678e−62** | 4.1972e−58 | 383.4 | 274.3 | 4.69 |
| Z6s_L1.4d | 1.4 | star, wide, HIPREC 3072 | 0.4, 60 | 1.6 | 4.923489629010791 | 103.3 | 864 | 1112 | 2346 | 16576 | 1.0e−78 | 0.2508 | 2.4e−103 | **5.8947e−78** | 1.1184e−73 | 655.6 | 338.6 | 9.62 |
| **Z7s_L1.495** | **1.495** | star, wide, HIPREC 4096, split jobs | 0.3, 80 | 1.645 | 5.213830398818928 | 124.9 | 1452 | 1705 | 3694 | 29056 | 2.1e−100 | 0.2554 | 5.7e−101 | **2.9648e−96** | 6.8809e−92 | 1858 + 2 × 231 | 710 + 233 | 10.4 (main), 9.9 per worker |
| **L175_full/Z** | **1.75** | star, **Kaiser–Bessel b = 110**, h = b = 64, split jobs (§13) | 0.12 | 1.81 | 6.405054467283569 | 208.07 | 4172 | 4781 | 11 810 | 31 184 | 3.1e−187 | 0.0527 | 1.1e−191 | **1.8266e−167** | 1.2534e−162 | ≈ 24 000 | — | 13.6 (main), 9.8 per worker |

Hashes (params → result; first 8): smoke 20e869cd→0c2fc8e8; C1 fe86cbdd→b6be9910; Z0 7a9c1ce9→9c813953; Z0s b07cb7f9→caa9c133;
Z1 7627542d→11557158; Z1s 2ab1b960→7f86fb2f; Z2 8daab665→04e41353; Z3s 1e3323cd→b90832e5; Z3 ba302ca7→e619d0f0; Z4s
fe947d24→046220aa; Z4w 14d92f0d→622b9f9b; Z5s 2dd07ac8→1614b3f5; Z6s_L1.4d a5589331→39039132; Z7s c17dc699→eff82099, certificate 7694b4a0 (precision 448 bits).
The working precisions were 256, 192, 256, 256, 256, 256, 288, 320, 320, 352, 352, 384 and 416 bits, in table order.

**Readings.**
- **17/16 (Liu's window).** Liu's zero-free Theorem B gives 2⁻⁴⁹¹⁶² ≈ 10⁻¹⁴⁷⁹⁹ (RECORD X1/memo.md:157). The zero-free bound here is
  3.4663e−35, about 14 764 orders of magnitude larger, and within a factor 2.2 of the certified upper bound 7.5211e−35. At L = 1,
  Liu's Theorem A gives 2⁻¹⁵¹ ≈ 3.5e−46; the bound here is 3.9736e−30.
- **Past 17/16.** L = 1.15, 1.2, 1.3, 1.4 and 1.495 are zero-free full-class windows beyond every certified window in X1's
  literature list (Zhu 0.8, Liu 17/16; RECORD X1/memo.md §13.3).
  - At 1.15 the zero-free certificate replaces X1's banking R2 (1.4125e−43), with a slightly larger constant and **no RH input**.
  - At 1.2 the bound 3.8649e−49 sits below Zhu's reference floor 7.94e−49. That floor is a reference value, not a bound
    (RECORD X1/memo.md:154).
- **N-1 (bb REVIEW_Y1 5dcc2b16 :85).** For the tail-block norm ‖C′_DD + POLE′_DD‖, runs up to 1.495 (y1_fz/y1_fz2) inherited
  X1's `dd *= 2`: an allowance for the terms beyond N + 400 that is not itself bounded. It is immaterial at those runs
  (DD ≈ 1.6e−209 against β ≈ 0.25). The 1.75 code (y1_fz3) replaces it by ratio-test remainders t_{N+400}/(1 − r), one per component (§13.5, T1/T2).
- **Margin law (COMPUTED from the certified values).** log₁₀ c(L) = −16.97 (0.8), −29.40 (1.0), −34.46 (17/16), −42.85 (1.15),
  −48.41 (1.2), −61.38 (1.3), −77.23 (1.4), −95.53 (1.495). The local slope rises 62 → 81 → 96 → 111 → 130 → 159 → 193 per unit L. This is Zhu's
  ln-law shape −ln λ* ≈ 2π²N(T*)/ln N(T*) (RECORD X1:471) and W3's doubly exponential envelope (RECORD ww1/gates/gate0.md:23–26).
  W3/gate 3 bounds λ*(1.5) ≤ 2.3e−81 (N = 192 Ritz value, RECORD gate0.md:26), and the 1.495 lower bound 2.96e−96 is consistent with
  it.
- **"The smallest L at which a zero-free certificate is feasible" (task 2).** Every L tried is feasible. The zero-free certificate
  costs about the same as X1's zero-side one, not 100× more: 105 CPU-s against X1's 324 at L = 1.15.
  - X1 expected the zero-free version to need Zhu-type 10–30 CPU-hour heads (X1/memo.md:487, :551).
  - The reason it does not: once X1's operator bound and the smooth split are in place, both heads must reach the same T♯ ≳ T_op(L′),
    the frequency where W ≥ β pointwise.
  - The zeros only made the low band a sum of squares. They never shortened the head.
  - **So the zeros were not buying reach; the operator bound was.**
- **Cost against L (measured).** CPU ≈ 5.0·(N_cut/232)^2.24 s on the first configuration (log-log fit, R² = 0.9989 on eight
  runs, 232 ≤ N ≤ 1270). From 1.2 on, wide panels and the caches change the constant. The growth drivers:
  - N_cut ≈ eLT♯/2 + slack, with the slack ≈ 230 needed because ‖C_AD‖ ≈ e^{−slack}. The 1.3 run, with slack 143, lost 8% of its
    margin to ‖C_AD‖ = 3.6e−63.
  - T♯ ≈ max(T_op(L′), T* + D(margin)) + transition, with T* = 2πe^{2L}.
  - Digits ≈ −log₁₀ λ*(L) + 40, and Bessel precision ≈ 2048 + (growth of the upward-recurrence error for x < n < ex/2).


---

## 5. Task 3: the bottleneck towards DH's window, and the ways around it (each attempted)

### 5.1 Anatomy of the cost at large L (from the measured runs)

The head of the zero-free certificate has N_cut ≈ eLT♯/2 + 230 Legendre modes. Its entries need about −log₁₀λ*(L) + 40 digits,
it needs about 8.5–11.4 quadrature nodes per unit of x = Lt (measured at 1.2 and 1.495), and the Bessel tables need extra precision for x < n < ex/2. T♯ is fixed
by two independent walls:

1. **The operator wall.** W ≥ β > 0 pointwise needs Ω(T♯) > λ, so T♯ > T_op(L′) = Ω⁻¹(λ_max(P_{L′})) ≈ 2π e^{λ_max}. Here
   λ_max(P_{L′}) is twist-invariant: modulation by e^{iθx} is unitary on L²[−L′, L′] and conjugates P to P_θ (PROVED, one line:
   τ_s(e^{iθx}u) = e^{iθx}e^{−iθs}τ_s u). So no frequency-local improvement of the uniform bound exists. (X1's M7 verdict
   "FAILS-as-needed", RECORD X1/memo.md:509, is the same fact.) The Schur bound is already within 0.4–1.6% of the M = 1600 compressed λ at every L′ used, and
   the compressed λ is itself a lower bound for the true λ_max (schur_roundup_Y1.json: 1.6652 vs 1.6399 at 0.9 … 5.2138 vs 5.1915
   at 1.645). So better Schur weights cannot move this wall by more than about 1%.
2. **The split wall.** ψ must be ≤ δ ≈ (10⁻⁵λ*/(λ + A))^{1/2} where the minimiser lives (|t| ≲ T* = 2πe^{2L}). Then ψ rises to ~1 by
   T♯. A type-ε/2 kernel needs a distance D(δ) ≈ 2e·ln(1/δ)/ε for sinc^k at the optimal k ≈ ln(1/δ).

| target | T* | λ(L′) | T_op(L′) | D(δ), sinc^k | design T♯ | N_cut | digits | status |
|---|---|---|---|---|---|---|---|---|
| 1.4 (run) | 103 | 4.9235 (L′ = 1.6) | 864 | 755 at margin 1e−72 | 1112 | 2346 | ~95 | **CERTIFIED** 5.8947e−78, 656 CPU-s |
| 1.495 (run) | 125 | 5.2138 (1.645) | 1155 | 1327 at 1e−94 | 1705 | 3694 | ~110 | **CERTIFIED** 2.9648e−96, 2319 CPU-s |
| 1.75 (DH; design only) | 208 | 6.7065 (1.85) | 5138 | 8668 at 1e−160 | 9221 | 22 162 | ~170 | not run: cost §5.3 |

At 1.75 the split wall dominates (T* + D = 8876 > T_op = 5138).

### 5.2 The ways around, each attempted

**(a) Exact ψ² in the head from T₁ = T* ("star" mode).** In X1's design ψ had to be tiny on all of [0, T_op]. With the ψ²-loss kept
exactly in the head, it only has to be tiny where the minimiser lives.
- **WORKS.** N_cut falls 30% at 1.15 (895 against 1270), and the certificate drops only from 1.4208e−43 to 1.1792e−43.
- It is the default from 1.2 on. COMPUTED design at 1.75: N_cut = 22 162 (star), against 32 976 in op mode (ε 0.3, T♯ = 13 805).

**(b) Wide Bernstein ellipses** (panels of length 16, semi-minor 8).
- The integrand grows like e^{(2 + 2L′/L)b}, but the ellipse parameter grows faster.
- **WORKS:** nodes fall 59% at 1.2 (6200 against 15 247), with the identical certificate. The Gauss roots at HIPREC are now
  cached on disk.

**(c) Better Schur weights.** **At most about 1% is available** (wall 1 above). Not pursued.

**(d) A frequency band split** ("local twisted norms"). Keep the high-precision head only up to T_c ≈ 1.3T* and certify
[T_c, T♯] in bands of width Δ at low precision, in modulated Legendre bases.
- Evidence it should work numerically (COMPUTED; y1_band_explore.py; float64): at L = 1.75 all 54 bands of width 100 on
  [250, 5650] have a positive generalised margin, worst 0.289 (band [250, 350]). The band [150, 250], which contains T* = 208, is
  negative (−0.154). At 1.15 the bands turn positive from [80, 120] (0.102; T* = 62.8).
- If it worked, the high-precision head at 1.75 would shrink from T♯ ≈ 9200 to ≈ 330: about 1000 modes instead of 22 000.
- **ATTEMPTED (y1_band.py, Arb) and FAILS as a certificate. The obstruction is located and PROVED (Lemma B):** *for a symbol σ
  with compact support I, the form F(g) = ∫|ĝ|²σ is ≥ 0 on PW_L iff σ ≥ 0 a.e. on I.*
  - Proof: restrictions to I of PW_L functions are dense in L²(I), and F is continuous in L²(I).
  - So a band whose symbol changes sign (comb > Ω at isolated points) is never PSD. Its negative values exist, but only with
    window energy ≪ ‖g‖² (super-oscillation). Each band certifies at best F_j ≥ −τ_j‖g‖², and Σ_j τ_j must beat λ* ≈ 10⁻⁷⁸ … 10⁻¹⁶⁰.
  - Measured at L = 1.15 (bands 1, 2, 7, 14; out/B3_L1.15_test/bands.json): the compressed band matrices have near-null
    eigenvalues ≈ 1e−100 (modes whose bulk lies outside the window). The Schur-complement loss c²/λ_A, with c = 1.7e−72, does not
    shrink with M, because the near-null modes and the coupled tail modes are the same edge modes.
  - **Next attempt (named, not run):** a coupled certificate over overlapping bands (block-tridiagonal LDLᵀ in a multi-band frame,
    with an explicit frame Gram), or an explicit Nazarov–Turán concentration inequality for PW_L bounding τ_j. The known constants
    for the latter are astronomically large, which is why it was not attempted.

**(e) A prolate / Kaiser–Bessel kernel in place of sinc^k** (the "smooth band split" item of the brief). DESIGNED, NOT
IMPLEMENTED.
- K₁ = |f|²/‖f‖², with f the inverse transform of I₀(β√(1 − ω²/σ′²)) on [−σ′, σ′], σ′ = ε/4. f is entire and of type ε/4, and
  f(t) = ₀F₁-type ∝ sinh(√(β² − σ′²t²))/√(β² − σ′²t²).
- |χ(z)| ≤ e^{ε|Im z|/2} by Plancherel–Pólya (PROVED).
- Its tail mass decays like e^{−σD}, against sinc^k's e^{−σD/e}, so D falls by a factor e.
- At 1.75 that moves T♯ to ≈ max(T_op(L′), T* + 3800) ≈ 3900–4200 (ε ≈ 0.10–0.12), and N_cut to ≈ 9500.

**(f) Prolate basis in place of Legendre.** Modes 2LT♯/π instead of eLT♯/2 (÷2.13). The Cholesky cost falls 10×, but the products
fall only 31%, because the Legendre tables are still needed to build the prolate columns. Not attempted.

**(g) Engineering.** All **WORK** and enabled 1.4 / 1.495:
- memory-light accumulation (RSS 1.06 → 0.28 GB at 0.8);
- split product and Cholesky jobs;
- Gauss-rule rounding and a disk cache;
- adaptive Bessel precision (HIPREC 3072 / 4096).

### 5.3 The 1.75 rung (DH's window): measured probe and cost

**Probe** (scripts/y1_probe175.py → out/probe175.json 693a1d07; 23 CPU-s; unit costs MEASURED, totals COMPUTED from them).
- **Bessel tables.** At the largest node x = L·T♯ = 16 136 with N = 22 162, the upward recurrence's ball radius becomes INFINITE at
  n = 10 887 (4096 bits), 14 785 (8192 bits) and 17 971 (12 288 bits). For x < n < ex/2 the analytic switch bound x^n/(2n+1)!! is > 1
  and cannot help. At x = 5379 a precision of 8192 bits suffices (radius 7.7e−121).
  - So the as-built table method needs more than 16 000 bits at 1.75, at ≥ 0.3 s per node.
  - **A rigorous Miller (backward) recurrence is required there.** It is not built.
- **Arb matrix products:** 6.2 ns per multiply-add at 448 bits and 9.9 ns at 704 bits (1200 × 600 × 1200, full-precision entries).
- **Verified Cholesky:** 6.0 s at m = 600 and 704 bits. The 1.495 run took 230 s at m = 1847 and 448 bits.

| configuration at L = 1.75 | N_cut | m per parity | nodes | products | Cholesky (both parities) | Bessel tables | total |
|---|---|---|---|---|---|---|---|
| as built: sinc^k, star | 22 162 | 11 081 | ≈ 2.6e5 (16 per unit x) | 2·m²·nodes·9.9 ns ≈ **176 CPU-h** | (m/600)³·6 s·2 ≈ **21 CPU-h** | upward recurrence is not usable; Miller ≈ 3 CPU-h | **≈ 200 CPU-h** |
| + Kaiser–Bessel kernel, ε ≈ 0.1 (T♯ ≈ 4000) | ≈ 9750 | 4875 | ≈ 8e4 | ≈ 10.5 CPU-h | ≈ 1.8 CPU-h | ≈ 1 CPU-h | **≈ 13 CPU-h** |
| + prolate columns | ≈ 4450 | 2225 | ≈ 8e4 | ≈ 7 CPU-h | ≈ 0.2 CPU-h | ≈ 1 CPU-h | **≈ 8–10 CPU-h** |
| op mode (COMPUTED design: ε 0.3, T♯ 13 805) | 32 976 | 16 488 | — | — | — | — | worse |

Memory: the 1.495 run peaked at 10.4 GB (main) and 9.9 GB per worker. At 1.75 the as-built design needs about 36× more (m²).

**Verdict (at the time): the full-class zero-free certificate at 1.75 is over the 4 CPU-h cap in every configuration. STOPPED, and
the cost is reported here.** **SUPERSEDED by §13:** the user approved 16 CPU-h, and the Kaiser–Bessel route ran at ≈ 7.5 CPU-h and
certified it. The cheapest credible route is about 10 CPU-h: Kaiser–Bessel kernel + Miller tables + (optionally) prolate columns
+ C-level Cholesky. The decision belongs to the lead and the user.



---

## 6. Task 4: calibration on DH, EP5, H and G at their certified crossings

The fakes' certified crossings (RECORD ww1/W1/crossings.md:30–37; witness files cert_witnesses.json):
- Gdiv (G, full divisor; single pole + 3-adic weights): 0.553125;
- H (G's zeros-only form; Ramanujan): 1.129493;
- EP5 (no Euler product): 1.493945;
- DH (no Euler product): 1.75.

Since Q_L(g) does not depend on L beyond supp g, a witness at L₀ certifies indefiniteness at every L ≥ L₀.

### 6.1 Full class, the same zero-free pipeline, identical parameters ("twins")

For the Γ_R-type fakes the identity Q^F = Q^ζ + Δ_F is exact (W1 §1; y1_controls.py). Δ_F consists of:
- the conductor constant (2 log q_F)‖g‖²;
- (r_F − 1)·POLE;
- the shift-overlap matrices of (c_F(n) − Λ(n))n^{−1/2}.

So R̃^F := R̃^ζ + Δ_F ≤ Q^F, and the twin uses ζ's exact parameters (ε, k, λ, T₁, T, T♯, N_cut, nodes, ladder).

| fake | L (≥ crossing) | ζ, same run parameters | the twin's head | certified negativity of the fake (zero-free) | failing step |
|---|---|---|---|---|---|
| Gdiv | 0.555 | **≥ 2.4832e−8** (C1) | **refused**, even sector: float λ_min −0.0449 (deg < 64 block −0.0438); odd passes at 1.1227 (C1G a9cf5d57) | our head's own deg < 64 proposal is NOT Q^Gdiv-negative (+0.00853 ± 4e−12, y1_geom; the R̃-head lies below Q). The certified negativity is W1's witness at 0.553125 (supp ⊂ [−0.555, 0.555]), re-evaluated by y1_geom at −3.2049791e−4 ± 7e−12 and by y1_class at −3.2049e−4; W1: −3.2050e−4 at 0.553125 (V_64), −5.5881e−4 (V_128) | the prime side at n = 3: c_G(3) = 3 log 3, with the pole removed (r = 0) |
| H | 1.15 | **≥ 1.1792e−43** (Z3s; 1.4208e−43 in op mode) | **refused** in both parities: float λ_min −1.033 (high-frequency artefact, as in X1 §14.3(a)); deg < 64 block −0.3185 (C2H 17bebb21) | **−0.31011143366 ± 3.8e−12 < 0**, CERTIFIED on our own head's deg < 64 proposal (y1_geom, no zeros; witness.json a7fe4466); ζ on the same vector +0.69699; X1: −0.31110 at 1.15 (RECORD X1/memo.md:1317) | the prime side at n = 9: c_H(9) = 15 log 3 (Ramanujan) |
| EP5 | 1.495 | **≥ 2.9648e−96** (Z7s; the run of §4) | not run as a twin. EP5's Γ_C(s) makes Δ_EP5 a growing multiplier, Ω_EP5 − Ω ≈ log t, which is not in y1_controls | W1: −6.8477e−6 at 1.493945 (V_128, ARB) | (expected, twin not built) the prime side: Λ_EP5(9) = 6.59 (6 log 3) and the composite n = 6 (RECORD W1 :35) |
| DH | 1.75 | **≥ 1.8266e−167** (§13, the 1.75 run) | **refused, certified indefinite** (−2.6897e−23 even, −7.7812e−21 odd; §13) | W1/gate 3: −7.1718e−21 (V_192 odd), −2.2132e−23 (even) | observed (§13): at the HEAD, where DH's composite coefficients b(n) (n = 4, 9, 14, 6, 21 …; RECORD W1 :36) enter the low band; NOT at the operator wall (λ_max(P^DH) ≈ 4.03 < ζ's 6.41) |

Refusing a form that is certified negative is automatic for any sound certificate. The informative half is that **ζ passes** at
the same L with the same parameters, and that the twin fails at the head, where only the fake's own data (prime coefficients,
conductor, pole) differ.
- **The failing step is named, and it is the axiom the fake breaks.** For Gdiv and H it is the 3-adic prime data (pole + 3-adic,
  and Ramanujan), entering through Δ_F in the head.
- **This differs from X1**, whose pipeline failed every fake at its INPUT: "zeros on the line to T₀" (banking; X1/memo.md:441–443).
  The zero-free pipeline never sees a zero, so it can only fail where the fake's coefficients or Γ-data enter.

### 6.2 Class level, both sides CERTIFIED zero-free, the same class V_N at the fake's crossing L (y1_class.py)

Lower ends come from verified Cholesky; upper ends are certified Rayleigh quotients of high-precision bottom vectors. Values are
rounded outward.

| L | class | ζ: λ_min(V_N) ∈ (even) | ζ (odd) | fake: certified Rayleigh quotient ≤ | W1's independent witness (ARB) | file |
|---|---|---|---|---|---|---|
| 0.553125 | V_64 | [4.3059e−8, 4.3495e−8] | [1.1808e−5, 1.1928e−5] | Gdiv even: **−3.2049e−4** | −3.2049790596e−4 | Gdiv_L0.553125_N64.json ea31d749 |
| 1.130664 | V_64 | [2.3795e−33, 2.4036e−33] | [4.1225e−30, 4.1643e−30] | H even: **−2.3763e−3** | −2.3763558246e−3 | H_L1.130664_N64.json 0d980fbd |
| 1.495117 | V_64 | [1.5006e−42, 1.5159e−42] | [5.3274e−41, 5.3813e−41] | EP5 even: **−8.7446e−6** | −8.7446089855e−6 | EP5_L1.495117_N64.json 1526b1de |
| **1.75** | **V_192** | **[7.9431e−101, 8.0235e−101]** | **[4.8092e−97, 4.8578e−97]** | DH even **−2.2132e−23**, odd **−7.1717e−21** | −2.2132e−23, −7.1718e−21 (gate 3, W1) | DH_L1.75_N192_v2.json 1ab67a51 |

- Every fake value agrees with W1's independently certified witness to 10–12 digits. W1 used different code: exact rational
  polynomials and monomial kernel moments.
- ζ's values agree with X1's zero-side class values, which must lie below the truth because they truncate the zero sum:
  2.94e−34, 2.339e−33, 1.442e−42 and ≥ 1.0e−101 (RECORD X1/memo.md:412–415, :760).
- **The DH row is a zero-free, ζ-positive / DH-negative certificate at L = 1.75 on the finite class of polynomials of degree
  < 192.** Cost: 272 CPU-s, 1 core.
- **The DH-negative side is a certified negative index, not a float λ_min** (lead, relaying bb REVIEW_Y4 bd73844d, RECORD). The two
  sector witnesses (odd ≤ −7.2e−21, even ≤ −2.2e−23) live in Q-orthogonal parity sectors, so κ_DH(1.75) ≥ 2 is CERTIFIED.
  - Our zero-free class Gram certifies the same two negative directions independently: −7.1717e−21 (odd) and −2.2132e−23 (even),
    from parity-decoupled sectors of the V_192 Gram.
  - So it reproduces κ_DH(1.75) ≥ 2 with no zero input.
  - Every DH-negative statement in this memo uses these certified Rayleigh quotients. None uses a float λ_min, and any float
    reading of κ_DH < 2 at L ≥ 1.75 is a resolution artefact.


---

## 7. Task 5: what a zero-free ζ-positive / fake-negative certificate means (honest)

**What is proved (CERTIFIED; bb PASS (REVIEW_Y1 5dcc2b16; AI review, not an operator read-back)).**
- POS₀(L): Q(g) ≥ c(L)‖g‖² for all complex g ∈ C_c^∞(−L, L), at L = 0.5, 0.555, 0.8, 1.0, 17/16, 1.15, 1.2, 1.3, 1.4 and 1.495.
- The proof reads only the prime side (Λ(n), log n ≤ 2L′), the archimedean side (Ω) and the pole. It uses no zero of ζ, no
  RH-to-height and no zero count.
- At the class level, V_N-positivity of ζ at the fakes' crossings, with each fake certified negative on the same class, including
  DH at L = 1.75 on V_192.

**What it means.**
1. **It is not RH and not progress on RH.** POS(L) at fixed L is a finite fragment: RH ⇔ POS(L) for every L. POS(L) at one L
   implies nothing about any individual zero.
   - AC7/AC1 (RECORD X1/memo.md:525–526): a window shorter than ~c₀/y is blind to an off-line pair of displacement y.
   - KT-WW1 v2 (no inductive step; RECORD ww1/gates/gate0.md verdict NO) is untouched. Nothing here is a step from L to L + δ;
     every rung is paid for afresh, at the doubly exponential price of §4–§5.
2. **It uses no RH input, so it is NOT banking.**
   - X1's L = 1.15 certificate is a consequence of the kernel-checked RH to 11 000 plus FLINT positions.
   - The zero-free 1.15 certificate (1.4208e−43) is an unconditional theorem about ζ's prime data. It has the same strength and
     a slightly larger constant.
   - The same holds for 1.2, 1.3, 1.4 and 1.495, where X1 had nothing certified. Zero-free, these are the strongest certified
     windows known to the team.
3. **It is ζ-specific.** The certificate consumes the Euler-product coefficients Λ(n) through the comb and through λ_max(P_{L′}),
   whose Schur test needs Λ(n) ≥ 0.
   - Run on a fake with the same parameters, it fails exactly where the fake's coefficients differ (§6.1).
   - **A ζ-positive / F-negative zero-free certificate at L is a separation statement:** the finite prime data of ζ below e^{2L},
     together with Γ_R, force positivity on the window, and those of F do not. The fake's own zeros are never consulted:
     - Gdiv at 0.555 and H at 1.15 are full class;
     - EP5 at 1.495 is full class (ζ certified at 1.495, EP5 certified negative from 1.493945 by W1, the twin not built);
     - DH at 1.75 was class V_192 only here, and is full class in §13.
   - **It does not show that the Euler product is the cause.** DH and EP5 also differ from ζ in Γ-data and conductor, and the
     certificate does not isolate one axiom. What it shows is that the whole package (Λ, Γ_R, pole) at window L lies on the
     positive side.
4. **Relation to WW-1 / KWin2's ladder.**
   - KWin2's decision recorded that "positivity rungs below L of about 1.86 cannot separate ζ from Davenport–Heilbronn"
     (RECORD gates/kwin2_one_prime_decision.md:26–27). That figure predates W1, which certified DH indefinite at 1.75, with
     gate 3's onset at 1.710–1.715 COMPUTED (ww1/W1/crossings.md:36).
   - So the DH-discriminating rung is L ∈ [1.71, 1.75], and full-class zero-free rungs below 1.71 cannot separate ζ from DH, as
     W4/AC7 say. **This memo's full-class rungs (≤ 1.495) are not DH-discriminating.** They do discriminate ζ from TW
     (0.358), EPQ2 (0.414), Gdiv (0.553), H (1.129) and **EP5 (1.494): the first full-class zero-free separation from a fake WITHOUT Euler product** ("first" relative to the
     team's records and X1's literature list).
   - The DH rung was first reached here only at the class level (V_192, 1.75). **§13 now reaches it at full class:** ζ is certified
     positive at 1.75, and DH is refused by the identical pipeline.
   - The rung ladder's structure (W3.2: margin doubly exponential; WW-1: no induction) is reproduced: log₁₀c(L) has slope
     62 → 193 per unit L on [0.8, 1.495].
   - **What changed is the reach.** X1's zero-side ladder could not go past its kernel or FLINT height without zeros. The
     zero-free ladder has no height at all. Its limit is the cost wall of §5.3 (T_op(L′) and the split distance), not a
     verification height.
5. **What it would mean at 1.75 (full class) if run.** It would be a certified zero-free statement: ζ is positive on every test
   function in C_c^∞(−1.75, 1.75), while DH, which has a Γ_R(s + 1) functional equation and a periodic Dirichlet series, is negative
   there. That is the first discriminating rung KWin2 asked for. It would still be a finite fragment and not RH. Its cost is the
   subject of §5.3.


---

## 8. Soundness checklist (WAVE4 §2), item by item

| item | how it is met here |
|---|---|
| **R-round** | Every λ string is rounded up by two nextafter steps, asserted above the Arb sup, and regenerated and re-checked for all 11 L′ used (out/schur_roundup_Y1.json 942af38c; `used_exceeds_sup` true for all). η, ω_max, ‖C_AD‖ and the DD norm are taken as `.upper()`; β, λ_A, λ_D and the final c as `.lower()`. Every quoted lower bound is rounded down at the 5th digit and every upper bound (Rayleigh quotients) up. The certificate strings in result.json are Arb balls. |
| **R-box** | Quadrature remainders use M on a rectangle containing the whole Bernstein ellipse, not the panel midpoint. \|Ω\| on that rectangle comes from boundary Arb balls, by maximum modulus, after asserting that no digamma pole is inside. \|χ\| ≤ (2/I_k)(k/(k−1))cosh(a\|Im z\|)^k holds for every Re z. The node values carry their own Arb radii, plus the Lipschitz radius c_k·rad for the tails. |
| **R-cover** | The panels tile [0, X] with shared endpoint balls computed at HIPREC; the formula switch at L·T₁ is a panel endpoint. Band windows (§5.2(d), not a certificate) carried an explicit outside-window bound. The class Gram's product integration is exact for polynomials of degree ≤ 2N − 2, and the moments carry an ellipse remainder. |
| **R-vac** | No Telperion `prove` was used, and no Lean was built. The Lean statements in §11 are written to avoid binders over failing ranges and junk values; the explicit-formula step is an explicit hypothesis, not an axiom. |
| **R-prec** | In §11 every integral that is followed by an operator is parenthesised, e.g. `(∫ x in Set.Icc a b, ‖u x - v x‖ ^ 2) < ε`. Integrals whose integrand is the whole product (`∫ x in I, ‖u x‖ ^ 2 * σ x`) are intended that way. |
| **R-asrun** | As-run code is archived next to the outputs: out/asrun_Z (y1_fz 376259e0, y1_lib 5c9279db), asrun_Z4, asrun_Z5, asrun_Z6, asrun_Z7, asrun_Z8 (y1_fz2 versions as in §3.1), out/class/y1_class_asrun*.py. VOID or superseded outputs are marked in place: Z6s_L1.4b_FAILED_tailbits260/VOID.txt, Z6s_L1.4c_FAILED_bessel_prec/VOID.txt, class/DH_L1.75_N192.SUPERSEDED.txt. Z4s's version is inferred: its node count matches Gauss-rule rounding, i.e. b2c3d0ce. |
| **R-label** | CERTIFIED means an Arb ball with every remainder bounded. The band exploration, the designs, the cost model and the law fits are COMPUTED. Float eigenvalues of refused heads are COMPUTED. The inverse-iteration λ estimates only choose the shift c; the certificate is chol_floor. |
| **1.75 components (§13)** | **R-round:** λ strings (ζ 6.405054467283569, DH 6.18419577128656) are rounded up and asserted above their Arb sups. β, λ_A and the floors are taken as `.lower()`; η, ‖C_AD‖, DD and ω_max as `.upper()`. DD and ε_C now use per-component ratio-test remainders t_{N+400}/(1 − r) (N-1; REVIEW_Y1_L175 T1/T2), and prep asserts A ≥ λ (D1). **R-box:** the KB bound \|χ(z)\| ≤ e^{ε\|Im z\|/2} holds for all Re z. Ω_DH has its own rectangle bound with a pole assertion (Re w = ¾ − y/2 or Im w > 0). Bessel tables use exact midpoints plus the radius rad(x) (\|j_n′\| ≤ 1); the KB ₀F₁ precision boost is capped and only widens balls. **R-cover:** the residual jobs' block rows are asserted to tile [0, nb). **R-asrun:** out/L175_full/asrun/ holds y1_fz3 v2 ac842018 (both preps), v3 540f318e (products, assembly, final; scripts/y1_fz3.py is now the bb-fixed c738692e, §13.5), y1_bchol 455375c0, y1_kb 808628e6, y1_bessel c0be512b, y1_refuse, y1_schur_dh, y1_dh_wall and y1_design_kb2. VOID: Z_void_slack230/VOID.txt. |
| own-code trust | **Not independently checked:** the whole y1 pipeline; X1's iterated-Schur bound at the 8 new L′ (0.9, 0.955, 1.3625, 1.4, 1.5, 1.55, 1.6, 1.645; bb checked 1.2, 1.3, 1.35, 1.45 only, RECORD REVIEW_X1_S1517 §1); y1_class. They are cross-checked against independent code (x1_geom, W1's witnesses), not re-run by another reviewer. |


---

## 8b. Combinations (WAVE4 §1.3): ledger assets against this memo's blockers

Each pairing is named; none is pursued here.
- **B2 (Bessel precision wall) × X3 A1 (Bessel-free Rouché, c75f2257).** A Bessel-free route to the Legendre transforms, or a
  Miller recurrence with X3-style rigorous bounds, would remove B2.
- **B3 (band certificates are not PSD) × Y4 (location-free eigenvector).** Lemma B is a small instance of Y4's dichotomy: an object
  that is local in frequency loses positivity, and positivity needs the global form. It is offered to Y4 as a PROVED, concrete
  no-go for frequency-localised certificates.
- **B3 × Y2 / P2 (M3-iso on modulated boxes).** P2's box slice is exactly a "band" in the sense of Lemma B. Box-local positivity can
  therefore only ever be a statement about the slice, never about the full form, which is consistent with P2's isolation clause.
- **A1/A2 (zero-free engine) × X2 (twist brackets) / Y3 (C2 for all conductors).** For a real primitive χ the chain runs verbatim
  with Γ_R(s + a), weights Λ(n)χ(n), and the same Schur bound (|χ| ≤ 1 gives λ_max(P^χ) ≤ λ_max(P)). That would give zero-free
  window positivity for L(s, χ) at small conductor. It is not attempted, and it is not Y3's Λ_χ.
- **A5 (zero-free class Gram) × W1/WW-1 calibration set.** It runs every Γ_R/Γ_C fake on any V_N in minutes. EPQ2 and TW are not run
  (TW has no Γ-FE; EPQ2 needs W1's semigroup data, which prime_list_arb already supports).
- **A8 (Lemma B), the C4 floor and the chol_floor lemma × LEAN (116 proved).** These are elementary and suitable for the lead's
  leanlock build (§11).
- **Telperion (WAVE4 §5)** was not used: no verb fits. The verified Cholesky is in-process, because Telperion `psd` cannot take
  matrices of this size through argv (X1/memo.md:580).

---

## 9. Obstruction | workaround | outcome | next

| obstruction | workaround | outcome | next |
|---|---|---|---|
| X1's certificates consume RH to 11 000 (banking) | read the low band on the PRIME side (§2 chain) | **WORKS**: zero-free full class at 0.5 … 1.495; 1.15 matches and slightly beats X1's banking constant | bb review of §2 and y1_fz2 |
| zero-free head expected 10–30 CPU-h (X1:487) | X1's operator bound + smooth split, so T♯ ≈ T_op is the same as for the zero side | **WORKS**: 105–237 CPU-s at 1.15, 656 CPU-s at 1.4 | — |
| ψ tiny on all of [0, T_op] forces T − T_op ≥ D | exact ψ² in the head from T₁ = T* (star mode) | **WORKS** (−30% N at 1.15) | — |
| nodes ~15/unit with narrow ellipses | wide ellipses h = b = 8 | **WORKS** (−59% nodes) | — |
| Bessel upward recurrence loses ~580 digits for x < n < ex/2 at x ≈ 1557 (1.4c VOID) | adaptive HIPREC 3072/4096; then per-node precision from the predicted wrapping growth at exact midpoints, plus a Lipschitz radius (§13) | **WORKS** to x = 8367 (radius 4.6e−200), validated against Arb's bessel_j | Miller only if X ≳ 16 000 |
| kernel tail far-bound 2⁻²⁶⁰ above the 1.4 margin (1.4b VOID) | tail bits follow the working precision | **WORKS** | — |
| ‖C_AD‖ ≈ e^{−slack} ate 8% of the 1.3 margin | slack 230 | **WORKS** (‖C_AD‖ = 2.4e−103 at 1.4) | — |
| operator wall T_op(L′) = Ω⁻¹(λ_max) | better Schur weights | **FAILS-as-needed**: ≤ 1% available; λ_max is twist-invariant (unitary modulation, PROVED) | none |
| split wall D(δ) ≈ 2e ln(1/δ)/ε dominates at 1.75 (8668) | Kaiser–Bessel kernel, D ÷ e | **WORKS** (§13): N_cut 22 162 → 11 810 at 1.75 | — |
| head must reach T♯ ≈ 9200 at 1.75 | frequency band split, local band certificates from 1.3T* | numerically promising (54/54 bands positive, COMPUTED); **FAILS as a certificate**, Lemma B (compact-symbol forms are PSD iff the symbol ≥ 0 a.e.) | coupled multi-band LDLᵀ (block-tridiagonal over overlapping bands), or an explicit PW_L concentration inequality |
| Legendre needs eLT♯/2 modes | prolate basis (2LT♯/π) | analysed: products −31%, Cholesky ÷10; not attempted | only with (e) |
| full-class 1.75 cost (≈ 200 CPU-h as built) | (b) + (e) Kaiser–Bessel + adaptive exact-midpoint Bessel tables + blocked split Cholesky (§13) | **WORKS** (user-approved): CERTIFIED Q ≥ 1.8266e−167 at 1.75, ≈ 7.5 CPU-h; DH refused | bb review of §13 |
| DH separation without full class | zero-free class Gram on V_192 at 1.75 | **WORKS**: ζ ≥ 7.9431e−101, DH ≤ −2.2132e−23 / −7.1717e−21 | extend N (V_256) or L |
| EP5 twin needs Δ for Γ_C | Δ_EP5 = (1/2π)∫_{\|t\|<T♯}\|ĝ\|²(Ω_EP5 − Ω) + prime differences (Ω_EP5 − Ω ≥ 0 beyond T♯, so it may be dropped) | not built | build in y1_controls |


---

## 10. NEW ASSETS and NEW BLOCKERS (for the ledger; one line each)

**NEW ASSETS**
- A1. The zero-free full-class chain: X1's band inequality with the low band read on the prime side, Q ≥ POLE + (β − η)‖g‖² + C(g),
  no zeros. Y1/memo.md §2 (:107–:136); code Y1/scripts/y1_fz2.py:129.
- A2. Zero-free full-class certificates (Arb): 0.5, 0.555, 0.8, 1.0, 17/16, 1.15, 1.2, 1.3, **1.4 (5.8947e−78)** and **1.495
  (2.9648e−96)**. Y1/memo.md §4 table; out/Z6s_L1.4d/result.json 39039132, out/Z7s_L1.495/certificate.json 7694b4a0.
- A3. ζ-positive / EP5-negative, full class and zero-free, at L = 1.495 > 1.493945. The first zero-free full-class separation from
  a fake without Euler product (relative to the team's records). Y1/memo.md §6.1; out/Z7s_L1.495/certificate.json.
- A4. ζ-positive / DH-negative, zero-free, on V_192 at L = 1.75: ζ ∈ [7.9431e−101, 8.0235e−101], DH ≤ −2.2132e−23 / −7.1717e−21.
  Y1/memo.md §6.2; out/class/DH_L1.75_N192_v2.json 1ab67a51; code y1_class.py:117.
- A5. A zero-free class-Gram engine on V_N for ζ, DH, EP5, H and Gdiv: product integration of W1's archimedean kernel, exact for
  polynomials, with two-sided certified class minima. It reproduces W1's witnesses to 12 digits. Y1/scripts/y1_class.py:101, :155.
- A6. A rigorous Bernstein-ellipse quadrature for Weil-symbol integrands: a digamma rectangle bound by maximum modulus, χ, ψ and
  comb bounds. Y1/scripts/y1_lib.py:125, y1_fz2.py:61–:93.
- A7. A verified Cholesky at m ≈ 1850 and 448 bits in about 4 min (blocked midpoint factor + Arb residual Frobenius). Ready for any
  head. Y1/scripts/y1_lib.py:273, y1_chol.py.
- A8. Lemma B, PROVED: a compactly supported symbol gives a PSD form on PW_L iff it is ≥ 0 a.e. It is the obstruction to every
  "local band certificate". Y1/memo.md §5.2(d) (:321).
- A9. Twist invariance of λ_max(P_L) under modulation, PROVED in one line. No frequency-local improvement of the operator wall
  exists. Y1/memo.md §5.1 (:285).
- A10. Cost laws (measured): CPU ≈ 5.0·(N/232)^2.24 s; the margin slope rises 62 → 193 per unit L on [0.8, 1.495]; the Bessel
  precision wall at large X. Y1/memo.md §4, §5.3.

- A11. **The zero-free full-class DH rung, CERTIFIED at L = 1.75: Q ≥ 1.8266e−167‖g‖².** The identical pipeline certifies DH's head
  INDEFINITE. Y1/memo.md §13; out/L175_full/Z/certificate.json f3c527bf; DH/refuse_par{0,1}.json acf04cfa, 10148ec7 (md5s corrected per bb REVIEW_Y1_L175 P1).
- A12. The Kaiser–Bessel split kernel (exact normalisation by Plancherel, finite-integral tails, |χ(z)| ≤ e^{ε|Im z|/2}).
  Y1/scripts/y1_kb.py:16.
- A13. Rigorous adaptive-precision exact-midpoint spherical Bessel tables (Lipschitz radius, wrapping-growth precision), validated
  against Arb's bessel_j to x = 8300. Y1/scripts/y1_bessel.py:65.
- A14. Blocked split verified Cholesky at m ≈ 5900 and 672 bits: factor about 10 min plus 2 × 5 min of residual per parity.
  Y1/scripts/y1_bchol.py.
- A15. The DH |b| Schur bound (λ_max(P^{|b|}_{1.81}) ≤ 6.18419577128656) and the certified lower bound 4.02625 for the signed DH
  operator. Y1/scripts/y1_schur_dh.py, y1_dh_wall.py.

**NEW BLOCKERS**
- B1. **RESOLVED (§13).** Full class at L = 1.75 cost ≈ 200 CPU-h as built. The Kaiser–Bessel route certified it in ≈ 7.5 CPU-h. Y1/memo.md §5.3 (:352), §13.
- B2. **RESOLVED at this X (§13).** The upward Bessel recurrence fails at X ≈ 16 000 even at 12 288 bits. At X ≤ 8367 it runs with
  per-node predicted precision. Miller is still needed beyond X ≈ 16 000. out/probe175.json 693a1d07.
- B3. Band-local certificates cannot be PSD (Lemma B). A coupled multi-band certificate is needed to use the positive local margins
  above 1.3T*. Y1/memo.md §5.2(d); out/B3_L1.15_test/bands.json.
- B4. Full-class twins for Γ_C / Γ_R(s+1) fakes (EP5, DH) need Δ_F with an archimedean multiplier (Ω_F − Ω), which is not built.
  Y1/scripts/y1_controls.py:41.
- B5. Own-code trust: the X1 iterated-Schur bound at 8 new L′ and the whole y1 pipeline are not independently re-run.
  Y1/memo.md §8.


---

## 11. Lean statement layer (statements only; nothing built; no lean or lake run)

```lean
import Mathlib

namespace DQ1.Y1

open MeasureTheory

/-- Lemma B (§5.2(d)): a compactly supported symbol gives a PSD form on functions whose transforms are dense in L²(I)
    only if the symbol is a.e. nonnegative on I.  Abstract form: if a family `F` of functions is dense in `L²(I)` (here: the
    restrictions of Paley–Wiener transforms), and `∫ x in I, ‖u x‖^2 * σ x ≥ 0` for all `u ∈ F`, then `0 ≤ σ` a.e. on `I`.
    (Stated for bounded measurable σ on a compact interval; density is the hypothesis `hdense`.) -/
theorem psd_compact_symbol_imp_nonneg (a b : ℝ) (hab : a < b) (σ : ℝ → ℝ)
    (hσ : Measurable σ) (hσb : ∃ C, ∀ x, |σ x| ≤ C)
    (F : Set (ℝ → ℂ))
    (hdense : ∀ v : ℝ → ℂ, MemLp v 2 (volume.restrict (Set.Icc a b)) → ∀ ε > 0, ∃ u ∈ F,
        (∫ x in Set.Icc a b, ‖u x - v x‖ ^ 2) < ε)
    (hF : ∀ u ∈ F, MemLp u 2 (volume.restrict (Set.Icc a b)))
    (hpos : ∀ u ∈ F, 0 ≤ ∫ x in Set.Icc a b, ‖u x‖ ^ 2 * σ x) :
    ∀ᵐ x ∂(volume.restrict (Set.Icc a b)), 0 ≤ σ x := by sorry

/-- (C4) the pointwise floor beyond T♯, as a scalar inequality:  if 0 ≤ φ ≤ 2τ, φ + ψ2 = 1, comb ≤ A, λ ≤ A and
    Ω ≥ Ωs, then Ω − φ·comb − ψ2·λ ≥ Ωs − λ − 2τ(A − λ). -/
theorem floor_beyond_Tsharp (Ω Ωs φ ψ2 comb A lam τ : ℝ) (hφ0 : 0 ≤ φ) (hφ : φ ≤ 2 * τ) (hsum : φ + ψ2 = 1)
    (hc : comb ≤ A) (hlA : lam ≤ A) (hΩ : Ωs ≤ Ω) :
    Ωs - lam - 2 * τ * (A - lam) ≤ Ω - φ * comb - ψ2 * lam := by sorry

/-- (C5) the eta step: if 0 ≤ ψ ≤ p and |comb| ≤ A, then ψ²(comb − λ) ≥ −p²(λ + A) for λ ≥ 0. -/
theorem eta_step (ψ p comb A lam : ℝ) (hψ0 : 0 ≤ ψ) (hψ : ψ ≤ p) (hcomb : |comb| ≤ A) (hlam : 0 ≤ lam) :
    -(p ^ 2 * (lam + A)) ≤ ψ ^ 2 * (comb - lam) := by sorry

/-- (C9) verified Cholesky: for any real A and ANY real matrix Lm, λ_min(A) ≥ c − ‖A − cI − Lm Lmᵀ‖_F.
    Stated as a quadratic-form inequality with explicit Frobenius bound r. -/
theorem chol_floor {n : ℕ} (A Lm : Matrix (Fin n) (Fin n) ℝ) (c r : ℝ)
    (hr : ∀ x : Fin n → ℝ, |x ⬝ᵥ ((A - c • (1 : Matrix (Fin n) (Fin n) ℝ) - Lm * Lmᵀ) *ᵥ x)| ≤ r * (x ⬝ᵥ x)) :
    ∀ x : Fin n → ℝ, (c - r) * (x ⬝ᵥ x) ≤ x ⬝ᵥ (A *ᵥ x) := by sorry

/-- Twist invariance (§5.1): modulation conjugates compressed shifts — the one-line identity behind "λ_max is twist-invariant".
    (τ_s f)(x) = f (x − s);  (M_θ f)(x) = e^{iθx} f x.   τ_s (M_θ f) = e^{−iθs} • M_θ (τ_s f). -/
theorem shift_modulation (θ s : ℝ) (f : ℝ → ℂ) :
    (fun x => Complex.exp (Complex.I * θ * (x - s)) * f (x - s)) =
      fun x => Complex.exp (-(Complex.I * θ * s)) * (Complex.exp (Complex.I * θ * x) * f (x - s)) := by sorry

/-- The certificate statement at L = 1.4, shape only (the explicit formula for C_c^∞ tests is not in Mathlib; it enters as the
    hypothesis `hEF`, which names the prime-side Weil form exactly; `hcert` is the content of the Arb run Z6s_L1.4d 39039132). -/
theorem zero_free_window_L14 (Q : (ℝ → ℂ) → ℝ) (normSq : (ℝ → ℂ) → ℝ)
    (R : (ℝ → ℂ) → ℝ)
    (hEF : ∀ g, (∀ x, g x ≠ 0 → |x| < 14 / 10) → R g ≤ Q g)
    (hcert : ∀ g, R g ≥ (58947 / 10000) * (10 : ℝ) ^ (-(78 : ℤ)) * normSq g) :
    ∀ g, (∀ x, g x ≠ 0 → |x| < 14 / 10) → (58947 / 10000) * (10 : ℝ) ^ (-(78 : ℤ)) * normSq g ≤ Q g := by sorry

end DQ1.Y1
```

Notes for the lead (R-vac):
- `zero_free_window_L14` is a pure implication between hypotheses: it holds for trivial Q, R. Its content is entirely in what
  `hEF` and `hcert` assert. It is a statement layer, not a formalisation.
- `psd_compact_symbol_imp_nonneg` is the one statement here with real content: the ⇒ direction of Lemma B, which is the
  direction the obstruction uses. The ⇐ direction is trivial. Renamed from `…_iff_…` (bb REVIEW_Y1 5dcc2b16, Lean nit).
- `chol_floor` requires r to bound the residual's quadratic form, which the Frobenius norm does.
- `shift_modulation` is a ring identity: exp(iθ(x − s)) = exp(−iθs)·exp(iθx).


---

## 12. Files, hashes, as-run code, cost

**Cost of this agent's work (measured, CPU-s; all jobs ≤ 4 workers, BLAS pinned, DONE files, foreground or notified waits).**

| item | CPU-s |
|---|---|
| designs, scans, explorations (float) | ≈ 600 |
| L ≤ 1.15 runs (smoke, C1, Z0, Z0s, Z1, Z1s, Z2, Z3s, Z3, Z0v2) | ≈ 640 |
| 1.2 (Z4w, Z4s) | 449 |
| 1.3 (Z5s) | 383 |
| 1.4: VOID 1.4b (≈ 900, killed, no result file), VOID 1.4c (1189), certificate 1.4d (656) | ≈ 2750 |
| 1.495 (products 1858 + Cholesky 2 × 231) | 2320 |
| controls (C1G, C2H) + witnesses (2 × 92) + Gdiv evaluator check (44) | ≈ 350 |
| class Grams (4 at N = 64, DH v1 and v2 at N = 192) | ≈ 490 |
| band test, Schur record, probe | ≈ 120 |
| **total** | **≈ 8100 CPU-s ≈ 2.25 CPU-h** (under the 4 CPU-h cap; the result.json files alone sum to 5281 CPU-s) |

**Run directories** (Y1/out/; each with params.json, log.txt, result.json, DONE):
- smoke_L0.5, C1_L0.555, Z0_L0.8, Z0s_L0.8, Z0v2_L0.8, Z1_L1.0, Z1s_L1.0, Z2_L17_16, Z3s_L1.15, Z3_L1.15, Z4s_L1.2, Z4w_L1.2,
  Z5s_L1.3, Z6s_L1.4d;
- Z7s_L1.495 (+ head_par{0,1}.pkl, chol{0,1}.json [as-run, truncated at the fmpz field], chol{0,1}_recovered.json [λ_A recovered
  from the truncated text; **REPRODUCED by bb's independent rerun**, identical λ_A balls, REVIEW_Y1 5dcc2b16 :116–122 (N-2)],
  certificate.json 7694b4a0);
- controls C1G_L0.555, C2H_L1.15 (+ witness.json a7fe4466 for C2H and 22f1566c for C1G);
- class/ (5 json + logs; DH v1 SUPERSEDED);
- VOID: Z6s_L1.4b_FAILED_tailbits260, Z6s_L1.4c_FAILED_bessel_prec;
- B3_L1.15_test (band attempt);
- design_scan.txt 4efe56a9, schur_roundup_Y1.json 942af38c, probe175.json 693a1d07.

**As-run code:** asrun_Z (y1_fz 376259e0, y1_lib 5c9279db, y1_controls 735b8aa6, y1_validate_head b5ea4443, y1_design 72ae0715);
asrun_Z4 (y1_fz2 f9499844); asrun_Z5 (b2c3d0ce; 3a948608); asrun_Z6 (3a948608, y1_chol acdaa223, y1_assemble 7a172391); asrun_Z7
(68bf1aec); asrun_Z8 (94276e2c, y1_witness, y1_geom; the fixed y1_chol abe0f3f7 and y1_assemble 8863fc1b used for the 1.495
assembly); class/y1_class_asrun.py 0a9136d9, y1_class_asrun_v2.py 1e4d5130.


## 13. The full-class DH rung at L = 1.75 (user-approved 2026-11-01; cap 16 CPU-h)

**Brief** (lead, relaying the user's approval): build the Kaiser–Bessel kernel, rigorous Bessel tables for large X and the
prolate columns; validate each piece against the current pipeline at smaller L; pilot and measure; then run the full class at
1.75 for ζ (positive) and DH (negative) with identical parameters. Limits: ≤ 6 workers, BLAS = 1, jobs ≤ 30 min, DONE files,
foreground waits, no pgrep. All work is in Y1/out/L175_full/ and Y1/scripts/; bb's Z7s_L1.495 was not touched.

### 13.1 What was built, and two deviations from the brief

| piece | file | status |
|---|---|---|
| Kaiser–Bessel split kernel | y1_kb.py | **BUILT, validated** |
| rigorous Bessel tables for large X | y1_bessel.py | **BUILT, validated**: adaptive-precision upward recurrence at exact node midpoints. Miller was NOT built (deviation 1) |
| prolate columns | — | **NOT built** (deviation 2) |
| large-L pipeline | y1_fz3.py | stages prep / prod (split, upper-triangular) / assemble / final; object switch ζ or DH |
| blocked verified Cholesky | y1_bchol.py | est / factor / resid / floor, split into ≤ 30-min jobs |
| DH operator bound | y1_schur_dh.py | X1's iterated Schur test with \|b(n)\| injected |
| refusal certifier | y1_refuse.py | certified negative Rayleigh quotient of a principal sub-block |

**The Kaiser–Bessel kernel** (PROVED; Arb-checked).
- Set σ′ = ε/4, w(ω) = I₀(b√(1 − (ω/σ′)²)) on [−σ′, σ′], and f(t) = ∫w e^{iωt}dω = 2σ′ S(b² − σ′²t²), where
  S(y) = sinh√y/√y = ₀F₁(; 3/2; y/4), which is entire.
- K₁ = f²/N_f, with N_f = 2πσ′∫_{−1}^{1}₀F₁(; 1; b²(1 − u²)/4)² du (Plancherel). Then K₁ ≥ 0, ∫K₁ = 1, and K̂₁ is supported in
  [−ε/2, ε/2], so every step of the §2 chain is unchanged (type ε/2, χ ∈ [0, 1], ψ̌ = δ − χ̌ with compact support).
- tail(x) = ½ − G(x)/N_f with G(x) = ∫_0^x f². These are finite integrals; no far-tail bound is needed. Lipschitz constant K₁(0).
- |χ(z)| ≤ e^{(ε/2)|Im z|}, by Plancherel–Pólya: ∫|f(u + iv)|²du = 2π∫w²e^{−2ωv} ≤ e^{2σ′|v|}N_f.
- Kaiser's transform was checked against direct Arb quadrature at t = 0, 100, 700 and 2300 (the balls overlap).
- Arb's ₀F₁ loses about 1.45σ′|z| bits at large negative argument, so the evaluation adds them, capped at 4096.
- Effect: the split distance D(δ) ≈ b/σ′ ≈ ln(1/δ)/(2σ′), against sinc^k's 2e·ln(1/δ)/ε. At L = 1.75 the design head is
  N_cut ≈ 11 600, against 22 162 for sinc^k (design_kb2_m175.json).

**Bessel tables (deviation 1: Miller not needed).**
- j_0..j_N are evaluated at the EXACT dyadic midpoint of each node by X1's ball upward recurrence. The working precision P(x) is
  set from the predicted ball-wrapping growth Σ log₂ρ_n, where ρ_n is the larger root of z² − a_nz − 1 and a_n = (2n+1)/x. The
  analytic switch now sits at 2^{−(prec+64)}, not X1's fixed 2⁻⁴⁰⁰.
- rad(x) is added afterwards: |j_n′(t)| ≤ 1 on ℝ, since j_n′ = (n j_{n−1} − (n+1)j_{n+1})/(2n+1) and |j_k| ≤ 1. So the node's
  radius is never amplified.
- If the final radius exceeds 2^{−(prec+32)}, the node is recomputed with 4096 more bits. That is rigorous either way.
- Validation: at x = 3.75, 600.25, 4100.5 and 8300.125 (N = 11 700), the tables agree with Arb's independent bessel_j, evaluated
  at P + 2000 bits, at orders n = 0, x/2, x and 1.2x. All balls overlap, with differences ≤ 7e−215.
- Cost: 0.01–0.09 s per node at x ≤ 8300 (P ≤ 11 671 bits).
- Why Miller became unnecessary: the probe of §5.3 failed at x = 16 136, where the wrapping growth needs about 20 000 bits. The KB
  kernel brings the largest node down to x = L·T♯ = 8367, where the predicted precision (≈ 11 800 bits) is affordable, and P is
  now set per node from the prediction instead of from a fixed ladder.

**Prolate columns (deviation 2: not built).**
- With the KB kernel and the blocked Cholesky, the Legendre head fits the budget (measured below).
- A rigorous prolate head needs a certificate that the complement of the prolate span has band energy ≤ (margin)², about 1e−340.
  That certificate is itself an m_L × m_L high-precision eigen-bound, as costly as the head it would save.

### 13.2 Validation of the new pipeline at smaller L (both directions where both work)

Each new piece was validated against the existing pipeline, or against independent code, where both work. The codes:
- y1_fz3 runs both validation windows; y1_fz2 and y1_bchol are the pre-existing and new pipelines respectively.
- V115 ran with an earlier y1_fz3 than the archived asrun/y1_fz3.py (88e1ccf5). Only the split-job stages were added later, and the
  mathematics is identical. That version is not separately archived.
- V115r re-ran prep with v2 (ac842018). Nodes and weights are bit-identical to V115.

| check | what was compared | result |
|---|---|---|
| Kaiser's transform | closed form against direct Arb quadrature, b = 60, t = 0…2300 | the balls overlap |
| KB tails | Arb tails against the planning formula at 3950 | 2.3165e−84 against 2.2957e−84 |
| Bessel tables | y1_bessel against Arb's bessel_j at P + 2000 bits; x up to 8300, n up to 1.2x | all overlap; differences ≤ 7e−215 |
| full pipeline, L = 1.15 (V115; KB, ε 0.5, b 32, N 830, 2784 nodes) | certificate against sinc^k Z3s / Z3 | **Q ≥ 8.6750e−44** (sinc: 1.1792e−43 / 1.4208e−43; X1 bracket upper end 4.8118e−43). The KB run uses β = 0.10 against 0.26 and loses a little; it uses 2784 nodes against 10 331 |
| head against an independent evaluator, L = 1.15 | stored KB head block against x1_geom on (1 − u²)⁴, u(1 − u²)⁴ | agreement within x1_geom's ±1e−13 (V115/validate_head.json d5b30e2b) |
| blocked Cholesky (y1_bchol) against y1_lib.chol_floor | the same 415 × 415 head at the same shift | **identical** floor 8.67502350694794e−44 |
| split Cholesky (factor + 2 residual jobs + floor) against cert | the same head | **identical** floor |
| sub-block shift estimate (256 of 415 modes) | against the full-matrix estimate | equal to 12 digits |
| full pipeline, L = 1.495 (V1495; KB ε 0.25, b 68, N 3112, 9456 nodes) | certificate against sinc^k Z7s (bb-reproduced) | **Q ≥ 2.4599e−96** against 2.9648e−96. Consistent; 535 CPU-s against 2319 (4.3× cheaper). The gap is design, not error (bb, §13.5) |

### 13.3 The L = 1.75 runs

**Parameters for ζ** (out/L175_full/Z/params.json; design: design_kb2_m175.json, with a conservative margin target of 1e−175):

| parameter | value |
|---|---|
| L | 1.75 |
| ε | 0.12, so L′ = 1.81 |
| kernel | Kaiser–Bessel, b = 110 |
| λ | 6.405054467283569 (≥ Arb sup [6.405054467283567230916148 ± 3.9e−25]; schur_L1.81.json 0beacbff) |
| T₁ | 208.07 = T* (star mode) |
| T | 4172 |
| T♯ | 4781 |
| N_cut | 11 810 (slack 438 over eX/2) |
| precision | 672 bits (Gauss nodes 800 bits; Bessel tables adaptive, up to 11 790 bits) |
| panels | 81 panels, h = b = 64, giving 31 184 nodes |
| quadrature error | 1.21e−206 per unit entry |

**One void parameter set (marked in place).** The first prep, Z_void_slack230/, used N_cut = 11 604 (slack 232). That gives
‖C_AD‖ = 1.27e−99, far above the margin, so it was superseded before any product was run. The slack needed is ≈ ln(1/margin) +
ln(poly), not the 230 that sufficed up to 1.495.

**Certified constants (prep.json 1b9c99af):**

| constant | value |
|---|---|
| ψ_top | ≤ 1.0971e−94 |
| η | ≤ 3.0947e−187 |
| β | ≥ 0.052721 |
| ω_max | ≤ 32.399 |
| ‖C_AD‖ | ≤ 1.0844e−191 (corrected remainder: 1.08435511000e−191, equal to 12 digits; §13.5) |
| λ_D | ≥ 0.052721 |
| DD | ≤ 2.1639e−392 (per-component ratio-test remainders; N-1, T2) |
| Bessel radius (incl. node Lipschitz) | ≤ 4.57e−200 |
| head entry radius | ≤ 8.18e−192 |

**Head and certificate.**
- Per parity, m = 5905, split into 12 blocks of 512.
- Shift estimate from the leading 2048-order sub-block (COMPUTED, inverse iteration): λ̂ = 2.0296e−167 (even) and 1.3927e−162 (odd).
- Verified Cholesky of A − cI with c = 0.9λ̂: no pivot failure. The Arb residual Frobenius norm is 2.529e−189 in both parities,
  split into two residual jobs per parity that tile the 12 block rows (asserted).

**Theorem (CERTIFIED; ZERO-FREE; CONFIRMED by bb, REVIEW_Y1_L175 965a9b4c).** For every complex g ∈ C_c^∞(−1.75, 1.75),

  **Q(g) ≥ 1.8266·10⁻¹⁶⁷ ‖g‖²**  (even sector ≥ 1.82668338106374e−167, odd sector ≥ 1.25344308242508e−162;
  certificate.json f3c527bf).

- The inputs are only Λ(n) for n ≤ e^{3.62}, the digamma function, and the Arb Schur bound on λ_max(P_{1.81}). There is no zero
  input.
- The head block agrees with x1_geom on the two test functions within ±1e−13 (Z/validate_head.json c40fc41c).
- The margin fits the measured law: log₁₀c = −166.74. The mean slope on [1.495, 1.75] is 279 per unit L, continuing
  62 → 81 → 96 → 111 → 130 → 159 → 193.
- λ*(1.75) ≥ 1.8266e−167 is certified. The reduced head's own λ_min ≈ 2.03e−167 is a COMPUTED estimate from the sub-block, and
  bounds R̃, not Q. No certified upper bound on λ*(1.75) was computed.

**The DH twin (identical design parameters; DH's own data).** Run DH/, with params DH/params.json.
- Shared with ζ: L = 1.75, ε = 0.12, KB b = 110, T₁ = 208.07, T = 4172, T♯ = 4781, N_cut = 11 810, the panel rules.
- DH's own data:
  - Ω_DH(t) = Re ψ(¾ + it/2) + log(5/π) (Γ_R(s + 1), q = 5);
  - comb_DH with W1's signed Arb coefficients b(n), 27 nonzero for n ≤ 37;
  - no pole;
  - λ^DH = 6.18419577128656, the Arb Schur bound for P^{|b|}_{1.81} (y1_schur_dh.py; sup [6.184195771286557960 ± 2.8e−25];
    schur_dh_L1.81.json bef8083e). It bounds the signed DH operator too, since |⟨P^DH g, g⟩| ≤ ⟨P^{|b|}|g|, |g|⟩.
- Precision 256 bits, quadrature target 1e−60 (16 672 nodes). Refusal only needs the head resolved far below DH's negativity.
- **DH passes the operator wall.**
  - The signed DH operator has λ_max ≈ 4.03 (certified Rayleigh lower bound 4.02625; dh_wall.json 8e6b2b18). That is below ζ's 6.41,
    because the signs of b(n) cancel. With |b| the bound is 6.18.
  - Ω_DH(T♯) = 8.24 > Ω_ζ(T♯) = 6.63, so β_DH = 1.858 > 0.
  - So DH is NOT refused at step (C4). The refusal must come from the head, and it does.
- **The DH head is CERTIFIED INDEFINITE** (y1_refuse.py on the leading principal sub-block, orders < 640):
  - even: certified Rayleigh quotient **−2.68968448085e−23**;
  - odd: **−7.78121225861e−21**;
  - exactly one negative approximate eigenvalue per parity (refuse_par0.json acf04cfa, refuse_par1.json 10148ec7).
  - A principal sub-block with a negative eigenvalue forces one in the full head (interlacing). So no certificate exists for DH at
    these parameters.
- These values lie just below the certified Q^DH class values on V_192 (−2.2132e−23, −7.1718e−21; §6.2), as they must, since
  R̃^DH ≤ Q^DH.
- The negative index matches the certified κ_DH(1.75) ≥ 2 (bb REVIEW_Y4 bd73844d, RECORD).
- DH's own negativity, Q^DH < 0 on the full class, is the certified W1/gate 3 witness (and §6.2), not this refusal.

**Measured cost of the 1.75 phase (CPU-s, from /usr/bin/time):**

| item | CPU-s |
|---|---|
| ζ products, 4 jobs (2 parts × 2 parities, 6 workers, ≈ 17 min wall each) | 20 275 |
| ζ prep (plus one void prep) | 347 + 347 |
| head assembly | 2 × 103 |
| sub-block estimates | 2 × 80 |
| factorizations | 2 × 615 |
| residuals, 4 jobs | 1151 |
| DH twin (prep 78, products 67, refusal 47) | 192 |
| validations V115 / V1495 | ≈ 30 / 535 |
| design, kernel and Bessel tests, killed slow design scans | ≈ 2500 |
| **phase total** | **≈ 27 000 CPU-s ≈ 7.5 CPU-h** (cap 16) |

Peak memory: main ≈ 13.6 GB and ≈ 9.8 GB per worker during products; ≈ 12.6 GB per factorization job. Disk: 14 GB in Z/ (head and
L pickles, product partials).

### 13.4 What it means

- **This is the DH-discriminating full-class rung KWin2 asked for, with no zero input.** At L = 1.75:
  - ζ is CERTIFIED positive on every test function in C_c^∞(−1.75, 1.75), with Q ≥ 1.8266e−167‖g‖²;
  - DH is CERTIFIED negative on the same window (W1/gate 3 witnesses, κ_DH ≥ 2);
  - the identical zero-free pipeline REFUSES DH, at the head (certified indefinite), not at its operator wall.
- **It separates ζ from a fake that has a functional equation, a periodic Dirichlet series and coefficients of the right size, but
  no Euler product.** It does so from the prime and archimedean sides alone. Together with §6, the zero-free full-class ladder now
  separates ζ from every certified fake crossing on record: TW 0.358, EPQ2 0.414, Gdiv 0.553, H 1.129, EP5 1.494, DH 1.75.
- **What it is not.**
  - It is not RH and not progress on RH. POS(1.75) is a finite fragment; KT-WW1 v2 (no inductive step) is untouched.
  - It does not isolate the Euler product as the cause. DH also differs in Γ-factor and conductor.
  - It uses no RH input, so it is not banking.
- **Status.** AI work, CONFIRMED by bb's AI review (REVIEW_Y1_L175 965a9b4c: prep and head assembly reproduced byte-identically,
  independent residual gives identical λ_A; §13.5). Not an operator read-back. Release is the user's decision. The cost was ≈ 7.5 CPU-h, against my §5.3
  estimate of 10–13 CPU-h for the Kaiser–Bessel route.
- **The next rung.** Each step is doubly exponential: N ∝ e^{λ_max(P_{L′})}, and digits ∝ −log λ* ≈ e^{2L}. A next rung at
  L ≈ 1.86 would cost roughly an order of magnitude more. That is a COMPUTED extrapolation from the §4/§13 cost laws, not a design.
  There is no inductive step.

### 13.5 bb's review (REVIEW_Y1_L175 965a9b4c, CONFIRMED) and the fixes applied

**Verdict: CONFIRMED** (REVIEW_Y1_L175.md :25). bb's checks:
- prep re-run from a copy, with Gauss rules recomputed fresh: byte-identical prep.pkl (92039cc2);
- head assembly from my partials: byte-identical head_par{0,1}.pkl;
- an independent residual, with bb's own code: identical λ_A in both parities;
- 56 + 156 sampled head entries overlap, touching every block pair;
- Bessel tables against Arb bessel_j: 80/80;
- independent KB tails: β = 0.0527218536994.

The four findings are applied in place. Pre-copies: out/memo_pre_bbL175fix_a38e27f0.md and
out/L175_full/asrun/y1_fz3_pre_bbfix_540f318e.py. None affects the certificate, and nothing was recomputed except the corrected
tail bounds.

- **T1 (R-tail; REVIEW :76).**
  - The bug: in prep's ε_C, the explicit sum stopped at N + 399, but the remainder started at t_{N+401}. So t_{N+400} was never
    counted.
  - Fixed: every remainder is now t_{N+400}/(1 − r), with r = t_{N+401}/t_{N+400}.
- **T2 (R-tail; REVIEW :78).**
  - The bug: both remainders applied one ratio test to the sum of the Ω part and the pole part. Each part's term ratio decreases,
    but the sum's need not.
  - Fixed: y1_fz3.tail_bounds now bounds each component's geometric tail separately: K1/K2 for ε_C, and d1/d2 for DD.
  - Re-evaluated with the fixed function on the as-run parameters (a few CPU-s):
    - ζ: ε_C ≤ 1.08435511000e−191 (as-run 1.0843551e−191), and DD ≤ 2.163891453e−392 (unchanged). This matches bb's
      independent recomputation (REVIEW :82).
    - DH: ε_C ≤ 1.24491008538e−191, and DD ≤ 2.484287913e−392. Both are equal to the as-run values at the printed digits.
  - The certificate's final step, min(λ_A, λ_D) − ε_C ≥ 1.8266e−167, is unchanged at every printed digit, since
    ε_C ≈ 1e−191 ≪ c.
- **D1 (R-dir; REVIEW :86).**
  - C4's bound φ·comb + ψ²λ ≤ λ + 2tail·(A − λ) needs A ≥ λ. It held (ζ: A = 19.3063 > 6.4051; DH: A_|b| = 20.910 > 6.184), but it
    was not asserted.
  - Fixed: prep now runs `assert A >= lam` before β is formed.
- **P1 (provenance; REVIEW :88).** Four md5s are corrected in §13.3 and A11:
  - schur_dh_L1.81.json is bef8083e;
  - dh_wall.json is 8e6b2b18;
  - DH/refuse_par0.json is acf04cfa;
  - DH/refuse_par1.json is 10148ec7.
  The values inside the files were already as the memo states.
- **The 1.495 validation gap** (V1495 2.4599e−96 against the record 2.9648e−96; REVIEW :113) is DESIGN, not error.
  - V1495 used ε 0.25, T♯ 1418 and N_cut 3112. The record Z7s used ε 0.3, T♯ 1705 and N_cut 3694.
  - λ_min(R̃) depends on the design. Every design's R̃ is a valid lower form, R̃ ≤ Q, so both numbers are lower bounds for λ*(1.495),
    and neither contradicts the other.
  - The same holds at 1.15, where V115's KB design has β 0.10 against sinc's 0.26.
  - At 1.75 the shift fraction is f = 0.9, so the certificate sits about 10% below the head's estimated λ_min.
- **Code.**
  - scripts/y1_fz3.py is now **c738692e** (bb-fixed: tail_bounds, plus the D1 assert).
  - The as-run code is unchanged and retained: asrun/y1_fz3_v3.py 540f318e (products, assembly, final) and y1_fz3_v2.py ac842018
    (preps).
  - The certificate files in out/L175_full/ are kept as run.

---

conjecture1_proved = False.

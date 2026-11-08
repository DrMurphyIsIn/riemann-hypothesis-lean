# RK-1: certified positivity of Weil's Hermitian form R_K on whole window classes, K imaginary quadratic

Track agent rk1-cert-2 (successor of rk1-cert, which stalled), 2026-11-06. AI work, same session; reviewed by bb
(REVIEW_RK1 5c85672a: PASS, CONFIRMED); NOT an operator read-back.

**conjecture1_proved = False.** That is a status, not a prediction. **Nothing here is progress on RH or on GRH.** The work
certifies FIXED windows only. R_K ≥ 0 on every window V_L is GRH for ζ_K.

Binding files:
- PREREG_LEAD.md 31ff233c
- PREREG.md c475c357 (logged 22:08:45)
- PREREG_AMEND1.md 03376363: diagnosis + design rule
- PREREG_AMEND2.md 8708230c: the Telperion phase
- PREREG_AMEND3.md f6d2cca7 (43f4b2ab before bb's header-time fix): the Cholesky shift re-run

Amend timing is by file mtime ONLY. The md5 messages to the lead did not arrive (bb G-1); PREREG_LOG.md records them this way.
mtimes: AMEND1 09:52, AMEND2 10:03, AMEND3 10:14. AMEND3 was written AFTER observing the two pivot failures (bb G-2); it is
sound because any shift c gives a valid verified Cholesky.

**Labels.**
- PROVED: argued in full here.
- KERNEL: Lean 4.34.1 kernel and nanoda 37cb87b7, with axioms = {propext, Classical.choice, Quot.sound}.
- ARB: python-flint ball arithmetic. Every operation is enclosed and every remainder bounded. Same-session code, unreviewed.
- NAMED-HYP: carried into Lean as an explicit, undischarged hypothesis.
- COMPUTED: float, not a certificate.
- RECORD: a team file (file:line, md5).

This follows the trust-class precedent of dq1/X1/memo.md :7–19 and :98 (1a36b1d3): a mixed chain is labelled step by step.

---

## 0. One screen

1. **Theorem RK (§2, PROVED)** gives a computable sufficient condition for R_K ≥ c‖g‖² on the WHOLE class
   V_L = C_c^∞(−L, L) (complex g, infinite-dimensional, no zero data).
   - It is dq1/Y1's chain (C1)–(C9) (Y1/memo.md §2; (C2) at :111) rebuilt for ζ_K.
   - The pieces: the Γ_ℂ density with the conductor, Ω_K(t) = log|D| − 2 log 2π + 2 Re ψ(½ + it); the prime side
     Λ_K(n) = Σ_{N𝔞=n} Λ_K(𝔞) ≥ 0; one simple pole; and ONE joint Arb Schur bound λ ≥ λ_max(P^K_{L′}) on the K-operator itself.
   - The exact identity R_K = R_ζ + R_{L(χ_D)} holds and is PROVED in §2.4, but it is NOT used: no certificate passes through
     the two pieces.
2. **Certified table (ARB): R_K(g) ≥ c‖g‖² for every complex g ∈ C_c^∞(−L, L).** No zero of anything is used.

   | L | ℚ(i) (D = −4) | ℚ(√−3) (D = −3) | ℚ(√−5) (D = −20, full ζ_K) | ℚ(√−23) (D = −23, h = 3) |
   |---|---|---|---|---|
   | 1.0 | 4.6433e−6 **K** | 8.9202e−8 **K** | 6.7214e−2 **K** | 2.6049e−1 **K** |
   | 1.45 | — | — | 1.0044e−2 (E2 twin) | — |
   | 1.493945 | — | — | 4.1580e−3 (E1 twin, after AMEND3) | — |
   | 2.0 | 2.2369e−29 | 7.1238e−35 | 2.2848e−9 | 1.9250e−8 |
   | 2.25 | 3.7595e−40 | 6.8172e−48 | 2.6680e−14 | 5.6373e−13 |
   | 2.4 (stretch) | 4.0019e−48 | not run (stretch rule, §0.6) | 2.6957e−17 | 4.7481e−16 |

   **K** marks the L = 1.0 rows: their head floors are also KERNEL-checked for every matrix in the Arb box (§5). The final floor
   is then a Lean theorem, conditional only on named ARB/PROVED hypotheses.
   - Every L > 1.75 entry is past ζ's own zero-free record (Y1, 1.75). These are ζ_K windows, not ζ windows.
3. **Calibration (§4): every control behaves as registered.**
   - **E1 (soundness, must FAIL), EP5 at its certified crossing L* = 1.493945.** The twins have identical parameters except the
     coefficient list, and identical β = 0.269749903229.
     - EP5 passes C1–C8 (β > 0).
     - EP5 is **REFUSED at C9 through its margin**: there is no floor, and the even head is certified indefinite with Rayleigh
       quotient **−3.0988e−4** (ARB; also KERNEL, §5).
     - ζ_{ℚ(√−5)} at the same L, with the same parameters, PASSES: **4.1580e−3** (after AMEND3).
   - **E2, EP5 at 1.45 (below its crossing): PASSES, 4.8490e−3** (after AMEND3), as predicted. The method certifies windows; it does not detect
     the Euler product.
   - **DH at 1.75 (must be refused): REFUSED at C9.** The certified Rayleigh quotients are −2.68968448084614e−23 (even) and
     −7.78121225860504e−21 (odd). They equal Y1's to all 15 printed digits (replay PASS).
   - **Split check.** One coefficient list, one Schur bound and one head per (K, L). The record has no R_ζ certificate beyond
     L = 1.75, so the L ≥ 2 ζ_K certificates are not sums of separate certificates.
4. **Telperion (§5).**
   - KERNEL-checked:
     - the 8 L = 1.0 head floors (4 fields × 2 parities, m = 109–136 modes), each for EVERY real matrix in the outward-rounded
       Arb box;
     - the 4 assembly theorems ("published floor ≤ inf Q/‖g‖²", from named ARB/PROVED hypotheses);
     - the EP5 and DH refusals (certified negative directions for every matrix in the box; DH on leading 80×80 principal sub-blocks);
     - e^{1/8} by Telperion's exp_enclosure.
   - interval_gram_inertia (Telperion, unmodified) was emitted for a 15×15 principal sub-block of EP5's refused head
     (inertia (14, 1); its exact self-checks passed). The kernel check was **STOPPED at AMEND2's 45-min cap, not completed**
     (the record's largest is n = 8). So this item is NOT kernel-checked.
   - Controls: all PASS.
     - Planted digit: nanoda fails at `def_eq` (tc.rs:981), not at the parser.
     - Forged floor and source plant: both fail `decide`.
     - Axioms = the three; no sorry and no native_decide.
     - nanoda checks the 90 MB export: 16 567 declarations.
5. **Not shown (§7).** All windows (that is GRH for ζ_K); any kernel check of the Schur bound, the Bessel quadrature or Ω_K; kernel
   head floors at L ≥ 2 (cost m³: about 3 h at m = 583, so not run, per AMEND2).
6. **Cost.**
   - Arb: **4.03 CPU-h** of the 6 CPU-h cap. Runs 11 281 s, designs about 2 809 s, Schur 79 s, V1 and checks about 330 s.
   - Telperion: **about 1.95 CPU-h** of the 4 CPU-h cap.
   - Stretch rule (PREREG §2), applied cheapest first with re-evaluation: K-23, K-20 and K-4 at 2.4 fitted, and were run.
     **K-3 at 2.4 was NOT run.**
     - Its rule estimate is 802 s × (8857/4182)^2.3 = 4 507 s, more than half of the remaining 7 090 s (3 545 s).
     - Scaled by the overrun measured on K-4 (×1.27), the realistic cost is about 5 700 s, i.e. about 1.6 CPU-h.

---

## 1. Inputs and provenance

- RECORD:
  - dq1/Y1/memo.md (d31309bd): §2 chain (C1)–(C9), :101–160;
  - dq1/X1/memo.md (1a36b1d3): :7–19, :98;
  - dq1/Y1/out/L175_full/DH/params.json and its refuse_par{0,1}.json;
  - ww1/W1/crossings.md :50, :220: EP5 crossing 1.493945, witness −6.8477e−6 ± 9e−28;
  - next1104/cal §5: the interval_gram_inertia precedent, n ≤ 8;
  - next1104/modp ADDENDUM: the planted-digit rule.
- Copies (never edited): scripts/y1copy/ matches the originals in dq1/Y1/scripts. Verified this session: y1_fz3 c738692e,
  y1_bchol 455375c0, y1_lib 5c9279db, y1_kb 808628e6, y1_bessel c0be512b, y1_schur_dh 807c13a5, y1_refuse 2956dc0f.
- Round code (md5):

  | file | md5 | role |
  |---|---|---|
  | rk_objects.py | ea2b91a5 | the objects (Ω_K, class-group Λ_K, EP5, DH) |
  | rk_fz.py | 8ee87062 | the pipeline (y1_fz3 + object dispatch + A_common) |
  | rk_bchol.py | af042ed1 | the blocked verified Cholesky |
  | rk_schur.py | c71451bb | the Arb Schur bound |
  | rk_design.py | 7d4b1c74 | the design, after AMEND1 |
  | mkparams.py | 57ea06fd | |
  | rk_geom.py | c56df3b6 | |
  | rk_validate.py | c4a04363 | |
  | run_cert.sh | 5a554c2e | |
  | rk_lean_emit.py | 7d23dce9 | |
  | rk_lean_assembly.py | ef8df173 | |
  | rk_inertia_emit.py | 82fb3738 | |
  | lean/RK1Floor.lean | 05e03b25 | |

- **The predecessor's non-deciding runs (PREREG_LOG note).**
  - scripts/rk_objects.py and plan_ops.py ran at 22:04, before PREREG (22:08:45). They computed float planning quantities
    only: the compressed λ_max(P^F_{L′}), a LOWER estimate; the operator wall T_op; and the two EP5 coefficient checks
    Λ_EP5(6) = log 36 and Λ_EP5(9) = 6 log 3.
  - They evaluated no value of any Weil form and **decided nothing**.
  - rk_objects.py was then edited at 22:12 (after PREREG, before any certificate run). The 22:04 version is not on disk.
    Every certificate in this memo used the file as now on disk (ea2b91a5). Disclosed in AMEND1 §4.

## 2. Theorem RK (PROVED), generalising Y1's (C2)

### 2.1 Setting

- K = ℚ(√D), with D < 0 a fundamental discriminant and χ_D = (D/·).
- The completed zeta is Λ_K(s) = |D|^{s/2}Γ_ℂ(s)ζ_K(s), with Γ_ℂ(s) = 2(2π)^{−s}Γ(s). It satisfies Λ_K(s) = Λ_K(1 − s) and has
  simple poles at s = 0, 1.
- −ζ_K′/ζ_K(s) = Σ Λ_K(n)n^{−s}, where Λ_K(p^k) = (1 + χ_D(p)^k) log p ≥ 0 and Λ_K vanishes off prime powers:
  - split p gives 2 log p;
  - inert p gives 2 log p for k even and 0 for k odd;
  - ramified p gives log p.
- Normalisation, as in W1 §1 = Y1 §2: g ∈ C_c^∞(−L, L) complex, ĝ(z) = ∫g(u)e^{−izu}du, ĥ(z) = ĝ(z)·conj ĝ(z̄), and
  ‖g‖² = (1/2π)∫|ĝ|². Weil's form is

  R_K(g) = ĥ(i/2) + ĥ(−i/2) + (1/2π)∫|ĝ|²Ω_K dt − ⟨P^K_L g, g⟩,   Ω_K(t) = log|D| − 2 log 2π + 2 Re ψ(½ + it),

  with P^K_L = Σ_{log n ≤ 2L} Λ_K(n)n^{−1/2}(τ_{log n} + τ_{−log n}) compressed to L²[−L, L]. This is the explicit formula for
  ζ_K read from the prime side (Weil 1952; the ζ case is RECORD, Y1 §2). Its zero side Σ_ρ ĥ(γ_ρ) is never used.
- Λ_K is computed from the class group. Here a_K(n) = Σ_{classes} r_Q(n)/w over reduced forms of discriminant D, and Λ_K
  follows by Dirichlet inversion. In every run this is asserted equal both to Σ_{d|n}χ_D(d) and to (1 + χ_D(p)^k) log p (V3).
  EP5 is the same computation with the principal form m² + 5n² alone, which gives a signed coefficient sequence with no
  Euler product.

### 2.2 Statement

**Theorem RK.**

*Data.*
- **Window and split.** Fix L > 0 and ε > 0, and put L′ = L + ε/2. Let K₁ ≥ 0 be a split kernel with ∫K₁ = 1 and K̂₁
  supported in [−ε/2, ε/2] (here the Kaiser–Bessel kernel y1_kb, whose transform has exactly that support). Put
  tail(x) = ∫_x^∞K₁, χ = 1_{[−T,T]}⋆K₁, ψ = 1 − χ and φ = 1 − ψ².
- **Prime constants.** Let comb(t) = Σ_{log n ≤ 2L′} 2Λ_K(n)n^{−1/2}cos(t log n). Put A = comb(0) = Σ 2Λ_K(n)/√n, and let
  λ be any real with
  - **(H1)** λ ≥ λ_max(P^K_{L′}), a single upper bound for the K-operator on L²[−L′, L′].
- **Split points.** Take 0 < T₁ < T < T♯ **(H2)** and A ≥ λ **(H3)**. Put
  - η = (2 tail(T − T₁))²(λ + A);
  - β = Ω_K(T♯) − λ − 2 tail(T♯ − T)(A − λ);
  - W₁ = Ω_K − comb;
  - W = Ω_K − φ·comb − ψ²λ.

*Conclusion.* For every complex g ∈ C_c^∞(−L, L):

  **R_K(g) ≥ R̃(g) := ĥ(i/2) + ĥ(−i/2) + (β − η)‖g‖² + (1/2π)∫_{|t|<T♯}|ĝ|²(W̃ − β) dt,**

where W̃ = W₁ on |t| < T₁ and W̃ = W on T₁ ≤ |t| < T♯.

*Finite certificate.* In the Legendre basis of L²[−L, L], with the parity sectors and primed coordinates of (C7), let
- A_N be the head of orders < N_cut, per parity;
- C_AD the coupling to the tail;
- D the tail block.

If λ_min(A_N) ≥ a for both parities, and λ_D := β − η − ‖C′_DD + POLE′_DD‖ and ε_C ≥ ‖C_AD‖ are as in (C8), then

  **R_K(g) ≥ (min(a, λ_D) − ε_C)‖g‖² for every complex g ∈ C_c^∞(−L, L).**

**Theorem RK′** (EP5, DH and any self-dual F with Γ-data). This is the same statement for a self-dual F whose Γ-data give
Ω_F, with a pole multiplier r ∈ {0, 1} and SIGNED c(n). The changes:
- λ must bound λ_max(P^{|c|}_{L′});
- A = Σ 2|c(n)|/√n;
- for DH, Ω_DH(t) = Re ψ(¾ + it/2) + log(5/π) and r = 0.

### 2.3 Proof

The chain is Y1's, step for step. The ζ_K-specific facts used at each step are named.

- **(C1)** R_K(g) = Q[ĥφ] + Q[ĥψ²], where Q[F] := F(i/2) + F(−i/2) + (1/2π)∫FΩ_K − (1/2π)∫F·comb_{L′}.
  - This is linearity, and both test functions are admissible.
  - ĥφ is the transform of h⋆φ̌ ∈ C_c, with support in [−2L′, 2L′].
  - ĥψ² = |ĝ₁|² with g₁ = g⋆ψ̌ ∈ C_c^∞(−L′, L′). This uses only the support of K̂₁, so it is independent of K.
  - For g ∈ L²[−L, L], ⟨P^K_L g, g⟩ = (1/2π)∫|ĝ|²comb_{L′}, because the added terms have h(log n) = 0 for log n > 2L.
- **(C2)** (Y1/memo.md :111, the one line).
  - Q[ĥψ²] is R_K's form at window L′ evaluated on g₁, i.e. pole terms + (1/2π)∫|ĝ₁|²Ω_K − ⟨P^K_{L′}g₁, g₁⟩.
  - By (H1), ⟨P^K_{L′}g₁, g₁⟩ ≤ λ‖g₁‖² = λ(1/2π)∫|ĝ|²ψ².
  - Hence Q[ĥψ²] ≥ ĥψ²(±i/2) + (1/2π)∫|ĝ|²ψ²(Ω_K − λ).
  - **The operator here is P^K itself, with the coefficients Λ_K(n), and λ is ONE Arb Schur bound on it** (rk_schur.py: X1's
    iterated-weight Schur test). The test is valid because the kernel Σ Λ_K(n)n^{−1/2}(δ_{log n} + δ_{−log n}) is
    non-negative (Λ_K ≥ 0).
  - No bound on P^ζ or P^{χ_D} is formed. The joint bound is not a sum of separate bounds: for ℚ(i) and ℚ(√−3) it is below
    λ_max(P^ζ) alone (§6, P2).
- **(C3)** φ + ψ² ≡ 1 as entire functions, so the pole terms recombine. Hence R_K(g) ≥ POLE(g) + (1/2π)∫|ĝ|²W.
- **(C4)** On |t| ≥ T♯ (> T, by (H2)):
  - ψ ≥ 1 − tail(|t| − T), so φ = (1 − ψ)(1 + ψ) ≤ 2 tail(|t| − T) ≤ 2 tail(T♯ − T).
  - comb ≤ A (Λ_K ≥ 0) and φ + ψ² = 1, so φ·comb + ψ²λ ≤ λ + φ(A − λ) (by (H3)).
  - **Ω_K is increasing in |t|** (PROVED): Re ψ(½ + it) = −γ + Σ_{n≥0}[1/(n + 1) − (n + ½)/((n + ½)² + t²)], and each term
    increases in |t|.
  - Hence W ≥ β on |t| ≥ T♯.
- **(C5)** On |t| < T₁: ψ ≤ 2 tail(T − T₁) and |comb| ≤ A, so ψ²(comb − λ) ≥ −η. Writing W = W₁ + ψ²(comb − λ) gives
  W ≥ W₁ − η there.
- **(C6)** Drop (1/2π)∫_{|t|≥T♯}|ĝ|²(W − β) ≥ 0, and write the rest relative to β. This gives the inequality R_K ≥ R̃.
- **(C7)** Legendre basis, per parity (Y1 §2, the parity remark).
  - The pole vector is a′_n = s_n√L√((2n + 1)/2)·2i_n(L/2), entering as ±2a′a′ᵀ. It is the same as for ζ, because ζ_K's
    completed function has the same simple poles at 0 and 1, each counted once.
  - The even and odd sectors decouple for complex g: W̃ − β is even.
- **(C8)** Zhu's two-block bound (13) (X1 §14.1, bb-reviewed): λ_min(R̃) ≥ min(λ_A, λ_D) − ‖C_AD‖.
  - The entry bounds use ω_max ≥ sup|W̃ − β| on [0, T♯], with |Ω_K| ≤ max(|Ω_K(0)|, Ω_K(T♯)) by (C4)'s monotonicity.
  - The tails are bounded by per-component ratio tests (bb REVIEW_Y1_L175 T1, T2).
- **(C9)** Verified Cholesky: λ_min(A_N) ≥ c − ‖A_N − cI − L_mL_mᵀ‖_F (Weyl).

**Quadrature (feeds C7).**
- Gauss–Legendre on panels of [0, LT♯], with the Trefethen remainder on Bernstein ellipses (Y1 §2).
- For Ω_K off the real axis, the analytic continuation is Ω_K(z) = log|D| − 2 log 2π + ψ(½ + iz) + ψ(½ − iz). Both ψ
  arguments lie in the rectangle Re w ∈ [½ − y, ½ + y], Im w ∈ [t_lo, t_hi]. So sup|Ω_K| ≤ 2 sup_rect|ψ| + |const|, by the
  maximum modulus principle on the boundary (rk_objects.omega_fn).
- Digamma poles are excluded by an assertion.
∎

**Theorem RK′.** The same proof applies, with |⟨P^c g, g⟩| ≤ ⟨P^{|c|}|g|, |g|⟩ in (C2) and |comb| ≤ A in (C4) and (C5). ∎

### 2.4 The exact identity R_K = R_ζ + R_{χ_D} (PROVED; stated, NOT used)

- **Coefficients:** Λ_K = Λ + Λχ_D.
- **Densities:** Ω_K = Ω_ζ + Ω_χ, where Ω_χ(t) = log(|D|/π) + Re ψ(¾ + it/2) is the density of L(s, χ_D), with χ_D odd,
  Γ_ℝ(s + 1) and conductor |D|.
  - Proof: Legendre's duplication ψ(z) + ψ(z + ½) = 2ψ(2z) − 2 log 2 at z = ¼ + it/2 gives
    Re ψ(¼ + it/2) + Re ψ(¾ + it/2) = 2 Re ψ(½ + it) − 2 log 2.
  - Hence Ω_ζ + Ω_χ = 2 Re ψ(½ + it) − 2 log 2 − 2 log π + log|D| = Ω_K.
- **Poles:** only ζ has them.
- **Not used.** The certificate never forms R_ζ or R_χ. A certificate of the sum is not a sum of certificates: R_χ alone has no
  pole term and its own wall, and λ_max(P^K) ≠ λ_max(P^ζ) + λ_max(P^χ) (KT82 T3). A split certificate would also have to
  reach ζ's own R_ζ ≥ 0 at L = 2.0–2.4, which the record does not have beyond 1.75 (Y1). See (P4), §6.

## 3. Validation (before any K number was quoted)

- **V1 (replay of Y1).** rk_fz with obj = ζ on Y1's V115 parameters gives **8.67502350694794e−44**, equal to
  Y1/out/L175_full/V115/certificate.json to all printed digits. Odd: 4.24416356350511e−40, also equal.
  - ε_C differs in its 6th digit (2.348007e−117 against 2.348009e−117). It is not load-bearing: it is 74 orders below the
    floor.
- **V2 (independent position-space path).** rk_geom shares only the coefficient list with the frequency pipeline. Its
  self-test reproduces x1_geom's ζ values.
  - For every field at L = 1.0 and both parities, the stored head evaluated on (1 − (u/L)²)⁴ and u(1 − (u/L)²)⁴ satisfies
    **head ≤ geom** (R̃ ≤ R_K, as the chain requires).
  - The gap is η plus a dropped band ≥ 0. The gap minus η is K-4: 7.2e−14 / 1.4e−12; K-3: 2.0e−14 / 3.1e−13;
    K-20: 3.8e−12 / 3.4e−11; K-23: 1.1e−11 / 7.6e−11.
  - **Recorded miss of PREREG's tolerance.** The relative gaps are 1.6–5.1e−10 for K-20, K-23 and K-3 even, against PREREG's
    "≤ 1e−10". The excess is exactly η, which the registered design sets to 1e−5 × the margin target (2.5e−10 and 4.5e−10).
    So the tolerance was inconsistent with the design rule. With η removed, every relative gap is ≤ 2.3e−11.
- **V3.** In every run the class-group Λ_K equals both Σ_{d|n}χ_D(d)-inverted values and (1 + χ_D(p)^k) log p (asserts in
  rk_objects).
- **V4.** Every λ is the Arb Schur sup rounded up by two nextafter steps, and is asserted above the sup and above the compressed
  λ (rk_schur). Upper/compressed ratios are 1.0016–1.010.

## 4. Calibration (failable by success)

| run | L | λ (common) | A (common) | β | λ_D | head (even / odd) | verdict |
|---|---|---|---|---|---|---|---|
| ζ_{ℚ(√−5)} twin (E1) | 1.493945 | 6.76167779 (EP5's) | 22.1205115 | 0.269749903229 | 0.26975 | λ_A ≥ 4.1580e−3 / 0.26705 | **PASS 4.1580e−3 (after AMEND3)** |
| EP5 (E1) | 1.493945 | same | same | **same** | same | **Rayleigh −3.0988e−4** (1 negative direction) / 0.12275 | **REFUSED at C9** |
| ζ_{ℚ(√−5)} twin (E2) | 1.45 | 6.47406923 | 19.6193469 | 0.114082773857 | 0.11408 | 1.0044e−2 / 0.11330 | PASS 1.0044e−2 |
| EP5 (E2) | 1.45 | same | same | same | same | 4.8490e−3 / 0.11294 | **PASS 4.8490e−3 (after AMEND3)** |
| DH (Y1's params) | 1.75 | 6.18419577 (Y1) | 20.9095 | 1.85802804828 | 1.8580 | **−2.68968448084614e−23 / −7.78121225860504e−21** | **REFUSED at C9** |

**Readings.**
- **E1 PASSES as a soundness control.**
  - EP5 is not refused at the operator wall: β > 0 and λ_D = 0.2697 for both objects.
  - EP5 is refused at the head, through its margin: there is no positive floor (the even pivot fails), and a negative Rayleigh
    quotient is certified (ARB, y1_refuse; KERNEL in §5).
  - The twin's head differs from EP5's only by the comb term, so the named step is the low-band prime side. The coefficients
    with no Euler product enter there:
    - c(6) = log 36 (ζ_K: 0);
    - c(9) = 6 log 3 (ζ_K: 2 log 3);
    - c(2) = c(3) = 0 (ζ_K: log 2 and 2 log 3);
    - c(7) = 0 (ζ_K: 2 log 7).
  - The prediction was a Rayleigh quotient in [−1e−3, −6.84e−6]; observed −3.10e−4.
  - For L > L*, W1's certified witness (support ⊂ [−L*, L*] ⊂ [−L, L]) makes Q_EP5 < 0 on V_L. So any positive EP5 certificate
    at L ≥ L* would contradict the soundness of Theorem RK′, not merely miss a control.
- **E2.** EP5 certified positive at 1.45 (prediction: PASS; W1's class value at 1.475 is +1.67e−3). The method certifies
  windows. It is not an Euler-product detector, and must not be read as one.
- **DH.** Refused at C9, not at C4 (β_DH = 1.858 > 0). The quotients equal Y1's to all 15 printed digits, so this is also a
  replay of rk_fz against y1_fz3.
- **AMEND3 shift re-run (disclosed).** The odd heads of the E1 ζ_K twin and of E2's EP5 first failed `cert` at a pivot.
  - The cause: the 6-step inverse iteration had not converged (cluster near β − η), so c = 0.285 > λ_min = 0.2697.
  - Neither head has a negative direction.
  - Per AMEND3 (written after observing these failures, before the re-run; timing by mtime only), `cert` was re-run once with the dense midpoint eigenvalue as the estimate. The E1 EP5 even
    head (negative) was never re-run.

## 5. Telperion phase (AMEND2): what is KERNEL-checked

**Environment.**
- An APFS clone (`cp -cR`) of next1104/cal/lean_build, i.e. rec1/kr_build plus RHLinalg: Lean v4.34.1, Mathlib d13f23b, own
  .lake. It sits at rk1/lean_env.
- Plain `lean -o` with an explicit LEAN_PATH (rk1/lean/leanrun.sh). **No lake command was run.**
- Every Lean, lean4export and nanoda run went through `ARDA_LEAN_SLOTS=1 leanlock`.
- lean4export 3.1.0 (githash 5045d005 = v4.34.1); nanoda 37cb87b7 with three axioms and a hard error.

**Emitters read.** All seven named in the brief (read-only; [Telperion checkout] unmodified). Fit:
- **psd_form**: a `ring` identity in m = 109–136 variables. Not feasible, so not used.
- **interval_gram_inertia**: refuses definite boxes by design, so it is used only on the refusals.
- **window_form_floor**: ζ-specific (it would rightly refuse ζ_K's A and β*). Its NAMED-HYPOTHESIS discipline is adopted.
- **weil_form_enclosure**: the same seam. There is no ζ_K Weil-form vocabulary in Mathlib, so the seam is an abstract Prop.
- **exp_enclosure**: used for e^{1/8}.
- **bracket / transcendental_enclosure**: no further chain scalar has a shape. Ω_K (digamma), the KB tail and i_n stay ARB.

**New shape (rk1/lean/RK1Floor.lean, Mathlib only, proved once; no sorry, no decide).**
- `floor_of_rowsum`: if the integer residual of a rounded Cholesky factor has row sums Σ_j|M_ij − cδ_ij − (LLᵀ)_ij| + m·w ≤ ρ,
  then for EVERY real G with |G_ij − M_ij/S| ≤ w/S and every x, ((c − ρ)/S)Σx² ≤ xᵀGx.
- `neg_of_box`: vᵀMv + w(Σ|v|)² < 0 implies vᵀGv < 0 for every G in the box.
- Instance obligations are discharged by `decide +kernel` on ℤ. The box is M = round(mid·2^100), and w covers the Arb radius
  plus the rounding: the ARB seam, a hypothesis `hbox`.

**Results.** All kernel results below are exit 0, and each axiom set equals {propext, Classical.choice, Quot.sound}.

| unit | instance | m | kernel floor (published, rounded down) | Arb λ_A | wall |
|---|---|---|---|---|---|
| T1 | K4_L1 even / odd | 124 / 124 | 4.64326e−6 / 8.41201e−4 | 4.64326854943542e−6 / 8.41201563e−4 | 133 / 135 s |
| T1 | K3_L1 even / odd | 136 / 135 | 8.92016e−8 / 2.83304e−5 | 8.92016651e−8 / 2.83304764e−5 | 177 / 170 s |
| T1 | K20_L1 even / odd | 116 / 115 | 6.72385e−2 / 6.72143e−2 | 0.0672385441506 / 0.0672143682888 | 114 / 116 s |
| T1 | K23_L1 even / odd | 109 / 109 | 0.260489 / 0.383588 | 0.260489007018 / 0.383588907475 | 94 / 89 s |
| T3 | Assembly_K4/K3/K20/K23_L1.rk_floor | — | **4.64325e−6 / 8.92015e−8 / 6.72142e−2 / 2.60488e−1** ≤ inf Q/‖g‖² | — | 5–22 s each |
| T2 | EP5_E1_even_neg (full head) | 215 | vᵀGv < 0 for all G in box (Rayleigh ≤ −3.0988e−4) | −3.0988e−4 | 305 s |
| T2 | DH_L175_even/odd_neg80 (leading 80×80 principal sub-block) | 80 | vᵀGv < 0 (Rayleigh ≤ −2.0175e−23 / −6.7024e−21) | — | 31 / 26 s |
| T2 | EP5_E1_even_sub (Telperion interval_gram_inertia, sub-block idx {0–7, 9, 10, 13, 15, 16, 19, 23}) | 15 | emitted (inertia (14, 1); self-checks: w·S_X = 1.6e−9 < δ_X = 4.8e−6, w·S_Y = 1.2e−10 < δ_Y = 3.3e−6, box 2^−33); **kernel check STOPPED at the 45-min cap, NOT checked** | λ_min(sub) = −6.70e−5 | > 45 min (stopped) |
| T4 | T4.exp_one_eighth (Telperion exp_enclosure, order 13) | — | 1.13314845306682631682 ≤ e^{1/8} ≤ 1.13314845306682631683 | — | 5 s |

- **The assembly theorem (T3), stated in full** for each L = 1.0 field (Assembly_*_L1.lean). For every pair of real head
  matrices Aeven and Aodd in their boxes (hbe, hbo: ARB), and reals λ_D, ε_C, Qinf with
  - hD : d ≤ λ_D (ARB),
  - hC : ε_C ≤ e (ARB),
  - hchain : ∀a, (a is a floor of both head forms) → min(a, λ_D) − ε_C ≤ Qinf (Theorem RK (C1)–(C8): PROVED here, NAMED-HYP
    in Lean),

  the kernel proves published ≤ Qinf. It does so from the two kernel head floors and rational arithmetic (`norm_num`).
  **Lean never asserts an unproved number.**
- **DH deviation (disclosed).**
  - The full-head DH instances (m = 320) were stopped after 19 min, with the lean process at RSS 29.8 GB and growing. That was
    a hazard to the shared machine.
  - They were replaced by leading 80×80 principal sub-blocks, whose lowest midpoint eigenvalues are −2.0175e−23 and
    −6.7024e−21.
  - By Cauchy interlacing (PROVED), a negative direction of a principal sub-block is one of the whole head. The refusal
    statement is therefore unchanged.
- **The optional L = 2.0 kernel floor was not attempted.** AMEND2's gate was that the largest L = 1.0 instance check in
  ≤ 60 s. The K-3 even instance took 177 s wall (about 150 s after the Mathlib import), which extrapolates to about 3 h at
  m = 583.

**Controls (AMEND2 §3).** All behave as registered.
- **C1, planted digit.**
  - Export of `RK1.K20_L1_even.floor_pub`: lean4export rc 0, 54 206 819 bytes, md5 d774b5f7. nanoda reports "Checked 13221
    declarations with no errors" (91 s).
  - The certificate's ρ = 56051344172626332 occurs ONCE in that export (line 1 025 068, {"ie":935620,...}). It was changed to
    46051344172626332, which is absent from the export (planted file md5 00fdf7ce).
  - nanoda **rc 101, "assertion failed: self.def_eq(u, v)" at src/tc.rs:981:71** after 18 s: rejected by the TYPE CHECKER,
    not the parser.
  - The same plant in the .lean source (CTRL_C1) fails: "Tactic `decide` proved that the proposition is false", exit 1.
- **C2, sizes and axioms.**
  - The full export (RK1All: the 4 assemblies, the 3 refusals and T4) is 89 946 867 bytes, md5 2784b16a, with the names
    interned. nanoda reports **"Checked 16567 declarations with no errors"**, rc 0, 935 s.
  - `#print axioms` = [propext, Classical.choice, Quot.sound] for floor_of_rowsum, neg_of_box, all 4 rk_floor, the 3 refusals
    and T4 (axioms.log).
  - `grep sorry|native_decide|admit|skipKernelTC` over every .lean: no match (rc 1).
- **C3, forged floor.** c is raised by 0.01·S, so the floor claimed is about 0.0772, above the head's λ_min of about 0.0679,
  with L unchanged (CTRL_C3). It fails `decide` ("proved that the proposition is false"), exit 1.

**Trust per chain step (Theorem RK at a certified (K, L)).**

| step | content | class |
|---|---|---|
| (C1)–(C7) | explicit-formula split, Schur line, pole recombination, monotone Ω_K, Legendre/parity | PROVED (§2.3); NAMED-HYP `hchain` in Lean |
| (H1) λ ≥ λ_max(P^K_{L′}) | joint Schur bound on P^K | ARB |
| A, β, η, T-splits | KB tails, digamma at T♯ | ARB |
| head entries (C7) | Bessel tables, Gauss–Legendre + Trefethen remainders | ARB → the box `hbox` (NAMED-HYP) |
| λ_A (C9), L = 1.0 | floor for every matrix in the box | **KERNEL** (T1) |
| λ_A (C9), L ≥ 1.45 | verified Cholesky | ARB |
| λ_D, ε_C (C8) | Zhu (13) bounds with ratio-test tails | ARB (NAMED-HYP hD, hC) |
| min(a, λ_D) − ε_C ≥ published | rational arithmetic | **KERNEL** (T3), L = 1.0 |
| refusals EP5 E1, DH | negative direction for every matrix in the box | **KERNEL** (T2), given the ARB box |
| e^{L²/8} at L = 1 | one factor inside ε_C | KERNEL (T4); ε_C as a whole stays ARB |

## 6. Predictions (PREREG §2) against outcomes

| prediction | outcome |
|---|---|
| every K, every window PASSES | **HIT**: 4 fields × {1.0, 2.0, 2.25}; at 2.4 for ℚ(i), ℚ(√−5), ℚ(√−23) (ℚ(√−3) not run, by the cost rule). All 2.4 values are in range: 4.0e−48 ∈ [6e−74, 1e−29], 2.7e−17 ∈ [5e−34, 1e−13], 4.7e−16 ∈ [8e−32, 9e−13] |
| c ranges (table) | **11 of 12 core cells in range.** MISS: ℚ(√−5) and ℚ(√−23) at L = 1.0 sit ABOVE the upper ends (6.72e−2 > 5e−2; 0.260 > 6e−2), and so does the E1 twin (4.16e−3 > 6e−4). The fitted κ is 0.19–0.35 at L = 1 for the large-\|D\| fields and 0.46–0.82 elsewhere, against the transplanted [0.4, 1.0] |
| (P1) operator wall dominates; ≤ 1 CPU-h/field at 2.25 | **HIT**: 274–802 CPU-s per field at 2.25; T_op(L′ ≈ 2.4–2.5) = 1360–2057 in planning (predicted 1100–1300: low) |
| (P1) ζ_K margins larger than ζ's at fixed L | **HIT**: at L = 1.0 the smallest, 8.9e−8, is 22 orders above ζ's 3.97e−30 (Y1) |
| (P2) λ_ζ < λ_K < 2λ_ζ | **PARTIAL MISS**: holds for ℚ(√−5) and ℚ(√−23) (ratios 1.07–1.45), FAILS for ℚ(√−3) and ℚ(√−4) (0.87–0.96). Their small primes are inert or ramified, so the low-n comb is sparser than ζ's. In units of e^{L′}, λ_K = 1.05–1.18 (predicted 1.15–1.3) |
| (P3) order ℚ(√−3) < ℚ(i) < ℚ(√−23) ≈ ℚ(√−5) | **HIT** at every L (1.0: 8.9e−8 < 4.6e−6 < 6.7e−2, 2.6e−1; 2.25: 6.8e−48 < 3.8e−40 < 2.7e−14, 5.6e−13) |
| (P4) ζ_K certificates at 2.0, 2.25 with no ζ certificate on record past 1.75 | **HIT** |
| E1: ζ_{ℚ(√−5)} PASS in [8e−10, 6e−4]; EP5 passes C1–C8, refused at C9 with Rayleigh in [−1e−3, −6.84e−6] | **HIT** on all verdicts; the twin's c (4.16e−3) is above its range |
| E2: EP5 PASSES at 1.45 | **HIT** (4.849e−3) |
| DH: refused at C9; quotients match Y1 to ≥ 6 digits | **HIT** (15 digits) |
| V2: gap ≤ 1e−10 relative | **MISS** (1.6–5.1e−10), fully explained by η (§3) |

## 7. What is NOT shown

- **Any window not in the table.** R_K ≥ 0 on V_L for every L is GRH for ζ_K (Weil's criterion). Nothing here approaches it.
  The certified constants decay roughly like exp(−κ·2L·T*_K), with T*_K = 2πe^L/√|D|.
- **That ζ_K's zeros lie on the line** at any height. No zero data is used, and none is implied beyond what positivity on V_L
  implies.
- **Euler-product detection.** EP5 is certified positive at 1.45 (E2). The method's soundness, not its selectivity, is what E1
  tests.
- **Kernel checks** of:
  - the Schur bound;
  - the Bessel quadrature;
  - Ω_K, the KB tails, β, η, λ_D and ε_C.
  These are ARB, and enter Lean only as named hypotheses. The analytic chain (C1)–(C8) is PROVED here on paper and is a named
  hypothesis in Lean.
- **Kernel head floors at L ≥ 1.45.** Those floors are ARB only.
- **The ζ_K Weil form as a Lean object.** `Qinf` in the assembly theorems is an abstract real; the link to R_K is `hchain`.

## 8. OPEN

1. **Kernel head floors at L ≥ 2.** The row-sum check is O(m³) in the kernel (≈ 150 s at m = 136). It needs either a
   chunked/blocked kernel evaluation or an exact block-LDLᵀ certificate whose kernel cost is O(m²) per block.
2. **A kernel Schur bound.** This needs rational brackets of log n, which the transcendental_enclosure log face can give, plus
   a certified piecewise-constant weight. That would move (H1) from ARB to KERNEL.
3. **Ω_K and tail(·) brackets in Lean.** There is no shape for digamma or for the KB tail. The bohr_mollerup_gamma_ratio emitter
   is a possible start for ψ.
4. **The interval_gram_inertia scale.** The EP5 refusal needs a principal sub-block of size ≥ 15 (greedy search; the leading
   indefinite block is 20). At n = 15 the emitter's per-entry `fin_cases`/`norm_num` proof did not finish in 45 min. The
   record's n = 8 took 2 min. The refusal itself is KERNEL-checked through `neg_of_box`; only the inertia count (p, q) is
   missing.
5. **Design at small L.** At L = 1 the split distance D(margin) puts T ≈ 95–125 ≫ T_op ≈ 9–12 (the AMEND1 diagnosis). A
   margin-adaptive η target would cut N_cut, and with it the kernel cost, by about 2×.
6. **The K-3 L = 2.4 cell.** Not run under the stretch rule. Its estimated cost is about 1.6 CPU-h (design
   d_K-3_2.4.json: N_cut = 8857, Schur schur_K-3_2.475.json already computed). The predicted c is in [4e−85, 5e−34].
7. **EP5 above its crossing.** E1 tests the method AT L*. Above L*, soundness forces refusal (W1's witness lies in V_L). One
   run at, say, L = 2.0 would test the implementation there too.

## 9. Files

- rk1/out:
  - R_<obj>_L<L>/ holds params, prep/prod/chol/est JSON, certificate.json and refuse_par*.json. The head pickles are kept
    (about 4 GB in total).
  - schur/, design/, V1_zeta_V115/, summ.py.
  - Run drivers: run_L1b_L2.sh, run_cal.sh, run_L225.sh, run_L24a.sh, run_L24b.sh.
- rk1/lean:
  - RK1Floor.lean, the 8 instances, 4 assemblies, EP5_E1_even_neg, DH_L175_{even,odd}_neg80 and EP5_E1_even_sub;
  - T4_exp.lean, CTRL_C1_planted_K20_L1_even.lean, CTRL_C3_forged_K20_L1_even.lean and RK1All.lean (axiom audit);
  - the logs kernel_L1.log, kernel_T2.log, kernel_T3.log, controls.log, axioms.log and nanoda.log, plus exp/ (export md5s);
  - emit_L1.jsonl.
- rk1/lean_env (the clone) is deleted at the end; build/ oleans are kept.

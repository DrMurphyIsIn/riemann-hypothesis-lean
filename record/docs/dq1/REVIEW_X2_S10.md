# REVIEW_X2_S10: bb's review of X2 §10 (full-class margins and the twisted certificate at 2L = 1.07), §11 (fixes), §12 (second window plan)

2026-10-31. **AI review by bb, NOT an operator read-back.** No Lean or lake was run, nothing was built, and no X2 script was run. I read
the scripts and ran one small mpmath sanity check (§2). No team file other than this one was written.

**Object.** dq1/X2/memo.md **e5bd467087a04411b7ca7ee8de10df20** (1170 lines). This review covers §10 (:777–1073), §11
(:1077–1112) and §12 (:1117–1170). The earlier sections were reviewed in REVIEW_X2 (0445278e, on cb2bd2cd).

Scripts read: m2z_R1cert.py 8a3fd6f3 (integrand and padding), m2z_fullclass.py d27388af (constants), m2z_twisted_cert.py 3cb5715e
(header).

**Read at source this session (alphaXiv).** Liu, "Certified Weil positivity beyond the unit window" (alphaXiv 2609.weil-positivity-riemann-zeta-bounds v1):
- §2, eq. (1)–(2), p. 3: Q(f) = P(f) + (1/2π)∫A|F_f|² − Σc_nH_f(log n), with P(f) = 2Re(F_f(i/2)·conj F_f(−i/2)),
  A(t) = Re ψ(¼ + it/2) − log π, c_n = 2Λ(n)/√n and H_f = Re h_f ✓;
- §3, Theorem A's comparison (5) and two-block argument, pp. 3–4 ✓;
- App. A.1, p. 9: A(t) ≥ log(t/2π) − 1/(15t) − 7/(2t²) ≥ log(t/2π) − 1/t for t ≥ 15/4, via Binet ✓;
- App. A.2 (the Rodrigues/Bernstein complement bounds) and App. B.4 (the weighted Schur lever) ✓.

---

## 0. Verdict

| # | Item | Verdict |
|---|---|---|
| 1 | §11: REVIEW_X2 fixes (R1, N1, 5(b), the m2z inventory) | **PASS.** Finite order is now a hypothesis of Theorem C everywhere (:86, :480, :534–542). N1 and 5(b) are relabelled COMPUTED |
| 2 | §10.1 zero-side margins on V₆₄ | **PASS.** X1's pipeline is used unchanged. The zero side is 1.1–1.7% below the arch side, as it must be |
| 3 | §10.3 full-class margins at 2L = 1.07 (Liu comparison + rigorous quadrature + psd + two-block) | **PASS.** Liu's inputs are confirmed at source. **The integrand's non-analyticity reporting is correct** (X2's first ask; §2) |
| 4 | §10.4 the twisted form certified directly | **PASS.** The concavity triangle and the two-block step are re-derived. The arithmetic checks: 2.3301e−10 > 1.9591e−10 |
| 5 | §10.6 AC1 in phase form | A labelled MODEL (COMPUTED), as stated. "AC1 needs revision" is a model reading. Fine |
| 6 | §12 tail lemma \|∫P_n e^{−ixs}\| ≤ 2xⁿ/(2n+1)!! | **PASS (PROVED, re-derived).** Note N2 on complex arguments |
| 7 | **Run gate:** §12's 2L = 1.0986 certificate (~1.8 CPU-h) and §10.5's plans A/B (Ω₀ = 200/400, 1–8 CPU-h) | **SOUND ENOUGH TO RUN**, under the conditions in §4 |

No RH-facing claim. Nothing left the team.

## 1. §10.3 and §10.4, re-derived

- **Step (1).** At 2L < log 3 only n = 2 enters. H_f(x) = (1/2π)∫|F_f|²cos(tx) and c₂ = √2 log 2, so σ₁ = A − √2 log 2·cos(t log 2)
  exactly ✓. For t ≥ 100: σ₁ ≥ log(100/2π) − 0.01 − 0.98026 = 1.777 > β₀, so Q ≥ R₁ ✓.
- **Pole entries.** F_j(±i/2) = √(2L(2j+1))(−i)^j j_j(±iL/2), giving p_j·{1, (−1)^j}. So the entry is 2(−1)^j p_jp_k for the same
  parity ✓. The parity sign (−1)^{(k−j)/2} and the even-integrand halving (1/π)∫₀^{Ω₀} are right ✓.
- **Step (3).**
  - Taylor: ‖(I − P_N)e_t‖ ≤ √(2L)(|t|L)^N/N! ✓.
  - Complement: ν = (Ω₀/π)2L((Ω₀L)^N/N!)² ✓.
  - Cross term: by Cauchy–Schwarz and Plancherel, M_σ√ν ✓. The pole cross term is 2√(2L)e^{L/2}π₀ ✓.
  - Two-block λ ≥ ((ℓ + a) − √((a − ℓ)² + 4b₀²))/2 ✓. This is the exact 2×2 bound, the same as Liu's (ℓ − ε)(a − ε) > b₀².
- **M_σ.** A is increasing on t ≥ 0, since dA/dt = −½Im ψ'(¼ + it/2) > 0. The script computes M_σ rigorously in Arb as
  max(|A(0)| + c₂ + β₀, A(Ω₀) + c₂).upper() = 6.414941… (m2z_fullclass.py:113–117) ✓.
  - **N1.** The memo's prose "M_σ ≤ 6.4149" understates the true value 6.41494156 by 4e−5. The code is right. Fix the prose, which
    has no numerical effect.
- **§10.4.**
  - λ_min of an affine Hermitian family is concave ✓.
  - The tangent at v₁ (x cos θ + y sin θ = log 2) meets x = log 2 at y = log 2·tan(θ/2), so the arc lies in the triangle v₀v₁v₂ ✓.
    Hence min over the vertices bounds the whole arc ✓.
  - The remainder ‖R_φ‖ ≤ ρ (Lemma T1, REVIEW_X2 PASS) enters the complement and the cross block ✓.
  - ρ = 2√2·0.693147·sin(7e−6) = 1.3724e−5. That gives ℓ(a − ρ) = 3.728977e−9·0.0624863 = 2.3301e−10 and
    (b₀ + ρ)² = (2.73e−7 + 1.3724e−5)² = 1.9591e−10 ✓.
- **N3 (psd scaling).** The certified integer matrix is round(M·2^s) − ⌈(c + e)2^s⌉I. Its rounding contributes up to n·2^{−s−1}:
  80·2^{−101} ≈ 3e−29 at s = 100, and 160·2^{−65} ≈ 4e−18 at s = 64. Confirm that e includes it, or subtract it from the stated ℓ.
  Either way it is immaterial: 4e−18 against ℓ = 3.7e−9.

## 2. The rigorous integrator's analyticity check (X2's first ask): correct

`f(t, analytic)` returns NaN unless **Re(Lt) > 0 and |Im t| < ½ hold certainly** (Arb comparisons on the box). On that set:
- ½[ψ(¼ + it/2) + ψ(¼ − it/2)] is analytic, since its poles are at t = ±i(2m + ½), with |Im t| ≥ ½ ✓;
- cos(t log 2) is entire ✓;
- the principal-branch √(π/(2z)) and J_{n+½}(z) are each analytic on Re z > 0 ✓. (Their product is entire, but the factors are not;
  declaring non-analyticity off Re z > 0 is the right, conservative choice.)

**Using the analytic continuation (ψ(·) + ψ(conj ·))/2 instead of `.real` is essential, and it is done** ✓. On the real
sub-intervals of [10⁻²⁰, Ω₀], direct (non-analytic) evaluation is on real t > 0, where the formula is valid ✓.

The [0, 10⁻²⁰] padding a₀·7.42·√(2L(2j+1))√(2L(2k+1)) is valid: |j_n| ≤ 1 on ℝ, and |σ₁ − β₀| = 6.4149 ≤ 7.42 there ✓.

Envelope sanity (bb, mpmath dps 30): min over t ∈ [3.75, 203.7] of A(t) − (log(t/2π) − 1/t) is 0.0049 > 0. This is consistent with Liu
A.1, which is proved.

## 3. §12's tail lemma (PASS; N2)

- 2(−i)ⁿj_n(x) = ∫_{−1}^{1}P_n(s)e^{−ixs}ds ✓.
- Rodrigues plus n integrations by parts (the boundary terms vanish) give |·| ≤ (xⁿ/(2ⁿn!))∫(1 − s²)ⁿds
  = (xⁿ/(2ⁿn!))·2^{2n+1}(n!)²/(2n+1)! = 2xⁿ/(2n+1)!! ✓.
- Through the plane-wave expansion, ‖(I − P_N)e_t‖² = 2LΣ_{n≥N}|j_n(tL)|², so N ≳ e·LΩ₀/2 suffices ✓.
- **N2.** As stated, the lemma is for real x > 0. If X2BOUND = rod is also used for the **pole** evaluations at t = ±i/2, use the
  complex form with the factor e^{|Im z|}, i.e. e^{L/2} (Liu A.2 states it that way). Or keep the Taylor bound π₀ for the pole terms,
  which is valid. The rod implementation itself is not yet in a certificate, so review it when it is.

## 4. Run gate: SOUND ENOUGH TO RUN

The method is sound:
- Liu's normalization and envelope are confirmed at source;
- the integrand analyticity is correct;
- the Weyl-route integer psd is sound;
- the two-block step and the concavity triangle are sound;
- the tail lemma is proved.

Conditions:
1. **Window arithmetic at 2L = 1.0986.** With L = 0.5493, 2L = 1.0986 < log 3 = 1.098612…, so n = 3 is still excluded and σ₁ stays a
   single cosine. The margin is 1.2e−5. Keep X2L = "0.5493" exact. **Any L ≥ log 3/2 = 0.5493061 would admit n = 3 and invalidate
   step (1).** Assert 2L < log 3 in the script.
2. **Precision.** Use 256 bits, or mixed 128/256, as planned. 128-bit acb.integral at high orders returns valid but useless balls
   (radius 8.6e81). That is an efficiency issue, not a soundness one.
3. **Tails.** The rod bound applies to real arguments. For the pole terms use the complex form or π₀ (N2).
4. **psd rounding.** Include the n·2^{−s−1} term in e (N3).
5. **Plans A/B** (300×300 and up) need Telperion `psd` to read its matrix from a file, past ARG_MAX. That is a tooling change for the
   lead or the Telperion owner, not a soundness issue.

Expected outcomes, as X2 states them: θ*(2L = 1.0986) ≥ 6e−6 on the full class, and §10.5's factor 2.6 narrowed.

## 5. Notes

- **§10.1.** The tails η_tot ≤ 1.95e−60 come from X1's x1_tails.py, with λ_max(P_{0.735}) ≤ 1.6740 by X1's PROVED chain bound
  (0.6931 + 0.6343 + 0.3466) ✓. The T_op = 40 choice is fine (Ω(40) = 1.851 > 1.6741; Ω increasing).
- **§10.10's "not established" list** is accurate. Item 2 (the analyticity reporting) is now reviewed (§2). Item 1 (Liu's
  normalization and A.1) is now read at source.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.

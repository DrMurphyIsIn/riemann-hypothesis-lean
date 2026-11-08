# RK-2 track A0 (theory): the certification law, the height-0 detection law, and the gap between them

Agent A0, 2026-11-06. Same-session AI work; reviewed by bb: PASS (CONFIRMED), REVIEW_RK2_A0 da87f008 (status updated by the lead). NOT an operator read-back. **conjecture1_proved = False.
Nothing here is progress on RH or on GRH, and nothing excludes any zero.**

**Revision 3** applies bb's R-1..R-3 (REVIEW_RK2_A0 7f4bffca, PASS CONFIRMED on the maths).
- R-1: Lemma D5's proof step is fixed.
- R-2: every gap statement is scoped to Theorem D's SUFFICIENT law.
- R-3: Corollary O′ is restricted to D with no small prime factor.
The pre-edit copy is MEMO_47ce3a25.md. No number changed.
**Revision 2 (after the report).** It folds in KT-RK2 v1.1, IN FORCE (bb REVIEW_RK2_KT aca381b7: Q1, K-1..K-3), per
PREREG_AMEND2 ce50687a, and adds the F_t counterfeit (§6.6). The pre-edit copy is MEMO_4faf0c5c.md. No earlier number changed.

Binding: RULES.md; PLAN.md §4 (KT-RK2 v1.1, IN FORCE; PLAN on disk 7dba0289); PREREG_LEAD.md 3dbdc01d; **PREREG.md 85353850**
(13:44:53, md5 sent to the lead first); **PREREG_AMEND1.md aaab653a** (feasibility of FC3–FC5 only, md5 sent before those runs).
Inputs: W1C_memo c810a8ca + REVIEW_W1C (Theorem A, A′, density step 2.2); Y1/memo.md §2 (C1)–(C9); rk1/MEMO.md read as 0ed07669,
re-checked as **1a52a816** (certified table unchanged; anchors below are to 1a52a816); CORE 066f9c35; KT_INDEX 9859ad51.

Labels: PROVED (argued here, unaudited) · CITED-READ (read at source this session) · CITED-RECORD (file:line) · CERTIFIED
(python-flint 0.9.0 Arb, every inequality on ball ends) · COMPUTED (float or Arb mid, uncertified) · FROM MEMORY (never
load-bearing). Symbols: ℓ := log|D| (D < 0 fundamental), V_L = C_c^∞(−L, L), x := ηL, θ(x) := 1 − e^{−4x} − 4xe^{−2x}.

---

## 0. One screen

1. **Verdict: NO two-scale exclusion. A QUANTIFIED GAP between Theorem C and Theorem D's (sufficient, not sharp) detection law,
   proved and certified on a stated range (KT-RK2 "other outcomes"; early stop (b) RELATIVE TO Theorem D).** No OVERLAP was found
   anywhere, so the STOP rule never triggered.
   - Whether a SHARP detector meets the class ceiling is OPEN (§11.1). Both sit at e^L ≈ log|D|, so it is decided by O(1)
     constants.
2. **A0(a), Theorem C (PROVED + CERTIFIED).** For every fundamental D < 0, every L ∈ (0, 8] and every complex g ∈ L²[−L, L]:
   R_K(g) ≥ (ℓ − F(L))‖g‖², where
   F(L) = 2 log 2π + 2γ + 4 log 2 + 2(sinh L − L) + 2Λ̄(L).
   - Λ̄(L) ≥ λ_max(P^ζ_L) comes from a Schur test with weight cosh(v/2) and exact Arb Chebyshev prefix sums.
   - The theorem holds for every member of the class C (c(p^k) = (1 + ε_p^k) log p, ε_p ∈ {−1, 0, 1}), so it is D-uniform. It uses no
     χ-twisted cancellation.
   - Certified values: F(0+) = 7.60277, F(2) ≤ 29.99, F(4) ≤ 177.10, F(6) ≤ 1231.97, F(8) ≤ 9015.47.
   - On the grid, F(L) ≥ 3.0243 e^L everywhere, and F/e^L → 3.02 at L = 8.
   - **L_cert(D) = log ℓ − c_C, with c_C ∈ [1.107, 1.234] for ℓ ∈ [100, 9015]** (asymptote log 3). The law is vacuous for
     |D| < e^{7.603} ≈ 2003.
3. **A0(b), Theorem D (PROVED; constants CERTIFIED).** Let β = ½ + η be a real zero of L(s, χ_D), with 0 < η < ½. Take the test
   function g_η = sinh(ηv) on [−L, L].
   - **Iso_K version.** Under (Iso_K), R_K is indefinite on V_{L′} for every L′ > L whenever
     (sinh 2x − 2x)² > 8a cosh²x · Ξ_rest(a) for some a > ½, where
     Ξ_rest(a) = ½ℓ − log 2π + ψ(½+a) + 1/(½+a) + 1/(a−½) − 1/(a−η) − 1/(a+η).
     The only arithmetic input is Λ_K ≥ 0.
   - **Closed forms, uniform in η.** ηL_det ≤ max{2, ½ log(5.6989ℓ − 12.93)} and ≤ max{2, ½ log(4.2742ℓ + 0.582)}.
   - **Uniform lower bound (Lemma D5).** For ℓ > 4.84: L_det(D, η) ≥ η^{−1}·½ log(2ℓ − 9.6604) ≥ log(2ℓ − 9.6604).
   - **Far field, Theorem D′.** (Iso_K) is replaced by "no off-line non-real zero below height h". Above h, the far field is paid by
     the explicit zero count of **Hasanalizade–Shen–Wong, arXiv:2102.04663v3, Cor. 1.2** (CITED-READ).
     - The threshold h₀ needed is 3.0–7.4·ℓ at η = 0.49, and 4.7–8.2·ℓ at η = 0.45.
     - ζ's own off-line zeros are excluded below 3·10¹² by the record (Reach).
4. **A0(c), the comparison (CERTIFIED on the stated range).**
   - **Theorem G (the gap between Theorem C and Theorem D's law).** For every η ∈ (0, ½) and every ℓ ≤ 9015.47 (|D| ≤ e^{9015}):
     L_det(D, η) − L_cert(D) ≥ **1.7998**, and
     ≥ 1.784 if L_cert is read continuously between grid points.
   - Closed form for ℓ ≥ 7.603: L_det − L_cert ≥ log(6.0487 − 29.22/ℓ).
   - Leading terms. L_cert ~ log log|D| with coefficient 1. L_det ~ (2η)^{−1} log log|D|.
     - The leading terms coincide only as η → ½, the Siegel case. There the gap is log(c_det·c_cert) = log(2·3) = log 6 + o(1).
     - For fixed η < ½ the gap grows like ((2η)^{−1} − 1)·log log|D|.
5. **Class ceiling, Theorem O (PROVED + CERTIFIED): early stop (a), first half.**
   - Two members of C are indefinite on V_{L′} (L′ > L) whenever ℓ < G(L):
     - all-inert (ε ≡ −1), with an odd witness;
     - all-split (ε ≡ 1), with an even witness.
   - G/e^L → 0.996 (inert) and 1.005 (split) at L = 8.
   - Hence **no law valid on all of C can certify beyond L_ceil(ℓ) = log ℓ + c_O, with c_O ∈ [−0.27, 0.14]** (ℓ ≤ 2995).
     Theorem C is therefore within about 1.1–1.5 of the best possible class-uniform law.
   - **Theorem D's sufficient detection law sits above the ceiling: L_det − L_ceil ≥ 0.627** on ℓ ∈ [7.6, 2995], with
     asymptote log 2.
   - Corollary O′: positivity beyond the ceiling at D forces a non-inert prime p ≤ e^{2L′} ≈ (c log|D|)². Ramified primes count as
     non-inert, so this is trivial when D has a prime factor ≤ e^{2L′}.
   - For D with no small prime factor (e.g. prime |D|), it is a least-SPLIT-prime bound ≲ (c log|D|)², an Ankeny-scale
     statement. For such D, an input that beats the ceiling is GRH-strength information about χ_D.
   - The "every such input is circular" half is NOT claimed as a theorem (§5.3).
6. **Controls.** All registered controls ran.
   - **FC2 (sharp): PASS.** F ≥ G at every common grid L.
   - **FC4 (sharp, planted real zero): PASS.**
     - The T-D inequality R_K(g_η) ≤ bound held in 57/57 Arb checks, with R/B between 0.0014 and 0.29.
     - The planted object was refused (R < 0) at 1.001·L_det in 19/19 feasible cells.
     - Its true crossing satisfies L_pl/L_det ∈ [0.23, 0.74].
   - **FC1: PASS, but VACUOUS** (registered as weak).
   - **FC3: PASS, weak.** EP5's L_det is 4.87 ≥ 1.45. DH's L_det is 6.14. Both objects violate (Iso).
   - **FC5: PASS** (8/8).
   - **F_t counterfeit (KT item 5, bb K-2; AMEND2): PASS** at σ₀ = 0.8 and 0.95.
     - F_t = (1 − t)Z_{x²+5y²} + tZ_{2x²+2xy+3y²} has a real zero planted at σ₀ (Arb sign change).
     - Certification REFUSES it at the Euler-product input: 36 class-C violations on n ≤ 100, e.g. c_t(6) = 0.526 ≠ 0.
     - Detection FIRES: R_{F_t}(g_η) = −241.8 and −105.3 at 1.001·L_det^F (Arb).
   - Validation V1: the position-space archimedean formula agrees with the frequency side to 3e−7 (COMPUTED).
7. **Cost.** All Arb runs together took under 6 CPU-min (a0_law 25 s, a0_det about 40 s, a0_fc4 about 12 s wall on 3 workers, a0_ft about 2 min,
   a0_fc3 about 30 s), far inside the 6 CPU-h budget. Outputs total 200 KB. No process is left running.

---

## 1. Setting (CITED-RECORD rk1/MEMO.md 1a52a816 §2.1, :134–152)

- **The form.** R_K(g) = ĥ(i/2) + ĥ(−i/2) + (1/2π)∫|ĝ|²Ω_K − ⟨P^K_L g, g⟩, where
  - Ω_K(t) = ℓ − 2 log 2π + 2 Re ψ(½ + it);
  - P^K_L = Σ_{log n ≤ 2L} Λ_K(n) n^{−1/2}(τ_{log n} + τ_{−log n}), compressed to L²[−L, L];
  - ĝ(z) = ∫g e^{−izv}, ĥ(z) = ĝ(z)·conj ĝ(z̄), and ‖g‖² = (1/2π)∫|ĝ|² = ∫|g|².
- **The class C.** For c ∈ C, R_c is the same form with c(n) in place of Λ_K(n). R_K = R_{c_D} with ε_p = χ_D(p).
- **Weil's explicit formula** (CITED-RECORD rk1 :149; Weil 1952). R_K(g) = Σ_ρ m_ρ ĥ(z_ρ), with z_ρ = (ρ − ½)/i and ρ running over
  the nontrivial zeros of ζ_K = ζ·L(·, χ_D). It holds for g ∈ V_L, and by W1C 2.2 (bb ✓) for g of bounded variation supported in
  [−L, L].
- **Archimedean term in position space (PROVED; used by the evaluator).**
  - Gauss's formula gives Re ψ(½ + iτ) = ψ(½) + ∫_0^∞ e^{−t/2}(1 − cos τt)/(1 − e^{−t}) dt. The integrand is ≥ 0, so Tonelli gives,
    for real g with autocorrelation C(t) = ∫g(v)g(v + t)dv:
    (1/2π)∫|ĝ|²·2Re ψ(½ + iτ)dτ = 2ψ(½)C(0) + 2∫_0^{2L}(C(0) − C(t))/(2 sinh(t/2)) dt − 2C(0) log tanh(L/2).
  - The last term is ∫_{2L}^∞ dt/(2 sinh(t/2)) = −log tanh(L/2), since C = 0 beyond 2L.
  - V1 (COMPUTED, a0_v1_arch.out 903becba): matches the frequency-side mpmath integral to ≤ 3e−7 relative at three
    (η, L, parity) points; the residual is the frequency side's truncation.

## 2. A0(a): the certification law (Theorem C)

**Lemma C1 (parity and pole; PROVED).**
- R_c(g) = R_c(g_e) + R_c(g_o) for complex g. This is the Y1 parity remark (CITED-RECORD Y1 §2):
  - Ω_K is even;
  - P^c commutes with v ↦ −v;
  - the pole term equals 2|E|² − 2|O|², with E = ∫g_e cosh(v/2) and O = ∫g_o sinh(v/2).
- By Cauchy–Schwarz, |O|² ≤ ‖g_o‖²∫_{−L}^{L}sinh²(v/2)dv = (sinh L − L)‖g_o‖².

**Lemma C2 (density; CITED-RECORD).** Ω_K is increasing in |t| (rk1 :215, PROVED there). Hence
(1/2π)∫|ĝ|²Ω_K ≥ Ω_K(0)‖g‖², with Ω_K(0) = ℓ − 2 log 2π − 2γ − 4 log 2.

**Lemma C3 (prime operator; PROVED, values CERTIFIED).**
- **Domination.** For c ∈ C, 0 ≤ c(n) ≤ 2Λ(n). So |⟨P^c g, g⟩| ≤ ⟨P^c|g|, |g|⟩ ≤ 2⟨P^ζ|g|, |g|⟩ ≤ 2λ_max(P^ζ_L)‖g‖².
- **The Schur test with weight w(v) = cosh(v/2)**, for the nonnegative symmetric measure kernel, gives
  λ_max ≤ sup_v (P^ζ w)(v)/w(v). Using n^{−1/2}cosh((v ± log n)/2) = ½(e^{±v/2} + e^{∓v/2}/n), this is
  (P^ζ w)(v)/w(v) = [u·A(v) + B(v)]/(u + 1), where
  - u = e^v;
  - A(v) = ψ(e^{L−v}) + ψ₁(e^{L+v}) and B(v) = ψ₁(e^{L−v}) + ψ(e^{L+v});
  - ψ(y) = Σ_{n≤y}Λ(n) and ψ₁(y) = Σ_{n≤y}Λ(n)/n.
- **Rigorous sup over v.** On a cell [v_j, v_{j+1}], A and B are bounded by monotonicity at the cell ends, and
  u ↦ (Āu + B̄)/(u + 1) is monotone. So the sup is at a cell end: M = 1024 cells, prefix sums exact in Arb to n ≤ e^{16}.
- **Monotone in L.** For g ∈ L²[−L, L], ⟨P_{L″}g, g⟩ = ⟨P_L g, g⟩ for L″ ≥ L.

**Theorem C (PROVED; F CERTIFIED on the grid L_i = i/64, i ≤ 512).**
- **Statement.** For every fundamental D < 0, c ∈ C, L ≤ L_i and complex g ∈ L²[−L, L]:
  R_c(g) ≥ (ℓ − F(L_i))‖g‖², with F(L_i) = 2 log 2π + 2γ + 4 log 2 + 2(sinh L_i − L_i) + 2Λ̄(L_i).
- **Proof.** Lemmas C1–C3, applied per parity. The even sector drops its pole term, which is ≥ 0. ∎
- **The law.** L_cert(D) := max{L_i : F(L_i) ≤ ℓ}, and 0 if there is none. It certifies R_K ≥ 0 on V_L for every L ≤ L_cert(D).

| L | Λ̄(L) (Arb) | Λ̄/e^L | F(L) (upper) | F/e^L |
|---|---|---|---|---|
| 1 | 2.760366 | 1.016 | 13.474 | 4.957 |
| 2 | 9.565463 | 1.295 | 29.987 | 4.058 |
| 3 | 24.48135 | 1.219 | 70.601 | 3.515 |
| 4 | 61.46040 | 1.126 | 177.103 | 3.244 |
| 5 | 157.5151 | 1.061 | 461.039 | 3.107 |
| 6 | 416.4692 | 1.032 | 1231.968 | 3.054 |
| 7 | 1120.737 | 1.022 | 3331.709 | 3.038 |
| 8 | 3021.455 | 1.014 | 9015.471 | 3.024 |

- F is nondecreasing on the grid (checked).
- min over the grid of F/e^L = 3.0244, at L = 8 (a0_post.out).
- c_C = log ℓ − L_cert ∈ [1.107, 1.234] for ℓ ∈ [100, 9015].
- **Asymptote.** With ψ(y) ~ y and ψ₁(y) ~ log y, Λ̄ = e^L + O(L), so F = (1 + 2)e^L + O(L), i.e. L_cert = log ℓ − log 3 + o(1).
  This is COMPUTED trend only. Beyond L = 8 it would need an explicit Chebyshev bound, which is not used, so the theorem's range
  is ℓ ≤ F(8).
- **KT item 3.** The inputs are 0 ≤ Λ_K ≤ 2Λ and rational-prime Chebyshev sums. No χ-twisted sum appears.

## 3. A0(b): the detection law at height 0 (Theorems D, D′)

**Lemma D1 (PROVED).** For g_η = sinh(ηv)·1_[−L,L]:
- **On the real line.** For real u, ĝ(u) = 2i[u sinh x cos uL − η cosh x sin uL]/(u² + η²). Hence (Cauchy–Schwarz, as W1C Lemma 1.2)
  |ĝ(u)|² ≤ 4cosh²x/(u² + η²) ≤ (4cosh²x·a²/η²)/(u² + a²) for a ≥ η.
- **At ±iη.** ĝ(±iη) = ±C(0), with C(0) = (sinh 2x − 2x)/(2η). The pair ρ = ½ ± η (z = ∓iη) therefore contributes
  ĥ(iη) + ĥ(−iη) = −2C(0)².
- **Other real zeros.** Another real pair ½ ± η′ contributes −2(∫sinh(ηv)sinh(η′v))² ≤ 0.
- **Off-line zeros.** For w = γ − iη_ρ with |γ| > 0, |ĝ(w)| ≤ 2cosh((η + |η_ρ|)L)/|γ|. (Write ĝ(w) = ½[I(η − η_ρ − iγ) −
  I(−η − η_ρ − iγ)], with I(α) = 2 sinh(αL)/α and |sinh(αL)| ≤ cosh(Re α·L).)

**Lemma D2 (Hadamard without a constant; PROVED from CITED-READ inputs).**
- **Input.** ξ_K(s) = s(s − 1)|D|^{s/2}Γ_ℂ(s)ζ_K(s) is entire of order 1 with ξ_K(s) = ξ_K(1 − s). This is HSW p. 3, (2.1)–(2.2): for
  r₁ = 0, r₂ = 1 their γ_K equals Γ_ℂ(s) = 2(2π)^{−s}Γ(s) exactly.
- **Claim.** For real σ > 1: ξ_K′/ξ_K(σ) = Σ_ρ 1/(σ − ρ), with conjugate pairs grouped.
- **Proof.**
  - Hadamard gives ξ′/ξ = B + Σ(1/(s − ρ) + 1/ρ).
  - ξ is real on ℝ, so the zeros come in conjugate pairs. The paired sums Σ[1/(σ − ρ) + 1/(σ − ρ̄)] = Σ2(σ − β)/((σ − β)² + γ²) and
    Σ 2β/|ρ|² converge absolutely (Σ|ρ|^{−2} < ∞). So ξ′/ξ(s) = B′ + Σ_ρ 1/(s − ρ) on ℝ.
  - The FE gives ξ′/ξ(s) = −ξ′/ξ(1 − s). The map ρ ↦ 1 − ρ permutes the zeros and conjugate pairs, so
    Σ_ρ 1/(1 − s − ρ) = −Σ_ρ 1/(s − ρ). Hence B′ = 0. ∎
- **Positivity.** Every zero has Re ρ ∈ [0, 1], since the Euler product is absolutely convergent in Re s > 1 and the FE applies.
  So each weight Re 1/(σ − ρ) = (a − η_ρ)/((a − η_ρ)² + γ²) is > 0 for a = σ − ½ > ½.

**Lemma D3 (PROVED).** Ξ_K(a) := ξ_K′/ξ_K(½ + a) = 1/σ + 1/(σ − 1) + ½ℓ − log 2π + ψ(σ) − Σ Λ_K(n)n^{−σ} ≤ Ξ̄_K(a), where Ξ̄_K is
the same expression without the last sum. This uses only Λ_K ≥ 0: no χ-cancellation (KT item 3).

**Lemma D4 (PROVED).** (sinh 2x − 2x)/cosh x is increasing. Its derivative has numerator 2 sinh²x cosh x + 2x sinh x > 0. So
x*(K) := the root of (sinh 2x − 2x)² = K cosh²x is unique and increasing in K, and the inequality holds for every x > x*.

**Theorem D (PROVED).**
- **Hypothesis (Iso_K).** No non-real zero of ζ_K lies off the critical line. Other real zeros and multiplicities are allowed.
- **Statement.** For every a > ½:
  R_K(g_η) ≤ η^{−2}[−½(sinh 2x − 2x)² + 4a cosh²x·Ξ_rest(a)], with Ξ_rest(a) = Ξ̄_K(a) − 1/(a − η) − 1/(a + η).
- **Conclusion.** Hence if x > x*(8aΞ_rest(a)), R_K is indefinite on V_{L′} for every L′ > L, by the density step (CITED-RECORD
  W1C 2.2).
- **The law.** L_det(D, η) := inf_{a>½} x*(8aΞ_rest(a))/η.
- **Proof.**
  - Zero side: target −2C(0)², other real zeros ≤ 0, on-line zeros as below.
  - The on-line sum is ≤ (4a cosh²x/η²)·Σ_on Re 1/(σ − ρ).
  - That sum is ≤ Ξ_K(a) minus the target's weights 1/(a ∓ η), because every other weight is ≥ 0 (Lemma D2).
  - Lemma D3 then gives Ξ_rest. ∎

**Corollary D0 (PROVED).** If Ξ_rest(a) < 0 for some a > ½, then L(½ + η, χ_D) ≠ 0, because the on-line sum is ≥ 0. This is the
classical explicit real-zero-free statement. Example: at ℓ = 3 it excludes η ≥ 0.45 (a0_det.out). It is a known type of result,
recorded only because a2's per-field comparison must not count it as new.

**Lemma D5 (PROVED; the uniform-in-η lower bound used in §4).**
- The two brackets [1/(a − ½) − 1/(a − η)] ≥ 0 and [1/(a + ½) − 1/(a + η)] < 0 have a nonnegative SUM (bb R-1):
  (½ − η)[1/((a − ½)(a − η)) − 1/((a + ½)(a + η))] ≥ 0, because (a − ½)(a − η) < (a + ½)(a + η).
  So Ξ_rest(a) ≥ ½ℓ − log 2π + ψ(½ + a).
- h(a) := 8a(½ℓ − log 2π + ψ(½ + a)) is increasing for a ≥ ½ once ℓ > 4.84, since h′ ≥ 8(½ℓ − log 2π + ψ(1)) > 0.
- So 8aΞ_rest ≥ h(½) = 2ℓ − 4 log 2π − 4γ = 2ℓ − 9.66037 (CERTIFIED).
- Then L_det ≥ x*(2ℓ − 9.66037)/η ≥ 2x*(2ℓ − 9.66037). Moreover x*(K) > ½ log K, since at x = ½ log K the left side is < K²/4 and the
  right side is ≥ K²/4.
- Hence **L_det(D, η) ≥ η^{−1}·½ log(2ℓ − 9.6604) ≥ log(2ℓ − 9.6604)** for every η ∈ (0, ½).

**Lemma D6 (closed forms; PROVED, constants CERTIFIED in a0_det.out ee70c932).**
- For x ≥ 2, use θ(x) ≥ θ(2), θ(2)² = 0.727846880643, cosh²x ≤ ¼e^{2x}(1 + e^{−4})², and −1/(a − η) − 1/(a + η) ≤ −2/a.
- Then (∗_K) follows from e^{2x} > 4(1 + e^{−4})²θ(2)^{−2}·a·(ℓ + 2c(a)), with c(a) = −log 2π + ψ(½ + a) + 1/(½ + a) + 1/(a − ½) − 2/a:
  - **a = 1:** ηL ≥ max{2, ½ log(5.69882ℓ − 12.9331)};
  - **a = ¾:** ηL ≥ max{2, ½ log(4.27412ℓ + 0.58131)};
  - **a = 0.6:** ηL ≥ max{2, ½ log(3.41930ℓ + 36.342)}.
- Asymptotically, ηL_det = ½ log(4aℓ/θ²) + o(1), which tends to ½ log(2ℓ) as η → ½ and a → ½.

**Theorem D′ (far field; PROVED, with the CITED-READ count).**
- **Hypothesis (F_h), h ≥ 1.** Every non-real off-line zero ρ of ζ_K has |γ_ρ| ≥ h. For ζ's factor this holds for every
  h ≤ 3·10¹² (CITED-RECORD CORE (Reach) :101–102), so it is a hypothesis on L(s, χ_D) only.
- **The extra term.** Those zeros add at most 4cosh²((η + ½)L)·S_far (Lemma D1, |η_ρ| ≤ ½). Their Ξ-weights are positive, so
  Ξ_rest still bounds the on-line sum.
- **The count.** By HSW Cor. 1.2 (T ≥ 1, n_K = 2, d_K = |D|):
  N_K(T) ≤ (T/π)(ℓ + 2 log T − 2 log 2πe) + 0.228(ℓ + 2 log T) + 50.736.
  Integrating by parts, S_far ≤ 2∫_h^∞N_K(t)t^{−3}dt ≤
  S̄(h) := (2/(πh))(ℓ − 2 log 2π + 2 log h) + (0.228(ℓ + 2 log h + 1) + 50.736)/h².
- **Statement.** R_K is indefinite on V_{L′}, L′ > L, if (sinh 2x − 2x)² > 8a cosh²x Ξ_rest(a) + 8η²cosh²((η + ½)L)·S̄(h).
- **Variant.** Under the W1C-type displacement hypothesis |η_ρ| ≤ η, cosh((η + ½)L) becomes cosh 2x.
- **Label caveat.** HSW's constants come from a Maple numerical computation, not interval arithmetic (HSW p. 2, read). So this step
  is CITED-READ, not CERTIFIED.

**Certified law values** (a0_det.out; upper ends; a optimised on [0.51, 3]). A value of 0 means Corollary D0 already excludes the
zero.

| ℓ | η = 0.1 | 0.3 | 0.45 | 0.49 | 0.499 | log(2ℓ) |
|---|---|---|---|---|---|---|
| 3.00 | 11.199 | 3.265 | (excluded) | (excluded) | (excluded) | 1.792 |
| 7.60 | 17.720 | 5.796 | 3.657 | 3.161 | 2.922 | 2.721 |
| 18.42 | 21.458 | 7.080 | 4.578 | 4.067 | 3.870 | 3.607 |
| 100 | 28.334 | 9.416 | 6.209 | 5.624 | 5.447 | 5.298 |
| 1000 | 38.641 | 12.875 | 8.567 | 7.840 | 7.665 | 7.601 |
| 9015 | 49.213 | 16.404 | 10.933 | 10.033 | 9.843 | 9.800 |

**Far-field threshold h₀** (a0_det.out; half the target pays the on-line zeros, half pays those above h₀):

| ℓ | η = 0.49 | η = 0.45 | η = 0.3 |
|---|---|---|---|
| 7.6 | 56.2 (7.4ℓ) | 62.4 (8.2ℓ) | 279 (37ℓ) |
| 27.63 | 107.0 (3.9ℓ) | 142.7 (5.2ℓ) | 1258 (46ℓ) |
| 1000 | 2962 (3.0ℓ) | 5371 (5.4ℓ) | 2.6e5 (261ℓ) |

**Reading.**
- For the Siegel case (η near ½), the honest hypothesis is GRH for L(s, χ_D) below height about 3–7 log|D|, except the planted real
  pair. Everything above that is paid by the count.
- For small η the cosh((η + ½)L) factor blows the threshold up. There one must assume the displacement bound (variant) instead.
- bb's R2 split (absorb near-line zeros with |η_ρ| ≲ 1/L into Ξ, at a cost of e^{2|η_ρ|L}) is OPEN (§11).

## 4. A0(c): the comparison (Theorem G)

**Window convention** (KT-RK2 Q1): L is the half-support of g. Throughout, V_L = C_c^∞(−L, L) and g lives on [−L, L].

**A2a and A2b, read on A0's theorems (the A track's A2 proper is separate).**
- **A2a (coefficients of log log|D|).** L_cert has coefficient 1, and so does L_ceil (Theorems C and O). L_det has coefficient
  1/(2η) (Lemma D5, Lemma D6). For fixed η < ½ the gap therefore grows like ((2η)^{−1} − 1)·log log|D|.
- **A2b (the O(1) constants, Siegel regime η → ½).** c_cert = 3, c_ceil ≈ 1 and c_det = 2, so the gap tends to log 6
  (to log 2 against the ceiling).
  - bb's heuristic L_cert ≈ log log|D| − log 5 is the weight-1 Schur value: the pole gives 1 and the all-split prime norm 2·2.
  - Weight cosh(v/2) lowers the prime part to 2·(1 + o(1)), which gives log 3. This is CERTIFIED: F/e^L = 3.024 at L = 8.
  - An overlap in this regime would have been a presumptive error (STOP); none occurred.

**Theorem G (PROVED from Theorems C and D and Lemma D5; CERTIFIED on the grid). The gap between Theorem C and Theorem D's law.**
- **Scope.** L_det here is Theorem D's SUFFICIENT law, not the true detection threshold: FC4's true crossings are at
  0.23–0.74·L_det.
- **Statement.** For every fundamental D < 0 with ℓ ≤ F(8) = 9015.47 and every η ∈ (0, ½): L_det(D, η) − L_cert(D) ≥ 1.79977.
- **Unconditional.** The theorem uses Lemma D5's lower bound on the law value, which needs no hypothesis on zeros.
- **Method.** On an ℓ-grid with ratio 1.002, the lower side uses Lemma D5's 2x*(2ℓ − 9.66) at the left end, and the upper side uses
  L_cert at the right end. Both are monotone.
- **Continuous reading.** If L_cert is read continuously between grid points, subtract 1/64: the gap is ≥ 1.784.
- **Small ℓ.** For ℓ < 7.6028, Theorem C certifies nothing (F > ℓ), so there is no overlap.
- **Closed form.** By F(L_i) ≥ 3.0243e^{L_i} and Lemma D5: L_det − L_cert ≥ log(6.0487 − 29.22/ℓ) > 0 for ℓ ≥ 7.6.

| ℓ | 7.60 | 13.85 | 34.03 | 112.8 | 505 | 1241 | 7493 |
|---|---|---|---|---|---|---|---|
| L_det ≥ (Lemma D5) | 2.732 | 3.451 | 4.335 | 5.477 | 6.937 | 7.826 | 9.617 |
| L_cert ≤ | 0.344 | 1.047 | 2.141 | 3.516 | 5.078 | 6.000 | 7.813 |
| gap ≥ | 2.388 | 2.404 | 2.194 | 1.962 | 1.859 | 1.826 | 1.804 |
| class ceiling L_ceil ≤ | 2.0 | 2.5 | 3.5 | 4.75 | 6.25 | 7.1875 | — |

**Leading terms and constants.**
- e^{L_cert} ≈ ℓ/c_cert with c_cert = 3: one part pole, two parts the all-split prime norm.
- e^{L_ceil} ≈ ℓ/c_ceil with c_ceil ≈ 1. Certified on the range: c_O = L_ceil − log ℓ ∈ [−0.27, 0.14].
- e^{2ηL_det} ≈ c_det·ℓ with c_det = 4a/θ² → 2 (η, a → ½; θ → 1).
- So at η → ½ the gap is log(c_det·c_cert) + o(1) = log 6, against the ceiling log(c_det·c_ceil) = log 2.
- For fixed η < ½ the gap carries ((2η)^{−1} − 1) log ℓ.
- **What an overlap would take.**
  - In the Siegel case it needs c_det·c_cert < 1. Since c_cert ≥ c_ceil ≈ 1, it needs a detection law sharper than ours by a factor
    of about 2 in c_det, together with a certification law that beats the class ceiling.
  - Even then it would only exclude real zeros at that η. Excluding β ∈ (1 − δ, 1) for δ ≍ 1/log log|D| would exceed every known
    effective Siegel bound (FROM MEMORY; §8).

## 5. Theorem O: the class ceiling (early stop (a), first half)

**5.1 Theorem O (PROVED; CERTIFIED).**
- **Setting.** Let c₀ be the all-inert member, with c(p^{2k}) = 2 log p and c = 0 on odd powers, and witness g = sinh(ηv). Or let it
  be the all-split member, c = 2Λ, with witness cosh(ηv).
- **The bound.** R_{c₀}(g) = (ℓ − G)·C(0), where G = −Φ/C(0) is CERTIFIED: Φ is the D-free part, computed by the prime-side
  evaluator. So for ℓ < G_lo(L), R_{c₀} is indefinite on V_{L′} for every L′ > L. This is the density step on the prime side:
  pole and archimedean terms are continuous under BV-bounded mollification, and the prime sum is finite.
- **Consequence.** Any law whose hypotheses hold for every c ∈ C (class 𝓛_C, PREREG §3) certifies no L′ > L_ceil(ℓ).
- **Certified G** (a0_law.out): inert G/e^L = 0.678 (L = 2), 0.952 (5), 0.996 (8); split 1.310 (2), 1.056 (5), 1.005 (8). The
  maximum over η ∈ {0.35, …, 0.5} is used per L.
- **Comparison.** L_det − L_ceil ≥ 0.627 for ℓ ∈ [7.6, 2995] (minimum at ℓ = 78.3); asymptote log 2.
- **Early stop (b) for 𝓛_C, relative to Theorem D.** No class-uniform certification law, however sharp, overlaps Theorem D's
  detection law on the range.

**5.2 Corollary O′ (PROVED).**
- **Statement.** Suppose ℓ < G_lo^{inert}(L) and R_K ≥ 0 on V_{L′} for some L′ > L. Then some prime p with p^k ≤ e^{2L′} for an odd k
  (so p ≤ e^{2L′}) has χ_D(p) ≠ −1.
- **Scope (bb R-3).** χ_D(p) ≠ −1 includes ramified p | D, so O′ is trivially satisfied when D has a prime factor ≤ e^{2L′}.
  Its content is for D with no prime factor ≤ e^{2L′} (e.g. prime |D|), where it asserts a SPLIT prime p ≤ e^{2L′}.
- **Proof.** Otherwise Λ_K = c_inert on every n ≤ e^{2L′}, so R_K = R_inert on V_{L′}, which is indefinite. ∎
- **The same argument under GRH.** GRH for ζ_K gives R_K ≥ 0 on every V_L. For D with no prime factor ≤ e^{2L_ceil(ℓ)}, that gives a
  SPLIT prime ≤ e^{2L_ceil(ℓ)} ≈ (c·log|D|)².
  At ℓ = 100: L_ceil ≤ 4.75, so p ≤ e^{9.5}. This is the Ankeny/Bach scale (FROM MEMORY), and it is a consistency check on Theorem O.

**5.3 The "circular" half: NOT claimed.**
- By Corollary O′, for D with no small prime factor, any input that lets a law beat the ceiling at D must imply a least SPLIT
  prime ≤ e^{2L′}, i.e. at scale (log|D|)^{2}. For D with a small prime factor it implies nothing beyond that factor.
- As far as I recall, the known unconditional least-split-prime bounds are power-of-|D| (Linnik–Vinogradov |D|^{1/4+ε}), and the
  (log|D|)² bound is a GRH consequence (Ankeny). That is FROM MEMORY, not read here, and not load-bearing.
- So "every cancellation input strong enough is GRH-strength about χ_D" is supported by Corollary O′ as a NECESSARY condition only.
  It is not shown equivalent to the excluded zero-free region (KT1/KT39 equivalence is not established).

## 6. Controls (PREREG §2, AMEND1)

**FC1 (lead 6′(b)): PASS, VACUOUS as registered.**
- L_cert = 0 for D = −3, −4, −20, −23 (ℓ ≤ 3.14 < 7.6028, a0_post.out). It therefore sits below every rk1 cell
  (rk1 1a52a816 :43–48).
- **EP5.** EP5 fails the class-C hypothesis at the prime side: c(6) = log 36 ≠ 0 is not supported on prime powers, and c(9) = 6 log 3 >
  2Λ(9) (rk1 :288–291). With the |c|-generalisation the law is vacuous at ℓ = log 20 < 7.6. So L_cert ≤ L* holds trivially.
- **This control cannot fail for this law; it decides nothing** (ORTH-1 G-C lesson).

**FC2 (sharp): PASS.**
- F(L) ≥ G(L) at all 128 + 32 common grid points.
- The margin F/G (G = the larger of the inert and split values) is 2.9–3.0 for L ≥ 3 (for example F(3)/G(3) = 70.6/24.2,
  F(8)/G(8) = 9015/2995). It is the c_cert/c_ceil ratio.

**FC3 (lead's detection control): PASS (EP5), and DH not testable as registered.**
- **Method.** Height-γ₀ form with mirror term; Arb Ξ_F from calzoo, with the Cauchy derivative's aliasing bound ≤ 7e−21.
- **EP5** (0.932970 + 15.668250i): L_det = 4.868 at a = 2.5, which is ≥ the certified-positive window 1.45 (rk1 E2). PASS.
- **DH** (0.808517 + 85.699348i): L_det = 6.145 at a = 1.5.
  - **PREREG error (disclosed).** I registered "1.75 (DH, gate3 N ≤ 128)" as a certified-positive window. It is not one: gate3's
    +1.4e−32 is class-restricted to N ≤ 128 modes, and DH is REFUSED on V_{1.75} (rk1 :281, Y1).
  - No certified-positive full-window value for DH exists on record. So the registered failure mode (detection predicted below a
    certified-positive window) cannot be checked for DH.
  - L_det = 6.14 above the crossing (≤ 1.75) is allowed, since L_det is an upper bound.
- **Weak.** Both objects violate (Iso), so the law's hypotheses do not hold there.

**FC4 (sharp; planted real zero, KT item 5): PASS.** (a0_fc4.out 8c4a15db.)
- **Cells.** 19 of the 27 cells (9 fields × η ∈ {0.2, 0.3, 0.45}) ran. Eight were skipped by AMEND1's cost rule (planted
  L_det > 7.9): η = 0.2 at |D| ≥ 20 (7 cells), and η = 0.3 at |D| ≈ 10¹².
- **(i) The T-D inequality.** R_K(g_η) ≤ (4a cosh²x/η²)Ξ̄_K(a) held in all 57 Arb checks (3 L-values per cell).
  - R/B ∈ [0.0014, 0.29]. The bound is loose by 3.5× to 700×; the looseness grows as |D| shrinks.
  - A violation would have meant a derivation error, or a GRH violation for K at low height.
- **(ii) Planted-zero refusal.** R_K(g_η) − 2C(0)² < 0 at 1.001·L_det in 19/19 cells.
- **(iii) The planted object's first crossing (COMPUTED).** L_pl/L_det = 0.23–0.41 for |D| ≤ 163, and 0.59–0.74 for |D| ≥ 1003.
  - PREREG predicted [0.4, 1.0]: a PARTIAL MISS at small |D|. The law is conservative by up to 4× there.
  - Example: ℚ(√−23), η = 0.45: L_pl = 1.524, against L_det = 3.865.
- **R_K(g_η) ≥ 0 at every evaluated L** (and s_lo > 0 at 0.05·L_det), consistent with GRH for these K.

**FC5: PASS (8/8).** At L = L_cert:
- D = −100000007 (L_cert = 1.406): R_K(g)/‖g‖² ∈ [15.26, 17.61], above the floor ℓ − F = 0.466.
- D = −1000000000039 (L_cert = 1.891): R_K(g)/‖g‖² ∈ [21.34, 29.99], above the floor 0.056.
- The law is about 15–30 below the truth there, because the true fields are not the class-worst member.
- The ceiling-witness half is identically true by construction of G (AMEND1 §2), so it is not a test.

### 6.6 The F_t counterfeit (KT item 5, bb K-2; PREREG_AMEND2 §5; a0_ft.out 2581a0b0)

**Construction.** D = −20, with the two form classes Q₁ = x² + 5y² and Q₂ = 2x² + 2xy + 3y².
- Z₁ = ζL_{−20} + L_{−4}L_5 and Z₂ = ζL_{−20} − L_{−4}L_5, both evaluated in Arb via Hurwitz ζ.
- Validation: r_{Q₁} = A + B and r_{Q₂} = A − B for n ≤ 120, against direct enumeration of the representations.
- F_t = (1 − t)Z₁ + tZ₂ keeps the completed FE, the simple poles at 0 and 1, and Γ_ℂ.
- t is the affine solution of F_t(σ₀) = 0.

**Results.**

| σ₀ (η) | t (Arb) | sign change at σ₀ ∓ 10⁻⁶ | (P1) class-C violations, n ≤ 100 | c_t(6) | L_det^F | R_{F_t}(g_η) at 1.001·L_det | L_pl/L_det |
|---|---|---|---|---|---|---|---|
| 0.8 (0.3) | −12.10133509018 | +2.577e−5 / −2.577e−5 | 36 | 0.52617 | 4.9204 | −241.770 | 0.334 |
| 0.95 (0.45) | −42.86201658328 | +5.302e−4 / −5.302e−4 | 36 | 0.16154 | 3.2795 | −105.316 | 0.409 |

**Disclosure (bb, REVIEW_RK2_A0 ec66685f).** The planted values t = −12.10 and −42.86 lie outside [0, 1].
- F_t = (1 − t)Z₁ + tZ₂ = ζ_K + (1 − 2t)·L_{−4}L_5, i.e. ζ_K + 25.20·L_{−4}L_5 or ζ_K + 86.72·L_{−4}L_5.
- So F_t's Dirichlet coefficients a_t(n) = A(n) + (1 − 2t)B(n) are SIGNED. F_t differs from ζ_K in POSITIVITY as well as in the
  Euler product. Its refusal below therefore also shows at the sign (c_t(2) < 0), not only at the multiplicative structure
  (c_t(6) ≠ 0).
- A counterfeit with non-negative coefficients (t ∈ [0, 1], or x² + ky²) that isolates the Euler-product input is OPEN
  (not done here).

**(P1) PASS.** Certification refuses F_t at the Euler-product input (Lemma C3).
- c_t is signed: c_t(2) = −0.640 < 0.
- It is not supported on prime powers: c_t(6) ≠ 0.

**(P2) PASS.** Detection fires: R_{F_t}(g_η) < 0 is certified on the prime side.
- **Not Theorem D itself.** Theorem D's own Euler-product step (Lemma D3, −F′/F ≥ 0) also fails for F_t. So L_det^F uses the
  exact Arb value Ξ_F(a) = ξ_F′/ξ_F(½ + a), with a ≥ 1.84 so that every zero lies to the left (|F/a_t(1) − 1| < 1 for
  Re s ≥ 2.34).
- **(Iso) is not verified for F_t.** The certified negative value is a fact about F_t. The formula's L_det^F is only where it was
  evaluated.
- The true first crossing is 0.33–0.41·L_det^F (COMPUTED), inside the predicted [0.2, 1.0].

## 7. Calibration (KT-RK2 item 5)

**Closure rule (i)–(v)** (CORE :38–54), by inspection of each law's hypotheses (PROVED, trivial):

| object | Theorem C (cert) | Theorem D (detect) |
|---|---|---|
| DH, EP5/EPQ2 (no Euler product) | FAIL at the prime side: c ∉ C (c(6) ≠ 0; signed) | FAIL at Lemma D3: −F′/F(σ) is not a nonneg Dirichlet series |
| TW (FE / continuation) | FAIL at the explicit formula (Theorem RK's (C1) needs the FE) | FAIL at Lemma D2 (FE ⇒ B′ = 0) |
| G (single pole + Ramanujan) | FAIL at c ≤ 2Λ / pole count | FAIL at Lemma D2 (double poles) |
| N8 / ζ_A (real weights) | FAIL at c ∈ C | FAIL at Lemma D3 sign, where a weight < 0 |
| BDR-deletion, PT2 (no FE / support) | FAIL at support on rational prime powers | FAIL at Lemma D2 |

- **(ii) Quadratic ζ_K.** Both laws are consistent with the verified zeros. FC4 R_K ≥ 0 everywhere; Corollary D0 reproduces the
  known absence of large-η real zeros at small |D|.
- **(iii) Weng W.** Outside C (no Euler product), so neither law makes any claim. This is scope, not detection; neither law is an RH
  mechanism.
- **(iv), (v).** Not applicable: no Weng lift, no exchange rate claimed for W_T.

**Minimal pair** (track B's (ζ_{ℚ(√−5)}, EP5)):
- Theorem C applies to ζ_{ℚ(√−5)} (vacuously at ℓ = log 20) and refuses EP5 at the prime side.
- Theorem D's Ξ̄ step holds for ζ_{ℚ(√−5)} (Λ_K ≥ 0) and fails for EP5 (signed coefficients).
- Both fail EP5 at the prime side, as clause (vi) proposes.

**Planted-zero counterfeits.** There are two.
- FC4 (ζ_K plus a planted pair) is refused at L_det in 19/19 cells, with first crossing 0.23–0.74·L_det.
- bb's K-2 counterfeit F_t (§6.6), with the same FE, pole and Γ as ζ_{ℚ(√−5)}, is refused by certification at the
  Euler-product input. Detection fires on it.

**Beurling / BDR.**
- Generalised-prime systems are not supported on rational prime powers. So C does not contain them, and Theorem C is silent on them.
- Theorem D applies to any F with FE, Γ_ℂ, conductor and a nonnegative −F′/F. A Beurling system with such data and a real zero near 1
  would be detected at L_det. That is consistent: detection is not exclusion.

## 8. Known limits (KT item 6), KT60, (Derived sign lost)

- **KT60 declaration: outcome (α).** A0's laws conclude NOTHING about a hypothetical real zero β₁: the uniform law sits below
  Theorem D's sufficient detection law by ≥ 1.78. The sharp detector is OPEN. Via P* that is dead for RH (KT53(b)) as a Siegel mechanism, and it is recorded as an obstruction.
- **Deuring–Heilbronn (CORE :63).** Not used. Repulsion acts on real parts near 1. It would not supply (F_h), which is about heights
  below h₀.
- **Siegel's ineffectivity.** Both laws are effective, and no exclusion results, so the two are consistent.
  - An overlap at η = ½ − δ, uniform in D, would effectively exclude real zeros with 1 − β ≍ 1/log log|D|.
  - That is far beyond the effective bounds I recall (Goldfeld–Gross–Zagier gives h(D) ≫ log|D| only; FROM MEMORY), which is why an
    overlap was not expected.
- **Conrey–Iwaniec bounded-quality exception (CORE :30–32).**
  - CI exclude only 1 − β ≪ (log q)^{−92}.
  - An overlap here would exclude bounded-quality zeros too, and would have to say why it escapes. No overlap occurs, so nothing is
    claimed.
- **(Derived sign lost), CORE v18.4 :104.**
  - **(i) is avoided.** Theorem C's sign comes from the conductor term ℓ against norms, not from a multiplicative weight.
  - **(ii) is NOT avoided, and that is the finding.**
    - Theorem O shows that the class-uniform sign is lost at e^L ≈ ℓ.
    - In the all-inert member, it is lost exactly through the uncancelled pole factor (the odd pole −2(sinh L − L)).
    - In the all-split member, it is lost through the over-cancelled pole.
  - So the pole is where the uniform sign dies, as in (ii).

## 9. Scoring against KT-RK2 items 0–7

| item | status |
|---|---|
| 0 Statement exact | No exclusion is claimed. Had one occurred, it would carry the condition (Iso_K) or (F_h₀): no off-line non-real zero of L(s, χ_D) below h₀ (item 4). The gap theorem is exact: family D < 0 fundamental with ℓ ≤ 9015.47; windows L_cert(D) (Theorem C); detection L_det(D, η) for every η ∈ (0, ½) (Theorem D); gap ≥ 1.7998 |
| 1 Labels | Every step labelled. Load-bearing CITED inputs: Weil's explicit formula for ζ_K (CITED-RECORD rk1 :149, not re-proved here); HSW order 1 + FE (CITED-READ); HSW Cor. 1.2 (CITED-READ, Maple-numerical constants) for D′ only; Ω_K monotone and the W1C density step (CITED-RECORD, PROVED/bb-reviewed there) |
| 2 Uniformity | Theorem C is a theorem for every D with ℓ ≤ F(8), through a finite certified L-grid plus monotonicity. It is not an extrapolation |
| 3 No circularity | (3a) No χ-twisted prime input is used at any length. (3b) Theorem C holds for EVERY c ∈ C, i.e. every ε-pattern including the CRT-realised Siegel pattern, by construction. (3c) The Euler-product step is named: Lemma C3's 0 ≤ c(n) ≤ 2Λ(n) (= \|Λ_K\| ≤ 2Λ); in Theorem D it is Lemma D3. In detail: Theorem C uses only 0 ≤ Λ_K ≤ 2Λ and rational Chebyshev sums. Theorem D uses Λ_K ≥ 0 and HSW's count (convexity + Backlund; no zero-free region). No χ-twisted cancellation is used. Corollary O′ shows that, for D with no small prime factor, any law beating the ceiling must use a least-split-prime bound at
scale (log|D|)² |
| 4 Detection proved | CONDITIONAL (bb K-3). W1C Theorem A is quoted verbatim as printed, "ηL ≥ max{ 2, ½ log(4.69·log(γ₀/2π) + 33) }" (W1C :10–12). The valid outward-rounded form is 4.7/33.1 (REVIEW_W1C :37–44). Theorem D re-derives its own height-0 constants and uses no W1C closed constant. Proved at height 0 with explicit constants: Theorem D under (Iso_K); D′ with the named count and the threshold h₀ ≈ 3–8 ℓ for η ≥ 0.45. The far field below h₀ is a HYPOTHESIS, not proved |
| 5 Calibration | §7: closure (i)–(v) by hypotheses; minimal pair: both laws fail EP5 at the prime side; planted zero refused (FC4); bb's F_t counterfeit refused by certification at the Euler-product input, with detection firing (§6.6); Beurling/BDR outside C |
| 6 Known limits | §8: consistent with Deuring–Heilbronn, Siegel and CI |
| 7 Governance | bb: PASS (CONFIRMED), REVIEW_RK2_A0 da87f008. Nothing leaves the team without the user's word. |

Gate (exclusion): **NO**. Record entry proposed: QUANTIFIED GAP (Theorem G) plus the class ceiling (Theorem O), for a CORE
"Two scales" sentence on the user's word. Proposed text, for the lead, not applied:

> RK-2 A0: a D-uniform certification of R_K (class C, no χ-cancellation) reaches e^L ≈ log|D|/3, and no class-uniform law passes
> e^L ≈ log|D| (all-inert / all-split counterfeits, pole-limited). Theorem D's sufficient height-0 detector of a real zero of
> L(s, χ_D) fires at e^{2ηL} ≈ 2 log|D|. The gap between these laws is ≥ 1.78 in L for every η and log|D| ≤ 9015 (log 6
> asymptotically), so these laws exclude nothing. Whether a sharp detector meets the class ceiling (both at e^L ≈ log|D|) is OPEN
> and is decided by O(1) constants. Beating the ceiling for D with no small prime factor needs a least-split-prime bound at scale
> (log|D|)².

## 10. Predictions against outcomes (PREREG 85353850)

| prediction | outcome |
|---|---|
| F(0+) = 7.6028 | **HIT** 7.60277 |
| F/e^L ∈ [2.7, 4.0] on [3, 8] | **HIT** 3.024–3.515 |
| c_C ∈ [0.9, 1.5] (ℓ ≥ 100), → log 3 | **HIT** 1.107–1.234; trend toward 1.0986 |
| closed form coefficient C ∈ [4.5, 7] | **HIT** at a = 1 (5.699). a = ¾ gives 4.274, below the range (better than predicted) |
| ηL_det → ½ log(2ℓ) | **HIT** (ℓ = 9015, η = 0.499: ηL = 4.912 against 4.900) |
| h₀(D, ½) ∈ [1.5, 6]ℓ | **PARTIAL MISS**: η = 0.49 gives 3.0–7.4ℓ (7.4 at ℓ = 7.6 is above the range) |
| c₀ ∈ [1.3, 2.8], asymptote log 6 | **HIT** 1.7998 (minimum at the end of the range, approaching log 6 = 1.7918) |
| no overlap | **HIT** |
| G/e^L ∈ [0.6, 1.5] on [2, 8] | **HIT** (inert 0.678–0.996, split 1.005–1.310) |
| c_O ∈ [−0.6, 0.6] | **HIT** [−0.27, 0.14] |
| c₁ ∈ [0.3, 1.2], asymptote log 2 | **HIT** 0.627 |
| FC1 vacuous pass | **HIT** |
| FC2 pass | **HIT** |
| FC3 L_det ≥ 3 for both | **HIT** (4.87, 6.14). The DH comparison window was misregistered (§6) |
| FC4 (i)/(ii) pass | **HIT** 57/57, 19/19 |
| FC4 L_pl/L_det ∈ [0.4, 1.0] | **PARTIAL MISS** (0.23–0.74) |
| AMEND2 (P1) F_t refused at the Euler-product input | **HIT** (36 violations; c_t(6) ≠ 0) |
| AMEND2 (P2) detection fires; L_pl/L_det ∈ [0.2, 1.0] | **HIT** (fires at both σ₀; 0.334, 0.409) |

## 11. OPEN

1. **Detection sharpness (the decisive open point).** Theorem D is a sufficient law: its c_det = 2 comes from the sup-based Ξ trick.
   - FC4 shows the true crossing at 0.23–0.74·L_det.
   - The density heuristic (other zeros ~ ℓ/2π per unit height against the rank-one −2C(0)²) puts the true Siegel detection at
     e^L ≈ ℓ, i.e. AT the class ceiling, to leading order.
   - So whether ANY class-uniform law could overlap a sharp detection law is decided by O(1) constants, and is NOT settled here.
     Theorem G and Theorem O are relative to Theorem D.
   - Corollary O′ suggests the two meet exactly. For a field with χ_D(p) = −1 for all p ≤ e^{2L}, R_K = R_inert on V_L.
2. **The far field below h₀.** Theorem D′ assumes no off-line non-real zero of L(s, χ_D) below ≈ 3–8 log|D|. bb's R2 split (absorb
   |η_ρ| ≲ 1/L into Ξ at cost e^{2|η_ρ|L}; explicit zero density for the rest) is not done.
3. **Range.** Theorem C is stated for ℓ ≤ 9015. Extending it needs an explicit ψ(x) bound beyond 8.9·10⁶ (not read here).
4. **Interval-certified zero count.** HSW's constants are Maple-numerical. BMOR (Dirichlet L) is interval-certified per HSW p. 2
   (not read here). D′ could be re-based on BMOR for L(s, χ_D) plus Platt–Trudgian for ζ.
5. **Weil's explicit formula for ζ_K** is load-bearing in Theorem D. It is CITED-RECORD (rk1 :149) and not re-derived here.
6. **The circular half of early stop (a)** (§5.3): only the necessary condition is proved.
7. **For A2 (not computed here; not a deciding run of mine).**
   - Per-field certified windows (rk1: ℚ(√−23) at 2.4) may exceed L_det(D, η) for η near the Corollary D0 boundary at small |D|.
   - Such a per-field "overlap" would be a finite numerical exclusion for that D only, of the same strength as evaluating
     L(σ, χ_D) > 0. It is NOT a two-scale exclusion (fails KT item 2).
   - A2 should register it as calibration before running, and should still STOP and report per the plan if it occurs.

## 12. Files (rk2/A/; md5 first 8)

- **Scripts:** a0_lib.py 1c86f91a; a0_law.py 6aa21e29; a0_det.py c0d7155c; a0_fc3.py fa8772b0; a0_fc4.py e5b43a52;
  a0_post.py ae5efffa; a0_v1_arch.py df2c6961.
- **Outputs:**
  - a0_law.out 32df89a1, a0_law.json f2dcfb1e (DONE);
  - a0_det.out ee70c932, a0_det.json 83da34c3;
  - a0_fc3.out 45a17c2d;
  - a0_fc4.out 8c4a15db, a0_fc4.json 7c931eff (DONE);
  - a0_post.out df4ffa86;
  - a0_v1_arch.out 903becba.
- **Pre-registration:** PREREG.md 85353850; PREREG_AMEND1.md aaab653a; PREREG_AMEND2.md ce50687a; PREREG_LEAD.md 3dbdc01d
  (unedited).
- **F_t run:** a0_ft.py 5b586f4d → a0_ft.out 2581a0b0, a0_ft.json c9c473d0.
- **Pre-edit memo:** MEMO_4faf0c5c.md.
- **Environment:** python-flint 0.9.0 ([local venv]), prec 192–256, BLAS threads 1, at most 3 workers. Disk: 200 KB.

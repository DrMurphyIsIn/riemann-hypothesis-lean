# W1C: explicit constants for the visibility-length law (wave 6, W1 decidable item; agent, 2026-11-02). Same-session, unreviewed. conjecture1_proved = False.

**Labels:** PROVED (here, by hand) / CITED-READ / CITED (standard reference, not re-read; numerically verified) / CERTIFIED (python-flint Arb) / COMPUTED (float) / SKETCH.
**Inputs read in full:** W1/memo.md e50cd752 (incl. §10–12), REVIEW_W1.md, REVIEW_W1_S12_PRECHECK.md, Z1/memo.md 08a73ccc §2.4 and §4, Y1/memo.md d31309bd §0 and §13, WAVE5.md §2, WAVE6.md.
**Scripts (all in W1/, BLAS pinned to 1, single process, < 25 MB, < 3 s each):**
w1c_law.py a3586733 → w1c_law.out 643e0032, w1c_law.json 80d0a370; w1c_msup.py ca2eac5d → w1c_msup.out 30066675, w1c_msup.json d1ed9db5 (DONE file written); w1c_binet.py 3bdea519 → w1c_binet.out c4521459; w1c_cluster.py 0f6a3379 → w1c_cluster.out a3099820, w1c_cluster.json 6dee21d3.
Nothing here is progress on RH.

## 0. One screen
1. **Theorem A (isolated law, PROVED, explicit constants).** Let ρ₀ = ½ + η + iγ₀ be a zero of ζ with 0 < η ≤ ½, γ₀ ≥ 14, and suppose (Iso): every other zero is on the line. Then the zero-side Weil form Q is indefinite on C_c^∞(−L′, L′) for every L′ > L whenever

   ηL ≥ max{ 2, ½ log(4.69·log(γ₀/2π) + 33) } =: η·L_iso(η, γ₀).

   Equivalently L_iso = C₁ η⁻¹ max{2, ½ log(4.69 log(γ₀/2π) + 33)} with C₁ = 1, C₂ = 0; asymptotically ηL_iso = ½ log log γ₀ + 0.77 + o(1). This is a log log law, isolation-conditional, S(T)-free. (§1–§3.)
2. **Theorem A′ (far-field version, PROVED).** (Iso) can be weakened to: all other off-line zeros have displacement ≤ η, are at height distance ≥ 1 from γ₀, and S_far := Σ_{other off-line ρ} m_ρ/(γ_ρ − γ₀)² ≤ (0.228 − 16η²/γ₀²)/(16.01 η²). Then the same conclusion holds with 4.69 → 6.66 and 33 → 47 (the constant 9.39 in §3 becomes 13.3). This turns W1-B3 into a single explicit far-field sum; bounding S_far from an explicit zero-density theorem (KLN; NOT read here) is the remaining step. (§2.3.)
3. **CERTIFIED table (W1-B1 closed).** For every one of the 30 (γ₀, η) entries of W1 §3, the Arb certifier w1c_msup.py certifies visibility at L = 1.005·L_computed and refuses at L = 1.000·L_computed (ratios 1.0013–1.0031). So W1's COMPUTED table is CERTIFIED to within 0.5 %, and bb's N-grid nit is bounded at < 0.5 %. Separately, the explicit chain of Theorem A is certified at each entry with the Arb value of Ξ (ηL_cert ∈ [1.79, 2.57]) and with the closed-form Ξ̄ (ηL ∈ [1.88, 2.58]); the closed form of Theorem A gives ηL ∈ [2.00, 2.74]. The explicit constants cost 0.3–0.7 in ηL against the sharp detector value. (§3, tables.)
4. **Cluster case (no hypothesis on the other zeros): SKETCH, with one correction to the target.** The §12 design (Gaussian packet, killing polynomial, pigeonhole annuli) gives

   L_eff(η, γ₀) ≍ η⁻¹·D²·log(8D) with D ≤ 8·Ξ(3/2, γ₀) ≤ 4 log(γ₀/2π) + 11.1 (CERTIFIED count, §4.1),

   i.e. **η⁻¹ (log γ₀)² log log γ₀, not η⁻¹ (log γ₀)^{3/2} log log γ₀.** Reason: §12 step 5 takes L ≳ √(D log D/ε*), but the packet's weight at the off-line zero, e^{ηx − εx²/2}, peaks at x* = η/ε (Z1 §4.1 has this right); truncated below η/ε the packet is worth only e^{ηL}, not e^{η²/(2ε)} (COMPUTED check: the truncated value is exactly half the full value at L = η/ε and follows e^{ηL − εL²/2}/(η − εL) below it, w1c_cluster.out). With ε* ≍ η²/(D² log D), η/ε* ≍ D² log D/η ≫ √(D log D/ε*) ≍ D^{3/2} log D/η. The brief's target form inherits §12's exponent; the corrected target is the one above. The explicit candidate: ηL_eff ≤ 2D² log(8D) + 2D log(5/r₀) + log(4D′) + (coherence and far-field terms), every step still SKETCH except the count D (§4).
5. **Excluded region of the certified rung (Y1 §13: Q ≥ 1.8266·10⁻¹⁶⁷‖g‖² on C_c^∞(−1.75, 1.75), zero-free): EMPTY, and trivially so.**
   - Isolated case: L_iso ≥ 2/η ≥ 4 > 1.75 for every η ≤ ½. Even the sharp CERTIFIED detector values need ηL ≥ 1.60 (γ₀ = 14.13, η = ½: L = 3.20), so no (η, γ₀) with η ≤ ½ is excluded; W1 §6's "needs η > 0.73" stands (with these constants, η > 1.14).
   - Cluster case: any cluster-proof law has L_eff ≥ the lattice wall ¼ log(γ₀/2π) (V-lat PROVED for this detector; NG1 for all g), and ¼ log(γ₀/2π) ≤ 1.75 iff γ₀ ≤ 2πe⁷ = 6890, far below the verified height 3·10¹².
   - What a non-trivial exclusion would need: at γ₀ = 3·10¹² (just above the verified range), Theorem A needs L ≥ 5.07 (η = ½), 8.45 (0.3), 25.4 (0.1), 50.7 (0.05); Y1's measured cost law is doubly exponential in L (Y1 §13.4). So certified positivity rungs will not exclude off-line zeros of ζ by this route at any foreseeable L; the law's value is the exchange rate itself (W1 §12 (c)).

## 1. The detector in closed form (PROVED)
Conventions as W1 §1–2 (Z1's): zeros z = (ρ − ½)/i, Q(g) = Σ_z m_z ĝ(z) conj ĝ(z̄), ĝ(w) = ∫ g e^{ixw}. The off-line pair {½ ± η + iγ₀} ↦ {γ₀ ∓ iη} contributes 2 Re[ĝ(a) conj ĝ(ā)], a = γ₀ − iη (REVIEW_W1 item 2: the memo's "z = γ₀ + iη" is the same pair). g(x) = −2 sinh(ηx) e^{−iγ₀x} on [−L, L], x := ηL.

**Lemma 1.1.** ĝ(γ₀ + u) = 4i [u cos(uL) sinh(x) − η sin(uL) cosh(x)] / (u² + η²) for every real u.
*Proof.* ĝ(γ₀+u) = I(iu − η) − I(iu + η), I(α) = 2 sinh(αL)/α (W1 §2). With sinh((iu ∓ η)L) = i sin(uL) cosh(x) ∓ cos(uL) sinh(x) and 1/(iu ∓ η) = (−iu ∓ η)/(u² + η²), the two numerators are 2[u sin cosh ∓ iη sin cosh ± iu cos sinh + η cos sinh]; their difference is 4i[u cos(uL) sinh(x) − η sin(uL) cosh(x)]. ∎ (This is bb's REVIEW_W1 tail formula, written out.) ĝ(γ₀) = 0 and |ĝ(γ₀ − u)| = |ĝ(γ₀ + u)| follow.

**Lemma 1.2 (closed-form M bound).** For a ≥ η: M_a := sup_u |ĝ(γ₀+u)|² (u² + a²) ≤ 16 cosh²(x) a²/η².
*Proof.* Cauchy–Schwarz on (u, −η)·(cos(uL) sinh x, sin(uL) cosh x): the bracket squared is ≤ (u² + η²)(cos² sinh² + sin² cosh²) = (u² + η²)(sinh² x + sin²(uL)) ≤ (u² + η²) cosh² x. So |ĝ|²(u² + a²) ≤ 16 cosh²(x)(u² + a²)/(u² + η²) ≤ 16 cosh²(x) a²/η². ∎

**Lemma 1.3 (tail majorant, PROVED; used by w1c_msup.py).** For u > 0, |ĝ(γ₀+u)|²(u² + a²) ≤ T(u) := 16 (sinh x + η cosh x/u)² (1 + a²/u²), and T is decreasing. *Proof.* |u cos sinh − η sin cosh| ≤ u sinh + η cosh and u² + η² ≥ u². ∎

**Lemma 1.4 (target).** ĝ(a) = Δ, ĝ(ā) = −Δ, Δ = (sinh 2x − 2x)/η (W1 §2, bb ✓), so the pair contributes −2Δ² = −2(sinh 2x − 2x)²/η². For x > 0 put θ(x) := 1 − e^{−4x} − 4x e^{−2x}; then sinh 2x − 2x = ½ e^{2x} θ(x), and θ is increasing (θ′ = 4e^{−2x}(e^{−2x} − 1 + 2x) > 0 by e^{−y} > 1 − y), θ(2) = 0.853139… (CERTIFIED), θ(2)² ≥ 0.7278.

## 2. The inequality, with the far field (PROVED)
**Proposition 2.1 (W1 Theorem V-iso, restated with Lemma 1.2).** Under (Iso), for every a > ½,
  Q(g) ≤ (1/η²)·[ −2(sinh 2x − 2x)² + 16 a cosh²(x) Ξ(a, γ₀) + 8η² e^{4x}/γ₀² ],
with Ξ(a, γ₀) = Re ξ′/ξ(½ + a + iγ₀). *Proof.* W1 §3 (bb PASS) with M_a/a ≤ 16 cosh²(x) a/η². ∎
Hence Q(g) < 0 as soon as
  **(∗)  (sinh 2x − 2x)² > 8a cosh²(x) Ξ(a, γ₀) + 4η² e^{4x}/γ₀² [+ 16 η² cosh²(2x) S_far].**
The η² has cancelled: (∗) is a condition on x = ηL alone, up to the mirror term. This is why the law is "ηL ≥ const" (W1 §3's table). Monotonicity: LHS/e^{4x} = θ(x)²/4 increases, RHS/e^{4x} decreases in x, so (∗) holds for all x above its root, and for all larger L (C_c^∞(−L, L) ⊂ C_c^∞(−L′, L′)).

**2.2 Density step (the "indefinite on C_c^∞" clause; bb nit).** g has jumps at ±L. Mollify-and-cut: g_n ∈ C_c^∞(−L − 1/n, L + 1/n), g_n → g in L¹ with sup_n ‖g_n‖_{BV} < ∞ gives |ĝ_n(w)| ≤ C e^{|Im w|(L+1)}/(1 + |w|) uniformly and ĝ_n → ĝ pointwise; with Σ_on 1/(1 + γ²) < ∞ (N(T) ≪ T log T, RECORD X1) dominated convergence gives Q(g_n) → Q(g) < 0. Hence Q is indefinite on C_c^∞(−L′, L′) for every L′ > L. (Z1 Lemma M (ii) / Y0 Q1 (v) is the same step.)

**2.3 Far-field clause (Theorem A′).** Replace (Iso) by (Iso-far): every other off-line zero ρ (full symmetric multiset, both signs of γ, multiplicity m_ρ) has displacement η_ρ ≤ η and |γ_ρ − γ₀| ≥ 1. For such a zero w = γ₀ + u − iη_ρ, ĝ(w) = I(iu + η_ρ − η) − I(iu + η_ρ + η) and |I(α)| ≤ 2 cosh(Re α·L)/|α| with |α| ≥ |u| ≥ 1, so |ĝ(w)| ≤ 4 cosh((η + η_ρ)L)/|u| ≤ 4 cosh(2x)/|u|; the same for ĝ(w̄). The pair term is therefore ≤ 32 cosh²(2x)/u², and summing, the off-line far field adds at most 16 η² cosh²(2x) S_far to the bracket of Proposition 2.1 (the bracketed term in (∗)). The on-line zeros are still covered by Ξ, which counts every zero with a positive weight (W1 §3). ∎ For x ≥ 2, cosh²(2x) ≤ e^{4x}(1 + e^{−8})²/4 ≤ 0.25007 e^{4x}, so (∗) reads e^{2x}[θ(x)² − 16η²/γ₀² − 16.01 η² S_far] > 8a(1 + e^{−2x})² Ξ: the far field only lowers the constant θ(2)² = 0.728. With the budget S_far ≤ (0.228 − 16η²/γ₀²)/(16.01η²) the bracket stays ≥ 0.5 and §3 goes through with 9.39 → 13.3 (w1c_law.out (F): S_far ≤ 0.052 at η = ½, 0.153 at 0.3, 1.42 at 0.1).

## 3. Explicit Ξ and the closed form (PROVED + CITED, CERTIFIED at table points)
**Lemma 3.1.** For σ = 1 + δ, δ ∈ (0, 1]: −ζ′/ζ(σ) ≤ 1/δ + δ/e. *Proof.* ζ(σ) ≥ ∫₁^∞ x^{−σ}dx = 1/δ; −ζ′(σ) = Σ log n·n^{−σ} ≤ ∫₁^∞ log x·x^{−σ}dx + max_x(log x·x^{−σ}) = 1/δ² + 1/(eσ) (the summand is unimodal, max at x = e^{1/σ}). Divide. ∎ (R-dir checked in Arb at δ ∈ {0.05, …, 1}: e.g. 19.432 ≤ 20.018 at δ = 0.05, 0.570 ≤ 1.368 at δ = 1; w1c_law.out (B).)

**Lemma 3.2 (digamma).** For z = x + iy, x > 0, y ≠ 0: |ψ(z) − log z + 1/(2z)| ≤ 1/(24 x|y|). *Proof.* Binet's second formula ψ(z) = log z − 1/(2z) − 2∫₀^∞ t dt/((t² + z²)(e^{2πt} − 1}), Re z > 0 (CITED: DLMF 5.9.16; not re-read; numerically verified to 2·10⁻⁴⁶ at six complex points incl. 0.65 + 5000i, and the bound itself checked there, w1c_binet.out). |t² + z²|² = (t² + x² − y²)² + 4x²y² ≥ 4x²y², and ∫₀^∞ t/(e^{2πt} − 1) dt = 1/24. ∎

**Lemma 3.3 (explicit Ξ).** For a = ½ + δ, δ ∈ (0, 1], γ₀ ≥ 4:
  Ξ(a, γ₀) ≤ Ξ̄(a, γ₀) := 1/δ + δ/e + ½ log(γ₀/2π) + 1/γ₀.
*Proof.* W1 §3's identity Ξ ≤ −ζ′/ζ(σ) + ½ Re ψ(s/2) − ½ log π + Re(1/s + 1/(s−1)) (Hadamard product plus Re ζ′/ζ(σ+it) ≤ −ζ′/ζ(σ), bb ✓), s = σ + iγ₀. By Lemma 3.2 with z = s/2: Re ψ(s/2) ≤ log|s/2| − Re(1/s) + 1/(6σγ₀). So Ξ ≤ −ζ′/ζ(σ) + ½ log(|s|/2π) + ½ Re(1/s) + 1/(12σγ₀) + Re 1/(s−1), and ½ log|s| ≤ ½ log γ₀ + σ²/(4γ₀²), Re(1/s) ≤ σ/γ₀², Re 1/(s−1) ≤ (σ−1)/γ₀²; for σ ≤ 2 the small terms total ≤ 3/γ₀² + 1/(12γ₀) ≤ 1/γ₀ for γ₀ ≥ 4. Lemma 3.1 finishes. ∎ (R-dir CERTIFIED at a ∈ {0.55, 0.6, 0.8, 1, 1.5} × γ₀ ∈ {14.13, 85.7, 10⁴, 10⁸, 3·10¹², 10¹³, 10²⁰}: Arb Ξ ≤ Ξ̄, e.g. 16.856 ≤ 17.492 at (0.8, 10¹³); w1c_law.out (C).)

**Theorem A (closed form).** Take x ≥ 2, a = 0.8 (δ = 0.3, 1/δ + δ/e ≤ 3.444), γ₀ ≥ 14, η ≤ ½, S_far = 0. In (∗) use sinh 2x − 2x ≥ ½ e^{2x}θ(2), cosh² x ≤ ¼ e^{2x}(1 + e^{−4})² ≤ 0.2593 e^{2x}, 4η²/γ₀² ≤ 1/196: (∗) follows from e^{2x}(0.7278 − 0.0205) > 8·0.8·1.0370·Ξ̄, i.e. e^{2x} > 9.39 Ξ̄(0.8, γ₀) = 4.69 log(γ₀/2π) + 32.3 + 9.4/γ₀ ≤ 4.69 log(γ₀/2π) + 33. Hence **ηL ≥ max{2, ½ log(4.69 log(γ₀/2π) + 33)} ⇒ Q indefinite on C_c^∞(−L′, L′), L′ > L.** ∎ Asymptotically ηL ≥ ½ log log γ₀ + ½ log 4.69 + o(1) = ½ log log γ₀ + 0.77 + o(1). The floor 2 is where the x ≥ 2 branch is used; the exact root of (∗) (x_root in w1c_law.py, certified by bisection) is sharper at low height (1.79 at γ₀ = 85.7).

**Tables (w1c_law.out (D); ηL values; per entry the best a from {0.55, …, 1.5}).**
| γ₀ | ηL: exact root of (∗), Arb Ξ (CERTIFIED) | exact root with Ξ̄ (CERTIFIED) | Theorem A closed form | W1 COMPUTED (sharp detector) |
|---|---|---|---|---|
| 85.7 | 1.793 (a = 1.3) | 1.882 | 2.000 | 1.28–1.42 |
| 10⁴ | 2.031 (1.0) | 2.068 | 2.107 | 1.60–1.75 |
| 10⁸ | 2.249 (0.8) | 2.270 | 2.354 | 1.88–2.05 |
| 10¹³ | 2.410 (0.7) | 2.424 | 2.552 | 2.08–2.26 |
| 10²⁰ | 2.569 (0.7) | 2.580 | 2.741 | 2.28–2.45 |
(The exact root is η-independent to 10⁻⁴ except through the mirror term; W1's sharp values vary with η because M_a's true sup is below 16 cosh² x·a²/η².)

**CERTIFIED sharp table (W1-B1; w1c_msup.out).** w1c_msup.py bounds M_a rigorously: adaptive Arb cover of [0, 20] (initial width 1/(8L), bisection, 0.5 % tolerance, every discarded interval's upper end retained in the running max, memory guard) plus Lemma 1.3's majorant at 20; then 2Δ_lo² > (M̄_a/a) Ξ_up + 8e^{4x}/γ₀² with Arb Ξ. All 30 entries: CERTIFIED at L = 1.005 L_c (ratios 0.976–0.988) and at 1.02 L_c (0.905–0.949); NOT at 1.000 L_c (1.0013–1.0031). Evaluations 1.1k–7.9k per (entry, a), 8 levels, 2.8 s total, 22 MB. (The SIGKILLed w1_cert.py used tolerance 10⁻⁴, which refines every near-max sidelobe to width 10⁻⁹; not the method.)

## 4. Cluster case: the §12 route with explicit pieces (SKETCH except where marked)
4.1 **Window count (PROVED, CERTIFIED values).** With s = ½ + a + iγ₀, every zero ρ = ½ + η_ρ + i(γ₀ + u) with |u| < W has Re 1/(s − ρ) = (a − η_ρ)/((a − η_ρ)² + u²) ≥ (a − ½)/((a + ½)² + W²) (η_ρ ∈ (−½, ½)), so D(W, γ₀) := #{ρ : |γ_ρ − γ₀| < W} ≤ Ξ(a, γ₀)((a + ½)² + W²)/(a − ½). With W = 2 (Z1's W = 2B + 1, B = ½) and a = 3: D ≤ 9.2 (85.7), 24.6 (10⁴), 54.6 (10⁸), 88.1 (3·10¹²), 92.0 (10¹³), 144.4 (10²⁰) (CERTIFIED, w1c_cluster.out); in closed form D ≤ 8 Ξ̄(3/2, γ₀) ≤ 4 log(γ₀/2π) + 11.1 + 8/γ₀ (a = 3/2, Lemma 3.3 extended to δ = 1).
4.2 **Kill and ratio (SKETCH, as §12 steps 1–2):** P of degree ≤ D + 2; for |w − γ₀| < W and |a − w_k| ≥ τ for all killed w_k, |P(w)/P(a)| ≤ (2W + 1)^{D+2}/τ^{D} ≤ 5^{D+2}/τ^D.
4.3 **Coherence (bb's repair, SKETCH):** pigeonhole over D + 1 annuli of ratio 8D from r₀ = πε/(16η) gives an empty annulus at scale τ ≥ r₀(8D)^{−D}, so log(1/τ) ≤ D log(8D) + log(16η/(πε)).
4.4 **ε budget (SKETCH):** the target (2π/ε)e^{η²/ε}|P(a)|²/2 must beat the on-line window mass (≤ D terms, each ≤ (2π/ε)|P(w)|²) and the far field (§12 step 4): e^{η²/ε} ≥ 4D·5^{2D+4}/τ^{2D}, i.e. η²/ε ≥ 2D log(1/τ) + (2D + 4) log 5 + log(4D) =: Λ(D, ε). With 4.3, Λ ≍ 2D² log(8D).
4.5 **Truncation (CORRECTED).** The packet's weight at a is ∫ e^{−εx²/2 + ηx}(polynomial) dx, peaked at x* = η/ε with width ε^{−1/2}. Truncating to [−L, L] with L < x* leaves ≈ e^{ηL − εL²/2}/(η − εL) instead of √(2π/ε)e^{η²/(2ε)} (COMPUTED, w1c_cluster.out: ratio 0.5 at L = x*, 0.012–0.2 at L = x*/4 … 3x*/4, matching the asymptotic to 10–40 %). So L ≥ η/ε + c ε^{−1/2}√(log(…)) is required, not √(D log D/ε). With ε = ε* := η²/Λ: **L_eff = Λ/η + O(√Λ/η) ≍ η⁻¹·2D² log(8D) ≍ η⁻¹ (log γ₀)² log log γ₀.** In the brief's form, C₁ η⁻¹ (log γ₀)^{3/2} log log γ₀ + C₂ is not what this route yields; the exponent is 2. (The memo's step 5 √(D log D/ε) is the bound for the Gaussian tail alone, which ignores the e^{ηx} weight.)
4.6 **Consistency.** Every form above is ≥ ¼ log(γ₀/2π) (bb S12 pre-check), and the gap over the wall is now (log γ₀)·log log γ₀/η. Theorem A is the D = 0 case of the same mechanism with the sinh detector (gain e^{2x} against Ξ) and no ε.
4.7 **What is missing for PROVED:** the far-field sum of §12 step 4 with explicit dyadic counts (the Ξ trick gives #{|u| ∈ [U, 2U]} ≤ Ξ(a)((a+½)² + 4U²)/(a − ½), summable against e^{−U²/ε}); the kept-cluster sign lemma (§12 step 3, bb's repair) with explicit constants; and the truncation error at every zero (k-fold integration by parts of the cut-off packet, k ≥ 3). Each is elementary but long; none is done here. A better design (bb's suggestion: V0-style interpolation on the cluster; or the sinh detector with a killing factor, which has no ε and gain e^{2x}) would bring the exponent back towards (log γ₀) log log γ₀, since the D² comes from the pigeonhole scale, not from the count.

## 5. Soundness checklist (WAVE5 §2)
R-ball: Arb balls for v never cross 0 in a log or root; f_ball evaluates a polynomial-trig expression, division by v² + η² > 0. R-dir: Lemma 3.1 and 3.3 upper bounds checked in Arb at the points of use (B, C); the M̄ is an upper end, Δ a lower end, Ξ an upper end; the tail majorant is an upper bound. R-tail: Lemma 1.3's majorant is decreasing, so its value at 20 bounds [20, ∞); the on-line tail is inside Ξ (convergent Hadamard sum). R-split: the cover [0, 20] is an exact partition by construction (k·w, (k+1)·w), the seam at 20 belongs to both. R-asrun: scripts and outputs listed with md5s above; DONE file for w1c_msup. R-label: CERTIFIED only for Arb inequalities; the far-field clause and closed form are PROVED (with the CITED Binet formula); §4 is SKETCH. Process: `ps` checked before each run; single process; ≤ 3 s; ≤ 22 MB.

## 6. NEW ASSETS / NEW BLOCKERS
Assets: closed-form detector and M bound (Lemmas 1.1–1.3); Theorem A with explicit constants (C₁ = 1 in ηL ≥ max{2, ½ log(4.69 log(γ₀/2π) + 33)}); Theorem A′ with the far-field sum S_far as the only extra input; W1-B1 CLOSED (30/30 CERTIFIED at 0.5 %); the explicit window count 4.1; the truncation correction 4.5.
Blockers: W1C-B1: S_far needs an explicit zero-density theorem read at source (KLN), to make Theorem A′ unconditional in the far field. W1C-B2: the cluster law stays SKETCH; its honest exponent is 2, and lowering it needs a different detector (4.7). W1C-B3: no certified rung can exclude anything by this law (§0.5); the law is an exchange rate, not a tool for exclusion at L ≤ 2.

## Erratum and review (bb REVIEW_W1C.md aee8db6e, 2026-11-03)
- **Verdict:**
  - (a) Thm A PROVED, with R1.
  - (b) A′ ✓.
  - (c) W1-B1 CLOSED: bb reproduced 30/30 CERTIFIED at 1.005× and 30/30 refused at 1.000×.
  - (d) The cluster-exponent correction is RIGHT. bb withdraws the §12 (log γ₀)^{3/2}: exponent 2 is intrinsic to the
    pigeonhole design, since L < x* with small ε still needs ηL ≳ 2D log(1/τ) ≍ D² log D. The law is
    L_eff ≍ η⁻¹ (log γ₀)² log log γ₀ (SKETCH).
  - (e) ✓: the excluded region of the 1.75 rung is empty.
- **R1 (constant rounded outward).** The exact chain needs K = 9.38115, i.e. coefficient 4.69057 > 4.69; with 9.39 the
  constant is 33.01 at γ₀ = 14. **Corrected statement: ηL ≥ max{2, ½ log(4.7 log(γ₀/2π) + 33.1)}.** The theorem was true as
  stated (the floor binds below γ₀ ≈ 630, and θ(x) → 1 gives slack), but the written θ(2) chain failed for γ₀ ≳ 1e57.
  - A′'s constants 6.66 / 47 are to be recomputed outward on the same basis (OPEN, small).
- **R2 (planning for W1C-B1/S_far).** Explicit (KLN) zero density will not control near-line off-line zeros. Absorb
  |η_ρ| < δ into Ξ (every zero is weighted positively), with an off-line M-bound, and use density only for |η_ρ| ≥ δ.
- **Nits (not load-bearing against the ≥ 1.2% margins):** float(b.upper()) rounds to nearest, so use nextafter or stay in
  Arb; arb(mid, rad) built from floats can leave ulp gaps, so use arb(l).union(arb(h)).

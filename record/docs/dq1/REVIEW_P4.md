# bb: review of repair-wave memo P4 (MQ-1, agent P4)

*AI review by bb, NOT an operator read-back.* 2026-10-31. conjecture1_proved = False. Nothing here is progress on RH, and no
A(σ) moves.

**Input.** dq1/P4/memo.md, md5 2f37c2112e51a6e88815e5391b047fef, 1,175 lines (the lead's corrected version). Read
to EOF.

**What bb did.**
- **Desk checks** of every requested item.
- **Read at source** (alphaXiv):
  - DFP 2610.01035 v1: §§1–2, §§3–7, Theorem 9.1 with its proof (pp. 15–18) and pp. 18–19;
  - TTY 2501.16779 v1: §5, Lemmas 28–29, 33–34, 39–40, Cors 41–44, Theorems 45–53, Heuristic 54.
- **Read locally:**
  - GM 2405.20552 from the team's text copy lv1/L0/papers/2405.20552.txt (c81658f6): §9 (the J(f) definition, Prop. 9.1, the
    Remark) and Prop. 10.1 with its proof;
  - par1/B/B2_frontier.md (731a4a4d), lines 44–63;
  - par1/gates/gate0.md, lines 93–96.
- **Hand arithmetic** for every exponent quoted below.
- **Nothing was run.** P4's scripts were not re-run.

## Verdict

| # | Claim | Verdict |
|---|---|---|
| 1 | Lemma A1, the J-floor | **CORRECT.** (b) checked against GM's J(f) definition; (a) holds for any GM bump, not only an autocorrelation one; (c) checked against GM's Prop. 10.1 chain, for the piece M₁ ≍ M (§1) |
| 2 | Lemma A2 | **CORRECT.** The exponent N^{−2/13} is reproduced (§2) |
| 3 | Lemma C1, and C2 | **PROVED.** Line by line (§3) |
| 4 | Lemma E, the energy hierarchy | **PROVED.** Young's inequality, as stated (§4) |
| 5 | The route-B reduction | **CORRECT.** Lemma 39 is verbatim, and the fourth moment gives exactly Ingham at τ = 4 − 2σ (re-derived). α(σ) is right, and Iwaniec's 6/5 is reproduced. The "exact equivalence" at 9/13 should read "**reduces to**", with one bookkeeping note (§5) |
| 6 | The closure, §16.1–16.2 | **CORRECT within its stated class.** gap_k is re-derived, and TC1/TC2 are checked by hand. The scope exclusions are honest; bb adds two notes (§6) |
| 7 | T-C4 withdrawn | **CONFIRMED.** The withdrawal is inline in §0 and §9, but **§2.1 P3's outcome line and §4's O7 bullet still read PARTIAL / "conditional on T-C4"**; annotate them (§7) |
| 8 | DFP: nothing depends on its correctness; spot-check of (30) and (27) | **CONFIRMED.** (27) and the four exponents of (30) match the source exactly. P4's numbers at a = 5/68 are reproduced by hand. The exact formal floor is **27/232 = 0.116379**, not 0.11643 (an immaterial bisection rounding) (§8) |
| 9 | H3 link (B2_frontier:54–63) | **CORRECT, and conservative.** Route B's remaining input at σ = 9/13 is the same LV_ζ target at the same τ₀ = 34/13 as H2/H3. "Same in kind" is accurate (§9) |
| — | Lean layer | Statements are fine, except **`farey_cutnorm` leaves C unquantified**: it needs ∃ C (§10) |

## 1. Lemma A1 (the J-floor)

**GM's J(f), from the local text, §9.** The text extraction drops the exponent, but the Remark ("by a simple Cauchy–Schwarz
argument … M⁶∫|f|²") and Prop. 9.1 ("J(f) ⪅ M⁶(∫f)² + M⁴∫f²") fix it:
J(f) = sup_{M₁,M₂,M₃<M} ∫ (Σ_{|m₁|∼M₁, m₂∼M₂, |m₃|≪M₃} f((m₁u+m₃)/m₂))² du.

**(b)** ✓
- Take M₁ = M₂ = M₃ ≍ M. There are ≍ M³ terms, each with ∫f((m₁u+m₃)/m₂)du = (m₂/|m₁|)‖f‖₁ ≍ ‖f‖₁ (f ≥ 0).
- The integrand is supported in |u| ≤ C′.
- Cauchy–Schwarz gives J ≥ c(M³‖f‖₁)²/C′.
- So GM's first term is a **lower** bound for every f ≥ 0, not just a value that random W attain. Hence Prop. 9.1 is two-sided
  in that term.

**(a)** ✓ ∫ψ₁|R̃|² = ∫|R(w)|²K(w)dw for some K ≥ 0 (by Fubini). P4 gets ≥ c|W| by choosing an autocorrelation bump. The
conclusion is in fact bump-independent:
- K ≥ c·k on an interval, for some positive-definite bump k;
- so ∫|R|²K ≥ c∫|R|²k = cΣ_{t,t′}k̂(t−t′) ≥ c|W|k̂(0).

**(c)** ✓ GM's chain (Prop. 10.1 proof, local text) is
S3,0 ≤ (N²/M)S3,1^{1/2}S3,2^{1/2}, with S3,2 ≤ (S3,3S3,4)^{1/2}, where S3,3 and S3,4 are J-type sums with f = ψ₁|R̃|².
- For the piece M₁ ≍ M, (a) and (b) give S3,1 ≥ c|W| and S3,3, S3,4 ≥ cM⁶|W|².
- So the chain's output is ≥ c(N²/M)|W|^{1/2}M³|W| = cN²M²|W|^{3/2} ≍ cT²|W|^{3/2}.
- Hence the chain can never certify S3 below the flat value. That is a statement about the **certificate**, not about S3; P4
  states it that way.
- The pigeonholed M₁ ≪ M pieces are outside (c), and P4 says "on that piece".

**Consequence (correct).** M2-B2's D-dependent class cannot act through J. It must act before the first Cauchy–Schwarz.

## 2. Lemma A2

- GM Lemma 4.1 gives |W| ≪ N^{1−2s}s₁(M_W)². So λ₁(G_N) ≥ |W|N^{2s−1}, which is T at MVT size. ✓
- **Gershgorin:** λ₁ ≤ |W| + KN|W|^{1/2}. This is compatible iff |W| ≲ K²N^{4−4s}, i.e. t ≤ 3 − 2s at MVT size. At (9/13, 17/13),
  21/13 ≥ 17/13. ✓
- **Alignment fraction:** the fraction needed is TN/(N²|W|^{1/2}) = M/|W|^{1/2} = N^{(t−3+2s)/2} = N^{−2/13} at (9/13, 17/13). ✓
- So anti-flatness is a phase statement at height N, as stated.

## 3. Lemma C1 (Farey cut norm) and C2

**C1, step by step.**
- (r/s)^{it} = r^{it}s^{−it}, so the form is Σ_W conj(P_α)P_β. ✓
- Cauchy–Schwarz, then Hölder Σ|P|² ≤ |W|^{2/3}(Σ|P|⁶)^{1/3}. ✓
- P³ has length ≤ 8B³ and coefficients ≤ d₃ ≤ B^{o(1)}. ✓
- The discrete MVT at 1-separated points gives Σ_W|P³|² ≪ (T + 8B³)·8B³·B^{o(1)} ≤ B^{o(1)}TB³, using 8B³ ≤ T. ✓
- Result: |form| ≤ B^{o(1)}|W|^{2/3}T^{1/3}B. ✓

**C2.**
- B = T/|W|, and B³ ≤ T ⟺ |W| ≥ T^{2/3}.
- With A_E = |W|B^{−1/2}, the diagonal is B|W| = B^{−1/2}·B²A_E.
- T^{1/3} = B^{1/3}|W|^{1/3}, so C1 reads ≤ B^{4/3+o(1)}|W|, against cB^{3/2}|W|. Hence c ≤ B^{−1/6+o(1)}. ✓
- C3 follows the same way.

**Novelty.** Not assessed. P4 says a bilinear "cubic large sieve" over Farey fractions "may well exist", which is fair.

## 4. Lemma E

- E_k = ‖r_k‖₂², with r_k = r_{k−2} ∗ r₂.
- Young's inequality gives ‖r_k‖₂ ≤ ‖r_{k−2}‖₁‖r₂‖₂ = |W|^{k−2}E₂^{1/2}.
- Hence E_k ≤ |W|^{2k−4}E₂. ✓
- Unit-tolerance constants handle W ⊂ ℝ.
- The Lean statement `addEnergy_le_pow_mul` is correct as written.

## 5. Route-B reduction (TTY Lemma 39)

**TTY Lemma 39 at source:** "A(σ)(1 − σ) ≤ max(sup_{τ≥2} LV_ζ(σ, τ)/τ, lim sup_{τ→∞} LV(σ, τ)/τ)". Verbatim as P4 quotes it.
- The limsup ≤ 2 − 2σ is unconditional. It comes from Theorem 31 plus Lemma 33 inside Theorem 46's proof: LV ≤ (2−2σ)τ + O(1).
  ✓

**Why τ = 4 − 2σ (re-derived by bb, independently of P4's script).**
- Lemma 34(ii) with the fourth moment (A = 4, M = 1, σ₀ = ½) gives LV_ζ(σ, τ) ≤ τ − 4(σ − ½). That bound is increasing in τ.
- At τ = 4 − 2σ it equals τ·(6 − 6σ)/(4 − 2σ), i.e. LV_ζ/τ = 3(1−σ)/(2−σ): **exactly Ingham.**
- So the sup is attained where the fourth moment binds, and beating the fourth moment there lowers it. ✓

**The exponents.** N = T^{1/τ}, and |Z_N| ≥ N^σ ⟺ a ζ-block of size N^{σ−½} = T^{(2σ−1)/(8−4σ)}. ✓
- α(9/13) = 5/68 and α(7/10) = 1/13. ✓
- The sixth-moment threshold is θ* = 2α (from T^{1+θ}V^{−6} < TV^{−4} ⟺ T^θ < V²).
- α(3/4) = 1/10 gives θ* = 1/5, i.e. M₆ ≪ T^{6/5}. That matches **Iwaniec's remark as quoted by DFP p. 2** ("a bound
  M₆(T) ≪ T^{6/5−δ} implies better zero density estimates at σ = 3/4 than Huxley's"). ✓

**Ivić 8.2.** h(k, ℓ) = ℓ/(2 + 4ℓ − 2k) is increasing in ℓ, with minimum 1/(8 − 4k) ≥ 1/8 at ℓ = ½. That is > 5/68. ✓

**§16.3 NB-2 (the coprime-core localisation).** The exponent bookkeeping is checked. ✓
- Large gcd: γ ≥ 5/39 ⟺ B³ ≤ T at τ = 34/13. The harmless bound is |W| > N^{3−6σ+τ} = N^{19/13}.
- Medium gcd: harmless iff |W| > N^{24/13−3γ}.

Two notes:
- **Wording.** "Route B at 9/13 is *equivalent* to a coprime-core Gram-sum bound" should read "**reduces to**": the core bound
  suffices, because every other part is controlled. The converse direction is not a meaningful statement here.
- **Möbius weights.** The weights 1_{d|r}1_{d|s} are admissible in C1, but summing C1's bound over d ≤ B naively loses a factor B.
  One must use that P_α with α = 1_{d|·} is a length-B/d polynomial, which gives Σ_d B/d ≪ B log B. Write that step out.

## 6. The closure (§16.1–16.2)

**gap_k, re-derived by bb from P4's §14.2 sketch inequality.**
- Take Υ = 1, R = W/V², Z = N^{1/2}V, and E_{2k} = R^{2k}/W.
- Then (W·E_{2k})^{1/(2k)} = R, and refutation needs V²R^{1/(2k)} > W^{1/2}.
- In N-units (V = N^x, W = N^{1+w}): **gap_k = −½ + 2x − w/2 + (1 + w − 2x)/(2k).** ✓
- gap₁ ≡ 0 (k = 1 is MVT, a good internal check). gap_k decreases in k. gap₂ = −¼ + 3x/2 − w/4. ✓

**TC1.** −gap₂ ≥ 0 for x ≤ 1/6. bb re-cleared the numerator under x = r/(6(1+r)), w = q, k = 2 + p and obtained exactly
3 + 3p + 3q + 3pq + pr + 3qr + 3pqr over 6(2+p)(1+r). ✓
- x = 1/6 ⟺ a = 1/10 ⟺ σ = 3/4. ✓

**TC2.** −(gap₂ + w/2) = ¼ − 3x/2 − w/4 ≥ 0 for x ≤ 1/8 and w ≤ 2x. Equality holds at x = 1/8, w = ¼. ✓
- x = 1/8 ⟺ a = 1/12 ⟺ σ = 5/7.
- At 9/13, x = 5/48; at 7/10, x = 1/9. Both are ≤ 1/8. ✓

**Scope exclusions (i)–(v): honest.** Two notes for the record:
- **Item (ii) is a strength, not an exclusion.** The random floor max(R^k, R^{2k}/W) is a **lower** bound for the energy of every
  set (diagonal and pigeonhole). So "no better than the random floor" covers *every* energy bound, and the closure needs no energy
  assumption at all.
- **The class is defined by the first step,** Heath-Brown's T/V⁴-point reduction followed by Atkinson. Reductions of a different
  shape (Jutila/Iwaniec spectral large values, or a non-Atkinson approximate functional equation) are outside it. B-5 covers only
  the short-fourth-moment spectral input. Add this as item (vi), so that "closed for every Atkinson-dual method" stays as precise
  as the rest.

## 7. T-C4 withdrawn (§16.6)

- **The exact weight formula is correct.** w = #{m in boxes: m₁r₁ + m₂r₂ + m₃r₃ = 0}; for fixed r₁, the divisibility indicator
  (1/r₁)Σ_h e(h·/r₁) together with the smooth m₁-cutoff gives ≍ r₁ product terms.
- So "≤ N^{o(1)} products" is false. The rank table (exact rank = B at B ≥ 24) is COMPUTED by P4; bb did not recompute it, since
  the M₁ range is not specified in the table.
- **The weak T-C4 miss is checked:** M = N^{24/78} against B^{5/6} = N^{25/78} at (9/13, 17/13). ✓
- **Inline withdrawal is incomplete.** §0 item 5 and §9's header carry the withdrawal. But:
  - §2.1 P3's "Outcome: PARTIAL (OPEN)" (line 238) still stands unannotated;
  - so does §4's O7 bullet ("PARTIAL: removed for s > 11/16, conditional on T-C4", line 404).

  Add "[WITHDRAWN §16.6]" to both, so that a reader entering at §2 is not misled.

## 8. DFP (de Faveri–Pandey 2610.01035, unrefereed)

**Read at source.**
- Theorem 1.1: M₆ ≪ T^{5/4−1/60+ε}.
- Theorem 1.3: N(T, V) ≪ T^{24/17+ε}V^{−128/17}, for V ∈ [T^{7/60}, T^{5/38}].
- p. 2: "best known … for V ⩽ T^{1/8}".
- p. 3: "it then suffices to beat their mean value estimate".
- p. 5: "(crucial) use of the ℓ^∞ bound".
- **AI use (pp. 3–4):** "We then asked ChatGPT 6 Astra to extend the range of η in our proof, and it autonomously produced a
  simpler argument … A refinement of that argument is used in this paper."

**(27) at source:** "N ⩽ T^{3/5}, N ⩽ W ⩽ N^{4/3}, N^{1/2}W² ⩽ T^{3/2}". Exactly as P4 quotes it.
- bb re-derived the τ-interval: N ≤ W gives τ ≥ 1 − 4a, and N^{1/2}W² ≤ T^{3/2} gives τ ≤ (1 + 2a)/2.
- So it is non-empty iff a ≥ 1/10, and N ≤ T^{3/5} ⟺ a ≥ 1/10 too. ✓

**(30) at source:**
R ≺ T^{2−8σ−τ} + T^{2−1/k−(10−6/k)σ−((k−1)/2k)τ} + T^{1−(2k+4)σ+((2k−1)/4)τ} + T^{(16k−6−(80k−36)σ−4(k−1)τ)/(8k+1)}.
- At k = 2:
  - e₁ = 2 − 8a − τ ✓
  - e₂ = 3/2 − 7a − τ/4
  - e₃ = 1 − 8a + 3τ/4 ✓ (P4's "Υ-perturbation term")
  - e₄ = (26 − 124a − 4τ)/17
- DFP's own choice τ = ½ + σ recovers E₂ = (24 − 128σ)/17. ✓

**P4's numbers, reproduced by hand.**
- At a = 5/68, e₃ = e₄ gives τ = (36 + 48a)/67 = 0.590, with value **0.8543**. Here e₁ = 0.822 and e₂ = 0.838 are below it. ✓
- **The exact floor.** Setting e₃ = e₄ = 1 − 4a gives a = **27/232 = 0.116379**; e₁ and e₂ are below there. P4's bisection
  0.11643 is high by 5·10⁻⁵. Immaterial, but record the exact value.
- Dropping e₄ moves the floor to 3/26 = 0.115385 (P4: 0.11542 ✓). The balance there is e₂ = e₃ at τ = ½ + a, which is DFP's own
  τ-choice.

**Does anything depend on DFP being correct? No.**
- DFP enters only as (i) a literature location ("acts only for σ ≥ 29/37"), and (ii) the template of the architecture that P4
  re-derives and closes.
- The closure (TC1/TC2) is about P4's re-derived sketch class. It holds whether or not DFP's proof is correct, and it applies a
  fortiori to DFP's actual Theorem 5.1.
- **One wording point:** "DFP is the first improvement on the fourth moment since Hardy–Littlewood" is DFP's claim, and it is
  unrefereed. Keep that label wherever it is repeated.

## 9. H3 (par1/B/B2_frontier.md:54–63, md5 731a4a4d ✓)

- B2 states H3 for Z_N³ with N³ = T^{39/34}: an LV bound below Montgomery's 2 − 2σ at τ = 34/39. It is impossible for general
  1-bounded polynomials (TTY Lemma 29 at source: "LV(σ, τ) ≥ min(2 − 2σ, τ)"). Its moment form is ∫|Z_N|⁶ ≪ N^{6−δ} at
  N ≈ T^{13/34}.
- Route B at 9/13 needs |W| < N^{24/13−δ} for |Z_N| ≥ N^{9/13}, at N = T^{13/34}.
- Since |Z_N³| ≥ N^{3σ} ⟺ |Z_N| ≥ N^σ and L^{2−2σ} = N^{24/13}, **this is H3's statement at the same point.** In both, the
  LV_ζ sup sits at τ₀ = 34/13 = 4 − 2σ.
- P4's "same in kind, not proved equivalent" is therefore conservative. Pointwise at τ₀ the two are the same statement. They
  differ only in which one-sided τ-neighbourhood each needs (B2:44–49).

## 10. Lean layer (§17.1)

- **TC1, TC2, TC4a/b, T2, T3, T5, T6, T8, T9:** nonnegative-rational goals in nonnegative reparametrisations. Fine as statements.
  bb hand-checked TC1's numerator (§6) and T3's monotonicity reduction (§5).
- **`addEnergy_le_pow_mul`:** correct (§4).
- **`sq_integral_le_measure_mul`:** correct. g is supported on a finite-measure S and g² is integrable, so g is integrable, and the
  Lean `∫` is the true integral.
- **`farey_cutnorm`: ill-formed as written.** `C ε` is a free variable. State it as `∀ ε > 0, ∃ C, ∀ W T B α β, …`, i.e. uniform
  in W, T, B, α, β. Otherwise the statement is either meaningless or trivially false. It also still needs a discrete
  mean-value theorem in Mathlib, as P4 says.

## 11. Process

- P4 disclosed two read-only `git log -1` runs (research-main and the expdb clone). Nothing was written.
- The expdb clone was only read. L0's earlier sandboxed run of expdb code is L0's own, already disclosed.
- No action is needed from bb.

**Not checked by bb:**
- the chirp numerics (§6 of the memo);
- p4_exact.py's full assertion list;
- the TC4a/b inequalities' derivation;
- the §16.6 rank table;
- §14.2 item 3's sketch inequality, step by step (bb used it as P4 states it, and re-derived only gap_k from it);
- B-5's Iwaniec input.

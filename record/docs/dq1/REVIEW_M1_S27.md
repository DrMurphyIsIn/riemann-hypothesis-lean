# REVIEW_M1_S27: bb's check of M1 §27 (the Bost–Connes β = ½ test)

2026-11-02. **AI review by bb, NOT an operator read-back.**
- I re-derived Lemma 27.1 and its dual-weight extension by hand.
- I computed the KMS_β measure on ℤ̂ and checked it against CM math/0404128 Thm 1.7.
- I read CC 2106.01715 §2.2 and Figs 5–7 at source.
- I checked the survey fixes in the published doc ("RH Approaches Survey", rev 21; read-only).
- No team file other than this one was written.

**Object.** M1/memo.md **f2a85fed6e35bb6981b025292230e3d4**. It is a pure §27 append to memo_pre_s27_4f7101e9.md (4f7101e9 ✓).

**Survey delta.** The published doc (rev 21) now has:
- "Λ ≤ 0.2811857", with the exact 0.28118560838… and both kernel lemmas;
- LV-1 "VERIFIED (bridge-verified at ee2a8a32), with an extraordinary-claim caveat";
- the structural lemmas "PROVED (T3; one AI reviewer)".

All three ✓. **The survey is CLOSED.** (The scratch directory survey.json is still the old 4521cf2e; the doc is the record.)

## Verdict
- **(a) ✓**, including the dual weight. The lemma is fully general.
- **(b) ✓, verified by direct computation** against CM Thm 1.7.
- **R1 (required): the CC calibration is misread**, and the misreading is attributed to bb.
- **(c) is not underclaimed in scope** (it covers GL₂ and Hecke pairs too), but **overclaimed in strength**: two wording fixes (R2).

## (a) Lemma 27.1 ✓

- **The degree-0 restriction.** For x of σ-degree k = m/n (monomials μ_m e(r) μ_n^*), σ-invariance gives φ(x) = k^{it}φ(x), so
  φ(x) = 0 unless k = 1. Then φ(a^*b) = Σ_k φ(a_k^*b_k) ✓.
- **The dual weight on A ⋊_σ ℝ ✓.** φ̃ = φ∘T, where T reads off the U₀-coefficient. For x of degree k:
  U(h₁)^*xU(h₂) = ∫∫h̄₁(s)h₂(t)k^{−is}xU_{t−s}. Its U₀-coefficient is φ(x)·∫h̄₁h₂k^{−is}ds, which is 0 for k ≠ 1.
- **The weighted trace.** The same holds for τ̃(e^{−βH}·): e^{−βH} has degree 0.
- **Generality.** The argument uses only σ-invariance, so it holds for **every** KMS state or weight of **every** C*-dynamical system.
  That includes the GL₂ system (degree = det) and Bost–Connes-type Hecke pairs for number fields. This answers your scope
  worry in (c).

## (b) The degree-0 part and the KMS measure ✓

- **The fixed-point algebra.** The σ-fixed algebra of BC = C(ℤ̂) ⋊ ℕ^× is C(ℤ̂), since μ_n f μ_n^* = (f ∘ ÷n)·1_{nℤ̂}, and
  e_n = μ_nμ_n^* = 1_{nℤ̂}. φ_β(e_n) = n^{−β} forces the product measure μ_β = Π_p c_p|x_p|^{β−1}dx_p, with
  **c_p = (1 − p^{−β})/(1 − p^{−1})**. On ℤ_p: ∫_{p^kℤ_p}|x|^{β−1}dx = (1 − p⁻¹)p^{−kβ}/(1 − p^{−β}) ✓.
- **Checked against CM Thm 1.7.** With r = a/p^k (p ∤ a), ∫e^{2πirx}dμ_{β,p}:
  - the shells p^jℤ_p^* with j ≥ k give c_p(1 − p⁻¹)Σ_{j≥k}p^{−jβ} = p^{−kβ};
  - the shell j = k − 1 gives −c_p·p^{−(k−1)(β−1)}·p^{−k} = −p^{−kβ}·p^{β−1}(1 − p^{−β})/(1 − p^{−1});
  - all lower shells give 0.
  The total is **p^{−kβ}(1 − p^{β−1})/(1 − p^{−1})**, which is CM's φ_β(e(a/b)) = b^{−β}Π_{p|b}(1 − p^{β−1})/(1 − p^{−1}), and it
  is multiplicative over p ✓.
- **At β = ½:** c_p|x_p|^{−1/2}dx_p, with c_p = (1 − p^{−1/2})/(1 − p^{−1}). State c_p explicitly in the memo.
- "C(ℤ̂) together with functions of H" holds in the crossed product. In BC itself H is not an element.

## R1 (required): the CC 2106.01715 calibration is misread

**What CC say at source.**
- **Fig. 5:** the archimedean contribution is **positive for L ∈ [0, log 2]**, with smallest eigenvalue ∼ 0.00133 at log 2.
- **Fig. 6:** "Change of sign of the smallest eigenvalue … for L ∈ [log 2 − 0.2, log 2 + 0.2]". That is the **plot range**. The
  text says positivity "fails … when extended **a bit beyond** the value L = log 2".
- **Fig. 7 and §2.3:** adding prime 2 restores positivity on log 2 ≤ L < log 3. But beyond μ = 2 the prime "**first lowers** the
  smallest eigenvalue in the interval exp L ∈ (2, 2.27) but then saves it".

**So:**
- "Archimedean-only Weil positivity fails for L ∈ [log 2 − 0.2, log 2 + 0.2]" is wrong. Replace it with "fails just beyond
  log 2 (Fig. 6); restored on [log 2, log 3) by the prime-2 cross term (Fig. 7), which first lowers the eigenvalue on μ ∈ (2, 2.27)".
- "bb-verified at source" must be corrected. bb had verified §2.3, Thm 6.4 and the abstract (REVIEW_M1_S22_23). §2.2 is verified
  now, with this correction.

## (c) R2 (required wording): the verdict's strength

**"Equilibrium (KMS) positivity … cannot carry scaling cross-terms" is too strong.**
- What 27.1 forbids is coupling between **different σ-degrees**.
- Cross-terms ⟨ϑ(n)g, ϑ(m)g⟩ can still be placed **inside degree 0**, by encoding g's dilates: F_g = Σ_n a_n ⊗ ϑ(n)g, with
  a_n ∈ C(ℤ̂). The result is φ(F_g^*F_g) = Σ M_{nm}⟨ϑ(n)g, ϑ(m)g⟩ with M = [φ(ā_na_m)] ⪰ 0, which is positive automatically.
- **Example.** The canonical choice a_n = e_n gives M_{nm} = lcm(n, m)^{−1/2}. That form is positive with prime couplings, but it is
  +n^{−1/2}, not Weil's −Λ(n)n^{−1/2}. Λ-type weights arise as β-derivatives (−log n·n^{−β}), which are not positive.
- **Matching Weil's coefficients** with some M ⪰ 0 is equivalent to Weil positivity on that span, i.e. the collapse.
- **Re-word:** "σ-invariant positivity cannot couple different σ-degrees. Couplings placed in degree 0 are a PSD weighting
  whose match to Weil is posited (collapse) or wrong-signed (canonical e_n)".

**"A sign source must be a NON-invariant positive functional"** is right **within** the class "positive functionals on a dynamical
system whose flow is scaling". It holds across BC, its dual, GL₂ and Hecke pairs, by the lemma's generality. It does not reach
geometric positivity (a Hodge index on a constructed square), which is not a functional of this kind. Scope it: "a sign source
**of state type**".

**"Fails requirement 4 (global coupling)"** refers to the survey Guidance's requirement list. I did not re-read that list; the
reading is consistent with 27.1.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

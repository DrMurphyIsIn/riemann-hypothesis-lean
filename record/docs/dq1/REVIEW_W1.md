# REVIEW_W1: bb's review of W1 (the visibility-length law; lead-authored)

2026-11-01. **AI review by bb, NOT an operator read-back.** I re-derived every PROVED item by hand and re-ran copies of both scripts
in bb's scratch directory (w1r/). No team file other than this one was written.

**Object.** dq1/W1/memo.md **2e4f0a3ceab3da222fa476006e4fb442**; w1_law_np.py d7ac2221 → .out 45523e52; w1_lattice.py ce6ca6a2 → .out
eb19604f.

## Verdict: PASS. Every PROVED item re-derives; the labels and "not new in kind" are honest; nits only

**1. Lemma V0 (signs included) ✓.**
- M = [[P, W], [W*, −J]] with W = [x y] and J = [[0, 1], [1, 0]]. Then WJW* = yx* + xy* ✓.
- The two Schur complements give ν₋(M) = ν₋(−J − G) = 1 + ν₋(P + WJW*). So ν₋(P + xy* + yx*) = ν₊(J + G) − 1, with
  G = [[a, c], [c̄, b]] and c = x*P⁻¹y ✓.
- J + G = [[a, 1 + c], [1 + c̄, b]] with a > 0 (for x ≠ 0; x = 0 is trivially ν₋ = 0, and the formula gives 0). So ν₊ = 2 ⇔
  ab > |1 + c|² ✓.
- Haynsworth additivity holds with ν₀ as well, so the degenerate case is covered. The n = 1 checks are right.
- Applying it to a pair on a class V needs the rest of the form to be ≻ 0 on V. That is what "P ≻ 0" means, as stated.

**2. The detector and Theorem V-iso ✓.**
- **Conventions.** ĝ(w) = ∫g e^{ixw} and t = (ρ − ½)/i, as in Z1 §1. Y1's e^{−izu} convention is its mirror (g ↦ g(−·)), with the
  same inertia. The pair {½ ± η + iγ₀} ↦ {γ₀ ∓ iη} contributes 2Re[ĝ(z)·conj ĝ(z̄)], z = γ₀ + iη ✓.
- **The detector.** g = −2 sinh(ηx)e^{−iγ₀x}, so ĝ(γ₀ + u) = I(iu − η) − I(iu + η) ✓. That gives ĝ(z) = I(−2η) − I(0) = Δ and
  ĝ(z̄) = −Δ, so the pair contributes **−2Δ²** ✓. ĝ(γ₀) = 0 ✓, and ‖g‖² = ∫4 sinh²(ηx) = 2Δ ✓.
- **The on-line bound.** |ĝ(γ_j)|² ≤ M_a/(v_j² + a²). For Re s = ½ + a > 1, every Re 1/(s − ρ) > 0, and the on-line ones equal
  a/(a² + v²). So Σ_on ≤ Re ξ′/ξ(s) = Σ_ρ Re 1/(s − ρ) (Hadamard, symmetric) ✓, and it is S(T)-free.
- **The Ξ bound.** It follows from ξ′/ξ = 1/s + 1/(s − 1) − ½ log π + ½ψ(s/2) + ζ′/ζ and Re ζ′/ζ(σ + it) ≤ −ζ′/ζ(σ) ✓.
- **The conjugate pair.** At −γ₀ ± iη, |Im α| = 2γ₀ gives |ĝ| ≤ (e^{2ηL} + 1)/γ₀ ≤ 2e^{2ηL}/γ₀, hence ≤ 8e^{4Lη}/γ₀² ✓.
- **The tail.** ĝ(γ₀ + v) = −2[iv(A − B) + η(A + B)]/(v² + η²), with A − B = −2cos(vL)sinh(ηL) and A + B = 2i sin(vL)cosh(ηL). So
  the bound 4sinh(Lη)/√(v² + η²) + 4η cosh(Lη)/(v² + η²) holds for EVERY v, not only |v| ≥ 400 ✓.
- **Symmetry.** |ĝ(γ₀ − v)| = |ĝ(γ₀ + v)|, since the transform of an odd real function is odd and imaginary, so the grid on
  [0, 400] suffices ✓.
- **Q.** Q is Y1/Z1's zero-side form ✓.

**3. Proposition V-lat ✓.**
- ĝ(γ₀ + kδ ± iη) = φ̂₁(kδ), φ̂₂(kδ), with φ₁ = e^{−2ηx} − 1 and φ₂ = 1 − e^{2ηx} (from −2 sinh(ηx)e^{∓ηx}) ✓.
- H = φ̂₁·conj φ̂₂ = Ĉ, where C is the correlation, continuous and supported in [−2L, 2L], with Ĉ = O(1/v²) summable.
- Poisson: Σ_k Ĉ(kδ) = (2π/δ)Σ_m C(2πm/δ). For 2L ≤ 2π/δ only m = 0 survives (C(±2L) = 0) ✓.
- So Q = (4π/δ)∫φ₁φ₂ = (4π/δ)·2Δ = 8πΔ/δ > 0 for L ≤ π/δ = ¼ log(γ₀/2π) ✓.
- δ = 4π/log(γ₀/2π) is count-correct, with two zeros per site ✓.
- **Scope:** "invisible to g" is right. Invisibility to ALL test functions is Y2's NG1; V-lat is its detector-side quantification ✓.

**4. Labels and claims ✓.**
- **Reproduced.** Both scripts re-run from copies: w1_law_np.out and w1_lattice.out are **byte-identical** (45523e52, eb19604f).
- **COMPUTED is the honest label.**
  - **Grid nit N-grid.** The grid on [2, 400] has spacing 0.00995, about 14 points per sidelobe period 2π/L at the largest L (45.6).
    The sup of |ĝ|²(v² + a²) can therefore be understated by a few percent where (v² + a²)/(v² + η²) > 1 (moderate v). That shifts
    ηL_vis by at most about 0.03, the same order as the "fit to 0.02" claim.
  - W1-B1's Arb sup removes both points.
- **Calibrations.**
  - Z2's 0.1522 against the law's 0.2665: L = ½ log 10⁷ = 8.06 matches Z2's L = log X ✓.
  - Z1's onsets, ηL ∈ [0.42, 0.65], are below the law's 1.28 ✓.
  - Both are consistent with the law being a sufficient condition for this detector family.
- **"Not new in kind" (§6) is honest.** The Turán/Montgomery attribution is FROM MEMORY and not load-bearing. The "new content" list
  is accurate. The cost law is COMPUTED and conditional on Iso (and W1-B3, Iso → Iso(W), is correctly listed as open).
- **§6's "excludes nothing at L ≤ 1.75"** (it would need η > 0.73) is correct and honest.

## Nits (non-blocking)

- §2: "ĝ(γ₀) = 0 because g is odd" — g·e^{iγ₀x} = −2 sinh(ηx) is odd; g itself is not.
- §3: the proved tail bound is valid for all v; say so, since it makes M_a's tail part cleaner.
- §3 "g is in C_c^∞ by density": g has jumps at ±L. Cite the density step (Y0 Q1 (v) / Z1 Lemma M (ii)). A mollify-and-cut
  approximation keeps the uniform O(1/|v|) bound needed for dominated convergence of Σ_on.
- §1: say "Z1's convention (Y1's is its mirror)".
- N-grid, as above.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

# LY-1/E novelty check: "RH above an explicit height" for the holomorphic Euler model Z_X (ly-novelty, 2026-10-13)

**Summary (6 lines)**
1. **Verdict: APPARENTLY NEW as a stated theorem, but folklore-grade.** I found no source that proves anything about the zeros of the *holomorphic* Z_X(s) = E_X(s) + χ(s)E_X(1−s). Every ingredient is classical, and a specialist would call the result an easy exercise.
2. The nearest prior statement is Gonek, Trans. AMS 364 (2012), arXiv:0704.3448, **Theorem 6.2** ("RH for ζ_X"). It is about a *different, non-holomorphic* function, ζ_X = P_X(s) + χ(s)·conj(P_X(s)). Its proof is trivial: a zero forces |χ| = 1. It gives an X-independent height C_0 < 6.3, which is stronger in form but for an easier object.
3. Gonek explicitly writes down the holomorphic P_X(s) + χ(s)P_X(1−s) (eq. (35)) and dismisses it as "not a good guess" for *approximating* ζ. A full-text search of 0704.3448 shows he proves nothing about its zeros.
4. Our step 3, the χ-bound, is **KNOWN**: it is Gonek's Lemma 6.1 argument (log|χ| integrated from σ = ½), which he gives with an O(1/τ) error and the remark "C_0 < 6.3". What we add is the explicit error 1/t + 2/t², now in Lean on main.
5. The mechanism is the standard Hermite–Biehler principle: if |f(s)| > |χ(s) f(1−s)| for σ > ½, then off-line zeros are excluded. It is used by Gonek–Montgomery (IMRN 2013), Lagarias–Suzuki (2006), Ki, and Taylor. The only Euler-specific input is the per-prime max at w = 1 (step 2). That input is elementary, and it already appears in our own A/map.md Theorem C (torus level).
6. **What is genuinely ours:** (a) the holomorphic model; (b) the explicit, torus-sharp threshold Λ_X(y), with near-line limit S_X = 2Σ log p/(√p − 1); (c) the strip-uniform form with the y → ½ degeneration; (d) the numerical near-sharpness for X = 2, 3; (e) a kernel check, if completed. Claim at most "explicit and sharp", never "new phenomenon".

---

## 1. The primary source: Gonek, "Finite Euler products and the Riemann Hypothesis"

**Citation.** S. M. Gonek, *Trans. Amer. Math. Soc.* 364 (2012), no. 4. DOI 10.1090/S0002-9947-2011-05546-7 (from the AMS URL). arXiv:0704.3448v1 (26 Apr 2007). I read the arXiv text (A/refs/0704.3448.txt) for §§1, 3, 5, 6, 7 and §11, and grepped the full text for every occurrence of "1 − s".

**Definition of his P_X (eq. (7), read).**
- P_X(s) = exp(Σ_{n≤X²} Λ_X(n)/(n^s log n)).
- The weight is Λ_X(n) = Λ(n) for n ≤ X, Λ(n)(2 − log n/log X) for X < n ≤ X², and 0 otherwise.
- So it is a *smoothed* Euler product over prime powers up to X². It is not our sharp ∏_{p≤X}(1 − p^{−s})^{−1}. In particular, P_X(1−s) has no poles on Re s = 1, whereas our E_X(1−s) does.

**The holomorphic model he considers and rejects (§5, verbatim):**
> "it is tempting to guess that ζ(s) ≈ P_X(s) + χ(s)P_X(1 − s), (35) for some unspecified X. However, this is not a good guess. For we have seen that P_X(1 − s) gets as large as exp(X^{σ−1/2}/log X) when σ > 1/2 …"

His Utah talk slides make the same point (slide 18/40: "A tempting guess … But this is far too large if X is a power of t"). The rejection is about *approximation quality when X is a power of t*. It says nothing about zero location.

**His function (§5, verbatim modulo OCR):**
> "a reasonable alternative to (35) is ζ_X(s) = P_X(s) + χ(s)\overline{P_X(s)}. Note that on the critical line, ζ_X(s) and the right-hand side of (35) are identical."

**Lemma 6.1 (verbatim):**
> "There is a positive absolute constant C_0 such that if |χ(σ + it)| = 1 with 0 ≤ σ ≤ 1 and |t| ≥ C_0, then σ = 1/2. Remark. One can take C_0 < 6.3, but we do not require this."

The proof uses Re χ'/χ(s) = −log(τ/2π) + O(1/τ), integrated from σ = ½. This is exactly our step 3, with the O-term not made explicit.

**Theorem 6.2 (verbatim):**
> "(The Riemann Hypothesis for ζ_X(s)) Let ρ_X = β_X + iγ_X denote any zero of ζ_X(s) with 0 ≤ β_X ≤ 1 and γ_X ≥ C_0, the constant in Lemma 6.1. Then β_X = 1/2."

The proof is one line: |P_X| = |conj P_X|, so a zero forces |χ| = 1.

**Other occurrences of "1 − s" in the paper.**
- Lines ≈505/533: the explicit formula.
- §7: G_X(s) = ½(g_X(s) + g_X(1−s)), an auxiliary analytic function. It is used only to count zeros of F'_X(t) in the proof of Thm 7.6, and is not our object.
- §11: L-function analogues, all again built with the *conjugate* \overline{P_X(s,χ)}.

**So Gonek proves no zero-location statement for any holomorphic Euler symmetrization.**

**Comparison with our theorem.**
- *Function.* On σ = ½ the two agree once P_X is replaced by E_X, since 1 − s = s̄ there. Off the line they differ: Gonek's is harmonic, ours is meromorphic.
- *Off-line zeros.* Gonek's ζ_X has *none* above C_0, for every X. Ours genuinely has them below T_X(y): COMPUTED, last off-line window t ≈ 720 for X = 2 and ≈ 66,270 for X = 3.
- *Strength.* Theorem 6.2 is therefore not stronger in a way that implies ours, and ours does not imply his. They are parallel statements about different functions. His is trivial *because* of non-holomorphy. Ours is the first place the Euler factor actually has to beat |χ|.
- *Smoothing.* Gonek's smoothed P_X would satisfy a version of our theorem with Λ_X(y) replaced by the corresponding Λ_X-weighted sum. That version is also not in the paper.

## 2. Follow-ups and neighbours

**Gonek–Montgomery**, "Zeros of a family of approximations of the Riemann zeta-function", IMRN 2013(20), 4712–4733.
- The DOI is given as 10.1093/imrn/rns187 by the search result and as rns182 in A/map.md; **re-check before citing**. Only the abstract was read; the body is UNVERIFIED.
- Object: ζ̃_N = F_N(s) + χ(s)F_N(1−s), F_N = Σ_{n≤N} n^{−s}. This is a *Dirichlet polynomial*, not an Euler product.
- Result (abstract): for N ≤ T^{o(1)}, 100% of zeros up to T are on the line and simple.
- The abstract does not mention Euler products.
- This is the closest *holomorphic* analogue. Its HB mechanism lets off-line zeros shadow zeros of F_N with σ > ½, so it gives "100%", not "all above a height". With E_X zero-free, the same mechanism upgrades to our "all above T_X". That is precisely the Euler-product contribution, and it is an easy upgrade.
- Spira (1960s; cited in Roy–You, read) proved full RH for ζ̃_1 and ζ̃_2. N = 1, 2 are the trivial Euler cases, and our X = 2 sits beside them.

**Roy–You**, arXiv:2411.08364 (read, §1).
- Restates Gonek's model as Z_N(s) = P_N(s) + χ(s)P_N(s̄).
- Remarks: "One drawback on working with Z_N(s) is the term P_N(s̄). This made the functions Z_N(s) non-analytic and many tools from complex analysis cannot be applied."
- They then switch to the *Dirichlet-polynomial* ζ̃_N. So as of Dec 2024 these authors treat the holomorphic Euler symmetrization as not studied, or at least do not cite a study of it.

**Ghosh**, arXiv:2211.11042 (read, intro).
- Numerical report on Gonek's (conjugate) ζ_X: "symmetrizing with 1 − s leads to bad approximations. Instead, Gonek [1] showed symmetrizing with s̄ gives much better results."
- No theorem on the holomorphic version.

**Alzergani**, arXiv:2311.18816 (read: abstract, intro, theorem list).
- "an infinite family of approximations for a Dirichlet L-function L(s,χ) arising from truncated Euler products. These approximations are entire functions and satisfy the same functional equation."
- These follow **Matiyasevich (2017)**, who subtracts the principal parts of the truncated product. Nastasescu–Zaharescu (2022) gave error bounds. Matiyasevich and N–Z are cited by Alzergani; their content is UNVERIFIED.
- Theorems are error bounds only, with no zero-location statement. It is a different object: pole-corrected, entire, an approximation *at* fixed s0. This is the nearest "holomorphic, FE-symmetric, from finite Euler products" family, and its zeros are not addressed.

**Gonek, "A note on finite Euler product approximations of the Riemann zeta-function"**, PAMS 143 (2015) 3295–3302, DOI 10.1090/S0002-9939-2015-12380-5.
- Abstract only (via search); the PDF returned 403. **UNVERIFIED.**
- Approximations built from finite Euler products, the pole, and hypothetical zeros right of the line. They concern how zeros of ζ "arise", not RH for a model.

**Gonek–Hughes–Keating hybrid product** (Duke Math. J. 136 (2007), arXiv:math/0610311; UNVERIFIED, from memory). Also Bui–Gonek–Milinovich, arXiv:1302.5032 (title only).
- They are about ζ = P_X·Z_X and moments, not models' zeros.
- A/map.md already notes that the zeros sit in the Hadamard factor.

**Lagarias–Suzuki**, J. Number Theory 118 (2006), arXiv:math/0412039 (abstract via search; UNVERIFIED in primary).
- They prove RH for ξ(2s)y^s + ξ(2−2s)y^{1−s} for 1 ≤ y ≤ 4πe^{−γ}, with exactly two real off-line zeros beyond that, by a Hermite–Biehler argument.
- Same genre as ours: f(s) + f(1−s) with |f(s)| > |f(1−s)| on the right. It even features an explicit threshold beyond which a few exceptional zeros appear.
- The Lagarias–Suzuki line also includes Ki, McPhedran–Poulton, Velásquez Castañón, Hejhal and Taylor (1945), per search-result summaries (UNVERIFIED).

**Haseo Ki.** I found no paper on zeros of Euler-product approximations. His results in this genre concern Epstein / Chowla–Selberg constant terms (UNVERIFIED, from memory). No "zeros of Gonek's ζ_X" paper turned up.

**Berry–Keating / Bogomolny–Keating "Riemann–Siegel lookalike"** (SIAM Rev. 41 (1999); abstract-level only).
- They take truncated Euler products resummed with the functional equation as *real* spectral determinants on the line.
- That is the on-line restriction of our Z_X, so the object is familiar to physicists.
- No off-line theorem is known to me (UNVERIFIED).

**Bombieri–Hejhal**, Duke 80 (1995). These are linear combinations of *full* Euler products, not relevant to truncations.

## 3. What is known vs. what is ours

| Ingredient | Status |
|---|---|
| A zero needs |E_X(s)| = |χ(s)||E_X(1−s)|, so an HB-type modulus comparison suffices | **KNOWN** (standard: GM 2013, Lagarias–Suzuki, Gonek §7 eq. (40)) |
| log|χ(½+δ+it)| ≤ −δ·(log(t/2π) − err) | **KNOWN** (Gonek Lemma 6.1, O(1/τ), C_0 < 6.3). Explicit err = 1/t + 2/t² is ours, via DBNStirling |
| Per-prime |1−aw|/|1−bw| ≤ (1−a)/(1−b), max at w = 1 | Elementary; the monotone-in-cos computation is one line. Internally already in A/map.md Thm C |
| Threshold Λ_X(y), monotone in y, limit S_X = 2Σ log p/(√p−1) | Not found in the literature; ours (A Thm C + E) |
| Torus-sharpness: w_p = 1 attains equality, so no phase-blind argument beats T_X | Not found; ours. It is a statement about the *method*, not about Z_X itself (Kronecker makes it nearly attained for X = 2, 3) |
| Holomorphic E_X(s) + χE_X(1−s) studied at all for zero location | Not found. Gonek and Roy–You explicitly sidestep it |

A sanity check of the derivation, done here independently: d/dc of (1+a²−2ac)/(1+b²−2bc) has the sign of 2(b−a)(1−ab) > 0, so the max is at c = 1 ✓. The k-series for Λ_X(y) ✓. The χ-derivative ∂_σ log|χ| = log π − ½Re ψ((1−s)/2) − ½Re ψ(s/2), with error ½·2·(1/t + 2/t²) when |z| ≥ t/2 ✓ (given the cited ψ bound).

## 4. Recommended wording

- **Do not say** "RH for a finite Euler-product model is new". Gonek 2012 Thm 6.2 owns that slogan, for the conjugate model.
- **Say:** "For the holomorphic symmetrization E_X(s) + χ(s)E_X(1−s), which Gonek (2012, eq. (35)) considered and set aside, we give an explicit, torus-sharp height above which all zeros in |σ − ½| ≤ y lie on the line. The proof is the Hermite–Biehler comparison with an explicit form of Gonek's Lemma 6.1, and it is kernel-checked."
- Characterize it as an elementary, explicit companion to Gonek's Theorem 6.2. The holomorphic model genuinely has off-line zeros at low height, unlike Gonek's.
- **Mandatory caveat:** nothing about ζ. T_X ≈ 2π e^{S_X} = exp(~4√X/log X) outruns any AFE-relevant X. This matches Gonek's own reason for rejecting (35).

## 5. Gaps in this check

- Gonek–Montgomery: full text not read. It might contain a remark on Euler-product analogues.
- Gonek PAMS 2015: 403, not read.
- Lagarias–Suzuki and the Ki papers: not read in the primary text.
- Matiyasevich 2017 and Nastasescu–Zaharescu 2022: not read.
- MathSciNet / zbMATH citation search of 0704.3448 was not available here. A forward-citation sweep of Gonek 2012 is the single most likely place a prior holomorphic statement would surface, and it should be done before any external claim.

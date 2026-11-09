# Connes–Consani(–Moscovici): Weil positivity at the archimedean place, and prolate operators

Sources read in full text (arXiv PDFs, 2026-10-11): CC1 = arXiv:2006.13771 (Selecta 27, 2021); CC2 = arXiv:2106.01715 (Enseign. Math. 69, 2023); CCM = arXiv:2310.18423v2 (Ann. Funct. Anal. 15, 2024). Abstracts only: CM = arXiv:2112.05500 (Connes–Moscovici, PNAS 119, 2022); arXiv:2207.10419; arXiv:2511.22755; arXiv:2511.23257.

**Summary**
1. CC1 Thm 1 / Thm 6.11: archimedean-only positivity W_inf(g*g*) ≥ Tr(ϑ(g)Sϑ(g)*) − c|ĝ(0)|² for g supported in [2^{-1/2}, 2^{1/2}] with ĝ(i/2)=0 (pole terms killed). In our convention that is L = (log 2)/2, so the window is exactly 2L ≤ log 2.
2. The proof is the Sonin-space compression of scaling (prolates with fixed c = 2π, cutoff Λ = 1), plus a Toeplitz analysis of a Hilbert–Schmidt kernel. It rests on floating-point numerics (λ_max ≈ 1.05158, c = 4γ/log 2 with 13 < c < 17). I found no claim of certified arithmetic.
3. No primes are used. log 2 is where the prime 2 comes in. It is not where the archimedean form stops being positive: per CC2 §2.2 that happens numerically a little *past* log 2. Positivity beyond log 2 exists only as a programme (CC1 intro) and as numerics (CC2 §2.2–2.4).
4. CC1 never compares Gram eigenvectors with prolates. CC2 §3 does, but on the full semilocal form, with c = 2πe^{2L} in the *additive* variable, pushed through E. In our window that leaves at most 2 to 3 usable prolates.
5. CCM proves structure, not positivity: prolate = −S² + 2πλ²(4N+1) − 1/4 (Hardy–Titchmarsh), a realisation of all nontrivial zeros as a quotient spectrum (Prop 3.6), and stability of the semilocal Sonin space (Thm 2). The UV/Sonin match is CM 2112.05500.

---

## 1. The positivity theorem and the window

**Convention match (checked).** CC1 App. A eqs (144)–(146) and CC2 eqs (2.5)–(2.11) use F̂(t) = ∫F(u)u^{-it}d*u, with the Δ^{1/2} twist built in. Since d*u = dx for x = log u, their L²(R*_+, d*u) is our L²(R, dx), and g_ours(x) = g_CC(e^x). CC2 (2.8) is ψ(F) = F̂(i/2) + F̂(−i/2) − W_R(F) − Σ_p W_p(F), with W_p(F) = log p Σ p^{-m/2}(F(p^m) + F(p^{-m})) (2.6) and W_inf = −W_R = ∫F̂(t)·2θ'(t)dt/2π (2.9). Here 2θ'(t) = −log π + Re ψ(1/4 + it/2) (CC1 (153)). This is our Weil form term for term.

**Statement (CC1 Thm 1, p.3).** Let g ∈ C_c^∞(R*_+) have support in [2^{-1/2}, 2^{1/2}], with ĝ(i/2) = 0 and ĝ(0) = 0. Then W_inf(g*g*) ≥ Tr(ϑ(g) S ϑ(g)*) ≥ 0. Here S is the projection of L²(R)_ev onto the Sonin space S(1,1): even functions that vanish on [−1,1], as does their Fourier transform. The sharpened version, Thm 6.11 eq (141), drops ĝ(0) = 0 at a cost: W_inf(g*g*) ≥ Tr(ϑ(g)Sϑ(g)*) − c|ĝ(0)|², with c = 4γ/log 2 and γ ≈ 2.94355 (Lemma 6.10). Remark 6.12 shows the best constant satisfies 13 < c < 17.
- **Functional:** archimedean only (W_inf). The pole terms are removed by the condition ĝ(±i/2) = 0, CC1 (11). No primes appear.
- **Test class:** smooth, compact support, plus the vanishing conditions. The positivity of W_inf for f with support in (1/2, 2) and f̂(±i/2) = 0 is credited to Yoshida 1992 (CC1 ref [34], p.2). CC1's contribution is the operator-theoretic *reason* and the Sonin lower bound.
- **Window:** f = g*g* has support in [1/2, 2], i.e. u ∈ [−log 2, log 2], so **2L = log 2 exactly**. The interval is closed in Thm 6.11, so 2L ≤ log 2. Prop 5.5 requires the interval for g to have length ≤ log 2, so that f vanishes outside [−log 2, log 2] and formula (104) holds.
- **Sharpness:** CC1 claims none. CC1 Rem. 3.9(ii) shows only that the crude D∘Q bound fails on [1/2, 2], which is why the Sonin step is needed. CC2 §2.2 (Figs 5–7), purely numerical: on the even sector, the smallest eigenvalue of the full form at our 2L = log 2 is ≈ 0.00133 (Fig. 5 caption). This matches our "zero-sum floor 1.3e-3". The "archimedean contribution" changes sign a bit beyond log 2 (Figs 6–7, μ = e^{2L} slightly above 2; the exact crossing is read off a plot, so UNVERIFIED). Adding −W_2 restores positivity for log 2 ≤ 2L < log 3. So log 2 is set by the prime 2, not by the archimedean term failing.
- **Caveat on pole terms in our form.** For real g, f̂(i/2) = ĝ(i/2)ĝ(−i/2). This is ≥ 0 on the u ↦ −u even sector but ≤ 0 on the odd sector (CC2 Lemma 2.7, eqs (2.29) and (2.30)). CC1 does not cover the full form on the whole window. Whether CC2's "archimedean contribution" in Figs 5–7 includes the pole term W_{0,2} is ambiguous in the text: it says "−W_R", but for 2L < log 2 the matrix σ⁺ is W_{0,2} − W_R. UNVERIFIED.

## 2. What the proof uses (CC1)

1. **Local trace formula** (§1, eq (7)/(15)): W_R(f) = ½Tr(f̂ u*đu), split over two Schwartz-kernel squares Δ and Σ (Fig. 1).
2. **Trace remainder** δ(ρ), eq (8), in closed form for ρ ≥ 1, eq (10): δ(ρ) = 2ρ^{1/2}[Si(2π(1+ρ))/(2π(1+ρ)) + Si(2π(ρ−1))/(2π(ρ−1))]. L = D + W_inf is positive for every support (Prop 2.2, Cor 2.3). δ' jumps from −1 to +1 at ρ = 1.
3. **Vanishing conditions** via Q = −(ρ∂_ρ)² + ¼ (Lemma 3.3, Prop 3.5). Thm 3.6: the operator for D∘Q is −2·Id + (Hilbert–Schmidt) on L²(I), so it is negative after finitely many conditions. A crude version gives an interval of u = 1.10246 (Cor 3.8), improved to 1.15077 (Rem 3.9).
4. **Prolate step** (§4): Lemma 4.1 gives δ(ρ) = Tr(ϑ(ρ^{-1}) P̂_1 P_1), with P_1 = multiplication by 1_{[−1,1]} on L²(R)_ev, P̂_1 = F P_1 F, F having kernel e^{2πixy}, and ϑ(λ)ξ(v) = λ^{-1/2}ξ(v/λ) (61). The prolate operator is (Wξ)(x) = −∂((1−x²)∂)ξ + (2πx)²ξ (66). It commutes with P_1 and P̂_1. Its eigenfunctions are PS_{2n,0}(2π, x), i.e. **Slepian c = 2π**: interval [−1,1], cutoff Λ = 1, independent of the support window. The eigenvalues are λ(0..5) = 0.999971, −0.979485, 0.524086, −0.0589766, 0.00273233, −7.6e-5 (after (68)). Pairs-of-projections theory (Lemma 4.2) gives Thm 4.7: Tr(ϑ(f)S) = W_inf(f) + ∫f(ρ^{-1})ε(ρ)d*ρ, with ε given by (84). Footnote 7: only even prolates are used.
5. **Toeplitz analysis** (§5–6): N_I = −2ε'(1⁺)(Id − K_I), where K_I is a convolution kernel (Qε)(e^{|x−y|}) on L²(I), |I| ≤ log 2 (Prop 5.5), and ε'(1⁺) ≈ 22.9965 (p.6). Discretising on q^Z gives Toeplitz T_q (106) with exactly one eigenvalue above 1. A finite-rank model T is built from an infinite product h(z) (Lemma 6.4; m = 1732), with spectrum λ_max = 1.05158, λ_2 = 0.686494, λ_3 = 0.0288921 (127). The error is ‖K_I − T‖ ≤ ε_1 ≈ 0.00122 (134), and ⟨ζ|ξ_0⟩ ≈ 0.94865 (Fact 6.5). Conditioning on ξ_0 (the constant function, which corresponds to ĝ(0)) gives Lemma 6.10 and then Thm 6.11.
6. **Numerical input:** items 4 and 5 are floating-point values, and the text has no "interval/rigorous/certified" claim (grep). Whether the proof is certified is UNVERIFIED.

## 3. Primes, and going past the window

CC1 uses no primes; the window was chosen so that "rational primes are not involved" (p.2, App. B (149)). Extension past log 2 is stated only as a programme: run the same positivity in the semilocal framework for places {∞, 2, …, p} and support (p^{-1}, p) (p.2). The abstract says "all the ingredients … make sense in the general semi-local case, where Weil positivity implies RH." Beyond the window, CC2 reports numerics only:
- §2.2: −W_2 restores positivity on [log 2, log 3).
- §2.3: at 2L = log 3, positivity holds only for real p within less than 1e-3 of 2.
- §2.4: dropping any prime power past its threshold breaks positivity (shown up to μ ≈ 7).
- §2.5: exponentially small eigenvalues, e.g. 2.389e-48 at μ = 11.

CCM intro (p.2–3) frames semilocal positivity as a future strategy: compare the automatically positive trace functional of a semilocal prolate operator with the Weil functional.

## 4. Matching a Gram-vs-prolate experiment

- **CC1 makes no such comparison.** Its prolates (c = 2π) live in the dilation variable v ∈ L²(R)_ev, not in u = log x, and the bandwidth does not depend on the window. The archimedean-only object on [−a, a] = [−½ log 2, ½ log 2] is K_I. Its top eigenvector is ζ = ψ/‖ψ‖, where ψ = (log 2)^{-1}ĥ(x/log 2) (Lemma 6.4, Fig. 14). For an **archimedean-only Gram**, compare against ζ (or against −2ε'(1⁺)(Id − K_I) directly), not against PSWFs in u.
- **CC2 §3 is the one to match.** Use the **full** semilocal Gram: poles + W_inf + primes ≤ e^{2L}, on L²([−L, L], du) with a = L, λ = e^L, μ = e^{2L}. Split it by u ↦ −u parity (Lemma 2.6). The prolates are ψ_m(q) = PS_{2m,0}(2πμ, q/λ) on q ∈ [−λ, λ] in the **additive** variable q = e^u, with band [−λ, λ] under the kernel e^{2πiqy}. That means **Slepian c = 2πλ² = 2πe^{2L}**. Then:
  1. Form φ_n = ψ_nψ_0(0) − ψ_0ψ_n(0) (and the analogue for odd n).
  2. Map through E: u^{1/2}Σ_{1≤r<λ/u} φ_n(ru) on [λ^{-1}, λ] (eq (3.4)).
  3. Gram–Schmidt within each parity class.
  4. Compare with the eigenvectors of the *smallest* eigenvalues.

  Only n ≤ ν(μ) ≈ 2μ − 1 are valid, and agreement is expected only when μ > m (p.27; plots cover μ ∈ [3.5, 11]). **In our window μ ≤ 2**, so ν ≤ 3. This regime lies outside what CC tested, and I would not expect a match there.
- Related (abstract only): Connes–van Suijlekom arXiv:2511.23257. If such a form on L²([−L/2, L/2]) has a simple isolated lowest eigenvalue with an even eigenvector ξ, then all zeros of ξ̂ are real. This is a cheap check to run on Gram eigenvectors.

## 5. What CCM (2310.18423) proves

- **Thm 3.1:** the Hardy–Titchmarsh unitary V = M∘U maps L²(R)_ev → L²(R, dm), with dm = (2π)^{-3/2}|Γ(¼ + is/2)|²ds. It sends the Hermite functions h_{2n} to orthogonal polynomials and the scaling operator S to multiplication by s. In this picture, V W_λ V* = −s² + 2πλ²(4N+1) − ¼ (14). The Jacobi matrices are given in Props 3.4 and 3.5.
- **Prop 3.6:** F_μ(E(ψ_ℓ^±)) = R_ℓ^±·Ξ. The spectrum of multiplication by s on H_{≤1} modulo the closure of the span of these functions is {s : ½ + is a nontrivial zero}. This realises *all* nontrivial zeros, off the line included, so it says nothing about RH.
- **Thm 1 (Props 4.1 and 4.2):** the semilocal canonical form, with measure ∏_{v∈S}|L_v(½ − is)|²ds. **Thm 2:** θ_S gives a hilbertian isomorphism of Sonin spaces S_λ(R) → S_λ(X_S), which is the stability of Sonin spaces under enlarging S. The Jacobi coefficients for general S, and a second candidate for the semilocal prolate operator, are deferred to a forthcoming paper.
- **UV statement (CM 2112.05500, abstract):** the self-adjoint prolate W, restricted to the complement of J, has negative eigenvalues whose *ultraviolet asymptotics* reproduce those of the squared zeros. The eigenfunctions lie in the Sonin space. This is asymptotic counting, not exact equality. The infrared side is the CC2 spectral-triple numerics (31 zeros) together with the ζ-cycle theorem (CC2 Thm 1.1).
- **How this differs from positivity:** none of CCM, CM, arXiv:2207.10419 or arXiv:2511.22755 (rank-one perturbed scaling triples; numerics plus determinant convergence to Ξ; abstract only) proves a Weil inequality. They are spectral *realisations*. CC1 remains the only proved positivity statement, and it is archimedean-only with 2L ≤ log 2.

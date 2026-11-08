# PREREG_AMEND (track cm, SQ-2): items added by PLAN.md v2.1 §3 (IN FORCE), written before any computation

2026-11-05. PREREG.md is unchanged (md5 recorded in the report). This file adds the pre-registrations that PLAN v2.1 requires
(S3 revised, S4, T3, S2 precision). It is written before PARI, Arb or exact runs.

A1 (S2 precision: model and auxiliary class fixed once). Model: K' := K(E[12]) (Serre-Tate: good reduction at 𝔭 ∤ 3 over K(E[3]),
at 𝔭 ∤ 4 over K(E[4]); E_i only needs K(E[3])); 𝒜 := ℰ x_{O_{K'}} ℰ with ℰ the Neron model = abelian scheme over O_{K'}; 𝒜 is smooth,
proper, regular: a genuine arithmetic 3-fold. Metrics: Zhang canonical = Moret-Bailly cubical, rigidified along the zero section.
Auxiliary class: Ĥ := Ĥ_pol, the canonical-metrised polarisation O(E x 0 + 0 x E + Δ), nef with ample generic fibre (the Hodge-index
theorem's hypothesis); every other integrable Ĥ is reported through λ(Ĥ) (P2). ω̂ (Faltings metric) is NOT admissible as the
polarisation: ω_{A/K} is trivial on the generic fibre, so it fails the ampleness hypothesis; it is reported as data only.
Prediction: with Ĥ_pol, <D̂_α, D̂_β>_Ĥ = 0 for all α, β (λ(Ĥ_pol) = 0: three symmetric canonical bundles). The sign-carrying form
is the fibre form (λ(fibre) > 0), i.e. the geometric Hodge index of A_K; the arithmetic theorem contributes "0 ≤ 0".

A2 (S4: ℚ(√-5), both targets, pre-registered treatment). K_5 = ℚ(√-5), O = ℤ[√-5], h = 2, w = 2, Hilbert class field
H = K_5(i); E_1, E_2 the two curves with CM by O (conjugate j, defined over H), 𝔞 = (2, 1+√-5) the non-principal class,
Hom(E_1, E_2) ≅ 𝔞 as O-module with deg φ = N(φ)/N(𝔞).
Target (a), End(E_1) only: labels α ∈ O∖0, Γ_α ⊂ E_1 x E_1, Gram Γ_α·Γ_β = N(α-β) = (a-c)^2 + 5(b-d)^2 (exact), Mellin over α:
Σ_α (Γ_α·Γ_β) N(α)^{-s} = Z_1(s-1) + N(β) Z_1(s), Z_1 = Σ' (m^2+5n^2)^{-s} = the record's EP5 (RH-false, certified off-line zero
on record). Target (b), the isogeny-class sum: labels φ ∈ Hom(E_1,E_1) ⊔ Hom(E_1,E_2), Gram deg(φ-φ') on each block, degrees
summing to Σ_{𝔟} N𝔟^{-s} over all ideals = ζ_{K_5}(s)/... (Z_1 + Z_2)/w. Prediction: the construction behaves IDENTICALLY on (a)
and (b) and on ℤ[i]: the arithmetic Gram is N(α-β)·λ(Ĥ) (P2 holds verbatim: the [2]^* argument does not use the class number),
the normalised kernel is |r|+|r|^{-1}-2cos(arg r) on each block, spectrum = Hodge characters, no |r|^{it}. The construction does
NOT fail at an Euler-product step on target (a): its only working part, the Mellin transform of the degrees, reproduces EP5
exactly as it reproduces ζ_K, i.e. closure-rule clause (i) is NOT met by that transform (it does not detect the Euler product),
which DISQUALIFIES the transform as a mechanism (KT1: ζ_K appears as the definition of the label set). The named failing step is
the same on (a), (b) and on ℤ[i]: KT81 item 4, "relation to R is a theorem" (Theorem C: the Lefschetz spectrum of a genuine CM
variety is algebraic). Recorded as: FAIL at item 4 on every target, no pass anywhere, S4's "undefined" not claimed.
Falsifier: an exact computation on ℤ[√-5] labels giving a Gram not of the form N(α-β), or a signature other than (1,3,·)/(0,2,·).

A3 (S3 revised: what is special to the trivial character). The hyperbolic plane ℍ = span(E x 0, 0 x E), e_1·e_2 = 1, carries the
poles: Γ_α·(0 x E) = 1 = Tr(α | H^0), Γ_α·(E x 0) = N(α) = Tr(α | H^2); in the Gram form Q(g) = Σ g(α) ḡ(β) N(α-β)/(|α||β|) the
ℍ part is 2 Re(G(1) conj G(-1)), G(s) = Σ g(α)|α|^s, which is literally Theorem M's pole identity 2(D·e_1)(D·e_2) = Q_pole for
the trivial character (poles of ζ_K at s = 0, 1 = characters |r|^{±1} of the dilation group). The trivial character's Weil form
R_K sits NOWHERE in the primitive part: Q_prim(g) = -|G_+|^2 - |G_-|^2 with G_± = Σ g(α)(α/|α|)^{±1}, the infinity type of ψ_E
(m = ±1, t = 0), a rank-2 form. Prediction: this is exact, PROVED, and the same for every K of class number 1 and for ℤ[√-5].

A4 (T3). Global transfer: none (nothing converges to a Weil form, so no window-by-window or global transfer is claimed). K fixed:
yes, ζ_K is never split into ζ·L(χ_K) (it appears only as Σ N(α)^{-s}). K1 vs Γ_ℂ: R_K's archimedean kernel 2 Re ψ(1/2 + ir)
(Γ_ℂ(s) = 2(2π)^{-s}Γ(s)) does not occur in the Gram: the canonical archimedean part contributes 0 to the (α,β)-dependence
(P2), so the construction has no archimedean kernel to compare; recorded as a FAIL of K1-matching, not as a pass. Which form:
the Gram's natural domain is K^x/O_K^x (it sees arg r), i.e. the idele-class form's domain, not the norm-only restriction; its
spectrum is {|r|^{±1}, (r/|r|)^{±1}}, disjoint from the zero set of either form.

A5 (what is computed, in order; nothing else decides anything). (1) exact Gram signatures on ℤ[i], ℤ[w], ℤ[√-5] windows
(integer arithmetic); (2) the exact window falsifier of P3 and the Arb-certified comb distance; (3) PARI: periods, areas, local
reduction data, rank over K (data); (4) Arb: Faltings heights by Chowla-Selberg (data, enters only λ(ω̂)).

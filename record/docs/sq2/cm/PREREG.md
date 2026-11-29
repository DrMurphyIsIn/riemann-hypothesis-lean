# PREREG: track cm (SQ-2), CM endomorphism-graph pairing on E x E

2026-11-05, written before any computation. RULES.md eac63f88, PLAN.md 221ed602 bind. conjecture1_proved = False.

## Objects

- E_i : y^2 = x^3 - x over K = Q(i), End(E_i) = Z[i], CM by O_K, class number 1, bad reduction only above 2 (conductor 32 over Q).
- E_w : y^2 = x^3 + 1 over K = Q(sqrt(-3)), End(E_w) = Z[w], w = e^{2 pi i/3}, bad reduction only above 2 and 3 (conductor 36 over Q).
- A = E x E over K; the arithmetic 3-fold is the abelian scheme ℰ x_{O_{K'}} ℰ over O_{K'} for K' = K(E[12]) (good reduction
  everywhere, Serre-Tate), smooth hence regular and proper; intersection numbers over K are those over K' divided by [K':K].
- Classes: Γ_α (graph of α in O_K) and c(α) := Γ_α - (E x 0) - N(α)(0 x E), the projection to the orthogonal complement of the
  hyperbolic plane ℍ = span(E x 0, 0 x E) (the two pole classes of Z5 Theorem M; allowed subtraction under KT81 item 4).
- Pairing: Gillet-Soule arithmetic intersection on the 3-fold, with Moret-Bailly cubical = Zhang canonical (rigidified) metrics on
  the O(Γ_α) (forced, K1), against an auxiliary Hermitian line bundle Ĥ: <D, D'>_Ĥ := D̂ · D̂' · Ĥ.

## Predictions (each with its falsifier)

P1 (geometric Gram, EXACT). Γ_α · Γ_β = N(α - β) on A_K (= deg(α - β) = number of fixed points of α - β). Hence the normalised Gram
N(α-β)/sqrt(N(α)N(β)) = |r| + |r|^{-1} - 2 cos(arg r), r = α/β: the DILATION law holds (depends on α/β only, equivalently on the
pair through α/β, not on α - β alone). Primitive part c(α)·c(β) = -Tr(α β̄): negative definite of rank 2 = rank_Z O_K.
Full Gram on any label set spanning NS: signature (1, 3, |S| - 4); primitive: (0, 2, |S| - 2).
Falsifier: exact integer computation of the signature of [N(α-β)] or [-Tr(α β̄)] on windows of labels gives another signature.

P2 (arithmetic Gram, PROVED in the memo). With canonical metrics, D̂_α · D̂_β · Ĥ = N(α - β) · λ(Ĥ) for EVERY Ĥ, where λ(Ĥ) is a
real number depending on Ĥ alone; in particular all triple products of the D̂_α vanish ([2]^* scaling 4^3 = 64 vs deg[2] = 16).
No finite-prime term (good or bad) and no archimedean (Neron function / Chowla-Selberg) term survives in the (α, β)-dependence:
the local terms sum to a K^x-equivariant global pairing. The auxiliary class only fixes the scalar λ: λ(fibre at 𝔭) = log N𝔭,
λ(archimedean fibre Ô(1)) = 1, λ(ω̂ with Faltings metric) = 2 [K':Q] h_F(E), a Chowla-Selberg Γ-product whose sign depends on the
normalisation of the Faltings metric (Faltings (i/2)∫ vs Deligne (i/2)(2π)^{-1}∫), so ω̂ is not a sign source (K1).
Falsifier: a written counter-argument to the [2]^*-scaling / projection-formula proof, or a cited theorem contradicting
h_can(A) = 0 for the abelian variety itself.

P3 (relation to R_K, PROVED in the memo: NOT AT ALL on the zero side). Mellin transform over α: Σ_α (Γ_α·Γ_β) N(α)^{-s} =
w (ζ_K(s-1) + N(β) ζ_K(s)) (the Tr term cancels under α -> -α): ζ_K appears only as the Epstein zeta function of the label
lattice = Hecke's theta series, i.e. through the DEGREES (definition-level, KT1), in the pole classes. The Gram kernel
k(r) = |r| + |r|^{-1} - 2 cos arg r is a sum of four characters of the dilation group K^x: |r|^{±1} (the two poles, s = 0, 1)
and (r/|r|)^{±1} (the infinity type of the Grossencharacter ψ_E, m = ±1, t = 0). No character |r|^{it}, t real nonzero (the
zeros of ζ_K, or of any L(s, ψ)), occurs; the same holds for the graph tower on E^k (kernel k(r)^k, Laurent polynomial in r, r̄).
Theorem M's pole identity 2(D·e_1)(D·e_2) = Q_pole HOLDS literally; its first identity -<D_g, D_g> = R_K(g * g̃) FAILS (rank 2 vs
infinite rank, Hodge spectrum vs zeros).
Falsifier (window, EXACT): a real scalar c with c · k_prim(1, β) = -Λ_K((β))/sqrt(N(β)) for β in {2, 3, 3+i} (Z[i]); predicted
impossible since k_prim(1, 3+i) = -2 cos(arg(3+i)) ≠ 0 while Λ_K((3+i)) = 0 ((3+i) = (1+i)(2-i) is not a prime power).
Also recorded (CERTIFIED): the tower-P4-style distance of the normalised primitive Gram to the -R_K comb on the window N(α) ≤ 10,
expected bounded away from 0 for every scalar.

P4 (Faltings heights, data; CERTIFIED). Period lattice of dx/y on E_i is 2ϖ Z[i], ϖ = Γ(1/4)^2/(2 sqrt(2π)) (lemniscate constant),
so A(E_i) = (i/2)∫ω∧ω̄ = 4ϖ^2 = Γ(1/4)^4/(2π); stable minimal discriminant over K' forces |u|^2 = 64^{1/6} = 2, so
h_F(E_i) = -(1/2) log(Γ(1/4)^4/(4π)) in Faltings' normalisation. For E_w: A = c Γ(1/3)^6/π^2-type by Chowla-Selberg, |u|^2 =
432^{1/6}; the value is computed, not predicted. Falsifier: PARI's E.area disagrees with the closed form beyond 1e-30 (then
PREREG_AMEND records the correct lattice; nothing downstream depends on it).

P5 (Hodge index, sign). Geometric Hodge index on the fibre A_K (NS rank 4): (+) on the ample direction E x 0 + 0 x E, (-) on
ℍ^⊥ = c(End) and on E x 0 - 0 x E: so the primitive part is NEGATIVE definite: the "right" sign, of bounded rank 2.
Arithmetic Hodge index (Yuan-Zhang Thm 1.3 / Moriwaki) on the 3-fold: the symmetric canonical classes pair to 0 (≤ 0 trivially);
the only non-zero arithmetic sign is the Neron-Tate height on Pic^0 (Faltings-Hriljac shape), -ĥ ≤ 0, which for E_i over Q(i)
(rank 0, predicted) is identically 0 on torsion.
Falsifier: PARI gives rank E_i(Q(i)) > 0 (then the Pic^0 part is -Tr(αβ̄)-weighted ĥ(P), still Hodge spectrum, still rank 2 r).

P6 (K3, per object; item 6 of KT81). The construction takes no L-function as input: it is a function of (K, E) only. On DH, EP5,
W and W_T the closure-rule clauses are UNDEFINED (Amendment F6): met vacuously; on ζ_K it is consistent with the zeros trivially
(it does not see them). It does not distinguish ζ_K from L(s, ψ) mechanically: ζ_K-data (N𝔭^k = Γ_{π^k}·(E x 0)) and ψ-data
(a_𝔭 = -c(π_𝔭)·c(1)) are both Lefschetz COUNTS, neither gets an explicit formula from the geometry (S3: no step special to ζ_K).

P7 (bad fibre data, not decision-relevant). PARI's Kodaira type and Tamagawa number of E_i at (1+i) and of E_w at (sqrt(-3)),
(2) are recorded; they do not enter the Gram (P2).

## Verdict predicted against KT81 + S1-S3

Items 0-3 met (exact statement; horizontal curves ker(α-β) through every fibre). Item 4 FAILS at "relation to R_K is a theorem":
the theorem proved is that there is none (P3). Item 5 moot (rank 4 bounded). Item 6 vacuous (P6). Item 7 nothing to collapse.
S1 not met (ζ_K-content is definition-level; primitive content is ψ_E's infinity type). S2 met vacuously (genuine abelian scheme;
arithmetic form 0 on the classes; the non-zero sign is the geometric Hodge index of the fibre). S3: no step special to ζ_K; the
failing step is located at item 4 (Theorem C: Lefschetz spectrum of a genuine CM variety is algebraic). Gate: NO.

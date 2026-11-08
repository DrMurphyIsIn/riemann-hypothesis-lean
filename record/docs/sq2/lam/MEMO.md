# SQ-2 track lam: genuine proper arithmetic varieties with commuting Frobenius lifts — classification, graph intersections, dilation law, ζ-content (memo v1, 2026-11-05)

conjecture1_proved = False. Nothing here is progress on RH. RULES.md eac63f88 and PLAN.md v2.1 (§3 in force) bind; KT81 by
reference. PREREG.md 15ff9fe4 was written before any computation and is unchanged. Labels per RULES.md. AI work, unaudited.

## 0. Summary (verdict first, 10 lines)

1. **Classification (CITED-READ).** Over ℤ (Frobenius lifts ψ_p for all p ∤ M) the proper λ-schemes are toric varieties, their
   Λ-quotients (Chebyshev line, Wieland's nodal ℙ¹, group-invariant subrings) and the zero-dimensional ones (sub-Λ-rings of
   products of ℤ[x]/(xⁿ−1), Borger–de Smit Thm 0.1, Cor 0.3); NO curve of genus ≥ 1 over ℤ[1/M] (Borger 0906.3146 §2.9) and, for
   smooth proper X, only abelian Artin–Tate motives with h^{i,j} = 0 for i ≠ j (Borger Thm 0.1): no H¹, no abelian scheme. Over
   O_K (ψ_𝔭 for primes 𝔭 ∤ 𝔤 of O_K) the new class is CM abelian schemes with ψ_𝔭 = π_𝔭 (Borger §7.9; Gurney Thm 4.2.8: a CM
   elliptic curve over O_L[1/𝔤] has a Λ-structure iff it is of Shimura type; class number one: every E/K) and their quotients
   (Lattès ℙ¹). The CM class is the only class with positive genus. (§2)
2. **Graphs (PROVED + COMPUTED).** On E ×_{O_K} E, Γ_α ∩ Γ_β = E[α−β]; the geometric Gram is N(α−β) = Nα + Nβ − 2Re(αβ̄):
   rank 4, signature (1,3) (Hodge index by explicit factorisation; checked exactly on ℤ[i], ℤ[ω], ℤ[√−5] windows). Normalised
   by √(NαNβ) it obeys the DILATION LAW exactly: G̃ = F(𝔞/𝔟), F(𝔠) = |ψ(𝔠)−1|²/N𝔠^{1/2}, Dirichlet series
   ζ_K(s−½) + ζ_K(s+½) − L(s+½,ψ) − L(s+½,ψ̄). The primitive part (orthogonal to the hyperbolic plane ℍ = the two fibre
   classes) is −2|Σ c_𝔞 ψ(𝔞)|²: Hecke content only, ζ_K-blind; the Castelnuovo inequality is the tautology |Σcψ|² ≥ 0. (§3.2)
3. **Arakelov Gram with the archimedean part fixed by the geometry (PROVED; Yuan–Zhang Ex. 1.4(3) at source).** With Néron /
   cubical (canonical) metrics every triple product Γ̂_α·Γ̂_β·Ĥ on E×E, and every (2k+1)-fold product on E^k×E^k, is IDENTICALLY
   ZERO ([m]^* scaling m^{2(g+1)} against deg[m] = m^{2g}; equivalently the λ-structure's own equivariance ψ_𝔞^* = N𝔞 on
   canonical classes against deg ψ_𝔞 = N𝔞^{g}). S2 holds (Yuan–Zhang Thm 1.3, hypotheses checked) and is vacuous. (§3.3)
4. **The elliptic Habiro family (NEW on record; PROVED + COMPUTED).** The dilation-structured classes on the genuine arithmetic
   SURFACE E/O_K are the primitive 𝔞-torsion multisections T_𝔞 (the genus-1 twin of W2's cyclotomic C_d). Finite part:
   (T_𝔞·T_𝔟)_fin = φ_K(𝔞)·log N𝔭 if 𝔟 = 𝔞𝔭^k, 0 if 𝔞/𝔟 is not a prime power, at every good prime, split or inert (Lubin–Tate
   formal O_𝔭-module, Gurney 2.2.11(ii)); degree-normalised it is Λ_K(𝔞/𝔟)N(𝔞/𝔟)^{−1/2}, exactly when 𝔭 | 𝔞 and up to
   (1−N𝔭^{−1})^{−1/2} on the first step, i.e. ζ_K's prime side, as W2 §3 found for ζ. Checked exactly on 21 label pairs over
   ℤ[i] (gp resultants, out/lam_1c_postprocess.txt). The full Arakelov Gram (Faltings–Hriljac; NT height of torsion = 0) is the
   constant matrix Ô²·J, rank 1: the Λ_K prime side is cancelled EXACTLY by the archimedean Green's-function part (the product
   formula for elliptic units), as W2 §5.1 found for cyclotomic units. (§3.4)
5. **Answers.** ζ_K CAN appear, in the CM class only, and only in two places: the index monoid / hyperbolic plane (as a
   Dirichlet series, item 2) and the finite part of the torsion Gram (as Λ_K, item 4), where the geometry-fixed archimedean
   part mirrors it away. ζ itself appears in the toric class the same way (W2) and nowhere else. No λ-class has a primitive-part
   pairing with ζ or ζ_K content: S1 fails in every class; S2 is met only vacuously. The sign source at each level is genuine
   (Yuan–Zhang Thm 1.1/1.3 on E×E; Faltings–Hriljac on E/O_K), and genuine exactly where the Gram is zero or constant. (§4–5)
6. **Recommendation (§7).** Neither cm nor ltower should expect −R_K from Néron/cubical metrics: on the design as written the
   Gram is 0 (graphs) or rank 1 (torsion) at every level, by theorems. The precise obstacle is Proposition F (λ-trivialisation):
   with the λ-invariant (canonical) metrics — the K1 stance taken here, not a theorem (bb L2: Fubini–Study on ℙ¹_ℤ is natural
   and not λ-invariant, W2's rank-2 mirror) — λ-invariance kills every ARITHMETIC intersection number while leaving the
   GEOMETRIC ones (rank 4, Hecke) untouched. What survives is a calibration object, the elliptic Habiro harness (W2 §4 for ζ_K).

## 1. Sources (labels) and the record

CITED-READ this session (alphaXiv pages / local text, locations given inline): Borger, "Λ-rings and the field with one
element" 0906.3146 (twoleg/A/refs/global2/0906.3146.txt l.127–140 Thm 0.1; l.391–520 §2.1–2.9; l.1440–1470 §7.9); Borger–de Smit,
"Galois theory and integral models of Λ-rings" 0801.2352 (Thm 0.1, Thm 0.2, Cor 0.3, Thm 3.4, and the closing remark p.3 on
number-field analogues); Gurney, "Elliptic curves with complex multiplication and Λ-structures" (thesis, 1710.08674; Intro pp.
ii–vii; Prop 2.2.11; Cor 2.2.13; Prop 3.4.6; 4.1.11; 4.2 (4.2.4, 4.2.7, 4.2.8, 4.2.12); §4.3 summary p.95); Borger–Gurney,
"Canonical lifts and δ-structures" 1905.10495 (Thms A, B, C; Prop 2.5.2; Cor 5.1.3; Thm 5.2.2; Thm 6.2.1); Yuan–Zhang, "The
arithmetic Hodge index theorem for adelic line bundles I" 1304.3538 (Thm 1.1 (Faltings–Hriljac–Moriwaki), Def 1.2, Thm 1.3,
Example 1.4(3), §2.3 "M̄_0² = −2ĥ(M)", Thm A.1); Yuan–Zhang, "Adelic line bundles on quasi-projective varieties" 2105.13587
(Prop 4.1.2 projection formula; Thm 6.1.2(2), Thm 6.1.3 canonical adelic bundles, [m]^*L̄ = m²L̄ (symmetric) / mL̄
(antisymmetric), integrable; §A.1.3 Néron–Tate height vanishes on torsion; Thm 6.5.1 / Cor 6.5.5 Faltings–Hriljac; §A.5.2
"L̄_f is nef with top self-intersection 0").
CITED-RECORD: twoleg/A/landscape.md §4.6 (Witt ghost lengths (1+min v_p) log p, Δ-row Λ(n)n^{−1/2}); twoleg/W1/witt_ff.md §2
(the same over any Dedekind R, "principality not needed", l.83); twoleg/W2/witt_surface.md §1–§6 (cyclotomic C_d on A¹_ℤ, C_a·C_b =
φ(min) log p, degree normalisation, rank ≤ 2, mirror cancellation, λ_min < 0 for ζ); dq1/M1/memo.md §30 (toric ζ-blind);
sq1/tower/MEMO.md §1.3 table and Lemma H; sq1/GATE_SQ1.md; next1104/he/MEMO.md §5 (Theorem T); CORE.md ab5b4e7c (Sign source
over Z); sq1/rr Theorem R ((K + C_n)·C_n = log|d_n|).
FROM MEMORY (never load-bearing): the names "Siegel–Ramachandra / elliptic units" for the archimedean terms of §3.4; the
classical Lubin–Tate reference for the torsion valuations (re-proved here by Newton polygon); Künnemann's work on arithmetic
standard conjectures for abelian schemes (not needed: §3.3 uses only the projection formula).
Record check: no prior entry on Gurney, Borger–Gurney, Λ-structures on CM curves, or torsion-multisection intersections on
E/O_K (grep over the internal tree: Borger/Witt/Habiro only in twoleg, M1, qc1/Q3, har1, sq1/tower). Items 4 and Props C–F below are new.

## 2. Classification of genuine proper λ-schemes (task 1)

Definitions used (Borger 0906.3146 §1; Gurney Intro p. ii, CITED-READ). A Λ_ℤ-structure on a flat ℤ[1/M]-scheme X is a family
of commuting endomorphisms ψ_p (p ∤ M) with ψ_p ≡ Frob_p on X ⊗ 𝔽_p (Frobenius lifts); a Λ_{O_K,P}-structure on a flat
O_K-scheme is a family ψ_𝔞, 𝔞 ∈ P (a monoid of ideals, e.g. all 𝔞 prime to 𝔤), ψ_𝔞ψ_𝔟 = ψ_{𝔞𝔟}, with ψ_𝔭 the N𝔭-power Frobenius
on the fibre over 𝔭. Over a base S with its own Λ-structure, ψ_𝔭: X → σ_𝔭^*(X) lies over the base's Frobenius σ_𝔭 (Gurney
4.2.12); for S = Spec O_K (or any base with trivial σ) ψ_𝔭 is an endomorphism. For p-torsion-free schemes a Frobenius lift is the
same as a δ-structure (Borger–Gurney Prop 2.5.2), so "λ-structure" and "commuting δ-structures" coincide here.

### 2.1 Over ℤ (ψ_p for all p ∤ M)

| class | source | status |
|---|---|---|
| toric varieties (ℙⁿ, G_m^r × 𝔸^s, any fan): ψ_p = p-th power on the monoid | Borger 2.2, 2.4 (l.396–431) | exists; ζ-blind on record (M1 §30; W2) |
| Λ-quotients of toric: Chebyshev line (ℤ[t±1]^{t↦1/t}, ψ_p = Chebyshev T_p; Clauwens: the only other Λ-structure on 𝔸¹), invariants of G ⊂ GL_n(ℤ), nodal/cuspidal lines, Wieland's ℙ¹/(0∼∞) | Borger 2.5, 2.6 (l.432–500) | exist; genus 0 / singular; cohomology Artin–Tate |
| zero-dimensional: reduced Λ-rings finite over ℤ = sub-Λ-rings of ∏ ℤ[x]/(x^n−1) = finite sets with continuous Ẑ°-action; ℤ[μ_r] is the maximal Λ-order of ℚ[μ_r]; such a Λ-ring is a field only if it is ℚ | Borger–de Smit Thm 0.1, Thm 0.2, Cor 0.3; Borger 2.7 | exist; = W2's C_d configuration (the "F₁-points of G_m", Spec ℤ[x]/(x^N−1) = ∪ C_d) |
| flag varieties other than ℙⁿ | Borger 2.8 (Paranjape–Srinivas): not even one ψ_p | NON-example |
| curves of genus g ≥ 1 with smooth proper model over ℤ[1/M] | Borger 2.9: g ≥ 2 forces ψ_p an automorphism of finite order, contradiction with Frobenius; g = 1: ψ_p = ϕ + translation with ϕϕ̄ = p in End, so p is not inert in End ⊗ ℚ for every large p, impossible | NON-example (PROVED at source) |
| smooth proper X over ℤ[1/M] with a Λ-structure: Gal(ℚ̄/ℚ) acts on H^n_ét through its abelianisation, restricted to ℚ(ζ_N) a sum of powers of the cyclotomic character, and h^{i,j} = 0 for i ≠ j ("only abelian Artin–Tate motives can be defined over F₁") | Borger Thm 0.1 (l.127–140), §6 | consequence (PROVED, one line): h^{1,0} = 0, so Alb(X) = 0 and no abelian scheme over ℤ[1/M] carries a Λ_ℤ-structure; "ζ is never in a pure non-toric H¹" (twoleg/PLAN l.24) is this theorem |

Conclusion over ℤ: every proper λ-scheme is cohomologically toric/cyclotomic; the positive-genus escape does not exist over ℤ.

### 2.2 Over O_K, K imaginary quadratic (ψ_𝔭 for primes 𝔭 ∤ 𝔤 of O_K)

| class | source | status |
|---|---|---|
| CM abelian schemes X/R (R Dedekind, F ⊂ ℚ⊗End of degree 2 dim X): ψ_𝔪 := the unique π_𝔪 ∈ F ∩ End_R(X) inducing the q_𝔪-Frobenius on the fibre over 𝔪 (Serre–Tate); all π_𝔪 commute | Borger 7.9 (l.1446–1458) | exists; the only positive-genus class |
| CM elliptic curves: E/Spec(O_L[1/𝔤]) (L/K abelian) admits a Λ_{P,S}-structure ⟺ a canonical one ⟺ E/L is of Shimura type (L(E[tors])/K abelian) ⟺ ρ_{E/L} factors through G(K^ab/L); such E exist over the Hilbert class field H; for h_K = 1 every E/K qualifies; a Shimura-type E/H has no good reduction everywhere (so 𝔤 ≠ O_K whenever h_K > 1); ψ_𝔭 = ν_𝔭 ∘ i_𝔭 : E → E ⊗ 𝔭^{−1} ≅ σ_𝔭^*(E) | Gurney Thm 4.2.8, Intro Thm (i)–(ii), 4.2.4, 4.2.12, Cor 2.2.13 | exists; for non-principal 𝔭 the graph of ψ_𝔭 lies in E × σ_𝔭^*E (another curve of the isogeny class), not in E × E — the S4 point, §6 |
| moduli: M_CM and the universal E → M_CM carry Λ-structures (canonical lifts to big O_K-typical Witt vectors at ALL primes of O_K) | Gurney Thm 4.1.11, Intro p. iv | zero-dimensional base: M_CM^{(𝔣)} coarse = Spec O_{K(𝔣)}[𝔣^{−1}] (ray class fields) |
| quotients: E/Aut(E) = ℙ¹ with the Lattès Λ_{O_K}-structure; "explicit class field theory for K in terms of Λ_R-structures on ℙ¹" | Borger 7.9; Gurney §4.3 (p.95: the quotient of the universal curve is ℙ¹_{M_CM}) | exists; genus 0; its torsion images are the Weber-function values |
| zero-dimensional: finite étale O_K[1/𝔣]-schemes with Λ_{P,S}-structure = products of Spec O_{L_i}[1/𝔣], L_i/K finite ABELIAN; the structure is unique (ψ_𝔭 = Artin symbol) | Gurney Prop 3.4.6; Borger–de Smit p.3 remark | exists; = ray-class-field analogue of the cyclotomic C_d |
| base changes of the ℤ-classes (toric etc.) | Borger 2.3 | exist; ζ-blind as before |
| real quadratic R: ΛR-structures on ℙ¹ not from Λ_ℤ "unlikely" (Ritt); surfaces: open | Borger 7.9 (l.1461–1470) | open question at source; not a candidate here |
| p-adic / local: an abelian scheme over W(S) with a δ-structure is the canonical lift of an ORDINARY abelian scheme and the lift is unique (Thm A, Thm 5.2.2); polarised case algebraises (Thm C, 6.2.1) | Borger–Gurney | local uniqueness: a Frobenius lift at p on an abelian scheme forces ordinary reduction at p and the Serre–Tate lift; globally this is the CM condition of 2.9/7.9 |

Conclusion (task 1): the genuine proper λ-schemes with positive genus are exactly the CM abelian schemes over (abelian extensions
of) their CM / reflex fields, with ψ_𝔞 the Hecke-character endomorphisms (and isogenies E → E ⊗ 𝔞^{−1} across the class group),
plus their finite quotients. Everything else is toric/cyclotomic. This agrees with the PLAN §1 design argument and sharpens it:
the ψ_𝔞 are labelled by IDEALS, with ψ_𝔞ψ_𝔟 = ψ_{𝔞𝔟} (the dilation composition law PLAN §1 asks for), and for h_K > 1 the
Frobenius lifts at non-principal primes change the curve.

## 3. Per class: graphs, intersections, dilation law, L-function (task 2)

### 3.1 Toric class (CITED-RECORD; one new line)
On ℙ¹ with ψ_m: x ↦ x^m the graphs Γ_m ⊂ ℙ¹×ℙ¹ have bidegree (1,m), Γ_m·Γ_n = m + n (geometric), with intersection scheme
{0, ∞} (multiplicity min(m,n) each) ∪ μ_{|m−n|} (PROVED, one line). So the graph family's intersections are "additive"
(x^m = x^n ⟺ x^{m−n} = 1) and the arithmetic content of Γ_m ∩ Γ_n on ℙ¹_ℤ × ℙ¹_ℤ is the cyclotomic scheme μ_{|m−n|} = ∪_{d | m−n}
C_d, whose points have Weil height 0: the arithmetic Gram with any symmetric metric is (m+n)·const + metric constants, ζ-blind
(M1 §30). The Λ-pattern lives NOT in the graph family but in the TORSION family C_d (= Borger's ghost graphs, W2 §1.1):
C_a·C_b = φ(min)·log p iff b/a = p^{±k}, Δ-row Λ(n), degree-normalised Weil's Λ(n)n^{−1/2} up to (1−1/p)^{−1/2} on the first step
(W2 §2.1, §3, PROVED there), ĈH¹(ℙ¹_ℤ) ⊗ ℝ of rank 2 and mirror cancellation (W2 §5.1). L-function seen: ζ, through the index
monoid ℕ and Λ(n/m) in the finite part, mirrored at ∞. Dilation law: holds for C_d (W2) and for the normalised μ_{|m−n|} count
|m−n|/√(mn) = |√u − 1/√u|, u = m/n (PROVED, trivial). Sign: Faltings–Hriljac on ℙ¹_ℤ, vacuous (rank 2).

### 3.2 CM class, graph family on E ×_{O_K} E (Proposition A; PROVED + COMPUTED)
Setting. E with CM by O_K (any class number), α, β ∈ End(E) = O_K, Γ_α = {(x, αx)} ⊂ E × E over K̄.
(a) Γ_α ∩ Γ_β = {(x, αx) : (α−β)x = 0} ≅ E[α−β], transversal (tangent directions (1,α) ≠ (1,β) on Lie E, as α ≠ β act by their
    embedding), so Γ_α·Γ_β = deg(α−β) = N(α−β) for α ≠ β; Γ_α² = 0 by adjunction (K_{E×E} = 0, Γ_α ≅ E). Hence for all α, β:
      G(α,β) := Γ_α·Γ_β = N(α−β) = Nα·1 + 1·Nβ − 2 Re(α β̄).
(b) Rank and sign. G = x yᵀ + y xᵀ − 2 Re(z z*) with x_α = Nα, y_α = 1, z_α = α ∈ ℂ: rank ≤ 4; the quadratic form is
    Q(c) = 2(Σ c_α Nα)(Σ c_α) − 2|Σ c_α α|², signature (1,3) as soon as N, 1, Re, Im are independent on the window. COMPUTED exactly
    (sympy, scripts/lam_2_graph_gram.py e796bed3 → out/lam_2_graph_gram.txt 9fd4e941): windows |a|,|b| ≤ 3 in ℤ[i], ℤ[ω], ℤ[√−5]
    (49 classes each): rank 4, signature (+1, −3), kernel 45. This is the Hodge index theorem on E×E (NS(E×E) has rank 4 for CM E,
    and the graphs span it: Γ_α·f_2 = 1, Γ_α·f_1 = Nα, so the hyperbolic plane ℍ = span(f_1, f_2) is the x,y-plane, CORE's "two
    pole classes" of Z5 Theorem M).
(c) Dilation law, exact. G̃(α,β) := G/√(NαNβ) = |u−1|²/|u|, u = α/β (PROVED: N(α−β) = Nβ·N(u−1)). With the λ-labels 𝔞 ↦
    ψ(𝔞) := π_𝔞 (the Hecke character value, Borger 7.9 / Gurney 4.2.12; multiplicative in 𝔞), G̃(𝔞,𝔟) = F(𝔞/𝔟) with
      F(𝔠) = |ψ(𝔠) − 1|² / N𝔠^{1/2} = N𝔠^{1/2} + N𝔠^{−1/2} − (ψ(𝔠) + ψ̄(𝔠)) N𝔠^{−1/2},   F(𝔠^{−1}) = F(𝔠).
    So the geometric Gram depends only on the ratio 𝔞/𝔟, on EVERY pair (support = all ratios, not prime powers).
(d) L-functions seen. Σ_{𝔠 integral} F(𝔠) N𝔠^{−s} = ζ_K(s − ½) + ζ_K(s + ½) − L(s + ½, ψ) − L(s + ½, ψ̄) (PROVED, termwise). On the
    PRIMITIVE part (c ⊥ ℍ: Σ c_𝔞 N𝔞 = 0 = Σ c_𝔞) the form is Q(c) = −2|Σ_𝔞 c_𝔞 ψ(𝔞)|² ≤ 0: the Hecke character alone, the
    square of a Dirichlet polynomial of L(s,ψ) on the unitary line; ζ_K enters ONLY through the two pole classes (the Dirichlet
    series of N𝔞 and 1 over the index monoid, w·ζ_K for h_K = 1, PLAN §1). The Castelnuovo–Severi inequality transcribed from
    Weil's proof is |Σ c ψ(𝔞)|² ≥ 0, a tautology; it carries no zero information for ζ_K or for L(s,ψ). Local reading: for 𝔠 = 𝔭^k,
    N(ψ(𝔭^k) − 1) = #Fix(ψ_𝔭^k) = #E_𝔭(𝔽_{N𝔭^k}), so the Gram kernel at prime-power ratios IS the local Lefschetz count (the FF
    pattern N_k = q^k + 1 − Σα_i^k, one prime at a time), while at composite ratios it is #Fix(ψ_𝔠), a number no explicit formula
    uses. The record's M1 §3 level-2 obstruction ("one Frobenius per p, not one flow") is this statement in geometric form.
(e) What Weil's square needs and this one lacks. In C ×_{𝔽_q} C the graph Gram Γ_{F^m}·Γ_{F^n} = N_{|m−n|} is the prime side of
    ζ_C because the degree monoid {q^k} has ONE prime; over O_K the index monoid has infinitely many, and the von Mangoldt support
    (prime-power ratios) is produced only by the Witt ghost graphs (A §4.6, W1) or the torsion family (§3.4), never by graphs of
    endomorphisms, whose intersections are kernels ker(ψ_𝔞 − ψ_𝔟) — "additive" in the labels (Lemma, PROVED: for any two
    commuting endomorphisms of a group scheme, Γ_α ∩ Γ_β = ker(α − β)).

### 3.3 CM class, Arakelov Gram of the graphs with canonical metrics (Proposition B; PROVED, Yuan–Zhang at source)
Setting (S2 precision). X = E ×_K E, normal projective of dimension n = 2 over the number field K (or H); the symmetric bundles
L_α = O(Γ_α) ([−1]^*Γ_α = Γ_α since (x,αx) ↦ (−x,−αx)) with rigidification; their canonical adelic metrics L̄_α with
[m]^*L̄_α ≅ m² L̄_α, integrable (YZ book Thm 6.1.3, ε = +1); Ĥ the canonical adelic bundle of a symmetric ample H (nef: YZ book
Thm 6.1.1, 1304 §3.1; big: ample). Hypotheses of YZ 1304 Thm 1.3 for M̄ := L̄_α − (Γ_α·H/H²)Ĥ: M̄ integrable, Ĥ nef and big,
M·H = 0 on X_K: all hold; the theorem gives M̄²·Ĥ ≤ 0 — a genuine arithmetic Hodge index theorem at level E×E.
Theorem B. L̄_α·L̄_β·Ĥ = 0 for all α, β; hence M̄²·Ĥ = 0 and the whole canonical-metric Gram of the graph classes vanishes.
Proof. Projection formula for the finite morphism [m]: X → X of degree m^4 (YZ book Prop 4.1.2, d = 3): [m]^*L̄_α·[m]^*L̄_β·[m]^*Ĥ
= m^4 (L̄_α·L̄_β·Ĥ); multilinearity and [m]^*L̄ = m²L̄ give the left side = m^6 (L̄_α·L̄_β·Ĥ). So (m^6 − m^4)(…) = 0. ∎
Source: YZ 1304 Example 1.4(3) states exactly this for an abelian variety with f = [2]: "N̄_1^j · N̄_2^{n+1−j} = 0 for any j by
f^*N̄_i = 4N̄_i", and §A.5.2 of the book: "L̄_f is always nef with top self-intersection number 0". Same proof on E^k × E^k with
the product classes Γ̂_α = ∏ pr_i^*Γ̂_α^{(i)} (weights m^{2k}·m^{2k}·m² against deg[m] = m^{4k}) and on any abelian scheme with
any number of canonically metrised classes: a product of a_s symmetric and a_a antisymmetric canonical classes, a_s + a_a =
g + 1, scales by m^{2a_s + a_a} against deg[m] = m^{2g}, so it survives iff a_a = 2 (bb L3). The surviving term is the
Néron–Tate pairing of two Pic^0-type classes against g − 1 symmetric ones: L′(ψ)-territory, not ζ_K. On a surface (g = 2
for E×E over K) three symmetric classes never survive.
Consequences. (i) K1 "archimedean part fixed by the geometry" is met and makes the Gram 0; any non-zero Gram needs a non-canonical
metric, which is a parameter (K1, KT81 item 4). (ii) The cm track's planned quantities (Faltings heights, Chowla–Selberg, torsion
heights) cannot enter a canonical-metric graph Gram: the Faltings height is the degree of ω on the BASE (YZ book §2.6.3, 5.5.1),
not an intersection number of symmetric classes on E×E; canonical heights of torsion points are 0 (A.1.3). (iii) For the E^k
tower the geometric Gram is N(α−β)^k (Hadamard powers; rank grows polynomially in k, so Lemma W is not the geometric obstruction),
the arithmetic Gram is 0, and S2 for codimension-k graph classes (k ≥ 2) is the Gillet–Soulé arithmetic standard conjecture,
"still wide open" (YZ 1304 Intro, CITED-READ): S2 fails at every level k ≥ 2 independently of Theorem B.

### 3.4 CM class, torsion-multisection family on the arithmetic surface E/O_K (Propositions C–D; NEW; PROVED + COMPUTED)
Setting. E/O_L[1/𝔤] a CM elliptic curve of Shimura type with its Λ-structure (Gurney 4.2.8), L ⊇ H; for h_K = 1, E/K and L = K.
For an ideal 𝔞 prime to 𝔤 let T_𝔞 ⊂ E be the closed subscheme of points of exact annihilator 𝔞 (the "primitive 𝔞-torsion"),
finite flat of degree φ_K(𝔞) := #(O_K/𝔞)^× over the base, a horizontal divisor on the arithmetic surface E; T_𝔞 = ψ_{𝔞*}-type:
E[𝔞] = ker ψ_𝔞 (Gurney Intro p. iii: E[𝔞] = ψ_{𝔞*}(0_E) is a finite locally free Λ-scheme). These are the genus-1 twin of W2's
C_d = primitive d-torsion of G_m on 𝔸¹_ℤ, and they are indexed by the full ideal monoid, compatibly with ψ_𝔞 ∘ ψ_𝔟 = ψ_{𝔞𝔟}.
Proposition C (finite part). For 𝔞 ≠ 𝔟 prime to 𝔤 and 𝔭 ∤ 𝔤:
   (T_𝔞·T_𝔟)_𝔭 = φ_K(𝔞)·log N𝔭 if 𝔟 = 𝔞𝔭^k (k ≥ 1; symmetric in 𝔞,𝔟),   and 0 if 𝔞/𝔟 is not a power of 𝔭.
Hence (T_𝔞·T_𝔟)_fin = φ_K(min(𝔞,𝔟))·Λ_K(𝔞/𝔟)·[𝔞/𝔟 a prime power], where Λ_K(𝔭^k) = log N𝔭 — at every good prime, split
(ordinary reduction) or inert (supersingular reduction) alike.
Proof. Work over O_{L′}, L′ = L(E[𝔞𝔟]), where all points are rational, and divide by [L′:L] (base change multiplies intersection
numbers by the degree). At a prime 𝔓 | 𝔭 of good reduction the model is smooth, translation by −Q is an automorphism, so for
sections P ≠ Q: (P̄·Q̄)_𝔓 = (P̄−Q̄ · Ō)_𝔓 = v_𝔓(t(P−Q)), t the formal-group parameter, and P ≡ Q mod 𝔓 iff P − Q ∈ Ê. By Gurney
Prop 2.2.11: E[𝔩^∞] is étale for 𝔩 ≠ 𝔭 and Ê = E[𝔭^∞] is a Lubin–Tate O_{K_𝔭}-module (height one as O_𝔭-module, O_𝔭 = ℤ_p or ℤ_{p²}).
Write 𝔞 = 𝔭^a𝔞′, 𝔟 = 𝔭^b𝔟′ with 𝔞′, 𝔟′ prime to 𝔭 and decompose P = P′ + P_𝔭, Q = Q′ + Q_𝔭. Then P − Q ∈ Ê ⟺ P′ = Q′, which forces
𝔞′ = 𝔟′: no pair meets at 𝔭 unless 𝔞/𝔟 is a 𝔭-power. If 𝔟 = 𝔞𝔭^k, the meeting pairs are (P′ = Q′ ∈ T_{𝔞′}, P_𝔭 primitive
𝔭^{a+k}, Q_𝔭 primitive 𝔭^a): φ_K(𝔞′)·φ_K(𝔭^{a+k})·φ_K(𝔭^a) pairs, and P − Q = P_𝔭 − Q_𝔭 is a primitive 𝔭^{a+k}-torsion point of the
Lubin–Tate module. Lubin–Tate valuations (PROVED by Newton polygon, standard): [π](T) ≡ πT mod T², ≡ T^q mod π, so [π](T)/T =
T^{q−1} + π·(unit) has roots of valuation 1/(q−1) (v(π) = 1), and inductively a primitive π^k-torsion x has q·v(x) = v([π]x), i.e.
v(x) = 1/(q^{k−1}(q−1)), q = N𝔭. Summing, with v_𝔓 = e·v_𝔭 and Σ_{𝔓|𝔭} e f = [L′:L] (the valuation of P − Q is the same at every 𝔓
over 𝔭, depending only on its exact order): (T_𝔞·T_𝔟)_𝔭 = φ_K(𝔞′)φ_K(𝔭^a)·φ_K(𝔭^{a+k})/(q^{a+k−1}(q−1))·log N𝔭 = φ_K(𝔞) log N𝔭. ∎
Degree normalisation (as W2 §3, e_d = φ(d)^{−1/2}C_d). With t_𝔞 := φ_K(𝔞)^{−1/2}T_𝔞: (t_𝔞·t_{𝔞𝔭^k})_fin = log N𝔭·√(φ_K(𝔞)/φ_K(𝔞𝔭^k))
= Λ_K(𝔭^k)·N(𝔭^k)^{−1/2} exactly when 𝔭 | 𝔞, and times (1 − N𝔭^{−1})^{−1/2} when 𝔭 ∤ 𝔞 (the totally ramified first step
K(E[𝔞𝔭])/K(E[𝔞]) of degree N𝔭 − 1). So the finite part is ζ_K's prime side Λ_K(𝔞/𝔟)N(𝔞/𝔟)^{−1/2} with W2's local Euler-factor
defect, supported on prime-power ratios. The DILATION LAW (a function of 𝔞/𝔟 alone) therefore holds EXACTLY only on pairs
with 𝔭 | 𝔞; on the first step of each 𝔭-chain (𝔭 ∤ 𝔞) the factor (1 − N𝔭^{−1})^{−1/2} depends on the base point 𝔞, as W2 §3
found for the cyclotomic family (bb L1). With the normalisation N𝔞^{−1/2} in place of φ_K(𝔞)^{−1/2} the weight becomes
φ_K(𝔞)/N𝔞·log N𝔭-type, i.e. the record's Habiro rule r = φ(m)/m (sq1/habiro R0) transposed to ζ_K.
COMPUTED (confirmatory, pre-registered P4). E: y² = x³ − x over ℤ (CM by ℤ[i], bad reduction only at 2), labels m ∈ {3, 7, 9, 11,
21, 27, 33} (inert primes, so annihilator (m) = ℤ-order m), Ψ_m = primitive m-division polynomial in x (degree φ_K((m))/2),
|Res(Ψ_m, Ψ_n)| by gp (scripts/lam_1_elliptic_habiro.gp 4d38d4a1 → out/lam_1_elliptic_habiro.txt 47182223; post-processing
scripts/lam_1c_postprocess.py 5ca6d9b4 → out/lam_1c_postprocess.txt 6503ae8f). Conversion of Proposition C to the ℤ-resultant:
factor ½ for x = E/±1 ((D_𝔞·D_𝔟)_{ℙ¹} = ½(T_𝔞·T_𝔟)_E), factor ½ for base change ℤ → ℤ[i] (the ℤ[i]-number is 2× the ℤ-number), and
log N𝔭 = 2 log p for p inert: predicted v_p(Res) = φ_K((m_min))/2 when n/m = p^k (p inert), and odd part 1 otherwise. Result: all
21 pairs match (e.g. (3,9): 3^4; (3,27): 3^4; (3,21): 7^4; (7,21): 3^24; (9,27): 3^36; (11,33): 3^60; (3,7), (7,27), (9,21), (21,33), …:
odd part 1), with the remaining factor a pure power of 2 (v_2 = deg Ψ_m·deg Ψ_n, the bad prime, outside the hypotheses). The gp
script's own "predicted" column used exponent φ_K(𝔞) (the ½·½ conversion omitted) and is superseded by the post-processing; the
pre-registered E/O_K statement is the one confirmed. (out/lam_1b_* is a redundant smaller run, same data.)
Proposition D (full Arakelov Gram; the mirror). Take the admissible (Arakelov) metrics, equivalently Yuan–Zhang's canonical
adelic extension M̄_0 of a degree-0 class with π_*⟨M̄_0, V⟩ = 0 for all vertical V (YZ book Thm 6.5.1 = Faltings–Hriljac; 1304
§2.3: M̄_0² = −2ĥ(M)). For P, Q torsion sections: ĥ(P − O) = ĥ(Q − O) = ĥ(P ⊕ Q − O) = 0 (A.1.3), so by polarisation
(P̂ − Ô)·(Q̂ − Ô) = 0 and (P̂ − Ô)² = 0; translation invariance of the admissible metric gives P̂² = Ô². Hence P̂·Ô = Ô² and
P̂·Q̂ = Ô² for all torsion sections: with good reduction everywhere (over O_L, L ⊇ L(E[𝔞𝔟]) as needed) the Gram of ALL torsion
sections is the constant matrix Ô²·J, and T̂_𝔞 ≡ φ_K(𝔞)·Ô numerically, so (T̂_𝔞·T̂_𝔟) = φ_K(𝔞)φ_K(𝔟)·Ô²: RANK ONE. With bad
fibres, T̂_𝔞 − φ_K(𝔞)Ô is a vertical class on the bad fibres, and the Gram is rank ≤ 1 + (number of non-identity components): still
bounded, and the bound is independent of the labels. (PROVED from the cited theorems.)
Corollary (mirror identity). (T_𝔞·T_𝔟)_∞ = φ_K(𝔞)φ_K(𝔟)Ô² − φ_K(𝔞) log N𝔭·[𝔟 = 𝔞𝔭^k]: the archimedean part (the sum of Arakelov
Green's functions between torsion points, i.e. −log of the elliptic-unit-type values) is minus the finite Λ_K-part up to the
constant. This is W2 §5.1's "mirror cancellation" (product formula for cyclotomic units) in genus one, and it is forced by the
Hodge index theorem itself (NT = 0 on torsion): the sign theorem is exactly what cancels the prime side. The only arithmetic
datum left is the single real number Ô² (= −Ô·ω̂, the Faltings-height-type constant).
L-function seen: ζ_K, as Λ_K in the finite part (all primes, all classes — the family cannot see a partial zeta such as EP5),
mirrored at ∞; after the mirror, none. Sign: Faltings–Hriljac (YZ Thm 1.1, n = 1), genuine and vacuous (rank 1).

### 3.5 Zero-dimensional class (CITED-RECORD + Gurney 3.4.6)
Spec O_L[1/𝔣], L/K abelian, with ψ_𝔭 = Artin symbol: the "graphs" are points; the intersection theory is that of the arithmetic
curve (differents, discriminants): sq1/rr Theorem R ((K + C_n)·C_n = log|d_n|) is the cyclotomic instance. ζ-blind beyond the
index set; it is the BASE of the torsion family of §3.4 (K(E[𝔣]) = ray class fields), not a square.

### 3.6 Borger's Witt square over O_K (not a variety; CITED-RECORD)
Spec W_{O_K,P}(O_K): ghost graphs Γ_𝔞 meet with length (1 + min v_𝔭)·log N𝔭 iff 𝔞/𝔟 = 𝔭^{±k} (A §4.6 over ℤ; W1 §2 for any
Dedekind R, "principality not needed", l.83, PROVED there): Δ-row Λ_K(𝔞)N𝔞^{−1/2}. It is 1-dimensional, embeds in no regular
surface (W2 §2.2), and has no sign. It is the only object in Borger's framework whose graph intersections carry the prime side
un-mirrored, and it fails S2 by construction.

### 3.7 Classification table (task 2 deliverable)

| class | genuine? | graphs Γ_{ψ_𝔞} meet in | geometric Gram | dilation law | Arakelov Gram, metric fixed by geometry | L-function seen | sign source (S2) |
|---|---|---|---|---|---|---|---|
| toric ℙ¹_ℤ, graph family | yes (3-fold ℙ¹×ℙ¹ over ℤ) | {0,∞} ∪ μ_{|m−n|} | m + n | normalised μ-part yes | const·(m+n) + metric constants; ζ-blind (M1 §30) | ζ only via index set | Yuan–Zhang Thm 1.1 (Moriwaki), vacuous |
| toric, torsion family C_d on ℙ¹_ℤ (W2) | yes (surface) | C_d ∩ C_e over p iff e/d = p^{±k} | φ(min) log p | yes (W2 §3) | rank ≤ 2, finite part mirrored by Σ log|Φ_d(ζ)| (W2 §5.1) | ζ: Λ(n/m) in finite part, cancelled | Faltings–Hriljac on ℙ¹_ℤ, vacuous |
| zero-dimensional (cyclotomic / ray class) | yes (curve) | points | — | — | differents (rr Thm R) | none (index set only) | — |
| CM E ×_{O_K} E, graph family (§3.2–3.3) | yes (3-fold over O_K) | E[α−β] | N(α−β): rank 4, sig (1,3) | EXACT: F(𝔞/𝔟) on all ratios | ≡ 0 (Thm B) | ζ_K(s±½) in ℍ; L(s,ψ),L(s,ψ̄) on the primitive part; no Λ_K | Yuan–Zhang Thm 1.3 (hypotheses checked), vacuous |
| CM E^k × E^k, diagonal graphs | yes | E^k[α−β] | N(α−β)^k | exact | ≡ 0 (Thm B); S2 for codim k ≥ 2 = Gillet–Soulé conjecture, open | as above | OPEN (conjecture) |
| CM E/O_K, torsion family T_𝔞 (§3.4, NEW) | yes (surface) | T_𝔞 ∩ T_𝔟 over 𝔭 iff 𝔟/𝔞 = 𝔭^{±k} | φ_K(min) log N𝔭 | exact only for 𝔭 | 𝔞: Λ_K(𝔞/𝔟)N^{−1/2}, times (1−N𝔭^{−1})^{−½} on the first step (W2's defect) | rank 1 (Prop D): finite Λ_K-part mirrored exactly | ζ_K: Λ_K in finite part, cancelled | Faltings–Hriljac, vacuous |
| Lattès ℙ¹_{O_K} | yes (surface) | images of the above under E → E/±1 | halves of the above | as above | as above | as above | as above |
| Witt square W_{O_K}(O_K) (§3.6) | NO (curve, non-planar) | Spec O_K/𝔭^{1+min v} iff 𝔞/𝔟 = 𝔭^{±k} | (1+min v_𝔭) log N𝔭 | yes | none | ζ_K: Λ_K, un-mirrored | none |

## 4. Can ζ or ζ_K appear, and in which class (task 3)

- ζ: only in the toric/cyclotomic class, as the index monoid ℕ and as Λ(n/m) in the finite part of the cyclotomic Gram (W2),
  cancelled by the archimedean mirror; never in a primitive-part form with a sign (W2 §5.1, rank ≤ 2).
- ζ_K (K imaginary quadratic): only in the CM class, in two ways. (i) Graph family: as the Dirichlet series ζ_K(s ± ½) of the two
  pole classes N𝔞, 1 (the index monoid; Σ N(α)^{−s} = w ζ_K for h_K = 1, PLAN §1), with the primitive part Hecke-only
  (Prop A(d)). (ii) Torsion family: as the von Mangoldt function Λ_K(𝔞/𝔟) in the finite part (Prop C) — the first instance on
  record of ζ_K's prime side on a genuine arithmetic surface of genus one — cancelled exactly by the Arakelov archimedean part
  (Prop D). In neither way does ζ_K's Weil form R_K appear in a pairing with a non-vacuous sign.
- What is special to the trivial character (S3). The trivial character enters the CM construction ONLY through the hyperbolic
  plane ℍ = span(f_1, f_2) (the fibre classes with Γ_𝔞·f_1 = N𝔞, Γ_𝔞·f_2 = 1), whose Gram is the pole pair ζ_K(s ± ½), and through
  the torsion finite part Λ_K. R_K sits nowhere in the pairing: the primitive part of the graph Gram is −2|Σ c ψ|² (Hecke only) and
  the primitive part of the torsion Gram is 0. There is no step at which GRH for L(s,ψ) could be "used"; the construction never
  reaches a zero of anything (consistent with the record's SYNTHESIS note 2: zero-seeing objects carry no sign, signed objects
  see no zeros).

## 5. Sign at each level: which theorem, and is it genuine (task 4)

| level | variety | theorem (at source) | hypotheses checked | what it says here |
|---|---|---|---|---|
| E×E, graph classes | normal projective surface over K; canonical adelic metrics | Yuan–Zhang 1304.3538 Thm 1.3 (M̄ integrable, L̄ nef & big, M·L = 0 ⇒ M̄²L̄ ≤ 0); Thm 1.1 (Faltings–Hriljac–Moriwaki) on a regular model | integrable and nef by YZ book Thms 6.1.1/6.1.3; M·H = 0 by subtraction | M̄²Ĥ = 0 (Thm B): sign genuine, vacuous |
| E^k×E^k, k ≥ 2, graph classes (codim k) | abelian 2k-fold | Gillet–Soulé arithmetic Hodge index conjecture in codim k: OPEN (YZ 1304 Intro) | — | S2 FAILS (no theorem); geometric Hodge–Riemann holds over ℂ |
| E/O_K, torsion multisections | arithmetic surface, good reduction model (Gurney: Shimura type over K(𝔣) with E[𝔣] constant has a global minimal model away from 𝔣; h_K = 1: E/K) | Faltings–Hriljac: YZ 1304 §2.3, YZ book Thm 6.5.1 (M̄_0² = −2ĥ(M) ≤ 0) | deg M = 0; NT height of torsion = 0 (A.1.3) | Gram = Ô²·J: sign genuine, vacuous; the sign theorem IS the mirror |
| ℙ¹_ℤ, cyclotomic (W2) | arithmetic surface | Faltings–Hriljac | — | rank ≤ 2 (W2 §5.1): vacuous |
| Witt square | not a variety | none | — | S2 fails |

So: at every level where the variety is genuine and the metric is the one fixed by the geometry, the sign theorem applies with
its hypotheses satisfied, and its conclusion is an equality 0 = 0 (graphs) or a rank-one identity (torsion). The sign is never
"posited" in the λ-classes; it is also never informative. Proposition F below says why this is not an accident.

Proposition F (λ-trivialisation; PROVED, two lines). Let X be a polarised λ-scheme over O_K with ψ_𝔞^* acting on canonically
metrised symmetric classes by the scalar N𝔞 (YZ book Thm 6.1.2(2): an endomorphism commuting with [2] with f′^*L = q′L has
f′^*L̄ = q′L̄; for the graphs on E×E, (ψ_𝔞×ψ_𝔞)^*Γ_α = Σ_{t∈E[ψ(𝔞)]}(Γ_α + (0,t)) ≡ N𝔞·Γ_α). Then for any d+1 such classes on
X of absolute dimension d+1 (d = dim X_K), the projection formula gives N𝔞^{d+1}·(product) = deg(ψ_𝔞)·(product) = N𝔞^{d}·(product),
so the product is 0. The geometric products (d classes, degree N𝔞^d on both sides) are unconstrained. Hence: with the
λ-INVARIANT (canonical) metrics, λ-invariance annihilates every arithmetic intersection number of λ-eigenclasses while leaving
the geometric Gram (rank 4, Hecke) untouched. That the geometry-fixed metric IS the λ-invariant one is a K1 stance, not a
theorem (bb L2): on E the Arakelov admissible metric is translation-invariant and coincides with the canonical one, but on ℙ¹_ℤ
the Fubini–Study / admissible metric is geometry-natural and not λ-invariant under x ↦ x^p, and gives W2's rank-≤ 2 mirror, not 0. This is the precise obstacle for the CM design: the composition law that
PLAN §1 wanted (ψ_𝔞ψ_𝔟 = ψ_{𝔞𝔟}, "composes like dilations") and the archimedean part fixed by the geometry (K1) are the same
structure, and together they force the Arakelov Gram to zero.

## 6. Calibration (K3, S3, S4, T3), as pre-registered

- DH, Weng's W, W_T: UNDEFINED. No λ-scheme takes an L-function as input; the only arithmetic inputs are the degree function N
  on the index monoid and the Hecke character of E. (PREREG §2, unchanged.)
- EP5 / ℚ(√−5) (S4, bb T1). E of Shimura type over H = ℚ(√−5, i), CM by ℤ[√−5] = O_K, h_K = 2. Two targets, both DEFINED:
  (a) End(E) only: labels = principal ideals, ψ_𝔞 ∈ End(E); the graph Gram on E × E is Prop A with the index monoid restricted to
  principal 𝔠: its pole-plane Dirichlet series is the principal-class partial zeta ζ_{K,[1]}(s ± ½) = (1/|O_K^×|)Σ_{α ≠ 0}
  N(α)^{−s} = EP5-type (the Epstein zeta of m² + 5n²), and its primitive part is −2|Σ c ψ(𝔞)|² over principal 𝔞 (Hecke).
  (b) The CM isogeny class: ψ_𝔭 for non-principal 𝔭 is E → E ⊗ 𝔭^{−1} = σ_𝔭^*E (Gurney 4.2.12), so the family of graphs lives on
  the h_K² surfaces E_i × E_j; two graphs pair only on the same surface, i.e. when 𝔞/𝔟 is principal; the Gram is the direct sum over
  classes of principal-ratio Grams, with the index monoid of the pole classes = ALL ideals (ζ_K) and the kernel supported on
  principal ratios. Verdict: (a) targets EP5 and (b) targets ζ_{ℚ(√−5)}, and BOTH fail at the same named step — S1: the
  primitive part of the geometric Gram is the Hecke square, with no Λ-type prime side for either EP5 or ζ_K, and the canonical
  arithmetic Gram is 0 (Thm B, which does not know the class number). The construction therefore does not separate EP5 from
  ζ_K: recorded as an item-6 failure (bb Δ ac95ef38), not a pass, as pre-registered. For the torsion family (§3.4) T_𝔞 exists for
  all ideals 𝔞 of O_K and its finite part is Λ_K over all classes: it targets ζ_{ℚ(√−5)} only (it cannot produce EP5's partial
  prime side) and fails at Prop D, the same step as for ℚ(i).
- Per class, S3 and S4 (lead's request after v2.1; bb ac95ef38):

| class | S4: ℚ(√−5), what the λ-structure naturally computes | S4: whole isogeny class involved? | S3: what is special to the trivial character |
|---|---|---|---|
| toric / cyclotomic (ℙ¹_ℤ, C_d) | no CM field enters; base change to O_K gives the same object with the index monoid ℕ: neither EP5 nor ζ_K (ζ only) | no | ζ is the only character present: the index set ℕ and Λ(n/m) in the finite part (W2); nothing distinguishes it from a twist except the pole plane |
| zero-dimensional (Spec O_L, L/K abelian) | the ray class fields of K: all classes enter through Gal(K(𝔣)/K) ≅ Cl_𝔣; no Gram beyond differents (rr Thm R) | yes (Artin symbols of all ideals) | the trivial character = the unramified part (Hilbert class field); no pairing sees it |
| CM graphs, End(E)-only on E×E (§3.2–3.3) | EP5: the pole-plane Dirichlet series over principal ideals is ζ_{K,[1]} = EP5-type (must fail); it fails at S1 (primitive part Hecke-only) and Thm B (arithmetic Gram 0) | no (ψ_𝔭 for non-principal 𝔭 leaves E) | trivial character = the hyperbolic plane ℍ = span(f_1, f_2) only; R_{EP5} appears nowhere |
| CM graphs, isogeny-class family on ⊔ E_i × E_j (§6) | ζ_{ℚ(√−5)}: index monoid of the pole classes = all ideals; Gram kernel supported on principal ratios; same two failure steps (S1, Thm B): does NOT pass, and does not separate from the End-only case | yes (ψ_𝔭: E → E ⊗ 𝔭^{−1}; h_K² surfaces) | same: ℍ only; the class-group characters appear as the block structure over classes, never with a sign |
| CM torsion family T_𝔞 on E/O_H (§3.4) | ζ_{ℚ(√−5)} only: T_𝔞 exists for every ideal and the finite part is Λ_K over all primes of all classes; EP5's partial prime side is not producible; fails at Prop D (mirror) | yes (all ideals, one curve) | trivial character = the finite part Λ_K itself (the "Δ-row"); it is exactly what the archimedean mirror cancels |
| Lattès ℙ¹_{O_K} | as the torsion family (images under E → E/±1) | yes | as above |
| Witt square W_{O_K}(O_K) (§3.6) | ζ_{ℚ(√−5)} (ghost graphs indexed by all ideals, lengths Λ_K; W1 l.83: principality not needed); EP5 not producible | n/a (no variety) | Δ-row Λ_K(𝔞)N𝔞^{−1/2}, un-mirrored, unsigned |

- T3 (conditions on R_K): nothing converges to anything (rank 4 / rank 1 at every level); K is fixed throughout and ζ_K is
  never split into ζ·L(χ_K); K1 against Γ_ℂ's kernel 2Re ψ(½ + ir): the geometry-fixed archimedean part is 0 (graphs) or the
  torsion-circle mirror of Λ_K (torsion family), neither of which is Γ_ℂ's kernel — the same finding as W2 §5.1 ("torsion circle,
  not Γ_ℝ") in genus one. The form the construction "converges to" is the norm-only object by construction (labels are ideals),
  and it never leaves the pole plane.
- KT81 items on the λ-classes: 0 exact ✓; 1 labels ✓; 2 (α): every prime is met by two horizontal components in the torsion
  family (T_𝔞, T_{𝔞𝔭}) over a tower of levels ✓ (Prop C), and in the graph family only through E[α−β]; 3 (β) ✓ (the T_𝔞, the
  Γ_α are closed curves beyond fibres); 4 (γ): finite part derived (Prop C, Λ_K), archimedean part fixed by the geometry
  (canonical), but the relation to R_K is FALSE as a theorem (Gram 0 / const): fails; 5 moot; 6 above; 7 nothing collapses.

## 7. Recommendation to tracks cm and ltower (task deliverable)

- To cm. (1) Do not compute Faltings heights / Chowla–Selberg / torsion heights for the graph Gram: with Néron/cubical metrics
  every entry is 0 (Theorem B; one-line check: [m]^* scaling against deg[m]; YZ 1304 Example 1.4(3)). (2) The geometric Gram is
  closed-form (Prop A): N(α−β), rank 4, signature (1,3), dilation kernel F(𝔞/𝔟), Dirichlet series ζ_K(s±½) − L(s+½,ψ) − L(s+½,ψ̄),
  primitive part −2|Σcψ|²; nothing remains to be computed and nothing in it is R_K. (3) A non-zero arithmetic Gram needs a
  non-canonical metric, i.e. a parameter not fixed by the geometry (K1), or antisymmetric (Pic^0) classes, whose pairing is
  Néron–Tate, i.e. Gross–Zagier / L′(ψ, ½)-territory, not ζ_K. (4) If one computation is wanted, it is the torsion family: Prop C
  (finite part Λ_K, exact, with the (1 − N𝔭^{−1})^{−1/2} defect) and the mirror identity (Prop D), both now confirmed on ℤ[i]; the
  only "ζ_K harness" available is W2 §4 transposed (derived prime side with multiplicity √(φ_K(𝔞)/φ_K(𝔞𝔭^k)) grafted onto Weil's
  own archimedean term for ζ_K) — a calibration of whether ζ_K fails on windows as ζ did (λ_min < 0), explicitly posited, KT1.
- To ltower. (1) E^k with the diagonal action raises the GEOMETRIC rank (Hadamard powers N(α−β)^k) but the arithmetic Gram stays
  0 (Thm B) and S2 in codimension k ≥ 2 is the open Gillet–Soulé conjecture: no level k ≥ 2 can pass S2 today. (2) Level covers by
  torsion (base change to K(E[𝔣])) leave the torsion Gram rank ≤ 1 + (bad components) (Prop D); the archimedean fibres add only
  π^*Pic classes of zero self-pairing. (3) Isogeny covers [π^k] are λ-maps and preserve everything above. No λ-compatible tower
  raises the arithmetic rank of λ-eigenclasses: Lemma W cannot be met within the λ-classes with canonical metrics.
- Which class to build on. None of the λ-classes supports the SQ-2 target as stated. If the lead keeps a build, the only class
  with a derived ζ_K prime side on a genuine surface is the CM torsion family (§3.4), and its precise obstacle is Prop D (the
  sign theorem mirrors the prime side); the toric class has the same obstacle for ζ (W2); the graph classes have Thm B; the Witt
  square has no surface. The structural statement to record (proposed CORE wording, for the user after bb): "λ-classes (SQ-2 lam):
  with the λ-invariant (canonical) metrics, λ-invariance annihilates every arithmetic intersection number of λ-eigenclasses
  (Prop F); the derived prime side Λ_K exists on the CM torsion family (Prop C, Lubin–Tate, good primes) and is cancelled by
  Faltings–Hriljac (Prop D), as Λ is on the cyclotomic family with Fubini–Study metrics (W2 §5.1); no λ-class carries a signed
  pairing with ζ or ζ_K content." (bb's wording, REVIEW_SQ2_LAM L2.)

## 8. Honest limits, open points, cost

- Props A–D and F are PROVED here from cited theorems, unaudited; bb should check in particular: the transversality in A(a); the
  projection-formula exponents in B and F; the base-change and translation steps in C's proof; and the use of YZ Thm 6.5.1 for
  torsion sections in D (P̂² = Ô² by translation invariance of the admissible metric).
- Prop C is stated for primes of good reduction and labels prime to 𝔤; the bad primes are untreated (the ℤ[i] computation shows
  the bad prime 2 contributes v_2 = deg Ψ_m·deg Ψ_n to every pair, COMPUTED, unexplained and not needed).
- Not read at source: Faltings 1984 / Hriljac 1985 themselves (used through Yuan–Zhang Thm 1.1, §2.3, Thm 6.5.1); Moriwaki 1996
  (through YZ Thm 1.1); Künnemann (not used); Borger "basic geometry of Witt vectors" (CITED-RECORD via W1/A only).
- The gp script's "predicted" column is wrong by the ½·½ conversion (documented in §3.4); the pre-registered E/O_K statement is
  what the post-processing confirms. PREREG unchanged.
- Revision record (bb L4). v1 97685215 was overwritten in place by 9c4f7805 (the §6 S3/S4 table) without a pre-edit copy; bb
  verified the identity of §0–§5 by line map only. From 9c4f7805 on, every revision keeps a copy: MEMO_pre_bb_9c4f7805.md
  (md5 9c4f7805) precedes this version, which applies REVIEW_SQ2_LAM 615856ba L1–L3 (wording only; no result changed).
- Cost: ≈ 25 CPU-min (gp resultants ≈ 20 min for labels ≤ 33, sympy < 1 min); no Lean; no subagents; 4 alphaXiv paper reads.

Files: PREREG.md 15ff9fe4; scripts/ (lam_1_elliptic_habiro.gp 4d38d4a1, lam_1b_elliptic_habiro_small.gp 7b4a46dd,
lam_1c_postprocess.py 5ca6d9b4, lam_2_graph_gram.py e796bed3); out/ (lam_1_elliptic_habiro.txt 47182223,
lam_1b_elliptic_habiro_small.txt 3d25eb1c, lam_1c_postprocess.txt 6503ae8f, lam_2_graph_gram.txt 9fd4e941,
MD5SUMS_inputs.txt 394eca53).
conjecture1_proved = False. Nothing here is progress on RH.

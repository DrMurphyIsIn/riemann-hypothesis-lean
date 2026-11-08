# MEMO: track ltower (SQ-2). λ-compatible rank towers over CM elliptic curves: rank, sign, convergence

2026-11-05. Theory with exact (sympy) and certified (Arb) checks. AI work, unaudited. conjecture1_proved = False; nothing here is
progress on RH. PREREG.md md5 68d492d8d71ee1060785a5278914d179 (written before any computation; unchanged); PREREG_AMEND.md md5
6923e1546c61abb629bbbcd752de300e (norm-indexed targets and the EP5/S4 treatment; written before the floor run; unchanged). Binding:
sq2/RULES.md eac63f88, sq2/PLAN.md v2.1 (§3 IN FORCE: KT81 by reference + S1–S4, T3). Labels as in RULES.md.

## 0. Verdict (one paragraph)

The λ-towers of the brief do not raise the rank where Lemma W needs it. (1) On every tower whose dilation classes are DIVISORS (E × E;
isogeny covers E′ × E″; torsion translates; E^k with the diagonal action; E^k × E^k with the one-sided action (1 × ψ_λ)^*) the
λ-compatible span has ℍ-primitive Gram −2|B|² Re(λ μ̄) (Theorems G, O, PROVED; exact for k ≤ 4), a form of RANK ≤ 2 at EVERY level,
whatever ρ(X_N) is (ρ(E^k) = k², ρ(E^k × E^k) = 4k²: the growth is in directions the dilation classes never enter). Its normalised
value −2 cos arg(λ/μ) is the coefficient Gram of the CM Grössencharacter ψ_E (ψ(α) = α), i.e. zero-side data of L(ψ_E, s); ζ_K enters
only through the degrees N(α) on the pole plane ℍ, which KT81 item 4 allows to subtract. (2) Sign: the arithmetic Hodge index theorem
(Yuan–Zhang 1304.3538 Thm 1.1 = Faltings–Hriljac–Moriwaki, Thm 1.3; CITED-READ, §1) applies at every divisor level (S2 met), and with
the canonical (cubical) metrics every triple product of symmetric classes on E × E is 0 (YZ p. 5, Example/Remark (3): N̂₁^j·N̂₂^{n+1−j}
= 0), so the K1-forced arithmetic Gram is c·(geometric Gram), c ≥ 0 (c = 0 for the pure canonical polarisation): the sign is right and
EMPTY of archimedean content (no Γ_ℂ kernel, T3). (3) Convergence (iii) FAILS at every level with a certified, level-uniform floor:
ideal-indexed comb of −R_K, window {1} × {N(β) = 25} ⊂ ℤ[i]: max error ≥ (log 5)/10 = 0.16094 for divisor towers AND for the
codimension-k graph towers, all k ≥ 1 (bb's sharpening of the pre-registered (log 5)/12, §4); ℚ(√−3): ≥ (log 7)/14 = 0.13899; norm-indexed
comb (T3's R_K restriction), window s = 2..6: ≥ 0.30967 (ζ_{ℚ(i)}), 0.28491 (ζ_{ℚ(√−3)}), 0.28664 (ζ_{ℚ(√−5)}), 1.16299 (EP5) — all
CERTIFIED (Arb balls, exact rational annihilators); the floors are for the class-level comb target, and the structural reason that
covers smeared targets too is rank: every admissible divisor-level Gram has rank ≤ 4 (primitive ≤ 2 plus Sym²(ℍ) ≤ 2 on the labels),
pointwise limits and smearings keep rank ≤ 4, and −R_K has infinite rank on every window (Lemma W, verbatim for ζ_K): no divisor
λ-tower converges, in any normalisation (bb F2, §4). PREREG P1–P7 and A2 confirmed, no falsifier occurred. (Rev. 2 after bb
REVIEW_SQ2_LTOWER a68419cc: F1 relabelling, F2, U1, O/ψ wording, the codim-k nit; pre-edit copy memo_pre_bb_f6a0a1b2.md.) (4) The only tower whose dilation classes have unbounded rank is the graph tower
Γ_{[α]} ⊂ E^k × E^k in codimension k ≥ 2, and there S2 fails: no arithmetic Hodge index theorem for cycles of codimension ≥ 2 is on
record (Beilinson's height-pairing positivity is a conjecture; FROM MEMORY), while its Gram N(α − β)^k is again ψ_E-data. (5) Theorem T′
(sq1/growth) is met at every level with r_n = 0 (the degree-0 classes are indefinite Hermitian classes, h⁰ = 0), so rank growth across
levels is not what T′ constrains: the obstruction is Lemma W on the dilation span, not W2. (6) S4: on ℚ(√−5) the End(E)-only tower fails
on the EP5 target at the SAME step (iii) as on ζ_{ℚ(√−5)} (norm-indexed floors 1.163 and 0.287; the EP5 floor is the 1.163 only),
so the sign source is target-blind: a calibration fact,
not a pass; closure rule (i) is not met ("fails on EP5 at the Euler-product step": it fails at convergence, for everything). VERDICT
against KT81 + S1–S4: NO at item 4 (the pairing's primitive part is rank-2 ψ_E-data, not −R_K, and no tower changes that), item 5 moot,
item 6 fails (target-blind), S1 fails (ψ_E content only), S2 met for divisors / fails for codimension ≥ 2, S3 answered (§7). Consistent
with, and independent of, sq2/cal Theorems C/P and sq2/lam PREREG P2–P3 (read after this track's PREREG; CITED-RECORD).

## 1. Sources

CITED-READ (this session; Yuan–Zhang, "The arithmetic Hodge index theorem for adelic line bundles", arXiv 1304.3538, alphaXiv text):
- Thm 1.1 (p. 3): K a number field, π: 𝒳 → Spec O_K a regular arithmetic variety, geometrically connected of relative dimension n ≥ 1,
  M̂ a Hermitian line bundle, L̂ an ample Hermitian line bundle, M_K · L_K^{n−1} = 0 on the generic fibre ⇒ M̂²·L̂^{n−1} ≤ 0; if L is ample
  on 𝒳 with strictly positive metric, equality iff M̂ = π^*M̂₀. "Due to Faltings [Fal] and Hriljac [Hr] for n = 1, and to Moriwaki [Mo1]
  for general n."
- Def 1.2 (p. 3): nef (uniform limit of nef model metrics), integrable (difference of two nef), ample, L-bounded.
- Thm 1.3 (p. 4): X normal, geometrically connected projective of dim n over K; M̂ integrable adelic; L̂₁..L̂_{n−1} nef with L_i big;
  M·L₁···L_{n−1} = 0 ⇒ M̂²·L̂₁···L̂_{n−1} ≤ 0; equality clause needs L̂_i ample and M̂ L̂_i-bounded. Remark after Thm 1.3: for M
  numerically trivial "big" can be dropped.
- Remark (3) (p. 5): "take X to be an abelian variety of dimension n. The multiplication f = [2] defines a polarizable algebraic
  dynamical system on X. Let N₁, N₂ be two symmetric and ample line bundles on X … f^*N_i = 4N_i … Let N̂_i be the f-invariant adelic
  line bundles extending N_i. Then we have N̂₁^j·N̂₂^{n+1−j} = 0 for any j by f^*N̂_i = 4N̂_i." (The projection formula under [2].)
- Proof of Thm 3.1 (pp. 26–27): for ξ₁, ξ₂ ∈ Pic⁰(X), (ξ₁, ξ₂) := ξ̂₁·ξ̂₂·L̂^{n−1} with ξ̂_i the extension orthogonal to vertical classes
  (built from the Poincaré bundle by Tate's limit, [2]^*_X P̂ = 2P̂); restricting to a Bertini curve C, "(ξ₁, ξ₂) = ξ₁|_C · ξ₂|_C =
  −2⟨ξ₁|_C, ξ₂|_C⟩_NT. Here we used the Hodge index theorem of [Fal, Hr]"; negative definite on Pic⁰(X)_ℝ; (f^*ξ₁, f^*ξ₂) = q(ξ₁, ξ₂).
- Example 3.6 (p. 30): abelian variety, f = [m]: the f-admissible (canonical) classes are the symmetric line bundles (f^* = m²) and
  Pic⁰ (f^* = m); "obtained by the usual Tate's limiting argument".
- Thm A.1 (p. 48): geometric Hodge index: L₁..L_{n−1} ample, M·L₁···L_{n−1} = 0 ⇒ M²·L₁···L_{n−2} ≤ 0, equality iff M numerically trivial.
CITED-RECORD: sq1/growth/MEMO.md §3 (Theorem T′, Cor 3.1), §6.3 (C-tower: growth not needed per level), §6.4 (Lemma W); sq1/tower/MEMO.md
§2 (Lemma H: the dilation target T(m,n) and the admissible normalisations), §8.2 (Lemma H′: c_N > 0, P_N ∈ Sym²(ℍ)); dq1/Z5/memo.md §4.1
(Theorem M: M1 identity −⟨D_g, D_g⟩ = R(g∗g̃), the hyperbolic plane ℍ); sq2/cal/MEMO.md §0, §3 (Theorem C: cubical cancellation on E^k)
and §5 (Theorem P); sq2/lam/PREREG.md P2–P3 (same geometric Gram and the same [n]^*-vanishing, predicted independently).
FROM MEMORY (standard, not load-bearing beyond the k ≥ 2 Hermitian model, which is exact-checked against the k = 1 fixed-point count):
NS(A)_ℚ ≅ Rosati-symmetric elements of End⁰(A) (Mumford, Abelian Varieties §21); for A = E^k with E CM by K this is Herm_k(K), of
ℚ-dimension k²; χ(L_H) = det H and L_H^k = k!·det H for the product principal polarisation (Riemann–Roch on abelian varieties); Mumford's
index theorem h^i(L_H) ≠ 0 only for i = index(H). Beilinson's height pairing positivity for homologically trivial cycles of codim ≥ 2:
a CONJECTURE (Beilinson 1987), hence no S2 citation exists for the codimension-k graphs.

## 2. Setup (PREREG §Objects)

K ∈ {ℚ(i), ℚ(√−3)} (h = 1; also ℚ(√−5), h = 2, for S4), E/K with End(E) = O_K, ψ_α = [α] the commuting Frobenius lifts. Dilation classes
and their ℍ-primitive parts: on a square Y = X × X, ℍ = ⟨f₁, f₂⟩ (f₁ = pt × X, f₂ = X × pt, f₁·f₂ = 1, f_i² = 0 in the relevant Hodge
form), D′ := D − (D·f₁) f₂ − (D·f₂) f₁. Targets at the level of classes (Z5 M1 normalisation −⟨D_g, D_g⟩ = R_K(g∗g̃), Lemma H's T):
  ideal-indexed   T_K(α, β) = Λ_K(𝔟/𝔞) N(𝔟/𝔞)^{−1/2} if (α) | (β) with prime-power quotient (or the reverse), else 0;
  norm-indexed    T^norm(α, β) = b_K(N(β)/N(α)) (N(β)/N(α))^{−1/2}, b_K the coefficients of −ζ_K′/ζ_K (resp. of −Z′/Z for EP5), T3's R_K.
Admissible level Grams (KT81 item 4; Lemma H′ §8.2): G_N(α,β) = c_N·Ĝ_N(α,β) + a_N/√(NαNβ) + b_N(√(Nα/Nβ) + √(Nβ/Nα)) + c′_N √(NαNβ),
with Ĝ_N the normalised intersection of the dilation classes at level N, c_N > 0, and the three Sym²(ℍ) terms (they vanish on ℍ^⊥ ⊗ ℍ^⊥,
the only subtraction item 4 permits). Everything else is K1-excluded.

## 3. The geometry of the λ-span (PROVED; exact checks in out/ltower_exact.json)

**Theorem G (E × E; PROVED).** For α, β ∈ O_K: Γ_α·Γ_β = deg(α − β) = N(α − β) (α ≠ β: the intersection is {(x, αx) : (α − β)x = 0},
transversal in characteristic 0, of cardinality deg(α − β) = N_{K/ℚ}(α − β)); Γ_α² = 0 (adjunction: Γ_α ≅ E, K_{E×E} = 0);
Γ_α·f₁ = 1, Γ_α·f₂ = N(α). Hence
   Γ′_α·Γ′_β = N(α − β) − N(α) − N(β) = −2 Re(α β̄),   normalised  Ĝ(α, β) = −2 cos arg(α/β),
a function of the ratio α/β (the dilation law holds EXACTLY), ADDITIVE in α (Γ′_{α+β} = Γ′_α + Γ′_β in NS ⊗ ℝ), of rank exactly 2
on the span of all Γ_α (the form −2 Re(αβ̄) is −2 × the trace form of K ⊗ ℝ = ℂ), negative definite on that span (Hodge index, and
directly: −2|Σ c_α α|² ≤ 0). The λ-action on the span, Γ_β ↦ (1 × ψ_λ)_* Γ_β = Γ_{λβ}, is multiplication by λ on ℂ. Exact check: the
Hermitian-model value Q(vv^*, ww^*) = (Nα+1)(Nβ+1) − N(1 + αβ̄) equals N(α − β) on 200 random pairs in each of the three rings, and the
primitive Gram on the window N ≤ 10 has rank 2 and maximal eigenvalue 0 (out/ltower_exact.json: P1_*). [bb check: Γ_α·Γ_β for α − β
inseparable cannot occur in characteristic 0; over O_K the geometric numbers are those of the generic fibre.]

**Lemma U (units; PROVED).** A λ-compatible family D_{λα} = (1 × ψ_λ)_* D_α on E × E has primitive part z_α = α z₁ (z ∈ ℂ). If it is
ideal-indexed (D_{uα} = D_α for units u), then u z₁ = z₁ for u ≠ 1, so z₁ = 0: the primitive part vanishes and the level Gram is
pole-plane only. (For h = 1 every ideal is (α); the ideal-indexed target T_K is unit-invariant by definition.)

**Theorem Sc (diagonal action on E^k; PROVED in the Hermitian model).** NS(E^k)_ℚ ≅ Herm_k(K) (rank k²; FROM MEMORY, standard). The
diagonal ψ_λ acts by H ↦ (λI)^* H (λI) = N(λ) H, a SCALAR. So a λ-compatible divisor family on E^k is a λ-orbit of rank 1, D_λ = N(λ) D₁,
and its ℍ-primitive Gram is 0 (a rank-one class H = D₁ has Q(H,H) = (tr H)² − tr H² = 0 exactly when H is rank one, i.e. when D₁ is a
graph-type divisor vv^*; in general the orbit Gram N(λ)N(μ) Q(D₁,D₁) lies in Sym²(ℍ)). Exact check: (λI)^*H(λI) = N(λ)H for k ≤ 4.
The Hodge form itself: L_H^k = k!·det H gives, by polarisation, D_A·D_B·L^{k−2} = (k−2)!·[tr A tr B − tr(AB)], signature (1, k²−1),
primitive part (tr = 0) −tr(H²) = −Σ|h_ij|²: the Euclidean form on Herm_k. This is Thm A.1's geometric Hodge index, made explicit.

**Theorem O (one-sided action on E^k × E^k; PROVED in the Hermitian model, exact-checked k ≤ 4).** Write H = [[A, B],[B^*, C]] ∈
Herm_{2k}(K) for a divisor class on Y = E^k × E^k and H_λ := (1 ⊕ λ)^* H (1 ⊕ λ) = [[A, Bλ],[λ̄B^*, N(λ)C]] (the λ-structure on the second
factor; the first-factor version is symmetric). Then, with Q(H, H′) = tr H tr H′ − tr(HH′),
   Q(H_λ, H_μ) = [(tr A)² − tr A²] + (N(λ) + N(μ)) tr A tr C + N(λ)N(μ) [(tr C)² − tr C²]  −  2 tr(BB^*) Re(λ μ̄).
The first three terms are exactly the Sym²(ℍ) terms {1, Nλ + Nμ, NλNμ} (the pole functionals are D_λ·f-type classes, constant and
∝ N(λ)); the ℍ-primitive λ-Gram is −2 tr(BB^*) Re(λ μ̄): Theorem G's form, times |B|² ≥ 0, for EVERY k and EVERY starting class H.
Rank ≤ 2 (= 2 iff B ≠ 0). "Every starting class" means a DILATION-INDEXED family, one class per label λ, i.e. one orbit (a linear
combination Σ_j c_j H^{(j)} is again one orbit); several families with labels (j, λ) would reach rank ≤ 2 dim_ℂ span{B_j} ≤ 2k², but
they are not indexed by the dilation monoid and lie outside item 4's comparison with R_K (bb). O covers the central (scalar) one-sided
action; non-central λ-structures would change K with the level, which T3 forbids (lam's classification). Exact check: 5 random (A, B, C, λ, μ) per k = 1..4 in each ring (out/ltower_exact.json: P3_*). Consequence:
the rank of the λ-compatible span of divisor classes is ≤ 2 at every level of every tower (A)–(E) with divisor classes.

**Proposition Gk (graphs in codimension k; PROVED for the numbers, S2 FAILS).** On Y = E^k × E^k the graphs Γ_{[α]} of the diagonal
lifts are codimension-k cycles with Γ_{[α]}·Γ_{[β]} = deg(α − β) = N(α − β)^k (fixed points of the diagonal (α − β)), Γ_{[α]}·[X × pt] = 1,
Γ_{[α]}·[pt × X] = N(α)^k; normalised (|γ| + |γ|^{−1} − 2 cos arg γ)^k, γ = α/β. The dilation law holds; the data are again
N(α) + N(β) − Tr(α β̄) raised to the k-th power. No arithmetic Hodge index theorem (and no positivity) for cycles of codimension ≥ 2 is on
record (Beilinson's conjecture; FROM MEMORY), so for k ≥ 2 the sign at the level cannot be CITED: S2 fails; the geometric
Hodge–Riemann sign (Hodge theory in characteristic 0) is not an arithmetic sign source.

**Theorem Ar (the arithmetic part with the K1-forced metrics; PROVED from YZ Remark (3) and the projection formula).** Γ_α, f₁, f₂, and
every product polarisation are SYMMETRIC ([−1]^* Γ_α = Γ_α) and carry canonical ([2]-invariant, cubical) adelic metrics; on E × E / O_K
(relative dimension 2) every triple product of three such classes is 0: [2]^* multiplies each by 4 and the number by deg[2] = 2⁴ = 16 ≠ 4³.
So with the pure canonical polarisation L̂ the arithmetic Hodge form M̂·M̂′·L̂ is IDENTICALLY 0 on the whole λ-span (consistent with Thm 1.3:
≤ 0, and L̂ is nef but not ample in the adelic sense, L̂³ = 0, so the equality clause does not apply). With the polarisation twisted by a
constant, L̂(c) = L̂ ⊗ π^*O(c), c > 0 (a positive rescaling, allowed), M̂·M̂′·L̂(c) = c·(M·M′): the arithmetic λ-Gram is c × the GEOMETRIC
Gram of Theorem G. No archimedean kernel appears: the archimedean part fixed by the geometry is a constant (0 or c). Torsion translates
(tower (C)): Γ_{α,t} − Γ_α ∈ Pic⁰(E×E) is anti-symmetric, its admissible pairing is −2⟨·,·⟩_NT (YZ p. 27) = 0 on torsion: rank 0 added.
Base change to K(E[N]) multiplies all numbers by [K(E[N]) : K] and changes no rank. Isogeny covers: E/E[π^j] ≅ E (h = 1), and for
isogenous CM curves Hom(E′, E″) ⊗ ℝ = ℂ again (rank 2). [This is sq2/cal Theorem C and sq2/lam P3, reached independently.]

**Proposition ψ (what the primitive Gram is; PROVED).** −2 Re(α β̄) = −Tr_{K/ℚ}(ψ(α) ψ̄(β)) with ψ = ψ_E the CM Grössencharacter
(ψ((α)) = α up to the unit normalisation of E); on prime ideals 𝔭, with π = ψ_E(𝔭) the Grössencharacter generator (for y² = x³ − x at
(2+i) it is −1 + 2i, cal F2), the entry (1, π) is −2 cos arg π = −a_𝔭(E)/√N𝔭, the normalised Frobenius trace. So the λ-square computes the coefficient data of L(ψ_E, s) (the ZERO side of the local factors, eigenvalues of
Frobenius), never Λ_K(𝔭) = log N𝔭. ζ_K appears only through Γ_α·f₂ = N(α) (Σ_α N(α)^{−s} = w ζ_K(s), PLAN §1), i.e. inside Sym²(ℍ),
exactly the part KT81 item 4 lets a tower subtract. For D_g = Σ g(α)Γ_α: −⟨D′_g, D′_g⟩ = 2|Σ_α g(α) α|² ≥ 0, a rank-2 PSD form; it is not
the Weil form of L(ψ_E, s) either (that has infinite rank on windows, Lemma W verbatim), so the construction proves nothing for ψ_E
(S3: there is no GRH-shaped content to locate; §7).

## 4. Convergence: certified floors (scripts/ltower_floor.py, out/ltower_floor.json; PREREG P2, P6, AMEND A2)

The admissible level Gram at the entries (1, β) has the form G_N(1, β) = P_N(N(β)) + c_N Ĝ_N(1, β), P_N(y) := a_N/√y + b_N(√y + 1/√y)
+ c′_N √y the pole-plane value (a space of dimension 2 on these entries: span{1/√y, √y}), and Ĝ_N(1, β) = −2|B|² cos arg β (divisor
towers, Theorem O) or (|β| + |β|^{−1} − 2 cos arg β)^k (codimension-k graphs, Prop. Gk). All floors below hold for EVERY level N,
EVERY (c_N, a_N, b_N, c′_N) and EVERY starting class: they are floors on liminf_N max|G_N − T| and refute pointwise convergence.
Scope and uniformity (bb U1): the floors are for the CLASS-LEVEL comb target (Lemma H's T; Z5 M1). Part A uses single-norm windows, so
every Sym²(ℍ) term, R_K's archimedean term and the poles are one constant P on the window; its floors are therefore uniform in N, in
c_N of either sign, in (a, b, c′), in |B|², AND in any norm-dependent label scaling (one factor on the whole window, absorbed into P
and c). Part B uses several norms and is uniform only in the canonical Weil normalisation e_α = D_α/√N(α): a free per-norm label
weight would fit any five values (floor 0), and that weight is K1-excluded, exactly as in SQ-1 tower Q2.
**Structural reason (bb F2; covers smeared targets, which the floors do not).** At every divisor level the admissible Gram
G_N = c_N·(primitive, rank ≤ 2) + (Sym²(ℍ)-part, span{N^{−1/2}, N^{1/2}} on the labels, rank ≤ 2) has RANK ≤ 4 on every finite label
set; pointwise limits keep rank ≤ 4, and smearing is linear, so smeared level Grams have rank ≤ 4 as well; −R_K has infinite rank on
every window (Lemma W: the proof by independent exponentials ĝ(ρ) carries over to ζ_K verbatim). Hence no divisor λ-tower converges
pointwise to −R_K, for class-level and smeared targets alike, in every normalisation; the floors quantify this on fixed windows. The
codimension-k graph tower (unbounded rank) is the one case where the k-uniform floor is the actual argument.

**Part A: ideal-indexed comb T_K (window {1} × {β : N(β) = p²}).** All entries share one pole-plane value P.
 (A1) ℤ[i], N(β) = 25: (5) = (2+i)(2−i) has Λ_K = 0; (3+4i) = (2+i)² has Λ_K = log 5 (exact: (2+i)² = 3+4i, 5 ∤ 3+4i); t := T(1, 3+4i)
      = (log 5)/5. Ideal-indexed towers (Lemma U; Gram = P): ε(5) = P, ε(3+4i) = P − t ⇒ t ≤ |ε(5)| + |ε(3+4i)| ⇒ max|ε| ≥ t/2.
      Element-indexed divisor towers: ε(5) = P − 2c, ε(−5) = P + 2c, ε(3+4i) = P − (6/5)c − t ⇒ t = 0.8 ε(5) + 0.2 ε(−5) − ε(3+4i) ⇒
      max|ε| ≥ t/2 = (log 5)/10 ∈ [0.1609437912434100374 ± 5e−60]. Codimension-k graphs: g(5) = (16/5)^k, g(−5) = (36/5)^k, g(3+4i) = 4^k
      ((|γ| + 1/|γ| − 2cos) = 5 + 1/5 − 2, 5 + 1/5 + 2, 5 + 1/5 − 6/5); ρ_k := (g(3+4i) − g(5))/(g(−5) − g(5)) ∈ [0, 1/5] (exact rationals
      for k ≤ 12, ρ₁ = 1/5 the maximum; tail k ≥ 13: ρ_k ≤ (5/9)^k/(1 − (4/9)^k) ≤ 4.9e−4); t = ε(3+4i) − (1 − ρ_k) ε(5) − ρ_k ε(−5), and
      since ρ_k ∈ (0, 1) the coefficient sum is 1 + (1 − ρ_k) + ρ_k = 2, so max|ε| ≥ t/2 = (log 5)/10 for ALL k (bb's sharpening); the
      pre-registered and certified (log 5)/12 ∈ [0.1341198260361750312 ± 2e−60] (from the looser 2 + 2ρ_k ≤ 2.4) remains a valid lower
      bound. CERTIFIED (balls; the inequalities are the three-line algebra above, both directions exact).
 (A2) ℤ[ω], N(β) = 49: (7) vs (3+2ω)² = 5+8ω (N = 49, 7 ∤): t = (log 7)/7, floor t/2 = (log 7)/14 ∈ [0.1389935820753795218 ± 1e−60].
 (A3) ℤ[√−5], target = ζ_{ℚ(√−5)}'s IDEAL comb T_K restricted to the principal (End(E)) labels — NOT EP5's comb (EP5 has no ideal
      structure, AMEND A1; its only floor is the norm-indexed 1.163 of Part B; bb F1 relabelling): N(β) = 9: (3) = 𝔭𝔭′ (Λ = 0) vs
      (2+√−5) = 𝔭² (Λ = log 3): floor (log 3)/6 ∈ [0.1831020481113516152 ± 2e−60]; N(β) = 81 (the pre-registered window): (9),
      (6 ± 3√−5) = 3(2 ± √−5) (Λ = 0) vs (−1 ± 4√−5) = (2 ± √−5)² (Λ = log 3, T = (log 3)/9): floor (log 3)/18 ∈ [0.0610340160371172051 ± 2e−61].
**Part B: norm-indexed comb T^norm (T3's R_K; AMEND A1–A2), window β = ±s, s ∈ {2,3,4,5,6}.** Symmetrising over ±s kills the primitive
term of every divisor tower (cos = ±1), leaving P(s²) ∈ span{1/s, s}; a rational annihilator w (Σ w_s/s = Σ w_s s = 0 exactly) gives
max|ε| ≥ |Σ_s w_s T^norm(1, s)| / Σ|w_s|. The coefficients b(s²) (exact, from a(n) log n = Σ_{d|n} b(d) a(n/d)):
   ζ_{ℚ(i)}: log 2, 2 log 3, log 2, 2 log 5, 0;  ζ_{ℚ(√−3)}: 2 log 2, log 3, 2 log 2, 2 log 5, 0;  ζ_{ℚ(√−5)}: log 2, 2 log 3, log 2, log 5, 0;
   EP5 (a(n) = r(n)/2, r(n) = #{m² + 5k² = n}): 2 log 2, 6 log 3, 2 log 2, log 5, −4 log 2 − 4 log 3 (signed: EP5 has no Euler product).
   Floors (certified lower bounds): ζ_{ℚ(i)} 0.309672870605…; ζ_{ℚ(√−3)} 0.284918133262…; ζ_{ℚ(√−5)} 0.286645625553…; EP5 1.162993339214…
   (w listed in out/ltower_floor.json; all four > 0: AMEND A2 confirmed). Not claimed for the codimension-k graph model (A3).
**Part C (COMPUTED, illustration only).** Chebyshev best fit of the full 4-parameter model on all 160 elements β ∈ ℤ[i] with N(β) ≤ 50
against T_K: min–max error 0.4402, with the fitted c = 0 (the primitive term does not help at all; pole-plane-only gives the same 0.4402);
against T^norm (112 entries, n ≤ 36): 0.8454, again c = 0.
bb's four checks: ball domain (every certified number is an Arb ball of a closed-form quantity; the exact parts are rationals); bound
direction (floors are LOWER bounds on max|ε|; the algebra uses only the triangle inequality); tail (ρ_k tail bound monotone, k ≥ 13);
split consistency (ideal- vs element-indexed, divisor vs graph models, each with its own inequality).

## 5. Rank growth against Theorem T′ (sq1/growth §3; PREREG P7)

At any divisor level X_N, the degree-0 class M = D′_g (g real, finite support) is, in the Hermitian model, H_g = [[0, z],[z̄, 0]]-type
with z = Σ g(α)α (Theorem G/O), det < 0 when z ≠ 0: indefinite, index 1, so h⁰(X_N, M^n) = 0 = h⁰(ω ⊗ M^{−n}) (ω trivial; Mumford's index
theorem, FROM MEMORY; this needs H_g nondegenerate, i.e. the block B invertible — for singular B, r_n is bounded instead of 0 and the
conclusion is unchanged, bb) and r_n = 0 for all n: (T3′) holds with the smallest possible rank, Φ_n = (r_n/2) log r_n + … = t_n/2, and
Theorem T′'s bound (M,M) ≤ 4 liminf Φ_n/n² is the geometric Hodge index (χ(L_{nH}) = n² det H = −h¹ ≤ 0: the RR identity (T2′) holds
exactly with τ_n = 0, c = (M,ω) = 0). Across levels: ρ(E^k) = k² and ρ(E^k × E^k) = 4k² grow, but T′ is a per-level statement (growth
§6.3, case C-tower: "growth is not even needed") and the growth that Lemma W requires is on the λ-compatible span, whose rank is ≤ 2 at
every level (Theorems G, O). So (iv): the tolerated growth is irrelevant (r_n = 0 ≪ o(n)), the forced growth (Lemma W: rank → ∞ on every
window of the target) is NOT supplied; the tower grows in directions orthogonal to the dilation classes (the k(k−1)/2 slot pairs of
Herm_k, and the Hermitian blocks A, C), which no λ-compatible family enters. The only λ-span with unbounded rank is the codimension-k
graph span (Prop. Gk: the numbers N(α − β)^k span, as k grows, polynomials of growing degree in Re(αβ̄)), and there S2 fails.

## 6. Tower table (per level N; "rank" = rank of the ℍ-primitive λ-compatible span; sign = S2 status; conv = pointwise convergence to −R_K)

| tower | genuine proper? | class group used | ρ(X_N) | λ-span rank | sign (S2) | arithmetic part (K1-forced) | conv (ideal / norm target) | T′ (iv) |
|---|---|---|---|---|---|---|---|---|
| (A) E × E, Γ_α | yes (abelian scheme, good-reduction model fixed once) | NS(E×E), divisors | 4 | 2 (Thm G) | YES: YZ 1.1/1.3 on E×E/O_K, M·L = 0 checked; = 0 with canonical L̂, c·geom with L̂(c) | constant (0 or c); no Γ_ℂ kernel | NO: ≥ 0.1609 / ≥ 0.3097 (ℚ(i)); ≥ 0.1390 / ≥ 0.2849 (ℚ(√−3)) | r_n = 0; growth n/a |
| (B) E′ × E″, isogeny covers [π^j] | yes | NS, divisors | 4 | 2 (Hom ⊗ ℝ = ℂ) | YES (same) | same, scaled by degrees | NO (same floors) | r_n = 0 |
| (C) torsion translates Γ_{α,t}; base change K(E[N]) | yes | Pic (Pic⁰ part) | 4 + rk Pic⁰ | +0 (NT = 0 on torsion) | YES (YZ p. 27 pairing) | −2 NT = 0 | NO (unchanged) | r_n = 0 |
| (D) E^k, diagonal action, divisors | yes | NS(E^k) = Herm_k(K) | k² | 1 (scalar N(λ)); primitive 0 (Thm Sc) | YES (YZ 1.3, n = k) | 0 | NO (pole plane only: ≥ 0.1609 / ≥ 0.3097) | r_n = 0 |
| (E1) E^k × E^k, one-sided action, divisors | yes | NS = Herm_{2k}(K) | 4k² | 2 (Thm O, every k, every class) | YES (YZ 1.3, n = 2k) | 0 or c·geom | NO (same floors, uniform in k) | r_n = 0 |
| (E2) E^k × E^k, graphs Γ_{[α]} (codim k ≥ 2) | yes | codim-k cycles mod hom. equiv. | grows | unbounded in k | NO CITATION (Beilinson conjecture): S2 FAILS | undefined (no theorem) | NO: ≥ 0.1609 (ideal target, all k; pre-registered 0.1341 valid, looser) | n/a |
| (F) Witt side (W_n(O_K), Habiro/ghost) | not a proper variety / not a surface (sq1/rr Theorem R: curve-level adjunction only) | — | — | — | S2 undefined | — | record: sq1/habiro, rr (NO) | — |

## 7. T3, K1, S3 (locator) and calibration (K3, S4)

- T3 (which form): the construction's primitive data are functions of the pair (ψ(α), ψ(β)) ∈ ℂ², i.e. of the IDELE-CLASS direction
  (the Hecke character ψ_E), not of the norm alone; it converges to nothing of infinite rank. Compared with both the ideal-indexed comb
  and the norm-only restriction R_K it stays at the floors of §4. K is fixed throughout (no ζ·L(χ_K) split is made). Global transfer:
  there is nothing to transfer; the sign at each level is a sign on a rank-2 form (−2|Σ g(α)α|² ≤ 0), true and empty.
- K1 against Γ_ℂ: the archimedean part fixed by the geometry (canonical metrics) contributes 0 to every pairing of symmetric classes
  (Theorem Ar); 2 Re ψ(½ + ir) appears nowhere. Any metric that would put it there is a choice (K1-excluded, cal Theorem C′).
- S3 (what is special to the trivial character): only the DEGREE function N(α) on ℍ (Σ N(α)^{−s} = w ζ_K: the pole classes, Hecke's
  theta identity); ζ_K's Weil form sits nowhere in the primitive pairing. Removing ℍ (item 4) removes all ζ_K-content. Agrees with
  cal §8.
- K3 (closure rule (i)–(v)): DH, W, W_T: UNDEFINED (the input is a CM elliptic curve, not a comb); (v) lifts: nothing runs through
  ξ ↦ ξ·P; (iii) positive control: none available (the pairing cannot reach ANY target of infinite rank, Lemma W), recorded as the
  result. (i) is NOT met: see S4.
- S4 (ℚ(√−5), pre-registered P6 + AMEND A2): E with CM by ℤ[√−5] over the Hilbert class field is genuine; End(E)-only (EP5 target):
  the same rank-2 Gram, sign correct at every level, convergence FAILS at step (iii): on the EP5 target with the certified norm-indexed
  floor 1.163 (the only EP5 floor); on ζ_{ℚ(√−5)}'s ideal comb restricted to the principal labels with 0.183 (N = 9) and 0.061 (N = 81);
  the isogeny-class sum (E × E^𝔞, ζ_{ℚ(√−5)} norm-indexed target) fails at the same step (0.287).
  Both targets computed; the construction never separates them: the predicted failure on EP5 is NOT at an Euler-product step. Item 6
  FAILS (closure rule (i) asks for a failure at the axiom EP5 breaks; the tower fails at convergence for every target). Calibration fact,
  not a pass.

## 8. Verdict against KT81 + S1–S4, and what remains

Item 0 met (everything defined); 1 met (labels); 2: every prime 𝔭, bad ones included, is met by two graphs: choose α − β a generator
of 𝔭, then Γ_α ∩ Γ_β = E[α − β] meets the fibre over 𝔭 (bb) — PROVED for the geometric statement; 3 met (Γ_α are closed curves beyond the fibres); 4 FAILS: the pairing's finite and archimedean parts ARE fixed by
the geometry, no parameter is fitted, but the theorem relating it to R_K is a NEGATIVE one: the ℍ-primitive pairing is −2|B|² Re(ψ(α)ψ̄(β)),
rank ≤ 2 at every level, with certified distance ≥ 0.134 from −R_K's comb on a fixed window, uniformly over all levels and admissible
normalisations; 5: Theorem T′'s hypotheses hold with r_n = 0 at every level, but the construction supplies no level pairing to which
Lemma W's growth could apply (moot); 6 FAILS (target-blind, §7); 7: nothing collapses; 8: bb. S1 FAILS (content = L(ψ_E, s) coefficient
data, and ζ_K only on ℍ); S2 MET for all divisor towers (YZ 1.1/1.3, hypotheses checked: regular/normal model, nef/ample L̂, M·L^{n−1} = 0,
integrable canonical metrics), FAILS for codimension ≥ 2; S3 answered; S4 handled (fails at (iii) on EP5, same as on ζ_K). Gate: NO.
Early stops: none triggered (no pairing is R by definition; the pairing is simply not R).
What a λ-tower would need, and why these cannot supply it (attempts around the obstruction, each closed here): (a) rank growth on the
λ-span with divisor classes: impossible, the λ-action is scalar on NS(X) and rank-2 on the correspondence block of NS(X × X) (Theorems
Sc, O); (b) higher-codimension graphs: rank grows, sign has no theorem (S2); (c) non-central λ-structures (lifts ψ_𝔭 generating a CM
algebra K′ ⊋ K inside M_k(K)): the orbit Gram is bilinear in (ψ_𝔞, ψ_𝔟) ∈ K′ ⊗ ℝ, rank ≤ 2k, still Frobenius-eigenvalue (zero-side) data
of Hecke characters of K′; whether such λ-structures exist over O_K at all is track lam's classification (its PREREG P1 predicts CM
with ψ_𝔭 = π_𝔭 only); (d) leaving the canonical metric: K1. The record's sentence stands: the needed object is a prime-defined,
finite-rank level pairing converging to −R_K; CM λ-towers give finite rank (≤ 2) and no convergence.

## 9. Files (all under sq2/ltower/; md5s in out/MD5SUMS.txt)

- PREREG.md 68d492d8d71ee1060785a5278914d179; PREREG_AMEND.md 6923e1546c61abb629bbbcd752de300e (both unchanged after writing).
- MEMO.md rev. 2 (after bb REVIEW_SQ2_LTOWER a68419cc); pre-edit copy memo_pre_bb_f6a0a1b2.md (md5 f6a0a1b2531a09e91e0194cf69767889).
- scripts/ltower_exact.py (sympy, exact; ~10 s), out/ltower_exact.json (P1: identity on 200 random pairs ×3 rings, primitive rank 2,
  max eigenvalue 0; P3: Theorem O identity and the scalar action, k ≤ 4 ×3 rings: all True).
- scripts/ltower_floor.py (python-flint 0.9.0, prec 200; < 1 s), out/ltower_floor.json (Parts A, B certified; Part C computed).
Cost: 2 CPU-min total (far below the 10 CPU-h budget); one alphaXiv read (Yuan–Zhang 1304.3538); no Lean, no subagents.

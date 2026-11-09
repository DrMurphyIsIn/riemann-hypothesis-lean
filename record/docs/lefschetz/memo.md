# Local Lefschetz term at 0 for Q_p^× acting on BC(O(1))

2026-10-12. Agent `lefschetz-local`. This follows up §6 of `gate2/q3_div1_trace.md` (the "sharpest next
lemma" of ASSESSMENT_RH_2026-10-12 §7). Scripts and their outputs are in this directory. conjecture1_proved = False;
nothing here touches positivity or RH.

Labels: PROVED (argument given), COMPUTED (script), CITED (read in the source; theorem number given), CITED-UNVERIFIED
(recalled or only the abstract read), CONJECTURED.

## Summary (6 lines)

1. A local term at the isolated fixed point 0 is **defined**, with no properness: Hansen-Kaletha-Weinstein's Lefschetz-Verdier formalism for v-sheaves (arXiv:1709.06651, §4 and §5.3, after Lu-Zheng 2005.08522) applies to BC(O(1)) → ∗ with Λ (ULA, since it is cohomologically smooth). Properness is needed only for the *global* formula.
2. **Question (1) is answered yes for every |u| ≠ 1**, modulo one routine locality check: loc_0(u) = 1 for |u| < 1 and |u|^{-1} for |u| > 1. This is 1/|1−u|_p when u acts by pullback along x ↦ ux, which is Connes's weight 1/|1−u^{-1}|_p in his ξ(u^{-1}x) convention. The proof combines P¹, the symmetry of PGL₂(F_q), HKW Prop. 5.3.2, and a Lang-theorem conjugation.
3. Conceptually, loc_0 is the trace on the **stalk** i₀*Λ = Λ for contracting u and on the **costalk** i₀^!Λ = Λ(−1)[−2] for expanding u. The Tate twist that the Q3 memo worried about is exactly that costalk.
4. Unit shell (|u| = 1): the multiplicity of the fixed point 0 of u on the imperfect Lubin-Tate disc F̄_p[[X]] is **exactly 1/|1−u|_p = p^{v(u−1)}**, which is Serre's i_G of the cyclotomic tower (COMPUTED). The local term is PROVED equal to it for u ∈ μ_{p−1} and for p = 2, u = −1 (loc = 2). For general wild u it is CONJECTURED. §10 reduces the case of integer u to standard compatibilities, by deforming over O_C: the p^n-fold point splits into the p^n transversal points μ_{p^n} − 1.
5. If that conjecture holds, then **question (2) is yes**: Artin's formula ⟨a_G, χ⟩ = f(χ) turns ∫(1−χ)·loc_0 over Z_p^× into the conductor exponent m, i.e. m log p·f(0) (COMPUTED for all characters mod 3⁴, 5³, 7³). For j_!Λ the local term is −Swan.
6. The memo's caution was half right. The global traces are tr RΓ = 1 and tr RΓ_c = |u|^{-1}, and each matches loc_0 on one side only, but the boundary term is supported where expected: on the unit-circle Teichmüller points (contracting u), or on the unit shell (wild u), where it equals 1 − p^{v(u−1)}.

## 0. Conventions

- **The space.** X := BC(O(1)) ≅ Spd F̄_p[[X^{1/p^∞}]] over ∗ = Spd F̄_p. In the Lubin-Tate coordinate for f(X) = pX + X^p (reduced mod p), we have [p](X) = X^p, [ζ](X) = ζX for ζ ∈ μ_{p−1}, and [ε](X) ∈ X + X²F_p[[X]] for ε ∈ 1+pZ_p. (In the Ĝ_m coordinate [ε](X) = (1+X)^ε − 1; the two coordinates are isomorphic over F_p.) FS Prop. II.2.5(iii),(iv): partially proper and cohomologically smooth of dimension 1 over ∗. FS §II.3.3: X is a v-sheaf, not a diamond, because it contains the non-analytic point 0 = Spd F̄_p. FS Cor. II.2.4 and its proof: X ∖ 0 ≅ Spd E_∞, where E_∞ is the completed Q̆_p(μ_{p^∞}). The quotient by Z_p^× is Spd Q̆_p, and the quotient by φ = p is Div¹ (CITED, read in `gate2/q3/fs.txt`).
- **The action.** g_u(x) = u·x. The operator on cohomology is pullback g_u^* with the canonical g_u^*Λ = Λ. This is HKW's convention: u : g^*A → A, operator RΓ → RΓ(g^*A) → RΓ.
- **The classical weight.** The distributional trace of ξ ↦ ξ∘g_u on L²(Q_p, dx) is ∫δ(x − ux)dx = 1/|1−u|_p (Atiyah-Bott form). Connes (math/9811068, Thm 4) uses U(u)ξ(x) = ξ(u^{-1}x), i.e. g_{u^{-1}}, whose weight is 1/|1−u^{-1}|_p. **The task's phrase "1 for |u| < 1, |u|^{-1} for |u| > 1" is 1/|1−u|_p**. It equals Connes's 1/|1−u^{-1}|_p after u ↔ u^{-1}, so the two statements are the same claim in different conventions. The unitary (half-density) weight is |u|^{1/2}/|1−u|_p = p^{−|k|/2} for |u| = p^{−k}, k ≠ 0.

## 1. Literature (task A)

- **Lu-Zheng**, "Categorical traces and a relative Lefschetz-Verdier formula", arXiv:2005.08522, Forum Math. Sigma 10 (2022) e10 (CITED-UNVERIFIED: abstract only). Their 2-category of cohomological correspondences: a dualizable object (= ULA) has a characteristic class in H⁰(Fix, K_Fix), and the trace is functorial along proper maps.
- **Hansen-Kaletha-Weinstein**, arXiv:1709.06651, "On the Kottwitz conjecture for local shtuka spaces" (CITED, read in `lit/hkw.txt`). §4 transports Lu-Zheng to v-stacks. **Thm. 4.3.8**: the relative LV formula for proper push-forward. **Def. 4.3.11**: loc_x(g, A) for an isolated fixed point x ≅ S. **§5.3**: the definition of loc_β(u, F) for f : X → S representable in nice diamonds, F f-ULA, and β ⊂ Fix(c) open-closed and proper over S. Properness of X is **not** required for the local term; it is required for "tr = Σ loc". **Prop. 5.3.1**: local terms commute with base change S' → S. **Prop. 5.3.2**: local terms on a perfect scheme over k equal those on its ♦ over Spd k. **Thm. 4.6.1**: local terms of g ∈ G agree with those on [X/G]. They remark that local terms are "highly inexplicit", that comparing true and naive terms "was only settled very recently by Varshavsky", and that their key tool is "local terms are constant in families".
- **Varshavsky**, math/0505564 (contracting correspondences: naive local terms; the locality of local terms) and **arXiv:2003.06815**, "Local terms for transversal intersections" (true = naive when Γ meets Δ transversally) (CITED-UNVERIFIED: abstracts and search summaries; theorem numbers not checked). **Fujiwara** (Deligne's conjecture via rigid geometry): not re-read.
- **Mieda**, arXiv:1011.1720, "Lefschetz trace formula for open adic spaces" (CITED-UNVERIFIED, abstract). It proves a fixed-point formula for non-proper smooth adic spaces **assuming no set-theoretic fixed points on the boundary**. §5 shows this fails for the unit shell, where u fixes the boundary germ.
- **Scholze**, "Étale cohomology of diamonds" §27 (via HKW §5.3): the comparison c*_X for perfect schemes (CITED through HKW).
- **Serre**, *Local Fields* IV §1, IV §4, VI §2: i_G, the lower numbering of Q_p(μ_{p^N}), the Artin character a_G(s) = −i_G(s) for s ≠ 1 and totally ramified extensions, and f(χ) = ⟨a_G, χ⟩. **Wintenberger** (field of norms): the Galois action of Q_p(μ_{p^∞})/Q_p on X_K = F_p((X)) is the Lubin-Tate action and preserves ramification (CITED from memory, standard).
- **Burnol**, math/0101068, "Sur les formules explicites I": the conductor operator. This is the operator-theoretic home of the ramified term (CITED-UNVERIFIED, search result only).
- **Search result:** we found no paper computing a Lefschetz local term on a Banach-Colmez space, and none identifying Connes's unit-shell weight with i_G of the Lubin-Tate tower (a negative search, not a proof of absence; the identification is elementary and may be folklore).

**Answer to A.** For an isolated fixed point of a non-contracting map on a diamond or v-sheaf, the local term is defined by HKW §5.3 as the image of the cohomological correspondence in H⁰(Fix, K_{Fix/S}), restricted to the point. Hypotheses: F is ULA over S (automatic for Λ on a cohomologically smooth X), and {x} is open-closed in Fix and proper over S. No contraction hypothesis is needed for the *definition*. Contraction (Fujiwara, Varshavsky) only serves to *compute* the term naively, and properness only to *sum* the terms.

## 2. Classical side (task B(i))

**2a. Cut-off trace (COMPUTED, `bs_trace.py` (a)).** Let V_M be the functions on p^{−M}Z_p that are invariant under p^MZ_p (dimension p^{2M}), let P be the projection onto V_M, and let T_u ξ = ξ(u·). Then

  tr(P T_u P) = Σ_{cosets C} vol{y ∈ C : uy ∈ C}/vol C = 1/|1−u|_p  exactly, for every u ≠ 1 with v(u−1) ≤ M.

Proof sketch (PROVED). For |u| < 1, only C = p^MZ_p is mapped into itself, with ratio 1. For |u| > 1, only C = p^MZ_p contributes, with ratio vol(u^{-1}p^MZ_p)/vol(p^MZ_p) = |u|^{-1}. For |u| = 1 with v(u−1) = n, the cosets x with (u−1)x ∈ p^MZ_p are the p^n classes in p^{M−n}Z_p/p^MZ_p, each with ratio 1. The script checks p = 2, 3, 5, M = 2, k ∈ [−2, 2] and several units, e.g. p = 3: u = 3 → 1, u = 1/3 → 1/3, u = 4 → 3, u = 10 → 9. **On the Q_p side there is no cut-off dependence and no boundary term.** By ultrametricity, the large-|x| shells are permuted freely.

**2b. Unitary normalisation and Weil's p-term (COMPUTED, (c)).** Σ_k log p·|p^k|^{1/2}·(1/|1−p^k|_p)·f(k log p) = 0.906243295300473 (p = 2) and 0.570158097726686 (p = 3) for f = e^{−0.7x²}. These are the W_p(f) values of the Q3 memo (C4) to all digits.

**2c. Ramified twist (COMPUTED, (b)).** For h = χ·f(log|·|), the unit shell contributes χ-dependently only through Pf∫_{Z_p^×} χ(u)/|1−u|_p d*u. The divergent part at u = 1 does not depend on χ. In normalised Haar measure,

  ∫_{Z_p^×} (1 − χ(u)) / |1−u|_p du = m = conductor exponent of χ,

checked for **every** Dirichlet character mod 3⁴, 5³, 7³ (minimum = maximum = m in each conductor class). This is Q3 memo C3, in units of log p·f(0). §5 explains why it holds.

## 3. Algebraic toy: P¹ over F̄_p (task B(ii))

**Proposition 1 (PROVED).** Let q = p^k, k ≥ 1, ζ ∈ μ_{p−1}, and g = [ζ]∘Frob_q : x ↦ ζx^q on P¹_{F̄_p}, or on its perfection. Then for the constant sheaf, with canonical cohomological correspondences,

  loc_x(g) = 1 and loc_x(g^{-1}) = q^{-1} at every fixed point x, in particular at x = 0.

*Proof.* Since ζ^q = ζ, g commutes with Frob_q and is the q-Frobenius of an F_q-form P' of P¹, given by the cocycle [ζ]. By Lang (Br(F_q) = 0), P' ≅ P¹_{F_q}. So Fix(g) = P'(F_q) has q+1 points (COMPUTED by brute force in `p1_toy.py` for seven (p, k, ζ)), and Aut(P')(F_q) ≅ PGL₂(F_q) commutes with g and acts transitively on Fix(g). Local terms are invariant under transport of structure by automorphisms commuting with the correspondence, so all q+1 local terms of g are equal, and likewise for g^{-1}. The perfection P^{1,perf} is proper and Fix is finite, so LV gives Σ_x loc_x = tr(g^* | RΓ(P¹)). g acts on H² = Λ(−1) by deg(Frob_q) = q and on H⁰ by 1. Hence loc(g) = (1+q)/(q+1) = 1 and loc(g^{-1}) = (1+q^{-1})/(q+1) = q^{-1}. ∎

For g^{-1} on the imperfect P¹, the cohomological correspondence is (c₁, c₂) = (id, g) with u : Λ → g^!Λ the topological-invariance isomorphism. It acts on RΓ by (g^*)^{-1}. Normalising instead by the fundamental class (the trace map of a finite flat map of degree q) multiplies it by q, and that version has local term 1. This factor q is where |u|^{-1} enters: the perfectoid automorphism p^{-k} forces the topological normalisation.

**Proposition 1' (PROVED).** For ζ ∈ μ_{p−1} ∖ 1 acting linearly, loc_0 = 1, because Γ meets Δ transversally (dg = ζ ≠ 1; Varshavsky 2003.06815, CITED-UNVERIFIED). Also loc_0 + loc_∞ = tr = 2. **For p = 2, u = −1** acts by t ↦ 1/t (t = 1+X), whose only fixed point in characteristic 2 is t = 1 (COMPUTED over F_{2^n}, n ≤ 5). Hence **loc_0(−1) = tr(g^*|RΓ(P¹)) = 2 = 1/|1−(−1)|_2**. This is a wild unit-shell case, proved outright.

Where the "expanding correction" lives in the toy: nowhere. With the topological normalisation, the expanding local term is |u|^{-1} pointwise, at 0 and at every other fixed point.

## 4. Transfer to BC(O(1)): question (1)

**Theorem 2 (PROVED modulo (L) below).** For every u ∈ Q_p^× with |u|_p ≠ 1, the HKW local term of g_u at 0 ∈ BC(O(1)), for the constant sheaf, is

  loc_0(u) = 1 if |u| < 1,  loc_0(u) = |u|^{-1} if |u| > 1,  i.e. loc_0(u) = 1/|1−u|_p.

*Proof.*
(i) **u = p^kζ.** BC(O(1)) is the open subfunctor {x topologically nilpotent} of (A^{1,perf}_{F̄_p})^♦ ⊂ (P^{1,perf})^♦. It is the union of the rational loci {|x|^n ≤ |ϖ|}, locally on the test space, and is stable under g_u^{±1}. By HKW Prop. 5.3.2, local terms on (P^{1,perf})^♦ over Spd F̄_p equal the schematic ones from Prop. 1. By (L), the local term at 0 does not change when we restrict to the open BC(O(1)).
(ii) **General u = p^kε, k ≠ 0** (Lang conjugation). Write ε = ζε' with ζ = ω(ε) and ε' ∈ 1+pZ_p (all of Z_2^× when p = 2). Let G be the pro-unipotent group of automorphisms X ↦ X + a₂X² + … with a_i ∈ F̄_p. These act on the v-sheaf BC(O(1)) and fix 0. Put g₀ = [p^kζ] and σ(φ) = g₀^{-1}φg₀. On each truncation G/G_{≥N} (a connected unipotent group), σ is a q-power Frobenius up to inverse, twisted by the finite-order ad[ζ] (coefficient a_j ↦ (ζ^{j−1}a_j)^{1/q}). By Lang-Steinberg, φ ↦ σ(φ)φ^{-1} is surjective on each truncation, with fibres torsors under finite groups. So it is surjective on G by compactness. Choose φ with σ(φ)φ^{-1} = [ε'], so that φ^{-1}g_uφ = g₀. Transport of structure gives loc_0(u) = loc_0(p^kζ). ∎

(L) **Locality** says that the HKW local term at an isolated fixed point is unchanged by restriction to an open U ⊃ {x} stable under the correspondence. For schemes it is standard: the class is built from sheaf operations on X ×_S X and C, all of which commute with open restriction (SGA 5 III; Varshavsky math/0505564 §1; CITED-UNVERIFIED). For v-sheaves the same construction (HKW, before Def. 4.3.5) is used verbatim, but **we have not seen it stated**. This is the only unchecked input to Theorem 2.

**Conceptual form (PROVED for the values; the interpretation is standard).** loc_0(u) = tr(u | i₀*Λ) = 1 for contracting u (x ↦ x^{p^k}·(unit) attracts to 0), and loc_0(u) = tr(u | i₀^!Λ) = tr(u | Λ(−1)[−2]) = |u|^{-1} for expanding u. Contracting fixed points see the stalk and repelling ones see the costalk. This is the p^Z-analogue of the hyperbolic-localization principle FS use for G_m-actions (FS Intro, quoted in `fs.txt` l. 2302). **So |u|^{-1} does enter through a Tate twist, as Q3 §6 predicted. It is the twist of the costalk, not of global H²_c.**

## 5. Unit shell, ramification and the conductor: question (2)

**Proposition 3 (COMPUTED; PROVED by hand).** For u ∈ Z_p^× ∖ 1 acting on the imperfect disc F̄_p[[X]],

  i(u) := length F̄_p[[X]]/(X − [u](X)) = ord_X([u](X) − X) = p^{v_p(u−1)} = 1/|1−u|_p.

*Proof.* Write u = 1 + p^n w with w a unit. In the Ĝ_m coordinate, (1+X)^u − 1 − X = (1+X)((1+X^{p^n})^w − 1) = wX^{p^n} + ⋯. For |u| < 1, ord = 1. The model is canonical: in the coordinate X^{1/p} the formula for [u] is the same, so every imperfect model gives the same i(u). `multiplicity.py` checks 865 random u for p = 2, 3, 5, 7 on all shells v(u−1) ≤ 5, plus |u| < 1. ∎

**Corollary (PROVED).** i(u) = i_G(σ_u), Serre's lower-numbering function for Gal(Q_p(μ_{p^N})/Q_p), since v_L(ζ_{p^N}^{u−1} − 1) = φ(p^N)/φ(p^{N−n}) = p^n (COMPUTED for N = 4). Through FS Cor. II.2.4, BC(O(1)) ∖ 0 = Spd E_∞ and E_∞^♭ = perfection of F̄_p((X)), the field of norms of the cyclotomic (Lubin-Tate) tower. **So Connes's unit-shell weight 1/|1−u|_p is precisely the ramification of the tower BC(O(1)) ∖ 0 → Spd Q̆_p (→ Div¹), measured as the multiplicity of the fixed point 0.** The tame part is i = 1 (u ≢ 1 mod p). The wild part is i = 1 + ψ_{cyc}(upper jump of u) = p^n.

**Conjecture 4.** loc_0(u) = i(u) = 1/|1−u|_p for all u ∈ Z_p^× ∖ 1. Evidence:
- PROVED for u ∈ μ_{p−1} ∖ 1 and for p = 2, u = −1 (Prop. 1').
- For algebraic curves, the LV local term of an automorphism at an isolated fixed point, with constant coefficients, is the intersection multiplicity (Weil's fixed point formula, plus additivity and conservation of number; CITED-UNVERIFIED for the pointwise statement). Example: Artin-Schreier y^p − y = x^m, σ : y ↦ y+1, fixed only at ∞, has tr(σ|H*) = m+1 = i_∞(σ).
- Expected proof: deform g_u inside analytic automorphisms of the disc so that the p^n-fold fixed point splits into p^n transversal ones (local term 1 each, by Varshavsky's transversal theorem for diamonds, not known), then use HKW-style constancy in families. Note that Theorem 2's Lang trick cannot work here: i(u) is a conjugation invariant and is ≠ 1, so g_u is not conjugate to anything algebraic of finite order (except p = 2, u = −1).

**Proposition 5 (PROVED, given Conjecture 4).** For χ of conductor p^m, twist the cohomological correspondence by χ(u). The unit-shell part of T_p(h) = Pf∫_{Q_p^×} h(u)|u|^{1/2} loc_0(u) d*u satisfies

  Pf_triv − Pf_χ = log p·f(0)·∫_{Z_p^×}(1 − χ(u)) loc_0(u) du = m log p·f(0) = log(cond χ)·f(0).

*Proof.* χ factors through G = (Z/p^N)^× for N ≥ m. On each coset of 1+p^NZ_p (other than the trivial one, where 1−χ = 0), loc_0 = i_G. So the integral is (1/|G|)Σ_{s≠1}(χ(1) − χ(s))i_G(s) = ⟨a_G, χ̄⟩ = f(χ̄) = m. Here a_G(1) = Σ_{s≠1}i_G(s), a_G(s) = −i_G(s), and this is Artin's conductor formula (Serre VI §2). `bs_trace.py` (b) confirms it for all characters. ∎

So question (2) has a positive answer, conditional on Conjecture 4. The conductor enters as the **Artin character of the Lubin-Tate tower, read off from fixed-point multiplicities**, not through inertia cohomology. That is why Div¹ with L_χ (where RΓ = 0) misses it, and why BC(O(1)), which keeps the fixed point 0, sees it. For p = 2 and χ of conductor 4 the integral is 2, which uses loc_0 on the coset 3+4Z_2. Only u = −1 in that coset is proved.

**Remark (PROVED from additivity).** For the sheaf j_!Λ_χ (extension by zero from the punctured disc), the triangle j_! → Λ → i_{0*} gives loc_0(u, j_!) = χ(u)(i(u) − 1) = −χ(u)·sw_G(u). The integrated unit-shell term is then m − 1 = Swan conductor for ramified χ: the Grothendieck-Ogg-Shafarevich shape.

## 6. Global traces and where the boundary contributes

Over C, D = BC(O(1)) × Spa C is the open perfectoid disc. RΓ(D) = Λ, and RΓ_c(D) = Λ(−1)[−2] (FS Prop. V.2.1 proof: Rf_!Rf^! = id, Rf^!Λ invertible). u^* acts on H²_c by its degree, |u|^{-1}: this comes from Frobenius on H²(P¹) via the equivariant iso H²_c(D) → H²(P¹), and Z_p^× acts by degree-1 automorphisms. Table (COMPUTED, `p1_toy.py`, p = 3):

| u | loc_0 = 1/\|1−u\| | tr RΓ(D) | tr RΓ_c(D) | tr RΓ_c − loc_0 | tr RΓ − loc_0 |
|---|---|---|---|---|---|
| p² (contracting) | 1 | 1 | 9 | 8 | **0** |
| p^{−2} (expanding) | 1/9 | 1 | 1/9 | **0** | 8/9 |
| 1+p (wild, Conj. 4) | 3 | 1 | 1 | −2 | −2 |
| 1+p² (wild, Conj. 4) | 9 | 1 | 1 | −8 | −8 |
| 2 (tame) | 1 | 1 | 1 | 0 | 0 |

- **Contracting.** RΓ(D) has no boundary term. On RΓ_c the excess p^k − 1 is carried by the p^k − 1 Teichmüller fixed points μ_{p^k−1} on |x| = 1, which are honest fixed points of x ↦ x^{p^k} in P¹. In the Q_p-picture they sit beyond "infinity of Q_p", which in the x-coordinate is |x| → 1.
- **Expanding.** RΓ_c(D) has no boundary term. That is the memo's "single character |u|^{-1}", and it is correct on this side.
- **Unit shell.** Both global traces equal 1, and the boundary carries 1 − 1/|1−u|_p. Mieda's hypothesis fails here: for p = 2, u = −1, the type-5 boundary point of D in the residue direction X̄ = 0 is fixed. This is exactly the region where Weil needs a finite part.

So the Q3 caution ("tr on RΓ_c is |u|^{±1} and misses one side; the boundary must contribute") is right about the global trace and wrong as an obstruction. The local term at 0 is not the global trace, and it reproduces the full weight. In compact form: 1/|1−u|_p = tr(RΓ) on |u| < 1, tr(RΓ_c) on |u| > 1, and the multiplicity i_G on |u| = 1.

## 7. Synthesis (task C)

**Proposition/Conjecture (the precise statement).** Let Λ = Q̄_ℓ, χ : Q_p^× → Λ^× smooth, and h(u) = χ(u)f(log|u|), with f even, smooth and compactly supported. Define loc_0(u) to be the HKW local term at 0 of g_u on BC(O(1)) → ∗ with the canonical correspondence on Λ, and T_p(h) := Pf∫ h(u)|u|^{1/2}loc_0(u) d*u, where the finite part at u = 1 is taken χ-independently. Then T_p(h) is Weil's p-local term for χ, including −log(cond χ_p)·f(0).

Status of each piece:
- definition of loc_0: CITED (HKW §5.3; X → ∗ is nice and Λ is ULA);
- |u| ≠ 1: PROVED modulo locality (L) (Theorem 2);
- unit shell, μ_{p−1} and p = 2, u = −1: PROVED;
- unit shell, general wild u: CONJECTURED (Conj. 4), with the multiplicity = 1/|1−u| identity COMPUTED/PROVED;
- conductor: PROVED given Conj. 4 (Prop. 5);
- the half-twist |u|^{1/2}: a choice of √p, i.e. Λ(½). It is put in by hand, as in Q3 §2.

**What this changes in the Q3 verdict.** Q3 §6's open question now has a mostly positive answer. The transverse factor 1/|1−u|_p **is** a genuine ℓ-adic Lefschetz-Verdier local term at the fixed point 0 of the Div¹-cover BC(O(1)). Its three regimes are stalk, costalk, and ramification multiplicity. So "the p-term's natural home" is upgraded from "W_{Q_p} representation theory plus a hand-inserted Connes weight" to "a fixed-point local term on BC(O(1)) ⊃ BC(O(1)) ∖ 0 → Div¹". The unit-shell part of that upgrade is still conjectural.

**What it does not change.**
- (a) Everything here is local. It is the p-adic analogue of the ultrametric computation in §2a, and that computation already had no boundary problems.
- (b) There is no positivity: local terms are signed numbers, and nothing here produces Weil's sign.
- (c) The global traces are characters (1 and |u|^{-1}). Integrated against h they give "pole-type" terms ĥ at the edges. Speculatively, the per-place boundary terms |u|^{-1} − 1/|1−u| are where a global theory would have to put the zeros. **We have not attempted any global statement.**
- (d) The archimedean analogue (twistor P¹, the weight e^{x/2}/sinh x) is untouched.

## 8. Out of reach / not done

- (L) for v-sheaves is not verified in print. It is formal, but someone should check HKW's construction (before their Def. 4.3.5) against open restriction.
- Conjecture 4 for wild u of infinite order (p odd: every u ∈ 1+pZ_p ∖ 1). Two things are missing: Varshavsky's transversal theorem, and "constancy of local terms in families of analytic correspondences", both on diamonds or on rigid curves over C.
- We did not read Fujiwara, the full Lu-Zheng paper, Varshavsky's theorem numbers, or Mieda's precise boundary condition. Those citations are marked UNVERIFIED.
- The χ-twisted version was done by scaling the correspondence by χ(u). An honestly equivariant version on [BC(O(1))/Q_p^×] via HKW Thm. 4.6.1, where the fixed locus in Q_p^× × X is profinite and the local terms form a distribution, was not set up. The divergence at u = 1 is presumably the non-isolatedness of Fix there: the component {1} × X meets Q_p^× × {0}. That would make Weil's finite part a clean-intersection excess term. SPECULATIVE.

## 9. Next lemma

**Lemma (target).** Let p be odd and u ∈ 1+pZ_p ∖ 1, with n = v_p(u−1). The HKW local term at 0 of g_u on the open perfectoid disc over Spd C, with constant coefficients, equals p^n.

**Suggested route.**
1. Prove a *finite-jet* statement: loc_0 depends only on the class of [u](X) mod X^{p^n+1}, for example via Verdier's specialization to the normal cone / deformation to the tangent cone (as in Varshavsky 2003.06815) in the diamond setting.
2. Find a finite-order element σ of the Nottingham group over F̄_p, of order p, depth p^n − 1 (prime to p, as required), with the same jet. By Katz-Gabber, σ is the completion of an automorphism of a proper curve. There, Weil's formula gives loc = i(σ) = p^n.
3. Conclude with HKW Prop. 5.3.2.

Note that step 2 is constrained: an order-p element of depth d needs p ∤ d, and d = p^n − 1 qualifies. Whether its jet can match [u] mod X^{p^n+1} is a finite computation, which is the next script to write (`nottingham_jet.py`, not yet written).

## Files

- `the internal tree/lefschetz/memo.md` (this memo)
- `the internal tree/lefschetz/multiplicity.py` and `multiplicity_output.txt`: i(u) = 1/|1−u|_p, i_G check, p = 2, u = −1
- `the internal tree/lefschetz/bs_trace.py` and `bs_trace_output.txt`: cut-off trace, Artin conductor, W_p rebuild
- `the internal tree/lefschetz/p1_toy.py` and `p1_toy_output.txt`: P¹ fixed-point counts, deduced local terms, boundary table
- `the internal tree/lefschetz/coherent_vs_ladic.py` and `coherent_vs_ladic_output.txt`: Q1 Lemma C test, Weierstrass-degree deformation (§10)
- `the internal tree/lefschetz/lit/hkw.txt`: text of arXiv:1709.06651 used for the HKW citations

## 10. Addendum after [owner]-23's handoff

**Conventions.** In 23's normalisation (Q3 §2-3), u acts by ξ ↦ |u|^{-1/2}ξ(u^{-1}x) with weight
|u|^{-1/2}/|1−u^{-1}|_p, and Haar measure has vol(Z_p^×) = log p. Translated:

  weight₂₃(u) = |u^{-1}|^{1/2} · loc_0(u^{-1}).

Their operator is our g_{u^{-1}} with the half twist Λ(½), so every statement above transfers by u ↦ u^{-1}. The non-unitary form ("1 for k > 0, p^{−k} for k < 0", with |u| = p^{−k}) is loc_0(u^{-1}) in our notation. **Overlap.** `bs_trace.py` (b) and (c) re-derive C3 and C2. They are not repeats: (b) uses Artin's formula ⟨a_G, χ⟩ over *all* characters mod 3⁴, 5³, 7³ rather than C3's shell split. (c) rebuilds W_p from loc_0, which is the new content. No C1, C4 or C5 work was redone. The archimedean side is left to 23.

**The Q1 Lemma C lead, tested (`coherent_vs_ladic.py`, COMPUTED + PROVED).**
- *On the tilt, a coherent Lefschetz number fails.* On F̄_p[[X]], the holomorphic local term at 0 is the Grothendieck residue Res₀ dX/(X − [u]X), which lies in F̄_p. For wild u the true multiplicity p^n is 0 in F̄_p. The residues come out as 2, 1, 2, … (p = 3) and 4, 2, 4, … (p = 5), with no relation to p^n. A coherent or holomorphic Lefschetz number on BC(O(1)) itself cannot produce 1/|1−u|_p.
- *On the untilt, it succeeds.* Over S = Spd C with a characteristic-0 untilt C^♯, Fontaine's fundamental exact sequence (H⁰ of 0 → O → O(1) → i_{∞*}C^♯ → 0, using H¹(X, O) = 0 from FS Prop. II.2.5(ii)) is

  0 → Q_p·t → BC(O(1))_S → (A¹_{C^♯})^♦ → 0,

and it is u-equivariant, with u acting **linearly** on A¹_{C^♯}. The Atiyah-Bott holomorphic local term at 0 of x ↦ ux is 1/(1−u) ∈ Q_p ⊂ C^♯, and |1/(1−u)|_p = loc_0(u) on every shell. This is exactly Lemma C's shape (N_p of the holomorphic trace). We get the identity

  loc_0^{ℓ-adic}(u; BC(O(1))) = | 1/det(1 − d g_u) on the untilted line |_p,

PROVED for |u| ≠ 1 (Theorem 2), u ∈ μ_{p−1}, and p = 2, u = −1. For wild u it holds iff Conjecture 4 does.
- *Mechanism (CONJECTURED, heuristic).* The local term at 0 should factor through the Fontaine sequence as (transversal local term on A¹_{C^♯}: 1) × (distributional trace of scaling on the Q_p-fibre over 0: 1/|1−u|_p, which is §2a's Bruhat-Schwartz trace). Λ on the locally profinite fibre is not ULA, so HKW's local term is not defined there, only a distribution, so this factorisation is not a theorem. It would explain why Connes's L²(Q_p) computation and the ℓ-adic one agree: **Connes's local space is the fibre of BC(O(1)) → G_a over 0.** The Haar-measure twist of that fibre would play the role of the costalk twist |u|^{-1}.

**Conjecture 4 for integer u (reduction).** Let u ≥ 2 be an integer prime to p with n = v_p(u−1). Over S = Spd O_C, consider the formal disc G = Spf O_C[[X]] with [u](X) = (1+X)^u − 1.
1. Its fixed locus is finite flat over O_C of Weierstrass degree p^n (COMPUTED for 18 (p, u); PROVED: the roots are 1+X ∈ μ_{p^n}).
2. On the generic fibre, the action is the restriction of the algebraic map t ↦ t^u on P¹_{C^♯}. Its fixed points are 0, ∞ and μ_{u−1}, all transversal: the derivative is 0 at 0 and ∞, and u ≠ 1 at the roots of unity. Hence the local terms are 1 (Varshavsky 2003.06815, CITED-UNVERIFIED; consistent with tr = 1+u = #Fix). The disc |t−1| < 1 contains exactly μ_{p^n}.
3. HKW §5.3 allows a general base S. The fixed locus β is proper over S, so loc_β ∈ H⁰(Spd O_C, Λ) = Λ. Base change (Prop. 5.3.1) to the closed point, where the fibre is Spd F̄_p[[X]], i.e. BC(O(1)) up to perfection, and to the generic point gives

  loc_0(u; BC(O(1))) = Σ_{ζ ∈ μ_{p^n}} loc_{ζ−1} = p^n = 1/|1−u|_p.

Inputs not checked:
- (L) locality;
- the comparison of local terms for the analytification of P¹_{C^♯} with ♦, the analogue of HKW Prop. 5.3.2 for rigid spaces (Scholze ECD §27);
- that Λ is ULA for Spd O_C[[X]] → Spd O_C. Expected: the geometric fibres are cohomologically smooth open discs.

Given these, Conjecture 4 holds for all integers u ≥ 2, a dense subset of every unit shell. Two ways to reach all u ∈ Z_p^× and hence Prop. 5's conductor statement unconditionally: (a) local constancy of loc_0 in u; (b) the transversal theorem on rigid curves, after which the same deformation works verbatim for every u ∈ Z_p^×.

**Revised next lemma.** Prove (a): u ↦ loc_0(u) is locally constant on Q_p^× ∖ {1}. HKW Thm. 4.6.1 (local terms of g ∈ G versus [X/G], with G = Z_p^× acting on BC(O(1)) or on G/Spd O_C) is the natural tool, since there local terms over a profinite fixed locus form a distribution. Alternatively prove (b). Either one, together with the integer case above, settles question (2). The Nottingham/Katz-Gabber route of §9 is superseded: the Lubin-Tate deformation over O_C is the natural algebraisation, and it is the same tower whose ramification produces the conductor.

**Leads not pursued:** Leichtnam math/0603576 (not read; still the nearest "p-adic transversal" Lefschetz literature).

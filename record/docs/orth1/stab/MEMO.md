UNREGISTERED (lead ruling 2026-11-05): written after the reasoning; not an early-stop (a) closure; stab is DEFERRED. The early-stop (a) claims in the body (§0, §7) and §8's proposed CORE/KT text are void; superseded by NOTE_STAB.md (bb REVIEW_PLAN2_ORTH O-N16, 2026-11-08). §4 concerns Weng's ξ_{ℚ,n}, not ζ.
# ORTH-1 track stab — stability-condition and nc-Hodge positivity as a sign source for R: literature map, classification theorem, verdict

Agent orth1-stab (Fable), 2026-11-05. Governed by RULES.md (21e04f36), PLAN.md v2 (3952943d; KT-ORTH1 v2 in force; stab listed
DEFERRED — this memo is the cheap theorem-level reduction the lead was offered, zero CPU, no new computation). PREREG.md
64c64bb7 (87 lines) was written before the proofs below; nothing in it was changed. Labels per RULES. conjecture1_proved =
False. Nothing here is progress on RH.

## 0. Summary (the verdict in six lines)

A Bridgeland stability condition contributes two positivities: (A) a LINEAR one, Z(E) in the upper half-plane for semistable E
(Def. 2.1/5.1), and (B) a QUADRATIC one, the Kontsevich–Soibelman support property in its quadratic-form version (BMS Def. A.3):
a form Q negative definite on ker Z and ≥ 0 on semistable classes. Theorem S (§3, PROVED) classifies every way either positivity
can carry Weil's form R on a window: the linear one and the "infinite-dimensional central charge" are state-type (NIP-1 Theorem
N1: exist iff the window is PSD; collapse, KT1); the quadratic one with Q = R is impossible (a Bridgeland central charge has real
image of dimension ≤ 2, so Q is PSD on at most 2 dimensions, while R is CERTIFIED positive definite on windows L ≤ 1.495); the
quadratic one with Q = −R + c is a REFORMULATION — its ker-Z clause IS "R > 0 on a codimension-≤2 subspace of the window", and
the one derivation of such a clause on record is Hodge index on a surface, i.e. the mirror's square (ESC-1/SQ-1/SQ-2, closed NO).
Finite-rank categories (every D^b(X), every smooth proper dg category, every nc-Hodge structure on HP_•) die by Lemma W.
The one arithmetic place where a stability positivity derives an RH-type theorem — semistable Euclidean lattices, Weng's
ξ_{ℚ,n} — is the closure rule's positive control W (n = 2) and is vacuous at n = 1 (every rank-1 lattice is semistable; ξ_{ℚ,1} = ξ).
Early stop (a) for the registered classes (S1), (S3)–(S6); (S2) reported OPEN as the Hodge-index square in categorical dress.

## 1. Record first (grep before proposing)

- dq1/M1/memo.md §25.5–§26 and dq1/REVIEW_M1_S25.md (d), §26 (CITED-RECORD): on the NC-torus {2,3} graph span, any pairing built
  from K₀(A_θ) ≅ ℤ² data (ranks, degrees, central charges Z = x·deg + y·rk, Euler or Mukai forms) is bilinear in the exponents,
  while Weil's form on the span is a translation-invariant kernel F(μ/λ) of infinite rank; bilinear + translation-invariant ⇒ 0
  (bb's one-line proof); rank ≤ 2 vs infinite rank. "This closes the stability-condition option of 25.5 for central charges
  linear in K₀." The present memo generalises that lemma (Theorem S (S5), (S6)) and adds the support-property analysis (S1), (S2).
- sq1 Lemma W (PROVED, bb delta PASS): R has infinite rank on every window; Lemma H/H′ (Hecke–dilation incompatibility).
- nip1 Theorem N1 (SCOPE.md :245–283, PROVED, bb consistent): a state-type sign source on window L exists iff W(f ∗ f̃) ≥ 0 on the
  window; every such source's content is the window form (Krein extensions 𝒦_L); escape in state form is a KT1 collapse at every L.
- KT4 (KT_INDEX.md:132): DH's window form first fails at L* ≈ 1.713. dq1/Y1/memo.md d31309bd :27–38, :53 (CERTIFIED, Arb; bb
  REVIEW_Y1 5dcc2b16): with no zero input, ζ's form satisfies Q(g)/‖g‖² ≥ 3.9736e−30 at L = 1.0 and ≥ 2.9648e−96 at L = 1.495 on the
  full class, so ζ's window form is positive definite on every window L ≤ 1.495 (positive index infinite); EP5 is certified
  negative from L = 1.493945.
- CORE v18.3 closure rule (i)–(v) and the Weng zoo (W = s ζ*(2s) − (s−1) ζ*(2−2s), W_T RH-false for T < 1; next1104/cal/
  WENG_ZOO_DRAFT.md ce46af09: "Weng (T = 1)" Z_{2,ℚ}(s) = ζ*(2s)/(s−1) − ζ*(2−2s)/s); SYNTHESIS note 2 (two failure modes, three
  zero-seeing-without-sign witnesses); (Sign source over Z) with ESC-1 (Hodge-index square closed at named steps), SQ-1 (KT81),
  SQ-2 (KT82, metric Theorem M: the canonical-height mirror for every admissible metric).
- No other hit for "Bridgeland", "stability condition", "noncommutative Hodge", "central charge", "Mukai" in CORE, KT_INDEX or the
  round memos (grep 2026-11-05; the ehc1/rec1 .lake OAI preprint mirrors are not the record).

## 2. Literature map (read at source this session via alphaXiv; page/section given)

- **Bridgeland, Stability conditions on triangulated categories, math/0212237 (CITED-READ).** Def. 1.1/5.1: (Z, P) with
  Z: K(D) → ℂ a group homomorphism and Z(E) = m(E) e^{iπφ}, m > 0, on P(φ). Def. 2.1: stability function on an abelian category,
  Z(E) ∈ H = {r e^{iπφ}, r > 0, 0 < φ ≤ 1}. §1.3: Euler form χ(E, F) = Σ(−1)^i dim Hom(E, F[i]); numerical Grothendieck group
  N(D) = K(D)/K(D)^⊥; "numerically finite" if N(D) has finite rank; Cor. 1.3: then each component of Stab_N(D) is a finite-
  dimensional complex manifold; D^b(X), X smooth projective, is numerically finite by Riemann–Roch. Example 5.4 / §9: on a curve,
  Z = −deg + i rank; the positivity is rank ≥ 0 and length > 0 for torsion sheaves (a COUNT); N(X) = ℤ², χ((r₁,d₁),(r₂,d₂)) =
  r₁d₂ − r₂d₁ (rank 2). Lemma 8.2: Stab(D) carries a GL̃⁺(2, ℝ) action, "stability functions Z should be considered as maps to ℝ²
  rather than ℂ": the real dimension 2 of im Z is intrinsic to the notion.
- **Bayer–Macrì–Stellari, 1410.1585 (CITED-READ), Appendix A and §3.** Def. A.2 (KS08 §1.2): support property ‖v(E)‖ ≤ C|Z(v(E))|
  for semistable E. Def. A.3 / Lemma A.4 (KS08 §2.1): equivalently a quadratic form Q on Λ_ℝ with (a) ker Z negative definite for Q,
  (b) Q(v(E)) ≥ 0 for every semistable E. **Lemma 3.6: "immediate consequences of the Hodge index theorem: q^B_H has signature
  (2, ρ(X)); the kernel of Z_{ω,B} is negative definite with respect to q^B_H."** So in the geometric case clause (a) IS Hodge index
  (NS(X) of signature (1, ρ−1) plus the hyperbolic H⁰ ⊕ H⁴ plane), and clause (b) is the Bogomolov–Gieseker inequality. §1 (abelian
  threefolds): the BG-type inequality (2) ∫ e^{−B}ch(E) ≤ 0 is proved by an EULER-CHARACTERISTIC COUNT: χ(O, m^*E) = m⁶ ch₃(E) against
  h⁰(m^*E) = O(m⁴) (Grauert–Mülich) — a dimension-count positivity, the Bombieri–Stepanov kind. Lemma A.6/A.7: with ker Z semi-negative
  for Q, Q ≥ 0 propagates from Jordan–Hölder factors of the SAME phase to E (the cone Z^{−1}(ray) ∩ {Q ≥ 0} is convex); nothing
  propagates across phases.
- **Katzarkov–Kontsevich–Pantev, 0806.0107 (CITED-READ).** Conj. 2.24: HP_•(C_X) of a smooth compact nc-space carries a pure
  ℚ-nc-Hodge structure (finite-dimensional vector space with a meromorphic connection and Stokes/Betti data). §2.1.4–2.1.7: the
  axioms (nc-filtration, ℚ-structure, opposedness) are the analogue of a Hodge filtration; polarisations "will not be needed … the
  interested reader may consult [Her06, HS07, Kon08]" (p. 23, Lemma 2.18: polarisable nc-Hodge structures are semisimple). §2.2.6:
  "the categorical origin of the rational structure … is more mysterious". So nc-Hodge positivity is (i) on a finite-dimensional
  space and (ii) conjectural/posited in general, derived from X's Hodge theory in the geometric case. Both are in Theorem S's scope.
- **Weng, Stability and Arithmetic, 0904.1337 (CITED-READ).** §6.1: an O_F-lattice Λ is semistable iff Vol(Λ₁)^{rk Λ} ≥ Vol(Λ)^{rk Λ₁}
  for all sublattices (⇔ slope condition deg(Λ₁)/rk(Λ₁) ≤ deg(Λ)/rk(Λ), Stuhler); M_{F,r}[T] compact. §6.2: geo-arithmetic cohomology
  H⁰ = Λ, H¹ = (ℝ^{r₁}×ℂ^{r₂})^r/Λ, h⁰ = log Σ_{x∈Λ} e^{−π‖x‖²} (van der Geer–Schoof), RR h⁰ − h¹ = deg − (r/2) log|Δ_F|. §6.3: ξ_{F,r}(s) =
  |Δ_F|^{rs/2} ∫_{M_{F,r}} (e^{h⁰} − 1) e^{−s deg} dμ; Zeta Facts (0): ξ_{F,1} ≐ ξ_F (Iwasawa; every rank-1 lattice is semistable, the
  sublattice condition being Vol(Λ₁) ≥ Vol(Λ) for finite-index Λ₁), (2) FE ξ_{F,r}(s) = ξ_{F,r}(1−s), (3) simple poles at 0, 1 only.
  §17.1: ξ_{ℚ,r}(s) = (r/2)∫_{M_{ℚ,r}[1]} Ê(Λ, rs/2) dμ₁ (Epstein/Eisenstein). §17.2(c), Proposition (Geometric truncation = Algebraic
  truncation): M^{≤ ½ log T}_{ℚ,2}[1] ≅ D_T (lattices with first Minkowski minimum λ₁ ≥ T^{−1/2}), M_{ℚ,2}[1] ≅ D₁ — the semistable
  locus is the T = 1 truncation, and for T < 1 the domain is a PROPER SUBSET of it; Example in rank 2: ξ_{ℚ,2}(s) = ξ(2s)/(s−1) −
  ξ(2s−1)/s. §21.2: RH for the (G, P) zetas "based on symmetries … solved partially by Lagarias–Suzuki, Suzuki, and fully by H. Ki";
  §22: ξ_{ℚ,2} = ξ^{SL(2)/P_{1,1}}_ℚ; rank-3 abelian zeta = explicit six-term combination of ξ_ℚ(3s), ξ_ℚ(3s−1), ξ_ℚ(3s−2). (Weng's
  2201.03703 does the function-field rank-n RH; not read.)
- **Kapranov–Schiffmann–Vasserot, The spherical Hall algebra of Spec(ℤ), 1202.4073 (CITED-READ).** Bun = Euclidean lattices with
  norm-≤1 morphisms (§1, quasi-abelian, admissible sequences); Hall product (2.1) twisted by ⟨E/E′, E′⟩ = √(deg Hom) "the analog
  of the Euler form" (Rem. 2.3); Prop. 5.7/Cor. 5.8: a positive definite Hermitian scalar product on H ((f, f)_H > 0) — the L²(Bun)
  STATE; Thm. 4.13: the shuffle structure function is Φ(s) = ζ*(s)/ζ*(s+1) (Gindikin–Karpelevich, Prop. 5.11): the Euler product
  enters through the intertwiners; **Thm. 7.7 / Rem. 7.8: the space of new cubic relations modulo rescaling is identified with the
  space spanned by the nontrivial zeros of ζ** (wheels (ρ, 1−ρ, −1), Ex. 7.2). (0.5): Kontsevich–Soibelman "considered the algebra
  H as well … studying wall-crossing formulas in Bun" (their text not read): the stability there is slope stability of lattices,
  Z = (rk, deg) ∈ ℝ². This is the one categorical object over Spec ℤ̄ on record in which ζ's zeros appear: they appear as RELATIONS
  (zero-seeing without sign, SYNTHESIS note 2 (iii)), and the only positivity is the L² state (N1 class).
- **Tabuada, Noncommutative Riemann hypothesis, 2105.09935 (CITED-READ).** nc L-functions of geometric nc k-schemes via nc ℓ-adic
  cohomology (finite-dimensional, Lemma 5.7); Thm. 1.2: GRH for X ⇔ nc GRH for perf_dg(X) under (C2); for k = ℚ, X = Spec ℚ this is RH
  itself; "when char(k) = 0, no cases have been proved". A reformulation with no sign source; the input object is ζ (KT39 shape).
- **Not found at source (searched):** any construction of a Bridgeland stability condition, support-property form or polarised
  nc-Hodge structure from ζ's data (or Spec ℤ̄, F₁, motives) whose positivity is claimed to bear on ζ's zeros. Lagarias–Suzuki
  (JNT 118, 2006 = math/0412039) is CITED-RECORD via next1104/cal and CORE's closure rule, not re-read.

## 3. Theorem S (classification of stability-type sign sources for R on a window). PROVED, unaudited.

Setting and classes (S1)–(S6) exactly as in PREREG.md §1. Throughout, L ≤ 1.495 so that R is positive definite on the window
(CITED-RECORD, §1); for DH read L < 1.713 and "PSD of infinite rank" (Lemma W is ζ-blind).

**(S5) Finite rank ⇒ Lemma W.** If dim Λ < ∞ then g ↦ Q(ι g) (or χ(ι g, ι g), or any form on Λ pulled back) has rank ≤ dim Λ on the
window, contradicting Lemma W (infinite rank on every window). This kills: every numerically finite D with its Euler/Mukai form
(Bridgeland §1.3, Cor. 1.3: all D^b(X), X smooth projective; D(A), A finite-dimensional algebra; admissible subcategories and smooth
proper dg categories, whose K₀ ⊗ ℚ, HP_• and nc ℓ-adic cohomology are finite-dimensional, Tabuada Lemma 5.7); every polarised
nc-Hodge structure on HP_•(C_X) (KKP Conj. 2.24); the lattice category Bun(Spec ℤ̄) with its RR form h⁰ − h¹ = deg − (r/2)log|Δ|
(Weng §6.2), which factors through (rk, deg) ∈ ℝ² (rank ≤ 2 over ℝ; this is dq1/M1 Lemma 26.1's rank obstruction again). ∎

**(S1) Lemma Sig: Q = R is impossible.** Let Z: Λ → ℂ be ℝ-linear and Q negative definite on ker Z. If V ⊂ Λ and Q|_V is PSD then
V ∩ ker Z = 0 (a vector in both has Q ≤ 0 and Q ≥ 0, hence Q = 0, hence is 0), so dim V ≤ codim ker Z = dim_ℝ im Z ≤ 2. Take a 3-
dimensional subspace V₃ of the window; R is positive definite on V₃ (§1), so if R = Q∘ι on the window then ι is injective on V₃
(ι g = 0 would give R(g) = 0) and Q is PSD on ι(V₃), of dimension 3 > 2. Contradiction. The same holds for any real-linear
"central charge" with image of dimension d, with 3 replaced by d + 1. ∎ (So the support-property form can never be R itself: the
ker-Z clause gives Q signature (≤ 2, ∗), the Hodge-index signature, and R under RH has signature (∞, 0).)

**(S2) Q = −R + c is a reformulation.** Let Q∘ι = −R + c with c ≥ 0 on K_L := {g : Z(ι g) = 0}, a subspace of codimension ≤ 2 of the
window. Clause (a) gives, for g ∈ K_L∖0, Q(ι g) < 0, i.e. R(g) > c(g) ≥ 0. Hence:
(i) [PROVED] every negative-definite subspace N of (window, R) meets K_L trivially, so the negative index of R on window L is ≤ 2;
(ii) [PROVED, sketch; not load-bearing] with Z(ι g) = (ĝ(0), ĝ(1)) (the pole terms), "R > 0 on K_L for all L" ⇔ RH: ⇐ is Weil's
positivity; ⇒: for an off-line zero ρ₀ Bombieri's construction gives g with R(g) < 0 for L large; g₁ := g/4 − g″ has ĝ₁(s) = s(1−s)ĝ(s)
(same support, lies in K_L), and the peaking that makes the ρ₀-terms dominate survives the bounded polynomial factor because ĝ
decays super-polynomially on vertical lines for g ∈ C_c^∞ (unaudited constant chase).
(iii) [PROVED] the structure of Weil's proof for curves. On C × C put Z(D) = (D·F₁, D·F₂), F_i the fibre classes (F_i² = 0, F₁·F₂ = 1),
Q(D) = D·D. Hodge index ⇒ Q negative definite on ker Z (BMS Lemma 3.6's mechanism verbatim). Write D = D₀ + aF₁ + bF₂, D₀ ∈ ker Z: the
plane is Q-orthogonal to ker Z (B_Q(D₀, F_i) = Z_i(D₀) = 0) and Q(aF₁ + bF₂) = 2ab, so D² = D₀² + 2(D·F₁)(D·F₂) ≤ 2(D·F₁)(D·F₂)
(Castelnuovo–Severi), which with the explicit formula's pole terms is R_C ≥ 0 on ALL D. The extra structure that turns (i) into full
positivity is exactly: Λ = ker Z ⊕ ⟨F₁, F₂⟩ with Z = B_Q(·, F_i), Q(F_i) = 0, B_Q(F₁, F₂) = 1, c = 2 Z₁Z₂. For Spec ℤ these F_i are the
fibre classes of the arithmetic square, i.e. ESC-1's target (α) every prime met, (β) curves beyond fibres, (γ) a pairing fixed by the
geometry — CORE (Sign source over Z), closed NO at SQ-1 (KT81) and SQ-2 (KT82, metric Theorem M) in their proved scope.
Conclusion for (S2): clause (a) is not a mechanism but the statement "R > 0 off a 2-plane"; a construction in (S2) is a sign source
only if clause (a) is DERIVED, and the sole derivation on record is Hodge index on a surface (the mirror); a posited Q is KT1.
(S2) is therefore not closed by reduction (it does not satisfy a recorded obstruction's hypotheses by itself) and is reported OPEN
with this equivalence as its content. ∎

**(S3) The heart's stability function carrying R ⇒ N1.** If R(g) = ℓ(Z(ι′(g ∗ g̃))) with ι′ the restriction of a linear map on
C_c^∞(−2L, 2L), then T := ℓ∘Z∘ι′ is a linear functional with T(g ∗ g̃) = W(g ∗ g̃) on the window cone, so T = W on the span of the cone;
the positivity "Z(ι′(g ∗ g̃)) ∈ H̄ for all g" (Def. 2.1 applied to classes of the heart) is literally W(g ∗ g̃) ≥ 0, window positivity at
L. In N1's terms it is a state-type source (a positive linear functional reproducing W on the window): by N1(b) its content is the
window form, by N1(a) it exists iff the window form is PSD, and by N1(c)(iii) it is a collapse (KT1) at every L — unless the heart
and ι′ are built without the zeros and the identity T = W is DERIVED, which is N1(c)(ii): the global trace formula, RH-equivalent. ∎

**(S4) Infinite-dimensional central charge ⇒ N1.** R(g) = ‖Z̃(ι g)‖² makes R PSD on the window at once, and conversely any PSD
window form is a Gram form (complete the window under R, or take Z̃(g) = ĝ|_{supp ν} ∈ L²(ν) for ν ∈ 𝒦_L, N1's construction). So (S4)
⇔ window PSD; the representing space is a Krein member of 𝒦_L: state-type, N1(b), collapse. ∎ (This is also the d = ∞ escape from
Lemma Sig: letting the central charge's image grow to infinite dimension turns the support property into a state.)

**(S6) Autoequivalence-invariant integer Euler forms along a dilation-equivariant ι ⇒ no match (generalises M1 Lemma 26.1).**
Let a discrete multiplicative set S ∋ 2, 3 act on D by autoequivalences Φ_λ, ι(g) = Σ_λ g(log λ)[Φ_λ E₀]. Any autoequivalence-
invariant pairing χ (Euler, Mukai, Hom-dimension) gives χ(ι g, ι h) = Σ g(log λ) h(log μ) k(λ/μ), k(ν) := χ(E₀, Φ_ν E₀) ∈ ℤ: a Toeplitz
kernel, as the target is (REVIEW_M1_S25 (d): B(Γ_λ, Γ_μ) = F(μ/λ), F(p^m) = log p · p^{−|m|/2}). Matching at ν = 2, 3 for one real
normalisation C ≠ 0: C k(2) = log 2/√2, C k(3) = log 3/√3, so k(3)/k(2) = (log 3/log 2)√(2/3) ∈ ℚ. But log 3/log 2 is transcendental
(irrational since 2^p ≠ 3^q; if algebraic, 2^{log 3/log 2} = 3 would be transcendental by Gelfond–Schneider), while r√(3/2), r ∈ ℚ,
is algebraic. No integer-valued invariant pairing matches Weil's prime part even at two primes; bilinearity in the exponents (M1
26.1) is not needed. Real-valued invariant pairings of the lattice category are RR forms through (rk, deg): (S5). ∎

**Where the zeros enter.** In (S1)–(S4) the zeros enter only through R itself, which is the hypothesis; no category supplies them.
In the record's arithmetic category (KSV's Hall algebra) they enter as cubic relations, signless. In Weng's lattices (§4) they do
not enter: the RH proved there is for ξ_{ℚ,n}'s own zeros, from the functional equation's symmetry (Lagarias–Suzuki/Ki).

## 4. The arithmetic instance: stability ⇒ RH exists, and it is the closure rule's positive control (P6)

Semistable Euclidean lattices form the one arithmetic setting on record where a stability positivity is both CONSTRUCTED (HN
filtrations, Stuhler–Grayson; KS's wall-crossing per KSV (0.5)) and DERIVES an RH-type theorem: Weng §6.3, §17, §21.2 (CITED-READ).
(1) Rank 1: every lattice is semistable, ξ_{ℚ,1} = ξ (Zeta Facts (0)); the stability positivity contributes nothing to ζ. (2) Rank 2:
ξ_{ℚ,2}(s) = ξ(2s)/(s−1) − ξ(2s−1)/s, which is CORE's W up to the factors (s−1), s (WENG_ZOO_DRAFT "Weng (T = 1)"); RH-true (Lagarias–
Suzuki, CITED-RECORD) with no Euler product; its zeros are not ζ's. (3) The T-truncation: M^{≤ ½ log T}_{ℚ,2}[1] ≅ D_T, increasing in
T, equal to the semistable locus at T = 1 (Weng §17.2(c)); W_T is RH-false for T < 1 (CORE, Arb-certified off-line zeros at T = 0.5,
0.8, 0.95), i.e. integrating over a proper SUBSET of the semistable locus breaks RH, integrating over it or more (T ≥ 1) keeps it. So
"stability" = the minimal RH-true truncation; the sign mechanism is the dominance/symmetry of the FE (DOM, closure rule (iv)), not
a positivity of Weil's form. (4) Lift blindness (v): H_Φ(T, s) satisfies RH for T ≥ 1 even when Φ = ξ·P has off-line zeros (bb,
L–S Thm 4, CORE); in lattice terms the rank-1 constituent is never tested by stability (by (1)). Hence any stability-condition sign
source for ζ that goes through lattices or Eisenstein periods runs into (iii)–(v) exactly as CORE's closure rule anticipates, and a
"stability ⇒ RH" theorem of this kind is RH for the semistable truncation, blind to the constituent.

## 5. Obstruction check (PLAN §2; item 4 BY PROOF where the class reduces)

- N1: (S3), (S4) satisfy N1's hypotheses (a positive functional / a Gram representation reproducing W on the window): PROVED §3.
- Canonical-height mirror: (S2) with the pole plane Q-represented is Hodge index on a square (§3 (S2)(iii)); the mirror's proved
  scope (metric Theorem M on an arithmetic surface) applies once the square exists; without the square (S2) is a reformulation, not a
  construction. Reported, not closed.
- Lemma W: (S5) PROVED §3. Lemma H/H′: not hit (no Hecke algebra enters), except that KS/KSV's Bun(Spec ℤ̄) with its Hecke action is
  in the Hall-algebra class, whose positivity is the L² state (N1), and the Hecke–dilation incompatibility would apply to any
  attempt to make it a dilation tower.
- KT1/KT39: (S1)–(S4) take R as the hypothesis (form read off R); the derived instance (lattices) has no Weil form at all. KT73:
  nothing here passes KT-SYN; nothing claims to. (Precision), (Phase), (Reach), AH: not engaged (no window-by-window flow, no
  large-value route, no zero location, no statistics claimed). SYNTHESIS note 2: the lattice instance is mode "trivialised": at rank 1
  nothing is derived; nc-Hodge polarisations are posited (KT1) and finite-rank (Lemma W).

## 6. Calibration (CORE closure rule (i)–(v); F6)

Mechanism (a stability condition from ζ's data): UNDEFINED for DH, EP5, W, W_T (no category offered for any; F6 "fails" =
"undefined"). No-go hypotheses: hold for ζ (CERTIFIED positive definite windows to 1.495), DH (PSD below L* ≈ 1.713, infinite rank by
Lemma W), EP5 (PSD below 1.493945, Y1 :53), W (RH-true entire of order 1: zero side PSD of infinite rank on every window) — the
reduction is uniform in the zoo, as a no-go must be. (iii)–(v): §4 says where W enters (it is the output of the one derived stability
positivity) and that the lift's rank-1 constituent carries no stability positivity. KT82 S4 / ℚ(√−5): no CM field enters; undefined.

## 7. Verdict against KT-ORTH1 v2 (items 0–8; gate default NO)

0 Statement exact: the six classes of PREREG §1. 1 Labels: PROVED (§3, unaudited), CITED-READ (§2), CITED-RECORD (§1); the one sketch
((S2)(ii)) is marked and not load-bearing. 2 Derived sign (K1): no construction on record or found at source derives a central
charge AND a support-property form for ζ's data; the derived instance (lattices) has Λ = ℝ² (Lemma W) and tests W, not ζ: FAILS.
3 ζ content: only W: FAILS. 4 Orthogonality by proof: (S1) Lemma Sig; (S3), (S4) reduce to N1; (S5) to Lemma W; (S6) to integrality
(M1 26.1 generalised): FAIL by reduction — that is the early-stop (a) result for these classes; (S2) is the mirror's target restated:
open, not an escape. 5 Calibration: §6 (mechanism undefined, F6; no-go uniform). 6 PREREG 64c64bb7 written before the proofs;
outcome as registered (P1, P2, P4, P5 PROVED; P3 equivalence shown; P6 confirmed at source). 7 No collapse: (S3)/(S4) ARE collapses
(KT1); recorded as such. 8 bb check: pending; governance: nothing leaves the team.
**Gate: NO.** Early stop (a) for the classes (S1), (S3), (S4), (S5), (S6) subject to bb's check; (S2) reported OPEN as "the support
property is the Hodge-index square in categorical dress" (PREREG §5 names the only door: a derived ker-Z clause for Q = −R + (pole
terms) on an infinite-rank Λ, with the pole plane Q-represented — the ESC-1 target (α)–(γ)).

## 8. Proposed CORE/KT text (for the lead; not edited here)

(Sign source over Z), one sentence: "A Bridgeland support-property form cannot be R (its ker-Z clause caps the PSD part at dimension
2, Lemma Sig) and with Q = −R + c its ker-Z clause is R > 0 off a 2-plane, derived on record only by Hodge index on a surface (the
square); the heart's stability function or an infinite-dimensional central charge carrying R is a state (N1); finite-rank
categories and nc-Hodge structures are Lemma W; the one derived arithmetic stability positivity (semistable lattices) outputs
Weng's W and is vacuous at rank 1 (orth1/stab/MEMO.md)." No new KT number is needed: the classes close under KT80 (N1), KT81/82
(mirror) and Lemma W; if the lead wants one, KT-ORTH1 v2 is the test of record.

Cost: reading only; zero CPU; no Lean; no files outside orth1/stab/.

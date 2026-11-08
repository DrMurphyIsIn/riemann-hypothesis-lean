# HAR-1 / H1: decidable structure tests on Haran's commutative sum (T3, then T1)

2026-11-04. Track H1. Inputs: PLAN.md 95869b8b (KT-HAR1 v2.1), H0/H0_memo.md 4d48fb7c,
REVIEW_KT_HAR1.md (bb, with Add.1–2). Labels: PROVED (proof here), COMPUTED (script and
output named, with range), CITED-READ (location), CONJECTURED. Nothing here is RH progress.

## 0. Verdicts in one screen
- **T3: NOT FOUND** (not a proved E3 negative), with three PROVED pieces:
  - Theorem A (§2): the sum over F(F_q), i.e. the brief's "A ⊗_{F_q} A", is totally
    commutative and equals F(B ⊗_{F_q} B) = C × C exactly. No excess. The same
    construction on Z gives F(Z) ⊗_{F(Z)} F(Z) = F(Z), the diagonal.
  - For Haran's actual base F[F_q^*] (analogue of F{±1} = O(spec Z‾)): the tot-com
    quotient is C × C (B1), C × C is a closed subspace of the spec (B2) holding every
    field-valued point (B3); extra points NOT FOUND (B4, no truncation computable).
  - Stop (§5 item 3, restated after bb's review): by C1 + C4 every pairing on either
    side is a transport along π or Haran's (8.7.7); on Z, π lands on spec Z (no surface
    pairing). KT-HAR1 v2.1's "no new pairing" stop is MET: CLOSED at KT1, PROVED as a
    stop condition, whatever T1.3/B4 decide.
- **T1: PARTIAL.** PROVED: fibre over (p, q) = spec(F(F_p) ⊗_{F{±1}} F(F_q)), and it is
  EMPTY when 2 ∈ {p, q} (T1.2, a cross-copy Bézout through the shared −1). NOT FOUND:
  both odd; dimension.
- Plan: replace the brief's object by (β'); do not run T2/T4; close at KT1 (no new
  pairing, PROVED stop; bb REVIEW_HAR1_H1 1aacce9e), superseding the gate-default NO of §7. Nothing here is RH progress.

## 1. Objects and conventions
- CFR = Haran's commutative F-rings (S5 = arXiv 1508.04636 Def. 1.3.1 (1.3.6)); F(R) = the
  F-ring of matrices over a commutative ring R; F( ) is fully faithful (S5 (2.1.5)) and
  F(R) is totally commutative (S5 (2.1.3)). Sums are categorical sums (pushouts) in CFR
  (S5 Thm 1.1). The totally commutative quotient of a pushout of F(R)'s is F of the
  pushout of rings, by full faithfulness: F(R_1) ⊗^{tot-com}_{F(R_0)} F(R_2) =
  F(R_1 ⊗_{R_0} R_2). All CITED-READ via H0 §2.
- A prime of A ∈ CFR is a subset p ⊂ A_{[1]} closed under b ∘ (a_1 ⊕ … ⊕ a_n) ∘ b'
  (a_i ∈ p) whose complement is multiplicative (S5 Def. 3.1.1). For A under F(Z) in
  two ways, A_{[1]} carries two ring additions +_1, +_2 (S2 = arXiv 1709.05831 (10.21)),
  and a prime is a prime ideal of both rings (S2 p. 24). CITED-READ via H0 §3, §8.
- B = F_q[t] (C = A^1 ⊂ P^1), or B = F_q[x, y]/(y^2 − x^3 − ax − b) (C = E minus the
  origin O; the place at infinity of E is O, of P^1 is ∞). The FF analogue of η_R is
  that place (PLAN T3). For the affine computations below the place at infinity is
  handled by the standard gluing and never enters the algebra, because every
  statement below is about the AFFINE sum; the compactified object is glued from
  affine sums exactly as Haran glues spec Z‾ ∏ spec Z‾ (S2 (10.1)), so a statement
  proved for all affine pieces holds for the glued object.
- Three sums are in play; the brief writes "A ⊗_{F_q} A" and bb K2 "the commutative
  sum", which do not fix the base, so all three are treated:
  - (α) L_α := F(B) ⊗_{F(F_q)} F(B), base = constants WITH their addition;
  - (β') L_β' := F(B) ⊗_{F[F_q^*]} F(B), base = the monoid F-ring of the constants'
    units, additions NOT shared. This is the literal analogue of Haran's
    Z ⊗_{F{±1}} Z: S2 (10.2), (10.6) take the sum over F{±1} = F[Z^*], and S1 (0.41)
    gives O(spec Z‾) = F[±1], so Haran's base is the constants of the compactified
    curve WITHOUT addition. CITED-READ via H0 §2.4, §3.
  - (β) L_β := F(B) ⊗_F F(B), base = the absolute point (S1 (0.21) writes Z ⊗_F Z).
- Classical targets (COMPUTED, scripts/t3_classical_targets.py →
  out/t3_classical_targets.txt): Δ² = 2 − 2g, Γ_F² = q(2 − 2g), Γ_F·Δ = #C(F_q), and
  the Castelnuovo–Severi inequality D² ≤ 2(D·f_1)(D·f_2) on D = aΔ + bΓ_F, |a|, |b| ≤ 3,
  for P^1 over F_5, F_7 and for y² = x³ + x + 1 over F_5, F_7, F_11 and y² = x³ + 2x + 3
  over F_7 (#E = 9, 5, 14, 6; CS holds, maximum of D² − 2(D·f_1)(D·f_2) is 0). These
  are what any construction must reproduce; they are Weil's numbers, not Haran's.

## 2. T3(i)/(ii), part A: the sum over F(F_q) is C × C exactly (PROVED)

**Theorem A.** For any commutative ring R_0 and commutative R_0-algebras B_1, B_2 that are
generated as rings by elements of degree [1] (every ring is), the commutative sum
F(B_1) ⊗_{F(R_0)} F(B_2) in CFR is totally commutative, hence equals
F(B_1 ⊗_{R_0} B_2). In particular L_α = F(B ⊗_{F_q} B), i.e. spec(L_α) = C × C
(affine part) with NO excess, for C = P^1 and for C = E.

*Proof.* Total commutativity (S5 (1.3.1)) is the condition
TC(a, b): (⊕_J a) ∘ (⊕_X b) = (⊕_Y b) ∘ (⊕_I a) for a ∈ A_{Y,X}, b ∈ A_{J,I}.
(1) TC is closed under composition in each argument: if TC(a_1, b) and TC(a_2, b) with
a_1 ∘ a_2 defined, then (⊕_J a_1 a_2)(⊕_X b) = (⊕_J a_1)(⊕_J a_2)(⊕_X b)
= (⊕_J a_1)(⊕_{X'} b)(⊕_I a_2) = (⊕_Y b)(⊕_I a_1)(⊕_I a_2); and under block sum:
⊕_J(a_1 ⊕ a_2) = τ ∘ ((⊕_J a_1) ⊕ (⊕_J a_2)) ∘ τ' for the F-permutations τ, τ' that
reorder J ⊗ (X_1 ⊔ X_2), and ⊕_{X_1 ⊔ X_2} b = (⊕_{X_1} b) ⊕ (⊕_{X_2} b); TC with the
permutations is the naturality of the symmetric monoidal structure (ε strict monoidal,
S5 §1.2). Symmetrically in b. So TC holds on A × A as soon as it holds on G × G for a
generating set G of A under ∘ and ⊕.
(2) L_α is generated by the images of F(R_0) and of degree-[1] elements: F(B_i) is
generated by F(R_0), δ, δ^t and B_i ⊂ F(B_i)_{1,1} (an n × m matrix over B_i is a block
sum of δ-corollas ∘ diag(entries) ∘ δ^t-corollas, S2 §7 "δ generates"), and δ, δ^t
already lie in F(R_0).
(3) Pairs of generators: both in the image of F(R_0): TC holds in F(R_0) (S5 (2.1.3))
and is preserved by F-ring maps. One of them of degree [1], b ∈ A_{1,1}: TC(a, b) is
exactly centrality (S5 (1.3.5)), and commutative ⟹ central (S5 (1.3.7)); L_α is
commutative by construction. Both of degree [1]: TC is ∘-commutativity in degree
[1], again a case of centrality.
(4) Hence L_α is totally commutative, so it is the sum in the full subcategory of
totally commutative F-rings, which is F(B_1 ⊗_{R_0} B_2) by full faithfulness
(§1, first bullet) together with the following step (full faithfulness alone does not
make F( ) preserve pushouts): a totally commutative F-ring generated by images of
F(R)'s and containing the addition δ of F(R_0) is F of its degree-[1] ring, since δ
makes A_{[1]} a commutative ring (−1 comes from R_0) and total commutativity puts every
element in matrix form; compare Durov's argument (S2 Remark 7.17), used by Haran for
Z ⊗ Z = Z. □ [Precision added after bb's review, REVIEW_HAR1_H1 1aacce9e.]

**What Theorem A says for T3.** The object the brief literally names,
A ⊗^{comm}_{F_q} A, is the ordinary surface C × C: its spec is spec(B ⊗ B), the excess
over the ordinary tensor product is EMPTY, the Frobenius graph is the classical
divisor (s − t^q) resp. the classical graph on E × E, and Castelnuovo–Severi holds
with the classical numbers of §1 (Weil). This is a pass of KT item 3 only in the
trivial sense bb's K2 already excluded ("the quotient check is trivial"): nothing of
Haran's non-additivity is present, because the base F(F_q) carries the addition.

**The same construction on Z.** Theorem A applied with R_0 = Z gives
F(Z) ⊗_{F(Z)} F(Z) = F(Z): the diagonal. So the construction that reproduces C × C
reproduces, on the number-field side, exactly the diagonal that KT item 2 forbids.
The only way to get excess on the Z-side is to take the base WITHOUT addition
(F{±1} or F), and then the honest FF calibration is (β') or (β) in §3, not (α).

**Why Haran's base lacks the addition (CITED-READ).** O(spec Z‾) = Z ∩ Z_R = F[±1]
(S1 (0.41)): compactifying at η_R intersects with the non-additive Z_R and kills the
constants' addition. On the FF side, O(C‾) for a complete curve is F_q with its
addition: the FF compactification is additive. So the two sides are NOT the same
construction with different inputs; the mechanism that makes Z ⊗_{F{±1}} Z exceed the
diagonal (no shared addition) has no counterpart in the geometry of C × C.

## 3. T3, part B: the sum over F[F_q^*], Haran's actual analogue

Write L = L_β' = F(B) ⊗_{F[F_q^*]} F(B), π : L ↠ L^{tot-com} its totally commutative
quotient, q = p^f.

**B1 (PROVED). L^{tot-com} = F(B ⊗_{F_q} B), so the totally commutative quotient is
C × C for every q.** By §1 it is F(B ⊗_{Z[F_q^*]} B). Now B ⊗_{Z[F_q^*]} B =
(B ⊗_Z B)/(a ⊗ 1 − 1 ⊗ a : a ∈ F_q^*) = (B ⊗_{F_q} B) ⊗_{(F_q ⊗_{F_p} F_q)} F_q, where
F_q ⊗_{F_p} F_q ≅ ∏_{σ ∈ Gal(F_q/F_p)} F_q and the identification a ⊗ 1 = 1 ⊗ a for all
a ∈ F_q^* (which spans F_q additively) picks out the σ = id factor. Hence B ⊗_{Z[F_q^*]} B
= B ⊗_{F_q} B. □ (For q = p the base Z[F_p^*] → F_p is onto and this is immediate.)

**B2 (PROVED). spec(B ⊗_{F_q} B) embeds in spec(L) as a closed subspace.** spec is a
contravariant functor (S5 §3.2; S3 §22): for a prime p' of L^{tot-com}, π^{-1}(p') is a
prime of L (the ideal condition pulls back along the F-ring map π, and the complement
pulls back to a multiplicative set). π is surjective in degree [1], so
π(π^{-1}(p')) = p' and p' ↦ π^{-1}(p') is injective; its image is the set of primes
of L saturated for π, which is closed in Haran's Zariski topology (it is the set of
primes containing the degree-[1] part of the kernel equivalence ideal). □

**B3 (PROVED). Field-valued points of L are exactly those of C × C.** For an ordinary
field k, Hom_CFR(L, F(k)) = Hom(F(B), F(k)) ×_{Hom(F[F_q^*], F(k))} Hom(F(B), F(k)) by
the universal property; by full faithfulness (S5 (2.1.5)) Hom(F(B), F(k)) =
Hom_Ring(B, k), and Hom_CFR(F[F_q^*], F(k)) = Hom_Monoid(F_q^* ∪ {0}, k) (F[M] is the
free F-ring on the monoid M; S5 §2). So a k-point is a pair of ring maps B → k whose
restrictions to F_q^* agree. If k is given its F_q-structure by one of them, the
other has the same F_q-structure, and the pair is a k-point of C ×_{F_q} C. Hence
L(k) = (C × C)(k) for every field k, and every field-valued point of L factors
through π. □ Consequently the graph of Frobenius, as the SET of points
{(x, F(x))}, lies inside the closed subspace of B2.

**B4 (NOT FOUND). Whether spec(L) has points outside the closed subspace of B2.**
A prime of L not of the form π^{-1}(p') would be a prime p of the ordinary ring
R_1 := (L_{[1]}, +_1) not containing ker(π|R_1), and also a prime of R_2 := (L_{[1]}, +_2),
closed under the mixed operations b ∘ (⊕ a_i) ∘ b'. Deciding this needs a normal form
for L_{[1]}. What is known:
- Haran gives a normal form only for N ⊗_F N (S5 Thm 2.9.1 proof: l/r-labelled
  graphs modulo ≈) and a pictorial one for Z^{⊗n} (S2 §10, (F, G, σ, ε) modulo
  (10.13)–(10.17)); for the self-adjoint variant he states "we do not have canonical
  representatives" (S4 p. 76). CITED-READ via H0 §2.4–2.5. I did not reconstruct a
  confluent rewriting system from the pictures, and without one no finite truncation
  of L_{[1]} is well defined, so no COMPUTED truncation is reported.
- The degree-[1] content of Haran's commutativity (1.3.6) is weak (PROVED, two lines):
  for a ∈ A_{1,n} a tree polynomial P, b ∈ A_{1,m}, d ∈ A_{m,1}, (1.3.6) says
  P(w, …, w) = Q(P(d_1, …, d_1), …, P(d_m, …, d_m)) with w = Q(d) = b ∘ d, i.e. every
  "diagonal" polynomial P^{diag}(z) := P(z, …, z) commutes with every linear
  operation Q. By induction on P, P^{diag}(z) = c_P · z with c_P = P^{diag}(1) a constant
  (distributivity of both additions over the shared multiplication), and scalar
  multiplication commutes with every Q. So (1.3.6) imposes NO identity between +_1 and
  +_2 on L_{[1]} beyond distributivity. In particular Eckmann–Hilton does not apply
  (that needs the non-diagonal interchange, which is 1-commutativity, S5 Thm 2.9.1(1)),
  and conversely nothing at degree [1] forces +_1 = +_2 or forces exotic primes out.
  The obstruction to exotic primes, if any, lives in degrees ≥ 2.
- The mixed elements are genuinely new: e.g. e := δ_1 ∘ δ_2^t ∈ L_{[1]} (π(e) = 2) is
  neither 1 +_1 1 nor 1 +_2 1 in the computed example N ⊗_F N (Haran's ∇^{-1}(2) has
  three elements, S4 Appendix p. 82–83, CITED-READ via H0 §2.4), and for q = p ≥ 3 the
  constants' sums agree, 1 +_1 1 = 1 +_2 1 = 2 ∈ F_p^*, while e is not identified with 2
  by any listed relation (CONJECTURED: e ≠ 2 in L_β'). Whether e − 2 (in R_1) is
  nilpotent, i.e. whether such elements are invisible to spec, is exactly B4.

**B5 (CONJECTURED, from B1–B4).** spec(L_β') = spec(B ⊗ B) as a topological space
and the excess is a non-reduced-type thickening carried by the mixed elements. If
true, every cycle of L_β' is a cycle of C × C, and the construction adds nothing. If
false, L_β' has points with no field-valued residue (B3), for which no divisor theory
exists at source. Either branch gives the verdict in §5.

## 4. T3, part C: classes, the Frobenius graph, Castelnuovo–Severi

**C1 (CITED-READ, H0 §4).** Haran defines Cartier divisors, O(D), Div and Pic only for
the curve spec Z‾ (S4 Ch. 8, S2 §11, S5 Ch. 6). On the surface there is no divisor
group, no cycle class, no intersection number, no Δ², and the only pairing is the
postulated (8.7.7). So "the class of Γ_F on L" and "Δ², Γ_F², Γ_F·Δ on L" have no
definition at source for any of (α), (β'), (β).

**C2 (PROVED). Under (α) all of it is classical.** By Theorem A, L_α = F(B ⊗ B), and
Haran's divisors of a totally commutative F(R) are those of R (S4 Ch. 8 reduces to
K^*/O^* of R in degree [1]; Example 3.2.1 Spec F(R) = Spec R). Γ_F is the Cartier
divisor (s − t^q) on A^1 × A^1, resp. the graph on E × E; Δ² = 2 − 2g; Γ_F² = q(2 − 2g);
Γ_F·Δ = #C(F_q); Castelnuovo–Severi holds (Weil). COMPUTED instances in §1. None of
this uses Haran's construction.

**C3 (what can be said under (β')).** The natural candidate for "the Frobenius divisor"
is a degree-[1] element whose zero locus is Γ_F. On A^1 there are at least the
elements f_1 := t_2 −_1 t_1^q, f_2 := t_2 −_2 t_1^q and the mixed
f_{12} := δ_1 ∘ (t_2 ⊕ (−1)·t_1^q) ∘ δ_2^t, all with π(f_i) = s − t^q (PROVED: images
under π; distinctness of the f_i in L_β' is CONJECTURED, it is the Z-analogue of
S5 Thm 2.9.1(2) which Haran asserts but does not write for Z). Any divisor theory on
L_β' must decide whether f_1, f_2, f_{12} are associate (differ by a unit of L_{[1]}).
If they are, the Frobenius divisor is the classical one transported along π, and
Castelnuovo–Severi is the classical inequality restated: a pass by the quotient,
which bb K2 excludes. If they are not, "the" Frobenius class is not defined by the
construction. On E the same trichotomy holds with f_i replaced by the generators of
the ideal of Γ_F in B ⊗ B (two elements), each with ≥ 3 lifts.

**C4 (PROVED, by B3 + C1).** Whatever the answer to B4, the construction yields NO
intersection number on L_β' or L_β: the only points with residue fields are those of
C × C (B3), the only divisor theory at source is for curves (C1), and no pairing other
than (8.7.7) is written anywhere (H0 §4, §8). So Castelnuovo–Severi can be
FORMULATED on L_β' only by transporting the classical theory along π, i.e. by
declaring the excess invisible. That declaration is the conjecture B5, and it is also
exactly what makes the Z-side object spec(Z ⊗_{F{±1}} Z) collapse to the diagonal
spec Z topologically (same declaration, applied to Z ⊗_{F{±1}} Z ↠ Z).

## 5. T3 verdict

**T3 = NOT FOUND for the Frobenius class and Castelnuovo–Severi on (β')/(β); PROVED
trivial pass on (α); and a PROVED dichotomy that closes the route whichever way B4
falls.** Precisely:
1. (α), the object named in the brief: C × C exactly (Theorem A, PROVED). Γ_F and CS
   are classical. The same construction on Z gives the diagonal (PROVED). So (α)
   cannot calibrate a non-diagonal Z-surface: KT item 3 "by the same construction"
   fails for the pair (Z-surface = Z ⊗_{F{±1}} Z, FF-surface = (α)).
2. (β'), Haran's actual analogue: its totally commutative quotient is C × C (B1),
   C × C sits inside spec(L_β') as a closed subspace (B2) carrying all field-valued
   points (B3). Extra points: NOT FOUND (B4; no truncation was computable, range
   = none). No divisor or intersection theory exists on it at source (C1), the
   Frobenius divisor has several candidate lifts whose relation is undetermined
   (C3), and CS can be formulated only by transport along π (C4).
3. Stop condition (PROVED, by C1 + C4; restated after bb's review, REVIEW_HAR1_H1
   1aacce9e). By C1 and C4, any intersection theory on either side is either the
   classical one transported along π or Haran's postulated (8.7.7). On the Z-side π
   lands on spec Z, which is one-dimensional and carries no surface pairing at all, so
   even exotic points over odd (p, q) (T1.3, open) would carry no divisor theory and no
   pairing; (8.7.7) is KT1-dead. Hence KT-HAR1 v2.1's early stop "no new pairing" is
   MET: the surface is CLOSED at KT1, as a proved stop condition, whatever T1.3/B4
   decide. (The earlier B5 dichotomy is withdrawn as stated: B5 is an F_q statement and
   does not decide the Z-side exotic points.) T1.3/B4 stay recorded as NOT FOUND.
The genus ≥ 1 case (E) adds nothing beyond §1's numbers: every statement above is
independent of g, because the mechanism is the base, not the curve.

## 6. T1: points of spec(Z ⊗_{F{±1}} Z) over (p, q)

Base: F{±1}, as in S2 (10.2), (10.6) and S1 (0.41) (§1). Where S1 (0.21) writes Z ⊗_F Z
the statements below marked (F{±1}) do not apply; see T1.4.

**T1.1 (PROVED). The fibre over (p, q) is spec(L_{p,q}), L_{p,q} := F(F_p) ⊗_{F{±1}} F(F_q).**
A prime of L = Z ⊗_{F{±1}} Z lying over (p) in copy 1 and (q) in copy 2 contains
p·_1 1 and q·_2 1 and is closed under both additions (S2 p. 24), so it is a prime of
the quotient of L by the equivalence ideal generated by p_1 ≡ 0, q_2 ≡ 0, and
conversely primes of that quotient pull back (B2 argument). Colimits commute, and
F(Z)/(p ≡ 0) = F(F_p) (the quotient is the sum F(Z) ⊗_{F[x]} F with x ↦ p resp. 0, and
Theorem A's argument makes it totally commutative, so it is F(Z/p)). □

**T1.2 (PROVED, F{±1}). No points over (2, q) or (q, 2), q odd: L_{2,q} = 0.**
The map F{±1} → F(F_2) sends −1 ↦ 1 (as −1 = 1 in F_2); the map F{±1} → F(F_q) sends
−1 ↦ −1_q. In the pushout their images agree: j_2(−1_q) = 1. Copy 2 satisfies the
cancellation relation (S2 (7.5)) δ ∘ (1 ⊕ (−1)) ∘ δ^t = 0, so
j_2(2_q) = j_2(δ ∘ (1 ⊕ 1) ∘ δ^t) = j_2(δ ∘ (1 ⊕ (−1)) ∘ δ^t) = 0.
But 2_q ∈ F_q^* is a unit of F(F_q) for q odd, so 1 = j_2(2_q) ∘ j_2(2_q^{-1}) = 0 ∘ (…) = 0
(0 ∘ x = 0 since [0] is initial and final, S5 §1.2). Then a = a ∘ 1 = 0 for every
degree-[1] element, and L_{2,q} has no prime (a prime's complement is a
multiplicative set containing 1 ≠ 0). □ This is bb's "cross-copy Bézout" (E1): the
shared constant −1 transports 1 + 1 = 0 from F_2 into F_q.

**T1.3 (NOT FOUND, F{±1}). (p, q) both odd.** The shared data is {0, 1, −1} with −1 of
order 2 in both copies, so T1.2's argument gives nothing. By B4's two-line lemma, the
degree-[1] part of Haran's commutativity is automatic for any pair of ring additions
on one monoid, so the obstruction (if any) is in degree ≥ 2, where no normal form is
available to me (B4). Partial obstructions, all PROVED but not decisive:
- No common finite quotient: if a prime p of L_{p,q} had R_1/p and R_2/p both
  finite AND equal as sets (one quotient of the monoid L_{[1]}), then p^a = |R_1/p| =
  |R_2/p| = q^b forces |R/p| = 1, i.e. 1 ∈ p, impossible. But R_1/p and R_2/p are
  quotients of L_{[1]} by DIFFERENT relations (a ∼_i b iff a −_i b ∈ p), so this does
  not close T1.3; it is only bb's cardinality sketch made exact, and it shows the
  sketch's hypothesis ("one multiplicative monoid") is the gap.
- bb's torsion sketch cannot be completed in general: Q^* ≅ F_3(x)^* ≅ Z/2 ⊕ Z^(ω),
  so fields of characteristics 0 and 3 share a multiplicative group; the obstruction
  must use Haran's structure, not group theory.
- No truncation was computed (no normal form; B4). Range: none.

**T1.4 (F base).** Over the absolute point F, −1 is not shared and T1.2 does not
apply; L^F_{p,q} = F(F_p) ⊗_F F(F_q) has totally commutative quotient
F(F_p ⊗_Z F_q) = 0 and nothing else is known. NOT FOUND.

**T1.5 (dimension).** NOT FOUND. Points over (p, p): the diagonal point of
F_p ⊗_Z F_p = F_p is there (B2 with B = Z); whether the fibre spec(F(F_p) ⊗_{F{±1}}
F(F_p)) has more is B4 for B = Z. Nothing on Krull dimension; Haran's own warning
that finite levels "look 2-dimensional" while the limit is 1-dimensional (S2 p. 20,
S5 p. 94; H0 §8) means no truncation could decide it anyway.

## 7. T1 verdict, and what changes in the plan

**T1 = PARTIAL.** PROVED: the fibre over (p, q) is spec(F(F_p) ⊗_{F{±1}} F(F_q)); it is
EMPTY whenever one of p, q is 2 (T1.2). NOT FOUND: (p, q) both odd, and the
dimension. KT item 2 ("points over (p, q) with p ≠ q") is therefore not met for any
pair containing 2 and undecided otherwise; T2 (off-diagonal Cartier divisors) was not
reached.

**What changes.**
1. The brief's object "A ⊗_{F_q} A" must be replaced by (β') in any further T3 work;
   (α) is C × C by Theorem A and carries nothing of Haran's.
2. KT item 3's "by the same construction" is unsatisfiable as stated (§5.3): the
   construction's non-additive content comes from a base without addition, which the
   FF side does not have. If the lead wants to keep the surface alive past this
   round, the KT must say which base is used on BOTH sides and accept that the FF
   side is then C ×_{F[F_q^*]} C, a non-geometric object whose spec is unknown beyond
   C × C.
3. T2 and T4 should not run: T2's definition needs a divisor theory on L (C1: none),
   and T4 needs classes (none). The remaining decidable question is B4 (= T1.3 for
   B = Z), and it needs Haran's normal form implemented as a confluent rewriting
   system, which is a research project, not a ≤ 30-minute job. I recommend recording
   the surface as NOT FOUND (B4/T1.3) with the dichotomy of §5.3 as the reason no
   further computation can rescue KT items 2 + 3 jointly, and closing the round at
   the gate default NO. [Superseded by bb's review: close at KT1 ("no new pairing"),
   PROVED as a stop condition by C1 + C4; see §5 item 3.]
4. Default verdict applies: nothing here is RH progress; the conservative labels
   above are the ones to use.

## 8. Files
- H1_memo.md (this file).
- notes_T3_base.md, notes_T1.md: working notes behind §§2–3 and §6.
- scripts/t3_classical_targets.py → out/t3_classical_targets.txt: the classical
  Castelnuovo–Severi numbers for P^1/F_5, F_7 and four elliptic curves (exact
  integer arithmetic; BLAS pinned to 1, runtime < 1 s).
- No other computation was run: every other claim is PROVED, CITED-READ or
  CONJECTURED as labelled.

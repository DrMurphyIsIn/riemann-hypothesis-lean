# HAR-1 / H0: Haran's arithmetic surface Z ⊗_F Z, read at source

2026-11-03. Track H0 (read-only). Labels: CITED-READ = read in the source at the
location given; FROM MEMORY = not read this session; INFERENCE = my own deduction
from cited text, not a claim of Haran's.

## 0. Sources and reachability

| # | Source | Status |
|---|--------|--------|
| S1 | arXiv 2402.04456v2, "Non Additive Geometry" (2024) | PARTIAL. The arXiv PDF is 28 pages: title, TOC (p. 3), Preface (p. 4), Introduction = Chapter 0 (pp. 5–23), Bibliography (pp. 157–161). **Chapters 1–18 are not in the posted file.** The TOC gives only chapter titles and page numbers (Ch. 17 "The Witt ring" ≈ p. 147, Ch. 18 "Modules over the sphere spectrum" ≈ p. 152). Everything below from S1 is from Chapter 0, read from the page images (the OCR text is garbled; formulas (0.37)–(0.56) were transcribed from the rendered pages 17–21). |
| S2 | arXiv 1709.05831, "Geometry over F_1" (2017) | REACHABLE, read §§0–11 via extracted text. |
| S3 | arXiv 2204.**03107**, "Homotopy and Arithmetic: from bi-operads to generalized schemes" (2022) | REACHABLE. NOTE: the brief (and S1's own bibliography entry [Har22]) give the number as 2204.08107; that id is an unrelated CS paper (Krishnaswamy–Ghaffari). The correct id is 2204.03107. |
| S4 | arXiv 0911.3522, "Non-additive prolegomena" (2009) | REACHABLE, read Intro, Ch. 1–2 (parts), 6.2, 6.4, 7.1–7.5, Appendix, Ch. 8. |
| S5 | Mem. AMS 246 (2017) no. 1166, "New foundations for geometry" | REACHABLE as arXiv 1508.04636 (same text, 220 pp.). Read §§0, 1.3, 1.4, A.2, 2.1–2.10, 3.1–3.4, 5.2, 6.1–6.2, 7.8, 10.1, 13.2–13.5. |
| S6 | Haran, Compositio 143 (2007) "Non-additive geometry" [H07] | NOT FETCHED (not on arXiv). S5 p. 8 states its F-rings are the totally-commutative ones, so Z ⊗ Z = Z there (Durov). |
| S7 | Haran [H89] "Index theory, potential theory, and the RH", Durham 1989 | UNREACHABLE (no electronic copy found). Cited by S4 §8.7 as the source of the Castelnuovo–Severi route. |
| S8 | "Algebra over generalized rings" arXiv 2006.15618 (S1 bib [Har20]) | WRONG ID in S1's bibliography (that id is a CV paper); S3's bibliography gives 2006.15613. Not read. |

Later work: two alphaXiv searches ("Haran non-additive geometry arithmetic surface
Z⊗Z RH"; "Haran generalized rings F-rings arithmetical plane") returned no paper
by another author that computes on Haran's Z ⊗_F Z or applies it to RH or to
intersection theory. Hits were the F_1 surveys (López Peña–Lorscheid 0909.0069;
Manin–Marcolli 1806.10801) and the Connes–Consani line (2606.06604, 2609.00299,
2602.15941), which build on the arithmetic site, not on Haran. I queried
2606.06604 directly: it does not cite Haran. Status: NOT FOUND (two searches).

## 1. Chronology of Haran's own claims about Z ⊗ Z (CITED-READ)

- S4 (2009), p. 4: "Durov succeeded in proving the negative result that the tensor
  product of Z with itself, both in his category of generalized rings, and in our
  category of F-rings [H07], reduces again to Z, and thus the 'arithmetical-plane'
  still reduces to its diagonal." S4 then introduces (self-adjoint, totally
  commutative) "generalized rings" and gives in §7.2 an explicit model Υ of
  G(N) ⊗_F G(N) with a diagonal ∇ : Υ^t → G(N) that "is surjective, but it is not
  injective" (p. 76).
- S5 (2015/2017), p. 8: "The F-Rings of [H07] are the subset of 'totally-
  commutative-F-Rings' of the present approach. We show the arithmetical surface
  (the categorical-sum of Z with itself in the category of commutative-F-Rings)
  does not reduce to its diagonal, while in categories of totally-commutative
  F-Rings [H07], or Durov's [Du], as in ordinary commutative rings it does reduce
  to its diagonal: Z ⊗ Z = Z." And p. 8: "in [H09] we assumed our generalized
  rings to be totally commutative, and self-adjoint, which are unnatural and
  limiting assumptions."
  The theorem actually proved is for N, not Z: Theorem 2.9.1 (§2.9, pp. 50–56),
  see §2 below.
- S2 (2017), p. 6: "As we shall see, total commutativity implies Z ⊗ Z = Z, and it
  is not needed for the development of geometry"; p. 8: "total-commutativity imply
  again Z ⊗ Z = Z"; Remark (7.17), pp. 15–16, gives Durov's proof.
- S3 (2022), p. 2: "The Arithmetical Surface spec(Z) ∏ spec(Z) = spec(Z ⊔ Z) with
  Z ⊔ Z the sum in the category of distributive Bi-operads (and its
  compactification as a pro-object of generalized schemes, as in [34]) is our
  Jungentraum of [32]" ([32] = H89). Remark 24.9, p. 52: "For (the initial object)
  Z ∈ CRing ⊆ CRig, the 'arithmetical surface' spec(P_Z ⊔ P_Z) ≡ spec(P_Z) ∏
  spec(P_Z) does not reduce to its diagonal, as it does in classical algebraic
  geometry where spec(Z) ∏ spec(Z) = spec(Z ⊗ Z) = spec(Z) = {(0); (2), (3), (5),
  (7) ...}." No proof is given in S3.
- S1 (2024), p. 12, (0.20)–(0.21): "There will be two notions of commutativity for
  props giving rise to the full embeddings beginning with the category of
  commutative rings CRing, (0.20) CRing ⊂ C_T Prop ⊂ C Prop ⊂ Prop. These
  categories are all complete and co-complete. In particular we have the
  Arithmetical Surface, the categorical sum of Z with itself in the category
  C Prop (0.21) Z ⊗_F Z ≠ Z [displayed with a slashed arrow]. Unfortunately, the
  same sum in the category C_T Prop, the total commutative quotient of Z ⊗_F Z,
  reduces to Z. This is why we prefer to work with the weaker notion of
  commutativity." No proof in the posted part of S1.

Summary: the only PROOF at source that the commutative sum is bigger than the
diagonal is S5 Theorem 2.9.1(2), for F(N) ⊗_F F(N) in commutative F-rings (no
involution). For Z the statement is asserted (S1, S3, S5 p. 8) with "it follows"
reasoning not written out; S4 §7.2 gives explicit non-injectivity of the diagonal
for the self-adjoint quotient of G(N) ⊗_F G(N).

## 2. (a) Definitions: props / F-rings, commutative vs totally commutative, the sum

### 2.1 Prop (S1) and F-ring (S5, S2)

S1 Preface p. 4 (CITED-READ): "We replace Rings, with addition and multiplication,
by Props (= strict symmetric monoidal category generated by one object), or by
Bioperad (= two closed symmetric operads acting on each other): to a ring we
associate the prop of all matrices over it, with matrix multiplication and block
direct sums as the basic operations, or the bioperad consisting of all raw and
column vectors over it."

S1 p. 9: "Our basic idea is to replace the ring A by the collection of all
matrices over A = {A_{n,m}}, n, m ≥ 0 with the operations of Matrix
Multiplication and of Block Direct Sum of Matrices. The algebraic structure of
this collection of all matrices is that of a 'Prop': a strict symmetric monoidal
category generated by one object."

S1 p. 11–12, (0.19): "Notice that the prop associated to any ring A will contain
the sub prop F with F_{n,m} = [all the n by m matrices with entries 0 or 1 such
that in any row and in any column there will be at most one nonzero entry]. This
common sub prop of all rings is the 'Field with One element' [Sou08]. It will be
the initial object of our props, and the 'absolute-point' spec(F) will be the
last object of our geometry."

S5 §1.2 (p. 10 of Intro; Def. in §1.2): "An F-Ring A is a category, together with
a faithful functor ε : F → A, which is the identity on objects, and a symmetric
monoidal structure ⊕ : A × A → A such that ε is strict monoidal; thus A has
objects the finite sets, for X, Y ∈ A, X ⊕ Y is the disjoint union ... We also
demand that [0] is the initial and final object of A. We write the arrows in A
from X to Y in 'matrix' form A(X, Y) := A_{Y,X}." F itself: S2 (1.1) "the
category with objects the finite sets, and with maps the partial-bijections".

### 2.2 Commutativity (CITED-READ, S5 Definition 1.3.1, p. 25)

"Let A ∈ F-Ring. We say A is:
Totally-commutative: ∀a ∈ A_{Y,X}, ∀b ∈ A_{J,I}, (⊕_J a) ∘ (⊕_X b) = (⊕_Y b) ∘ (⊕_I a) ∈ A_{Y⊗J, X⊗I}. (1.3.1)
Left-commutative: ∀a ∈ A_{[1],X}, b ∈ A_{[1],I}, a ∘ (⊕_X b) = b ∘ (⊕_I a) ∈ A_{[1],X⊗I}. (1.3.2)
Right-commutative: ∀a ∈ A_{Y,[1]}, b ∈ A_{J,[1]}, (⊕_J a) ∘ b = (⊕_Y b) ∘ a ∈ A_{Y⊗J,[1]}. (1.3.3)
1-commutative: If A is both Left- and Right-commutative.
×-commutative: ∀a ∈ A_{Y,[1]}, ∀b ∈ A_{[1],I}, a ∘ b = (⊕_Y b) ∘ (⊕_I a) ∈ A_{Y,I}. (1.3.4)
Central: ∀a ∈ A_{Y,X}, b ∈ A_{1,1}: a ∘ (⊕_X b) = (⊕_Y b) ∘ a =: b · a ∈ A_{Y,X}. (1.3.5)
Commutative: ∀a ∈ A_{Y,X}, b ∈ A_{1,J}, d ∈ A_{J,1}:
  a ∘ (⊕_X b ∘ d) = (⊕_Y b ∘ d) ∘ a = (⊕_Y b) ∘ (⊕_J a) ∘ (⊕_X d) ∈ A_{Y,X}. (1.3.6)"
"Noting that, A commutative ⟹ A central, we have embeddings of categories" (1.3.7):
CFR, FR_tot-com, FR_1-com, FR_×-com, FR_cent'l ⊂ FR.

S2 Definition (2.2), p. 5, is the same "commutative" condition for F-rings with
involution (CFR^t); Definition (2.4): "total-commutative if for all X, Y, Z, W ∈ F,
a ∈ A_{Y,X}, b ∈ A_{W,Z}, we have in A_{Y×W, X×Z}: (⊕_W a) ∘ (⊕_X b) = (⊕_Y b) ∘
(⊕_Z a). This common value can be denoted by a ⊗ b ... and we get another
symmetric monoidal structure ⊗ ... so A is a CRig-category, cf. [H07]."

S1 p. 13–14 states the same two notions for bios: (0.24) "CBio are the bios
P = (P^−, P^+) where all operations p ∈ P^−(n), and all co-operations q ∈ P^+(m),
commute in the sense of bi-algebras, q ∘ p = (p, ..., p) ∘ σ_{m,n} ∘ (q, ..., q)";
(0.28) "The totally commutative bios C_T Bio are the commutative bios P = (P^−, P^+)
where the operads P^− and P^+ satisfy further the original Boardman–Vogt
commutativity: for p ∈ P^−(m), p' ∈ P^−(n): p ∘ (p', ..., p') = p' ∘ (p, ..., p) ∘
σ_{n,m}; for q ∈ P^+(m), q' ∈ P^+(n): (q', ..., q') ∘ q = σ_{m,n} ∘ (q, ..., q) ∘ q'."
S3 Def. 26.3, p. 56, same ("n-commutative", "totally-commutative"); S3 p. 56:
"note that CRig ⊆ C_tot Bio, and so also F, Z_R, Z_C ∈ C_tot Bio."

Key structural facts (CITED-READ): S5 (2.1.3) p. 35 "if A ∈ CRig is commutative,
then F(A) is totally-commutative"; S5 (2.1.5) p. 35 the embedding F( ) of rings is
fully faithful (a map of F-rings F(A) → F(B) is determined by A → B, which is
automatically additive because a_1 + a_2 = (a_1, a_2) ∘ (1;1)^t). S2 (3.16)–(3.17)
same for CGR. S5 p. 26 (1.4.6): "A commutative + tame ⟹ A ×-commutative."

### 2.3 Generators and relations for N and Z (CITED-READ)

S2 §7, p. 14: "Once we have the basic vector δ = (1,1) ∈ N_{[2]} = G(N)_{[2]} =
F(N)_{[1],[2]} we have addition: a_1 + a_2 = (δ ◁ (a_i)) ▷ δ = δ ∘ (a_1 ⊕ a_2) ∘ δ^t.
It follows that δ generates G(N) and F(N). One can prove the relations are
precisely: (7.1) δ-unit: δ|_i = 1; (7.2) δ-commutativity: δ ∘ (0 1; 1 0) = δ;
(7.3) δ-associativity: δ ◁ (δ; 1) = δ ◁ (1; δ) or δ ∘ (δ ⊕ 1) = δ ∘ (1 ⊕ δ).
Moreover, G(Z) and F(Z), are generated by δ and by (−1) ∈ G(Z)_{[1]} =
F(Z)_{[1],[1]}, with the above δ-relations, and (7.4) (−1) ∘ (−1) = 1; (7.5)
δ-cancellation: (δ ◁ (1; −1)) ▷ δ = 0 = δ ∘ (1 ⊕ (−1)) ∘ δ^t. Note that beside the
above relations, we are assuming the relation of commutativity, and in
particular: (7.6) δ^t ∘ δ = (1;1) ∘ (1,1) = (1 1; 1 1) = (1 1 0 0; 0 0 1 1) ∘
(1 0; 0 1; 1 0; 0 1) = (δ ⊕ δ) ∘ (δ ⊕ δ)^t."

S5 §2.10, pp. 56–60, Theorems 2.10.2–2.10.3 (CITED-READ): Φ : F[δ_{1,2}, δ^t_{1,2}]
↠ F(N), δ ↦ (1,1); KER(Φ) is generated by (i) (1) ≡ 1, (0) ≡ 0; (ii) Zero: δ ∘
(1;0) ≡ (1), (1,0) ∘ δ^t ≡ (1); (iii) Ass: δ ∘ (δ ⊕ (1)) ≡ δ ∘ ((1) ⊕ δ) and
transpose; (iv) Comm: δ ∘ (0 1; 1 0) ≡ δ and transpose; (v) Total-commutativity:
δ^t ∘ δ ≡ (δ ⊕ δ) ∘ (δ^t ⊕ δ^t). "The indexing of the input of δ, and the output of
δ^t, is important; the right hand side of (v) is Not equal to (δ ∘ δ^t) ⊕ (δ ∘
δ^t), whose Φ-image is (2 0; 0 2)." For F(Z): F{±1}[δ, δ^t] ↠ F(Z) with (i)–(v),
(−1, δ), (δ^t, −1), ((−1)·(−1)), and cancellation δ ∘ ((1) ⊕ (−1)) ∘ δ^t ≡ 0.

NOTE (INFERENCE): relation (v) in the presentation of F(N) is itself an instance
of total commutativity of δ with δ^t. So "Z as a commutative F-ring" is the
quotient of the free object by relations that include (v); the sum Z ⊗_F Z in CFR
imposes (v) separately for δ_1, δ_1^t and for δ_2, δ_2^t but NOT the cross
relations between δ_1 and δ_2 — that is exactly where it exceeds the diagonal.

### 2.4 The categorical sum and its explicit presentation

S5 Theorem 1.1, p. 24: "The categories FR and FR^t are bi-complete ... The pushout
B_0 ⊔_A B_1 is denoted (as usual) by B_0 ⊗_A B_1, it is constructed in the
appendix A.1." S2 (4.1): "The categories CGR and CFR^t are complete and
co-complete ... CGR and CFR^t have push out diagrams ... and in the case of CGR
some 'miracles' happen that make A ⊗_C B easier to describe." (The "miracles" are
not spelled out in S2's text.) S4 §7.1, p. 71, (7.1.1)–(7.1.2): B_0 ⊗_A B_1 is
the free commutative generalized ring on generators b̄, b ∈ B_0 ⊔ B_1, modulo the
equivalence ideal generated by b̄ ∘ b̄' ≡ (b ∘ b')‾, (b̄, b̄') ≡ (b, b')‾ within each
B_j, 1̄_j ≡ 1, φ_0(a)‾ ≡ φ_1(a)‾ for a ∈ A.

**Explicit model, degree (Y,X) elements, S2 §10, pp. 21–24 (CITED-READ):**
"(10.6) Z^{⊗n} = Z ⊗_{F{±1}} ... ⊗_{F{±1}} Z is generated by the vectors δ_1, ...,
δ_n ∈ (Z^{⊗n})_{[2]}, and (−1). Thus every element of (Z^{⊗n})_{Y,X} can be
represented as a graph made of the basic graphs (10.7) [pictures of δ_i, δ_i^t,
(−1)] and 'going from X to Y'. Moreover, using the δ-associativity relation (7.3),
we can represent any m-fold product of a generator δ_i as the graph (10.8) [a
corolla]. Finally, we can use commutativity, to move all generators δ_i to the
left, and all δ_j^t to the right. It follows that any element a ∈ (Z^{⊗n})_{Y,X}
has a representation as a = (F_y, G_x, σ, ε), where F_y, y ∈ Y, G_x, x ∈ X, are
finite-rooted-trees, together with a labeling of the non-leaves vertices (10.9)
⊔_y (F_y \ ∂F_y) ⊔ ⊔_x (G_x \ ∂G_x) → {1, 2, ..., n}, and a bijection of this
leaves (10.10) σ : ⊔_y ∂F_y → ⊔_x ∂G_x, and finally the signs (10.11) ε : ⊔_y ∂F_y
→ {±1}." Degree [1],[1]: "(Z^{⊗n})_{[1],[1]}, its element are represented as
(F, G, σ, ε), F, G rooted trees with labels (F\∂F) ⊔ (G\∂G) → {1, ..., n},
bijection σ : ∂F → ∂G, and signs ε : ∂F → {±1}." Relations, p. 23: (10.13)
δ-unit, (10.14) δ-commutativity "isomorphic data are equivalent", (10.15)
δ-associativity, (10.16) cancellation, (10.17) commutativity (all given
pictorially; (10.18) describes the cut data X̃, Ỹ of the commutativity move).
Operations, p. 24: "(10.19) (F, G, σ, ε) ◁ (F', G', σ', ε') = (F ◁_{∂F} F', G' ◁_{∂G'}
G, σ ∏ σ', ε · ε') where F ◁_{∂F} F' is the tree obtained by attaching a copy of F'
at every leaf ∈ ∂F of F. The involution is given by (10.20) (F, G, σ, ε)^t = (G, F,
σ^{−1}, ε ∘ σ^{−1})."

**The n additions (S2 p. 24, CITED-READ, important for T1/T2):** "For each i = 1,
2, ..., n, we can define an operation of addition on (Z^{⊗n})_{[1],[1]}: (10.21)
(F_1, G_1, σ_1, ε_1) +^{(i)} (F_2, G_2, σ_2, ε_2) := (δ_i ◁ (F_1, F_2), δ_i ◁ (G_1,
G_2), σ_1 ⊔ σ_2, ε_1 ⊔ ε_2). With this operation of addition we obtain an ordinary
commutative ring (Z^{⊗n})^{{i}}_{[1]}, with an involution. The symmetric group S_n
acts naturally on (Z^{⊗n})_{[1]}, preserving multiplication and involution, and
g ∈ S_n takes i-th addition into g(i)-th addition: (10.22) g(a_1 +^{(i)} a_2) =
g(a_1) +^{(g(i))} g(a_2) so g : (Z^{⊗n})^{{i}}_{[1]} → (Z^{⊗n})^{{g(i)}}_{[1]} is a
ring homomorphism. Note that a prime p ∈ spec(Z^{⊗n}) is a subset of
(Z^{⊗n})_{[1]}, which is a prime of all the rings (Z^{⊗n})^{{i}}_{[1]}, i = 1, ...,
n, and p is closed with respect to the additions +^{(i)} (as well as closed w.r.t.
'richer-averages')." Also (10.3)–(10.5), p. 21: for any A under Z, A_{[1]} becomes
an ordinary commutative ring with involution ("note that our axiom of
commutativity imply the distributive law!") and "The unit of adjunction G(A_{[1]})
→ A ... give for any A under Z an injection of spec(A) into the spectrum of an
ordinary ring: (10.5) spec(A) ↪ spec(A_{[1]})."

**Low-arity pieces of N ⊗_F N (S4 §7.2 and Appendix, CITED-READ):** Υ_X = {F =
([F_1]; [F̃_x], x ∈ X; σ_F)}/≅ with F_1, F̃_x oriented rooted trees modulo
1-reduction, O-reduction and transposition (commutativity), σ_F : ∂F_1 ≅ ⊔_x ∂F̃_x
(7.2.4)–(7.2.8); generators δ^ε_X, ε ∈ {0,1} (the two copies of (1,...,1)) with
the only relations (7.2.11), (7.2.12), and commutativity; "(7.2.13) It follows
that Υ is the sum of G(N) with itself in the category of commutative generalized
rings". The diagonal (7.2.15)–(7.2.16): ∇_X([F_1]; [F̃_x]; σ) = (σ : ∂F_1 → X)/≅,
"realizing G(N)_X as isomorphism classes of sets over X. The homomorphism ∇ is
surjective, but it is not injective." Appendix p. 82–83 enumerates ∇^{-1}_{[1]}(N)
in (G(N) ⊗_F G(N))^t_{[1]}: for N = 1 one element; for N = 2 four elements (pairs
of 2-leaf corollas with orientations (0,0), (1,1), and (0,1) ∼ (1,0)); for N = 3
the pairs of 3-leaf trees (corolla or caterpillar) with orientations and leaf
numberings, several identified by the self-adjunction relation (7.2.14) ("the
self-adjunction relation (7.2.14) is not compatible with the transposition
relation (7.2.8). We do not have canonical representatives for the elements of
Υ^t_X", p. 76). S5 §13.2, pp. 200–203, repeats this model (Υ, ∇_X(...) = (#∂F̃_x)_x
(13.2.11), "surjective, but it is not injective") and (13.2.16)–(13.2.18):
Υ ⊗_F F{±1} ↠ G(Z) ⊗_{F{±1}} G(Z) with kernel the equivalence ideal generated by the
two cancellation elements x_ε = (F_ε; F_ε; σ = id; μ = id), F_ε = {0} ⊔ {±1}.

### 2.5 The proof that the commutative sum is not the diagonal (S5 Thm 2.9.1, CITED-READ)

S5 §2.9, p. 50: L = F(N) ⊗_F F(N); quotients L_{cent'l}, L_{com}, L_{1-com},
L_{tot.com} (diagram (2.9.1)); "the diagonal homomorphism diag : L ↠ F(N), factors
through a surjection d : L_{tot-com} ↠ F(N), since F(N) is totally commutative."

"Theorem 2.9.1 (1) The composition d ∘ f : L_{1-com} ↠ F(N) is an isomorphism (and
hence both d and f are isomorphisms). (2) The composition d ∘ g : L_{com} → F(N)
is not an isomorphism."

Proof of (1), pp. 50–51: with σ = (1,1), σ' the second copy, 1-commutativity gives
σ ∘ (σ' ⊕ σ') = σ' ∘ (σ ⊕ σ); composing with ((0;1) ⊕ (1;0)) and using the zero
relation gives "σ ∘ (id_1 ⊕ id_1) = σ' ∘ (id_1 ⊕ id_1) ⟹ σ = σ'" (2.9.2). (This
is Durov's argument; S2 Remark (7.17) gives the same for Z in CGR/CFR^t using the
δ-unit relation.)

Proof of (2), pp. 51–56: elements of L_{Y,X} are graphs with no loops G = (G_1 ⇉
G_0) with an edge labelling μ : G_1 → {l, r}; after zero-reduction, 1-reduction
and l/r-reduction "(2.9.9) L = F(N) ⊗_F F(N) ≡ {(G, μ), F-reduced and
l/r-reduced}". Then "(2.9.10) L_com ≡ {(G, μ), F-reduced}/≈, where ≈ is the
equivalence relation generated by l/r-reduction, l/r-inflation, and six
commutative relations, passing from any vertice of the 'commutativity triangle' to
any other vertice". Claim p. 54: ≈ is an equivalence ideal, because "(unlike total
commutativity and 1-commutativity), the commutativity relation is F-linear:
G ≈ G' ⟹ [Y_0]G[X_0] ≈ [Y_0]G'[X_0] (2.9.12)". Conclusion p. 55–56: "d ∘ g : L_com
↠ F(N) is an isomorphism ⟺ σ = ((1,1), l) ≈ σ' = ((1,1), r) ⟺ ∃ path (G_0, μ_0),
..., (G_k, μ_k) with {G_{j−1}, G_j} of the form (1), (2), or (3) ... where for any
0 ≤ j ≤ k, Out G_j ≡ {1}, In G_j ≡ {1, 2}, and ∃! path from i to 1, i = 1, 2 (its
image under the diagonal homomorphism is (1,1)), and G_j has no circuits and is
zero-reduced. This implies that G_j must be of the following form: (2.9.15) [a
graph with three chain parameters i', j', k' ≥ 0]. Therefore such a path from σ to
σ' is not possible."

ASSESSMENT (INFERENCE): the proof is a normal-form/invariant argument on graphs; it
shows the two copies of (1,1) stay distinct in L_com. It does not compute L_com
or its spectrum; it does not address Z (the cancellation relation) — Haran
asserts the Z case "follows" without writing it.

## 3. (b) spec(Z ⊗_F Z) as a topological space

What Haran defines (CITED-READ):
- Spectrum of a commutative F-ring/CGR: primes are subsets p ⊂ A_{[1]} (= A_{1,1})
  that are ideals in the sense "for a_1..a_n ∈ a, b ∈ A_{1,n}, b' ∈ A_{n,1}: b ∘
  (a_1 ⊕ ... ⊕ a_n) ∘ b' ∈ a" (S5 (3.1.1)) with multiplicative complement (S5 Def.
  3.1.1; S2 (8.2)–(8.4); S3 Def. 22.1). Spec A is compact, sober, Zariski (S5
  Cor. 3.2.1, Prop. 3.2.2; S3 §22). Example 3.2.1: "Spec A = Spec F(A)" for a
  commutative ring A. S1 p. 12: "To a commutative prop A we will associate
  functorially a compact topological space spec(A). This space depends on much
  less information than what A gives. To construct spec(A) we only need the
  information given by the collection of 'raw and column vectors in A'".
- The compactified spec Z (S1 (0.37)–(0.41), pp. 17–18, transcribed from the page
  image): "X_{p_1...p_ℓ} := spec(Z) ⊔_{spec(Z[1/(p_1...p_ℓ)])} spec(Z[1/(p_1...p_ℓ)] ∩
  Z_R). The generalized scheme X_{p_1,...,p_ℓ} has closed points {(p_1), ..., (p_ℓ),
  η_R} with η_R = Z[1/(p_1...p_ℓ)] ∩ (−1, 1), the 'Real prime', coming from the
  unique maximal ideal (−1, 1) of Z_R. ... (0.39) lim spec(Z)‾ = lim_{{ℓ_1...ℓ_ℓ}∈J}
  X_{ℓ_1,...,ℓ_ℓ} is one dimensional and has the generic point (0), and the closed
  points η_R and (p), where p is an arbitrary prime. ... (0.41) O(spec(Z)‾)_{n,m}
  = Z_{n,m} ∩ (Z_R)_{n,m} = F[±1]_{n,m}". S5 p. 92: A_N "is a local F-Ring (of
  Krull dimension 2)"; its point η "is very closed in the sense that the only open
  set containing it is the whole space"; p. 94: "hence Spec Z‾ is of 'Krull'
  dimension 1". S2 p. 20: "Note that X_N looks like it has Krull dimension 2, but
  the inverse limit X = lim X_N in loc-CGR-Sp (or in loc-CFR^t-Sp) has Krull
  dimension 1, and the real-prime is a closed point just like the finite primes".
- The arithmetic surface (S2 (10.1)–(10.2), p. 21; S4 §7.5, p. 78; S5 §13.5, pp.
  203–204): "spec Z‾ ∏_{spec F{±1}} spec Z‾ = {X_N ∏_{spec F{±1}} X_M}_{(N,M)∈I×I}
  and higher dimensional planes obtained by taking n-fold products. Note that the
  pro-objects in (10.1) contain the ordinary affine open and dense sub-scheme
  (10.2) spec(Z ⊗_{F{±1}} Z)" (S2); "A basis for neighborhoods of (p, η) is given
  by G(Z[1/N]) ⊗_{F[1]} (G(Z[1/M]) ∩ O_η) where p does not divide N, and M is
  arbitrary" (S4 p. 78; S5 (13.5.3) same).

What Haran does NOT give (checked in S1 Intro, S2 §§8–10, S3 §§22–24, S4 §§4, 7,
S5 §§3, 13):
- No description of the points of spec(Z ⊗_F Z): nothing on points over a pair of
  distinct primes (p, q), nothing on the fibre over (p, p), nothing on (η, η).
  The only named point is the symbol "(p, η)" in the neighbourhood-basis sentence
  above, which is notation for the glued affine piece, not a computed point.
- No dimension statement for spec(Z ⊗_F Z) or for the compactified surface. The
  only dimension statements are for spec Z‾ (above).
- No computation of the ring (Z ⊗ Z)^{{i}}_{[1]} of (10.21), which by (10.5) would
  control the points.

## 4. (c) Divisors, line bundles, Pic, cycles, intersection numbers, Δ²

Divisors and Pic exist for the curve spec Z‾ (CITED-READ):
- S4 Ch. 8, pp. 84–88: K_N = sheaf of meromorphic functions of level N (8.1.1);
  Div(X)_N = Γ(X_N, K_N^*/O^*_{X_N}) Cartier divisors (8.2); O_{X_N}(D) invertible
  (8.3); effective (8.4); Div(X) = B(X)/≈ of monotone bounded sequences {D_N}
  (8.5); Example 8.6: "(8.6.8) Div(X) = (⊕_p Z[p]) ⊕ log(R_+)·[η]", div(f) = Σ_p
  ν_p(f)[p] + ν_η(f)[η], ν_η(f) = −log|f|_η, and the exact sequence "{1} → Q^* →
  Div(X) → R_+ → *", D ↦ e^{ν_η(D)}·∏_p p^{ν_p(D)} (p. 88). S4 p. 6: "we are
  completely ignorant about the distribution of the primes (or prime powers)
  within the continuum R_+. We feel we need to recreate the continuum R_+ in an
  arithmetical way (as Pic(spec Z‾)), cf. (8.6)."
- S2 §11, pp. 25–26, and S5 Ch. 6: rank-d bundles D_d(X_N) = Γ(X_N, GL_d(K_N)/
  GL_d(O_{X_N})), bounded monotone sequences in the limit; "(11.17) Bun_d(spec O_K‾)
  ≅ GL_d(A_K)/∏_v GL_d(Ô_{K,v}), GL_d(Ô_{K,v}) = O(d) v real, U(d) v complex";
  "(11.19) Pic(spec O_K‾) = K^*\A^*_K/∏_v Ô^*_{K,v} --deg--> Pic(spec Z‾) = R_+. The
  kernel Pic^0(spec O_K‾) = ker deg, is a compact group, an extension of the ideal
  class group by the Dirichlet units torus (11.20)."

On the surface (CITED-READ, S4 §8.7 "Conjectures", pp. 88–89 — the ONLY place):
"Let X = {X_{N,M}} = spec Z‾ ∏_{F[1]} spec Z‾, and let D = Div(X). There should
exist an intersection pairing (8.7.1) ( , ) : D × D → R = log(R_+) with the usual
properties: (8.7.2) Bilinear; (8.7.3) Symmetric; (8.7.4) Linear-equivalence
invariant: (D + div(f), C) = (D, C) for f ∈ K^*_{N,M}(X_{N,M}). Moreover, there
should exist a collection of functions 𝔣 ⊆ W(R_+), (8.7.5) W(R_+) = {f : R_+ → R;
f(x) and f'(x) are continuous except for finitely many points x_1, ..., x_N, where
f(x_i ± 0) and f'(x_i ± 0) exist, and f(x) compactly supported (or |f(x)| and
|f'(x)| are ≤ c·max(x, x^{−1})^{−(1/2+ε)}, ε > 0)} and a mapping (8.7.6) Fr : 𝔣 →
Div(X) such that for f_1, f_2 ∈ 𝔣, the intersection pairing is given by (8.7.7)
(Fr(f_1), Fr(f_2)) = f̂_1(0)f̂_2(1) + f̂_1(1)f̂_2(0) − Σ_{ζ(ρ)=0} f̂_1(ρ)f̂_2(1 − ρ)
with f̂(ρ) = ∫_0^∞ f(x)x^ρ dx/x, the Mellin transform, and the sum is over the
non-trivial zeros of Riemann's zeta ζ(ρ). Contemplating the geometric analog, one
might further conjecture that the mapping Fr is Z-linear, and satisfy (8.7.8)
Fr(f_1 * f_2) = Fr(f_1) ∘ Fr(f_2) with ordinary convolution of functions f_1 *
f_2(y) = ∫_0^∞ dx/x f_1(x)f_2(y/x) and (non-commutative) composition of divisors
D_1 ∘ D_2 = pr_{1,3}((D_1 × spec Z‾) ∩ (spec Z‾ × D_2)) and that moreover (8.7.9)
Fr(f^♭) = Fr(f)^♭ with (8.7.10) f^♭(x) = x^{−1}·f(x^{−1}), and D^♭ = J^#(D) where
J : X → X is interchanging factors. Thus there could be a family of functions f_i
∈ W(R_+), and divisors D_i ∈ Div(X), i ∈ I, such that 𝔣 is the Z-span (8.7.11)
... and (8.7.12) Fr(Σ m_{i,j} f_{i_1} * ... * f^♭_{j_l}) = Σ m_{i,j} D_{i_1} ∘ ... ∘
D^♭_{j_l}. If 𝔣 is rich enough to localize the zeros of Riemann's zeta (i.e. is
such that if there is a zero ρ_0 of zeta, ζ(ρ_0) = 0, with ρ_0 ≠ 1 − ρ̄_0, then
there is f ∈ 𝔣, with Σ_{ζ(ρ)=0} f̂(ρ)·f̂(1 − ρ̄) negative), then the Riemann
Hypothesis would follow from the Castelnuovo–Severi inequality, itself a
consequence of the Riemann–Roch theorem for X, cf. [H89]."

Absent at source (checked S1–S5): any divisor, cycle class, Picard group, or
intersection number actually constructed on the surface; any self-intersection
of the diagonal Δ·Δ; any "2 − 2g"; any Riemann–Roch or Hodge-index theorem on X.
The word "Frobenius divisor" occurs only in S4 p. 6 ("conjecture the existence of
intersection numbers for divisors and of 'Frobenius divisors' on spec Z‾ ∏_{F[1]}
spec Z‾") and §8.7. The only intersection-type formula written is (8.7.7), which
is Weil's explicit-formula quadratic form POSTULATED as the value of the pairing,
not derived.

## 5. (d) Frobenius operators, zeta operators, Ramanujan evaluations, Hilbert space

All CITED-READ from S1 Chapter 0, pp. 18–21, transcribed from the page images
(Chapter 17 itself is not in the posted file).

p. 18: "The groups GL_n(A) act via conjugation on A_{n,n}, and we have the
associate orbit space [A_{n,n}] := A_{n,n}/GL_n(A). On the direct limit as n → ∞
we get a commutative monoid (0.44) [A] = lim_{n→∞} [A_{n,n}], [a_1] + [a_2] :=
[a_1 ⊕ a_2]"
p. 19: "with an action of the multiplicative monoid of non-zero natural numbers by
'Frobenius' operators (0.45) F_m[a] := [a ∘ a ∘ ··· ∘ a (m times)], F_{m_1} ∘ F_{m_2}
= F_{m_1·m_2}. Applying Grothendieck's K-functor localizing addition, we get an
Abelian group (0.46) 𝒲(A) := K[A]. When A is totally commutative, A ∈ C_T Prop,
𝒲(A) has multiplication via tensor product making it a commutative ring, and has
λ-operations making it a special λ-ring. When we take A = O_{spec Z‾}(spec Z‾) =
F[±1], the λ-ring 𝒲 = 𝒲(spec Z‾) has an additive basis the cyclotomic polynomials
φ_n, with φ_1 the unit of 𝒲, and we have ring homomorphisms (0.47) t_m = tr ∘ F_m :
𝒲 = ⊕_{n≥1} Z·φ_n ↠ Z with (0.48) t_m(φ_n) = tr(F_m φ_n) = Σ_{ξ∈μ_n^*} ξ^m = C_n^m =
μ(n/(n,m)) · φ(n)/φ(n/(n,m)) the Ramanujan Sums. The λ-ring 𝒲 is 'adic' and the
operators F_m, m ∈ N^+, extends to endomorphisms F_m for (0.49) m ∈ Ẑ/Ẑ^* = ∏_p
p^{N∪{∞}} ≡ CRing(𝒲, Z), the super-natural-numbers, interpolating between the rank
1 projection"
p. 20: "F_0(φ_n) ≡ φ(n)·φ_1, and F_1 = Id_𝒲: (0.50) tr(φ_n) = t_1(φ_n) = μ(n) the
Möbius function, tr(F_0 φ_n) = t_0(φ_n) = φ(n) the Euler function. We can
complexify, 𝒲_C = C ⊗ 𝒲 = ⊕_n C·φ_n, and complete 𝒲_C with respect to the
Hermitian form (0.51) <f, g> := coefficient of φ_1 in the product f·ḡ obtaining a
Hilbert space ℋ = 𝒲_C^ = ⊕^_n Cφ_n with orthogonal basis φ_n, ‖φ_n‖² = φ(n). The
'Fourier-transform' gives an isomorphism (0.52) ℋ ≅ L_2(Ẑ, dm)^{Ẑ^*}, dm-additive
Haar probability measure, f ↦ f̂(m) := tr(F_m f) = t_1(F_m f) = t_m(f). Considering
the 'zeta operators' (0.53) ζ(F, s) = Σ_{n≥1} F_n/n^s = ∏_p 1/(1 − p^{−s}F_p),
ζ(F^*, t) = Σ_{m≥1} F_m^*/m^t = ζ(F, t̄)^* well defined on the dense subset 𝒲_C,
and analytic for ℜ(s), ℜ(t) > 1, we have"
p. 21: "Ramanujan's evaluations (0.54) t_1(ζ(F, s)φ_1) = ζ(s) the Riemann's zeta
function (0.55) t_1(ζ(F^*, t)φ_1) = 1/ζ(t) (0.56) t_1(ζ(F, s)ζ(F^*, t)φ_1) =
Σ_{n,m≥1} C_n^m/(n^t m^s) = ζ(s)/ζ(t) · ζ(s + t − 1)."

Chapter summary, p. 22: "In chapter 17 we give the Witt ring story, and the basic
example of the special λ-ring 𝒲 = 𝒲(spec Z‾)."

NOTE (INFERENCE): these F_m live on the Witt ring of the CURVE's global sections
F[±1], i.e. on 𝒲(spec Z‾); S1 does not connect them to Z ⊗_F Z, to divisors, or to
graphs on the surface. The two-variable evaluation (0.56) is Ramanujan's classical
identity Σ c_n(m) n^{−t} m^{−s} = ζ(s)ζ(s+t−1)/ζ(t) (FROM MEMORY: Ramanujan 1918,
cited as [Ram18]).

## 6. (e) Statements about RH, Weil's proof, Frobenius graphs, Hodge index, open problems

CITED-READ, exhaustive over the reachable text:
1. S4 p. 6 (Intro): "In (8.7) we enter the twilight-zone and conjecture the
   existence of intersection numbers for divisors and of 'Frobenius divisors' on
   spec Z‾ ∏_{F[1]} spec Z‾. This is our liebster Jugendtraum of [H89] — to give a
   Scheme for the proof of the Riemann Hypothesis. The reader should be warned
   that while admittedly, we have used the Riemann Hypothesis as a compass in the
   development of this language, there are many open problems in arithmetics
   which are more 'elementary' than the Riemann Hypothesis (e.g. an analog of
   Hurwitz genus formula for the map f : spec Z‾ → P^1 associated with f ∈ Q^*, cf.
   (6.4.13), will give the ABC conjecture), and there are still many more
   elementary problems in our theory. We need to redo 'non-additive commutative
   algebra', and as a first step, we need to understand the combinatorics of the
   'non-additive polynomials', which are given by finite rooted trees with certain
   labelings and boundary identifications taken up to commutativity and
   self-adjunction."
2. S4 §8.7 (quoted in full in §4 above): intersection pairing, Fr, (8.7.7),
   Castelnuovo–Severi, [H89].
3. S5 p. 15, after §13.5: "To quote [CC14]: 'This note provides the algebraic
   geometric space underlying the non-commutative approach to RH. It gives a
   geometric framework reasonably suitable to transpose the conceptual
   understanding of the Weil proof in finite characteristic. This translation
   would require in particular an adequate version of the Riemann–Roch theorem in
   characteristic 1'. see [H09] for more hints." (That is the only RH mention in
   S5; [H09] = S4.)
4. S3 p. 2: "The Arithmetical Surface spec(Z) ∏ spec(Z) = spec(Z ⊔ Z) ... is our
   Jungentraum of [32]." ([32] = H89.) No other RH content in S3.
5. S2 (9.8), p. 20: "any f ∈ K defines a geometric map from spec O_K‾ to P^1/F ...
   via z ↦ f, (and a 'Hurwitz-genus-formula' for this map should give the ABC
   conjecture [24])." No RH mention in S2.
6. S1 Chapter 0: no occurrence of "Riemann hypothesis", "Weil's proof", "Hodge",
   "Castelnuovo", "positivity", "graph of Frobenius" in the posted text. The RH
   content of S1 is only the zeta operators (0.53)–(0.56). The bibliography cites
   [Har89], [Con99], [Den18], [Ara74], [Fal92], [SAB94].
7. "Frobenius" on the surface: only S4 "Frobenius divisors" (p. 6) and the map
   Fr of (8.7.6). No "graph of Frobenius" anywhere. S3 §29 (sphere spectrum) and
   S1 p. 22 ("the spheres S^· = {S^n}_{n≥0} ∈ (sSet)^{⊔_n S_n} ≡ Σ(F) are a
   commutative monoid — this shows very clearly the interaction of homotopy and
   arithmetic via F ⊆ Z") contain no π_0 S statement and nothing about Z ⊗ Z.
8. Hodge index / positivity: NOT PRESENT in S1–S5. The only inequality named is
   Castelnuovo–Severi (S4 §8.7), assumed as a consequence of a hypothetical
   Riemann–Roch on X.

Open problems explicitly listed by Haran: (i) ABC via Hurwitz genus formula (S4
p. 6, S2 p. 20); (ii) non-additive commutative algebra and the combinatorics of
labelled trees (S4 p. 6–7); (iii) existence of the intersection pairing and of Fr
(S4 §8.7); (iv) a Riemann–Roch theorem for X (S4 p. 89; S5 p. 15 via CC14).

## 7. (f) The function-field analogue

CITED-READ: every source states the comparison only as a one-line motivation:
S1 (0.2) "F[z] ⊗_F F[z] = F[z_1, z_2]"; S2 p. 2 "the 'arithmetical plane' reduces
to its diagonal Z ⊗ Z = Z, unlike the geometric analogue F[t] ⊗_F F[t] = F[t_1,
t_2]"; S4 p. 3 "k[x] ⊗_k k[x] = k[x_1, x_2]. But in arithmetic we find that Z ⊗ Z
= Z"; S5 p. 5 same. There is NO construction of F_q[t] ⊗ F_q[t] inside Haran's
categories, no statement that the commutative-F-ring sum F(F_q[t]) ⊗_{F(F_q)}
F(F_q[t]) equals F(F_q[t, s]), no Frobenius graph, no C × C, no Δ² = 2 − 2g, and no
Weil-proof reconstruction for curves anywhere in S1–S5. Haran's P^1/F (S4 (6.2.7),
S2 (9.8)) is the monoid scheme spec F[z^N] ⊔ spec F[(z^{-1})^N] with three points
m_1 = (0), m_0 = (z), m_∞ = (z^{−1}), used only for the ABC remark.

INFERENCE bearing on T3: by S5 (2.1.3) F(B) is totally commutative for any
commutative ring B, and by Theorem 2.9.1 the mechanism that separates the
commutative sum from the diagonal is the absence of cross-total-commutativity
between the two copies of the generators. Nothing in that mechanism is special to
Z: the same construction applied to A = F(F_q[t]) over F(F_q) (or over F) will
produce an object whose totally-commutative quotient is F(F_q[t] ⊗_{F_q} F_q[t]) =
F(F_q[t, s]) but which is itself strictly larger, exactly as L_com ⊋ L_tot-com =
F(N). So the "FF calibration" question for Haran's surface is not "does one
recover C × C" (the tot-com quotient recovers it trivially, by full faithfulness
of F( )) but "does spec of the commutative sum have the same points as spec of
the tot-com quotient, and does the extra non-tot-com material carry any cycle not
visible on C × C". Haran gives no computation either way.

## 8. Direct bearing on T1, T2, T3 of PLAN.md

T1 (dimension / points over (p, q)): ABSENT at source. The decidable handle is
S2 (10.5)+(10.21): spec(Z ⊗ Z) ↪ spec((Z ⊗ Z)^{{1}}_{[1]}) and each prime is a
prime of both ordinary rings (Z ⊗ Z)^{{i}}_{[1]}, i = 1, 2, closed under both
additions. The degree-[1] elements are (F, G, σ, ε) with F, G rooted trees
labelled by {1,2}, σ : ∂F ≅ ∂G, ε : ∂F → ±1, modulo (10.13)–(10.17); S4's appendix
lists the fibres of ∇ over 1, 2, 3 for N ⊗ N. A low-arity truncation (trees of
height ≤ h, |∂F| ≤ N) is therefore a finite presentation that H1 can enumerate.
Haran's own dimension counts: X_N "looks like" Krull dim 2 but spec Z‾ has Krull
dim 1 (S2 p. 20, S5 p. 94) — a warning that "looks 2-dimensional at finite level"
is not decisive in this framework.

T2 (off-diagonal classes): Haran gives exactly one map Z ⊗ Z → Z, the codiagonal
∇ (S4 (7.2.15), S5 (13.2.10)), and the factor-swap J (S4 (8.7.10)). The S_2
action on (Z^{⊗2})_{[1]} (S2 (10.22)) exchanges the two additions. No other
section/graph is named. The Frobenius F_m of S1 acts on 𝒲(F[±1]), not on Z ⊗ Z;
nothing at source transports it to the surface. The only "Frobenius divisor" is
the conjectural Fr of S4 (8.7.6), defined by its postulated pairing (8.7.7).

T3 (FF calibration): see §7. No calibration exists at source; the construction
has never been run on F_q[t].

KT-HAR1 item 5 (sign source): at source the only positivity is S4 (8.7.7), which
DEFINES the pairing on Fr(𝔣) to be Weil's explicit-formula form and then invokes
Castelnuovo–Severi as a hoped-for consequence of an unconstructed Riemann–Roch.
That is a design-(i)-type "equals −Weil by construction" and would fail KT item 5
as it stands. Item 4 (forced prime content): no p-adic terms are produced by the
construction; (8.7.7) has no local decomposition at source.

## 9. Corrections to the brief / PLAN.md

- "Homotopy and arithmetic" is arXiv 2204.03107, not 2204.08107 (S1's own
  bibliography has the typo).
- S1's posted PDF contains only Chapter 0 and the bibliography; "chapters 1–4,
  9–10, 17, 18" cannot be read from arXiv. The Mem. AMS text (arXiv 1508.04636)
  is the complete reference for the F-ring/generalized-ring definitions, the sum,
  Theorem 2.9.1, spectra and bundles; S4 (0911.3522) is the only source for
  divisors on the surface and the RH conjecture §8.7.
- PLAN.md line "the Witt ring W(spec Z) ... whose traces give ζ(s), via
  (0.53)–(0.56)" is confirmed verbatim (§5 above), with 𝒲 = 𝒲(spec Z‾) built from
  F[±1], the global sections of the compactified curve, not from Z ⊗_F Z.

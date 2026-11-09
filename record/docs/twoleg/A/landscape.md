# TWOLEG A: the landscape of two-leg objects (tl-landscape, 2026-10-13)

**Summary (6 lines)**
1. In Weil's argument the sign constrains only the MODULUS: under Hodge index the graph Gram is Toeplitz PSD, and every phase configuration on the unit circle passes (FK3). The phases (G5) are fixed by T2, the requirement that the intersection numbers be real, derived counts. Gate 9 is right; TWOLEG should read "a universal sign applied to a DERIVED global trace Gram", not "a sign on phases" (§1).
2. Fargues–Scholze give an exact, verified local two-leg base: Y_S^◇ = S × Spd E (Prop II.1.17), with φ×1 and 1×φ, φ×φ trivial on |·|, and Drinfeld's lemma (Prop IV.7.3; SW Thm 16.3.1; Kedlaya Thm 9.7). Its graph divisors φ^n(x_C) are pairwise DISJOINT because φ acts freely (Prop II.1.16). There is no local Gram, no sign, and no intersection theory in print (§2).
3. At the archimedean place, Scholze's twistor draft has Div¹_R ≅ (A²∖0)/W_R^la (Cor VI.4.5) and only one-leg minuscule Hecke operators. Caleca–Hauck (2606.03902) show that Div^d ≠ Sym^d Div¹ there. Nothing is a partial Frobenius at ∞: W_R contains no Frobenius element (§3).
4. Most global "Spec Z ×_{F1} Spec Z" proposals collapse (Durov: Z⊗_{F1}Z = Z) or stop before an intersection theory (CC's square has Ψ(λ) and a pairing BY FIAT; analytic stacks, Habiro and THH have no square, pairing or sign; the closest is Scholze 1606.01796, where Z[[q−1]] is the completion of the square along Δ with Q^× acting as scaling) (§4).
5. NEW, COMPUTED and PROVED via Dwork's lemma: in Borger's definition Spec Z ×_{F1} Spec Z := Spec W(Z), the ghost components Γ_n meet with length log N(m,n) = (1+min v_p) log p when n/m = p^{±k}, and 0 otherwise. Normalised, the Δ-row is EXACTLY Λ(n)n^{−1/2}, a derived (G1-clean) prime side. It is 1-dimensional: there is no ambient surface, no self-intersection or fibres, and no ample class (§4.6).
6. Most promising unexplored combination: a 2-dimensional object containing the Witt/Habiro ghost graphs, which completes at p to FS's Spd Z_p × Spd Z_p (both are Witt-vector constructions) and at ∞ to Div^d over the twistor-P¹. Missing: the ambient surface, the projection-formula degree (1+v_p(m) vs m), and an ampleness (§5). conjecture1_proved = False.

AI work, not reviewed. No Lean, no git. Literature helpers of this session downloaded the sources into `A/refs/`; every citation below marked CITED-READ was read by me in those saved texts. Labels: PROVED (argument given, or a standard theorem with citation), COMPUTED (script in `A/scripts/`), CITED-READ (I read the statement in the saved primary text, path given), UNVERIFIED (not read in a primary source), CONJECTURED, SPECULATIVE. Internal results (gates 1-9, SCALE-1, LY-1, Lefschetz) are cited, not re-derived. Scope: 23's gate 10 owns Connes's cutoff, ζ-cycles and end corrections; where a design below needs an end term, I state the requirement and defer.

Saved sources: `A/refs/local/` (FS is read from `gate2/q3/fs.txt`, arXiv 2102.13459v3; Scholze–Weinstein Berkeley lectures `berkeley.txt`; Kedlaya 1806.11528; Carter–Kedlaya–Zábrádi 1808.03964; Kedlaya AWS notes; HKW 1709.06651; Fargues 1602.00999), `A/refs/arch/` (Scholze's real-LLC ARGOS draft `scholze_RealLocalLanglands.txt`; Caleca–Hauck 2606.03902; Howe 2508.11589; ARGOS talk notes), `A/refs/global1/` (GSWZ 2412.04241; Wagner's q-Hodge/Habiro papers 2410.23078, 2510.04782, 2510.06057; OWR 2025/29; Scholze's analytic, condensed and complex notes; Hesselholt 1602.01980; Drinfeld 2005.04746; Bhatt–Lurie 2201.06120; Kucharczyk–Scholze 1609.04717), `A/refs/global2/` (Durov 0704.2030; Borger 0801.1691, 0906.3146, 1006.0092; Haran 1508.04636; Lorscheid 1103.1745; Toën–Vaquié math/0509684; Kapranov–Smirnov scan; Deninger 2204.02714, math/0505354, ICM 1998; Kim 1510.05818; Morishita 2508.15971; Manin 0809.1564). CC texts are in `gate8/ccsquare/` (read-only).

---

## 1. The function-field dictionary, exactly

### 1.1 The base, the partial Frobenii, and the graphs

Let C/F_q be a smooth proper curve and S = C × C (product over F_q). The partial Frobenii are Fr₁ = F × 1 and Fr₂ = 1 × F. They commute, and Fr₁Fr₂ = F_S is the absolute q-Frobenius of S, which acts trivially on the étale site. The graph classes are pullbacks of the diagonal along partial Frobenius:

  Γ_{F^n}^T = (Fr₂^n)^{*}Δ = {(x, y) : F^n y = x},  Γ_{F^n} = (Fr₁^n)^{*}Δ,

with fibre classes f₁ = pt × C and f₂ = C × pt (PROVED, definitions). This is T1 in its exact form:
- two commuting partial Frobenii;
- their product is the absolute Frobenius, which is invisible to the topology. In the Q-analogue, the diagonal action should be the scaling flow of the adele class space, which is likewise "absorbed";
- graph classes are partial-Frobenius translates of Δ.

**Drinfeld's lemma (function field).** π₁((C∖N)^I / partial Frobenii) ≅ π₁(C∖N)^I. CITED-READ in Kedlaya 1806.11528 Thm 2.7 ("Drinfeld's lemma for schemes", `refs/local/1806.11528.txt` l.219), which cites Drinfeld 1980 Thm 2.1 and Lau 04 Thm 8.1.4 via FS IV.7. This is why moduli of shtukas with legs in C^I carry an action of Gal^I. The automorphic gate-9 memo records that GL₁-shtukas with two legs form a Pic_C(F_q)-torsor over C × C via the Lang isogeny (FROM MEMORY there; UNVERIFIED here).

Weil's sign does not use Drinfeld's lemma. It uses the surface S itself, before the quotient by partial Frobenius. Drinfeld's lemma is the étale/Galois face of the same object. Weil's proof uses its NS/intersection face. Over Q the two faces are separated in every candidate below: FS has the first and not the second, and CC's square has a version of the second by fiat and not the first.

### 1.2 What Weil's sign is, as a constraint

All entries below are from gate 6 (`gate6/g6_ff_dictionary.md`), which proves and checks them exactly on 20 curves. Write z_j = α_j/√q, c_k = Σ_j z_j^k, e_n = q^{−|n|/2}Γ_{F^n}, and let e′_n be the primitive part. Then

  ⟨e′_m, e′_n⟩ = −c_{|m−n|} = −T[m,n].

Hodge index (signature (1, ρ−1) on NS⊗R, from the ample class H = f₁ + f₂ via Riemann-Roch on S) gives T_N ⪰ 0 for every window N.

**Claim (PROVED, elementary).** For a finite multiset {z_j}, closed under complex conjugation, the statement "T_N ⪰ 0 for all N" is equivalent to |z_j| = 1 for all j. On the unit circle it holds for EVERY choice of phases.

*Proof.*
- (⇐) If all |z_j| = 1, then T_N = V V* with V_{n,j} = z_j^n, so T_N ⪰ 0 whatever the phases are.
- (⇒) A positive-definite sequence satisfies |c_k| ≤ c₀ for all k. If some |z_j| ≠ 1, then (using the conjugate/inverse pairing from the functional equation) some |z_j| > 1, and c_k grows like max|z_j|^k. Exact cancellation for all k is impossible, by Vandermonde independence of distinct powers. □

So **as a constraint on the spectrum, Weil's sign is purely a modulus constraint**. Its solution set is {|z_j| = 1} × (all phases). This agrees with gate 9 ("every sign controls the modulus"). Gate 6's fake FK3 is the witness: it has all |z| = 1 and a non-curve phase configuration (N₁ = −1), and it passes Hodge index with signature (1, 3).

**But the sign is applied to phase sums, and that is where phases enter.** Each finite-window inequality bᵀT_N b ≥ 0 is an inequality on the trace sums c_k = Σ_j z_j^k, which are joint functions of moduli and phases. In Weil's proof the entries are not free parameters. They are DERIVED intersection numbers:

  Γ_m · Γ_n = q^{min(m,n)} N_{|m−n|},  N_k = #Fix(F^k) = Σ_{deg x | k} deg x ∈ Z_{≥0}.

Three distinct ingredients therefore act:

| ingredient | constrains | FF witness |
|---|---|---|
| (a) Hodge index on NS⊗R (ampleness + RR on S) | moduli \|z_j\| = 1 only | FK1, FK2, FK4 and DH fail; FK3 passes |
| (b) the Gram entries are intersection numbers of real cycles, i.e. fixed-point counts (Lefschetz) | that the phase sums c_k come from an actual geometric Frobenius; real, integral data | a unimodular twist z_x ↦ e^{iθ_x}z_x on closed points makes N_k complex, so it is not an intersection number |
| (c) effectivity, Γ·Δ ≥ 0 for distinct irreducible curves | the signs of the counts | FK3 fails here (N₁ = −1) |

**Reconciliation, stated precisely.** "Weil's sign bounds |Σα^n| for every n, so it constrains phases" is true only in this sense: the inequality family is evaluated on phase sums. Its solution set is a modulus set. The phases are pinned by (b), the derivation of the Gram from geometry, and by (c). They are not pinned by (a). For TWOLEG's T3/G5 this means:
- **G5 (twist sensitivity) is a T2 property, not a T3 property.** A unimodular twist of ζ produces Λ(n)χ(n) with complex χ, which cannot be the Gram of a real intersection pairing. Any geometry whose Gram entries are DERIVED lengths or counts is automatically twist-sensitive. LY-1's obstruction (twist-invariant positivity is blind) is the statement that a sign alone, without derived entries, cannot be ζ-specific. Weil's argument obeys this: its sign is twist-blind and its entries are not.
- **What gate 9's candidates lack is therefore not "a phase sign" but a GLOBAL trace Gram.** The gate-9 signs act orbit by orbit, on the return map √p·O_p of each closed orbit: conformality, unitarity, Rosati. Weil's sign acts on the Toeplitz form in the Frobenius-power index n, whose entries aggregate all closed points of degree dividing n. Over Q the analogue is a form in the scaling parameter u (or in log n, n ∈ Q₊^×), whose entries aggregate all primes: the prime side Σ Λ(n)n^{−1/2}f(log n). A per-orbit sign can never see this aggregate. That is the precise content of "modulus versus phase" in gate 9.
- **Restated target for TWOLEG** (it does not change the plan's GO criterion; it is a sharper reading of it):
  - T2: a geometric pairing on graph classes indexed by u ∈ R (or n ∈ Q₊^×), whose entries are derived and real, and which includes the prime side;
  - T3: an ampleness-type sign on the span, which may be twist-blind;
  - G5 follows from T2's reality and derivation.

### 1.3 Which parts are global

PROVED (classical; gate 6 §2):
- **Local:** the intersection multiplicities at each point of Γ_m ∩ Γ_n. The fixed points of F^k are transverse, and the inseparable multiplicity is q^{min}. These are the Lefschetz local terms; over Q, T4 corresponds to them (the proved local term 1/|1−u|_p of `lefschetz/STATUS.md`).
- **Global, part 1: properness of S**, so that intersection numbers and RR exist at all.
- **Global, part 2: RR on the surface.** χ(nE) = ½n²E² + O(n) forces nE or K − nE to be effective when E² > 0. This is a global section count.
- **Global, part 3: ampleness of H = f₁ + f₂**, i.e. positive degree on every effective curve. It is a global statement about curves on S, including Δ and the graphs.
- **Bookkeeping, not sign:** the fibration (the hyperbolic plane ⟨f₁, f₂⟩, which supplies the pole terms) and finite rank of NS (the exact kernel). Gate 6 shows that neither produces a sign.
- **Self-intersection Δ² = 2 − 2g** (adjunction) is global and carries the genus term, the analogue of the archimedean term. The analogue of the archimedean band (G4) therefore lives in Δ², i.e. in the normal bundle of the diagonal, not in the graph intersections. Gate 8 §2(b) found the same over the scaling site: κ(u) can come only from the common component Δ_B.

**There is no local sign in FF.** The local p-term of Weil's form is indefinite (gate 8 §2(e), COMPUTED; 39 to 226 positive directions for p = 2). The sign is produced globally by (properness, RR, ampleness).

---

## 2. Fargues–Scholze: the local two-leg piece at p

### 2.1 The object (CITED-READ, FS 2102.13459v3)

- **Product.** FS Prop II.1.17: "There is a natural isomorphism Y_S^◇ ≅ S × Spd(E), descending to an isomorphism X_S^◇ ≅ (S × Spd(E))/φ^Z × id" (fs.txt l.3006-3012). Here S is a perfectoid space of characteristic p over F_q, Y_S = Spa W_{O_E}(R⁺) ∖ V(π[ϖ]), and X_S is the relative FF curve. Taking S over Spd E, i.e. with an untilt, gives the local two-leg base Spd E × Spd E with partial Frobenii φ × 1 and 1 × φ.
- **Diagonal Frobenius is invisible.** FS l.2999-3004: "the absolute Frobenius φ × φ of S × Spd(E) acts trivially on the topological space and one has |X_S| ≅ |S × Spd(E)/φ^Z × id| ≅ |S × Spd(E)/id × φ^Z|". This is exactly the F_S = Fr₁Fr₂ structure of §1.1.
- **Free action.** FS Prop II.1.16: "The action of φ on Y_S is free and totally discontinuous" (l.2967).
- **The base of legs.** Div¹ = Spd Ĕ/φ^Z (FS §IV.7, l.9560), with ψ: Div¹ ≅ [Spd C/W_E] → [∗/W_E].
- **Drinfeld's lemma.**
  - FS Prop IV.7.3: "For any finite set I and any small v-stack X, the functor D_lc(X × [∗/W_E^I], Λ) → D_lc(X × (Div¹)^I, Λ) is an equivalence." FS add (l.9615): "The equivalence certainly fails without the local constancy condition, as there are sheaves supported on proper subsets of |(Div¹)^I|, like the partial diagonals". Also Cor IV.7.2 (fully faithful), and FS I.13/§IV intro: "π₁((Div¹)^I) = W_E^I. Unfortunately, we know no definition of π₁ making this true".
  - Scholze–Weinstein, Berkeley lectures, Thm 16.3.1: "π₁((Spd Q_p)^n/p.Fr.) ≅ G_{Q_p}^n", with Lemma 16.3.2 "π₁(X_C) ≅ G_{Q_p}" equivalent to the simple connectivity of the FF curve (`refs/local/berkeley.txt` l.7997-8020).
  - Kedlaya 1806.11528 Thm 9.7 (Drinfeld's lemma for perfectoid spaces), and Kedlaya AWS notes Thm 4.3.14 as cited by Carter–Kedlaya–Zábrádi 1808.03964 Thm 3.25 (CITED-READ, the theorem headers only).
- **Scholze's own framing** (Berkeley lectures §1.2, l.536-549): "such a space of shtukas would live over something like Spec Z × Spec Z, where the product is over F₁ somehow. In this course we will give a rigorous definition of Spec Z_p × Spec Z_p, the completion of Spec Z × Spec Z at (p, p) … it should properly be called Spa Z_p × Spa Z_p." And l.421: "Shimura varieties are not fibered over anything like 'Spec Z ×_{F1} Spec Z.'"
- **Local shtukas with legs I.** FS Cor I.7.3 / Prop IX.3.2: Rf_{K!}S_W on [∗/G_b(E)] × Π_{i∈I} Spd Ĕ_i "is equipped with partial Frobenii, thus descends to … Π Spd Ĕ_i/φ^{Z_i}", and lands in W_E^I-equivariant objects. This is the local analogue of V. Lafforgue's excursion setup.

### 2.2 Graph classes, intersections, sign

**Graphs exist as divisors (PROVED, elementary from II.1.17 and II.1.16).** Fix S = Spa C♭ with untilt C, i.e. a point x_C ∈ Y_C. In S × Spd E ≅ Y_C^◇ the diagonal Δ is the closed Cartier divisor x_C, the locus where the second untilt equals the first. The graph of φ^n is the divisor φ^n(x_C). By Prop II.1.16 these are **pairwise disjoint**. On X_C = Y_C/φ^Z they all collapse to the single point ∞ (the analogue of gate 8's p-line collapse, §2(f) there). Consequences:
- The naive local Gram Γ_m · Γ_n (m ≠ n) is 0. The only nonzero numbers are self-intersections, i.e. degrees of normal bundles. Each Γ_n has degree 1 on X_C, and FS's degree is the HN degree.
- **The local fixed-point data live elsewhere.** In FS, Lefschetz local terms arise from u ∈ E^× acting on Banach–Colmez spaces, e.g. BC(O(1)), at the fixed point 0. That is the proved term loc₀(u) = 1/|1−u|_p of `lefschetz/STATUS.md`, built on HKW 1709.06651 §5.3. It is a fixed point of a unit action on a fibre, not an intersection of two graphs on the two-leg base. So T4's local term exists, but it is not a graph-graph intersection number on (Spd E)². I flag this for B: the local pieces are local terms of correspondences on BC spaces, i.e. Γ_u ∩ Δ on BC(O(1)), not on Y.
- **No intersection theory or Chow theory of (Spd Q_p)² in print.** I found none, and the local helper found none: UNVERIFIED negative, search only. Existing "local intersection" results are function-field (Feng–Yun–Zhang, higher theta series) or unitary Rapoport–Zink spaces (Kudla–Rapoport, Li–Zhang). Those are one-leg moduli intersections, not intersections on the leg space.
- **Sign.** The only positivity in FS is slope/HN theory: deg O(1) = 1 > 0 and semistability. It is a degree, not a quadratic form. There is no Hodge index statement. In FF there is no local sign either (§1.3), so this is expected: **the local two-leg piece is supposed to be sign-free**.

### 2.3 Table entry (L1)

T1: YES locally, discrete: Z² of partial Frobenii with diagonal invisible. For one prime there is no continuous R₊²; the continuous scaling is absent, since Q_p^× acts on BC spaces but not as partial Frobenii. T2: graphs exist and are disjoint, and there is no pairing. T3: none. T4: the Lefschetz local term exists on BC(O(1)) (proved mod (L)). G1-G5: n.a. (no form).

---

## 3. The archimedean leg

### 3.1 Scholze, "Geometrization of the real local Langlands correspondence" (draft, ARGOS; `refs/arch/scholze_RealLocalLanglands.txt`; CITED-READ for the passages below)

- The twistor-P¹ X_R is P¹_R descended along z ↦ −1/z̄ (Def V.1.1). "The idea is that the twistor-P¹ is the R-analogue of the Fargues–Fontaine curve. However, [no] corresponding moduli-theoretic meaning of the twistor-P¹ is known" (§V.1, l.1731).
- Families X_{R,A} over totally disconnected test objects A (Ch. V), built with Clausen–Scholze analytic stacks (abstract).
- **Div¹** (Def VI.3.1, Prop VI.3.2): (BC(O(1)) ∖ {0})/R^{×,la} ≅ Div¹, with BC(O(1)) ≅ A^{1,an} × R_Betti (Prop VI.3.3). Over C: Div¹_C/Gal(C/R) ≅ Div¹ (Prop VI.4.2). **Cor VI.4.5: Div¹ ≅ (A^{2,an} ∖ {0})/W_R^{la}**, where W_R ⊂ H^* acts on A² = H ⊗_C A¹ and A² = BC(O(½)).
- Hecke operators (§IX.2): only minuscule ones, at one point of Div¹. JLL is "the simplest instance of a Hecke operator". I found no (Div¹)^I, no fusion, and no Drinfeld lemma in the draft. The grep for "Drinfeld", "legs" and "(Div1)^I" found none (CITED-READ, negative).
- No intersection pairing or positivity statement.

**Caleca–Hauck 2606.03902** (CITED-READ, abstract and §1, §4): they study Div^d and the Abel–Jacobi map over the twistor-P¹ and recover archimedean local CFT (Thm 1.1 = Thm 5.2). Key structural fact: "Div^d is not isomorphic to the d-th symmetric power Sym^d Div¹ of Div¹, see Example 4.13", whereas Sym^d Div^{1,FF} ≅ Div^{d,FF} at p. They single out an open Div^d_{HT≤1} of "codimension two". **So the archimedean multi-point divisor space is genuinely different from the product of single points**: the points collide at the Hodge–Tate/∞ stratum.

### 3.2 Connes–Consani: the absolute twistor line and the real FF curve

These were read by gate 9 (`g9_charone.md` §2, CITED-READ there; texts in `gate8/ccsquare/`).
- 2609.00299: C∞(C) = P¹ with σ(z) = −1/z̄ and the odd Frobenius z ↦ zⁿ (Prop 7.5).
- 2606.06604: X̃∞ = M∞_p/R*₊ ≅ S¹ and E_p = C_p × X̃∞ (Thm 5). Its Thm 1 (= Thm 3.16; CITED-READ here, l.144-160) is "Realization of Scholze's heuristic": the local F-points of (Spec Z)_{F1} at p are the untilts of F modulo Frobenius, i.e. (Spd Q_p)(F)/φ^Z.
- So CC's (Spec Z)_{F1} reproduces ONE leg (Div¹ at p) from below Z, and by Thm 5 its archimedean shadow is the circle X̃∞.
- Neither paper has a product, a second Frobenius, cohomology or positivity (gate 8 §3, grep-verified).

### 3.3 Is there a "Spd R × Spd R" with partial Frobenius?

**No such object exists in the literature I could find (search-level negative, UNVERIFIED as a negative).** Structural reasons (PROVED, elementary):
1. **No Frobenius element.** W_R = C^× ⊔ jC^× has no Frobenius. At p, W_E/I_E ≅ Z is generated by Frobenius, and Div¹ = Spd Ĕ/φ^Z quotients by it. At ∞, Div¹ is a quotient by the whole W_R^la (Cor VI.4.5). The archimedean analogue of "partial Frobenius on (Div¹)²" would be a W_R × W_R-action on (A² ∖ 0)² that descends to Div¹ × Div¹ trivially. That is formal and carries no dynamics.
2. **The continuous part is the scaling.** The connected part of W_R is C^× ⊃ R*₊. This R*₊ IS the Deninger/Connes scaling (gate 9: "the archimedean place is the end of the R*₊ orbit"). So at ∞ the "partial Frobenius" would be a partial scaling. **The real candidate for T1 at ∞ is R*₊ × R*₊ acting on (A² ∖ 0)² by separate scalings, with the diagonal R*₊ ⊂ W_R × W_R absorbed by the W_R-quotient.** This is the archimedean version of φ × φ acting trivially (FS l.3000). It is a formal construction (SPECULATIVE), not in any source.
3. **Div^d ≠ Sym^d Div¹ at ∞** (Caleca–Hauck): two archimedean legs collide non-trivially. This is where an archimedean "excess intersection along the diagonal" (gate 8 §2(b) Δ_B; e9's cone-point end) would sit, if the two-leg object were built. CONJECTURED link: the Div^d ∖ Div^d_{HT≤1} stratum plays the role of Δ_B. **Requirement deferred to gate 10:** the end/collision term must reproduce W_∞ with its constant ψ(¼) − log π.

Table entry (L2): T1 formal (W_R² with diagonal absorbed; partial scalings R*₊²), T2 none, T3 none, T4 not addressed. G-guards n.a.

---

## 4. Global attempts at Spec Z ×_{F1} Spec Z

For each entry: what it is, partial Frobenii, graph classes and pairing, sign, and where it stops.

### 4.1 Durov (0704.2030) — COLLAPSES (CITED-READ)
"Spec Z → Spec F₁ is a monomorphism of generalized schemes (since Z ⊗_{F1} Z = Z, i.e. Spec Z ×_{Spec F1} Spec Z = Spec Z)" (§0.6.13, l.1798). Repeated in §5.7.1: "Z ⊗_{F1} Z = Z ⊗_{F±1} Z = Z". The archimedean tensor squares are non-trivial: "F∞ ⊗_{F1} F∞ ≠ F∞ and Z_(∞) ⊗_{F1} Z_(∞) ≠ Z_(∞)" (l.11798). So in Durov's theory the square is the diagonal at finite places and non-trivial only at ∞. T1-T4: none.
- Noteworthy: **the only non-trivial piece of Durov's square is archimedean**, consistent with §3.3 and with gate 8 (everything beyond coincidences sits on Δ_B).

### 4.2 Borger (0801.1691, 0906.3146, 1006.0092) — THE WITT SPACE (CITED-READ)
0906.3146 §1 (l.32-35): one might hope "that Spec Z ⊗_{F1} Z would not only make sense but be a surface bearing some kind of intersection theory, and that we could then mimic over Z Weil's proof". §1.2 (l.356-357): "if one accepts the premise of this paper, the space Spec Z ×_{Spec F1} Spec Z must be defined to be the Witt space W*(Spec Z)." So the square is Spec W(Z), the big Witt vectors. It carries commuting Frobenius lifts ψ_n / F_n for all n, and its ghost components w_n: W(Z) → Z are the natural "graphs". Borger stops here: no intersection theory is developed. I compute one in §4.6.

### 4.3 Haran, Lorscheid, Toën–Vaquié, Kapranov–Smirnov
- **Haran** (1508.04636, "New foundations for geometry", Memoirs AMS 2017; CITED-READ intro and §2.9 header): "the arithmetical surface (the categorical-sum of Z with itself in the category of commutative-F-Rings) does not reduce to its diagonal, while in categories of totally-commutative F-Rings [H07], or Durov's [Du], as in ordinary commutative rings it does reduce to its diagonal: Z ⊗ Z = Z" (l.353-356); Thm 2.9.1 proves that the commutative quotient of F(N) ⊗_F F(N) is NOT the diagonal (l.514-517). So Haran has a non-degenerate square as an algebraic object. I found no partial Frobenii, graph classes, intersection pairing or sign defined on it (grep "intersection"/"Hodge" gives only ideal-theoretic uses and the Arakelov reference; UNVERIFIED negative beyond grep). It stops at the definition of the object.
- **Lorscheid** (1103.1745): blueprints have base change −⊗_{F1}Z (l.579-613). I found no computation of Z ⊗_{F1} Z as a surface (UNVERIFIED negative). Tensor products of monoid-type blueprints of Z reduce to semiring constructions; no intersection theory.
- **Toën–Vaquié** (math/0509684): schemes over the category of sets (monoids); no product of Spec Z with itself as a surface (UNVERIFIED; text saved).
- **Kapranov–Smirnov** (unpublished, c. 1995; scan saved as `KapranovSmirnov.pdf`, not text-extracted): they view Spec Z over F₁ and the Legendre symbol as linking. FROM MEMORY / UNVERIFIED: they propose Spec Z ×_{F1} Spec Z without constructing it, and their "F_{1^n}" structure gives roots of unity as F₁-extensions. No pairing with a sign.

### 4.4 Connes–Consani: arithmetic site, scaling site, square, Ψ(λ), RR for Spec Z̄
Gate 8 read all of these in full (`g8_cc_square.md`; I re-read 2306.00456 Thm 1.1 and 2606.06604 Thm 1 here).
- **Square:** the topos N̂^{×2} with Z_min ⊗_B Z_min, reduced to Conv≥(Z×Z) (1502.05580 Def 6.10-6.22).
- **Frobenius correspondences:** Ψ(λ) are congruences, with Ψ(λ)∘Ψ(λ′) = Ψ(λλ′) except Id_ε when λλ′ ∈ Q and λ, λ′ are irrational (Thm 7.7). This is T1 in the strongest form found anywhere: a continuous family indexed by R*₊ with a composition law. But it is a ONE-parameter family of correspondences, not two commuting partial actions; the second leg is the transpose.
- **Pairing:** D•D′ := ⟨D ⋆ D̃′, Δ⟩ with the counting distribution N(u) is **Weil's form by construction** (1805.10501 §3.1). G1 FAILS.
- **Geometry:** Cartier divisors, Prin, H⁰ and Dim exist on C_p only (1603.03191 Thm 5.17). On the square there is no H¹, no RR, no Serre duality ("still open", 1805.10501 Intro), and no sign. Every graph intersection is an excess intersection on Δ_B, and irrational Ψ(λ) are not Cartier (gate 8 §2(a,b); e9's Lemma S step 1).
- **RR for Spec Z̄** (2306.00456 Thm 1.1, CITED-READ): dim_S H⁰(D) − dim_S H¹(D) = ⌈deg₂ D⌉′ + 1 over the sphere spectrum S. This is a CURVE statement of genus-0 shape (gate 8). No square.
- **2606.06604 Thm 1:** the F₁-curve reproduces Div¹ at p (§3.2).
- So CC have the local leg (at p, via untilts) and the global one-parameter graph family, and they lack the surface, the derived pairing and the sign.

### 4.5 Clausen–Scholze analytic stacks, Habiro, THH, prismatization
- **Analytic stacks** (Scholze's "Analytic" notes, `refs/global1/Scholze_Analytic.txt`): the framework in which both FS-style p-adic and twistor-archimedean geometry live (Scholze's real LLC draft uses it). I found no construction of a product Spec Z × Spec Z over a deeper base (UNVERIFIED negative; grep for "F1", "Spec Z" and "arithmetic surface" gives nothing relevant). One line (l.4117) uses D(Z ⊗_S Z), the THH-type square, in a technical lemma.
- **Habiro ring.** GSWZ 2412.04241, abstract (CITED-READ): elements are "collections of power series at each complex root of unity that arithmetically glue with each other after applying a Frobenius endomorphism". Wagner (OWR 2025/29, CITED-READ l.756-800): H = lim_m Z[q]^∧_{(q^m−1)}, and q-de Rham cohomology is "the only known non-trivial case in which prismatic cohomology for various primes combines into a global object". Question B asks for descent to H, which holds under q-Hodge filtrations (Thm/Construction 1). Scholze's "Habiro cohomology" is a 2025 MPIM lecture course (OWR ref [6]); its content is UNVERIFIED. Structure relevant here (PROVED-standard, FROM MEMORY for the precise statement): the Frobenii q ↦ q^m commute for all m, and the completions at ζ_m and ζ_n "talk" p-adically exactly when m/n is a power of p. **This is the same incidence as the Witt ghost components in §4.6.** No square, pairing or sign.
- **THH: Z ⊗_S Z.** This is the honest derived "Spec Z × Spec Z over the sphere spectrum", and it is non-trivial (Bökstedt periodicity: THH(F_p) = F_p[σ], |σ| = 2). Hesselholt 1602.01980 (CITED-READ, introduction): for X smooth proper over a finite field, Tate cohomology of the circle acting on THH(X) "naturally gives rise to the cohomological interpretation of the Hasse-Weil zeta function by regularized determinants envisioned by Deninger". This is a one-leg (H¹-type) object; it supplies no square for Spec Z and no sign. The cyclotomic Frobenii φ_p are one per prime. No second leg, no pairing, no sign.
- **Prismatization** (Drinfeld 2005.04746, Bhatt–Lurie 2201.06120): the Cartier–Witt stack WCart is a one-leg object, the analogue of Spec Z as seen by Witt vectors. No product (UNVERIFIED negative).
- **Kucharczyk–Scholze** (1609.04717): compact spaces whose cohomology realises Galois cohomology of fields containing all roots of unity. No Frobenius, no square (abstract read).

### 4.6 NEW: intersections of the ghost graphs in Borger's Spec W(Z) (COMPUTED + PROVED)

**Setup.** W(Z) is the big Witt ring. Its ghost components w_n(x) = Σ_{d|n} d x_d^{n/d} give closed immersions Γ_n: Spec Z → Spec W(Z), with w_n = w_1 ∘ F_n. So Γ_n is the "graph of F_n", and Γ_1 = Δ. Define the intersection Γ_m ∩ Γ_n = Spec(Z/N(m,n)). Here N(m,n) is the generator of the ideal such that the image of (w_m, w_n): W(Z) → Z² is {(a, b) : a ≡ b mod N}; every subring of Z² containing (1,1) has this form. The intersection length is log N(m,n), the Arakelov degree of Spec Z/N.

**Result.**

  N(m,n) = p^{1 + min(v_p(m), v_p(n))} if n/m = p^{±k}, k ≥ 1;  N(m,n) = 1 otherwise.

- *PROVED via Dwork's lemma:* a sequence (a_n) lies in the ghost image iff a_n ≡ a_{n/p} mod p^{v_p(n)} for all p | n (Frobenius = id on Z). Chaining from m to mp^k gives a_{mp^k} ≡ a_m mod p^{v_p(m)+1}, and that congruence is sharp. For n/m not a prime power, no chain links them.
- *COMPUTED:* `A/scripts/witt_graphs.py`; the exact gcd over random integer Witt vectors agrees with the formula on all 852 pairs m ≤ 24, n ≤ 48 (`witt_graphs_out.txt`).

**Consequences.**
- With e_n = n^{−1/2}Γ_n, the Δ-row is **⟨e_1, e_n⟩ = Λ(n) n^{−1/2}, exactly the prime-side coefficient of Weil's explicit formula** (COMPUTED, row match exact). This is the analogue of FF's Δ·Γ_{F^k} = N_k: the trace side is DERIVED from a ring, not inserted. Twisted ζ cannot arise, because lengths are real and positive (G5 via T2, as in §1.2).
- Off the Δ-row the multiplicity differs from Weil's comb Gram. Weil has Λ(n/m)(n/m)^{−1/2}, i.e. the multiplicity "m" (projection formula with deg F_m = m, the analogue of q^{min}). Witt has (1 + v_p(m))·log p·(mn)^{−1/2}: a p-adic LENGTH 1 + v_p(m) instead of the degree. That is a characteristic-one shadow of the inseparable degree. Max entrywise gap 0.60 on n ≤ 30. Both off-diagonal Grams have inertia (13, 14) at n ≤ 30 (COMPUTED; coincidence not analysed).
- **Where it stops** (PROVED, elementary):
  1. Spec W(Z) is 1-dimensional; it is the union of its graphs. There is no ambient surface, hence no self-intersection Γ_n², no Δ² (genus/archimedean term), and no fibre classes f₁, f₂ (pole terms).
  2. There is no ample class and no RR, so T3 is absent.
  3. The index set is discrete (n ∈ N, a Q₊^×-type label, allowed by T1), with no continuous scaling.
  4. Only one family F_n acts. The transpose graphs (the second leg) are not defined in W(Z).
- Verdict: **Borger's square supplies the DERIVED prime-side Gram, which no other global candidate does without fiat. It supplies nothing else.** Novelty: I did not find this computation in Borger or elsewhere, but the gluing of ghost components along Spec Z/p^k is standard Witt-vector lore. Treat it as "probably folklore; not found in print" (UNVERIFIED novelty).

### 4.7 Deninger; Kim and Morishita
- **Deninger.** Gate 9 (`g9_foliated.md`) read math/0505354 and 0709.2801. 2204.02714 is "There is no 'Weil-'cohomology theory with real coefficients for arithmetic curves" (CITED-READ, title and §1). The foliated picture has one flow (one leg). Products of foliated systems are not discussed as a two-leg object in the sources read (UNVERIFIED negative). The gate-9 addendum already gives the structural reason: over Q a leafwise e^t class with log p orbits forces a Connes-type quotient or an archimedean end.
- **Kim (1510.05818) and Morishita (2508.15971; "Knots and primes").** Primes are knots in a 3-manifold, and linking numbers come from Legendre/Rédei symbols. The linking pairing is Z/2-valued (or Z/ℓ), and symmetric only under reciprocity conditions. It is a ONE-space (3-manifold) object with no Frobenius pair and no real-valued intersection form with a sign. Arithmetic Chern–Simons is a functional on Galois representations; no square (abstracts read; details UNVERIFIED).

### 4.8 Additions from the helper reports (each quote spot-checked by me in the saved text unless marked)

- **Scholze, "Canonical q-deformations in arithmetic geometry" (1606.01796, §1 p.3; CITED-READ l.149-157):** "Spf A_inf is a 'model' of Spf Z_p ×_{Spec F1} Spf O_{C_p}". He says this "vaguely suggests that the ring … Z[[q − 1]] occurring globally is related to the completion of the unknown Spec Z ×_{Spec F1} Spec Z along the diagonal", and adds "we do not know what it would mean to deform a smooth Z-algebra R over" it. Conj 6.1/6.2 (p.13-14; helper-quoted, not re-read) give φ_p semilinear for q ↦ q^p and γ_a for q ↦ q^a. Over Q[[q−1]] the Q^× action becomes the scaling h ↦ ah (q = e^h). **This is the closest published statement to TWOLEG's target:** the formal neighbourhood of the diagonal of the square, with a Q^×-action that is the scaling. It has one variable (no two-leg split), it is conjectural on cohomology, and it has no pairing or sign. Wagner (2510.04782 §3.3, helper-quoted) notes that global Adams operations "don't exist in general".
- **Scholze, Lectures on Analytic Geometry, Lecture XIV (CITED-READ, `Scholze_Analytic.txt` l.4682-4691):** "an action of the condensed semigroup R≥1 on Z((T^R))_{>r} via T ↦ T^t … Restricted to a prime p ∈ R≥1, this action defines a Frobenius lift, so Z((T^R))_{>r} is a novel kind of λ-ring where the individual Frobenius lifts combine into an action of R≥1"; "we believe it is unlike anything that has been studied". Prop 14.12 (helper-quoted) makes the map to M(Z) equivariant for norm rescaling. **This is the continuous version of Borger's commuting ψ_n:** a one-parameter Frobenius flow that interpolates the Frobenius lifts at all primes. T1: one flow, not two partial ones.
- **Manin 0809.1564 §1.9 (helper-quoted):** "the ring W(Z) of big Witt vectors … should be thought of as (a completed version of) Z ⊗_{F1} Z", which agrees with Borger. **Soulé math/0304444 §1.2** poses Manin's question, citing C × C.
- **Scholze–Weinstein §23.4 (CITED-READ, berkeley.txt l.12127):** "Inside … Spd Q_p × Spd Q_p, we have the diagonal Δ … and its translates (ϕ×1)^n(Δ)", which are disjoint. This confirms §2.2's graph divisors. Two-leg shtuka moduli are SW Def 23.1.1 / Thm 23.1.4 (helper-quoted).
- **Kapranov–Smirnov (scan read as images by the helper; not re-read by me):** a μ_n-valued symmetric pairing ⟨L, M⟩ = "∫ c₁(L)c₁(M)" over Spec F_{1^n}, with reciprocity (Thm 3.5). It is torsion-valued, so it carries no sign. That is the only "intersection pairing" in the F₁ literature, and it is mod n.
- **Scholze real-LLC Thm VII.3.1 (helper-quoted):** a Serre-type perfect pairing H^i(Div¹, E) ⊗ H^{2−i}(Div¹, E^∨ ⊗ |·|) → C on ONE Div¹. It is a duality, not a positivity. Zeff's ARGOS notes (helper-quoted): "We no longer have a Frobenius to pull back by … One could similarly define spaces of shtukas with more legs", which is speculative. Kedlaya's "Several forms of Drinfeld's lemma" slides ask about "vector bundles on the (relative) square of the relative Fargues-Fontaine curve?" (helper-quoted).
- **Positivity anywhere.** The only genuine positivity statements are at a single place: the Hodge–Riemann polarisation of Deninger's archimedean cohomology (Consani–Marcolli math/0407480) and Deninger's Hodge-* wish (ICM 1998 p.169; 2204.02714 rules out real coefficients via root numbers −1, Thm 2.13).

---

## 5. Candidate table and the most promising combination

Notation: Y = present and derived, F = present by fiat or formal only, N = absent, n.a. = not applicable (no form). G-columns as in PLAN.md and gate 9: G1 no inserted Weil, G2 positions filter, G3 DH, G4 archimedean band, G5 twist sensitivity.

| candidate | T1 partial Frob/scalings | T2 derived graph pairing | T3 sign | T4 local terms | G1 | G2 | G3 | G4 | G5 | stops at |
|---|---|---|---|---|---|---|---|---|---|---|
| FF C × C (reference) | Y (F×1, 1×F) | Y (fixed-point counts) | Y (Hodge index via ample + RR) | Y (transverse, q^{min}) | Y | Y | Y | Y (Δ² = 2−2g) | Y (via T2) | — |
| L1 FS (Spd E)², (Div¹)^I, local shtukas | Y discrete Z², φ×φ invisible (II.1.17) | N: graphs φ^n(x_C) disjoint (II.1.16) | N (HN degree only) | Y on BC(O(1)), not on (Spd E)² | n.a. | n.a. | n.a. | n.a. | n.a. | no pairing; local by design |
| L2 twistor Div¹_R = (A²∖0)/W_R (Scholze; Caleca–Hauck) | F (no Frobenius in W_R; partial scalings R*₊² only formal) | N | N | N | n.a. | n.a. | n.a. | n.a. | n.a. | one leg; Div^d ≠ Sym^d Div¹ |
| CC absolute twistor line / real FF curve | N (discrete odd Fr_n) | N | N | N | n.a. | n.a. | n.a. | n.a. | n.a. | one leg (gate 9 A1, A2) |
| Durov Z ⊗_{F1} Z | N (= Z) | N | N | N | — | — | — | — | — | collapses at finite places |
| Borger W(Z) (+ §4.6) | partial: F_n commuting, one family | **Y for the prime side** (lengths, Δ-row = Λ(n)n^{−1/2}); N for Δ², fibres | N | Y-ish: length 1+v_p | Y (prime side) | untestable | Y cheaply | N (no ∞) | Y (reality) | 1-dim; no surface, no ample class |
| Scholze q-deformations (1606.01796): completion of the square along Δ | F (Q^× action = scaling h ↦ ah, conjectural, one variable) | N | N | N | — | — | — | — | — | formal neighbourhood of Δ only |
| Scholze Lecture XIV λ-ring Z((T^R))_{>r} | one R≥1 Frobenius flow interpolating all ψ_p | N | N | N | — | — | — | — | — | remark only |
| Habiro ring / Habiro cohomology | F (q ↦ q^m for all m) | N (same incidence as W(Z), not computed) | N | N | — | — | — | — | — | no square |
| THH Z ⊗_S Z | N (one φ_p per p) | N | N | N | — | — | — | — | — | no second leg |
| Analytic stacks | framework only | N | N | N | — | — | — | — | — | no square defined |
| CC arithmetic/scaling site square, Ψ(λ) | **Y continuous R*₊ family with composition law** (one-parameter) | F (Weil by fiat) | N (RR on square open) | partial (C_p) | **N** | F | Y | F | F | no H¹/RR on square; graphs non-Cartier |
| CC RR for Spec Z̄ over S | N | N | N (curve RR) | N | — | — | — | — | — | curve only |
| Haran (square ≠ diagonal, Thm 2.9.1), Lorscheid, Toën–Vaquié, Kapranov–Smirnov | N/UNVERIFIED | N | N | N | — | — | — | — | — | definitions only |
| Deninger foliations | one flow | N | per-orbit only (gate 9 C1) | Y (Connes weight) | — | — | — | — | — | one leg; gate 9 |
| Kim/Morishita arithmetic topology | N | linking Z/2, Z/ℓ | N | N | — | — | — | — | — | not real-valued |
| Connes A_Q/Q^× (gate 9 C4) | one flow | trace = Weil derived | N (⇔ RH) | Y | Y | — | Y | band present | untestable | no polarisation |

**Pattern.** Every global candidate has at most one of the three faces:
- the étale/Galois face (Drinfeld lemma): FS, local only;
- the derived trace face: Connes's adele class space, which is one-leg; Borger/Witt, prime side only;
- the continuous graph family: CC's Ψ(λ), with the pairing by fiat.

**None has the NS/ampleness face.** That face is the only one that produces Weil's sign (§1.3). This sharpens gate 9's synthesis: what is missing is not a phase sign but an AMBIENT 2-dimensional object with an ample class that contains the derived-trace graphs.

**The single most promising unexplored combination (SPECULATIVE, a design target, not a construction).**
- Witt vectors are the common substrate of the three local/global pieces:
  - FS's local two-leg base is Y_S = Spa W(R⁺) ∖ V(p[ϖ]);
  - Borger's global square is Spec W(Z);
  - the Habiro ring has the same ghost incidence (ζ_m ~ ζ_n iff m/n = p^k).
- Three published one-leg ingredients fit together here: Borger/Manin's W(Z) supplies derived ghost graphs (§4.6); Scholze's R≥1 λ-ring (Lecture XIV) supplies a CONTINUOUS interpolation of the Frobenius lifts; Scholze's 1606.01796 says the completion of the square along Δ is Z[[q−1]], with Q^× acting as the scaling. None of them has a second leg.
- Candidate: **a 2-dimensional "Witt surface" 𝒮 whose curves include the ghost graphs Γ_n (n ∈ Q₊^× after inverting) and their transposes.** Conditions:
  - (i) its completion along Γ_m ∩ Γ_{mp^k} = Spec Z/p^{1+v_p(m)} is modelled on Spa W(O_C♭)-type local two-leg pieces, where FS supply partial Frobenius and Drinfeld's lemma;
  - (ii) its archimedean end is the Div^d-collision stratum over the twistor-P¹, with the end term deferred to gate 10;
  - (iii) it carries an ample class whose degree on Γ_n is (1, n), as in CC's degree prescription "Ψ_λ has degree λ", but derived.
- The sharp tests are:
  - (a) whether the projection-formula multiplicity can be m (Weil) rather than 1 + v_p(m) (Witt); this is the question of whether the inseparable degree p^{v} is visible, or only its length;
  - (b) whether any such ample class forces RH-shape by definition (Lemma C and the integral-similitude remark of gate 9 say a compact Cartier version does).
- Gate 8's single-orbit result (§2(e)) already shows that CC's real degrees (1, μ) with disjoint graphs violate Hodge index on one orbit. So the coupling between graphs (the Witt lengths) is exactly what must rescue it. That is computable (Q-C2 below).

---

## 6. Questions for B and C (concrete computations)

**For B (tl-local):**
- **B1.** On FS's local two-leg base at p, the graphs φ^n(x_C) are disjoint (§2.2). Write the local Lefschetz term 1/|1−u|_p as an intersection Γ_u · Δ on BC(O(1)) or on the total space of O(1) over X_C, NOT on (Spd Q_p)². Then decide which object is the correct "local square". Deliver the local Gram for u ∈ {p^k} ∪ {units} for the true local factor (1 − p^{−s})^{−1} and for its twist (1 − e^{iθ}p^{−s})^{−1}.
- **B2.** Compare the Witt local length (1 + v_p(m)) log p with the Lefschetz local terms: is log p·(1+v_p(m)) the integral of loc₀(u) over a shell, or the length of a fixed-point scheme of u = p^k on a BC space? If yes, T4 is met by the Witt pieces.
- **B3.** State the gluing obligation in this vocabulary. Given local pieces (Witt lengths at p; the twistor collision term at ∞, deferred to gate 10), what must the global ample class satisfy for RR-□ (PRs #711/#712) to be well-posed? In particular: (i) a degree on Γ_n with values (1, n); (ii) Δ² equal to the archimedean term; (iii) Γ_n² from adjunction.

**For C (tl-harness):**
- **C1.** Run the Witt Gram G_W[m,n] = log N(m,n)·(mn)^{−1/2} (formula in §4.6; script `A/scripts/witt_graphs.py`) through the harness, augmented by:
  - (a) fibre classes with CC's prescribed degrees (Γ_n·f₁ = 1, Γ_n·f₂ = n);
  - (b) a diagonal Δ² = −W_∞-type constant (ask gate 10 for the value; use ψ(¼) − log π as placeholder, labelled);
  - (c) Γ_n² by "adjunction" n·Δ² or by the Weil comb diagonal.
  Report the signature on windows n ≤ N for N = 10, 30, 100, and the number of positive primitive directions. Also run Weil's comb Gram (Λ(n/m)(n/m)^{−1/2}) alongside.
- **C2.** The multiplicity switch. Replace (1 + min v_p) by min(m,n)_p (the p-part, Weil-like) and by 1 (pure Λ). Measure how the primitive signature depends on this one choice. This tests §5(a): whether the length or the degree is the sign-relevant multiplicity.
- **C3.** Twist test. Witt lengths cannot be twisted, so run the comb Gram with Λ(n)χ(n) (Dirichlet and random unimodular completely multiplicative χ) to calibrate. The prediction from §1.2 is that the sign is twist-blind and the difference sits entirely in whether the Gram is realizable as lengths. Verify this on FF C × C: the Hodge-index sign for FK3 (on the circle) vs a true curve, and the twisted-count Gram (complex) vs the real one.
- **C4.** The FF analogue of the Witt construction. For C/F_q, compute the "ghost-graph" lengths of W(F_q[T]) or of the Carlitz–Witt analogue. Check whether its Δ-row reproduces q^{−k/2}N_k, or only the closed-point part Σ_{deg x | k} deg x without the q^k + 1 fibre terms. This decides whether the Witt square over Z is the analogue of C × C minus fibres (expected) or of something else.

---

## 7. Honest bottom line

- No existing object meets T1 + T2 + T3 over Q.
- The local two-leg piece exists rigorously at p (FS) and is sign-free, as it should be.
- At ∞ only one leg exists (Scholze's twistor-P¹); multi-point divisors collide (Div^d ≠ Sym^d Div¹).
- Globally, the derived prime-side Gram exists in Borger's Witt square (§4.6, new computation, likely folklore), and the continuous graph family exists in CC's square (pairing by fiat).
- No candidate has an ambient surface with an ample class, and that is the only ingredient that produces Weil's sign.
- The "phase" requirement is met by derivation (T2), not by the sign. conjecture1_proved = False. Nothing here is progress on RH.
